#!/usr/bin/env python3
"""Descarga miniaturas de Wikipedia (títulos EXACTOS, sin búsqueda) a docs/orbita/img/ y escribe img/index.json.
Así la Órbita no depende de Wikipedia desde el navegador (límite 429) y la imagen es la de la persona/entidad exacta.
Uso: python scripts/construir_imagenes.py   (solo red hacia wikipedia.org / upload.wikimedia.org; sin claves)."""
import json, re, sys, time, unicodedata, urllib.parse, urllib.request, pathlib, hashlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
EXP = RAIZ / 'explorador'
OUT = RAIZ / 'docs' / 'orbita' / 'img'
UA = {'User-Agent': 'OrbitaPersonal/1.0 (proyecto personal de seguimiento; imagenes de Wikipedia)'}

# Nombres cuyo artículo homónimo es OTRA cosa: título correcto (Wikipedia en inglés) o None = sin foto propia
# (se guarda {'f': None, 'x': 1} y la Órbita pinta las iniciales en vez de buscar a otro con el mismo nombre).
ALIAS = {
    'John Williams': 'John C. Williams (economist)', 'French Hill': 'French Hill (politician)', 'Ferdinand Marcos': 'Bongbong Marcos',
    'Andrew Bailey': 'Andrew Bailey (banker)', 'David Solomon': 'David M. Solomon', 'Reino Unido': 'United Kingdom', 'EE. UU.': 'United States',
    'Abdelfatah al Sisi': 'Abdel Fattah el-Sisi', 'Carlos III': 'Charles III', 'Mohammed Aljadaan': 'Mohammed Al-Jadaan',
    'Príncipe Abdulaziz bin Salman': 'Abdulaziz bin Salman Al Saud', 'Banco de la Reserva de Australia': 'Reserve Bank of Australia',
    'Banco de la Reserva de la India': 'Reserve Bank of India', 'Banco de México': 'Bank of Mexico', 'Jane Street Group': 'Jane Street Capital', 'Daniel Katz': 'Dan Katz',
    'David Martínez': None, 'Umar Farooq': None, 'George Chen': None, 'Juan Ayuso': None, 'John Jackson': None, 'Paxos': None,
    'Travis Hill': None, 'Jonathan Gould': None, 'David Schwartz': None,
    # 26-dic: grafías españolas y nombres con sigla que Wikipedia no resuelve sola
    'Kassym-Jomart Tokáyev': 'Kassym-Jomart Tokayev', 'Sadyr Japárov': 'Sadyr Japarov', 'Emomali Rahmón': 'Emomali Rahmon',
    'Serdar Berdimuhamédov': 'Serdar Berdimuhamedow', 'Shavkat Mirziyóyev': 'Shavkat Mirziyoyev',
    'Lorie Logan': 'Lorie K. Logan', 'Michael Waltz': 'Mike Waltz', 'Jack Smith': 'Jack Smith (lawyer)',
    'Banco Popular de China (PBoC)': "People's Bank of China", 'Banco Nacional Suizo (SNB)': 'Swiss National Bank',
    'Banco de Corea (BoK)': 'Bank of Korea', 'Autoridad Monetaria de Singapur (MAS)': 'Monetary Authority of Singapore',
    'Reserva Federal (Fed)': 'Federal Reserve', 'Banco Central Europeo / Eurosistema': 'European Central Bank',
    # 27-dic: «John Cochrane» a secas es un general de la guerra civil de EE. UU.; el de Voces es el economista (Hoover)
    'John Cochrane': 'John H. Cochrane', 'Andréa M. Maechler': 'Andréa Maechler', 'Bruno Rodríguez': 'Bruno Rodríguez Parrilla',
    'Banco de México (Banxico)': 'Bank of Mexico', 'Banco de la Reserva de Australia (RBA)': 'Reserve Bank of Australia',
    'Banco de la Reserva de la India (RBI)': 'Reserve Bank of India', 'Autoridad Monetaria de Hong Kong (HKMA)': 'Hong Kong Monetary Authority',
    'Banco Central de los Emiratos (CBUAE)': 'Central Bank of the United Arab Emirates',
}

