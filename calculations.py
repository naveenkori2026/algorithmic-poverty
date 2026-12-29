"""Reproduce the structural risk scores from the accompanying research CSV.
Run: python calculations.py [path/to/algorithmic_poverty_data.csv]
Requires Python 3.10+ and only the standard library.
"""
import csv
import math
import sys
from decimal import Decimal, ROUND_HALF_UP, localcontext
from fractions import Fraction
from pathlib import Path


SPECS = {
    "equal": ("poverty_8_30_pct", Fraction(1, 2)),
    "poverty_one_third": ("poverty_8_30_pct", Fraction(1, 3)),
    "poverty_two_thirds": ("poverty_8_30_pct", Fraction(2, 3)),
    "3_00": ("poverty_3_00_pct", Fraction(1, 2)),
    "4_20": ("poverty_4_20_pct", Fraction(1, 2)),
}


def rank(value, values):
    """Descending competition rank; exact ties share a rank."""
    return 1 + sum(other > value for other in values)


def display(value):
    with localcontext() as ctx:
        ctx.prec = 40
        return str((Decimal(value.numerator) / Decimal(value.denominator))
                   .quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def pearson(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    dx, dy = [v - mx for v in x], [v - my for v in y]
    return sum(a * b for a, b in zip(dx, dy)) / math.sqrt(
        sum(a * a for a in dx) * sum(b * b for b in dy))


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name(
        "algorithmic_poverty_data.csv")
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    if len(rows) != 21 or len({r["iso3"] for r in rows}) != 21:
        raise ValueError("Expected 21 distinct economies in the study sample.")
    p = [Fraction(r["poverty_8_30_pct"]) for r in rows]
    q = [100 - Fraction(r["internet_users_pct"]) for r in rows]
    scores = {name: [w * Fraction(r[col]) + (1-w)*v
                     for r, v in zip(rows, q)]
              for name, (col, w) in SPECS.items()}
    tol = Fraction("0.000000000001")
    errors = []
    for i, r in enumerate(rows):
        expected = {"internet_exclusion_pct": q[i],
                    "illustrative_overlap_lower": max(0, p[i] + q[i] - 100),
                    "illustrative_overlap_upper": min(p[i], q[i])}
        for name, values in scores.items():
            expected["risk_" + name] = values[i]
            expected["rank_" + name] = rank(values[i], values)
        for col, value in expected.items():
            if abs(Fraction(r[col]) - value) > tol:
                errors.append(f"{r['iso3']}: {col}")
    if errors:
        raise ValueError("Stored calculations disagree: " + ", ".join(errors))
    print(f"Verified all derived scores, ranks and illustrative bounds for {len(rows)} economies.")
    print("\nEconomy | " + " | ".join(SPECS))
    for i, r in enumerate(rows):
        print(r["economy"] + " | " + " | ".join(
            f"{display(v[i])} ({rank(v[i], v)})" for v in scores.values()))
    base = scores["equal"]
    india = next(i for i, r in enumerate(rows) if r["iso3"] == "IND")
    top = [i for i, r in enumerate(rows) if r["gdp_2025_top10_rank"]]
    print("\nHighest score among the ten largest GDP economies:")
    for name, vals in scores.items():
        highest = max(vals[i] for i in top)
        print(name + ": " + ", ".join(rows[i]["economy"] for i in top if vals[i] == highest))
    print("\nBaseline sensitivity to the age of poverty observations:")
    for year in (2021, 2022, 2023):
        included = [i for i, r in enumerate(rows) if int(r["poverty_year"]) >= year]
        vals = [base[i] for i in included]
        print(f"{year} onward: India rank {rank(base[india], vals)} of {len(vals)}")
    print("\nPearson correlations (selected sample, unrounded inputs):")
    print(f"Poverty vs internet exclusion: {pearson(p, q):.3f}")
    print(f"Baseline score vs poverty: {pearson(base, p):.3f}")
    print(f"Baseline score vs internet exclusion: {pearson(base, q):.3f}")
    print("\nThese calculations describe structural barriers, not AI poverty prevalence or causation.")


if __name__ == "__main__":
    main()
