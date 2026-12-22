#!/usr/bin/env python3
"""Publish the open dataset as a new version of the Zenodo record.

Needs ZENODO_TOKEN (deposit:write, deposit:actions) and ZENODO_DEPOSITION_ID
(the id of any existing version of the record). Zipped files are the same set
the Kaggle and Hugging Face mirrors receive.
"""
import json, os, shutil, tempfile, urllib.request, zipfile, datetime, sys

API = "https://zenodo.org/api/deposit/depositions"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = os.environ["ZENODO_TOKEN"]
DEP = os.environ["ZENODO_DEPOSITION_ID"]

def call(method, url, body=None, data=None, ctype="application/json"):
    headers = {"Authorization": f"Bearer {TOKEN}"}
    if body is not None:
        data = json.dumps(body).encode(); headers["Content-Type"] = ctype
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}

def build_zip(dst):
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for sub in ("databases", "companies"):
            for name in sorted(os.listdir(os.path.join(ROOT, sub))):
                z.write(os.path.join(ROOT, sub, name), f"{sub}/{name}")
        for f in ("databases.csv", "companies.csv", "taxonomy.json", "README.md", "LICENSE", "CITATION.cff"):
            z.write(os.path.join(ROOT, f), f)

def main():
    draft = call("POST", f"{API}/{DEP}/actions/newversion")["links"]["latest_draft"]
    d = call("GET", draft)
    for f in d.get("files", []):
        urllib.request.urlopen(urllib.request.Request(
            f"{API}/{d['id']}/files/{f['id']}", method="DELETE",
            headers={"Authorization": f"Bearer {TOKEN}"}), timeout=120).read()
    tmp = tempfile.mkdtemp()
    name = f"databaseradar-open-data-{datetime.date.today().isoformat()}.zip"
    path = os.path.join(tmp, name)
    build_zip(path)
    with open(path, "rb") as fh:
        urllib.request.urlopen(urllib.request.Request(
            d["links"]["bucket"] + "/" + name, data=fh.read(), method="PUT",
            headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/octet-stream"}),
            timeout=600).read()
    meta = d["metadata"]
    meta["publication_date"] = datetime.date.today().isoformat()
    meta["version"] = datetime.date.today().isoformat()
    call("PUT", d["links"]["self"], body={"metadata": meta})
    pub = call("POST", d["links"]["publish"])
    print("Published Zenodo version:", pub.get("doi"), pub.get("links", {}).get("record_html"))
    shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
