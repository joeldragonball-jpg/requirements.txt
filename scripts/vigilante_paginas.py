#!/usr/bin/env python3
"""Vigilante de páginas oficiales (sin IA, sin claves, solo biblioteca estándar).

Lee unas pocas páginas públicas clave (DTCC, BIS Agorá, BCE Pontes, Circle CCTP, XRPL, Chainlink CCIP; MAS BLOOM pendiente: su URL actual devuelve «Maintenance») y avisa de QUÉ CAMBIÓ,
no de que «algo cambió»: solo guarda los fragmentos de texto que mencionan nombres de redes o proyectos (XRP, Stellar, Solana, Canton...).
Así el ruido de menús y fechas no dispara avisos, y cuando una lista oficial añada o quite una red, queda anotado con fecha.

Reglas: verificación de certificados SIEMPRE activa; si una página responde 403/CAPTCHA/error se anota «bloqueada» y NO se reintenta ni se
evade (se conserva lo anterior); un solo intento por página y 1 s entre páginas; cliente identificado.
Salida: explorador/vigilante-paginas.json (la lee la rutina W22 y la pestaña de Cadenas si se enlaza).
Uso: python scripts/vigilante_paginas.py
"""
import hashlib, html as _html, json, re, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "explorador" / "vigilante-paginas.json"
UA = "cartera-github/1.0 (lectura de paginas publicas; sin IA)"
MAX_BYTES = 6_000_000
REDES = ["XRP", "XRPL", "Ripple", "RLUSD", "Stellar", "Solana", "Hedera", "Ethereum", "Canton", "Besu", "Linea", "Avalanche", "Polygon", "Algorand", "Chainlink", "Circle"]

PAGINAS = [
    {"id": "dtcc-hub", "nombre": "DTCC · hub de tokenización", "url": "https://www.dtcc.com/products-and-services/digital-assets/tokenization/hub", "kw": REDES + ["multi-chain"], "modo": "crudo"},
    {"id": "dtcc-servicio", "nombre": "DTCC · página del servicio de tokenización (redes admitidas)", "url": "https://www.dtcc.com/products-and-services/digital-assets/tokenization", "kw": REDES + ["private blockchain", "Additional networks"], "modo": "crudo"},
    {"id": "bis-agora", "nombre": "BIS · Proyecto Agorá", "url": "https://www.bis.org/project/agora", "kw": REDES + ["real-value", "RVT", "central banks"]},
    {"id": "bce-pontes", "nombre": "BCE · Pontes", "url": "https://www.ecb.europa.eu/paym/target/pontes/html/index.en.html", "kw": REDES + ["participants", "Appia", "go-live"]},
    {"id": "swift-ledger", "nombre": "Swift · libro mayor en cadena (suele dar 403)", "url": "https://www.swift.com/payments/payment-innovation/blockchain-based-ledger", "kw": REDES + ["ledger", "banks"]},
    {"id": "circle-cctp", "nombre": "Circle · cadenas de CCTP", "url": "https://developers.circle.com/cctp/concepts/supported-chains-and-domains", "kw": REDES},
    {"id": "chainlink-ccip", "nombre": "Chainlink · redes de CCIP", "url": "https://docs.chain.link/ccip/supported-networks", "kw": ["XRP", "XRPL", "Stellar", "Solana", "Hedera", "Canton", "Besu"], "modo": "crudo"},
    {"id": "xrpl-enmiendas", "nombre": "XRPL · enmiendas conocidas (estado)", "url": "https://xrpl.org/resources/known-amendments", "kw": ["XLS-65", "XLS-66", "XLS-30", "Lending", "Vault", "MPT", "enabled", "voting"]},
]


