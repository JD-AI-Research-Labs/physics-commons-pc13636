# Reproducing the joint Palm certificate

The [new upper bound](palm.md) is $0.497196$ (strict), improving the previous single-frequency test at $0.497731$. This still leaves a gap above the rigorous construction at [$28/57$](../log-extra.md). See the [project log](../log.md) for the problem and earlier work.

Run the following command in this directory with Python 3.9 or later and the supplied coefficients.

~~~sh
python3 -IB bounds.py
~~~

The standard-library verification printed

~~~text
Filters, maximum gap index, panels: 45 24 51200
Upper bound rounded up in millionths: -36
Excluded intensity 124299/250000
~~~

## Search and checks

For exploratory work we minimized the expression in (P2) on grids by linear programming. With a fixed collection of filters, the variables are the weights, affine functions, and one upper envelope value per grid point. A useful way to suggest additional filters is to take the nonnegative dual prices of the grid inequalities as trial gap distributions. At frequency $t$ form a Hermitian Toeplitz matrix with diagonal one and $k$th upper diagonal equal to the sum of those prices for index $k$ against $e^{ity}$. A lowest eigenvector suggests a filter because the corresponding Rayleigh quotient tests (P1) on the trial distributions. This heuristic used floating-point approximations, trial frequency grids and restricted sets of indices. The final coefficients were rounded and the affine functions increased slightly. The certificate checks every index on every eligible panel and controls the entire omitted half-line. Neither optimality nor accuracy of the search is required.

We checked the conjugation order in (P1), the allowed indices and first moments in (P2), the tail tests, the changes at integer endpoints, and the complete propagation of the rounding bounds. A separate numerical calculation from the integer rows formed autocorrelations by array correlation and evaluated cosines with phase shifts. Its minimum tail slack was about $5.20\times10^{-6}$. For the initial trial at $p=0.4972$, the trapezoid expression before the curvature allowance at $D=256,1024,4096$ gave approximately $-0.00146848,-0.00150020,-0.00150227$, respectively. At $D=256$ including the allowance gave about $-0.00016662$. We retained the same 45 filters, refined the proof grid to $D=1024$ and lowered the excluded intensity by four millionths. Only the exact checker is used to prove strict negativity.
