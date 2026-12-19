"""Busca/descarga una foto concreta de Wikimedia Commons para una noticia.
  buscar:   python scripts/foto_noticia.py -q "Bank of Japan headquarters"
  bajar:    python scripts/foto_noticia.py -d "File:Titulo.jpg" -m "texto de la noticia (minusculas, fragmento)" -n slug
Guarda en docs/orbita/img/n/ y anota en docs/orbita/img/n/indice.json (campo m = fragmento a casar)."""
import sys,json,re,argparse,urllib.request,urllib.parse,pathlib,time
R=pathlib.Path(__file__).resolve().parent.parent/'docs/orbita/img/n'
UA={'User-Agent':'OrbitaBot/1.0 (proyecto personal; fotos con licencia libre)'}
def api(**p):
    p.update(format='json',action='query')
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for i in range(8):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
            if 'error' not in r: return r
            time.sleep(8)
            continue
        except Exception as e:
            time.sleep(3*(i+1))
    return {}
ap=argparse.ArgumentParser();ap.add_argument('-q');ap.add_argument('-d');ap.add_argument('-m');ap.add_argument('-n')
a=ap.parse_args()
if a.q:
    j=api(generator='search',gsrsearch=a.q+' filetype:bitmap',gsrnamespace=6,gsrlimit=10,prop='imageinfo',iiprop='size|extmetadata',iiurlwidth=300)
    for p in sorted((j.get('query',{}).get('pages',{})).values(),key=lambda x:x.get('index',0)):
        ii=p['imageinfo'][0];print(p['title'],ii['width'],'x',ii['height'],'|',re.sub('<.*?>','',ii['extmetadata'].get('LicenseShortName',{}).get('value','')))
if a.d:
    j=api(titles=a.d,prop='imageinfo',iiprop='extmetadata|url',iiurlwidth=1000)
    p=list(j['query']['pages'].values())[0];ii=p['imageinfo'][0];md=ii['extmetadata']
    au=re.sub('<.*?>','',md.get('Artist',{}).get('value','')).strip()[:40]
    lic=re.sub('<.*?>','',md.get('LicenseShortName',{}).get('value',''))
    req=urllib.request.Request(ii['thumburl'],headers=UA);data=urllib.request.urlopen(req,timeout=60).read()
    R.mkdir(parents=True,exist_ok=True);f=a.n+'.jpg';(R/f).write_bytes(data)
    ix=json.load(open(R/'indice.json',encoding='utf8'));ix=[x for x in ix if x['f']!=f]
    ix.append({'m':a.m.lower(),'f':f,'c':a.d.replace('File:','')[:50],'a':au+(' · '+lic if lic else '')});json.dump(ix,open(R/'indice.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print('ok',f,len(data)//1024,'KB',au,lic)
