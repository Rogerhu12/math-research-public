# R2793 — Exact square divisibility over arbitrary inert point fields from the two complementary angular rank patterns

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-square-divisibility-over-arbitrary-inert-point-fields-from-the-two-complementary-angular-rank-patterns.md)。以下保留全部证明正文。

# Exact square divisibility over arbitrary inert point fields from the two complementary angular rank patterns

Take $A=E_{225}$ and $K=\mathbf Q(\sqrt{-3})$. Let $p$ be sufficiently large and **inert**. Take a rational usual class $\xi$ of order $p^m$ on $A$, and its torsor $X$. For any finite orbit on $X$ over $K$, of degree $d$, write $b$ for the block size under equivalence by torsion differences and $e=d/b$ for the number of blocks. Then
$$
                 \boxed{\qquad v_p(b)\ge 2(m-v_p(e))_+ .\qquad}        \tag{1}
$$
There is no restriction on the prime-to-$p$ part of the field degree. In particular for **any** $p^m$-covering $\pi$ of this class, any point $R$ of degree $d$, and $u=[K(\pi R):K]$,
$$
                 v_p(d)\ \ge\ v_p(u)+2(m-v_p(u))_+ .                 \tag{2}
$$
This extends the square obstruction of [R2754](../notes/2026-12-12-the-square-degree-of-torsion-difference-orbits-and-relative-lehmer-bounds-for-minimal-splitting-points.md) past the range in which the residual Cartan must stay irreducible. The lower bounds in (2) are attained for $u=p^i$, $1\le i\le m$, by [R2770](../notes/2026-12-12-sharp-degrees-above-one-fixed-elliptic-point-through-every-level-of-a-rational-cm-selmer-covering.md), taking the fixed good base change there or using [the descent to the original field](../notes/2026-12-12-a-short-rational-basis-of-cm-covering-sections-and-small-symmetric-splitting-fields-with-prescribed-frobenius.md) for the small point. Indeed the lower level point has degree preserved over $K$ by its period, its image has this degree by exclusion of torsion differences, and its inverse image has the indicated upper degree by the covering degree. A zero fiber gives $u=1$.

## Two bounds on the same projective tower

Put $O=\mathcal O_{K_p}$ and use the two integral slots $T_1,T_2$ of $T_p A\otimes_{\mathbf Z_p} O$, ordered with holomorphic character $\Psi_1$ first. The ratio $\theta=\Psi_1/\Psi_2$ takes norm-one values. Write
$$
 B_j=K(\theta\bmod p^j),\qquad
 \operatorname{Gal}(B_j/K)=\Delta\times\Gamma_j,\qquad
                 |\Delta|=p+1,\quad |\Gamma_j|=p^{j-1}.
$$
This follows from local CM reciprocity, or full CM image at large $p$. Let $\delta$ be the tame character of the ratio with its Teichmüller lift. Write $K_i$ for the pure wild layer of degree $p^i$ so $K_{j-1}=B_j^\Delta$. Use the following separate estimates.

**Restriction.** The cyclic class $\xi_K$ loses at most $c_j$ powers of $p$ in order upon restriction to $B_j$, where
$$
                  c_1=0,\qquad
           c_j=1+\lfloor(j-1)/2\rfloor\quad(j\ge2).                  \tag{3}
$$
In fact this holds for all $p$-primary classes by counting just those steps where rank growth has not been excluded. Each step $K_{i-1}\subset K_i$ costs at most one by corestriction. For odd $i\ge3$ it costs zero. To see this, the pure wild characters of order $p^i$ have conductor $p^{i+1}$ and angular kernel of order $p+1$. The sign of the twist of the original CM character is $(-1)^{i+1}$, thus positive in this case. Indeed in the inert Gauss sum of [R2102](../notes/2026-12-11-one-residual-selmer-space-in-entire-families-of-finite-tate-shafarevich-groups-of-analytic-ranks-zero-and-one.md) the factor from the trace-zero unit is now one since its direction has order two. The unramified character on the uniformizer has normalized value $-1$, and at the fixed old primes the odd-order wild character is unramified with trivial value on conjugation-fixed prime ideals. The original sign is positive. Apply [R2104](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md) with $1/4<\delta_0<1/3$, since $i+1\ge4$. All these central values are nonzero. The rank-zero theorem on the modular constituents and the isotypic argument of [R2106](../notes/2026-12-11-the-same-global-classes-on-one-fixed-elliptic-curve-in-all-angular-division-fields.md) give equality of point ranks in this step. There is no $p$-torsion even over $B_j$ by the scalar involution. The completed point lattice is therefore unchanged, by taking Galois differences of a point with old $p$-multiple. Its first cohomology for the step is zero, proving injectivity on $p$-primary Weil–Châtelet groups by inflation–restriction. Only $i=1$ and even $i$ are counted in (3); the tame step has prime-to-$p$ degree. The same order bound holds in either slot for our class, since its two projections after extending scalars are interchanged by the coefficient involution.

