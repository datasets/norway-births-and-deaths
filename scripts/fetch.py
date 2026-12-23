"""Download Statistics Norway's table 05803: population and yearly changes since 1735.
    python3 scripts/fetch.py        (standard library only)

Writes archive/05803.json (JSON-stat, about 40 KB) and archive/sources.json.
The names, phone numbers and emails of the table's contact people are left out of the archived copy.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
URL = ("https://data.ssb.no/api/pxwebapi/v2/tables/05803/data?lang=en&valueCodes%5BTid%5D=*"
       "&valueCodes%5BContentsCode%5D=*&outputFormat=json-stat2")

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=60) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {e}")
        time.sleep(15 * attempt)
d = json.loads(body)
if len(d.get("value", [])) < 14 * 292:
    raise SystemExit("fetch: Statistics Norway returned fewer figures than expected")
d.get("extension", {}).pop("contact", None)
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "05803.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n")
(ARCHIVE / "sources.json").write_text(json.dumps({"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": [
    {"name": "05803.json", "url": URL, "bytes": len(body), "updatedBySource": d["updated"], "sha256": hashlib.sha256(body).hexdigest(),
     "note": "Size and hash are of the file as downloaded; the archived copy leaves out the contact people."}]}, indent=2) + "\n")
print(len(d["value"]), "figures, updated", d["updated"])
