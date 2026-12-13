# A linear number of nonreal zeros at every scale forced by one actual field above the quarter power

Let $-D$ be a negative fundamental discriminant, $\chi$ the associated quadratic character, $Y=\log D$ and
$$
               F_D(z)=\frac{L(1+z/Y,\chi)}{L(1+1/Y,\chi)} .
$$
For exponents $0<v<w$ let $B_D(v,w)$ denote the sum of $1/q$ over primes $D^v<q<D^w$ split in this field.

**Theorem (proved).** Fix $v,w$, $b>0$ and $0<\eta<1/4$. There are positive constants $a,c,C,\delta$ depending only on these data. If $D$ is sufficiently large,
$$
                    F_D(0)\ge b,\qquad B_D(v,w)\le\delta ,
                                                                    \tag{1}
$$
then for **every** $C/Y\le r\le 1/8$, at least $crY$ zeros $\rho$ of $L(s,\chi)$, counted with multiplicities, satisfy
$$
             ar\le|\Im\rho|\le r,\qquad
                 0<1-\Re\rho<\eta|\Im\rho| .                       \tag{2}
$$
Moreover $|1-\rho|\gg_b 1/Y$ for every zero.

**Consequence for the original curve.** For each fixed $\xi>0$ and $0<\eta<1/4$ the conclusion holds with constants depending just on $\xi,\eta$ for every sufficiently large actual rotation discriminant $D$ with the enhanced product of [the fixed-power theorem](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) at least $D^{1/4+\xi}$. This includes a single coefficient, arbitrary denominators and the double-depth product for integral invariants. Thus any such sequence must have many zeros off the real axis all the way from the inverse logarithmic scale to a fixed scale, even though an exceptional real zero approaching one on a smaller scale is excluded. We do not know how to rule out (2) unconditionally.

## 1. Normalization and a prime bias

For $\Re z\ge1$ one has
$$
                     |\log |F_D(z)||\ll 1+\log(1+|z|).            \tag{3}
$$
Indeed the logarithm of the Euler product ratio costs at most a constant for all higher powers. For the prime terms use
$$
        \sum_q q^{-1-1/Y}\min(2, |z-1|\log q/Y).
$$
Splitting at $\log q=Y/(1+|z-1|)$ and $\log q=Y$ gives the estimate by Mertens' bounds, also when the first range is empty.

With absolute constants,
$$
 |F_D(z)|\ll (2+|z|)^A\exp(A(-\Re z)_+)
                          \qquad (\Re z\ge-Y/2).                  \tag{4}
$$
For the strip $-Y/2\le\Re z\le1$ use the maximum principle on $F_D(z)\exp(A(z-1))/(2-z)^A$ for a sufficiently large integer $A$. At the left and throughout the strip the crude bound $O(YD(2+|z|))$ follows from partial summation, periodicity, and $L(1+1/Y,\chi)^{-1}\le\zeta(1+1/Y)$. This also justifies the horizontal sides at infinity. At the right use (3). In particular a lower bound $F_D(0)\ge b$ excludes zeros in a fixed disk around zero, by Cauchy's estimate.

Assume the theorem fails. We obtain a sequence $D\to\infty$ with $F_D(0)\ge b$, $B_D(v,w)\to0$, and scales $R=rY\to\infty$, $R\le Y/8$, such that for every fixed $0<a<1$ the count in (2) is $o(R)$. Indeed take $a,c,\delta$ tending to zero and $C$ tending to infinity. Pass to a locally uniform entire limit $F_D\to F$ using (4). Then $F(1)=1$ and $F(0)\ge b$.

Let the signed prime measures
$$
         \frac1Y\sum_q\chi(q)\frac{\log q}q\,\delta_{\log q/Y}
$$
converge vaguely, after extraction, to $\sigma(t)\,dt$. We have $|\sigma|\le1$ by Mertens' bound, and $\sigma=-1$ on $(v,w)$ since the split mass tends to zero and the ramified primes there have negligible mass. Logarithmic differentiation gives for real $s>1$
$$
                   -F'(s)/F(s)=\int_0^\infty e^{-st}\sigma(t)\,dt. \tag{5}
$$
Higher powers cost $O(1/Y)$ and the tails at infinity are uniformly small by partial summation. We will show that the sparse zero count forces $F$ to be a polynomial. In fact (5) would then make it constant or linear by the bound $1/s$ at positive infinity. In the linear case $F(s)=u(s+\lambda)$ with $u>0,\lambda>0$ by reality, positivity on $[1,\infty)$ and $F(0)>0$. Thus the only possible limits $\sigma$ would be zero and $-e^{-\lambda t}$ by uniqueness of Laplace transforms. Both contradict the gap.

## 2. Small growth in the sector with few zeros

Put
$$
           u_D(z)=R^{-1}\log|F_D(Rz)|
$$
on $|z|<2$. The functions are subharmonic and satisfy
$$
 u_D(z)\le A(-\Re z)_++o(1),\qquad
 u_D\longrightarrow0\ \text{locally uniformly for }\Re z>0
