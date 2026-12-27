# PC-13636 · Bounds on the terminal intensity of the unit-step pair correlation

**Partial solution.** We prove
$$
                  28/57\le \rho_*<0.497196.
$$

We construct a stationary ergodic simple point process on the real line with intensity $p=28/57\approx 0.491228$, every interpoint distance strictly greater than one and ordered second factorial measure
$$
             p^2\,\mathbf 1_{\{|x-y|>1\}}\,dx\,dy .
$$
There is no singular component. Independent thinning gives every smaller density. This raises the rigorous lower bound of $0.395$ in [Kuna, Lebowitz and Speer, §7](https://arxiv.org/pdf/math-ph/0612075#page=22) to a value above the density of $0.49$ reached numerically by [Wang, Stillinger and Torquato](https://arxiv.org/abs/2211.13781). Our process uses correlated blocks. We make no claim that their particular equilibrium potential realizes the target exactly. Our upper bound sharpens [Feng-Yuan Kuang's contribution 6466](https://github.com/OpenRSI-Foundation/physics-commons/issues/6466), which gives a strict bound of $0.4996711$. The exact terminal density remains open.

* [Joint frequency bound](palm/palm.md) combines 45 filters with the same gap labels. A [rational certificate](palm/log-addon.md) excludes intensity 0.497196.
* [Earlier upper bound](upper.md) uses an expected square of a weighted sum over fourteen consecutive points. Their displacements from regular spacing cannot have the prescribed pair density when the intensity is too high. [A rational check](upper.py) verifies the strict inequality.
* [Construction and proof](construction.md) explain how a finite rational table determines continuous positions. The [new construction](log-extra.md) uses 16 unit cells per block and is optimal under these table rules with at most 28 ranks. The earlier witness uses 14 cells. The table assigns selected ranks among 28 independent uniform draws to occupied cells. A coin between blocks prevents neighboring occupied cells at the seam. The density of every rank difference is an explicit polynomial. Checking finitely many exact coefficients proves the stated pair measure at all distances.
* [Finite approximations](approximation.md) give a separate two-sided characterization of the terminal density with an explicit error. They use a finite binary linear feasibility test at a candidate density, a correction of the first two measures after randomizing the positions, and pairwise independent guard cells. The complexity grows rapidly. The concrete lower bound uses only the construction and the small checker.

## Reproduction

Download this directory together and run the following commands from it with Python 3.9 or later.

~~~sh
python3 -IB verify.py
python3 -IB upper.py
python3 -IB palm/bounds.py
python3 -IB verify_extra.py
~~~

[The checker](verify.py) uses the standard library only. It first verifies [a two-cell example](small.txt) with intensity $1/4$. It then verifies [the earlier witness](table.txt) and prints

~~~text
Verified density 1/4, 2 cells, 2 ranks and 11 weighted rows.
All 4 pair coefficients match exactly.
Verified density 49/100, 14 cells, 28 ranks and 1847 weighted rows.
All 392 pair coefficients match exactly.
~~~

The second command verifies that the upper bound in (7) is strictly negative at 0.497731. The third checks the stronger upper bound at 0.497196. The fourth expands [the new table](extra.txt) and checks the lower bound. All use just the standard library.

~~~text
Verified density 28/57, 16 cells, 28 ranks and 17184 weighted rows.
All 448 pair coefficients match exactly.
~~~

The table header gives $n,m,p$ and a common positive integer denominator. In the original tables, each later line gives the left and right permission bits, the $n$ entries in cell order, and a positive integer numerator. For each bit pair the weights are already normalized. Missing rows have weight zero. For example, with both bits set in the two-cell table, choose uniformly from $(0,0),(1,2),(2,0),(0,1)$. Only $(1,2)$ places two points. Their offsets are the two uniforms in increasing order.

The [new table format](log-extra.md#encoding-and-verification) adds an initial rank count to each data row, describing a group of rows to expand first.

The table itself defines the process. Reproducing the proof requires no optimization software or simulations. The [research log](log.md) explains the search and separate audit.

[Physics Commons task](https://openrsi.foundation/openrsi-physics/commons/p/PC-013636/). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the derivation, writing and checks. See [licensing](LICENSE.md).
