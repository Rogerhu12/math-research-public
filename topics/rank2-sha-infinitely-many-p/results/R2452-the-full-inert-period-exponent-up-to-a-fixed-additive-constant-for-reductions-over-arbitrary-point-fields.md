# R2452 — The full inert period exponent up to a fixed additive constant for reductions over arbitrary point fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-inert-period-exponent-up-to-a-fixed-additive-constant-for-reductions-over-arbitrary-point-fields.md)。以下保留全部证明正文。

# The full inert period exponent up to a fixed additive constant for reductions over arbitrary point fields

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and fix a sufficiently large inert $p$. Put $O=\mathcal O_{K,p}$, $k=\operatorname{Frac}(O)$, $F_m=K(E[p^m])$, $F_\infty=\bigcup F_m$. Write $T_t=F_t^{(\mathbf Z/p^t)^\times}$ for the cyclic projective field of degree $(p+1)p^{t-1}$ over $K$. For a finite $L/K$ set $J_m(L)=LF_m([p^m]^{-1}E(L))$. Let $X_m^K(L)$ consist of the classes of $H^1(K,E)[p^m]$ whose torsion-coefficient lifts vanish on $G_{J_m(L)}$. It is an $O$-module, and all $K$-point lifts vanish there. The rational group of [R2448](../notes/2026-12-12-tracing-every-point-field-to-its-actual-cyclic-projective-division-intersection.md) injects after restriction into this group. Write $\ell_O$ for length.

There is a constant $C_p\ge0$, independent of $m,t,L$, such that
$$
                 \ell_O X_m^K(T_t)\le t-1+C_p
                        \qquad(1\le t\le m).
$$
Let $x$ be an original usual rational class of order $p^a$ invisible on $J_m(L)$. Then
$$
                         a\le v_p([L:K])+C_p .
$$
This holds for arbitrary finite nonnormal $L$. Hence allowing one actual $L$-point at each degree-one place separately can save at most a fixed additive constant in the $p$-valuation of the degree compared with actual splitting of $x$. The upper degree $p^a$ for actual splitting is attained by the Cassels period-index theorem as explained in [R2444](../notes/2026-12-12-the-ordinary-original-period-is-the-exact-minimum-degree-of-a-placewise-point-realization.md). In particular the asymptotic minimum ratio of the required degree valuation to $a$ is one along any unbounded sequence of original orders at this $p$.

More precisely, suppose an $O$-subgroup with elementary-divisor exponents $a_1,\ldots,a_d$ is invisible over $L$. If $T_1\subset L$, write $L\cap T_m=T_t$ and $c=v_p([L:T_t])$. Then
$$
                         \sum_{i=1}^d(a_i-c)_+\le t-1+C_p .
$$
If $T_1\not\subset L$, each $a_i\le v_p([L:K])$ by the semilinear trace argument in [R2440](../notes/2026-12-12-one-ordinary-coordinate-detects-the-full-original-period-after-prime-to-p-base-change-and-the-degree-loss-at-arbitrary-places.md). The result is a bound for the whole simultaneous group on the actual projective field.

## The rational representation behind the integral translations

Let $\psi:G_K\to O^\times$ be the actual CM character, $\psi^c$ its coefficient conjugate, $\tau=\operatorname{Teich}(\bar\psi/\overline{\psi^c})$ of order $p+1$. Let $\Gamma=\operatorname{Gal}(T_t/K)$. The actual point lattice $M=E(T_t)\otimes\mathbf Z_p$ is free over $O$: it has no $p$-torsion because the scalar $-1$ fixes $T_t$. Over $F_\infty$ take the field of all $p$-power divisions of these points. Its compact translation group $Z$ embeds as a closed $\mathbf Z_p$-sublattice of $\operatorname{Hom}_O(M,O(\psi))$ by taking compatible point divisions. The resulting equivariant action on a homomorphism is the scalar on its values times the inverse action on its point argument. It is unnecessary for $Z$ itself to be an $O$-module.

The rationalized ambient representation is semisimple, since it is the product of scalar characters with finite cyclic representations after coefficient splitting. Extending the source from $\mathbf Z_p$ to $O$, and rationalizing, gives the two source families
$$
                 \psi\cdot\chi,\qquad \psi^c\cdot\chi'
