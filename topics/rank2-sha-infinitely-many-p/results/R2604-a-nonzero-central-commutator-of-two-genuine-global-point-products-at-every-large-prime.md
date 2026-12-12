# R2604 — A nonzero central commutator of two genuine global point products at every large prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-nonzero-central-commutator-of-two-genuine-global-point-products-at-every-large-prime.md)。以下保留全部证明正文。

# A nonzero central commutator of two genuine global point products at every large prime

Let $E/\mathbf Q$ be one of the three fixed CM curves in [R2596](../notes/2026-12-12-balanced-two-point-determinants-with-sharp-loss-at-every-sufficiently-large-study-prime.md). Fix **independent rational source points** $P,Q$ and two fixed nontorsion rational target points $U,V$. One can take $U=P,V=Q$, or use a third rational point as a target. On one fixed Poincaré one-motive of $E$ take the usual Kummer rows of $U,V$ with the untwisted Weil pairing. There is a finite list of functions $F$ over the CM field $K$ satisfying the following simultaneously for all sufficiently large rational primes $p$ of either type.

Write $d=w_p(U)+w_p(V)-2$ with the local depths of R2596. For every $e>d$ there is a **single** $F$ on the list such that the two actual Frobenius products $g_F(P),g_F(Q)$ defined below in the level-$p^e$ division field have central commutator of exact order $p^{e-d}$. Interchanging the source points inverts the commutator; coincident sources give the identity. The two sources use the same integer depth and the same function. In particular at least one pair of supporting Frobenius lifts, one from each source product, has weighted central commutator of order at least $p^{e-d}$. At each supporting rational prime $q$ the source point has primitive $p$-component on $E[p^{2e}]$, and $q$ splits the entire level. The two Frobenius factors can belong to different rational primes.

## The fixed one-motive and the actual products

Use the extension of $E$ by $\mathbf G_m$ classified by $V$ under the principal polarization. Hilbert 90 gives a lift of $U$ to a rational point on this extension, hence the one-motive with lattice $\mathbf Z$ mapping $1$ to this lift. This is the construction of [R2580](../notes/2026-12-12-one-fixed-semiabelian-point-reads-the-two-usual-kummer-rows-by-a-frobenius-commutator-at-both-study-types.md), here with extension class $V$ itself. Over $D_e=K(E[p^e])$ the graded pieces are trivial Galois modules. The unipotent quotient coordinates of a lift $g$ are exactly the two usual Kummer translations $x(g),y(g)$ of $U,V$. In additive notation its central commutator, up to the fixed duality sign, is
$$
 [g,h]=e_{p^e}(x(g),y(h))-e_{p^e}(x(h),y(g)).
 \tag{1}
$$
This follows by multiplication of the triangular matrices of the Poincaré extension; the pairing in (1) is alternating in its two torsion arguments.

For source $R=P,Q$ use the balanced principal number of R2596 for the test $F$: at ordinary $p$ this is $F([p^e]R+S_e+S'_e)/F(S_e+S'_e)$, and at inert $p$ it is $F([(-p)^e]R+S_e)/F(S_e)$ on the full quadratic torsion line. At every good place of $D_e$ outside $p$ take a Frobenius lift in the one-motive and raise it to minus the valuation of this principal number. Define $g_F(R)$ as the product of these finitely many factors, in any fixed order. The excluded fixed set of bad places gives zero in both Kummer coordinates at large $p$ by local divisibility. Changing Frobenius lifts over these same places or their product order does not change (1). The source-dependent choice of the place above a contributing prime pins its torsion coordinates as in R2596. No pointwise nonabelian principal idèle identity is used.

In the common torsion basis of the two products, the pair of abelian coordinates has the form
$$
 (x(g_F(R)),y(g_F(R)))
   =\left(c_{p,e}(z_U/p)L_F(R),\
           c_{p,e}(z_V/p)L_F(R)\right)\pmod {p^e},
 \tag{2}
$$
with a common rational $p$-adic unit $c_{p,e}$. Here $z_U,z_V$ are the rational formal logarithms after removing local prime-to-$p$ torsion. In the ordinary case $L_F(R)$ is the ordered pair of centered primitive-norm derivatives for $F,F^c$, the bracket before the common scalar in [R2600](../notes/2026-12-12-the-full-two-dimensional-lattice-of-balanced-frobenius-readings-at-both-study-types.md). The two conversion units to rational $[p^e]$-division agree under the conjugate embeddings. In the inert case $L_F(R)$ is the centered logarithmic derivative of $F$ at the torsion lift $H_R$, in the quadratic integer ring, with the same basis for both sources. The sign converting $(-p)^e$-division is rational. These descriptions give (2) by ordinary global reciprocity for **each** of the two abelian coordinates. By (1) the central value is then, up to the common sign and unit,
$$
 2(z_U/p)(z_V/p)\,e_{p^e}(L_F(P),L_F(Q)).
 \tag{3}
