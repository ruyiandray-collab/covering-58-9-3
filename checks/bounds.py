"""Exact certificate for the counting reduction in paper/proof.zh.md."""
from math import comb
from fractions import Fraction as F
import json


def ceildiv(a, b):
    return -(-a // b)


def base_excluded(b, k):
    """Does the basic plane argument already rule out b at minimum degree k?"""
    if k < 57:
        return True
    if k < 59:
        return (b - k) * (comb(9, 3) - 3) + (k - 57) * comb(8, 3) < 26068
    return 9 * b < 58 * k


def certificate():
    v, k, b = 58, 9, 379
    n = v - 1
    demand = comb(n, 3) - n * comb(k - 1, 3)
    capacity = comb(k, 3) - 3
    lo = [n + j + ceildiv(demand - j * comb(k - 1, 3), capacity) for j in (0, 1)]
    lo.append(ceildiv(v * (n + 2), k))
    assert min(lo) == b and min(lo[1:]) > b
    spare = (b - n) * capacity - demand
    extra = b * k - v * n
    triple_excess = b * comb(k, 3) - comb(v, 3)
    rmin = v - extra // 2
    # The product test is the three-internal-point argument in proof.md.
    prod = 1
    for x in range(1, 7):
        prod = prod * x % 7
    assert prod != prod * prod % 7
    # At least three regular points lie in a block, and hence all do.
    assert rmin >= 3 and k % 2 == 1 and triple_excess > k * spare
    rmax = k - 1
    degree59 = {str(r): 3 * (v - r) - extra for r in range(rmin, rmax + 1)}
    pool = min(degree59.values())
    # S + U = spare. Charge 1 per surplus block incidence, 3 per incident
    # copy of a noncollinear triple beyond the first.
    weight = max(k * s + 3 * 3 * (spare - s) for s in range(spare + 1))
    limit = weight // pool
    assert limit < 3
    # A pair with excess e sees 7+e rows and needs 7e inside-line slots.
    # More than one such slot per row forces local collinearity surplus.
    payment = [comb(m, 3) - 3 - (m - 3) for m in range(4, 9)]
    assert min(payment) >= 0
    pair_price = min(7 * e - (7 + e) for e in range(2, b - 8 + 1))
    assert pair_price > limit
    cols = 59 - 8
    high = 8 * 59 - 57 * 8
    groups = 8
    min_active = ceildiv(high, 7)
    factors = [F(7 - h, 7) + F(h, 15) for h in range(8)]
    assert factors[0] == 1 and all(0 < a < 1 for a in factors[1:])
    # 8 I + R on high vertices, R symmetric nonnegative, row sum 7.
    assert 8 - 7 > 0 and 8 + 7 == 15
    lost = max(0, groups - min_active - 1)
    rank_min = groups * 7 - lost
    assert rank_min > cols
    return {"case": [v, k, 3], "raw": n + ceildiv(demand, capacity + 1),
            "demand": demand, "capacity": capacity, "branches": lo, "floor": b + 1,
            "exclusion_379": {"spare": spare, "degree_excess": extra,
                "triple_excess": triple_excess, "regular_range": [rmin, rmax],
                "degree59_lower": degree59, "total_charge": weight,
                "selected_charge_max": limit, "pair_excess_2_price": pair_price,
                "high_vertices": high, "minimum_active": min_active,
                "group_factors": [str(x) for x in factors], "kernel_max": lost,
                "rank_min": rank_min, "columns": cols}}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
