"""Build US meat, poultry and fish per person from two USDA ERS files in archive/.

archive/red-meat-poultry-and-fish.csv
    Food Availability (Per Capita) Data System, red meat, poultry and fish,
    https://www.ers.usda.gov/media/5363/red-meat-poultry-and-fish.csv
    -> data/per-person.csv, 1909-2021 (boneless weight)
archive/meat-supply-disappearance.csv
    Livestock and Meat Domestic Data, machine-readable files (zip),
    https://www.ers.usda.gov/media/5539/livestock-domestic-data-machine-readable-files.zip
    -> data/per-person.csv, the years after 2021 (boneless retail weight)

Run: python3 scripts/build.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(name):
    with open(ROOT / "archive" / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def num(v):
    v = (v or "").strip()
    return None if v in ("", "NA") else float(v)


def fmt(v):
    return "" if v is None else f"{v:.2f}"


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


COLS = ["beef", "veal", "pork", "lamb", "chicken", "turkey", "fish_shellfish", "red_meat", "poultry", "total"]


def food_availability():
    """1909-2021, boneless weight, from the Food Availability Data System."""
    attrs = {
        "beef": "Red meat-Beef-Pounds",
        "veal": "Red meat-Veal-Pounds",
        "pork": "Red meat-Pork-Pounds",
        "lamb": "Red meat-Lamb-Pounds",
        "chicken": "Poultry-Chicken-Pounds",
        "turkey": "Poultry-Turkey-Pounds",
        "fish_shellfish": "Fish and shellfish-Pounds",
        "red_meat": "Red meat-Total-Pounds",
        "poultry": "Poultry-Total-Pounds",
        "total": "Total-Pounds",
    }
    table = "Red meat, poultry, and fish (boneless weight): Per capita availability"
    vals = {}
    for r in read("red-meat-poultry-and-fish.csv"):
        if r["Commodity"] == table:
            vals[(int(r["Year"]), r["Attribute"])] = num(r["Value"])
    out = {}
    for y in sorted({y for y, _ in vals}):
        row = {c: vals.get((y, attrs[c])) for c in COLS}
        # Fish is blank for 2020-21 and USDA's total then leaves it out: blank
        # the total too so it doesn't read as a fall of 18 lb.
        if row["fish_shellfish"] is None:
            row["total"] = None
        assert all(row[c] is not None for c in COLS if c not in ("fish_shellfish", "total")), y
        out[y] = row
    assert min(out) == 1909 and max(out) >= 2021, (min(out), max(out))
    return out


def disappearance(after):
    """1970 on, boneless retail weight, from Livestock and Meat Domestic Data.
    Used only for years after the food availability series ends: its broiler
    figures for 1993-94 and poultry totals for 1995-99 don't add up."""
    names = {"Beef": "beef", "Veal": "veal", "Pork": "pork", "Lamb and mutton": "lamb",
             "Broiler": "broilers", "Other chicken": "other_chicken", "Turkey": "turkey",
             "Total red meat": "red_meat", "Total poultry": "poultry"}
    vals = {}
    for r in read("meat-supply-disappearance.csv"):
        if (r["attribute_desc"] == "Disappearance Per Capita"
                and r["unit_desc"] == "Boneless retail weight, pounds"
                and r["timeperiod_desc"] == "Yr Jan-Dec" and r["commodity_desc"] in names):
            vals.setdefault(int(r["year_id"]), {})[names[r["commodity_desc"]]] = num(r["amount"])
    out = {}
    for y, v in vals.items():
        if y <= after:
            continue
        row = {c: v.get(c) for c in ("beef", "veal", "pork", "lamb", "turkey", "red_meat", "poultry")}
        row["chicken"] = v["broilers"] + v["other_chicken"]
        row["fish_shellfish"] = row["total"] = None
        # Parts must add up to the totals, or the year is not used.
        assert abs(row["beef"] + row["veal"] + row["pork"] + row["lamb"] - row["red_meat"]) < 0.05, y
        assert abs(row["chicken"] + row["turkey"] - row["poultry"]) < 0.05, y
        out[y] = row
    return out


if __name__ == "__main__":
    fa = food_availability()
    dis = disappearance(max(fa))
    rows = [[y] + [fmt(fa[y][c]) for c in COLS] + ["food-availability"] for y in sorted(fa)]
    later = sorted(dis)
    assert later and later[0] == max(fa) + 1, later
    rows += [[y] + [fmt(dis[y][c]) for c in COLS] + ["meat-disappearance"] for y in later]
    write("per-person.csv", ["year"] + COLS + ["source"], rows)
    print(f"{len(rows)} rows, {rows[0][0]}-{rows[-1][0]} ({len(later)} years from the disappearance series)")