$$
We prove that the determinant of the last two vectors can be made a unit. The alternating source dependence in (3) is important even when the same target is used twice.

## A fixed asymmetric function

Use the one-sided function $F_0$ of R2600, with zero and pole support respectively the full primitive $\mathfrak l$- and $\mathfrak l^2$-orbits at a fixed large split auxiliary $\ell$. Set
$$
 F_*(X)=F_0(X)F_0(X-T_0)^2 .
$$
On $y^2=x^3+225$ take $T_0=(0,15)$ of order three; on $y^2=x^3-d^2x$ take $T_0=(d,0)$ of order two. The four supports are disjoint, and so are the full divisor and its conjugate on the other $\ell$-side. Write $g=D_\omega\log F_*-(D_\omega\log F_*)(O)$. The four nonzero residue values of $g\omega$ are distinct: in the original norm the positive multiplicity is $\ell$ times the absolute negative multiplicity by the two orbit sizes, and the two translated multiplicities are doubled. The whole residue multiset is not stable under negation since there are more negative than positive points. This preserves all the full-plane conclusions of R2600, also after dilating by integers $\lambda\equiv1\bmod 6\ell^2$. The mark at a supporting prime retains its nonzero one-sided $\ell$-component, which still forces splitting.

In characteristic zero, if an affine automorphism $Z\mapsto[u]Z+T$ carries $g$ to $a g+b$ with $a\ne0$, residues first give $ua=1$. Indeed the residues are nonzero rational integers and their multiset excludes negation. The automorphism fixes the pole layer $C=E[\mathfrak l]\setminus\{O\}$ and the separately labeled layer $T_0+C$. As $[u]C=C$ and $C$ has trivial translation stabilizer, $T=O$. The second layer forces $[u]T_0=T_0$. On the Eisenstein curve this selects the cubic units, since the order-three automorphism fixes $(0,15)$ and negation interchanges its sign. On a Gaussian curve it selects $\{\pm1\}$, since $i$ interchanges $(d,0)$ and $(-d,0)$. Thus
$$
                         u\in(\mathcal O_K^\times)^2 .
 \tag{4}
$$

## Excluding common proportionality between the two sources

Use tests $F_*\circ[\lambda]$ in the indicated progression. At each study prime consider the two maps from the space of finite linear combinations of these tests to the residue plane, given by $L(P),L(Q)$ modulo $p$. The plane assertion of R2600 for each point gives surjections using fixed finite sublists. For the linear algebra below we show that yet another finite sublist rules out $L(Q)=r L(P)$ for a common scalar $r\ne0$, for every large $p$ and all $e$. The scalar is a residue-field scalar on the two-dimensional rational residue plane.

For inert $p$ the purported common proportionality already gives $g([\lambda]H_Q)=r g([\lambda]H_P)$ in the residue field for the fixed tests. Apply the two-point lemma of R2596 to $g$, whose differential has nonzero integral residues. The bounded-torsion alternatives on single coordinates and on $Q-[u]P$ exclude only finitely many study primes because $P,Q$ are independent over $\mathcal O_K$. Indeed a CM relation over $K$ and its conjugate would give rational linear relations for the rational points. This proves the claim at inert $p$.

For ordinary $p$, use the first of the two coordinates in (2). Write $k=2e-1$ and
$$
 x=[p^k]\bar P,\quad y=[p]x,\qquad
 z=[p^k]\bar Q,\quad t=[p]z,\qquad c=\bar\pi\bmod\pi .
$$
Common proportionality would give
$$
 c\,g([\lambda]t)-g([\lambda]z)
       -r c\,g([\lambda]y)+r\,g([\lambda]x)=0.
 \tag{5}
$$
The nonzero row factor $\lambda$ was canceled. To obtain uniform finite tests, impose (5) for all allowed $\lambda$ on $E^4\times\mathbf G_m^2$ in characteristic zero, using homogeneous denominators, with $r,c$ both variable. Take finitely many equations cutting out the same locus by noetherianity. We give closed alternatives on each geometric component, hence after spreading out outside finitely many primes.

