# Research and audit record

## Scope and sources, 26 December 2026

The [PC-13636](https://openrsi.foundation/openrsi-physics/commons/p/PC-013636/) catalogue record uses expert review. It asks for the terminal density or a rigorous narrowing of the interval. We chose the lower endpoint because of the gap between the analytic construction at 0.395 and the numerical work reaching 0.49.

* [Kuna, Lebowitz and Speer, §7](https://arxiv.org/pdf/math-ph/0612075#page=22) report the renewal bound, the stronger hidden Markov construction, and the obstruction at one half.
* [Wang, Stillinger and Torquato](https://arxiv.org/abs/2211.13781) report a numerical fit at 0.49. This motivated the target for the exact table.
* A live issue search found [Kuang, contribution 6466](https://github.com/OpenRSI-Foundation/physics-commons/issues/6466), a quantitative upper bound. Our intensity construction is independent of that contribution. In a separate argument we improved the upper bound as well.

## Development

We first considered alternating renewal gaps. Simple uniform proposals for one gap law led to negative values of the other in numerical convolutions. We then looked at a construction with one possible point per cell, allowing correlations between neighboring cells. It suffices to realize the density of differences after averaging over the location of the first cell.

A coin between blocks removes seam conflicts. We used the ranks of uniform order statistics to express every remaining difference density in the same polynomial basis. Feasibility at fixed intensity then became linear. We tested short blocks first, obtained rational witnesses at 0.475, 0.48 and 0.486, and increased the size to reach 0.49.

For the last search we paired rows under reflection of the cells, exchange of the bits and reversal of the positive ranks. We solved restricted linear programs with absolute row residuals as an initial objective. The initial pool combined random legal rows and nearly regularly spaced patterns. We added columns selected by dual scores, using random starts and single-cell rank changes that preserve order and uniqueness. We used Python with NumPy, SciPy, HiGHS and a local C++ scoring routine. Numerical optimization only proposed columns. For the chosen 14-cell table we solved the resulting full-column-rank linear system by fraction-free elimination, checked positivity and expanded the reflections. All weights in the file are integers divided by one common denominator.

Separately, we asked whether the error from a general finite test could be controlled. To avoid a spurious contact peak we discarded configurations with an exact bin contact. Independent thinning provides singleton and vacuum reserves to restore the desired moments. Pairwise independent empty cells then separate finite windows without changing the pair correlation.

For the upper bound we considered how far the $k$th point from a typical origin can lie outside its natural interval $[2k-1,2k+1]$. The total error cost at each odd threshold can be evaluated from the second measure. The target distribution of deviations within the natural intervals has a negative Fourier coefficient. We tested the resulting inequality with trigonometric sums, then optimized the weights numerically. A single frequency and fourteen integer weights give the stated exclusion.

## Verification

We reviewed the geometry, all rank and probability factors, the two distinct seam cases, the stationary integral and absence of an atom at contact. A second reading checked the finite-window correction, the distinction between discarded mass and first-density loss and the masking probability. An independent agent checked both proofs and reproduced the full certificate.

The final run of **python3 -IB verify.py** verified both stored tables, including each bit-pair mass and all conditional marginal tests. In a separate exact calculation we evaluated the two contributions from the beta spacing densities directly at the $m$ distinct arguments $i/(m+1)$ for $1\le i\le m$ on each of the $n$ unit intervals, rather than comparing Bernstein coefficients. All 4 and 392 values respectively matched the required constant. A separate exact check of the upper bound used rational Taylor and square-root enclosures. The sign of the threshold correction was checked by moving a point to either side of one threshold and then telescoping. We also verified the Palm means, the normalization of the square and the correspondence of both checkers with their proofs. A complete repeat review found no unresolved issue.

## Two new endpoints, 27 December 2026

The [submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/10511) retains its original pinned computation and lower witness. A separate [multi-frequency test](palm/palm.md) now gives a strict upper bound of 0.497196. The [supplementary record](palm/log-addon.md) documents the search, checks and reproduction. We checked the distinction from [issue 10154](https://github.com/OpenRSI-Foundation/physics-commons/issues/10154), which reports a lower construction at 0.46.

The [sixteen-cell witness](log-extra.md) gives the density 28/57. The same note proves optimality under the table rules with at most 28 ranks. We repeated all four verification commands after integration and checked the block marginals, two seam cases, expansion convention, Fourier signs, index ranges, tail and quadrature error bounds and the numerical statements against the corresponding versions. The final review found no remaining discrepancy. The exact general threshold is still unknown.
