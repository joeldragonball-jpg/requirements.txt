#!/usr/bin/env python3
"""Biblioteca de fotos por tema (Wikimedia Commons) -> docs/orbita/img/t/ y docs/orbita/img/tema.json.
Cada tema tiene consultas; se eligen hasta 2 fotos horizontales, nítidas, no logos/mapas.
Reanudable: no vuelve a bajar lo que ya está. Uso: python scripts/construir_fotos_tema.py"""
import json, re, sys, time, urllib.parse, urllib.request, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'docs' / 'orbita' / 'img' / 't'
IDX = RAIZ / 'docs' / 'orbita' / 'img' / 'tema.json'
UA = {'User-Agent': 'OrbitaPersonal/1.0 (proyecto personal de seguimiento; fotos de Wikimedia Commons)'}

# slug: (etiqueta, [consultas])
TEMAS = {
 'petroleo': ('Petróleo', ['oil tanker at sea', 'oil refinery', 'oil pumpjack sunset']),
 'gas': ('Gas natural', ['LNG carrier ship', 'natural gas pipeline']),
 'oro': ('Oro', ['gold bars bullion', 'gold ingots']),
 'chips': ('Semiconductores', ['semiconductor wafer', 'TSMC fab clean room', 'integrated circuit chip closeup', 'microchip circuit board macro', 'computer processor CPU']),
 'bolsa': ('Bolsa', ['New York Stock Exchange trading floor', 'Wall Street Broad Street', 'stock exchange building', 'stock market trading screen', 'Frankfurt Stock Exchange trading floor', 'Tokyo Stock Exchange']),
 'ormuz': ('Estrecho de Ormuz', ['Strait of Hormuz tanker', 'Persian Gulf oil tanker']),
 'petrolero': ('Petrolero', ['oil tanker ship', 'supertanker VLCC at sea', 'crude oil tanker vessel', 'LNG carrier ship']),
 'ormuz_sat': ('Estrecho de Ormuz (satélite)', ['Strait of Hormuz astronaut photograph', 'Strait of Hormuz NASA satellite', 'Persian Gulf from space Musandam', 'Hormuz ISS photo', 'Persian Gulf Landsat', 'Iran coast Bandar Abbas port']),
 'buque': ('Buque de carga', ['bulk carrier ship at sea', 'cargo ship at sea', 'ship entering port']),
 'puerto': ('Transporte marítimo', ['container ship at sea', 'container terminal port cranes']),
 'comercio': ('Comercio y aranceles', ['shipping containers stacked port', 'container port aerial']),
 'inflacion': ('Precios', ['supermarket shelves', 'grocery store produce']),
 'vivienda': ('Vivienda', ['apartment buildings residential skyline', 'housing construction cranes']),
 'solar': ('Energía solar', ['solar farm photovoltaic', 'solar power plant', 'solar panels roof']),
 'eolica': ('Energía eólica', ['wind farm offshore turbines', 'wind turbines landscape', 'wind turbines sunset']),
 'nuclear': ('Energía nuclear', ['nuclear power plant cooling towers', 'nuclear power station', 'nuclear plant']),
 'cobre': ('Metales y minería', ['copper mine open pit', 'lithium brine evaporation ponds']),
 'trigo': ('Alimentos y fertilizantes', ['wheat field harvest', 'combine harvester field']),
 'datacenter': ('Centros de datos e IA', ['data center server racks', 'server room corridor', 'data center']),
 'pagos': ('Pagos', ['credit card payment terminal', 'contactless payment', 'credit cards payment', 'point of sale terminal shop']),
 'china': ('China', ['Shanghai Pudong skyline', 'Beijing Forbidden City']),
 'japon': ('Japón', ['Tokyo skyline', 'Tokyo Shibuya crossing', 'Tokyo Tower', 'Mount Fuji and Tokyo']),
 'india': ('India', ['Mumbai skyline', 'New Delhi India Gate', 'India Gate', 'Taj Mahal Agra']),
 'rusia': ('Rusia', ['Moscow Kremlin', 'Saint Basil Cathedral Moscow', 'Red Square Moscow', 'Moscow skyline']),
 'ucrania': ('Ucrania', ['Kyiv Maidan Nezalezhnosti', 'Kyiv skyline', 'Ukraine landscape city']),
 'iran': ('Irán', ['Tehran Milad tower', 'Azadi Tower Tehran', 'Tehran skyline', 'Isfahan Naqsh-e Jahan Square']),
 'israel': ('Israel', ['Jerusalem skyline', 'Tel Aviv skyline', 'Israel Tel Aviv beach skyline']),
 'ue': ('Unión Europea', ['European Parliament Strasbourg', 'Berlaymont building Brussels']),
 'londres': ('Reino Unido', ['Palace of Westminster London', 'City of London skyline']),
 'madrid': ('España', ['Madrid Gran Via', 'Congreso de los Diputados Madrid', 'Madrid skyline']),
 'washington': ('EE. UU.', ['United States Capitol building', 'White House north lawn', 'US Capitol Washington DC', 'Lincoln Memorial']),
 'brasil': ('Brasil', ['Brasília National Congress', 'Sao Paulo skyline', 'Rio de Janeiro skyline', 'Brasilia Esplanada']),
 'singapur': ('Singapur', ['Singapore Marina Bay skyline', 'Singapore skyline', 'Singapore Gardens by the Bay']),
 'corea': ('Corea del Sur', ['Seoul skyline night', 'Seoul Gyeongbokgung', 'Seoul cityscape']),
 'militar': ('Defensa', ['warship at sea navy destroyer', 'fighter jet takeoff']),
 'diplomacia': ('Cumbres y diplomacia', ['summit meeting conference table flags', 'United Nations General Assembly hall', 'conference hall delegates', 'G20 summit']),
 'cripto': ('Cripto', ['bitcoin physical coin', 'cryptocurrency mining rig', 'bitcoin', 'cryptocurrency coins']),
 'banco': ('Bancos', ['bank building facade columns', 'central bank building', 'Federal Reserve building Washington', 'bank vault']),
 'trabajo': ('Empleo', ['office workers open plan office', 'job fair crowd']),
}


