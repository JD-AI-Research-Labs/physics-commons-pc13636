# A joint test of the indexed gaps at several frequencies

The unit-step target on the line has terminal intensity
$$
                     \rho_*<0.497196.
$$
This strengthens [the single-frequency bound](../upper.md). The point of combining tests **before** maximizing over possible indices is that the same point must have the same index at every frequency. Affine functions of distance let us impose the exact first moment for each index at the same time.

## 1. A necessary inequality

Suppose the process exists at intensity $p>0$. Use the Palm expectation $E^0$ and indexed points $X_i$, with $X_0=0$, of [upper §1](../upper.md#1-indexing-and-the-cost-of-a-wrong-index). Recentring on any indexed point preserves the law. For $k\ge1$ we have $X_k\ge k$, $E^0X_k=k/p$ and
$$
           \sum_{k\ge1}\Pr^0(X_k\in dy)=p{\bf1}_{y>1}\,dy .
$$
Here the spacing follows from vanishing of the second factorial measure up to distance one. These are all the process properties needed below.

For each of finitely many filters $l$ take a frequency $t_l\ge0$, a nonzero complex vector $z_l$ indexed by $0,\ldots,K$, and a positive weight $\lambda_l$, with the weights summing to one. Write
$$
 C_{l,k}=\frac{\sum_{i=0}^{K-k}\overline{z_{l,i}}z_{l,i+k}}{\|z_l\|^2},
 \qquad
 F_k(y)=\sum_l\lambda_l\operatorname{Re}(C_{l,k}e^{it_l y}).
$$
We have $|C_{l,k}|\le1$ by Cauchy–Schwarz. Expanding squares and using point-shift invariance gives
$$
 0\le \sum_l\lambda_l\frac{E^0|\sum_i z_{l,i}e^{it_l X_i}|^2}{\|z_l\|^2}
   =1+2\sum_{k=1}^K E^0F_k(X_k).                                  \tag{P1}
$$

Choose $u_k\in\mathbb R$, $v_k\ge0$, and an integer $Y\ge K$ satisfying
$$
         u_k+v_kY\ge\sum_l\lambda_l|C_{l,k}|,\qquad 1\le k\le K .
$$
Define on $[1,Y]$
$$
       H(y)=\max\left(\{0\}\cup
           \{F_k(y)-u_k-v_k y : 1\le k\le K,\ k\le y\}\right)
$$
and set it to zero elsewhere. For each $y\ge k$ we have $F_k(y)\le u_k+v_k y+H(y)$, including beyond $Y$ by the slope and tail conditions. Inserting in (P1), then bounding the $H$ terms by the sum over **all** positive indices, gives the necessary condition
$$
 0\le 1+2\left[\sum_{k=1}^K(u_k+ k v_k/p)+p\int_1^Y H(y)\,dy\right].
                                                                  \tag{P2}
$$

## 2. Finite verification

The data in [coeffs.txt](coeffs.txt) have $K=24$, $Y=51$. The first line contains $10^6p$ and $Y$, and the next two contain $10^{10}u_k$ and $10^{10}v_k$ in order. Each subsequent row encodes one filter. It lists $100t_l$, a positive weight to be divided by the sum of those weights, and the real and imaginary parts of $z_{l,i}$ in consecutive pairs. The [checker](bounds.py) uses only rational and integer operations. For the tail condition it bounds each unnormalized complex autocorrelation modulus by $1+\lfloor\sqrt{x^2+y^2}\rfloor$ for real and imaginary parts $x,y$.

Take $D=1024$ equal panels per unit and put $B=\sum_l\lambda_l t_l^2$. On a panel $[a,b]$ every branch available in its interior is available at both endpoints, since all index cutoffs are integers. The second derivative of each such branch is at least $-B$, as is that of the zero branch. Convexity after adding $By^2/2$ bounds each by the chord through the endpoint values of $H$ plus $B(y-a)(b-y)/2$. Taking the maximum and integrating bounds the integral by the trapezoid sum plus
$$
                          \frac{B(Y-1)}{12D^2}.
$$
This permits changes of maximizing index anywhere, even many times within a panel.

For clarity, the following are the error bounds for the integer evaluation at grid points, in units of $1/S$ with $S=10^{14}$.

1. For the multiplier $e^{it_l/D}$, use the degree-12 Taylor sum. The integral remainder has modulus at most $(t_l/D)^{13}/13!\le1/S$, checked individually. Rounding each coordinate down gives total error less than $3/S$.
2. Starting at $1$, multiply by that approximation and round down both coordinates at every step. The stored complex numbers have modulus at most two, checked at each step. The error increases by at most $(2\cdot3+\sqrt2)/S\le8/S$ per step, by comparison with multiplication by the exact unit complex number.
3. In $F_k$, errors in these exponentials therefore cost at most $8YD/S$ in total since $\sum_l\lambda_l |C_{l,k}|\le1$. Rounding down the two coordinates of each $\lambda_l C_{l,k}$ costs at most $2\sqrt2/S\le3/S$ per filter against the stored exponentials. Products are accumulated exactly on the $1/S^2$ grid. Add both allowances before taking the maximum. For the subtracted affine part at $1+i/D$, round $u_k+v_k$ and $v_k/D$ down separately, then use the first plus $i$ times the second. Both roundings increase the upper bound.

At $p=124299/250000=0.497196$ the resulting upper bound on the right side of (P2) is at most $-36/10^6$. Thus $p$ is impossible. Independent thinning excludes every greater intensity, and [compactness](../approximation.md#1-statement) gives strict inequality for the terminal density.
