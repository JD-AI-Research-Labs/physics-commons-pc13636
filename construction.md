# A stationary continuum process from a table of marked blocks

Fix integers $n,m\ge2$ and a proposed intensity $p\le 1/2$. This gives a sufficient criterion for the exact pair density $p^2\mathbf 1_{\{|x-y|>1\}}$ on the line. All table tests are finite. The locations in the resulting process are real and their pair measure is computed without a mesh limit.

## 1. Table and law

A block consists of $n$ consecutive half-open unit cells, indexed $0,\ldots,n-1$. Its table takes two bits $l,r$ and outputs a random row
$$
                        w=(w_0,\ldots,w_{n-1})\in\{0,\ldots,m\}^n .
$$
For each bit pair the specified weights are nonnegative and sum to one. A zero is a vacancy. The positive entries are distinct. If adjacent entries are positive, the left one must be smaller. The first entry must vanish when $l=0$ and the last when $r=0$.

Use these marginal tests, one for each $1\le t\le m$.

* Conditional on both bits, the first and last entries equal $t$ with probabilities $2pl/m$ and $2pr/m$, respectively.
* At every other cell the probability of $t$ given **either one** of the two bits, averaging the other as a fair bit, is $p/m$.

Tile the line by blocks with origins $nj+V$, $j\in\mathbb Z$, with an independent uniform shift $V$ on $[0,n)$. Give each seam between blocks an independent fair coin. If it points left, give the block on its left permission $r=1$ and the other block $l=0$. Otherwise give them $r=0$ and $l=1$. Each block therefore sees independent fair bits. Given the coins draw its row independently of all other blocks.

Independently in each block sort $m$ fresh independent uniform numbers on $(0,1)$ as $U_1<\cdots<U_m$, also independently of all the rows and coins. Place a point in cell $i$ at offset $U_{w_i}$ from its left edge when $w_i>0$.

The process is stationary by the shift and invariance under block translations. It is also ergodic under the full translation action. Indeed, relative to any fixed shift the marked sequence is a factor of an iid sequence, so an invariant event has probability zero or one given the shift. The conditional probability as a function of the shift is invariant under circle translations and hence constant almost everywhere. Distances are strictly larger than one by the adjacent-rank condition and the seam rule. There are finitely many points in every bounded set.

The sum of the $m$ rank densities is $m$, since sorting preserves their counting measure. Each cell has intensity $p$ with a uniform offset, on averaging over the two independent fair bits. For two cells of different blocks the joint intensity of offsets is $p^2\,dx\,dy$ on the unit square, except that two cells touching the same seam cannot both be occupied. In fact nonneighboring blocks are independent before the global shift, in block coordinates. Adjacent blocks are independent given their shared coin. For the cell next to the coin the conditional intensity is either zero or $2p$, and every other cell in that block has conditional intensity $p$. This proves the assertion, including when a cell is at the far end of its block.

## 2. The remaining table tests

For integers $j\ge1$ and $d\in\mathbb Z$, let
$$
    W_{j,d}=\mathbb E\sum_{0\le i<i+j<n}
          \mathbf 1_{\{w_i>0,\ w_{i+j}>0,\ w_{i+j}-w_i=d\}} ,
$$
averaging one block's table with fair independent bits. In particular $W_{j,d}=0$ for $j\ge n$ or $|d|\ge m$.

For $1\le j\le n$ and $0\le k\le m-1$ require
$$
  m(W_{j,k+1}+W_{j+1,k-m})
   +p^2\left(
       j\mathbf 1_{\{j>1\}}\frac{m-1-k}{m-1}
       +\min(j+1,n)\frac{k}{m-1}
      \right)=np^2 .                                                 \tag{1}
$$
This is the entire additional test. In particular the table allows substantial dependence within a block. It is the distribution of **differences** averaged over the starting cell that matters.

## 3. Why the tests suffice

For each starting block, count all ordered left-to-right pairs whose first point belongs to it. Let $\nu$ be the expected counting measure of their positive displacements, using block coordinates. The stationary factorial measure on $x<y$ is
$$
                         \frac{dx}{n}\,\nu(d(y-x)).
$$
Indeed, when summing a nonnegative test over all starting blocks, all have the same expected pair measure in block coordinates. Integrating their translations over $V$ and summing over the block index gives one integral over the full line divided by $n$. An additional translation by the first point's within-block location leaves that integral unchanged. This argument needs no independence of displacement and first location.

Fix a distance $j+u$, $j\ge1$, $0<u<1$. The endpoints must be in cells at index distance $j$ with offset difference $u$, or at index distance $j+1$ with offset difference $u-1$. Use the Bernstein polynomials
$$
                   B_k(u)=\binom{m-1}{k}u^k(1-u)^{m-1-k}.
$$

Within a block the spacing of ranks differing by $d>0$ has density $m B_{d-1}(u)$. The $m+1$ spacings including the two ends of the unit interval are uniform on the simplex by the constant density of the sorted sample. Summing $d$ of them gives the beta density with parameters $d,m+1-d$. With reversed ranks the positive difference is $1-u$, and $B_{d-1}(1-u)=B_{m-d}(u)$. Thus the first term of (1) is the same-block coefficient of $B_k(u)$ in the density of $\nu$.

Between blocks, at index distance $j$ there are $\min(j,n)$ choices of starting cell for which the second cell is in another block. At $j=1$ the sole such pair is forbidden. All other such pairs have density $p^2(1-u)$ for the positive offset difference, by §1. At index distance $j+1$ the corresponding density is $p^2u$. Since $\sum B_k=1$ and $\sum k B_k=(m-1)u$, this gives the second term of (1) for $1\le j\le n$. For $j>n$ both terms between blocks have multiplicity $n$ and there are no same-block terms.

Consequently $\nu$ has density $np^2$ above one and vanishes below one. All spacing laws involved are absolutely continuous, so no mass remains at the omitted integers. Reversing the ordered pairs now gives the claimed full pair measure. Independent thinning gives every lower density with the same pair correlation.
