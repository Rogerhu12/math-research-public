# R2905 — Two horizontal evaluations at level q to the first power with a fixed auxiliary trace that is a unit on the short family

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-horizontal-evaluations-at-level-q-to-the-first-power-with-a-fixed-auxiliary-trace-that-is-a-unit-on-the-short-family.md)。以下保留全部证明正文。

# Two horizontal evaluations at level q to the first power with a fixed auxiliary trace that is a unit on the short family

Use $A,B,C$ over $K=\mathbf Q(\sqrt{-3})$ with coefficients $225,2025,25$ and a fixed $\rho$ from [the pointwise one-line identity](../notes/2026-12-13-a-single-fixed-comparison-isogeny-isolates-the-original-first-coefficient-pointwise-on-the-two-one-line-cm-families.md). Keep the old weight-one Artin section $G$, the second difference $E^\circ$ on the Eisenstein side and the form $H$ new at $q^2$ in that construction. Let $w$ be the centered lift of the order-$n$ logarithm $\ell$ at a good regular split $q$, with $n=p^a\mid q-1$ and $p$ sufficiently large. Denote by $P$ the fixed old marked CM source.

There is a fixed split prime generator $\alpha$ away from the old data such that the following construction works. Enlarge the fixed old level once, to include the new comparison map. Take $G'$ to be $G$ pulled back by the degree-$N\alpha$ map with horizontal kernel for $\bar\alpha$, with its differential scalar chosen to give at $P$ the transported value on the original marked target. If the old marking changes under $\bar\alpha$, use the inverse finite change on the transported level in defining this map. In particular at $P$ the descending values are $g'_x=g_{\delta^{-1}x}$, $\delta=\alpha/\bar\alpha$ in the chosen split coordinate. Both horizontal $G'$ values are zero.

For a marked single cyclic subgroup $y$ of order $q$ put
$$
                  J_{q,w}(P,y)=\sum_{x\ne y} g'_x H_{x,y}.                 \tag{1}
$$
This is evaluation of a weight-three cusp form with moving level **only $\Gamma_0(q)$ at $q$**. Its trace forgetting $y$ vanishes integrally. At the two horizontal subgroups of the original source it satisfies
$$
                  J_{q,w}(P,0)-J_{q,w}(P,\infty)
                            \equiv -A_q V(q)\pmod n ,                     \tag{2}
$$
where $A_q$ is $q$ times the original first Artin coefficient, and
$$
        V(q)=T^q_{t_q(\alpha\rho)}
                  +T^q_{t_q(\alpha\bar\rho)}-2T^q_{t_q(\alpha)}             \tag{3}
$$
is an actual fixed combination of entries on $D_q=\mathbf F_q^\times/\mu_3$. In particular $V$ is independent of $p,a$ and the log lift. It is a fixed weight-two cuspidal Hecke trace with an active non-CM part.

For $2/3<\theta<0.6759$, at all but $o_\theta(X/\log X)$ members of the retained short family $q\asymp_\theta X$, $p=P^+(q-1)>X^\theta$, the value $V(q)$ is a unit at **some** place of $K$ over $p$. This leaves $\gg_\theta X^\theta/\log X$ different study primes. Moreover for **each** sufficiently large $p$ of either type at every depth the minimum of the valuation in (2) among regular split $q$ is $\min(a,v)$, with $v$ the usual half length or infinity. A positive-density set attains this with $V(q)$ a unit at the marked study place.

## Descent of the weight and level

On any old source with a full $q$ basis, $H_{x,y}$ is the section using $x,y$ as the ordered deleted axes. The ratio coordinate is determined up to simultaneous multiplication by one scalar, which cancels in the pair weight. The section $g'_x$ is the usual quotient section with pulled-back differential. Thus (1) is a weight-three section since each term is a product of weights one and two; it vanishes at the cusps. All the expressions are on the same old level after fixed enlargement. The line sum is invariant under the whole stabilizer of $y$, so it needs only the cyclic subgroup at $q$. Summing also in $y$ gives zero: for fixed $x$, $\sum_{y\ne x}H_{x,y}=0$ by the [vanishing Borel traces](../notes/2026-12-13-the-complete-first-angle-fiber-has-a-weight-two-realization-entirely-new-at-the-square-of-that-conductor.md) and the bijection between the other lines and the translation subgroup fixing $x$. No division by the size of a fiber occurs. This shows one trace vanishes; we make no assertion of newness at exponent one.

At $P$ the terms with $x=0,\infty$ may be discarded in the difference since $g'_x$ is zero there. The pointwise identity gives
$$
            J_{q,w}(P,0)-J_{q,w}(P,\infty)
                      =-\frac{A_q}{q}\sum_{x\ne0,\infty} g'_x e^\circ_x
                                                        \pmod n .
$$
In the sum $e_x$ includes the three unit-ratio partners and equals $q c_{[x]}$; summing the first list at each label gives $q b_i$. Changing variables by $\delta$ and using the two translations in $E^\circ$ gives exactly (3) after division by $q$. This proves (2). It also identifies $V(q)$ with the all-lines weight-two Hecke evaluation of the old product $G'E^\circ$, as both horizontal terms are zero.

