# At least 380 blocks are needed to cover the triples of 58 points by 9-sets

**Rui** · 28 December 2026 · Version 1.0 · Not peer reviewed

[PDF](covering-58-9-3.pdf) · [LaTeX](covering-58-9-3.tex) · [中文证明](proof.zh.md) · [Checks](../checks/README.md)

**Theorem.** $C(58,9,3)\ge 380$. Repeated occurrences of a block are allowed and counted separately. This argument gives no matching construction.

## Background

[Rob Gardiner, §6](https://github.com/renidrag/covering/blob/main/coverings/q2-plus-q-plus-2-q-plus-2-3/proof.md) states the bound 375. The uniqueness of the plane of order seven and [Balister, Bollobás, Füredi and Thompson, Theorem 6](https://www.memphis.edu/msci/people/pbalistr/projectiveplane.pdf) already give the local estimate needed for 379 by duality. Indeed, their symmetric difference bound gives at least twelve odd secants of nine points. Two or fewer collinear triples would permit at most eight. We therefore take 379 as the stronger comparison. The key step below excludes equality through a second point and a rank obstruction.

## 1. Projective planes and capacity

Let $b$ denote the number of blocks in a covering of all triples of a 58-element set by 9-sets. Deleting $x$ from the blocks through it gives a pair covering of 57 points by 8-sets, called its link. The degree $d_x$ is at least $\binom{57}{2}/\binom{8}{2}=57$. At equality every pair in the link occurs exactly once. Each point of the link lies on eight lines. On a fixed line the eight points each account for seven other lines, so that line meets all 56 others exactly once. This is a projective plane of order seven. Call $x$ **regular** in this case. Every triple through a regular point occurs exactly once.

A link of size 58 contains a plane on deleting one occurrence, by the [Füredi](https://www.sciencedirect.com/science/article/pii/0012365X8990143X)–Sane deletion theorem. Here is a specialization of [Sane, Theorem 3.1](https://combinatorialpress.com/article/jcmcc/Volume%2009/vol-009-paper%2025.pdf). If two link blocks coincide, delete one. Otherwise let $H$ be the set of points of link degree greater than eight. All link degrees are at least eight, their total excess is eight, and pairs touching the complement of $H$ occur exactly once.

There is a link block $C$ disjoint from $H$. Otherwise the eight blocks through any ordinary point outside $H$ meet $H$ in disjoint nonempty sets. Thus $|H|=8$ and every block meeting its complement contains one point of $H$. Counting cross pairs gives $49\cdot8/7=56$ such blocks and two copies of $H$, a contradiction. Now 56 other blocks meet $C$. The one remaining block contains no ordinary point, since all eight blocks on any ordinary point outside $C$ must meet $C$. Hence this block is $H$, and its points have degree nine. For any $u\in H$, the eight blocks through $u$ other than $H$ must reach all 49 ordinary points. Some block $X$ contains $u$ and seven ordinary points. Other blocks meet it at most once and account for $8+7\cdot7=57$ incidences, so all meet it. For $v\in H$ distinct from $u$, seven of its nine blocks meet $X$ at the ordinary points, and two at $u$. All pairs in $H$ thus survive deletion of $H$.

For a set $A$ of nine points in any plane of order seven, let $t(A)$ count its collinear triples. We give a direct proof of $t(A)\ge3$. Four points on one line suffice, so assume no such line exists. Write $t=t(A)$. There are $t$ trisecants and $3t$ tangents, since the eight lines through any selected point split its eight companions, balancing tangents and trisecants there. Every exterior point is on an odd number of odd secants. There are $7(3t)+5t=26t$ exterior incidences on these lines and 48 exterior points, so $t\ge2$. If $t=2$, choose a selected point on just one trisecant. Its unique tangent meets the six odd secants avoiding that point outside $A$. At an exterior intersection on $d$ odd secants this uses $d-1$ incidences beyond the first. The total excess is only $52-48=4$, a contradiction.

The plane in a link leaves $N=\binom{57}{3}-57\binom{8}{3}=26068$ noncollinear triples to be covered. A block avoiding the root covers at most 81 of these. An extra block containing it covers at most 56. A point of degree 57 therefore forces $b\ge57+\lceil N/81\rceil=379$, and any point of degree 58 forces $b\ge58+\lceil(N-56)/81\rceil=380$. If all degrees are at least 59, summing degrees gives $b\ge\lceil58\cdot59/9\rceil=381$.

## 2. Restricting the regular points

Assume $b=379$. The degree-58 branch is excluded even if a point of degree 57 is also present. For each regular point $x$ let $\Pi_x$ denote its plane, let $t_x$ refer to that plane, and let $m_T$ count the occurrences of a triple $T$. Define $S_x=\sum_{A\colon x\notin A}(t_x(A)-3)$ and $U_x=\sum_{T\ {\rm noncollinear\ in}\ \Pi_x}(m_T-1)$. Both terms are nonnegative. Counting occurrences of the noncollinear triples yields $S_x+U_x=322\cdot81-N=14$. The total degree excess over 57 is $379\cdot9-58\cdot57=105$. Hence at least six points are regular.

The bound on regular points uses the [classification of planes of order seven](https://ericmoorhouse.org/pub/planes/) here. See also [Akpınar, §4](https://dergipark.org.tr/tr/download/article-file/83323) for the historical references, including Hall's correction. In $\mathrm{PG}(2,7)$ at most two of nine selected points can avoid every collinear triple in the set. This is the dual of the Bichara–Korchmáros lemma cited as Lemma 7 in [Balister et al.](https://www.memphis.edu/msci/people/pbalistr/projectiveplane.pdf). To see it directly, suppose there are three. Make them the coordinate vertices. The remaining six points have coordinates $(a_i,b_i,1)$ with both entries nonzero. Each of the lists $a_i,b_i,a_i/b_i$ must have distinct entries by the three vertex conditions. Each list therefore has product $-1$ in the field of order seven, whereas the ratio list must have product $1$.

Take a block $B$ on any three regular points. Were some regular point $x$ outside $B$, none of the three could lie in a collinear triple of $B$ in $\Pi_x$, since that triple would be repeated in a block through $x$. Thus $B$ contains every regular point. If all nine points of $B$ are regular, each other block meeting $B$ meets it in exactly two points, by intersecting lines in the link of a common point. A repeated triple contains no regular point, and the blocks through it use disjoint sets of regular points, by uniqueness of triples through a regular point. They therefore use an even number of regular points and miss at least one, say $x$. That triple is noncollinear in $\Pi_x$. This would force $980=379\binom{9}{3}-\binom{58}{3}\le\sum_{x\ {\rm regular}}U_x\le126$. Consequently the regular count $r$ is at most eight. The number of points of degree 59 is at least $3(58-r)-105\ge45$, since all other nonregular degrees are at least 60.

## 3. Choosing a second point

Fix a regular $x$. For $z\ne x$, write $s_z,u_z$ for the parts of $S_x,U_x$ contributed by blocks and triples containing $z$, respectively. Summing $s_z+3u_z$ over $z$ gives $9S_x+9U_x=126$. Some point $z$ of degree 59 therefore has $s_z+3u_z\le2$. In particular $u_z=0$ and $s_z\le2$.

The eight lines through $z$ in $\Pi_x$, with $z$ removed, partition the remaining 56 points into groups of seven. The $59-8=51$ blocks through $z$ avoiding $x$, with $z$ removed, give 51 columns of size eight. Points in different groups occur together in exactly one column because their triple with $z$ is noncollinear and $u_z=0$.

Write the multiplicity of the pair $zp$ as $8+e_p$ for each remaining $p$. Covering all 56 possible third points gives $e_p\ge0$. Exactly one of those blocks contains $x$. Thus $p$ occurs in $7+e_p$ columns, and $\sum_p e_p=51\cdot8-56\cdot7=16$. In those columns, the 49 points outside its group each occur once alongside $p$. This leaves $7e_p$ positions for the other points of its group.

If a corresponding original block $A$ meets the line $zp$ in $m$ points, it supplies $m-2$ such positions. For $m\ge4$, $t_x(A)-3\ge\binom{m}{3}-3\ge m-3$. Thus for every $m\ge2$ the contribution is at most $1+t_x(A)-3$. Summing gives $7e_p\le7+e_p+s_z\le9+e_p$. Hence each $e_p$ is zero or one. Exactly 16 points have value one, in at least three groups.

## 4. The rank obstruction

Let $M$ be the real incidence matrix of the 56 points and 51 columns. For a relation $M^{\mathsf T}w=0$, let $a_i$ be the sum of the coefficients in group $i$, and $a$ their total sum. Add the column equations over all columns containing a particular point $p$ in group $i$. Cross-group pairs occur once, so $(7+e_p) w_p+\sum_{q\ne p\ \mathrm{in\ group}\ i} c_{pq}w_q=a_i-a$, where $c_{pq}$ counts the shared columns. These nonnegative symmetric coefficients have row sums $7e_p$. Points with $e_p=0$ have coefficient $(a_i-a)/7$. The remaining equations have diagonal eight and off-diagonal sum seven. Their unique solution is constant $(a_i-a)/15$ in this group. Indeed the largest absolute entry $m$ of a difference of two solutions would satisfy $8m\le7m$.

Write $h_i$ for the number of ones among the $e_p$ in group $i$. We get $a_i=\theta_i(a_i-a)$ with $\theta_i=(7-h_i)/7+h_i/15$. If any $h_i=0$, this equation forces $a=0$. Otherwise every $\theta_i$ lies strictly between zero and one, so a nonzero $a$ would give every $a_i$ the opposite sign, again impossible. Thus $a=0$ and all groups with $h_i>0$ have $a_i=0$. At most five group sums can be free, subject to one total-sum constraint, and they determine every coefficient. The space of row relations has dimension at most four. A matrix with 56 rows and 51 columns requires at least five. This contradiction proves the theorem. $\square$

## Scope of the checks

The [Chinese proof](proof.zh.md) gives a positive-semidefinite version of the rank argument. The [second implementation](../checks/countercheck.py) uses integer occupancy costs and rational elimination. It checks all 120 unordered group-size profiles in the relaxed calculation. These checks do not reclassify finite planes or constitute formal verification of the entire proof.

OpenAI Codex developed the argument, drafted the text and wrote both sets of checks. The same agent performed the consistency review. The note has not undergone independent peer review. No claim of priority is made.