$$
with their actual point multiplicities, where the finite characters run through the contragredient point constituents in the corresponding coefficient embedding. This follows directly by splitting $k\otimes_{\mathbf Q_p}k=k\times k$ in the space of $O$-linear homomorphisms. We use one fixed embedding for the target $O(\psi)/p^m$ throughout.

Restriction of $H^1(K,E[p^m])$ to $G_{F_\infty}$ is injective by the abelian division group and its scalar $-1$. Every lift contributing to $X_m^K(T_t)$ vanishes on the absolute group of the full point-division field just constructed, and therefore evaluates inside
$$
                 \operatorname{Hom}_{O[G_K]}
                       (Z\otimes_{\mathbf Z_p}O,O(\psi)/p^m).
$$
The original $E(K)$-point classes inject there as well and have length $2m$, since the base CM rank is two. It suffices to bound the length of this Hom group and subtract $2m$.

Filter the integral source lattice by its intersections with a rational constituent filtration. Each quotient is torsion-free and is a lattice in one rational simple constituent. Applying equivariant Hom bounds total length above by the sum of the separate Hom lengths, regardless of extensions between the integral factors. The rational subrepresentation generated by $Z$ has no larger multiplicities than the ambient space.

All constituents whose residual tame character differs from that of $\psi$ contribute zero. Indeed choose an element inducing the indicated prime-to-$p$ scalar, trivial on the wild finite character, whose difference of tame eigenvalues is a unit. Thus in the first source family the only possible finite tame character is trivial; in the second it is $\tau$. For a nontrivial finite wild character of exact order $p^j$, $1\le j\le t-1$, all primitive powers form one orbit over the unramified field $k$. On a primitive generator the rational simple constituent is multiplication by $u\zeta_{p^j}$ on $k(\zeta_{p^j})$, for $u\in O^\times$ (including the applicable base and tame character factors). Every invariant $O$-lattice in one such constituent is a fractional ideal in $O[\zeta_{p^j}]$, because it is stable under $\zeta_{p^j}$ and the latter ring is the integer ring. A map to $O(\psi)/p^m$ factors through the quotient of that ideal by $\zeta_{p^j}-u'$ for a unit $u'\in O^\times$. If $u'\not\equiv1\bmod p$ the quotient is zero. Otherwise $\zeta_{p^j}-u'$ has cyclotomic uniformizer valuation one, since $p$ has ramification index $\varphi(p^j)>1$ and $\zeta_{p^j}-1$ is a uniformizer. The quotient has $O$-length one. Each possible rational lattice factor therefore contributes at most one, at every $m$.

At trivial wild character the first family gives two copies of the base $\psi$, contributing at most $2m$. The exchanged tame constituent $\psi^c\tau$ has point rank zero at sufficiently large inert $p$ by [R2202](../notes/2026-12-12-one-explicit-gluing-represents-all-small-geometric-power-visibility.md). It contributes nothing at this index.

## The two wild point multiplicities

Write $b_j$ for the multiplicity of a pure wild primitive factor in the first family and $b'_j$ for that of the exchanged tame factor times a primitive wild character in the second. These are point multiplicities, not analytic orders by definition. The same-slot $b_j$ are exactly the multiplicities in the pure anticyclotomic tower: invariants under the tame subgroup recover its true point lattice after rationalization, and replacing a primitive wild character by its inverse stays in its $k$-orbit. The [supersingular capitulation and point calculation](../notes/2026-12-11-the-original-tate-shafarevich-classes-that-capitulate-in-the-supersingular-anticyclotomic-tower.md) gives $b_j=0$ on the positive-sign parity and $b_j=1$ on the negative-sign parity for all $j\gg_p 1$. The possible excess at the finitely many earlier indices is retained below.

For $b'_j$ the matching characteristic-zero theta constituent is induced from $\psi^c\tau\nu$ for a pure wild character $\nu$ of order $p^j$. Its local angular character at $p$ has full order $(p+1)p^j$, allowing the fixed compensating old character. Its Hecke character therefore satisfies the bounded-kernel hypothesis with kernel one and conductor exponent $j+1$ of [R2097](../notes/2026-12-11-uniform-minimal-analytic-rank-on-every-bounded-index-tame-orbit-at-all-prime-power-conductors.md). All its conjugates have minimal analytic order. Gross–Zagier and Kolyvagin–Logachev for the resulting modular abelian variety give point rank zero or one over its Hecke field according to this sign, by the rank-zero/rank-one implication used in R2195 and R2202.

