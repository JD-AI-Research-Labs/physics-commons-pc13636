# Finite bounds with a prescribed error

Write $\rho_*$ for the terminal density on the line. The explicit witness in [the construction](construction.md) is much smaller than the general approximation scheme here. The purpose of this second argument is to bound the error from a **finite** search, including both the boundary and the continuum errors.

## 1. Statement

Fix integers $N\ge4$, $M\ge1$ and put $B=N+1$, $L=\lfloor N/2\rfloor+1$. Consider probability vectors on binary strings of length $BM$. Require at each index the mean $p/M$ and at each pair at distance $j>0$ the product mean
$$
     \left(\frac{p}{M}\right)^2
            \begin{cases}
                0 & j<M,\\
                1/2 & j=M,\\
                1 & j>M .
            \end{cases}                                           \tag{2}
$$
Call the largest feasible $p\in[0,1/2]$ by $U_{N,M}$. For any $0<q<1$, if
$$
                     M\ge 8B^3(1-q)^{-B},
$$
we have
$$
   q\left(1-\frac{1}{L-1}\right)U_{N,M}
                  \ \le\ \rho_*\ \le\ U_{N,M}.                    \tag{3}
$$

The upper bound follows by observing the occupancies of bins of length $1/M$ in $[0,B)$. Each bin has at most one point. At index distance exactly $M$ the allowed offsets fill half the square, giving (2). Also the variance of the count in an interval of length $s\ge1$ is $sp-(2s-1)p^2$, hence $p\le1/2$ in infinite volume.

At fixed rational $p$ the finite test is a rational linear program. Deleting occupied sites independently shows downward closure. Compactness gives a maximum. One can thus bisect with exact feasibility, or compute the algebraic maximum by elimination over the reals. In particular take $q=1-1/N$ and $M=8B^3N^B$. The width in (3) is at most $(1/N+1/\lfloor N/2\rfloor)/2$. This gives a computable real specification, with no claim of efficient complexity. Existence at the limiting density follows by compactness of hard-core laws. In more detail, the minimum spacing bounds all counts locally, and a vague limit retains minimum spacing at least one. Translation invariance and both factorial moment identities pass to the limit by continuous compactly supported tests, subtracting the diagonal in the second identity. The limiting second measure has no singular mass at contact.

## 2. Passing from bins to a finite continuum window

Take any feasible $p>0$. Fill each occupied bin with an independent uniform point in that bin. At most $B$ bins are occupied, since their indices differ by at least $M$. The first density is $p$. At distances above one the ordered pair density is bounded by $p^2$, with equality beyond $1+1/M$. There may now be forbidden pairs, but only from bins at distance $M$. Discard the **whole sample** if any two occupied bins have index difference $M$, leaving a subprobability. The discarded mass $b$ satisfies
$$
                       b\le Bp^2/(2M)
$$
by (2). On the retained samples all gaps exceed one.

Independently choose $V$ uniform in $[0,1]$, shift by $-V$ and restrict to $I=[0,N)$. This smears out the loss caused by discarding a sample. Before discarding, the same density assertions above would hold on $I$. If $d(x)$ is the discarded first density after this random translation, and $d_2(x,y)$ the discarded factorial density, then almost everywhere
$$
             d(x)\le Bb,\qquad
             \int_I d_2(x,y)\,dy\le B(B-1)b .
$$
Indeed, a fixed point in a discarded sample contributes density at most one after translation, and can be the first member of at most $B-1$ ordered pairs. Existence of the densities follows also from the uniform jitter before translation.

Independently thin the retained subprobability with retention $q$. Write $\Delta_1,\Delta_2$ for the target densities $qp$ and $(qp)^2\mathbf 1_{\{|x-y|>1\}}$ on $I$ minus its two densities. Both differences are nonnegative. They obey
$$
      \int_I\Delta_1\le Bb,\qquad
      \int_I \Delta_2(x,y)\,dy
            \le q^2\left(2p^2/M+B(B-1)b\right).
$$
The first bound counts the total discarded points. The $2p^2/M$ term in the second bound covers the two short intervals beyond contact. The density of configurations consisting of exactly one point at $x$ is at least
$$
                       q(1-q)^{B-1}(p-Bb).
$$
To retain such a point it suffices to delete all other points. Similarly the empty configuration has mass at least $(1-b)(1-q)^B$.

Now add the measure on unordered two-point configurations obtained by sending $\Delta_2(x,y)\,dx\,dy/2$ to $\{x,y\}$. This corrects the second factorial measure exactly by symmetry. Change the singleton density by
$$
                      \Delta_1(x)-\int_I\Delta_2(x,y)\,dy.
$$
This corrects the first. Finally adjust the empty mass to obtain total mass one. No negative weights result. Indeed the condition on $M$ gives $Bb\le\min(p/2,(1-q)^B/2)$ and $b\le1/2$. Also
$$
 q^2(2p^2/M+B(B-1)b)\le 2q^2B^3p^2/M
                      \le qp(1-q)^{B-1}/2 ,
$$
so there is enough singleton density. The net increase in mass before adjusting at the empty configuration is at most $\int_I\Delta_1\le Bb$, covered by the empty mass alone. We have built an exact window law of length $N$ at density $qp$.

## 3. Passing to the full line

The following construction applies to **any** window law on $[0,N)$ with the indicated first and second densities. Partition the line into unit cells in blocks of $L$, with an independent uniform shift of the whole grid in $[0,L)$. In each block independently declare all cells inactive with probability $s^2$, $s=1/(L-1)$. Otherwise choose just one uniformly random cell to be inactive. Each cell has inactive probability
$$
                         s^2+(1-s^2)/L=s .
$$
Two distinct cells are both inactive with probability $s^2$ even in the same block. Thus the active indicators are pairwise independent. Every contiguous active run has length at most $2L-2\le N$.

Conditional on this grid and mask, fill each active run independently by the translated restriction of the window law to its length. The resulting process is stationary. Points in a single cell contribute no pairs, and their distances would in any case be less than one. In distinct active cells the required pair density follows within a run from the window law and between runs from independence, since different runs have a full vacant cell between them. The mask multiplies first and second densities by $1-s$ and $(1-s)^2$ respectively. This proves the lower bound in (3).
