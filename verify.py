"""Reproduce the numerical checks for Rui's note on C(58,9,3). Python >= 3.10."""
import json
import runpy
import sys
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHECKS = ROOT / "checks"


def require(test, message):
    if not test:
        raise ValueError(message)


def geometry(expected):
    module = runpy.run_path(str(CHECKS / "secants.py"))
    methods = [module["certify"](k) for k in ("parity", "tangent", "pairs")]
    require(methods == expected["methods"], "secant certificates disagree")
    require([r["floor"] for r in methods] == [2, 3, 3], "local floor")
    lines, points = module["witness"]()
    sets = [set(line) for line in lines]
    v = set.union(*sets)
    a = set(points)
    require(len(v) == len(lines) == 57, "plane order")
    require(len(a) == 9 and a <= v and sorted(a) == expected["witness"], "point set")
    require(all(len(line) == 8 for line in sets), "length of a line")
    require(all(len(p & q) == 1 for p, q in combinations(sets, 2)), "two lines")
    pairs = Counter(pair for line in sets for pair in combinations(sorted(line), 2))
    require(len(pairs) == comb(57, 2) and set(pairs.values()) == {1}, "two points")
    histogram = Counter(len(line & a) for line in sets)
    require(histogram == {0: 18, 1: 9, 2: 27, 3: 3}, "witness intersections")
    print("Geometry   57 lines, 1,596 pairs, 3 collinear triples in the witness")


def counting(expected):
    module = runpy.run_path(str(CHECKS / "bounds.py"))
    facts = module["certificate"]()
    require(facts == expected, "counting certificate disagrees")
    minima = [next(b for b in range(500) if not module["base_excluded"](b, d))
              for d in (57, 58, 59)]
    require(facts["branches"] == minima == [379, 380, 381], "degree cases")
    detail = facts["exclusion_379"]
    require(detail["rank_min"] > detail["columns"], "rank comparison")
    print("Counting   degree bounds 379, 380, 381 and surplus 14 at 379")
    return facts


def elimination(expected):
    module = runpy.run_path(str(CHECKS / "countercheck.py"))
    facts = module["check"]()
    require(facts == expected, "second certificate disagrees")
    d = facts["further_test"]
    require(d["largest_kernel"] < d["minimum_required_kernel"], "row dependencies")
    require(max(d["spoiled_by_U"]) < d["pool"], "point selection")
    require(facts["fail_closed"] == 10, "negative controls")
    print("Elimination   720 permutations, 15 surplus splits, 120 profiles, 10 controls")
    return facts


def main():
    require(sys.version_info >= (3, 10), "Python 3.10 or later required")
    require(__debug__, "Run with assertions enabled, without -O or -OO")
    expected = json.loads((CHECKS / "expected.json").read_text(encoding="utf-8"))
    geometry(expected["geometry"])
    first = counting(expected["counting"])
    second = elimination(expected["elimination"])
    require(first["branches"] == second["branch_minima"], "incompatible degree bounds")
    require(first["case"] == second["case"] == [58, 9, 3], "wrong problem")
    require(first["floor"] == second["floor"] == 380, "inconsistent conclusion")
    rank = 56 - second["further_test"]["largest_kernel"]
    require(rank == first["exclusion_379"]["rank_min"] == 52, "rank calculation")
    print("PASS   C(58,9,3) >= 380   |   379 would require rank >= 52 with 51 columns")
    print("These checks verify finite calculations. The mathematical reduction is in paper/.")


if __name__ == "__main__":
    main()
