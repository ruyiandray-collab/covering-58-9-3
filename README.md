# A lower bound for C(58,9,3)

**Rui** · 28 December 2026 · Research note v1.0 · Not peer reviewed

**At least 380 blocks of size nine are needed to cover every triple of a 58-element set.** The note rules out 379 blocks. It leaves open whether 380 can be attained.

[Read the PDF](paper/covering-58-9-3.pdf) · [English proof](paper/proof.md) · [中文证明](paper/proof.zh.md) · [LaTeX source](paper/covering-58-9-3.tex) · [Check the arithmetic](checks/README.md)

## Argument

A covering with 379 blocks would have a point whose link is a projective plane of order seven. Counting triples in that plane leaves only 14 units of surplus. Distributing this surplus over the points selects a second point with particularly rigid pair counts. The incidence matrix obtained from that point would have 56 rows and 51 columns, yet its rank would be at least 52.

The English note proves the rank bound by solving for group sums. The Chinese note gives an alternative argument using a positive semidefinite matrix.

## Comparison

| Lower bound | Basis |
|---:|---|
| 375 | Explicitly stated in [Rob Gardiner’s projective-link argument, §6](https://github.com/renidrag/covering/blob/main/coverings/q2-plus-q-plus-2-q-plus-2-3/proof.md) |
| 379 | Inferred from that framework, the [classification for order seven](https://ericmoorhouse.org/pub/planes/) and [Balister et al., Theorem 6](https://arxiv.org/abs/1303.4117) |
| **380** | The argument in this note excluding equality at 379 |

The comparison concerns these sources. No claim is made about priority, the current value in a live table or a matching construction.

## Reproduce

Run the following command in a local copy of the repository with Python 3.10 or later.

```sh
python -I -B -X utf8 verify.py
```

The checks use only the standard library. They verify the local example, counting bounds, finite subcases and exact elimination. After a successful run, the summary contains `PASS   C(58,9,3) >= 380`. The geometric reduction and the order-seven classification require reading the proof and its cited sources. The code does not formally verify the full theorem.

The standalone PDF can be built from the repository root with `tectonic paper/covering-58-9-3.tex`.

## 中文摘要

**从 58 个对象中每次选 9 个，若要求任意三个不同对象至少共同入选一次，至少需要 380 次。** 证明排除了 379 次的可能。能否用恰好 380 次完成覆盖，仍未确定。

假设存在 379 个区组，先利用七阶射影平面把剩余覆盖余量限制在 14 次，再从至少 45 个候选点中选出一个点。由这个点构成的关联矩阵只有 51 列，但秩至少为 52，产生矛盾。[中文全文](paper/proof.zh.md)给出完整推导，[复验说明](checks/README.md)列出程序能检查的范围。

## Authorship and review

Rui is the public byline. OpenAI Codex developed the argument, drafted the text and wrote both sets of checks. The same agent reviewed their consistency. The note has not undergone independent peer review. Corrections and references to prior work are welcome through [GitHub Issues](https://github.com/ruyiandray-collab/covering-58-9-3/issues).

The documentation workflow drew on Kassis, Agarwal, He, Patel and Brueckner, [Scientific Agent Skills](https://arxiv.org/abs/2609.00065), 2026, for evidence tracking.

## Citation

Rui (2026). *A lower bound for C(58,9,3)*. Research note, version 1.0. [Versioned source](https://github.com/ruyiandray-collab/covering-58-9-3/tree/v1.0.0).
