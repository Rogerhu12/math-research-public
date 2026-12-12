# R2502 — All Witt depths of the full Heegner derivative on the same study-prime quaternion lattice

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-witt-depths-of-the-full-heegner-derivative-on-the-same-study-prime-quaternion-lattice.md)。以下保留全部证明正文。

# All Witt depths of the full Heegner derivative on the same study-prime quaternion lattice

Retain $E:y^2=x^3+225$, $N=24300$, $p\nmid\#E(\mathbf F_{p^2})$ sufficiently large, and the notation of [the harmonic quadratic ternary theta theorem](../notes/2026-12-12-the-full-first-heegner-derivative-as-one-harmonic-quadratic-ternary-theta-series-at-the-study-prime-itself.md). In particular all sufficiently large $p$ inert in the target CM field qualify. Let $m\ge1$, and choose $q$ inert in the target CM field with $p^m\mid q+1$. We use maximal Heegner fields $F$ split at the old bad primes and inert at $p,q$. Put $k=\mathbf F_{p^2}$ and $W=W(k)$.

There is one ternary theta series of weight $L+3/2$ with harmonic homogeneous coefficients of even degree $L$ whose fundamental coefficient at $d$ is
$$
                    2(-d)^{L/2}S_{F,m}\pmod {p^m}.                    \tag{1}
$$
Here $-d=\operatorname{disc}(F)$ is subject to the old and $q$ residue choices in the previous theorem. The scalar $S_{F,m}$ is the actual one-prime derivative with all its Hilbert classes, read by the target logarithm divided by $p$ at the unramified quadratic study place, modulo $p^m$. No congruence condition at $p$ is added to the lattice. The degree can be fixed in terms of $p,m$ and the old modular problem before choosing $q$. At $m=1$ the previous theorem gives $L=2$. In the explicit range $2\le m\le p-2$ one can take $L=p^{m-1}-1$. At arbitrary depth all sufficiently large $L=p^M-1$ work.

A nonzero coefficient, including a **nonunit** modulo $p^m$, forces finiteness of the entire usual $\Sha(E/\mathbf Q)[p^\infty]$. At a supersingular marked Cartan fiber with nonzero residual derivative slope, every element of $W/p^m$ is attained by infinitely many genuine maximal CM embeddings at that individual fiber. Formula (1) sums the entire orbit; the individual statement does not supply its nonvanishing.

## One deformation coordinate at all depths

Use the same local matrix for an embedded trace-zero vector $\beta$ on a supersingular crystal,
$$
                  \begin{pmatrix}u&pb\\c&-u\end{pmatrix},
          \qquad u^\sigma=-u,\qquad c=b^\sigma,\qquad
                         -n(\beta)=u^2+pbc .
$$
For inert CM generators $u$ is a unit. The Hodge line of the lift is $e_2+p x e_1$. Invariance now gives the exact equation
$$
                 pc x^2-2ux-b=0,\qquad
           x=-{b\over u+\sqrt{u^2+pbc}},
           \qquad \sqrt{u^2+pbc}\equiv u\bmod p.                      \tag{2}
