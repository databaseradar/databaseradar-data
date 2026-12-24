#!/usr/bin/env python3
"""Check that the DatabaseRadar Wikidata items still point at the Zenodo record.

Logs in with a bot password (WIKIDATA_BOT_USERNAME, WIKIDATA_BOT_PASSWORD) and reads
the dataset item. It fails if the login fails or if the DOI or Zenodo ID on Wikidata
differs from the Zenodo record in CITATION.cff. It does not edit anything.
"""
import http.cookiejar, json, os, re, sys, urllib.parse, urllib.request

API = "https://www.wikidata.org/w/api.php"
ITEM = "Q142542864"           # DatabaseRadar open data
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "databaseradar-data-sync/1.0 (https://databaseradar.com)"

jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))

def api(method, **params):
    params["format"] = "json"
    if method == "GET":
        url = API + "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
    else:
        req = urllib.request.Request(API, data=urllib.parse.urlencode(params).encode(),
                                     headers={"User-Agent": UA})
    with opener.open(req, timeout=60) as r:
        return json.loads(r.read())

def login():
    user, pw = os.environ.get("WIKIDATA_BOT_USERNAME"), os.environ.get("WIKIDATA_BOT_PASSWORD")
    if not user or not pw:
        sys.exit("::error::WIKIDATA_BOT_USERNAME or WIKIDATA_BOT_PASSWORD is missing.")
    token = api("GET", action="query", meta="tokens", type="login")["query"]["tokens"]["logintoken"]
    res = api("POST", action="login", lgname=user, lgpassword=pw, lgtoken=token)
    if res.get("login", {}).get("result") != "Success":
        sys.exit(f"::error::Wikidata login failed: {res.get('login', {}).get('reason', res)}")

def claim_values(entity, prop):
    out = []
    for c in entity.get("claims", {}).get(prop, []):
        v = c.get("mainsnak", {}).get("datavalue", {}).get("value")
        if isinstance(v, dict):
            v = v.get("id", v)
        out.append(str(v).upper() if isinstance(v, str) else str(v))
    return out

def main():
    cff = open(os.path.join(ROOT, "CITATION.cff"), encoding="utf-8").read()
    doi = re.search(r"^doi:\s*(\S+)", cff, re.M).group(1).upper()
    zenodo_id = doi.rsplit(".", 1)[-1]
    login()
    entity = api("GET", action="wbgetentities", ids=ITEM, props="claims")["entities"][ITEM]
    dois, zids = claim_values(entity, "P356"), claim_values(entity, "P4901")
    problems = []
    if doi not in dois:
        problems.append(f"DOI on Wikidata is {dois}, expected {doi}")
    if zenodo_id not in zids:
        problems.append(f"Zenodo ID on Wikidata is {zids}, expected {zenodo_id}")
    if problems:
        sys.exit("::error::" + "; ".join(problems))
    print(f"Wikidata {ITEM} matches Zenodo {zenodo_id}.")

if __name__ == "__main__":
    main()
