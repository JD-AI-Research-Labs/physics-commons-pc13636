# An exact density above the numerical target

The [marked block construction](construction.md) works at **$p=28/57$** on sixteen cells with 28 ranks. All its hypotheses are verified by a finite table. In particular this gives a stationary ergodic realization with exactly the unit-step pair correlation, at a higher density than the $0.49$ numerical fit discussed in the [research log](log.md).

This is the best possible intensity for [the table rules](construction.md#1-table-and-law) with any block length $n\ge2$ and at most 28 ranks. Conditional on $l=1$, the events that the first cell is occupied and that the second cell has rank one are disjoint. They have respective probabilities $2p$ and $p/m$. The latter follows from the interior marginal test, or for $n=2$ by averaging the opposite fair bit. Hence
$$
          2p+p/m\le1,\qquad p\le\frac{m}{2m+1}\le\frac{28}{57}.
$$
The second inequality chain applies for $m\le28$. At equality the two conditional events exhaust the possibilities. The bound is specific to these rules. The terminal density for general stationary processes remains open.

## Encoding and verification

Run the following command in this directory using Python 3.9 or later.

~~~sh
python3 -IB verify_extra.py
~~~

The [compact table](extra.txt) has the standard header $n,m,p,D$, where $D$ is the common denominator. Each later line gives $k,l,r$, the sixteen cell values, and a positive integer $w$. Here $k$ is 26 or 28. For **every** $k$-element subset $\{s_1<\cdots<s_k\}$ of $\{1,\ldots,28\}$ include the corresponding row of mass $w/D$, conditional on $l,r$. Replace positive entries $j$ by $s_j$ and leave zero entries unchanged. In particular when $k=26$ this one line encodes 378 choices, each with the specified mass. Repeated rows add. All actual draws then use 28 uniform ranks.

The [expander](verify_extra.py) writes this finite table in a temporary directory, calls the [original checker](verify.py) at the new parameters, and removes the expanded file on exit. Both programs use just the standard library. The 2123 input lines after the header, of which 352 use $k=26$, give

~~~text
Verified density 28/57, 16 cells, 28 ranks and 17184 weighted rows.
All 448 pair coefficients match exactly.
~~~

## Search and audit

We first optimized the tables at a fixed size by giving the linear program an auxiliary objective. Along the line segment in right-hand sides from an available solution to a requested density, maximize the interpolation parameter. Only the exact endpoint was used for a construction. We added columns by dual scoring as in the earlier search.

A sixteen-cell table at $p=0.49056$ on 26 ranks furnished the starting solution on 28 ranks by uniform increasing rank selection. The selected order statistics have exactly the law of the smaller sorted independent sample. This follows by assigning a uniformly random permutation to the larger sorted sample and keeping only the first 26 entries before re-sorting. We allowed additional unrestricted legal rows on 28 ranks. A successful intermediate search reached $491/1000$, and we continued to the exact endpoint $28/57$. The numerical search used both simplex and interior-point iterations. On the final basis we scaled the grouped columns to integer counts, solved the selected equations by modular lifting with modulus $65521$ and rational reconstruction, and expanded the reflection pairs. Only the verified table is needed to reproduce the lower bound.

We repeated the checks of the rank rule, the marginal probabilities conditional on either seam, the pair density in [the construction](construction.md), and stationarity under the uniform shift. As a separate verification, for rank $j$ or absolute rank difference $j$ within a $k$-row we counted the choices changing it to $j+t$ directly. Their number is
$$
          \binom{j+t-1}{t}\binom{28-j-t}{28-k-t}.
$$
Indeed the $28-k$ omissions are distributed among $k+1$ gaps. Exactly $j$ of those gaps affect the specified rank or difference. Using those counts, we independently evaluated the beta densities at $u=i/29$ for $1\le i\le28$ on every unit interval in (1), counting the cross-block starting cells separately. All 448 values agreed exactly.
