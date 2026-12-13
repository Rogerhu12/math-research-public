# R3061 — One ordinary integral Stickelberger numerator on the fixed elliptic curve and its exact division depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md)。以下保留全部证明正文。

# One ordinary integral Stickelberger numerator on the fixed elliptic curve and its exact division depth

Let $A:y^2=x^3+225$ and take the split ray and the fixed direct Shimura parametrization of the [all-depth comparison](../notes/2026-12-13-direct-points-on-the-fixed-coefficient-225-curve-generate-the-specified-global-heegner-orbit-at-every-wild-depth.md). Use the connected embedding at $\pi$, write $\psi=\psi_A$, and put
$$
  N=p^b,\quad L_b=K\left((\psi_p/\bar\psi_p)\bmod\pi^b\right),
  \quad \kappa_b:\operatorname{Gal}(L_b/K)\simeq(\mathbf Z/N)^\times .
$$
Here $\kappa_b$ is the projective ratio just displayed and $\sigma_a=\kappa_b^{-1}(a)$. Use the raw point $X_b\in A(L_b)$ of the fixed descending graph, traced over the bounded old markings as below. Define a single point by **ordinary integer multiplications**:
$$
                Y_b=\sum_{\substack{1\le a<N\\p\nmid a}}
                              [a]\sigma_{a^{-1}}X_b .                    \tag{1}
$$
There is no ordinary stabilization, CM projector, Teichmüller coefficient or $p$-adic logarithm in (1). Let
$$
        k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty],
$$
with $e_p$ the rational localization index from the [strict class content theorem](../notes/2026-12-13-the-original-strict-heegner-class-has-exact-content-equal-to-the-usual-half-length-plus-the-rational-localization-index.md) and infinite length allowed. Then
$$
        \operatorname{ord}\big(Y_b\bmod [p^b]A(L_b)\big)
                                =p^{(b-k_p)_+}.                         \tag{2}
$$
The order is unchanged on replacing $L_b$ by the entire maximal abelian extension $K^{\rm ab}$. In particular the original usual primary is infinite if and only if **all** the points
$$
         \Theta_{p^b}X_b,\qquad
    \Theta_N=\frac1N\sum_{a\in(\mathbf Z/N)^\times}a\,\sigma_{a^{-1}}
$$
belong to the integral Mordell–Weil lattice modulo torsion, with the least positive representatives in the numerator. Finite usual primary gives exact unbounded denominators in that lattice. No restriction to the maximal order in the rational group algebra is made.

## The ordinary point before any character projection

Use the old rational map giving the selected toric test, clearing once a fixed denominator for the map or the Hodge class. At the conductor-$p^b$ vertex take its actual image on $A$ and trace from the field with all old markings down to $L_b$. Write $X_b$ for this point. To justify this version of the old projection, take the fixed old marking fine enough that the torus kernel lies in the kernel of every required old finite character. The marked field contains $L_b$, and the degree over it is fixed and prime to $p$, by the split torus description in the [direct-point construction](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md). Explicitly the new torus unit quotient by scalars has order $\varphi(p^b)$ and maps isomorphically to the full ratio group. Thus the kernel going to $L_b$ is the graph over the residual old labeling group of the inverse old projective action. Its new component is tame, since the old projective values are roots of unity of bounded order. Applying the tame point projector after this trace weights each old term by exactly the inverse of its old projective value. This is the old projector for $\psi\theta^{-1}$, $\theta=[\kappa_1]$, in the connected slot. The old central scalars have trivial action. Hence this trace followed by the tame projector gives $P_{A,b}$ of the all-depth comparison, up to a fixed unit normalization. Changes between the sum and the normalized old average cost the same unit at all levels. No reflection sum is needed. Fixed translation terms from a choice of base divisor disappear on this nontrivial component.

There is no $p$-torsion on $A(L_b)$: a scalar $(-1,-1)$ on the two CM torsion factors fixes $L_b$ and acts by negation, by the full CM image at all sufficiently large split primes. In the full integral $\theta$-part of the point lattice, the opposite CM slot is zero. Indeed after rational scalar extension that slot at each wild eigencharacter $\chi$ has twist $\bar\psi\,\theta^{-1}\chi^{-1}$, conjugate to the positive-sign partner $\psi\theta\chi$ of the direct-point construction. The latter has rank zero at *every* conductor by the minimal-rank theorem used there. Rational decomposition followed by torsion-freeness gives the integral vanishing. Thus the entire tame $\theta$-summand of points is precisely the single connected slot used in the comparison. This is why (2) works for ordinary multiplication by $p^b$ even though the strict class started with only one CM coefficient.