To relate that calculation to the point multiplicity here, apply the CM character idempotent to $\operatorname{Res}_{T_t/K}E$. Over a coefficient field its rational Tate components are the orbit of the indicated character and its conjugate CM type. The corresponding theta newform variety over $\mathbf Q$, restricted to $K$, gives that simple factor up to isogeny by Faltings. More explicitly, if the finite twisting character has order $h$, then an automorphism of $K(\mu_h)$ fixing $K$ cannot identify the inducing character with its opposite infinity type. If it fixes the theta traces it must fix the finite twisting character, hence all of $\mu_h$. Complex conjugation fixes the real traces, so the Hecke field is the real subfield of $K(\mu_h)$. The resulting CM factor over $K$ has the requisite full coefficient orbit once. The theta variety is isogenous over $\mathbf Q$ to its quadratic twist by $K$ since its induction has this self-twist; consequently the rank over $K$ doubles the rational rank while the CM coefficient degree doubles the real coefficient degree. The multiplicity at a fixed CM coefficient embedding is precisely the quoted point rank over the real Hecke field. Equivalently one can compute this separately on the two CM-axis idempotents of the Weil restriction. Distinct primitive wild powers in one $k$-orbit give one rational $k$-constituent for each unit of this multiplicity.

For every $j\ge1$ the signs of the two matching packets are opposite. At places away from $p$ the local comparison of $\psi$ and $\psi^c\tau$ is that of [R2195](../notes/2026-12-12-visibility-of-the-original-cm-curve-in-variable-abelian-varieties-and-its-sharp-prime-degree-threshold.md): their inductions agree at nonsplit finite places, and at split places their unitary inverse-pair sign depends only on inertia at $-1$. A pure wild anticyclotomic twist is unramified there, and at nonsplit places its value is trivial by odd order and conjugation. Infinity has the same induced type. At the inert place $p$ both angular characters now have conductor $j+1$ and are trivial on $\mathbf Q_p^\times$. The common unitary unramified CM factor has value $-1$ on $p$ and has the same twisting contribution in these two equal conductors. For the remaining angular character the Fröhlich–Queyrut local formula on the additive character obtained by trace says its root number is its value on any trace-zero element $\delta$. Taking $\delta=\sqrt{-3}$, the pure wild character is one there, since the projective class of $\delta$ has order two. The extra tame ratio $\tau$ is $-1$ there, since $\bar\delta=-\delta$. This changes the local sign by exactly $-1$. The induction constant is common. See [Prasad and Ramakrishnan, local root-number formulas, Theorem of Fröhlich and Queyrut](https://www.math.iitb.ac.in/~dprasad/lift.pdf).

Consequently $b_j+b'_j=1$ for all $j\gg_p1$. For example one can take the finite constant
$$
                 C_p=\sum_{j\ge1}(b_j+b'_j-1)_+ .
$$
All multiplicities of these primitive constituents stabilize with the containing field, since points fixed by a subgroup lie in its fixed subfield after rationalization. The integral representation bound now gives a total target length at most $2m+t-1+C_p$. Subtracting the injected base points proves the theorem on $T_t$.

## Returning to an arbitrary field

If $T_1\subset L$ then $S=L\cap T_m=T_t$ by cyclicity. The trace in R2448 carries the $[L:S]$ multiple of the entire invisible group into $X_m^K(S)$. Thus a group of types $a_i$ costs at least $\sum_i(a_i-c)_+$ units of length there. For one element this gives $a\le c+t-1+C_p=v_p([L:K])+C_p$. If $T_1\not\subset L$, R2440 gives the stronger estimate stated above. A placewise realization at all but a density-zero set of degree-one places forces invisibility on $J_m(L)$, since any nonzero translation there gives a positive density of places with all actual point reductions zero and nonzero original reduction. The ordinary split-coordinate case already has the exact degree valuation lower bound without $C_p$.

No uniform bound in $p$ for the exceptional low wild point multiplicities is used. In particular this per-prime degree slope does not prove finiteness of the original usual primary groups for infinitely many $p$.
