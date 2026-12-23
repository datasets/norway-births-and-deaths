"""Build data/norway-population-changes.csv from archive/05803.json: one row per year since 1735.
    python3 scripts/build.py        (standard library only)
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Statistics Norway's code: (its label, our column)
COLS = {
    "Personer": ("Population 1 January", "population"), "Levendefodte": ("Livebirths, total", "births"),
    "Levendefodte2": ("Livebirths out of wedlock", "births_outside_marriage"), "Dodfodte": ("Late fetal deaths", "stillbirths"),
    "Dode": ("Death, total", "deaths"), "Dode2": ("Death under 1 year", "infant_deaths"),
    "InngEkteskap": ("Marriages contracted", "marriages"), "Skilsmisse": ("Divorces", "divorces"),
    "Innflyttinger": ("In-migration", "immigration"), "Utflyttinger": ("Emigration", "emigration"),
    "Levendef3": ("Livebirth (per 1000)", "ssb_birth_rate"), "Dode3": ("Death (per 1000)", "ssb_death_rate"),
    "AbsTilvekst": ("Population increase, absolute figures", "population_change"), "Tilvekst": ("Population increase (per cent)", "change_pct"),
}
OUT = ["births", "deaths", "births_per_1000", "deaths_per_1000", "births_outside_marriage", "stillbirths", "infant_deaths", "marriages",
       "divorces", "immigration", "emigration", "population_change"]


def stop(msg):
    raise SystemExit("build: " + msg)


d = json.load(open(ROOT / "archive" / "05803.json"))
if d["id"] != ["ContentsCode", "Tid"]:
    stop(f"the table's dimensions changed: {d['id']}")
cat = d["dimension"]["ContentsCode"]["category"]
if cat["label"] != {k: v[0] for k, v in COLS.items()}:
    stop(f"the measures changed: {cat['label']}")
if "Before 1816 estimated mean population" not in " ".join(cat["note"]["Personer"]):
    stop("the note on the population before 1816 changed")
tid = d["dimension"]["Tid"]["category"]["index"]
years = [int(y) for y in sorted(tid, key=tid.get)]
if years != list(range(1735, years[-1] + 1)) or years[-1] < 2026:
    stop("years are missing")
n = len(years)
if d["size"] != [len(COLS), n] or len(d["value"]) != len(COLS) * n:
    stop("the table's size changed")
src = {y: {COLS[c][1]: d["value"][j * n + i] for c, j in cat["index"].items()} for i, y in enumerate(years)}

rows = []
for y in years:
    r = src[y]
    for k, v in r.items():
        if v == 0:
            # The source shows 0 marriages and divorces for 2021-2023 and 2025. Its tables 05713 and 05693 have figures for those
            # years, so 0 here means "not entered". A 0 in any other column would need a look before it goes out.
            if k in ("marriages", "divorces") and y >= 2021:
                r[k] = None
            else:
                stop(f"{y}: {k} is 0")
        elif v is not None and v < 0 and k not in ("population_change", "change_pct"):
            stop(f"{y}: {k} is {v}")
    if r["population"] is None:
        stop(f"{y}: no population")
    last = y == years[-1]
    if not last and (r["births"] is None or r["deaths"] is None):
        stop(f"{y}: no births or deaths")
    nxt = src.get(y + 1, {}).get("population")
    if y < 1816:
        start, mean = None, r["population"]
    else:
        start, mean = r["population"], (r["population"] + nxt) / 2 if nxt else None
        if nxt and r["population_change"] != nxt - start:
            stop(f"{y}: the population change doesn't match the populations")
    for k in ("birth", "death"):
        v = r[k + "s"]
        rate = 1000 * v / mean if v is not None and mean else None
        r[k + "s_per_1000"] = None if rate is None else f"{rate:.2f}"
        # Statistics Norway's own rates use slightly different averages in some years, by up to 0.09.
        if rate is not None and abs(rate - r["ssb_" + k + "_rate"]) > 0.15:
            stop(f"{y}: {k} rate {rate:.2f}, Statistics Norway has {r['ssb_' + k + '_rate']}")
    for part, whole in (("births_outside_marriage", "births"), ("infant_deaths", "deaths")):
        if r[part] is not None and r[part] >= r[whole]:
            stop(f"{y}: {part} is more than {whole}")
    rows.append([y, start, None if mean is None else int(mean + 0.5), *(r[k] for k in OUT)])

(ROOT / "data").mkdir(exist_ok=True)
with open(ROOT / "data" / "norway-population-changes.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "population_1_january", "population_average", *OUT])
    w.writerows(["" if v is None else v for v in r] for r in rows)
print("norway-population-changes.csv", len(rows))