class Texto(HTMLParser):
    SALTAR = {"script", "style", "noscript", "svg", "nav", "header", "footer", "form", "template"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.p, self.nodos, self.hondo = [], [], 0

    def handle_starttag(self, t, a):
        if t in self.SALTAR:
            self.hondo += 1

    def handle_endtag(self, t):
        if t in self.SALTAR and self.hondo:
            self.hondo -= 1

    def handle_data(self, d):
        if not self.hondo:
            s = re.sub(r"\s+", " ", d).strip()
            if len(s) >= 20:
                self.nodos.append(s)


def leer(url):
    rq = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        with urllib.request.urlopen(rq, timeout=25) as r:
            return r.status, r.read(MAX_BYTES).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # noqa: BLE001 - se anota y se sigue
        return 0, type(e).__name__


def fragmentos(html, kw):
    t = Texto()
    try:
        t.feed(html)
    except Exception:  # noqa: BLE001
        pass
    rx = re.compile("|".join(r"(?<![A-Za-z0-9])" + re.escape(k) + r"(?![A-Za-z0-9])" for k in kw), re.I)
    vistos, out = set(), []
    for n in t.nodos:
        if rx.search(n):
            f = n[:160]
            if f not in vistos:
                vistos.add(f)
                out.append(f)
    return out[:200]


def fragmentos_crudo(html, kw):
    """Para páginas cuyo texto viaja dentro de JSON/JS: contextos de ±50 caracteres alrededor de cada nombre, sin etiquetas."""
    rx = re.compile("|".join(r"(?<![A-Za-z0-9])" + re.escape(k) + r"(?![A-Za-z0-9])" for k in kw), re.I)
    html = re.sub(r"polygon\([^)]*\)|@keyframes[^{]*", " ", html)   # CSS: «polygon(...)» no es la red Polygon
    vistos, out = set(), []
    for m in rx.finditer(html):
        c = _html.unescape(re.sub(r"<[^>]+>", " ", html[max(0, m.start() - 50):m.end() + 50]))
        c = re.sub(r"\s+", " ", c).strip()
        if c not in vistos:
            vistos.add(c)
            out.append(c)
    return out[:200]


def conteo(frag, kw):
    return {k: sum(1 for f in frag if re.search(r"(?<![A-Za-z0-9])" + re.escape(k) + r"(?![A-Za-z0-9])", f, re.I)) for k in kw if k in REDES or k in ("XLS-65", "XLS-66")}


def main():
    hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    try:
        previo = json.loads(SALIDA.read_text(encoding="utf-8"))
    except Exception:
        previo = {}
    ant = {p["id"]: p for p in previo.get("paginas", [])}
    paginas, cambios_hoy, fallos = [], [], []
    for cfg in PAGINAS:
        p = ant.get(cfg["id"], {})
        code, html = leer(cfg["url"])
        nuevo = {"id": cfg["id"], "nombre": cfg["nombre"], "url": cfg["url"]}
        if code != 200 or not html:
            nuevo.update({k: p.get(k) for k in ("fragmentos", "conteo", "huella", "primera_lectura", "ultimo_cambio", "cambios")})
            nuevo.update({"estado": "bloqueada" if code in (401, 403, 429) else "error", "http": code, "ultima_lectura_ok": p.get("ultima_lectura_ok"), "ultimo_intento": hoy})
            fallos.append("%s (%s)" % (cfg["id"], code))
        else:
            fr = (fragmentos_crudo if cfg.get("modo") == "crudo" else fragmentos)(html, cfg["kw"])
            h = hashlib.sha1("\n".join(sorted(fr)).encode("utf-8")).hexdigest()[:12]
            nuevo.update({"estado": "ok", "http": 200, "ultima_lectura_ok": hoy, "ultimo_intento": hoy, "primera_lectura": p.get("primera_lectura") or hoy,
                          "fragmentos": fr, "huella": h, "conteo": conteo(fr, cfg["kw"]), "cambios": list(p.get("cambios") or []), "ultimo_cambio": p.get("ultimo_cambio")})
            if p.get("huella") and p["huella"] != h:
                viejo = set(p.get("fragmentos") or [])
                add = [f for f in fr if f not in viejo][:10]
                quit_ = [f for f in (p.get("fragmentos") or []) if f not in set(fr)][:10]
                if add or quit_:
                    c = {"fecha": hoy, "anadidos": add, "quitados": quit_}
                    nuevo["cambios"] = ([c] + nuevo["cambios"])[:10]
                    nuevo["ultimo_cambio"] = hoy
                    cambios_hoy.append({"id": cfg["id"], "nombre": cfg["nombre"], "fecha": hoy, "anadidos": add, "quitados": quit_})
        paginas.append(nuevo)
        time.sleep(1)
    out = {"leido": hoy, "nivel": "S",
           "nota": "Vigilante sin IA: solo guarda fragmentos de texto que mencionan redes o proyectos. Un cambio aquí es una PISTA para leer la página oficial, no un hecho en sí. Páginas bloqueadas (403) no se evaden.",
           "cambios_recientes": (cambios_hoy + [c for c in (previo.get("cambios_recientes") or []) if c.get("fecha") != hoy])[:20],
           "fallos_hoy": fallos, "paginas": paginas}
    SALIDA.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("vigilante: %d páginas, %d con cambios hoy, fallos: %s" % (len(paginas), len(cambios_hoy), ", ".join(fallos) or "ninguno"))
    for c in cambios_hoy:
        print("  CAMBIO", c["id"], "+%d -%d" % (len(c["anadidos"]), len(c["quitados"])))


if __name__ == "__main__":
    sys.exit(main())
