# Simultaneous Euler units and the fourth augmentation ideal at composite Gaussian conductors

Put $K=\mathbf Q(i)$ and $O=\mathbf Z[i]$. Use the complete arithmetic arrays
$$
 A_{d,\eta}(a)=P_{d,\mathrm{ar}}(aS_{\eta,d}),\qquad
 D_d=4d,\qquad S_{\eta,d}=[D_d^{-1}]/\eta
$$
of [R99's composite-division supplement](R99-supplement-the-original-paired-trace-at-composite-division-ideals.md), for $d=137,219$. For any ordered pair $d,e$ its normalized complete correlation is
$$
 X_\alpha^{d,e}(c)=\frac C\alpha\sum_{a\bmod N\alpha}
       A_{d,\alpha}(a)A_{e,\alpha}(ca),\qquad c\in G_\alpha=(O/\alpha)^\times.
$$
The same fixed positive integer $C$ clears all ordered products, as in the [rational-coordinate supplement](R99-supplement-one-rational-coordinate-for-both-individual-principal-derivatives.md). Each normalized coefficient already belongs to a fixed finite Gaussian alphabet. All original coordinate scalings are retained.

Suppose both original usual $p$-primary groups are infinite at every prime outside a finite set $S$. Enlarge $S$ by the fixed exclusions in R87, R99, R129, R137 and R168, the bounded denominators of the individual arithmetic evaluations, and $2,3,73,137$. There is a positive-density set of split auxiliary primes $Q$ with the following property: for every finite product
$$
                 \alpha=\prod_Q\lambda_Q^{j_Q},\qquad j_Q\ge1,
$$
using either primary orientation at each $Q$, one has
$$
            32X_\alpha^{d,e}\in I_{G_\alpha}^{\,4}O[G_\alpha]
                  \quad\text{for all }d,e\in\{137,219\}.                 \tag{1}
$$
No coprimality between the odd parts of the different $Q-1$ is required. For each fixed sufficiently large odd $p\notin S$ and each $a\ge1$, a positive-density subset has $v_p(Q-1)=a$. One may therefore take arbitrarily many auxiliary factors sharing this study prime. The group in (1) is the full $G_\alpha$, without a separate quotient by $\mu_4$ at each factor.

## Simultaneous units on both physical axes

Fix a Gaussian ray requiring $\lambda\equiv5\bmod8O$ and $N\lambda\not\equiv1\bmod s$ at each odd $s\in S$. At each such $s$ choose a unit residue with this property using the surjectivity of the norm on $(O/sO)^\times$. The conditions are compatible with primarity and give $Q=N\lambda\equiv9\bmod16$. Restrict to degree-one primes in this ray. For every odd $p\notin S$ discard the two residue classes $\lambda\equiv\pm1\bmod pO$.

For the conditions at $p\le Y$, the prime ideal theorem in fixed ray classes and CRT give the original positive density times
$$
           \prod_{\substack{p\le Y\\p\notin S}}
                    \left(1-\frac2{\Phi_K(pO)}\right).
$$
Here $\Phi_K(pO)$ is $(p-1)^2$ or $p^2-1$, so the product has a positive limit. The discarded tails have density zero uniformly as $Y$ grows. In fact, for $Y<p\le X^{1/4}$, the prime-element Brun--Titchmarsh bound with modulus $pO$, of norm $p^2$, gives
$$
 \#\{\lambda:\ N\lambda\le X,\ \lambda\equiv\pm1\bmod pO\}
       \ll_K\frac{X}{\Phi_K(pO)\log(X/p^2)}.
$$
Their sum is $O_K(X/(Y\log X))$. This is Pollack's Lemma 2.5, deduced there from the Hinz--Lodemann ray class estimate, Proposition 2.4; the range here has $\log(X/p^2)\ge\frac12\log X$.

For $X^{1/4}<p\le\sqrt X+1$, count the two lattice cosets in the disk directly, obtaining $O(X/p^2+\sqrt X/p+1)$. Summing even over all integers in this interval gives $O(X^{3/4}+\sqrt X\log X)=o(X/\log X)$. No larger prime can divide the nonzero imaginary part of a degree-one Gaussian prime in the disk. Let $X$ tend to infinity and then $Y$ tend to infinity. The limiting count has the positive density asserted. Take the union with the conjugate ray before passing from prime ideals to rational primes; the intersection is another fixed ray or empty, and both orientations satisfy the sieve conditions.

To prescribe $v_p(Q-1)=a$, choose a norm-one residue $\beta\ne\pm1\bmod pO$. Lift it by its Teichmüller representative and multiply by $1+p^a/2\bmod p^{a+1}O$. Its norm is $1+p^a\bmod p^{a+1}$. Fix this class and sieve the other primes as above. The construction works at any finite collection of specified study primes simultaneously.

If an odd $p\mid Q-1$, all four factors
$$
           1-\epsilon/\lambda,\qquad 1-\epsilon/\bar\lambda,
                          \qquad \epsilon\in\{1,-1\},
$$
are units at every place above $p$. Indeed if $\lambda=\epsilon$ in one residue field, then $\bar\lambda=Q/\lambda=\epsilon$ there as well. In the split case conjugation gives the condition at the other place, so $\lambda=\epsilon\bmod pO$; in the inert case this is already the same residue ring. Both possibilities were removed. This pays the two original reference Euler factors with either old sign.

## The individual unary rows

For $p^a\parallel Q-1$, let $j_{\lambda,p}:(O/\lambda)^\times\to\mathbf Z/p^a$ generate its $p$-primary additive characters. The full usual-to-angular implication in R129/R137, followed by the marked algebraic unit-measure comparison in R168, gives at every place above $p$
$$
 \sum_{b\in(O/\lambda)^\times}j_{\lambda,p}(b)A_{d,\lambda}(b)
                         =0\bmod p^a.                                 \tag{2}
$$
Here the rank-$d$ unit measure has mass zero, so the first angle of its product with the reference unit measure equals its own first moment times the reference mass. All the fixed old scalars and the reference Euler factor are units at this place. The actual opposite division axis is obtained by setting $\bar\pi=\lambda$; the other orientation uses the conjugate comparison and its own original marks. The factor four from the $\mu_4$ summation is a unit at odd $p$. The unweighted unary sum is exactly zero by the unaveraged division formula at the origin and $P_d(O)=0$. A common change from the physical generator to $S_{\lambda,d}$ consequently does not change (2).

As a subsidiary consequence, on $G_\lambda/\mu_4=\langle g\rangle$ of order $M=(Q-1)/4$ the uniquely zero-mean cyclic primitive of this row has coefficients integral outside $S$. The row descends because the original $P_d$ is supported in degrees divisible by four, and its canonical normalization is unchanged by the Gaussian units. Up to the choice of sign for the difference operator, the identity coefficient of the primitive is
$$
                   \frac1M\sum_{b=0}^{M-1}bA_{d,\lambda}(g^b).
$$
The other coefficients differ from it by sums integral outside $S$. Equation (2) clears every odd prime divisor of $M$; the remaining prime 2 is in $S$. This assertion retains the zero-mean normalization. Existence of an unspecified integral additive primitive would not impose that normalization.

Write
$$
        P^\times_{d,\eta}=\sum_{b\in G_\eta}A_{d,\eta}(b)[b].
$$
These rows are integral outside $S$. If $\mu\nmid\eta$, the exact unary deletion formula is
$$
 \operatorname{pr}P^\times_{d,\mu\eta}
       =\big(\epsilon_{d,N\mu}\mu[\bar\mu]-[\mu]\big)P^\times_{d,\eta}.
                                                                         \tag{3}
$$
Indeed the complete $[\mu]$-fibre over $y$ contributes
$\epsilon_{d,N\mu}\mu P_{d,\mathrm{ar}}([\bar\mu]^{-1}y)$, while its removed zero coordinate contributes $P_{d,\mathrm{ar}}([\mu]^{-1}y)$. If $\mu\mid\eta$, each lift of a unit is a unit; use only the first term $\epsilon_{d,N\mu}\mu[\bar\mu]$. In this case $\bar\mu$ is still invertible modulo the retained powers of $\mu$. Both formulas are instances of the complete R99 trace (3), with its actual sign $\epsilon_{d,N\mu}=(N\mu/d)$. Starting with one prime, where the augmentation is zero, proves
$\operatorname{aug}P^\times_{d,\eta}=0$ at every nontrivial $\eta$.

Fix odd $p\notin S$ and a place above $p$ at which $\alpha$ is a unit. For every $\eta\mid\alpha$,
$$
                         P^\times_{d,\eta}\in I_{G_\eta}^{\,2}R[G_\eta]   \tag{4}
$$
in a common finite local integer ring $R$ containing the arithmetic coefficients. To verify this use $I/I^2=G_\eta\otimes_{\mathbf Z}R$ and test each cyclic $p$-coordinate by ordinary pushforward. Removing other primes through (3) gives sums of translations, which preserve $I^2$. If the retained factor is $\lambda^j$, $Q=N\lambda\ne p$, its $p$-part factors through $\lambda$ and the repeated-prime trace is a scalar and a translation. Thus (2) gives the assertion to the full required $p$-power precision.

If $Q=p$, the group at $j=1$ has trivial $p$-part. For $j>1$ the current place is $\pi=\bar\lambda$. The original rational-coordinate supplement (2), with its actual generator and Fourier root, gives
$$
 \lambda^j m_{d,b,j}
      =\epsilon_{d,Q}^{\,j}
          A_{d,\lambda^j}\big((2it_j/k_j)b\big).                         \tag{5}
$$
The label multiplier and $\lambda$ are units here. Under the infinite usual-primary hypothesis the actual principal Mellin transform $M_d(T)$ has order at least two. This is the wild-prime statement in the [R99 full self-tower proof](R99-supplement-the-self-rows-on-the-full-sifted-tower.md), using the original R32/R90 implication. Its finite projection to the principal quotient of order $p^{j-1}$ therefore has zero mass and first moment modulo $p^{j-1}$. Formula (5) gives (4). This step divides by no nonunit: it has only been made at the place opposite the selected factor.

## The complete normalized correlations

In the stratum of the full $a$-sum where $aS_\alpha$ has exact annihilator $\eta\mid\alpha$, write $a=(N\alpha/N\eta)b$ for $b\in G_\eta$. Then
$$
       aS_{\alpha,d}=[\overline{\alpha/\eta}\,b]S_{\eta,d}.
$$
The same invertible multiplier occurs in both rows and disappears by reindexing. The stratum is consequently the unnormalized inflation of
$(P^\times_{d,\eta})^\#P^\times_{e,\eta}$, which is in $I^4$ by (4). For a quotient $G\to H$, unnormalized inflation preserves $I^4$: lift the four group differences of each product and multiply by the full group norm of the kernel. This proves the assertion even when that kernel has $p$-power order. The stratum $\eta=1$ is zero. Summing strata and multiplying by $C/\alpha$ proves (1), without its factor 32, at all the places where $\alpha$ is a unit. Faithful flatness descends the result from $R$ to the Gaussian local integer ring.

If $p\mid N\alpha$, this has so far proved the assertion at the place opposite its selected factor. At the other place use the exact composite bilateral identity for the already integral, normalized array on the same conductor:
$$
 \overline{X_\alpha^{d,e}(c)}
     =\epsilon_{d,\alpha}\epsilon_{e,\alpha}
          X_\alpha^{d,e}\big(-D_e/(D_dc)\big).                          \tag{6}
$$
Here $\epsilon_{d,\alpha}=\prod_{\lambda^j\parallel\alpha}(N\lambda/d)^j$.
The [composite Fourier-phase proof](R99-supplement-bilateral-identity-coordinate-at-a-genuine-composite-conductor.md) gives (6), with the two equal-row cases also recorded in the rational-coordinate supplement. Conjugation swaps the places; group inversion, translation by a unit label and multiplication by the displayed sign preserve $I^4$. Thus (1) also holds at the remaining place, for arbitrary exponents. No individual nonintegral row is divided by $\alpha$ at that place.

At an odd $s\in S$, the order of $G_\alpha$ is an $s$-unit: all $Q$ were chosen outside $S$ and $Q\not\equiv1\bmod s$. The complete augmentation is zero by the true deletion formulas down to $X_1=0$, so membership in every positive augmentation power follows by the averaging idempotent.

At 2 average away the odd-order part. Every element in the remaining 2-group has order dividing 8, since $Q\equiv9\bmod16$. For $x=[g]-1$, modulo $I^4$ the equality $g^8=1$ and its multiples give
$$
 8x+28x^2+56x^3=0,\qquad
 8x^2+28x^3=0,\qquad 8x^3=0.
$$
Four times the first relation minus fourteen times the second gives
$32x-168x^3=0$, and hence $32x=0$. These differences generate $I$. The complementary idempotent summand is already in $I^4$. This proves (1) at 2 and therefore integrally.

For distinct auxiliary factors admitting quotients $C_p$, $p\ge5$, push (1) to $(C_p)^r$ and reduce. Every coefficient of total degree below four vanishes in
$$
            \mathbf F_p[X_1,\ldots,X_r]/(X_1^p,\ldots,X_r^p),
                    \qquad X_i=[g_i]-1.
$$
For distinct indices $i,j,k$, the coefficient of $X_iX_jX_k$ is exactly the sum of the original bounded Gaussian letters against the three specified discrete logarithms. Thus overlapping study-prime supports impose genuine mixed tests on the original arrays. An actual violation outside each finite exceptional set, or another nonvanishing input, is still required to prove the requested infinitude.

## Sources and scope

The original comparisons used here are the composite-trace blob a42920bd4e28324ea789170c613ac8274aa945e6, composite Fourier-phase blob cdbf38821b4099e1456f49ad512049d845e08caa, and rational-coordinate blob 401b57a8fc75fc6d39d48693ac0cf3d243f2c243. The full self-tower proof supplies the original wild implication used in (5). The previous composite R99 consequence imposed separated odd Sylow supports; that restriction is absent here.

For the sole variable-modulus sieve bound see P. Pollack, *A Titchmarsh divisor problem for elliptic curves*, Math. Proc. Cambridge Philos. Soc. **160** (2016), 167–189, Lemma 2.5 and Proposition 2.4 ([author PDF, manuscript p. 5](https://www.pollack-math.net/titchmarsh-final.pdf), [published record](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/titchmarsh-divisor-problem-for-elliptic-curves/726E0C51E29B20A7CC71B28D31E56550)). Proposition 2.4 cites J. Hinz and M. Lodemann, *On Siegel zeros of Hecke--Landau zeta-functions*, Monatsh. Math. **118** (1994), 231–248, Theorem 4. Only its unconditional prime-element upper bound in the stated range is used here.
