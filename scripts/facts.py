"""Print the figures quoted in README.md, the description and the charts, from data/.
    python3 scripts/facts.py
"""
import csv, pathlib

D = pathlib.Path(__file__).resolve().parent.parent / "data"
R = {int(r["year"]): {k: float(v) if v else None for k, v in r.items()} for r in csv.DictReader(open(D / "norway-population-changes.csv"))}
full = [y for y in R if R[y]["births"]]
g = lambda y, *k: (y, *(R[y][x] for x in k))
def rank(f, ys, n=4, top=True):
    return sorted(((round(f(R[y]), 2), y) for y in ys), reverse=top)[:n]
def has(k):
    return [y for y in R if R[y][k] is not None]
def gaps(k):
    h = has(k)
    return h[0], h[-1], "gaps", [y for y in range(h[0], h[-1]) if y not in h]
print("rows", len(R), "years", min(R), max(R), "last full year", max(full))
print("deaths above births", [g(y, "deaths", "births") for y in full if R[y]["deaths"] > R[y]["births"]])
print("death rate highest", rank(lambda r: r["deaths_per_1000"], full, 9), "lowest", rank(lambda r: r["deaths_per_1000"], full, 3, False))
print("1742: one in", round(1000 / R[1742]["deaths_per_1000"], 1), "1773: one in", round(1000 / R[1773]["deaths_per_1000"], 1))
print("death rate since 1814 highest", rank(lambda r: r["deaths_per_1000"], [y for y in full if y > 1813]), "since 1900", rank(lambda r: r["deaths_per_1000"], [y for y in full if y >= 1900]))
print("deaths, first year above 1773", next(g(y, "deaths", "population_average") for y in full if y > 1773 and R[y]["deaths"] > R[1773]["deaths"]), "1773", g(1773, "deaths", "births", "population_average"))
print("deaths most", rank(lambda r: r["deaths"], full), "1917-1919", [g(y, "deaths", "deaths_per_1000") for y in (1917, 1918, 1919)])
print("birth rate lowest", rank(lambda r: r["births_per_1000"], full, 4, False), "highest", rank(lambda r: r["births_per_1000"], full), "births most", rank(lambda r: r["births"], full))
print("population falls since 1816", [g(y, "population_1_january", "population_change", "emigration") for y in full if (R[y]["population_change"] or 0) < 0])
print("first and last population", g(1735, "population_average"), g(max(R), "population_1_january"))
rate = lambda k: lambda r: 1000 * r[k] / r["population_average"]
print("emigration per 1,000", rank(rate("emigration"), has("emigration")), "immigration per 1,000", rank(rate("immigration"), has("immigration")))
print("emigration", rank(lambda r: r["emigration"], has("emigration"), 2), "to 1950", rank(lambda r: r["emigration"], [y for y in has("emigration") if y < 1951]), "sum 1865-1930", sum(R[y]["emigration"] for y in range(1865, 1931)))
print("immigration", rank(lambda r: r["immigration"], has("immigration")), "last year more left than came", max(y for y in has("immigration") if R[y]["emigration"] > R[y]["immigration"]))
print("births less deaths, lowest since 1814", rank(lambda r: r["births"] - r["deaths"], [y for y in full if y >= 1814], 3, False))
inf = lambda r: 1000 * r["infant_deaths"] / r["births"]
print("infant deaths per 1,000 births, highest", rank(inf, has("infant_deaths")), "lowest", rank(inf, has("infant_deaths"), 2, False), "1900, 1950, last", [round(inf(R[y]), 1) for y in (1900, 1950, max(full))])
out = lambda r: 100 * r["births_outside_marriage"] / r["births"]
print("births outside marriage %, lowest", rank(out, has("births_outside_marriage"), 4, False), "highest", rank(out, has("births_outside_marriage"), 2), "1955, last", [round(out(R[y]), 1) for y in (1955, max(full))], "above half since", max(y for y in full if y < max(full) and (R[y]["births_outside_marriage"] or 0) / R[y]["births"] < .5) + 1)
for k in ("births_outside_marriage", "stillbirths", "infant_deaths", "marriages", "divorces", "immigration", "emigration", "population_change"):
    print("coverage", k, *gaps(k))