def api(params):
    q = urllib.parse.urlencode(dict(params, format='json'))
    r = urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?' + q, headers=UA), timeout=40)
    return json.loads(r.read().decode('utf8'))


def mejores(q):
    j = api({'action': 'query', 'generator': 'search', 'gsrnamespace': 6, 'gsrsearch': q + ' filetype:bitmap', 'gsrlimit': 14,
             'prop': 'imageinfo', 'iiprop': 'url|size|mime|extmetadata', 'iiurlwidth': 500})
    pgs = sorted((j.get('query', {}).get('pages', {})).values(), key=lambda p: p.get('index', 99))
    res = []
    for p in pgs:
        ii = (p.get('imageinfo') or [{}])[0]
        t = p.get('title', '')
        if ii.get('mime') != 'image/jpeg' or not ii.get('thumburl'): continue
        w, h = ii.get('width', 0), ii.get('height', 0)
        if w < 1000 or h == 0 or not (1.2 <= w / h <= 2.6): continue
        if re.search(r'map|logo|diagram|flag|drawing|stamp|poster|painting|model|chart|graph|screenshot|cartoon|interior|portrait', t, re.I): continue
        md = ii.get('extmetadata', {})
        lic = (md.get('LicenseShortName') or {}).get('value', '')
        if not re.search(r'CC|public domain|PD', lic, re.I): continue
        aut = re.sub('<[^>]+>', '', (md.get('Artist') or {}).get('value', ''))[:60]
        res.append({'u': ii['thumburl'], 't': t.replace('File:', ''), 'a': aut, 'l': lic})
    return res


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    idx = json.loads(IDX.read_text(encoding='utf8')) if IDX.exists() else {}
    for slug, (et, qs) in TEMAS.items():
        cur = idx.get(slug, {'et': et, 'fotos': []})
        if len(cur['fotos']) >= 4: continue
        vistos = {f['t'] for f in cur['fotos']}
        for q in qs:
            if len(cur['fotos']) >= 4: break
            try:
                cand = mejores(q)
            except Exception as e:
                print('fallo búsqueda', q, str(e)[:50], flush=True); time.sleep(5); continue
            time.sleep(1)
            for c in cand:
                if c['t'] in vistos: continue
                fn = f"{slug}-{len(cur['fotos'])+1}.jpg"
                try:
                    data = urllib.request.urlopen(urllib.request.Request(c['u'], headers=UA), timeout=40).read()
                except Exception as e:
                    print('no baja', c['t'][:40], str(e)[:30], flush=True); time.sleep(6); continue
                (OUT / fn).write_bytes(data); vistos.add(c['t'])
                cur['fotos'].append({'f': fn, 't': c['t'], 'a': c['a'], 'l': c['l']})
                print('ok', slug, c['t'][:60], flush=True)
                time.sleep(1.5)
                break
        idx[slug] = cur
        IDX.write_text(json.dumps(idx, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
    print(sum(len(v['fotos']) for v in idx.values()), 'fotos', flush=True)


if __name__ == '__main__':
    main()