## A simultaneous choice of the fixed slope

Here we give the selection details, since an arbitrary trace in (3) need not a priori be a unit. At a retained short sample where $t_q(\rho)$ generates the order-$p$ quotient, the function of $j$
$$
                   T^q_{j+t_q(\rho)}+T^q_{j-t_q(\rho)}-2T^q_j
$$
is nonconstant in characteristic zero. Indeed the primitive component of the original correlation is nonzero and the second-difference multiplier on it is nonzero. As in the pointwise identity the exceptions to this generator condition are negligible. For a variable split prime slope $\alpha$ of norm $l'$ the product has only $\Gamma_0(l')$ level at that fresh prime: the new datum is a cyclic kernel with no generator, and the other markings and the adjustment at the old level use only old torsion. Its new terms at $l'$ are therefore Steinberg up to unramified twist, with no CM or old twists. The finitely bounded old level also bounds every character relating two such new systems up to coefficient conjugacy: the twist must be unramified at $l'$, and at the old primes its square has bounded conductor by the central characters.

Take the resulting fixed progression modulus and use the [simultaneous sample argument](../notes/2026-12-13-at-short-first-conductors-all-but-one-of-arbitrarily-many-fixed-unit-pairs-admit-independent-second-prime-values.md) in every reduced class containing infinitely many of these retained samples. In each take more samples than the dimension of the common old weight-two systems, comparing with the identity slope in (3). The independent coordinate changes of this nonconstant reading span the entire sample list space, so one such change lies outside the old evaluations. Choose the physical labels giving that change. By split Chinese remaindering and primes in ray classes, one $\alpha$ realizes the chosen sample vector in every class, with norm avoiding all the samples and fixed levels. The new contribution on each class is necessarily active. This argument works over the algebraic coefficient field for the actual $K$-valued reading, without taking a real part.

By [the fixed-progression non-CM trace argument](../notes/2026-12-13-genuine-newforms-on-a-fixed-physical-cm-slope-and-unit-readings-at-short-conductors-for-many-distinct-order-primes.md) the zero set has density zero in each of those progressions. Its proof applies to these coefficients since the function of a connected special linear factor is nonconstant whenever the grouped coefficient is nonzero. Outside finitely many primes, $V(q)$ is integral after a fixed old denominator clearing, and both its complex absolute values are $O(\sqrt q)$ by (3) and the fixed Hecke formulas. If nonzero it cannot be divisible by $p$ at **every** place over $p$ for the indicated short pairs, since then its cleared absolute norm would be at least $p^2\gg X^{2\theta}$ while the upper bound is $O(X)$. This proves the short-family claim, counting at most $O_\theta(X^{1-\theta})$ conductors per large factor.

## Attainment at every depth

Fix one active progression. Use the [prime-to-$p$ first Frobenius and perfect-factor construction](../notes/2026-12-13-arbitrary-independent-physical-pair-values-at-every-large-study-prime-while-both-axes-vanish-and-the-complete-mixed-sum-retains-its-law.md) there. In detail, choose on the $A$ torsion a norm-one Teichmüller action of order greater than six compatible with the old progression, and a prime-to-$p$ order lift through the class-two field over the CM torsion. This gives regularity and trivial local old angular restrictions. If $v<a$, multiply by a commutator of elements over the torsion and old abelian fields giving a unit paired primitive on the two independent rational points, as in the pointwise proof. The first obstruction was zero before this change. Regularity permits normalization at the chosen Frobenius, and the commutator fixes the individual evaluations and old ratio radicals. The resulting first coefficient has valuation $v$ by the linear Pfaffian formula. For $v\ge a$ no change is needed. These restrictions are all in solvable extensions, including the old angular Kummer positions if prescribed compatibly.

At least one of the new twist groups in (3) has nonzero grouped coefficient on this progression. Its coefficient is a unit modulo the chosen place for all sufficiently large $p$. The full special linear factor at that place can still vary holding the solvable restrictions fixed, by the perfect-product argument in the linked proof. If conjugates over different embeddings of the inner-twist field occur, the varying term is a sum of the corresponding embedded traces. To check nonconstancy even on a coset, over the unramified residue field $k_0$ of that factor the individual varying traces come from $G_\tau\tau(h)$ with $G_\tau$ invertible and $h\in\mathrm{SL}_2(k_0)$. Varying each elementary unipotent detects the off-diagonal coefficients separately by independence of the distinct embeddings. In the remaining diagonal terms, $h=\operatorname{diag}(t,t^{-1})$ gives distinct nontrivial characters $t^{\pm p^i}$ of $k_0^\times$ for $p>3$. Thus a group with nonzero coefficient cannot give an identically constant sum. We can choose $V(q)$ nonzero modulo the marked prime. Chebotarev gives the positive density and (2) the claimed minimum.

Consequently restriction to a first-power moving level and the indicated two horizontal CM values preserves detection of the entire usual primary. The auxiliary trace being a unit does not yet prove that the horizontal values differ at infinitely many distinct study primes.
