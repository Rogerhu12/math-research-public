# R2348 — One-sided CM division, a square ray modulus, and the exact torsor test at one moving prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-sided-cm-division-a-square-ray-modulus-and-the-exact-torsor-test-at-one-moving-prime.md)。以下保留全部证明正文。

# One-sided CM division, a square ray modulus, and the exact torsor test at one moving prime

Let $E/\mathbf Q$ have CM by the full ring of integers of an imaginary quadratic field $K$ of class number one, with all CM endomorphisms defined over $K$. This includes the Gaussian rank-two candidates in this topic. Write $r=\operatorname{rk}E(\mathbf Q)$ and choose generators $P_1,\ldots,P_r$ modulo torsion. Take a sufficiently large good ordinary split prime $p=\pi\bar\pi$, identifying the two primes with chosen generators. Assume the nonanomalous condition $p\nmid\#E(\mathbf F_p)$. Orient $\pi$ so that $E[\pi]$ is the connected formal line at the corresponding place of $K$; the opposite line there is unramified with nontrivial Frobenius modulo $p$. Write
$$
 k=\mathbf Q,\qquad F=K(E[\pi]),\qquad
 \Delta=\operatorname{Gal}(F/K)\simeq\mathbf F_p^\times,\qquad
 \chi:\Delta\overset{\sim}{\longrightarrow}\mathbf F_p^\times
$$
for the character on $E[\pi]$, and $\mathfrak P$ for the unique prime of $F$ above $\pi$. The CM open-image theorem gives the indicated full images, including independence of the two local Cartan factors for all sufficiently large split $p$. Use
$$
       M_\pi=F(\pi^{-1}P_1,\ldots,\pi^{-1}P_r),\qquad
       e_\chi=(p-1)^{-1}\!\sum_{\delta\in\Delta}\chi(\delta)^{-1}\delta
                          \ \in\mathbf F_p[\Delta].
$$

Consider a good degree-one prime $\lambda$ of $K$, away from all fixed exceptional places, split in $F$, such that the other character $\bar\chi$ on $E[\bar\pi]$ takes value different from $1$ at its Frobenius. Let $\ell$ be the rational prime beneath $\lambda$; we discard the finitely many ramified rational primes. The following are equivalent.

1. An $E$-torsor over $\mathbf Q$ of period $p$ has local period $p$ at $\ell$ and a local point everywhere else.
2. There is a Weil–Châtelet class for $E/K$, killed by $\bar\pi$, of local order $p$ at $\lambda$ and locally trivial at all other places, including $\bar\lambda$.
3. For one, equivalently every, prime $w\mid\lambda$ in $F$ one has
$$
                  e_\chi[w]=0\quad\text{in}\quad
                  B=e_\chi\big(\mathrm{Cl}_{\mathfrak P^2}(F)/p\big).
                                                                         \tag{1}
$$
This uses the full ray class group with just the **square** of the one prime over $\pi$ as modulus. No localization of the ring of integers and no division in the $\bar\pi$ direction are required.

The class field $H_\chi/F$ of this ray quotient is exactly the evaluation field of the full usual $\pi$-Selmer group over $K$. It contains $M_\pi$ and satisfies
$$
                  [M_\pi:F]=p^r,\qquad
                  [H_\chi:M_\pi]=|\Sha(E/\mathbf Q)[p]|.               \tag{2}
$$
Dropping the modulus gives an exact identity for the full ordinary class group in this cyclic degree-$p-1$ field:
$$
 \dim_{\mathbf F_p}e_\chi(\mathrm{Cl}(F)/p)
    = r+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]-\epsilon,\qquad
 \epsilon=\dim_{\mathbf F_p}\operatorname{loc}_\pi
                             \operatorname{Sel}_\pi(E/K)\in\{0,1\}.    \tag{3}