If one generic coordinate is torsion its order is bounded on that component. Otherwise pass to the identity component $B$ of the cyclic orbit closure. By a further progression the identity holds on the translate of $B$ through the generic tuple. Group the four projections $B\to E$ by equality of their connected kernels. Two projections in different groups jointly surject onto $E^2$: a proper connected image surjecting on both coordinates would be elliptic and the connected kernels would agree. Thus pole divisors belonging to different groups can meet only in codimension at least two on $B$. The sum of the terms within each group is constant, as any remaining pole would be uncanceled. Every group has at least two members since the individual functions are nonconstant.

If $x$ and $z$ belong to the same group, their projections are isogenous through an elliptic quotient. Some fixed nonzero CM relation between the two projections follows by an inverse isogeny. Clearing the bounded torsion translation on this particular generic component gives a relation $[\alpha]x+[\beta]z=O$ with fixed $\alpha,\beta$ not both zero. These finitely many relations exclude only finitely many study primes independent of $k$: multiplication by $p^k$ is invertible on $E(\mathbf F_p)$ for the curves in question, and every corresponding fixed $[\alpha]P+[\beta]Q$ is nontorsion. The same reasoning excludes bounded order of any single coordinate.

All other partitions are into pairs. Within each pair the translated functions are proportional up to an additive constant. As in the proof of R2596, their translation stabilizers on the elliptic quotient agree, so the variables differ by an affine automorphism of $E$: quotienting the two projections further by the translation stabilizer of $g$ gives maps with equal kernels. The slope and translation of this automorphism satisfy the characteristic-zero conclusions above, including (4).

If the two partners are $(x,y)$ and $(z,t)$, (5) on the first pair gives $y=[u]x$ and $c=u$. After reduction this forces $\bar\pi=u+d\pi$ with $d$ a CM unit for large $p$, by the estimate $|d|=1+O(p^{-1/2})$. But $[\pi]x=x$, so $[d]x=O$, impossible for the large order of $x$.

In the remaining pairing $(x,t),(y,z)$ write $t=[u]x$, $z=[u']y$. Comparing the nonconstant coefficients in (5), using $g([u]Z)=u^{-1}g(Z)+\text{constant}$ along the pair, gives
$$
                    r=-c/u,\qquad rc=-1/u',\qquad c^2=u/u'.
$$
Both $u,u'$ belong to the square subgroup (4). Hence $c^2=u/u'$ factors over $K$ into two roots in $\mathcal O_K^\times$. Modulo $\pi$ one gets $\bar\pi\equiv v$ for one such fixed unit $v$. Again $\bar\pi=v+d\pi$ with $d$ a CM unit. Consequently $z=[u'(v+d)]x$ on the residue points. Clearing the common $p^k$ as above would make one of the finitely many nontorsion points $Q-[u'(v+d)]P$ reduce to $O$. This excludes just finitely many primes. The finitely many generic alternatives used here are algebraic closed conditions (including $c=u$ or $c^2=u/u'$); their spread to all sufficiently large characteristics follows by the constructible-image argument in R2596. This proves the uniform ordinary claim.

## One common function and a pair of supporting Frobenii

For the combined finite list let $A,B$ be the respective two residue-plane evaluations at $P,Q$, as linear maps on its coefficient space. Both are surjective and $B$ is not a scalar multiple of $A$. The quadratic form $\det(Ah,Bh)$ is nonzero: otherwise polarizing with a vector in $\ker A$ would give $\ker A\subset\ker B$. The induced endomorphism on the plane would preserve every line, hence would be scalar. A nonzero quadratic form in odd characteristic is nonzero on a basis vector or the sum of two basis vectors, by its diagonal and cross coefficients. Thus enlarge the list by the pairwise products of its functions. Logarithmic differentiation and the principal Frobenius sums are additive under these products on the abelian quotient. One listed function has $\det(L_F(P),L_F(Q))$ a unit, proving the order in (3). Finally the group over $D_e$ has class at most two, so the commutator of the two Frobenius products expands as the product of their pairwise weighted commutators. Their exact total order forces the asserted pair.

The center reads a mixed expression at two possibly different supporting primes and depends alternatingly on the two rational **sources**. It is symmetric in the two rational **targets** in (3). The theorem leaves open the identification of this center or one of its terms with a second-order coefficient of the original CM measure; in particular it does not settle the finiteness of a usual primary group.
