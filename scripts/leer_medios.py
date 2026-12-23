"""Titulares de las últimas 30 h de grandes medios, por sus canales abiertos (RSS). Sin IA, sin claves y sin saltarse ningún antibot.
Uso:  python scripts/leer_medios.py
Solo imprime titulares: para usar un dato hay que abrir y leer el artículo. Probado el 23-dic-2026: CNN tiene sus canales abandonados."""
import urllib.request,re,html,xml.etree.ElementTree as ET,email.utils,datetime
F={"BBC negocios":"https://feeds.bbci.co.uk/news/business/rss.xml","BBC mundo":"https://feeds.bbci.co.uk/news/world/rss.xml",
"Fox economía":"https://moxie.foxbusiness.com/google-publisher/economy.xml","Fox política":"https://moxie.foxnews.com/google-publisher/politics.xml",
"CBC negocios":"https://www.cbc.ca/webfeed/rss/rss-business","CBC mundo":"https://www.cbc.ca/webfeed/rss/rss-world",
"CNBC":"https://www.cnbc.com/id/100003114/device/rss/rss.html","Al Jazeera":"https://www.aljazeera.com/xml/rss/all.xml","Nikkei Asia":"https://asia.nikkei.com/rss/feed/nar","DW":"https://rss.dw.com/rdf/rss-en-bus"}
now=datetime.datetime.now(datetime.timezone.utc)
for n,u in F.items():
    try:
        x=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"lector-rss-personal/1.0"}),timeout=25).read()
        r=ET.fromstring(x)
        items=[e for e in r.iter() if e.tag.split('}')[-1] in('item','entry')]
        out=[]
        for e in items:
            d={c.tag.split('}')[-1]:(c.text or '') for c in e}
            f=d.get('pubDate') or d.get('date') or d.get('updated') or ''
            try: t=email.utils.parsedate_to_datetime(f)
            except Exception:
                try:t=datetime.datetime.fromisoformat(f.replace('Z','+00:00'))
                except Exception:t=None
            if t and t.tzinfo is None:t=t.replace(tzinfo=datetime.timezone.utc)
            if t and (now-t).total_seconds()>30*3600: continue
            out.append((t.strftime('%d %H:%M') if t else '?', html.unescape(d.get('title','')).strip()[:150]))
        sin=sum(1 for a,_ in out if a=='?')
        print(f"=== {n}: {len(items)} entradas, {len(out)-sin} de las últimas 30 h"+(f" y {sin} sin fecha (pueden ser antiguas)" if sin else ""))
        for a,b in out[:14]: print(a,b)
    except Exception as ex:
        print(f"=== {n}: FALLO {type(ex).__name__} {str(ex)[:80]}")