$$
by (3)–(4). Consider the connected open region
$$
      \Omega=\{0<|z|<1,\ \Re z>-\eta|\Im z|\}.
$$
On every compact subset of $\Omega$ the number of zeros of $F_D(Rz)$ is $o(R)$, by the contradiction hypothesis and nonvanishing at and to the right of the one-line for the Dirichlet function. Indeed any zeros there have $|\Im z|$ bounded below on this compact set.

It follows that
$$
                  \limsup \sup_Q u_D\le0
                   \quad(Q\subset\Omega\text{ compact}).           \tag{6}
$$
Here are details. In any small disk with closure in $\Omega$, subtract from $u_D$ the sum of $R^{-1}\log(|z-z_j|/4)$ for its zeros $z_j$ with multiplicity. The result is harmonic. The subtracted sum is nonpositive and has $L^1$ norm $o(1)$ since the integrals of the absolute logarithms are uniformly bounded. The harmonic functions are locally bounded above by the mean value property. On a disk meeting the right half-plane they converge locally uniformly to zero, by harmonic compactness and uniqueness on the overlap. Explicitly one can subtract from a common upper bound on smaller disks and use Harnack and the interior derivative bounds, since the integrals on an open subdisk of the overlap stay bounded. Every limit is zero there by $L^1$ convergence. The same argument propagates $L^1$ convergence of the original $u_D$ along finite chains of overlapping disks. Since the original functions are bounded above by these harmonic functions, a finite covering proves (6).

Take
$$
      \arctan(1/\eta)<\theta<\pi/2,\qquad
                      1<\lambda_0<\pi/(2\theta).
$$
In the sector $|\arg(-z)|\le\theta$, $|z|\le1/2$, a harmonic majorant up to a vanishing error is
$$
                        A_1\Re((-z)^{\lambda_0})
$$
for $A_1$ sufficiently large depending only on $\theta,\lambda_0,A$. Indeed on the outer arc it dominates (4), on either ray away from the origin use (6), and on an inner arc of radius $d$ one may add $Ad+o(1)$. First apply the maximum principle on the truncated sector, then let $d$ decrease to zero. Combining with (6) elsewhere and (4) at the origin gives, for each fixed $0<s<1/2$,
$$
           \limsup \sup_{|z|\le s} u_D(z)\le A_1s^{\lambda_0}.       \tag{7}
$$

## 3. Localizing the inverse transform

Let $f$ be the inverse Fourier transform of $F(ix)$ in tempered distributions, with the inverse kernel $e^{itx}$. We show it is supported at zero. Fix $0<d<T$, and take $d\le |t|\le T$. Set $k=sR/2$ with $s$ small and fixed. Consider
$$
           I_D(t)=\frac1{2\pi i}\int_{i\mathbf R}
                    F_D(z)\exp(tz+z^2/k)\,dz .
$$
In distributions $I_D\to f$ by (4), local uniform convergence and dominated convergence on Fourier transforms of smooth compact tests.

The tails $|\Im z|>k$ on the original line contribute $O((1+k)^{A+1}e^{-k})$. Move the central segment to $\Re z=-\operatorname{sgn}(t)e k$ with $0<e<\min(d/2,1/2)$. The modulus of the exponential on the shifted segment is at most $\exp(-ed k/2)$ and on the joining horizontal segments at most $\exp(-3k/4)$. All three segments lie in $|z|\le sR$. By (7) the logarithm of the remaining factor is bounded above by
$$
                    2A_1s^{\lambda_0-1}k+o(k).
$$
Choose $s$ small enough that both exponential savings survive. Thus $I_D\to0$ uniformly on the indicated set. This proves the support assertion. A distribution supported at one point is a finite linear combination of derivatives of its point mass, so $F(ix)$ is polynomial and therefore $F$ is polynomial. This proves the theorem by §1.

## 4. Passage to the enhanced product

We may decrease $\xi$ below $1/8$. Take $v=1/2+\xi/2$, $w=1/2+\xi$. Then $B_D(v,w)\to0$ on the stated family by [the sharp common-value theorem, §8](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md), since otherwise some dyadic interval would contain a full exponent of split primes with exponents strictly between $1/2$ and $2\log_D P$. One may pass to a subsequence where the exponent of $P$ tends to a limit by the fixed-power theorem.

By [the sieved norm bound](R2119-a-small-normalized-quadratic-residue-supplies-split-primes-immediately-past-the-square-root.md) we also have $F_D(0)\gg_\xi1$. Indeed the normalized residue there is comparable to $F_D(0)$. To see this, in the logarithm of the Euler product the exponent-one terms below $D^{1/80}$ change by $O(Y^{-1}\sum_{q<D^{1/80}}(\log q)/q)=O(1)$ on inserting $q^{-1/Y}$. The remaining tail at $1+1/Y$ costs $O(1)$ by partial summation, and higher powers are absolutely summable. Thus (1) applies.
