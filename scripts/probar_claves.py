"""Prueba gratuita (sin IA) de las claves de congress.gov y Google Fact Check.
Solo imprime estado y recuentos; nunca la clave."""
import os, json, urllib.request as U, urllib.parse as P, urllib.error as E


def pedir(url):
    try:
        with U.urlopen(U.Request(url, headers={"User-Agent": "cartera-probar-claves"}), timeout=30) as r:
            return r.status, json.loads(r.read().decode("utf8"))
    except E.HTTPError as e:
        return e.code, {}
    except Exception as e:
        return 0, {"error": type(e).__name__}


k = os.environ.get("CONGRESS_API_KEY", "").strip()
if not k:
    print("congress.gov: sin clave en el entorno")
else:
    s, d = pedir("https://api.congress.gov/v3/bill?format=json&limit=3&sort=updateDate+desc&api_key=" + P.quote(k))
    b = d.get("bills", [])
    print("congress.gov: HTTP", s, "| proyectos devueltos:", len(b))
    for x in b[:3]:
        print("  -", x.get("updateDate"), x.get("type"), x.get("number"), (x.get("title") or "")[:90])

k = os.environ.get("GOOGLE_FACTCHECK_API_KEY", "").strip()
if not k:
    print("Fact Check: sin clave en el entorno")
else:
    s, d = pedir("https://factchecktools.googleapis.com/v1alpha1/claims:search?languageCode=es&query=" + P.quote("Bitcoin") + "&pageSize=3&key=" + P.quote(k))
    c = d.get("claims", [])
    print("Fact Check: HTTP", s, "| afirmaciones devueltas:", len(c))
    for x in c[:3]:
        r = (x.get("claimReview") or [{}])[0]
        print("  -", (x.get("text") or "")[:80], "|", (r.get("publisher") or {}).get("name"), "|", r.get("textualRating"))