## Removing the parent without cancellation

Put $s=\sigma_\gamma$, $\gamma=1+p$, and
$$
        D_b=\sum_{j=0}^{p^{b-1}-1}\gamma^{-j}s^j .
$$
Modulo $p^b$, the numerator of $\Theta_N$ is exactly $(p-1)D_b e_\theta$, by writing $a^{-1}$ as a tame times a principal unit. This group-ring element has $s$-eigenvalue $\gamma$ modulo $p^b$, and all its other field actions are by $\kappa_b$. Absorb the common old unit into the stabilized system, writing $P_b=e_\theta X_b$, $P_0=0$ and $y_b=\alpha^{-b}(P_b-\alpha^{-1}P_{b-1})$. Consequently in the ordinary point quotient
$$
     Y_b=(p-1)\alpha^b D_b y_b + p\alpha^{-1}Y_{b-1}
                                     \pmod{p^b},                         \tag{3}
$$
where $Y_0=0$ and $\alpha$ denotes the $p$-adic unit value of the ordinary root in the selected embedding. In fact on the lower group the $p$ lifts of an exponent have weights summing to $p$ times its lower weight modulo $p^b$: use $\gamma^{p^{b-2}}\equiv1\bmod p^{b-1}$ and $p\mid\sum_{i=0}^{p-1} i$ for $b\ge2$.

By the all-depth comparison, a single group-ring unit relates $y_b$ to the global vector $z_{B,b}$. On multiplying by $D_b$ it specializes to a scalar unit. The [weighted Kummer specialization](../notes/2026-12-13-the-characteristic-zero-strict-heegner-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md) and the strict class content theorem give order precisely $p^{(b-k_p)_+}$ for the first term. The quotient used there embeds in the ordinary point quotient by the integral direct summand description above. By induction the second term has order at most $p^{(b-1-k_p)_+}$, since multiplication by $p$ gives a map from the preceding quotient into the present one. If the first term is nonzero its order is strictly greater. Otherwise both terms are zero. This proves (2).

## Absolute abelian saturation and a reduction test

Choose $\tau\in\operatorname{Gal}(K^{\rm ab}/L_b)$ acting by $-1$ on $A[p^b]$ as above. If $[p^b]Q=P\in A(L_b)$ with $Q\in A(K^{\rm ab})$, then for every $g$ fixing $L_b$ the difference $gQ-Q$ is killed by $1+\tau$. By commutativity $Q+\tau Q$ belongs to $A(L_b)$, and $[p^b](Q+\tau Q)=2P$. Since $p$ is odd this proves injectivity on the specified quotient, including on all multiples of (1). All torsion of $A$ is defined over $K^{\rm ab}$ by CM and is divisible there. On $L_b$ its order is prime to $p$. Thus the same denominator holds modulo torsion in either lattice.

At any good inert $q$ passing the [rational preselection test](../notes/2026-12-13-preselecting-one-inert-prime-from-two-original-rational-points-detects-the-exact-order-of-every-genuine-heegner-digit.md) with $q\equiv-1\bmod Mp^b$, the order in (2) also holds in
$$
                   A(\mathbf F_{q^2})/[p^b]A(\mathbf F_{q^2}) .
$$
Here enlarge the fixed old modulus $M$ to include the markings and CM identifications. The prime of $K$ splits in these fields and in $L_b$ since $-q$ is an old-normalized rational generator congruent to one. The first term of (3) has the indicated order already on the connected CM factor, by the reduction theorem and the integral comparison with $z_{B,b}$. Its image cannot have larger order by the global bound. The second term has the same strict upper bound as before. This proves the ordinary reduction version. The [single split Frobenius test](../notes/2026-12-13-one-unstabilized-point-on-the-original-curve-reads-every-strict-heegner-digit-at-a-full-order-split-frobenius.md) instead uses one raw vertex over a larger residue field.

The question left by this formula is to force a genuine denominator for infinitely many different study primes, at any one depth for each. The calculation of the order at a fixed prime alone does not do so.