$$
If $r=2$ and $E$ has root number $+1$, write $h$ for the left side. Then
$$
           \dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]
                =2\left\lfloor\frac{h-1}{2}\right\rfloor,\qquad
           h\le2\ \Longleftrightarrow\ \Sha(E/\mathbf Q)[p^\infty]=0. \tag{4}
$$
The individual prime test (1) includes a construction of its torsor from a ray principalization. It is conditional on that actual ideal relation, not just on the local cyclicity of the point group.

## One rational place becomes one pure place over the CM field

For any $e\ge1$ use $n=p^e$ and the corresponding two CM lines. On restriction to $K$ complex conjugation interchanges the $\pi$- and $\bar\pi$-primary parts of the $p$-primary Weil–Châtelet group. Restriction identifies the rational group with the invariants since the extension has degree two. Projection of an invariant to either of these summands is an isomorphism onto that summand: the inverse forms the sum of the class and its conjugate and descends the invariant (equivalently corestrict the pure class). The same holds with the usual local conditions, thus on ordinary $\Sha$, and at the Selmer levels by the same restriction, projection and Kummer compatibilities. On the Mordell–Weil quotient it identifies the rational completion modulo $p^e$ with the $\pi$-quotient over $K$. Indeed over $\mathbf Z_p$ the two CM idempotents decompose the point-group completion, conjugation interchanges them, and taking invariants identifies the rational completion because $2$ is a unit. In particular the projections of the $P_i$ give a basis of that $\pi$-quotient.

At a degree-one $\lambda$ with $\chi(\operatorname{Frob}_\lambda)=1$ on $E[\pi^e]$ and $\bar\chi(\operatorname{Frob}_\lambda)\ne1\bmod p$ on the other line, the unramified local Kummer quotient $E(K_\lambda)/p^e$ is supported in the $\pi$-part. Here and below a line-character at higher level takes values in $(\mathbf Z/p^e)^\times$. The Weil–Châtelet local dual is supported in the $\bar\pi$-part, since the Rosati involution on the CM ring is complex conjugation. At $\bar\lambda$ the roles are exchanged. Thus restriction followed by projection onto the $\bar\pi$-part carries a rational one-place class to a class supported just at $\lambda$, of the same local order. Conversely corestriction of such a class recovers that single local direction at $\ell$ (the contribution from $\bar\lambda$ is zero). This proves the equivalence of 1 and 2 without imposing a marked division condition.

There is a quantitative consequence at every thickness, also with the global-period relaxation of [R2344](../notes/2026-12-12-unbounded-global-period-removes-every-finite-selmer-error-from-the-one-place-torsor-density.md). Among degree-one primes of $K$ splitting
$$
             K(E[\pi^e],\pi^{-e}P_1,\ldots,\pi^{-e}P_r),
                \qquad \bar\chi(\operatorname{Frob}_\lambda)\ne1\bmod p,
$$
the relative density for a one-place rational torsor of local order $p^e$ and global exponent at most $p^{e+c}$ is
$$
                    |p^c\Sha(E/\mathbf Q)[p^{e+c}]|^{-1}.             \tag{5}
$$
With unrestricted global period it is exactly $p^{-es}$, where $s$ is the usual primary corank. To check finite $c$ here, the unseen local group is just a cyclic free line of order $n$. Over the full two-line torsion field the joint translation module on $S_{e,c}$ is $\operatorname{Hom}_R(S_{e,c},E[n])$ by R2340 and R2344. One may take representatives of homogeneous generators of order $p^j$ valued in $E[p^j]$: the coefficient inclusion on $H^1$ is injective when $E[p](k)=0$, and the Kummer coefficient sequence then gives this representation for a class killed by $p^j$. Thus the affine representation has the whole linear Frobenius coset above each linear element, with translations in this full Hom module (choose such representatives on an invariant-factor basis). At fixed linear Frobenius as displayed, first-line evaluation is an honest homomorphism to $R$, unaltered by coboundaries, and the marked condition sets that homomorphism to zero on the Mordell–Weil subgroup. The remaining homomorphism on $A_{e,c}=p^c\Sha[p^{e+c}]$ is uniform. A primitive element of the cyclic local dual is available exactly when this homomorphism is zero. This proves (5), including mixed exponents. The nontriviality condition on the second line allows an orientation with a unique qualifying $\lambda$ above a given rational prime. For the rate one may equivalently use the corresponding set of rational primes.

