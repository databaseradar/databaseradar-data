#!/usr/bin/env python3
"""Pull the open dataset from databaseradar.com and write it as per-record JSON and CSV."""
import csv, json, os, shutil, urllib.request

BASE = "https://databaseradar.com/open-data/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get(name):
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "databaseradar-data-sync"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def write(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

def table(path, cols, rows):
    j = lambda v: "|".join(map(str, v)) if isinstance(v, list) else ("" if v is None else v)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(cols)
        for r in rows: w.writerow([j(r.get(k)) for k in cols])

def main():
    dbs, cos, tax = get("databases.json"), get("companies.json"), get("taxonomy.json")
    if len(dbs) < 50 or len(cos) < 30:
        raise SystemExit(f"Refusing to sync a suspiciously small export: {len(dbs)} databases, {len(cos)} companies")
    for sub, recs in (("databases", dbs), ("companies", cos)):
        d = os.path.join(ROOT, sub)
        shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        for r in recs: write(os.path.join(d, r["slug"] + ".json"), r)
    write(os.path.join(ROOT, "taxonomy.json"), tax)
    table(os.path.join(ROOT, "databases.csv"),
          ["slug", "name", "company_slug", "categories", "tags", "status", "license", "open_source",
           "first_release_year", "latest_version", "latest_release_date", "deployment",
           "wire_compatibility", "query_languages", "written_in", "website", "github_repo",
           "wikidata", "last_verified", "profile_url"], dbs)
    for c in cos:
        hq = c.get("hq") or {}
        c["hq_city"], c["hq_country"] = hq.get("city"), hq.get("country")
    table(os.path.join(ROOT, "companies.csv"),
          ["slug", "name", "org_type", "ownership", "ticker", "parent_company_slug", "founded_year",
           "hq_city", "hq_country", "funding_total_usd", "products", "website", "last_verified", "profile_url"], cos)
    print(f"{len(dbs)} databases, {len(cos)} companies")

if __name__ == "__main__":
    main()
