# R3126 — The optimal dimension of an index-square space on prescribed tame support and its injection into usual cyclic Tate–Shafarevich

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-optimal-dimension-of-an-index-square-space-on-prescribed-tame-support-and-its-injection-into-usual-cyclic-tate-shafarevich.md)。以下保留全部证明正文。

# The optimal dimension of an index-square space on prescribed tame support and its injection into usual cyclic Tate–Shafarevich

Let $E/\mathbf Q$ have full image on $V=E[p]$ for an odd $p\ge5$. In particular $E=389{\rm a}1$ qualifies at every sufficiently large prime. For any $m\ge2$ one can choose $m$ good primes $q_i\ne p$, all completely split in $\mathbf Q(V)$, and a subspace
$$
 U\subset H^1(\mathbf Q,E)[p],\qquad\dim_{\mathbf F_p}U=2m-2,       \tag{1}
$$
with the following properties.

1. The support of every class in $U$ is contained in $\{q_1,\ldots,q_m\}$. For every nonzero $u\in U$ and every $a\in\Sha(E/\mathbf Q)[p]$, the torsor $u+a$ has period $p$ and index $p^2$.
2. There is a totally real cyclic extension $L/\mathbf Q$ of degree $p$ ramified exactly at these $m$ primes. One may prescribe complete splitting at any initial finite list, including $p$ and the bad primes. Restriction embeds $U$ in the **actual** $\Sha(E/L)[p]^{\operatorname{Gal}(L/\mathbf Q)}$ with zero intersection with restriction of the entire original $\Sha(E/\mathbf Q)[p^\infty]$. These conclusions about restriction hold for every degree-$p$ extension totally ramified at the chosen support.
3. The dimension $2m-2$ is best possible for the index property in (1), on any set of $m$ finite places, without a Galois image assumption on the upper bound. It is not asserted as an upper bound on the full $\Sha$ of the extension.