## The Kummer element and its square-modulus ray condition

At level $p$ put $W=E[\bar\pi]$, so $W\simeq\mu_p\otimes E[\pi]^\vee$. Since $|\Delta|=p-1$ is invertible, restriction, the Weil pairing and ordinary Kummer theory identify
$$
                       H^1(K,W)\simeq
                   (F^\times/F^{\times p})^\chi                       \tag{6}
$$
after choosing a basis of $E[\pi]$. Equivariance requires $\delta(a)=a^{\chi(\delta)}$ modulo $p$-th powers. In particular the valuations modulo $p$ of an element along the primes above a split $\lambda$ have to lie in the one-dimensional $\chi$-part of the regular permutation module at $\lambda$. A nonzero vector there is a unit multiple of $e_\chi[w]$, now regarded as a divisor modulo $p$ rather than a class.

We record the local Kummer conditions. At good places of residue characteristic different from $p$ they are unramified, or equivalently valuation zero modulo $p$ after restriction to $F$ away from its ramified places. The extension $F/K$ is unramified at such good places by good reduction. At bad places of $K$ the finite local $W$-cohomology itself is zero for sufficiently large $p$. Indeed both $E(K_v)/p$ and $H^1(K_v,E)[p]$ vanish for large $p$ at each fixed $v\nmid p$ by local duality and the open pro-residue-characteristic subgroup of the local points. At $\pi$ the line $W$ is étale with nontrivial unramified Frobenius, and its Kummer local condition is zero. At $\bar\pi$ it is the connected formal line and its Kummer condition is all of $H^1(K_{\bar\pi},W)$. For detail, the ordinary connected and étale CM summands split. Locally $E(K_v)/p$ has dimension one because there is no local rational $p$-torsion. Its connected-line Kummer summand has that dimension by the formal group (the opposite isogeny acts by a unit there), and the étale-line summand vanishes since it has no rational residue-field torsion. For each of the two separate coefficient lines $H^1(K_v,-)$ has dimension one by local Euler characteristic: neither the line nor its Cartier dual has a rational fixed vector, for the connected line by inertia and the étale line by nonanomalous reduction. At $\bar\pi$ there is therefore no local condition on the unit represented by (6).

It remains to check precisely how much strictness at $\pi$ is needed for (6). At $\pi$ the mod-$p$ formal CM character is surjective on tame inertia: the formal height is one, its connected line is the mod-$p$ cyclotomic character up to an unramified twist, and tame inertia has order $p-1$ on it. Thus $F_{\mathfrak P}/\mathbf Q_p$ is totally tamely ramified of degree $p-1$ with residue field $\mathbf F_p$. It does not contain $\mu_p$: over this local field the $\pi$-line is trivial, while the unramified opposite line remains nontrivial because the residue field has not changed; their product is the cyclotomic character. A parameter of a primitive formal $\pi$-division point is a uniformizer of $F_{\mathfrak P}$: its valuation over $K_\pi$ is $1/(p-1)$ by the height-one formal multiplication series. The action of $\delta$ on its leading term is $\chi(\delta)$, by formal multiplication. Consequently the local unit quotient $U^i/U^{i+1}$ has character $\chi^i$. Here $U^i=1+\mathfrak P^i\mathcal O_{F_{\mathfrak P}}$.

