# Cyclotomic defect bounds for an actual double-primitive numerator minor

Retain the two degree-ninety sections $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ and the original numerator ideal $J_m(M)$. For a good inert $p$ outside the fixed old exceptions, let $F=F_p$ be the bounded ratio in the [all-layer moment determinant](2026-12-10-an-all-layer-hankel-bound-for-the-nonconstant-children-of-every-physical-disk.md), with $F(X-1)=\int X^t\,d\mu(t)$. Impose the bad-prime condition of the native comparison, which gives $F(0)=F'(0)=0$. Thus both the total mass and the total first moment vanish in characteristic zero. We keep the factor $1/(x+y)^2$ of the original ideal in every entry below.

Take $b,d>0$, $p\mid d$, $p\nmid b$, and $p+1\mid M$. Put $x_0=g_p^M$, $\tau=v_p(x_0-1)=1+v_pM$, $v=v_p(d)$. Take $b\ge2m$ and choose $M$ divisible by the old stride. For $I,J$ lists of $m$ distinct nonnegative integers, put $a_{ij}=b+d(i+j)$ and
$$
       K(X)=\det_{i\in I,\,j\in J}\frac{F(X^{a_{ij}}-1)}{a_{ij}^2}
                \in\mathcal O[[X-1]] .
$$
At $x_0$ the determinant is the physical double-primitive minor
$$
      K(x_0)=
       \det\frac{h_{Ma_{ij}}(C)}{a_{ij}^2 h_{Ma_{ij}}(V)}.         \tag{1}
$$
The two lists of integer arguments for the numerator ideal can be taken as $b+di$ and $dj$. Their sums satisfy the required positive-tail cutoff. There exists a nonzero minor of this form for every $m$. Indeed if all these minors vanished at $x_0$, the infinite weighted matrix would have finite rank. Multiplication entrywise by $a_{ij}^2$ increases rank by at most a factor of three: expand $(b+di+dj)^2$ as a sum of three products of a row factor and a column factor. The resulting undivided matrix has infinite rank by the full support and the polynomial moment argument in the linked source. As before a finite set of retained bad primes can use one algebraic number in (1), by choosing $d,M,b$ admissible at all, and taking lists giving a nonzero value at one of them. The bounds concern this specific admissible minor.

## The forced origin and the mixed integral ideal

Set $D=m(m-1)$, $E=m(m+1)$. Then
$$
 K(X)\in (X-1)^E\mathcal O[[X-1]]
       \ \cap\ (d,X^d-1)^D\mathcal O[[X-1]].                       \tag{2}
$$
For the first inclusion put $u=\log X$ formally in characteristic zero. Because the first two moments vanish the entry has expansion $\sum_{l\ge0} c_{l+2}a_{ij}^{l}u^{l+2}$. Factor $u^{2m}$ from the determinant. Expand each $(b+di+dj)^l$ in the row label $i$ and the column label $j$. Each term of bidegree $(s,t)$ has $s+t\le l$. In a nonzero determinant term there must be $m$ linearly independent row monomials and $m$ independent column monomials, so the remaining total degree is at least $D$. This proves order at least $E$ in $u$ and hence in $X-1$. The starting series is integral because each $a_{ij}$ is a $p$-unit; division by the monomial $(X-1)^E$ retains integrality.

For the second inclusion set $Y=X^d-1$ and $[t]=(X^{dt}-1)/Y$. All coefficients of $[t]$ are bounded continuous functions of $t$. Expand the row contribution of $X^{d i t}=(1+Y[t])^i$ by its binomial coefficients, and similarly on the column side. Independently expand the reciprocal square on the integer grid:
$$
 (b+di+dj)^{-2}
   =\sum_{\beta,\gamma\ge0}
      (-1)^{\beta+\gamma}(\beta+\gamma+1)
      \binom{\beta+\gamma}{\beta} b^{-2-\beta-\gamma}
             d^{\beta+\gamma}i^\beta j^\gamma .
