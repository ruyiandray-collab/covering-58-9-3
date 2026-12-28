# What the checks establish

The routines test the finite calculations in [the note](../paper/proof.md). They do not produce a covering or certify every logical step of the proof. Run the complete check from the repository root with Python 3.10 or later.

~~~sh
python -I -B -X utf8 verify.py
~~~

No network connection, package installation or random seed is needed. The script compares computed values with [expected.json](expected.json) and checks agreement between the two approaches.

## Local geometry

[secants.py](secants.py) compares three arguments for a nine-point set. The incidence count alone forces at least two collinear triples. The tangent argument and the count of pairs of odd secants both force at least three.

For the second argument, suppose there are two trisecants and no longer secant. There would be eight odd secants. Their 28 pairwise intersections, counted with multiplicity, contribute at most 10 at the selected points. Indeed, the trisecants share at most one point. If they share one, it contributes six pairs, and four other points contribute one pair each. If they share none, six points contribute one pair each. The exterior points have four excess incidences in total. Concentrating all four at one point gives an upper bound of ten more pairs. Thus at most 20 of the 28 intersections could be accounted for.

A local example attaining three uses the seven points on $y=x^2$ over the field of order seven, together with the horizontal and vertical points at infinity. Each of the three nonzero square values yields one horizontal trisecant. The check constructs all 57 lines and checks every pair of points and every pair of lines. Attaining this local bound says nothing about attaining the covering number.

## Two calculations for 379

[bounds.py](bounds.py) checks the capacity branches, selection of the second point, the cost of excess pair multiplicity and the positivity factors in the [Chinese proof](../paper/proof.zh.md). In particular, a point pair of excess two would need at least five units of local surplus. The selected point has at most two.

[countercheck.py](countercheck.py) takes a different route. It counts ordered noncollinear triples and enumerates the $6!$ arrangements of the nonzero second coordinates in the three-vertex argument. It also tracks all obtainable unions of disjoint pairs of nine regular points.

For the second point it computes the minimum cost of assigning $7e$ positions across $7+e$ columns. A column using $j$ other members of the group costs at least $\max(0,\binom{j+2}{3}-3)$. The dynamic program considers all $0\le e\le44$ and $0\le j\le6$. For each split $S+U=14$, at most $3U+\lfloor9S/5\rfloor$ points could be unsuitable. The maximum is 42, fewer than the 45 available.

For the rank step it enumerates 120 nondecreasing lists of eight integers in the range zero through seven with sum 16. It solves the reduced group-sum equations using exact rational elimination. An optional parity constraint leaves ten lists. In both families, the largest possible dimension of the solution space is four. The program also checks ten deliberately false intermediate claims.

Both implementations were produced in the same AI-assisted workflow. They are cross-checks of the calculation, and no independent human review is claimed.

## 中文复验说明

程序先检查七阶平面上一个达到局部下界的九点例子，再比较两种计数路径。第一种检查各点分摊的余量和正定性系数。第二种枚举 720 个坐标排列、15 种余量分配、120 种放宽的分组类型，用有理数消元重算秩的限制，并检查 10 个故意设错的对照。七阶平面唯一性是引用的已知定理。完整的数学推理见[中文证明](../paper/proof.zh.md)。