The period-index obstruction and the passage from a degree-$p^2$ index to nonzero usual $\Sha$ in degree $p$ are due to [Clark–Sharif, *Period, index and potential Sha*, Theorems 2–3 and §§3.4–3.7](https://public.csusm.edu/ssharif/Research/ClarkSharif2009.pdf), building on O'Neil's obstruction. Their construction uses differences of classes of index $p^2$. Here every nonzero linear combination on one fixed support has that index, the support bound is optimal, and the restriction is separated even from the original full primary group. The fields can additionally realize the Hilbert class conditions of [R3114](../notes/2026-12-13-exact-tame-local-densities-for-the-ramified-prime-selmer-components-over-the-entire-hilbert-class-field.md).

## Two global classes at each single place

For a full division-split good prime $q$ write $A_q=H^1_f(\mathbf Q_q,V)$ and $B_q=H^1(\mathbf Q_q,V)/A_q$. Here $A_q$ is unramified, $q\equiv1\bmod p$, and the Weil pairing and local duality give a perfect pairing of the two-dimensional spaces $A_q$ and $B_q$ into $\mathbf F_p$, using the local invariant to identify $\mathrm{Br}(\mathbf Q_q)[p]$ with $\mathbf F_p$. The pairing on the entire degree-one cohomology is symmetric and the finite condition is isotropic.

Choose each $q_i$ so that localization of every member of $S=\operatorname{Sel}_p(E/\mathbf Q)$ is zero there. Poitou–Tate for the single relaxed place, using the self-dual finite condition, then gives a surjection
$$
        \operatorname{Sel}_p^{q_i}(E/\mathbf Q)\ \longrightarrow B_{q_i}
$$
with kernel $S$. Fix a linear section $y_i:\mathbf F_p^2\to\operatorname{Sel}_p^{q_i}$ using a basis of $B_{q_i}$. The span of the images of the $y_i$ is a direct sum disjoint from $S$, by localization into the distinct singular slots.

We can prescribe arbitrarily the $2$ by $2$ cross pairing matrices at all pairs as the $q_j$ are chosen. More explicitly, for $i<j$ prescribe an arbitrary bilinear function of $(x_i,x_j)$ as the invariant **at $q_j$** of the local cup product of $y_i(x_i)$ and $y_j(x_j)$ via the Weil pairing. Choose $q_j$ split in the evaluation field of $S$ over the division field and choose its Frobenius values on all the earlier $y_i$ at will. The relevant columns are independent global classes modulo $S$ as noted above. Over the division field the evaluation group of any independent family of $b$ global classes is all $V^b$. Indeed restriction to the division field is injective on $H^1$ by the central scalar $-I$, and every proper submodule of $V^b$ is annihilated by a nonzero equivariant linear combination of the coordinate projections. The old classes are unramified at the new prime. A choice of a place above $q_j$ therefore identifies their finite localizations with the selected Frobenius values. Choose the new singular basis dual to the chosen finite coordinates using the perfect pairing; the specified cross evaluations are then achieved by Chebotarev. The choice of a section at the new place does not affect this cross pairing, since its ambiguity at the new place is finite.

For a prescribed finite splitting set $\Sigma$ we also require every rational prime $t\in\Sigma$ to be a $p$th power modulo each $q_j$. Impose the identity on $\mathbf Q(\mu_p,t^{1/p}:t\in\Sigma)$. This solvable extension meets the affine evaluation extension only in the determinant field: the residual special linear group is perfect, and in a solvable quotient a lift of $-I$ has trivial image modulo the image of the abelian translations once its determinant is trivial. Its action by $-1$ forces those translation images to vanish. Thus all the chosen columns remain independent. Finite exclusions may be made throughout.

For two distinct indices the global cup product of the two classes has local invariants zero outside $q_i,q_j$, since both lie in the usual Kummer condition at every other place. Global reciprocity makes the contributions at these two primes opposite. In the notation
$$
   x_i^{\mathsf t}B_{ij}x_j
     =\operatorname{inv}_{q_i}
            \big(y_i(x_i)\smile_{e_p}y_j(x_j)\big),
$$
we have $B_{ji}=-B_{ij}^{\mathsf t}$, and the construction gives arbitrary matrices $B_{ij}$ for $i<j$. A fixed overall sign in the polarization of the period-index obstruction is absorbed into these choices.

## The obstruction and the optimal subspace

Write $\Delta$ for the obstruction attached to the symmetric line bundle $\mathcal O_E(p[0])$. Its value on a lift of a torsor to $H^1(\mathbf Q,V)$ obstructs the associated rational divisor class of degree $p$ from being represented by a rational divisor. It is homogeneous quadratic for odd $p$ and its polarization is cup product via the Weil pairing, up to the consistent convention just fixed. On a local Kummer class the obstruction is zero. These statements follow from the theta-group description in Clark–Sharif §§2.1–2.5; on splitting $V$ they are also the quadratic Hilbert-symbol formula in their Theorem 10. In particular $\Delta(y_i(x_i))=0$ globally for **every** $x_i$, since its local invariants are zero off $q_i$ and their sum is zero. For $y=\sum y_i(x_i)$ the local obstruction at $q_i$ consequently is
$$
                  \sum_{j\ne i}x_i^{\mathsf t}B_{ij}x_j.             \tag{2}
$$

Choose a nonsquare $\delta\in\mathbf F_p^\times$ and $H=\operatorname{diag}(1,-\delta)$, so $N(x)=x^{\mathsf t}Hx$ is anisotropic. Prescribe
$$
     B_{ij}=-H\quad (i<j<m),\qquad B_{im}=H\quad(i<m).
$$
In the full singular coordinate space take the subspace $x_m=\sum_{i<m}x_i$. At each $i<m$, (2) becomes
$$
          N(x_i)+2\sum_{j<i}x_i^{\mathsf t}Hx_j .                   \tag{3}
$$
If all these entries vanish then $N(x_1)=0$ gives $x_1=0$, and successive substitution forces all $x_i=0$. Thus every nonzero member of this $2m-2$ dimensional space has nonzero local obstruction at some $q_i$.

Map the cohomology subspace into Weil–Châtelet. Every possible lift of the same torsor differs by a rational Kummer class, whose local value at each $q_i$ is zero by the choices on $S$. Adding any original $a\in\Sha[p]$ changes the lifts by an element of $S$ and by rational Kummer classes, again zero there. Thus all lifts of the translated torsor retain a nonzero local obstruction. There is no rational divisor of degree $p$. The period divides $p$, and the general genus-one bound says that the index divides the period squared. Hence the period is $p$ and the index is $p^2$. In particular the map is injective into Weil–Châtelet. Away from the stated support the original lifts are locally Kummer, proving (1) in the theorem.

For the upper bound let $W$ be any $\mathbf F_p$-space of locally supported Weil–Châtelet classes as above and choose a linear section into $H^1(\mathbf Q,V)$. The local quadratics on this section vanish outside the support and their invariants sum to zero. Thus $m-1$ homogeneous quadratic polynomials suffice to test their joint vanishing. If $\dim W>2(m-1)$, Chevalley–Warning gives a common nonzero zero. The Brauer–Hasse–Noether injection then shows the obstruction of that lift is zero globally, yielding a rational divisor of degree $p$ and contradicting the required index. This proves the sharp bound.

## Genuine usual primary groups and simultaneous variation of the prime

A product of local Dirichlet characters of order $p$, one primitive character modulo each $q_i$, cuts out the required cyclic degree-$p$ extension. Inertia at each $q_i$ surjects onto the cyclic group and our power conditions split $\Sigma$. At a good place of residual characteristic different from $p$, a period-$p$ local torsor splits under a totally ramified degree-$p$ extension by Lang–Tate; this is the local result used in Clark–Sharif §3.7. Hence every class in $U$ becomes everywhere locally soluble. No nonzero class can become globally trivial, since a degree-$p$ splitting field would contradict its index. If a restricted $u$ equalled the restriction of an original primary class $a$, corestriction would give $pa=pu=0$. The translated class $u-a$ would then have to split in degree $p$, which our construction excludes. All these classes are invariant since they descend as Weil–Châtelet classes from $\mathbf Q$.

For the Hilbert-class version, take the discriminant primes and class group of R3114 and require $q_i$ to have the same prescribed nonidentity oriented class $g$ in the Hilbert field, in addition to the conditions above. The disjointness argument there, or the fiber product and scalar calculation in [R3118](../notes/2026-12-13-every-old-finite-tate-shafarevich-elementary-divisor-gains-one-exponent-per-layer-in-a-single-tame-cyclic-tower.md), applies unchanged to the enlarged evaluation space. Both orientations at each $q_i$ are silent for every unit character with $\kappa(g)\ne1$. Their usual Selmer over $HL$ remains zero even as the rationally descended usual $\Sha$ over $L$ contains the subspace (1).

Finally, prescribe any integer-valued lower bound $b(p)$ at the sufficiently large full-image primes. Use each such odd $p$ once, with $2m(p)-2\ge b(p)$, and form the compositum of the cyclic fields just obtained at the distinct primes. It is a single totally real abelian extension $M/\mathbf Q$. The groups constructed at $p$ inject into $\Sha(E/M)[p]^{\operatorname{Gal}(M/\mathbf Q)}$: every finite further degree over the chosen degree-$p$ field is prime to $p$, so restriction is injective. An equality with a restriction of an original $p$-primary class at the limit already holds at a finite stage by descent; prime-to-$p$ corestriction then brings it back to the degree-$p$ field. The construction can again make $M$ locally finite everywhere, with its genuine locally defined $\Sha$, and Northcott. Freeze the first $j$ rational places at stage $j$. If $F$ is the preceding finite compositum, the current $F L/F$ has degree $p$; before selecting the new primes, exclude those ramified in the finite normal field generated by $F$ and all algebraic numbers of degree at most $p[F:\mathbf Q]$ and logarithmic height at most $j$. A new totally ramified prime then prevents any proper new element in this height and degree range: such an element would generate the whole prime-degree extension over $F$, while its field is unramified at that prime. Consequently for every such $p$ the dimension of the actual invariant usual $\Sha[p]$ exceeds or equals $b(p)$ even after removing the image of the original primary group. This is a lower bound in an extension field; it does not determine the original divisible corank.
