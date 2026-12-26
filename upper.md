# An upper bound from the indexed gaps

We exclude $p=497731/10^6$ as an intensity for the unit-step target. Independent thinning excludes every greater intensity as well. The compactness argument in [approximation §1](approximation.md) then gives $\rho_*<0.497731$. This proof does not use a previous strict upper bound.

## 1. Indexing and the cost of a wrong index

Write $E^0$ for the expectation obtained by averaging over points of the process as origins. That is, sum a function of the translated configuration over origins in $[0,1)$, take expectation and divide by $p$. Almost surely points extend infinitely in both directions. Indeed the count in an interval of length $s\ge1$ has mean $ps$ and variance $ps-(2s-1)p^2$, so the probability of an empty ray is zero. In point coordinates let $X_i$ be the displacement to the point of index $i\in\mathbb Z$ in increasing order, with $X_0=0$.

Recentring on the next point preserves this law, and $E^0 X_k=k/p$ for $k\ge1$. To check the first fact, send from each point to the next a nonnegative amount given by a test function at the receiver. Expected outgoing and incoming mass per unit length are equal by translation invariance (sum over the integer translates of the unit interval). To obtain the mean, instead send Lebesgue measure to the interval up to the next point. The received mass per unit length is one, so $pE^0 X_1=1$. Now add the means. By the given second factorial measure,
$$
             \sum_{k\ge1}\Pr^0(X_k\in dy)=p\,\mathbf1_{y>1}\,dy .
                                                        \tag{4}
$$
In particular thresholds can be used without worrying about atoms.

Let $d=1/2-p$, $h_j=2j+1$, $N_j=\#\{k\ge1:X_k\le h_j\}$, for $j\ge1$. By (4), $E^0(j-N_j)=2dj$. The mean total distance to the threshold of points on the wrong side of the index cut at $j$ is
$$
 \begin{aligned}
 L_j&=E^0\Big[\sum_{k\le j,\ k\ge1}(X_k-h_j)_+
                     +\sum_{k>j}(h_j-X_k)_+\Big]\\
    &=p(h_j-1)^2/2 + j(j+1)/(2p)-j h_j\\
    &=(jd+2j^2d^2)/p .                                      \tag{5}
 \end{aligned}
$$
For the second line use all $(h_j-X_k)_+$ with $k\ge1$ and add $X_k-h_j$ on the first $j$ indices. These identities are exact.

## 2. A positive square

Use the length-14 vector $v$ formed by
$$
           (13,37,59,79,95,105,111)
$$
followed by its reversal. Extend by zero off indices $0,\ldots,13$. Let $a_j=\sum_i v_i v_{i+j}/\sum_i v_i^2$ for $j\ge0$. At $t=81/20$ set $f_k(y)=a_k\cos(t(y-2k))$. Then
$$
 0\le \frac{E^0\big|\sum_i v_i\exp(it(X_i-2i))\big|^2}{\sum_i v_i^2}
                      =1+2E^0\sum_{k\ge1} f_k(X_k).              \tag{6}
$$
The equality uses invariance under point shifts. No independence of gaps is assumed.

Assign an ideal index $m(y)$ by $2m-1<y\le2m+1$ for $y>1$. Replacing $k$ by $m(X_k)$ in the sum in (6) gives expectation $2p(\sin t/t)\sum_{j=1}^{13} a_j$ by (4). To control the difference telescope across the thresholds $h_j$. Write $g_j=f_j-f_{j+1}$. The correction from threshold $j$ in that sum is
$$
       \sum_{1\le k\le j,\ X_k>h_j}g_j(X_k)
          -\sum_{k>j,\ X_k\le h_j}g_j(X_k).
$$
Here $g_j(h_j)=(a_j-a_{j+1})\cos t$. The derivative has modulus at most
$$
   C_j=t\sqrt{(a_j-a_{j+1})^2\cos^2 t+(a_j+a_{j+1})^2\sin^2 t},
$$
by expanding the cosines around $h_j$. Thus the expected correction is at most $2dj\,g_j(h_j)+C_j L_j$. This uses the **signed** count of errors for the constant part and (5) for the rest. Since $\sum j(a_j-a_{j+1})=\sum_{j\ge1} a_j$, (6) implies
$$
 0\le 1 +4(p\sin t/t+d\cos t)\sum_{j=1}^{13}a_j
                   +2\sum_{j=1}^{13} C_j L_j .                  \tag{7}
$$

## 3. Rational evaluation

The right side of (7) is strictly less than $-1/10000$, a contradiction. Run [upper.py](upper.py) for the exact inequalities. It uses Taylor polynomials of degree 28 with absolute remainder bounded by $t^{29}/29!$ and rounds each square root **up** to a multiple of $10^{-10}$. For orientation the three terms, separating the sine and cosine contributions after grouping the one with the sine, are approximately $-1.018370,-0.029064,1.047296$. Only (7) with outward bounds is used in the proof.