One has $(U^1)^p=U^p$, where the superscript on the right denotes the **filtration index**. The binomial expansion gives inclusion. The left side has index $p^{p-1}$ in $U^1$, since $U^1$ has $\mathbf Z_p$-rank $p-1$ and no $p$-power torsion. The right side has exactly the same index by its graded quotients. Hence the reduction of $U^2$ modulo $p$-th powers has only characters $\chi^2,\ldots,\chi^{p-1}$, all distinct from $\chi$. The valuation part and the residue units supply no $\chi$-component either. In the $\chi$-part of the Kummer group the map from units to their first-order coefficient, equivalently their image modulo $\mathfrak P^2$ after removing the residue unit, is sufficient to test the zero class. In particular projecting a unit congruent to $1\bmod\mathfrak P^2$ by $e_\chi$ gives a local $p$-th power.

At each prime of $F$ above $\bar\pi$ the decomposition group has nontrivial $\chi$, by nonanomalous reduction at that opposite place. Its orbit of primes therefore has zero $\chi$-part in the valuation permutation module. The same holds for the finitely many bad places at all sufficiently large $p$: over $K$ a genuinely bad place has potentially good reduction (the CM $j$-invariant is integral) and nontrivial finite inertia on the CM representation. That inertia consists of CM units and stays nontrivial on the $\pi$-line for large $p$. If a place originally bad over $\mathbf Q$ has become good over $K$, the two Frobenius roots are fixed algebraic integers of absolute value $\sqrt{\mathrm N v}>1$; they are different from $1$ modulo the varying prime outside a finite list. Equivalently the corresponding decomposition group is nontrivial on the line. Thus valuations modulo $p$ at all these places vanish automatically on the $\chi$-part. No removal of their primes from the ray class group in (1) is necessary.

If a torsor in 2 exists, choose a $W$-lift via the $\bar\pi$-Kummer sequence. Its element in (6) has a nonzero valuation vector at $\lambda$ and zero valuation modulo $p$ at every other prime away from $\mathfrak P$, by the above local analysis. At $\mathfrak P$ it is a $p$-th power locally. Multiply a representative by a global $p$-th power using weak approximation in $F^\times$ to arrange valuation zero and a representative congruent to $1\bmod\mathfrak P^2$. Its divisor away from $\mathfrak P$ realizes a nonzero scalar multiple of the projected orbit $e_\chi w$ modulo $p$ divisors. This proves (1).

Conversely assume (1). Represent the projector coefficients in $\mathbf F_p$ by integers and let $D_w$ be the resulting orbit divisor lifting $e_\chi w$. Since its ray class lies in $p\,\mathrm{Cl}_{\mathfrak P^2}(F)$, there is a fractional ideal divisor $J$ coprime to $\mathfrak P$ and $a\in F^\times$, $a\equiv1\bmod\mathfrak P^2$, with
$$
                    \operatorname{div}_{(\mathfrak P)}(a)=D_w-pJ .
$$
Take $e_\chi[a]\in F^\times/F^{\times p}$. Its valuation vector is still the prescribed nonzero projector orbit, and its only possible other local obstruction, at $\mathfrak P$, vanishes by the square-modulus computation. Formula (6) now yields an actual class in $H^1(K,W)$, locally Kummer away from $\lambda$ and singular there. Its image in $H^1(K,E)$ has order $p$ at that prime. This proves 2 and constructs the torsor in 1 by corestriction. As in R2340, its global index equals its period by reciprocity for the one-place theta obstruction.

## Identifying the ray class field and its ordinary quotient

Let $H_{\mathrm{Sel}}/F$ be the field cut out by the restrictions of the full $\pi$-Selmer group over $K$ to $G_F$. It is an elementary abelian $p$-extension, Galois over $K$ with $\Delta$ acting on translations through $\chi$. The joint evaluation on $\operatorname{Sel}_\pi(E/K)$ has full image in its $\mathbf F_p$-linear dual tensored with $E[\pi]$: any annihilator would be a class trivial on $G_F$, thus zero since $[F:K]=p-1$. The same statement for the Mordell–Weil subspace gives $M_\pi\subset H_{\mathrm{Sel}}$ and degree $p^r$ over $F$.

