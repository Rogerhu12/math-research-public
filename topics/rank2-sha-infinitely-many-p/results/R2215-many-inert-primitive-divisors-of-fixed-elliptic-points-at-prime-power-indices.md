# R2215 — Many inert primitive divisors of fixed elliptic points at prime-power indices

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-many-inert-primitive-divisors-of-fixed-elliptic-points-at-prime-power-indices.md)。以下保留全部证明正文。

# Many inert primitive divisors of fixed elliptic points at prime-power indices

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $T=(0,15)$, of order three. There is a fixed nontorsion $P\in E(\mathbf Q)$ with the following property. For all integers $H,B\ge1$ there is a set of positive relative natural density among the primes $p\equiv1\bmod3$ such that the following holds **simultaneously for every $1\le j\le B$**.

* There are at least $2H+1$ distinct good rational primes $q$ inert in $K$ at which the **entire reduction** of the fixed rational point $3^H P$ has exact order $p^j$.
* One such prime can be taken with $\overline P$ itself of exact order $p^j$. For every $0\le r<H$ and $\epsilon=\pm1$ one can take a prime at which $\overline{3^rP+\epsilon T}$ has exact order $p^j$. At this prime the order of $\overline P$ is exactly $3^{r+1}p^j$, and $3^r$ times its 3-primary component is $-\epsilon\overline T$. These labels separate the $2H+1$ primes, and the different depths $j$ also give distinct primes.
* At each indicated prime $q$, the point $[p^j]3^HP$ is already in the $q$-adic formal group. Its unique formal $p^j$-division differs from the globally fixed $3^HP$ by a point primitive in both CM slots of $E[p^j]$. Over $K$ the single formal division point generates $K(E[p^j])$. The square of Frobenius at the fixed inert prime $11$ reads the entire order for $p>3$.

The conclusion holds inside any fixed reduced prime progression imposing $p\equiv1\bmod3$, with positive relative natural density there. Any specified finite set of possible conductor primes $q$ can be excluded. The point $P$ can be obtained by taking a sufficiently divisible multiple of any given nontorsion rational point. Independent starting points can be used simultaneously, with the same positive-density set of $p$ as described below. No assertion about distinctness between the lists of *different* starting points is needed.

## Signed integers for one point and its two three-torsion translates

Choose $P$ once in the formal subgroup at $2,3,5$. Such a nontorsion multiple exists since the local point groups modulo these formal neighborhoods are finite and $E(\mathbf Q)$ has rank two. The tangent at $T$ is $y=15$ with triple contact, giving its stated order. Write $x(Q)=A_Q/B_Q^2$, $y(Q)=C_Q/B_Q^3$ in primitive coordinates with $B_Q>0$ on this integral equation. For odd $n$ let $\psi_n$ be the usual division polynomial, normalized to have leading term $n x^{(n^2-1)/2}$. For $Q=P$ use the signed integer
$$
                         D_n(Q)=B_Q^{n^2-1}\psi_n(Q).