$$
This square root and (2) exist uniquely in $W$. Modulo every $p^{m+1}$ the line is the unique one lifting $ke_2$ stable under the embedded unramified integer ring. Indeed [Grothendieck–Messing, *The Crystals Associated to Barsotti–Tate Groups*, deformation chapter](https://doi.org/10.1007/BFb0058301) applies to $W/p^{m+1}\to k$ with the standard nilpotent divided powers on $p$. The matrix preserves the line exactly by (2). Endomorphisms lift precisely when they preserve the filtration, and the eigenvalue difference is a unit. This description is compatible with passage to every smaller precision. It concerns unramified lifts, where the divided powers of $p$ are nilpotent at each finite stage.

For the old supersingular vertex $s$ and the given $\beta\bmod q$, call the actual cyclic derivative map $A_{s,\beta_q}$ as before. Prime-to-$p$ structures lift uniquely. The local scalar
$$
        J_m(x)={\log_E([B]A_{s,\beta_q}(x))\over p B}\pmod {p^m},
                       \qquad B=\#E(k),
$$
is, on the complete $x$-chart, a polynomial in $x$ with coefficients in $W/p^m$. We need a polynomial in that one variable, without a separately introduced conjugate variable. For this use the constant source $p$-divisible group over $k[X]$ and the divided-power thickening $W_{m+1}[X]\to k[X]$, with $W_n=W/p^n$. The crystal is the constant base extension. The line $e_2+pX e_1$ gives its deformation by the same theorem and hence the deformation of the elliptic curve by Serre–Tate. Its special fiber as a marked elliptic curve is constant over $k[X]$. The actual maps of elliptic and modular curves evaluate on this family. After multiplication by $B$ the image is in the formal group on the nilpotent ideal $pW_{m+1}[X]$. The divided logarithm is a finite polynomial there: in a formal parameter $pY$ the degree-$i$ coefficient of $p^{-1}\log_E(pY)$ has valuation at least $i-1-v_p(i)$. This defines a polynomial over $W_m[X]$ independent of the choice of a lift of $Y$. Specialization gives precisely $J_m(x)$.

The polynomial degree can be bounded before choosing any new $q$. There are finitely many old supersingular vertices $s$ at level $N$. Choose for each an integral local modular parameter centered at its reference lift, using the smooth formal neighborhood of the old marked point. Its evaluation on the preceding family is a fixed polynomial in $pW_{m+1}[X]$, independent of $q$. All marked $q$-maps on the completed neighborhood are integral formal maps once a lift of their prime-to-$p$ projective marking is fixed; completion at such a marking is étale over the original neighborhood. Substituting the common nilpotent parameter uses finitely many coefficients, uniformly in the map. For instance differences from the constant target section use powers of the old parameter through degree $m$ modulo $p^{m+1}$. The preceding logarithm gives a further bound depending only on $m$ for its powers after division by $p$. This bounds the degrees of possible $J_m$ by a fixed integer $J$ for the old problem at $p,m$. The integral constants or coefficients themselves may vary with every $q$ and marking.

For $m\le p-2$ we have the more precise shape
$$
                  J_m(x)=C+\sum_{j=1}^{m} p^{j-1}c_j x^j\pmod {p^m},
                              \qquad c_j\in W.                         \tag{3}
$$
To see this, on the base $W[T]/(p,T)^{m+1}$ use the Hodge line $e_2+T e_1$ over the constant closed fiber. The ideal $(p,T)$ admits the usual divided powers through degree $m$ since all those factorials are units; the higher divided powers vanish, compatibly with the canonical ones on $p$ since $m\le p-2$. Grothendieck–Messing and Serre–Tate again give the family. Subtract the target value at $T=0$ using the elliptic group law. The formal logarithm of this displacement has no constant term and has integral coefficients through degree $m$. Substituting $T=p x$ and dividing by $p$ proves (3). In every depth the polynomial $J_m$ reduces modulo $p$, as a polynomial on the whole chart, to $C_0+\lambda x$ from the first-order theorem.

## Approximating the true reading by one degree of solid harmonics

Work over $W[1/p]$, in independent coordinates $u,b,c$ after splitting the two conjugate coordinates of $b$. Put $v=pc$, $D=u^2+bv$ and $r=\sqrt D$ on the chart $r\equiv u\bmod p$. The inverse-form Laplacian, up to a scalar, becomes
$$
                         \Delta=\partial_u^2+4\partial_b\partial_v .
$$
Set $x=-b/(u+r)$. This degree-zero function satisfies $\Delta x=0$ and $(\partial_u x)^2+4(\partial_b x)(\partial_v x)=0$. Indeed from $vx^2-2ux-b=0$ and $r=u-vx$ its three first derivatives are $-x/r,-1/(2r),x^2/(2r)$, and direct differentiation gives $\Delta x=(x(r+u)+b)/r^3=0$. Thus $\Delta x^j=0$ for every $j$. The Euler identity for degree zero gives orthogonality of its gradient to the radial gradient. Since $\Delta r^l=l(l+1)r^{l-2}$, the Kelvin transform $r^{-1}x^j$ is harmonic as well.

For even $L\ge j$ use the exact solid harmonic
$$
 H_{L,j}=(-1/2)^j b^j
       \sum_{0\le t\le (L-j)/2} C_{L,j,t}\,
               p^t u^{L-j-2t}(bc)^t,\qquad
 C_{L,j,t}={(-1)^t\over4^t}
       {\binom{L-j}{2t}\binom{2t}{t}\over\binom{t+j}{j}} .           \tag{4}
$$
The initial coefficient is one inside the sum. Harmonicity follows successively from the ratio
$$
       -{(L-j-2t+2)(L-j-2t+1)\over4t(t+j)}.
$$
For $u$ a unit the desired expression $r^Lx^j$ has series in $U=pbc/u^2$, with common prefactor $(-1/2)^j b^j u^{L-j}$ and coefficient series
$$
            (1+U)^{L/2}
                    \left({2\over1+\sqrt{1+U}}\right)^j .             \tag{5}
$$
For fixed $t,j$ the coefficients of (4) and (5) are rational polynomials in $L$, and agree at $L=-1$. Indeed (5) at $-1$ represents the harmonic $r^{-1}x^j$, so it obeys the same unique coefficient recurrence with the same initial value. For even nonnegative $L$ the coefficients of (5) are integral at $p$, since $p$ is odd and Hensel's power-series square root and the displayed unit inverse are integral.

For fixed $j$, $v_p\binom{t+j}{j}\le j\log_p(t+j+1)$. Hence $p^t C_{L,j,t}$ has valuation tending to infinity with $t$, uniformly in integral $L\ge j$. The corresponding tail of (5) after inserting $U$ has valuation at least $t$. Choose $T$ so that both tails for every $j\le J$ have valuation at least $m$ for $t>T$. For $L=p^M-1$ with $M$ large, $L\ge J+2T$ and $L$ approaches $-1$ $p$-adically. By the preceding polynomial equality at $-1$, all terms through $T$ agree to precision $p^m$ after the factors $p^t$ are inserted. In particular all coefficients of the resulting solid harmonic are $p$-integral, by the integral series in the initial range and the tail bound elsewhere. We have shown, on unit-$u$ lattice vectors,
$$
                           H_{L,j}\equiv D^{L/2}x^j\bmod p^m .         \tag{6}
$$
On nonunit $u$ every $H_{L,j}$ is zero modulo $p^m$ after increasing $M$: for $t\le T$ use the arbitrarily large nonnegative exponent of $u$, and for $t>T$ use the coefficient tail just proved. Such vectors are exactly those with $p\mid n(\beta)$.

In the explicit range (3), take $L=p^{m-1}-1$. We check the precision without requiring $L$ arbitrarily large. For $j=0$ compare terms $0\le t<m$ in (4) and (5), allowing zero binomials if the exact harmonic sum has ended. For $1\le j\le m$ compare $0\le t\le m-j$ and retain the extra factor $p^{j-1}$ from (3). All denominators in the coefficient polynomials are units in these ranges since $t+j<p$, using the falling-factorial expression with denominator $4^t t!(t+j)!/j!$ for (4). The coefficients at $t=0$ agree exactly. For $t\ge1$ their difference is divisible by $p^{m-1}$ by $L\equiv-1\bmod p^{m-1}$, and the extra $p^t$ suffices. There are enough nonnegative powers of $u$ for the terms compared: $L\ge2m$ for $2\le m\le p-2$, $p\ge5$.

When $j=0$ all coefficients $C_{L,0,t}$ are integral at odd $p$. For $j>0$ with $t+j<p$ the remaining terms vanish at the required precision from $p^{t+j-1}$. When $t+j\ge p$ and $j<p$, at most one of $t+1,\ldots,t+j$ is divisible by $p$. Hence $v_p\binom{t+j}{j}\le\lfloor\log_p(t+j)\rfloor$, and $t+j-1-\lfloor\log_p(t+j)\rfloor\ge p-2\ge m$. These bounds handle all tails. On nonunit $u$ the terms before these tails also vanish: for $j=0$, $t<m$ the valuation is at least $t+L-2t\ge m$, and for $j>0$, $t\le m-j$ it is at least $j-1+t+L-j-2t=L-1-t\ge m$. This proves (6) after combining with the coefficients of (3), including the assertion at nonunit $u$.

## Complete theta coefficients and attainable individual readings

At each old vertex and allowed residue $\beta_q$ take the linear combination of (4) with the coefficients of the physical $J_m$. For the general argument use its polynomial expression and (6), and for the explicit range use (3) and its retained powers of $p$. This is one $p$-integral harmonic homogeneous polynomial of degree $L$, giving $(-n(\beta))^{L/2}J_m(x)$ on the unit chart and zero on its complement modulo $p^m$. Local harmonic polynomials can be approximated by global ones to this precision in the finite-dimensional kernel of the rational Laplacian, as in the quadratic theorem. Sum their ternary theta series with the same automorphism weights and the same old and $q$ coset conditions. The lattice and cosets do not change with the precision; the weight is $L+3/2$.

For a fundamental index prime to $p$ the oriented lifting comparison identifies the two $p$-types with conjugate readings of the complete Hilbert sum. That sum is fixed by the ring class group modulo $p^m$, since $p^m\mid q+1$ and the neighbor norm is zero. Conjugation reverses the derivative weights and acts by minus on the old elliptic quotient, up to a Hilbert ideal translation and cuspidal torsion. Hence its reading is fixed by the nontrivial Witt Frobenius modulo $p^m$ and the two readings coincide. This proves (1) in $W/p^m$. Imprimitive indices prime to $p$ group by optimal conductor and descend by the Hecke norm argument of the quadratic theorem; all scalar rescalings are units at $p$ and the common norm power is retained. Indices divisible by $p$ give zero. Any nonzero coefficient therefore yields a genuine nonzero complete one-prime class modulo $p^m$ for an admissible fundamental field.

If $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, the usual $p$-primary Selmer group has corank at least three, since $E$ has two independent rational points. Thus its finite $p^m$-Selmer group contains a free rank-three submodule over $\mathbf Z/p^m$. In the [finite-level rational Selmer argument](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md), one or two rational localization lines leave a strict vector of full order by Smith reduction. An order-$p$ multiple of any nonzero negative Heegner component can then be detected jointly with the primitive strict vector at a new inert prime; finite-to-transverse exchange contradicts reciprocity. A positive component first exchanges to a negative one at an added prime. The [class-number-free checks](../notes/2026-12-12-reading-a-complete-optimal-hilbert-derivative-from-frobenius-counts-without-a-class-number-or-orbit-degree-denominator.md) and the same scalar and torsion arguments hold modulo $p^m$, and good unramified norm descent applies at the inert $p$-place. This contradicts the nonzero class. This implication accepts positive finite $p$-parts, so it goes beyond a test just for vanishing of $\Sha[p]$.

Finally at any marked supersingular fiber with $\lambda\ne0$, $J_m$ induces a bijection on $W/p^m$. Its reduction is the affine linear polynomial with nonzero slope on the whole $k$-chart. Polynomial Hensel lifting gives a unique lift at each successively specified digit. Each desired $x$ arises from a local maximal unramified embedding: conjugate the reference diagonal trace-zero unit by the integral quaternion unit with displayed matrix $\left(\begin{smallmatrix}1&px\\x^\sigma&1\end{smallmatrix}\right)$. It carries $e_2$ to the desired line. Fix this vector modulo a sufficiently high power of $p$ and the old and $q$ congruences. The norm remains a unit at every prescribed prime. The same squarefree-value theorem for the ternary lattice coset as in the preceding paper supplies infinitely many global fundamental embeddings with that congruence. Their local readings attain the chosen value modulo $p^m$. The complete Fourier coefficient still combines all the embeddings of each such field, and these local bijections alone do not decide that sum.