def norm(t):
    t = unicodedata.normalize('NFD', str(t).lower())
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in t if unicodedata.category(c) != 'Mn')).strip()

def limpia(n):
    n = re.sub(r'\s*[\(\[].*$', '', str(n)).strip()
    n = re.split(r'\s*[,;·]\s*| y | con ', n)[0].strip()
    return n

def persona(n):
    return bool(re.match(r"^[A-ZÁÉÍÓÚÑ][\w.'’-]+(\s+(de|del|la|van|von|bin|al|el|[A-ZÁÉÍÓÚÑ][\w.'’-]*)){1,3}$", n)) and len(n.split()) <= 4

def cands():
    c = {}  # nombre -> (tamaño)
    # entidades de vistas.html (pares regex -> título)
    s = (EXP / 'vistas.html').read_text(encoding='utf8')
    for nom in ('const ENT=[', 'const ENT2=['):
        i = s.index(nom); j = s.index('\n', i)
        for t in re.findall(r"/[a-z]*,'([^']+)'\]", s[i:j]):
            c[t] = 500
    # voces
    v = json.loads((EXP / 'voces.json').read_text(encoding='utf8'))
    for x in v.get('voces', []):
        n = limpia(x.get('quien', ''))
        if persona(n): c.setdefault(n, 250)
    # dirigentes de bancos (incluye mandatos pasados)
    b = json.loads((EXP / 'bancos-centrales.json').read_text(encoding='utf8'))
    for bk in b.get('bancos', []):
        for d in bk.get('dirigentes', []) + bk.get('dirigentes_anteriores', []):
            n = limpia(d.get('nombre', ''))
            if n: c.setdefault(n, 250)
        c.setdefault(bk.get('nombre', ''), 500)
    # jefes de gobierno
    p = json.loads((EXP / 'paises.json').read_text(encoding='utf8'))
    def rec(o):
        if isinstance(o, dict):
            for k, val in o.items():
                if k in ('jefe_gobierno', 'jefe_estado') and isinstance(val, str):
                    n = limpia(val)
                    if persona(n): c.setdefault(n, 250)
                else: rec(val)
        elif isinstance(o, list):
            for x in o: rec(x)
    rec(p)
    # cumbres: participantes y declarantes
    cu = json.loads((EXP / 'cumbres.json').read_text(encoding='utf8'))
    for z in cu.get('cumbres', []) + cu.get('proximas', []):
        for q in z.get('participantes', []) or []:
            n = limpia(q)
            if persona(n): c.setdefault(n, 250)
        for d in z.get('declaraciones', []) or []:
            n = limpia(d.get('quien', ''))
            if persona(n): c.setdefault(n, 250)
    # extra manual: figuras que salen en titulares
    for n in ['Donald Trump', 'Jerome Powell', 'Christine Lagarde', 'Vladimir Putin', 'Xi Jinping', 'Volodymyr Zelenskyy',
              'Narendra Modi', 'Pedro Sánchez', 'Ursula von der Leyen', 'Mark Rutte', 'António Guterres', 'Kristalina Georgieva',
              'Scott Bessent', 'Paul S. Atkins', 'Michael S. Selig', 'Gary Gensler', 'Brad Garlinghouse', 'David Schwartz', 'Elon Musk', 'Larry Fink', 'Andrew Bailey (banker)', 'Lisa Murkowski',
              'James Carville', 'Blake Miguez', 'Cayetana Álvarez de Toledo', 'Catherine Pollard']:
        c.setdefault(n, 250)
    for n in ALIAS:
        c.setdefault(n, 500 if re.match(r'Banco|Reino|EE|Jane', n) else 250)
    c.pop('', None)
    return c

