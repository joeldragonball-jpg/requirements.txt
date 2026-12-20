"""Pinta la Sala de control como panel visual (tarjetas, semáforos y barras) a partir del dict que devuelve sala_control.construir().
Función pura (sin Streamlit): render(d) -> str con una página HTML completa y autocontenida."""
import html

ESTILO = """
*{box-sizing:border-box}body{background:#0b0e14;color:#e8eaf0;font:13px system-ui,sans-serif;margin:0;padding:6px 4px}
.sub{color:#8b93a7;font-size:12px;margin:0 0 12px}
.k{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:12px}
.kc{background:#141925;border-radius:12px;padding:12px 16px;border-left:5px solid #2fe08f}.kc.a{border-color:#ffd166}.kc.r{border-color:#ff6b6b}.kc.g{border-color:#4ea8ff}
.kc small{color:#8b93a7;display:block}.kc b{font-size:28px;font-weight:600}.kc span{display:block;color:#8b93a7;font-size:12px}
h2{font-size:14px;margin:14px 0 8px;color:#c6ccdb}
.g21{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:8px}
.w{background:#141925;border-radius:10px;padding:8px 10px;border-top:3px solid #2fe08f;min-height:84px}
.w.amarillo{border-color:#ffd166;background:#201c10}.w.rojo{border-color:#ff6b6b;background:#2a1315}.w.gris{border-color:#555d70;opacity:.75}
.wt{display:flex;justify-content:space-between;gap:4px}.wt b{font-size:12px}.wt em{font-style:normal;background:#c792ea;color:#111;border-radius:4px;padding:0 5px;font-size:10px;height:15px}
.bar{height:6px;background:#232a3b;border-radius:3px;margin:7px 0 5px}.bar i{display:block;height:100%;border-radius:3px;background:#2fe08f}
.amarillo .bar i{background:#ffd166}.rojo .bar i{background:#ff6b6b}
.sm{font-size:11px;color:#b6bccd}.cr{font-size:10px;color:#6d768c;margin-top:2px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(380px,1fr));gap:16px}.pn{background:#141925;border-radius:12px;padding:10px 14px}
.br{display:grid;grid-template-columns:150px 1fr;gap:2px 10px;margin:7px 0;align-items:center}.br span{font-size:12px}.br u{grid-column:2;text-decoration:none;color:#8b93a7;font-size:11px}
.tr{height:9px;background:#232a3b;border-radius:5px;display:flex;overflow:hidden}.tr i{display:block}.e{background:#4ea8ff}.s{background:#ff9f43}
.fb{display:flex;height:22px;border-radius:6px;overflow:hidden;margin-bottom:8px}.fb i{font-style:normal;text-align:center;color:#0b0e14;font-weight:600;line-height:22px}
.fb .verde{background:#2fe08f}.fb .amarillo{background:#ffd166}.fb .rojo{background:#ff6b6b}.fb .gris{background:#7b8397}
.chip{display:inline-block;background:#1d2434;border-radius:12px;padding:3px 9px;margin:2px;font-size:11px}.lg{font-size:11px;color:#8b93a7}
.g26{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}
.t{background:#141925;border-radius:10px;padding:7px 10px;border-left:4px solid #2fe08f}.t.amarillo{border-color:#ffd166;background:#201c10}.t.rojo{border-color:#ff6b6b;background:#2a1315}.t.gris{border-color:#555d70;opacity:.75}
.t b{font-size:12px;display:block}.t span{font-size:11px;color:#9aa3b8}
.fu{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}
.f{background:#141925;border-radius:10px;padding:7px 10px;border-left:4px solid #2fe08f;font-size:12px}.f.amarillo{border-color:#ffd166}.f.rojo{border-color:#ff6b6b}.f.gris{border-color:#555d70}.f span{display:block;color:#9aa3b8;font-size:11px}
.av{background:#2a1315;border-left:4px solid #ff6b6b;border-radius:8px;padding:8px 12px;margin-bottom:10px}
"""


def _fm(n):
    return f"{n/1e6:.1f} M" if n >= 1e6 else f"{n/1e3:.0f} k" if n >= 1e3 else str(int(n))


