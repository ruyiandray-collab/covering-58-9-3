"""Local obstructions for 9 points in a plane of order 7. Pure Python 3.9+."""
from math import comb
import json


def certify(method):
    """For fewer than four triples all lines meet the set in at most 3 points."""
    if method not in ("parity", "tangent", "pairs"):
        raise ValueError("unknown branch")
    q, n = 7, 57
    demand = comb(n, 3) - n * comb(q + 1, 3)
    exterior = n - (q + 2)
    loads = [(3 * q + (q - 2)) * t for t in range(4)]
    excluded, evidence = [], {}
    for t, count in enumerate(loads):
        spare = count - exterior
        if spare < 0:
            excluded.append(t)
            evidence[str(t)] = {"missing": -spare}
            continue
        odd = 4 * t
        if method == "tangent" and t == 2:
            # A point on just one of the two 3-secants has exactly one tangent.
            # All but two odd lines meet that tangent outside the set.
            required = odd - 2
            if spare < required:
                excluded.append(t)
                evidence[str(t)] = {"exterior_excess": spare, "needed_on_tangent": required}
        if method == "pairs" and t == 2:
            # The two 3-secants can meet either outside or inside.
            inside = max(s * comb(4, 2) + (6 - 2 * s) * comb(2, 2) for s in (0, 1))
            outside = comb(spare + 1, 2)  # convex maximum by concentrating the excess
            if inside + outside < comb(odd, 2):
                excluded.append(t)
                evidence[str(t)] = {"inside": inside, "outside": outside, "needed": comb(odd, 2)}
        if t not in excluded:
            break
    h = len(excluded)
    capacity = comb(q + 2, 3) - h
    return {"method": method, "floor": h, "excluded": excluded,
            "exterior_incidence": loads, "reason": evidence,
            "bound": min(n + (demand + capacity - 1) // capacity, (58 * 59 + 8) // 9)}


def witness():
    """Affine (x,y) -> 7x+y, slope infinity points 49..55, vertical point 56."""
    p = 7
    lines = [[p * x + (m * x + b) % p for x in range(p)] + [49 + m]
             for m in range(p) for b in range(p)]
    lines.extend([p * x + y for y in range(p)] + [56] for x in range(p))
    lines.append(list(range(49, 57)))
    nine = [p * x + x * x % p for x in range(p)] + [49, 56]
    return lines, nine


if __name__ == "__main__":
    print(json.dumps({"methods": [certify(s) for s in ("parity", "tangent", "pairs")],
                      "selected": "tangent", "witness": sorted(witness()[1])}, indent=2))
