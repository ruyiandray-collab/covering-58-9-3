"""Separate arithmetic and adversarial checks for the proof in paper/.
Uses integer enumeration, occupancy DP and exact row elimination. No network.
It does not prove the classification theorem or search for coverings."""
from itertools import combinations_with_replacement, permutations, combinations
from fractions import Fraction
import json


def choose3(n):
    return n * (n-1) * (n-2) // 6


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def first(xs, p):
    return next(t for t in xs if p(t))


def odd_intersections():
    # With two 3-secants, the exterior intersection counts are odd and sum
    # to 52. Exhaust integer histograms rather than using convexity.
    outside=[]
    for d7 in range(1 + 4//6):
        for d5 in range(1 + 4//4):
            for d3 in range(1 + 4//2):
                d1=48-d7-d5-d3
                if d1+3*d3+5*d5+7*d7 == 52:
                    outside.append(d3*3+d5*10+d7*21)
    # Two distinct triples in the selected set share 0 or 1 point.
    inside=[(6-2*c)+6*c for c in (0,1)]
    return max(inside)+max(outside)


def degree_cases():
    possible={}
    for r in range(10):
        possible[r]=[]
        for f in range(59-r):
            left=58-r-f
            slots=379*9-57*r-59*f
            if (left == 0 and slots == 0) or (left > 0 and slots >= 60*left):
                possible[r].append(f)
    return {str(k):min(a) for k,a in possible.items() if a}


def disjoint_pairs():
    masks={0}
    for i,j in combinations(range(9),2):
        pair=(1<<i)|(1<<j)
        masks |= {m|pair for m in masks if not m&pair}
    return len(masks),max(m.bit_count() for m in masks)


def price():
    # The line has 6 further spots after p,z. One row using j of them
    # costs at least max(0, choose3(j+2)-3) units of block surplus.
    # Find the minimum total cost for all possible counts of that pair.
    costs={0:0}
    result={}
    for number in range(1,52):
        nxt={}
        for current,value in costs.items():
            for j in range(7):
                total=current+j
                candidate=value+max(0,choose3(j+2)-3)
                if total not in nxt or candidate<nxt[total]:
                    nxt[total]=candidate
        costs=nxt
        e=number-7
        if e>=0:
            result[e]=costs.get(7*e)
    return result


def rank(a):
    mat=[list(map(Fraction,row)) for row in a]
    r=0
    for j in range(len(mat[0])):
        i=next((k for k in range(r,len(mat)) if mat[k][j]),None)
        if i is None:
            continue
        mat[i],mat[r]=mat[r],mat[i]
        pivot=mat[r][j]
        mat[r]=[x/pivot for x in mat[r]]
        for k in range(r+1,len(mat)):
            v=mat[k][j]
            if v:
                mat[k]=[x-v*y for x,y in zip(mat[k],mat[r])]
        r+=1
    return r


def reduced_rank(hs):
    # For y in ker M^T write s_i for each group sum, s for the total.
    # Low entries give 7*y_p=s_i-s. On the high entries the system
    # (8I+R)y=(s_i-s)1 has unique solution (s_i-s)/15 by max norm.
    # Hence s_i=(105-8*h_i)(s_i-s)/105. Group sums determine y.
    return rank([[ (8*h if j==i else 0) + 105-8*h for j in range(8)]
                 for i,h in enumerate(hs)])


def check():
    require(26 < 48 <= 52, "odd secants")
    odd=odd_intersections()
    require(odd<28, "two 3-secants not excluded")
    ratios=[len({pow(b,-1,7)*a % 7 for a,b in zip(range(1,7),p)})
            for p in permutations(range(1,7))]
    require(len(ratios)==720 and max(ratios)<6, "three internal points survived")
    # Count directly in the complement of a pencil.
    # Each noncollinear triple arises from 57*56 ordered pairs and
    # 49 choices off their common line, with 6 orderings.
    nrem=57*56*49//6
    require(nrem==26068, "demand")
    def capacity(b,root,p):
        return 56*(root-57)+(b-root)*(84-p)
    old=first(range(57,500),lambda b:capacity(b,57,2)>=nrem)
    mins=[first(range(x,500),lambda b:capacity(b,x,3)>=nrem) for x in (57,58)]
    mins.append(first(range(1,500),lambda b:b*9>=58*59))
    require(mins==[379,380,381], "unaccounted branch")
    budget=capacity(379,57,3)-nrem
    require(budget==14, "budget")
    excess=379*choose3(9)-choose3(58)
    mask_count,maximum=disjoint_pairs()
    require(maximum<9 and excess>9*budget, "all nine regular")
    degrees=degree_cases()
    pool=min(x for r,x in degrees.items() if int(r)<9)
    costs=price()
    highprice=min(x for e,x in costs.items() if e>=2 and x is not None)
    require(highprice==5 and costs[1]==0, "occupancy")
    # A noncollinear extra triple can spoil at most 3 points.
    # If a clean point has a pair excess >=2, it must use at least
    # highprice units of surplus. Each unit can touch only 9 points.
    spoiled=[3*u + 9*(budget-u)//highprice for u in range(budget+1)]
    require(pool>max(spoiled), "no guaranteed point")
    high=51*8-56*7
    # The upper bound 1 on pair excess gives row sums 7 on the high
    # vertices. Their on-group weights are symmetric integers, so 7*h is
    # even. Also check the larger family allowing odd h.
    available=[h for h in combinations_with_replacement(range(8),8) if sum(h)==high]
    dims={h:8-reduced_rank(h) for h in available}
    even=[h for h in dims if all(a%2==0 for a in h)]
    require(max(dims.values())<56-51, "dependency counterexample")
    # Negative controls at boundaries. Each proposed shortcut must fail.
    mistaken={
      "parity_alone_rules_out_two": 52<48,
      "at_most_four_distinct_slopes": max(ratios)<=4,
      "degree_58_fits_379": capacity(379,58,3)>=nrem,
      "basic_capacity_alone_rules_out_379": capacity(379,57,3)<nrem,
      "near_pair_with_e2_costs_six": costs[2]>=6,
      "42_points_suffice_for_clean_selection": 42>max(spoiled),
      "rank_at_least_53": 56-max(dims.values())>=53,
      "dropping_global_sum_still_suffices": 56-max(h.count(0) for h in available)>51,
      "all_pairs_disjoint_cover_nine": maximum==9,
      "all_degree_59_fits_380": 380*9>=58*59}
    require(not any(mistaken.values()),"failed negative control")
    return {"case":[58,9,3],"old_floor":old,"branch_minima":mins,
        "floor":min(mins[0]+1,*mins[1:]),"odd_count_cap":odd,
        "fail_closed":len(mistaken),"further_test":{
          "permutations":len(ratios),"max_distinct_ratios":max(ratios),
          "even_masks":mask_count,"min_degree_59":degrees,
          "price_at_e2":costs[2],"spoiled_by_U":spoiled,"pool":pool,
          "relaxed_profiles":len(available),"even_profiles":len(even),
          "largest_kernel":max(dims.values()),"minimum_required_kernel":56-51,
          "nullities_even":[dims[h] for h in even]}}


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