$$
For $Q=W+T'$ with $W=3^rP$ and $T'=T$ or $-T$, use
$$
                  D_n(Q)= B_Q^{n^2-1}\frac{\psi_n(Q)}{\psi_n(T')}.
                                                                    \tag{1}
$$
Only $n\equiv1\bmod6$ is used, including $n=1$. In all cases
$$
      D_n(Q)\in\mathbf Z,\qquad (D_n(Q),30)=1,\qquad D_n(Q)\equiv1\bmod3
                                                                    \tag{2}
$$
for $n=p^j$ with $p>5$ as in the statement. We verify integrality and the sign-sensitive congruence, including the potentially nonminimal reduction at $2$.

For $Q=P$ every bad prime divides $B_Q$, and the integral homogenized numerator reduces there to $n A_Q^{(n^2-1)/2}$, a unit. At $3$ this is one. For a translate first observe that $\psi_n(T')$ is a nonzero integer supported at $2,3,5$ and possibly primes dividing $n$. In fact even at a good prime dividing $n=p^j$, the reduction of the integral $T'$ has order three, so is not killed by $[n]$; the multiplication formula at a finite nonidentity point gives $\psi_n(T')$ a unit there as well. One may alternatively use the elementary recurrence for division polynomial values at a point of exact order three. At the bad primes we use the rational function $f_{-T'}=y-y(-T')$ with divisor $3[-T']-3[O]$. Translation by $T'$ with $nT'=T'$ gives exactly
$$
       \left(\frac{\psi_n(W+T')}{\psi_n(T')}\right)^3
             =\psi_n(W)^3\,\frac{f_{-T'}(nW)}{f_{-T'}(W)^{n^2}}.    \tag{3}
$$
Indeed the divisors agree as functions of $W$ by applying $[n]^*$ to $[-T']-[O]$ and subtracting $n^2$ times that divisor. With formal parameter $t=-x/y$ at $O$, one has $\psi_n\sim n t^{-(n^2-1)}$, $f_{-T'}\sim-t^{-3}$ and $t(nW)\sim n t(W)$, which gives the displayed constant. The leading signs cancel since $n$ is odd.

For each bad prime $\ell$, $W$ remains formal. The integral formal expansions give
$$
  \psi_n(W)t(W)^{n^2-1}\equiv n,\quad
  f_{-T'}(W)t(W)^3\equiv-1,\quad
  t(nW)/t(W)\equiv n\pmod\ell.
$$
All three expressions are units for $\ell=2,3,5$; the same middle congruence applies at $nW$. It follows that the cube of the ratio on the left of (3) is a unit congruent to one. At $3$, cubing is the identity on $\mathbf F_3^\times$, so the ratio itself is congruent to one. The point $W+T'$ has integral coordinates at the bad primes: in the formal neighborhood of $O$, translation to an integral point $T'$ gives integral affine coordinates sufficiently close to those of $T'$. If desired choose the original formal neighborhood smaller at the outset, by continuity at the finitely many bad places; it is preserved by every integer multiplication. Hence $B_Q$ is a unit at the bad places and its even exponent contributes one modulo $3$. Away from these places $B_Q^{n^2-1}\psi_n(Q)$ is the usual integral homogenization. This proves (2). The elementary reduction of division polynomials used here can also be seen from the pullback of the zero section under multiplication on a smooth good Weierstrass model: at a finite point $\psi_n$ vanishes precisely when its multiple is the identity, including on the ordinary good fiber in characteristic dividing $n$.

## The primitive factor at each depth

Fix one of the finite set of $Q$'s, and exclude $p$ dividing any of their denominators. At a good prime $\ell\ne p$ not dividing $B_Q$, the $\ell$-valuation of the absolute homogenized division value at $Q$ is the valuation of the local denominator of $nQ$. Indeed the multiplication formula $x(nQ)=\phi_n(Q)/\psi_n(Q)^2$ has coprime specialized numerator and denominator at good reduction; a zero of the denominator maps to the identity and has unit homogeneous numerator. The smooth local parameter at the zero section gives the same valuation. The normalization by $\psi_n(T')$ is a unit at this place. If $\ell\mid B_Q$, the reduction $n A_Q^{(n^2-1)/2}$ shows that $\ell$ is absent for $\ell\ne p$. At $\ell=p$ all the indicated values are integral by (2) and the support of the normalizing constants just proved. On the smooth good ordinary fiber the exact same denominator identity holds at nonidentity rational points; alternately one may ignore the factor $p$ throughout since $p\equiv1\bmod3$.

Consequently an inert factor $q$ of the primitive quotient
$$
                  \frac{D_{p^j}(Q)}{D_{p^{j-1}}(Q)}               \tag{4}
$$
with positive valuation gives $\operatorname{ord}(\overline Q)=p^j$ exactly. An old good $q\ne p$ already dividing the earlier term has the same valuation at both indices, since multiplication by $p$ is an isometry to first order on the $q$-adic formal group. For all good $\ell\ne p$ the valuation in (4) is nonnegative; it is zero at bad primes. For clarity the quotient may first be considered in $\mathbf Z[1/p]$. Clearing its denominator by a power of $p\equiv1\bmod3$ does not change its sign or residue modulo three, and cannot create any inert factor.

## Simultaneous real signs on prime indices

The real elliptic curve is connected, with $E(\mathbf R)=\mathbf R/\Omega\mathbf Z$ for its positive real period $\Omega$. Write the normalized real parameter of $P$ as $\theta\in(0,1)$, irrational by nontorsion. For a real point with normalized parameter $0<\xi<1$, away from the $n$-torsion, the sign of $\psi_n$ for odd $n$ is $(-1)^{\lfloor n\xi\rfloor}$. Indeed the real sigma function has simple zeros at the real periods, is positive just to the right of zero, and changes sign on translation by one period. The sigma quotient $\sigma(nz)/\sigma(z)^{n^2}$ has the correct divisor and positive leading normalized coefficient $n$ for odd $n$. This is the real sign mechanism of [Silverman–Stephens](https://arxiv.org/abs/math/0402415). In particular $\psi_n(T')>0$ for $n\equiv1\bmod6$ since the parameter of $T'$ is $1/3$ or $2/3$.

Consider the following finite list of real parameters:
$$
             z=\theta,\qquad
             z=3^r\theta+d,\quad 0\le r<H,\quad d\in\{1/3,2/3\}.
$$
The associated point parameter is $\xi=\{z\}$. None of these $z$ are integers. For $1\le j\le B$, require that
$$
                          p^j\theta \ \text{is close to}\ 
                            \theta+j \pmod{2}.                        \tag{5}
$$
Choose open intervals sufficiently small that after all the indicated multiplications by $3^r$ their errors are smaller than the distances of all the $z$ from integers. At $n=p^j\equiv1\bmod6$, $(n-1)d$ is an even integer and $n$ is odd. Since $3^r$ is odd one obtains $n z\equiv z+j+\text{small error}\pmod2$. Subtracting $n\lfloor z\rfloor$ gives $\lfloor n\{z\}\rfloor\equiv j\bmod2$. Hence **all** signed $D_{p^j}(Q)$ have sign $(-1)^j$, including the translated normalizations (1). The initial $D_1$ is one.

The vector $(p\theta,p^2\theta,\ldots,p^B\theta)$ is equidistributed modulo $2$ as primes run through the indicated fixed reduced progression. For every nontrivial Fourier mode the associated real polynomial in $p$ has an irrational leading coefficient. The polynomial prime-equidistribution theorem of Vinogradov and Rhin therefore gives cancellation. A finite additive Fourier expansion imposes the fixed residue progression by adding rational linear terms, preserving the irrational nonconstant coefficient, and the prime number theorem in reduced progressions normalizes the count. This proves the joint assertion by the Weyl criterion. The open box (5), for example taken with intervals of fixed sufficiently small radii, thus has positive relative natural density. The same argument works for independent starting points: their normalized real logarithms together with $1$ are rationally independent, since a rational relation would make an integral combination of the points torsion. The highest nonzero coefficient of any joint Fourier mode is therefore still irrational. [Rhin, *Sur la répartition modulo un des suites $f(p)$*](https://doi.org/10.4064/aa-23-3-217-248).

On this box the quotient (4) is negative and, by (2), congruent to $1\bmod3$. After multiplying its absolute value by any necessary power of the split prime $p$ to clear denominators, the resulting positive integer is $2\bmod3$. It has a prime factor $q\equiv2\bmod3$ of **odd** valuation. This prime is outside $2,3,5$, differs from $p$, and is a good inert factor with positive valuation of the primitive quotient. Thus $\overline Q$ has exact order $p^j$. A fixed finite set of $q$ cannot occur for sufficiently large $p$ since their residue group orders are fixed.

At the unshifted prime the entire $\overline P$ has order $p^j$. At a translated prime, the equality of its prime-to-$p$ part with zero gives $3^r\overline P\big|_{(3)}=-\epsilon\overline T$, where the notation means projection to the 3-primary subgroup. The order there is exactly $3^{r+1}$. All components away from $3,p$ are zero because multiplication by $3^r$ is invertible on them, and multiplication by $3^r$ preserves the exact $p$-order $p^j$. The two signs at a given $r$ are distinct because $\overline T$ remains of order three. This proves both the number of distinct primes and the assertion for the same point $3^HP$ at all of them.

## The field of each true formal division

Write $W=3^HP$. At every indicated $q$ we have $[p^j]\overline W=0$ exactly, so $[p^j]W$ belongs to the formal group without scaling. Good reduction and $q\ne p$ give a unique formal $p^j$-division $F$. It is an actual algebraic point at the chosen embedding, because $[p^j]F=[p^j]W$. The difference $F-W$ belongs to $E[p^j]$ and has reduction $-\overline W$ of exact order $p^j$. Rational $q$-Frobenius fixes the point in the local field: $W$ is rational and $F$ is the unique formal root over $\mathbf Q_q$. Since $q$ is inert in $K$, this Frobenius interchanges the split CM slots of the torsion. Thus each component has order $p^j$. Over $K$ the torsion action is diagonal, and an automorphism fixing this point fixes both cyclic slots. It follows that $K(F)=K(E[p^j])$. At the inert good prime $11$ the square of rational Frobenius acts on the CM Tate module by $-11$, so on this torsion difference the operator $\operatorname{Frob}_{11}^2-1$ has the full order for $p>3$, as in the fixed Frobenius computation of [R2198](../notes/2026-12-12-saturating-genuine-euler-point-lattices-and-reading-a-tame-crossing-at-one-fixed-frobenius.md).

In particular the conductor primes here satisfy $p^j\mid q+1$ by the inert good reduction formula $\#E(\mathbf F_q)=q+1$. The proof supplies full primary order for an actual globally fixed point with no varying prime-to-$p$ multiplier. It does not prescribe the value of a higher Selmer lift at $q$, the extra divisibility of $q+1$ by $p$, or the ramified trace-point entry of [R2188](../notes/2026-12-11-a-skew-matrix-of-reductions-of-true-trace-points-recovers-every-ordinary-truncation-using-only-residual-selmer-input.md). In particular the horizontal branch nonvanishing here does not yet prove finiteness of the original primary group at these $p$.
