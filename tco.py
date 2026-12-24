"""Ten-year street-light cost screen. Python 3.9+, MIT. CNY at constant prices."""
import csv
from math import isfinite

DEFAULT = dict(ns=35, ng=35, kit=1945, head=220, solar_site=1600, grid_site=1600,
               solar_om=40, grid_om=20, battery=600, years=(5,), wh=300,
               tariff=0.8, metres=1000, rate=85, connection=0, discount=5)


def model(**overrides):
    if overrides.keys() - DEFAULT.keys():
        raise ValueError("Unknown input")
    p = {**DEFAULT, **overrides}
    for key, x in p.items():
        if key == "years":
            if not isinstance(x, (tuple, list)) or any(type(y) != int or not 1 <= y <= 10 for y in x) or len(set(x)) != len(x):
                raise ValueError(key)
            continue
        cap = dict(ns=10000, ng=10000, discount=100, wh=10000, tariff=100, metres=1000000).get(key, 10000000)
        if type(x) not in (float, int) or not isfinite(x) or not 0 <= x <= cap:
            raise ValueError(key)
        if key in ('ns', 'ng') and (x < 1 or int(x) != x):
            raise ValueError(key)
    s, g = p["ns"], p["ng"]
    route = p["metres"] * p["rate"]
    energy = g * 365 * p["wh"] * p["tariff"] / 1000
    rows = []
    for y in range(11):
        solar = s * (p["kit"] + p["solar_site"] if not y else
                     p["solar_om"] + p["battery"] * (y in p["years"]))
        grid = (g * (p["head"] + p["grid_site"]) + route + p["connection"]
                if not y else g * p["grid_om"] + energy)
        factor = (1 + p["discount"] / 100) ** -y
        rows.append((y, solar, grid, solar * factor, grid * factor))
    a, b, c, d = (sum(r[i] for r in rows) for i in range(1, 5))
    return dict(solar=a, grid=b, solar_pv=c, grid_pv=d,
                route_tie=a-b+route, route_tie_pv=c-d+route), rows


if __name__ == "__main__":
    cases = dict(new={}, reuse=dict(metres=0), partial=dict(metres=700),
                 twice=dict(years=(4, 8)), none=dict(years=()), late=dict(years=(8,)),
                 extra=dict(ns=39), high_tariff=dict(tariff=1.2), lower_load=dict(wh=150),
                 reinforcement=dict(solar_site=2000), bulk_test=dict(head=320))
    with open("scenarios.csv", "w", newline="") as a, open("cashflows.csv", "w", newline="") as b:
        summary, detail = csv.writer(a), csv.writer(b)
        summary.writerow(["case", *DEFAULT, *model()[0]])
        detail.writerow(["case", "year", "solar", "grid", "solar_pv", "grid_pv"])
        for name, changes in cases.items():
            results, flows = model(**changes)
            p = {**DEFAULT, **changes}
            p["years"] = "/".join(map(str, p["years"])) or "none"
            summary.writerow([name, *p.values(), *[round(n, 6) for n in results.values()]])
            for y, *row in flows:
                detail.writerow([name, y, *[round(n, 6) for n in row]])