def _tarjeta(w):
    h, esp = w["hist"], w["esperadas_semana"]
    sem = w["semaforo"]
    cron = " · ".join(w["cron"]) or w["modo"]
    if "error" in h:
        sub, pct = "sin dato (límite de la API de GitHub)", 0
    elif esp:
        sub = f"{h.get('total_7d', 0)} de {esp} esperadas · {h.get('fallos', 0)} fallo(s)"
        pct = min(100, round(100 * h.get("total_7d", 0) / esp))
    else:
        n = h.get("total_7d", 0)
        sub, pct = (w["modo"] if not n else f"{n} ejecución(es) a mano"), 0
    if h.get("antigua"):
        sub += " · medida antes"
    ult = h.get("ultimo")
    if ult and ult["conclusion"] == "failure":
        sub += f" · ÚLTIMA FALLÓ hace {ult['hace_h']} h"
    lento = f" · ⏱ {h['min_medios']:.0f} min" if h.get("min_medios") and h["min_medios"] >= 5 else ""
    nombre = html.escape(w["nombre"].replace(" (sin IA)", "").replace(" (RSS, sin IA)", "")[:32])
    barra = f'<div class=bar><i style="width:{pct}%"></i></div>'
    return (f'<div class="w {sem}"><div class=wt><b>{nombre}</b>{"<em>IA</em>" if w["ia"] else ""}</div>{barra}'
            f'<div class=sm>{html.escape(sub)}</div><div class=cr>{html.escape(cron)}{lento}</div></div>')


def _hace(h):
    if h is None:
        return "sin pasada medida"
    return f"hace {h*60:.0f} min" if h < 1 else f"hace {h:.0f} h" if h < 48 else f"hace {h/24:.0f} d"


def pagina(d, auto_refresco=0):
    """Página interactiva completa (plantilla sala_plantilla.html). Con auto_refresco>0 se pide datos.json de nuevo cada minuto."""
    import json, os
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sala_plantilla.html")
    t = open(ruta, encoding="utf8").read()
    datos = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
    t = t.replace("/*DATOS*/null", datos, 1).replace("/*VIVO*/false", "true" if auto_refresco else "false", 1)
    return t


