# The dyadically selected endpoint and an unconditional opposite-support bound on the odd pure cubic line

Use the full hypotheses and notation of [the separate support estimates](R2119-separate-lower-bounds-for-the-two-oriented-cubic-supports-of-one-actual-eisenstein-comparison.md). In particular no isomorphism of two-division modules is assumed. Put $y=u/24$ and let $\chi_{-4}$ be the sign character modulo four.

**Theorem.** For every such comparison,
$$
      v_2 J\ge13,\qquad y\equiv\epsilon\bmod64,\quad\epsilon=\pm1,
      \qquad \sigma=-\epsilon\chi_{-4}(N).                              \tag{1}
$$
Here $\sigma$ is the squareclass sign of $C/J$ in (1) of the separate estimates. This determines the choice of radical in their strict estimate directly from the source.

For integral $J$, let $p$ be any sufficiently large actual nonsplit-normalizer prime with rotation and binary sign fields both $\mathbf Q(\sqrt{-3})$. Let $b$ be the oriented class of [the normalized comparison](R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target.md), §1. Define
$$
 Z=8(1+\epsilon y),\qquad
 R_{Jb}=\prod_{q\ge5,\ q\ne p,\ 3\nmid v_q(Jb)}q.
$$
If $3\mid v_q Z$ for every $q\ge5$, then for some absolute $\delta>0$,
$$
                              R_{Jb}\gg p^{4+\delta}.                   \tag{2}
$$
If the assumption on $Z$ is made only away from $p$ the bound is still $R_{Jb}\gg p^{3+\delta}$. In particular (2) holds throughout
$$
                    J=6912c^3(1-c^3),\qquad c\in\mathbf Z\text{ odd}
$$
with the indicated actual fields. There is no restriction on $v_3(p+1)$ or on the wild comparison at three in this assertion. The sufficiently large threshold here includes that of the common-contact theorem below.

## 1. Determining the sign without a matching at two

The initial three-line argument of [the dyadic three-isogeny theorem](R2119-a-dyadic-three-isogeny-fixes-the-numerator-disk-and-the-signed-side-of-the-original-eisenstein-comparison.md) extends to the present situation. Indeed twist both sides by $C$, so the new companion coefficient is $C^4$. It has good reduction or tame defect three, by the model $Y^2+Y=X^3$ over the field obtained by adjoining a cube root of $4C^4$. Thus the source has the same inertia order by the odd comparison, since it is potentially good and finite inertia embeds on $p$-torsion. In defect three the nonidentity order-three inertia on the three-division module fixes a unique line, hence a rational local line. In good reduction the companion has trace zero, and so does the source by the Hasse bound and the comparison. The two distinct eigenvalues modulo three then give two rational local lines. These statements did not use the radical of the binary field.

The rational parameter at such a line, as in (5) and the following calculation of the dyadic three-isogeny theorem, gives
$$
                y=(w^4-6w^2-3)/(8w),\qquad
                J=27(w^2-9)(1-w^2)^3/w^2,\qquad w\in\mathbf Q_2 .
$$
The sign of $w$ can be chosen for the specified $y$. Integrality at two forces $w$ odd. The two differences of squares are divisible by eight and at least one by sixteen, so $v_2J\ge13$ and $y$ has the asserted sign modulo $64$.

Put $v_2J=k+8$, $J_2=2^{-k-8}J$, and choose $\tau=\pm1$ congruent to $-yJ_2$ modulo four. On the source model of the separate estimates, twist instead by $2^k\tau$ and divide the coordinates by the square and cube of $2^{(2k+1)/3}$. Over the tame cubic field the new linear coefficient has valuation $(k+8)/3\ge4$, and the constant coefficient is $16w_0$ with $w_0=-yJ_2\tau^3\equiv1\bmod4$. The discriminant now has valuation twelve, so $x=4X,\ y_{\rm coord}=8Y+4$ gives an integral good equation.

Apply the same twist to the companion. It too is good over the tame cubic field. Over its maximal unramified extension the coefficient divided by $16$ must be a sixth power, by comparison with the good model with constant $16$ and faithful action of the sixth-root automorphisms on prime-to-two torsion of order $p$. In particular, writing $C_2$ for the odd part of $C$, the unit $C_2\tau^3$ is a square there. Indeed the valuation of the coefficient divided by $16$ is an even integer since the tame index is odd. An odd rational unit which becomes a square there must be $1\bmod4$: the tame cubic extension has odd degree over the maximal unramified base, and the rational unit squareclasses splitting over the latter are $1,5$. Thus $C_2/J_2\equiv-y\bmod4$. In the notation of (1) of the separate estimates its class modulo four is also $\sigma N$, since $-3\equiv1\bmod4$. This proves (1).

## 2. The selected endpoint

In the integral case $N=1$. For the given single prime $p$, a companion as required exists by §1 of the normalized comparison. Its constant $C$ on the present model has rational cube class $[b^2]$, since simultaneous quadratic twist changes the constant only by a cube. Put $Z'=8(1-\epsilon y)$, so $J=27ZZ'$. In rational cube classes one gets the identity
$$
                     [\Omega_\sigma]=[C Z^2/J]=[Z^2/(Jb)] .             \tag{3}
$$
Indeed $U=(y-1)/(y+1)$, $\sigma=-\epsilon$, and $U^{-\epsilon}=-Z/Z'$. Thus under the weaker hypothesis off $p$, the support away from $6p$ of $\Omega_\sigma$ is exactly $R_{Jb}$.

By part 2 of [the common opposite-contact theorem](R2119-a-common-opposite-contact-and-the-binary-class-group-of-the-original-eisenstein-cubic-target.md), this product is greater than one for every sufficiently large $p$ under precisely the stated integral and field hypotheses. Therefore the radical in (3) is not a cube. The strict separate bound gives $R_\sigma\gg p^{4+\delta}$, and $R_\sigma/R_{Jb}$ is either one or $p$. Under the stronger hypothesis the quotient is one: $v_p(C/J)$ is divisible by three by the own-inertia comparison, so (3) has trivial valuation modulo three there. More explicitly, when $v_pJ>0$ the source model becomes good by scaling by $p^{v_pJ/6}$, and when $v_pJ=0$ it is already good. The exponents on inertia are $1-v_pJ(p^2-1)/6$ and its $p$-multiple, and likewise with $v_p C$, as in §1 of [the odd unit-line calculation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md). The two orientations cannot interchange since $p^2-1$ does not divide $6(p-1)$. This proves (2).

For odd $c$, take $y=2c^3-1$. Then $y\equiv1\bmod4$, so $\epsilon=1$ and $Z=16c^3$. All valuations of $Z$ outside six are multiples of three. Moreover every contact outside $6p$ comes from $1-c^3$, since $c$ and $1-c^3$ are coprime. Thus $R_{Jb}$ is exactly the product of the distinct opposite primes in the odd unit-line calculation, by the direct and opposite convention of [the Cardano comparison](R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md), §2. In particular for $3\parallel p+1$ in integral B2 the alternative $L=1$ there is excluded for all sufficiently large $p$. Every prime in the product satisfying (2) in that case has two as a local cube.