def api(titulos, lang):
    q = urllib.parse.urlencode({'action': 'query', 'format': 'json', 'redirects': 1, 'titles': '|'.join(titulos),
                                'prop': 'pageimages|pageprops', 'piprop': 'thumbnail', 'pithumbsize': 500, 'ppprop': 'disambiguation'})
    r = urllib.request.urlopen(urllib.request.Request(f'https://{lang}.wikipedia.org/w/api.php?{q}', headers=UA), timeout=40)
    return json.loads(r.read().decode('utf8'))

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    idxp = OUT / 'index.json'
    idx = json.loads(idxp.read_text(encoding='utf8')) if idxp.exists() else {}
    cs = cands()
    for n, ti in ALIAS.items():  # corregir homónimos: fuera la imagen equivocada
        k = norm(n)
        if ti and idx.get(k, {}).get('a') == ti: continue
        idx.pop(k, None)
        for f in OUT.glob(hashlib.md5(k.encode()).hexdigest()[:10] + '.*'): f.unlink()
        if ti is None: idx[k] = {'f': None, 'x': 1}
    for n in cs:  # reconciliar con ficheros ya bajados
        h = hashlib.md5(norm(n).encode()).hexdigest()[:10]
        for f in OUT.glob(h + '.*'):
            idx.setdefault(norm(n), {'f': f.name, 't': n, 'l': 'en'})
    pend = [n for n in cs if norm(n) not in idx]
    print(len(cs), 'candidatos;', len(pend), 'nuevos', file=sys.stderr)
    for lang in ('en', 'es'):
        falta = [n for n in pend if norm(n) not in idx and (lang == 'en' or n not in ALIAS)]
        for k in range(0, len(falta), 40):
            lote = falta[k:k + 40]
            try:
                j = api([ALIAS.get(n) or n for n in lote], lang)
            except Exception as e:
                print('fallo lote', lang, e, file=sys.stderr); time.sleep(3); continue
            print('lote', lang, k, len(lote), flush=True)
            q = j.get('query', {})
            alias = {}
            for m in q.get('normalized', []): alias[m['from']] = m['to']
            red = {m['from']: m['to'] for m in q.get('redirects', [])}
            pages = {p['title']: p for p in q.get('pages', {}).values()}
            for n in lote:
                t0 = ALIAS.get(n) or n; t = alias.get(t0, t0); t = red.get(t, t)
                pg = pages.get(t)
                if not pg or 'missing' in pg or 'pageprops' in pg or not pg.get('thumbnail'): continue
                th = pg['thumbnail']['source']
                tam = cs[n]
                if tam < 500:  # versión pequeña para caras
                    th = re.sub(r'/(\d+)px-', f'/{tam}px-', th)
                ext = (re.search(r'\.(jpe?g|png|gif|webp)(?:$|\?)', th, re.I) or [0, 'jpg'])[1].lower()
                fn = hashlib.md5(norm(n).encode()).hexdigest()[:10] + '.' + ext
                data = None
                for intento in range(2):
                    try:
                        data = urllib.request.urlopen(urllib.request.Request(th, headers=UA), timeout=40).read(); break
                    except Exception as e:
                        print('no baja', n, str(e)[:40], file=sys.stderr, flush=True); time.sleep(4)
                if data is None: continue
                (OUT / fn).write_bytes(data)
                print('ok', n, flush=True)
                idx[norm(n)] = {'f': fn, 't': pg['title'], 'l': lang, **({'a': ALIAS[n]} if n in ALIAS else {})}
                time.sleep(1.5)
            time.sleep(0.3)
        idxp.write_text(json.dumps(idx, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
    idxp.write_text(json.dumps(idx, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
    print(sum(1 for x in idx.values() if x.get('f')), 'imágenes en el índice', file=sys.stderr)

if __name__ == '__main__':
    main()