**Graphs.** Suppose a class in $H^1(B_j,A)[p^\infty]\otimes O$ invariant over $K$ is obtained from a coefficient cocycle on a graph of a unit between $T_1/p^j$ and $T_2/p^j$. Its second projection has order dividing
$$
                              p^{\lfloor j/2\rfloor}.              \tag{4}
$$
Indeed over $B_j$ the two coefficient modules are isomorphic. If $z_1,z_2$ are the Kummer-sequence lifts supplied by the graph, write $z_1=Jz_2$ with the unit map $J$ changing the Galois character by $\theta\bmod p^j$. Thus $e_\delta z_1=J e_1 z_2$, with $e_1$ the trivial **tame** projector. The left side belongs to the point Kummer image since the Weil–Châtelet class is invariant. For a generator $\gamma$ of $\Gamma_j$ this point component is annihilated by
$$
                 P_j(\gamma)=
             \prod_{\substack{1\le i<j\\i\ {\rm odd}}}
                                          \Phi_{p^i}(\gamma).
$$
For clarity, in the notation of R2102 one has $\theta=\vartheta_1\xi_0^{-2}$ for the sextic twist character $\xi_0$. The holomorphic character multiplied by $\delta^{-1}$ is exactly $\Psi(E_{1/225})\eta_1^{-1}$. Consequently the stated $\delta$-component of actual points has the character support of R2106 (5), via the twist isomorphism over the compositum. Its principal characters occur only at odd indices $i$. The rational annihilator acts integrally because the completed lattice has no torsion. Transport the annihilator through $J$, then map to the second Weil–Châtelet group. Since the latter class is invariant, it is killed by $P_j(a)$ for the unit $a=\theta(\gamma)^{\pm1}$, in a compatible lift to the infinite tower. Each factor has valuation one by $v_p(a-1)=1$. At $j=1$ use the empty product one. This proves (4).

## Descent from an arbitrary block field

Suppose $h=v_p(e)<m$, put $\nu=m-h$, and write $B$ for one block field, $F=B(A_{\rm tors})$. Use its orbit divisor to take the $b$-covering as in [R2789](../notes/2026-12-12-uniform-square-divisibility-for-torsion-blocks-up-to-three-powers-and-the-only-two-residual-exceptions.md). For $l=v_p(b)$ the $p$-component $y\in H^1(B,A[p^l])$ of the zero-fiber class maps to $\xi_B$ with a consistent sign. Its translation image $H$ over $F$ has order dividing $p^l$. Each slot projection of $H\otimes O$ has length at least $\nu$: corestrict to $K$, then restrict to $K(A_{\rm tors})$, injective on coefficient cohomology by the scalar involution. The double coset formula bounds the order of that restriction in each slot by the exponent of the original projected translations, as in R2789. But the Weil–Châtelet image of the corestriction is $e\xi_K$.

The projections of $H\otimes O$ have equal length $r$ by the coefficient involution. Write $s$ for the kernel length of either projection. Thus $l\ge r+s$, $r\ge\nu$. If $s<\nu$, set $j=r-s>0$. The two projections modulo their axial intersections are cyclic of length $j$, related by a graph of a unit. Stability under $G_B$ forces $B\supset B_j$. The whole subgroup is then stable under $G_{B_j}$ because the character ratio is one modulo $p^j$ there.

Corestrict $y$ to $B_j$. The resulting coefficient class restricts over $K(A_{\rm tors})$ into $H$ by the double coset formula and stability. It already comes from $H$ over $B_j$ by injectivity on the quotient, using $-I$. Multiplication by $p^s$ followed by extension of scalars puts it on the order-$p^j$ graph in (4), now using $A[p^j]\otimes O$. Its Weil–Châtelet image is
$$
                         p^s [B:B_j]\,\xi_{B_j}.
$$
Before restriction, the class on the right has order $p^{\nu+j-1-s}$ since $v_p([B:B_j])=h-j+1$. By (3) and (4) we obtain
$$
                         \nu+j-1-s\ \le\ c_j+\lfloor j/2\rfloor .
$$
For $j=1$ the right side is zero, impossible. For $j\ge2$ the right side is $j$, so $s\ge\nu-1$. As $r=s+j$, we get $r+s\ge 2(\nu-1)+2=2\nu$, proving (1). This argument does not assume any rank bound at the first pure wild layer.

Finally take as block system just the fibers of the orbit over $\pi R$, instead of all torsion differences. They too are torsion-difference orbits over their stabilizer fields. The proof used no maximality of the blocks, so it applies with $e=u$ and $b=d/u$. This proves (2). The sharp restriction on possible orbit sizes leaves open how to produce a smaller-degree point above an image of smaller degree for a putative divisible class.