def render(d):
    ws = sorted(d["workflows"], key=lambda w: ("rojo", "amarillo", "verde", "gris").index(w["semaforo"]))
    prog = [w for w in ws if w["modo"] == "programado"]
    n = {s: sum(1 for w in prog if w["semaforo"] == s) for s in ("verde", "amarillo", "rojo")}
    gris = sum(1 for w in ws if w["modo"] != "programado")
    b = d.get("bots_ia", {})
    tok7 = sum(v.get("entrada_7d", 0) + v.get("salida_7d", 0) for v in b.values())
    prog_s = {}
    for s in d.get("sesiones") or []:
        if s["tarea"].startswith("tarea programada"):
            a = prog_s.setdefault(s["tarea"][17:], dict(e=0, sa=0, ce=0, cl=0))
            a["e"] += 1
            a["sa"] += s["salida"]
            a["ce"] += s["cache_esc"]
            a["cl"] += s["cache_lec"]
    sesprog = sum(v["e"] for v in prog_s.values())
    cache = sum(v["cl"] for v in prog_s.values()) / max(1, sum(v["cl"] + v["ce"] for v in prog_s.values()))

    avisos = ""
    rojos = [w for w in ws if w["semaforo"] == "rojo"]
    if rojos:
        avisos = '<div class=av><b>🔴 Revisa:</b> ' + ", ".join(html.escape(w["nombre"]) for w in rojos) + "</div>"
    if d["cola"].get("bots_con_problema"):
        avisos += '<div class=av><b>Bots con problema:</b> ' + html.escape("; ".join(d["cola"]["bots_con_problema"])) + "</div>"

    tar = d.get("tareas", [])
    nt = {e: sum(1 for t in tar if t["estado"] == e) for e in ("verde", "amarillo", "rojo", "gris")}
    for t in tar:
        if t["estado"] in ("rojo", "amarillo"):
            avisos += f'<div class=av><b>{"🔴" if t["estado"]=="rojo" else "🟡"} Tarea programada {html.escape(t["titulo"])}</b> · {html.escape(t["cuando"])} · última {_hace(t["hace_h"])}</div>'
    for f_ in d.get("fuentes", []):
        if f_["estado"] in ("rojo", "amarillo"):
            avisos += f'<div class=av><b>{"🔴" if f_["estado"]=="rojo" else "🟡"} Datos sin llegar: {html.escape(f_["nombre"])}</b> · último cambio {_hace(f_.get("horas"))} (se espera cada {f_.get("umbral_h")} h)</div>'
    pg = d.get("pages", {})
    if pg.get("estado") == "rojo":
        avisos += f'<div class=av><b>🔴 Despliegue de Pages:</b> {html.escape(str(pg.get("status")))}</div>'
    kpi_ses = (f'<div class="kc g"><small>Tareas programadas · 14 días</small><b>{sesprog}</b><span>ejecuciones medidas · {cache:.0%} del contexto leído de caché</span></div>'
               if prog_s else '<div class="kc g"><small>Tareas programadas</small><b>—</b><span>activa «Incluir sesiones» y vuelve a medir</span></div>')
    k = (f'<div class=k><div class="kc{" r" if n["rojo"] else ""}"><small>Workflows sanos</small><b>{n["verde"]} / {len(prog)}</b>'
         f'<span>programados · {n["rojo"]} en rojo · {gris} a mano o pausados</span></div>'
         f'<div class="kc{" a" if nt["amarillo"] or nt["rojo"] else ""}"><small>Tareas programadas a tiempo</small><b>{nt["verde"]} / {len(tar) - nt["gris"] if tar else 0}</b><span>{nt["amarillo"]} con retraso · {nt["rojo"]} sin correr · {nt["gris"]} sin pasada medida</span></div>'
         f'<div class="kc g"><small>Bots con IA · 7 días</small><b>{_fm(tok7)}</b><span>tokens de entrada + salida</span></div>{kpi_ses}</div>')

    tarjetas = "".join(_tarjeta(w) for w in ws)
    mx = max([v.get("entrada_30d", 0) + v.get("salida_30d", 0) for v in b.values()] + [1])
    bots = "".join(
        f'<div class=br><span>{html.escape(k_)}</span><div class=tr><i class=e style="width:{100*v.get("entrada_30d",0)/mx:.1f}%"></i>'
        f'<i class=s style="width:{100*v.get("salida_30d",0)/mx:.1f}%"></i></div>'
        f'<u>{_fm(v.get("entrada_30d",0))} entra · {_fm(v.get("salida_30d",0))} sale · {v.get("llamadas_30d",0)} llamadas</u></div>'
        for k_, v in sorted(b.items(), key=lambda kv: -kv[1].get("entrada_30d", 0)))
    top = sorted(prog_s.items(), key=lambda kv: -(kv[1]["ce"] + kv[1]["sa"]))[:9]
    mx2 = max([v["ce"] for _, v in top] + [1])
    barras_t = "".join(
        f'<div class=br><span>{html.escape(k_.split("-")[0].upper() + " " + k_.split("-", 1)[-1][:24])}</span><div class=tr>'
        f'<i class=s style="width:{100*v["ce"]/mx2:.1f}%"></i></div><u>{v["e"]}× · {_fm(v["ce"]/v["e"])} de contexto nuevo por ejecución</u></div>'
        for k_, v in top) or '<div class=lg>Sin sesiones medidas todavía.</div>'
    fr = d.get("frescura", {}).get("resumen", {})
    tot = max(1, sum(fr.values()))
    fb = "".join(f'<i class={c} style="width:{100*fr.get(c,0)/tot:.1f}%">{fr.get(c,0) or ""}</i>' for c in ("verde", "amarillo", "rojo", "gris"))
    viejas = "".join(f'<span class=chip>{html.escape(i["archivo"].replace(".json", ""))} · {i["dias"]} d</span>' for i in d.get("frescura", {}).get("mas_viejas", [])[:8])
    cola = "".join(f'<span class=chip>{html.escape(c["id"])} {html.escape(c["titulo"][:38])}</span>' for c in d["cola"].get("pendientes", [])) or '<span class=lg>Sin pendientes.</span>'

    tareas_html = "".join(
        f'<div class="t {t["estado"]}"><b>{html.escape(t["titulo"])}</b><span>{html.escape(t["cuando"])} · {_hace(t["hace_h"])}</span></div>' for t in tar)
    fuentes_html = "".join(
        f'<div class="f {x["estado"]}"><b>{html.escape(x["nombre"])}</b><span>{html.escape(x["texto"]) if "texto" in x else _hace(x["horas"]) + " · se espera cada " + str(x["umbral_h"]) + " h"}</span></div>'
        for x in d.get("fuentes", []))
    return (f'<!doctype html><meta charset=utf8><style>{ESTILO}</style>'
            f'<div class=sub>Solo para ti · tokens, sin precios · medido {d["generado"]} UTC · {len(ws)} workflows</div>{avisos}{k}'
            f'<h2>Workflows <span class=lg>barra = ejecuciones reales frente a las esperadas en 7 días</span></h2><div class=g21>{tarjetas}</div>'
            f'<h2>Tareas programadas de Claude ({len(tar)}) <span class=lg>verde = corrió cuando tocaba · se mide con tus sesiones locales ({html.escape(d.get("sesiones_origen","sin dato"))})</span></h2>'
            f'<div class=g26>{tareas_html}</div>'
            f'<h2>Datos que llegan <span class=lg>último cambio de cada archivo · Pages: {html.escape(str(pg.get("status","?")))} {_hace(pg.get("horas"))}</span></h2>'
            f'<div class=fu>{fuentes_html}</div>'
            f'<div class=cols><div><h2>Bots con IA · 30 días <span class=lg>🟦 entrada · 🟧 salida</span></h2><div class=pn>{bots}</div>'
            f'<h2>Frescura de las capas de datos</h2><div class=pn><div class=fb>{fb}</div>{viejas}</div></div>'
            f'<div><h2>Tareas programadas con más contexto nuevo <span class=lg>14 días</span></h2><div class=pn>{barras_t}</div>'
            f'<h2>Cola de research</h2><div class=pn>{cola}</div></div></div>')