$$
The middle matrix in this factorization has integral moment entries and the displayed integral factors. On the row side, a vector indexed by $(u,\beta)$ is the polynomial $\binom{i}{u}i^\beta$, of degree at most $u+\beta$, times $Y^u d^\beta$; it is integral at each row label. On the other side the analogous vectors have degree at most $w+\gamma$ and factor $Y^w d^\gamma$. For any $m$ linearly independent one-variable polynomials the sum of their degrees is at least $m(m-1)/2$. Cauchy–Binet on a finite truncation therefore puts each determinant term in $(d,Y)^D$. As $d$ is in the maximal ideal, the reciprocal-square expansion converges in the complete local ring, and the ideal is closed. This proves (2).

There is a numerical consequence which keeps both costs. With $T=X-1$, the coefficient of $T^j$ in $(1+T)^d-1$ has valuation at least $v-v_p(j)\ge v-j/p$ for $j>0$. This follows by writing $\binom d j=(d/j)\binom{d-1}{j-1}$. The bound also holds vacuously beyond the degree. Consequently every coefficient of $T^l$ of an element of $(d,Y)^D$ has valuation at least $vD-l/p$. There are no terms below $E$ in $K$. Evaluating at $x_0$ gives
$$
           v_p K(x_0)\ \ge\ vD+(\tau-1/p)E .                       \tag{3}
$$
This bound is for the marked value of a nonzero minor and includes the $d$-dependence. It does not assert divisibility of the formal series by the product $d^D(X-1)^E$.

## Sparse child vectors at the actual weighted specialization

At layer $n$ let $s=s_{p,n}^{(0)}$ be the number of parents whose true lists of child masses are nonconstant. Put
$$
        B(m,s)=\sum_{j=0}^{m-1}\lfloor j/s\rfloor\qquad(s\ge1).
$$
For every primitive $\zeta$ of order $p^n$ one has
$$
                       v_p K(\zeta)\ \ge\ 2v B(m,s).                 \tag{4}
$$
If $s=0$ then $K(\zeta)=0$. Write $q=p^{n-1}$. On a parent indexed by $u\bmod q$, the weighted Fourier value entering $F(\zeta^{b+d(i+j)}-1)$ is $w_u z_u^{i+j}$, where $z_u=\zeta^{du}$ and $w_u$ is $\zeta^{bu}$ times the $p$-point Fourier transform of that parent's mass list at $\zeta^{bq}$. Thus at most $s$ weights survive, all integral at $p$. Expand the reciprocal square as above. With indices $(u,\beta)$ and $(u',\gamma)$ the two outside matrices have entries $z_u^i i^\beta d^\beta$ and $z_{u'}^j j^\gamma d^\gamma$. The middle matrix vanishes unless $u=u'$, and there its entries are the integral coefficients of the reciprocal-square expansion times $w_u$. There are at most $s$ indices of each outside degree. In any nonzero Cauchy–Binet term the sum of the selected $\beta$ is at least $B(m,s)$ and the sum of the selected $\gamma$ is at least the same number. This proves (4) by passing to the limit. The factor two uses both ends of the same weighted matrix.

Finally suppose that $K(x_0)\ne0$ and let
$$
                       A=v_p K(x_0)-\tau E\ge0.
$$
There are at most $A$ levels $n$ for which
$$
       \varphi(p^n)>E,\qquad s=0\ \text{or}\ 2vB(m,s)\ge A+2,       \tag{5}
$$
where the totient condition applies in both cases. Indeed the value of $K(X)/(X-1)^E$ at every such primitive layer has valuation at least $A+1$, since $(X-1)^E$ has valuation strictly smaller than one there. The successive monic-division argument of the all-layer bound, using $v_p\Phi_{p^i}(\zeta_{p^j})=p^{i-j}<1$ for $i<j$, would force its value at $x_0$ to have valuation at least $A+1$ if there were $A+1$ such levels. This contradicts its definition. Only the exact monomial factor from (2) has been subtracted in this counting step. Subtracting the mixed-ideal lower bound (3) a second time would require further divisibility on the full disk.

Formula (4) gives an actual finite-layer valuation gain in the double-primitive determinant even though multiplying a sparse Fourier kernel by $a_{ij}^{-2}$ can make its ordinary rank full. Formula (5) controls exceptional levels from the same algebraic numerator minor. The argument does not establish a sufficiently small upper bound for this residual valuation as $m,M$ and the study primes vary.