For a good degree-one $\lambda$ split in $F$ with nontrivial opposite character, condition 2 is equivalent to splitting in $H_{\mathrm{Sel}}$. Indeed apply the finite-module Poitou–Tate change-of-conditions sequence over $K$ to $W$, relaxing the ordinary $\bar\pi$ condition at $\lambda$. Its dual Selmer group is the ordinary $\pi$-Selmer group under the Weil pairing and the adjoint CM isogeny. The local singular quotient for $W$ is one-dimensional, with dual the unramified $\pi$-line. A nonzero singular element annihilates all dual values if and only if all those unramified evaluations vanish. At a prime split in $F$ this says exactly that $w$ splits in $H_{\mathrm{Sel}}$.

On the other hand $(1)$ says that $w$ splits in the ray class field of $B$. The two fields are therefore equal. To justify using only these oriented primes, both fields are $p$-extensions over $F$. The extension $F K(E[\bar\pi])/F$ is of order prime to $p$ and has nontrivial opposite characters for sufficiently large $p$, independent of their compositum. Any discrepancy between their two splitting subgroups is realized in the compositum together with a nontrivial opposite character. Chebotarev over $K$ gives qualifying prime ideals of degree one over $\mathbf Q$: prime ideals of higher residual degree over $\mathbf Q$ have density zero and cannot exhaust a positive Chebotarev set. The splitting tests are unaffected by conjugation in the relevant finite groups. This proves the field equality. By Kummer,
$$
      [H_{\mathrm{Sel}}:M_\pi]=|\Sha(E/K)[\pi]|
                              =|\Sha(E/\mathbf Q)[p]|,
$$
where the last equality is the restriction and projection isomorphism above. This proves (2).

Let $H_0$ be the corresponding class field with no ray modulus, i.e. with Galois group $e_\chi(\mathrm{Cl}(F)/p)$. Inside the ray field $H_\chi$ it is the maximal everywhere unramified subextension: class field theory gives this characterization, and every character of its elementary abelian Galois group has the indicated $\Delta$-type. Under the Selmer evaluation identification its dual is exactly the subspace of $\pi$-Selmer classes whose restriction to $F_{\mathfrak P}$ is unramified; at other primes the ray already permitted no ramification. This unramified restriction is in fact zero at $\mathfrak P$. An unramified homomorphism on $G_{F_{\mathfrak P}}$ with values in $E[\pi]$ has its Frobenius value acted on by $\chi$ under the totally ramified $\Delta$, whereas conjugation by inertia on the unramified quotient is trivial. Thus an equivariant such homomorphism has value zero. Restriction-inflation through a degree-$p-1$ extension then identifies this condition with $\operatorname{loc}_\pi=0$ over $K$. The whole local $\pi$-Kummer space has dimension one, as computed above. Taking dimensions yields (3). For example a generator which is not locally $\pi$-divisible at $\pi$ forces $\epsilon=1$; (3) itself assumes no such nondivisibility.

Finally suppose $r=2$ and $w(E/\mathbf Q)=+1$. The usual primary corank is even by the [Dokchitser–Dokchitser $p$-parity theorem](https://annals.math.princeton.edu/2010/172-1/p11). Its finite quotient by its divisible subgroup carries the nondegenerate Cassels–Tate pairing induced by the principal polarization. It is alternating at odd $p$ and hence its $p$-rank is even. For an elementary verification of the rank assertion, split off a cyclic maximal-order generator and a dual partner pairing primitively, then pass to their orthogonal complement. The divisible subgroup splits abstractly, so $\dim\Sha[p]$ is even as well. Formula (3) now gives (4).

These criteria concern a single explicitly assigned character of ordinary class groups of the fields $K(E[\pi])$ of degree $p-1$ over the fixed CM field. Neither an absolute upper bound for that character multiplicity at infinitely many split primes, nor a lower bound above $p^{-2e}$ for the unrestricted-period version of (5), follows from the ray computation. A proof of $h\le2$ at infinitely many eligible $p$ would prove the original finiteness goal for the chosen fixed positive-sign rank-two curve, with trivial primary parts at those primes.
