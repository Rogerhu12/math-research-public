# Every specified Hecke system on a bounded solvable attachment of the original marking

**Proved.** There are absolute integers $s,B$ such that if a non-CM $E/\mathbf Q$ has an actual nonsplit-normalizer prime $p>B$, the following holds. Let
$$
 L=\mathbf Q\big(\mathbf P E[p],\mathbf P E[3^{2s}],E[2]\big),\qquad
 H=\operatorname{Gal}(L/\mathbf Q).
$$
Here projective fields use the kernel of the action modulo scalars. This is a solvable extension, of degree at most a fixed constant times $p+1$. The auxiliary marking has absolutely bounded level. For **every individual** normalized weight-two newform $g$ of exact level $p^2$ and trivial character, the $H$-module $A_g(L)\otimes\mathbf C$ has an irreducible constituent $\sigma$ with
$$
                4\mid\dim\sigma,\qquad
                \operatorname{tr}\sigma(c)=0,\qquad
                \det\sigma(c)=1                                  \tag{1}
$$
at complex conjugation $c$. Moreover the occurrence is on the $g$-coordinate for any specified embedding of the Hecke field. It comes from the original point or one of its three cyclic two-neighbors, with their original transported markings, by rational changes of marking and Hecke projection. We give the more precise finite representation containing $\sigma$ below. There is no assumption on the denominator, the rotation field, or the orders of the local types.

If $g_p$ is principal series and $\sigma$ is self-dual, the global sign of $g\otimes\sigma$ is $+1$, even at common ramification. This last statement is a sign calculation; it does not infer analytic vanishing from a rational point for a higher-dimensional Artin twist. The constituent need not be prescribed in advance or the same for two different $g$.

## 1. Four rational centers and a genuine small-field collision

Write $J=j(E)$. For any fixed $s$ use the compactified full arithmetic marking of level $N=p3^{2s}$ modulo scalars, with group
$$
 G=G_p\times G_3=\mathrm{PGL}_2(\mathbf F_p)
                    \times\mathrm{PGL}_2(\mathbf Z/3^{2s}).
$$
The marking action is defined over $\mathbf Q$. Each geometric component is a congruence curve, with the stabilizer of a determinant component acting on it through the deck group of the map to $X(1)$. The components are indexed by the determinant square classes and permuted transitively by $G$. At $q\nmid 6p$ the full marked model and its scalar quotient are smooth and proper with the same geometric description. To see the freeness needed for the quotient on noncusps, a geometric automorphism acting as a scalar on $p$-torsion has scalar square one by the Weil pairing, hence equals a sign: the other automorphisms at $j=0,1728$ have order three, four or six and their nontrivial projective action persists for $p>3$. At cusps a scalar preserving a component and fixing a cusp would have to be a unipotent modulo overall sign, so is again just an overall sign. Equivalently the congruence subgroup for one component is the inverse image of the determinant-one scalars at the two factors, modulo overall sign.

Use four centers $0,1728,54000,287496$. The third is two-isogenous to the first: shifting the rational root of $y^2=x^3+1$ to zero gives coefficients $(-3,3)$ of $x^2,x$; the quotient by $(0,0)$ has coefficients $(6,-3)$ and invariant $256(36+9)^3/(9\cdot48)=54000$. Shifting the root $1$ of $y^2=x^3-x$ gives $(3,2)$ and the quotient has $(-6,1)$, with invariant $256\cdot33^3/32=287496$. Take $S$ to contain $2,3,5,7$ and all primes dividing the pairwise differences of the centers. Write $J=A/B_0$ in lowest terms. For large $p$ at most one of $A-j_i B_0$ is divisible by $p$. All four integers are nonzero by non-CM. If no special invariant occurs at any $q\notin S\cup\{p\}$, at least three of these integers $u_i$ are $S$-units since $(u_i,B_0)=1$. But
$$
      (j_2-j_3)u_1+(j_3-j_1)u_2+(j_1-j_2)u_3=0
$$
after renumbering. Dividing through by the negative last term gives an $S$-unit equation $x+y=1$. Finiteness of its solutions (J.-H. Evertse, *On equations in S-units and the Thue–Mahler equation*, Invent. Math. 75 (1984), 561–584) gives finitely many ratios $u_1/u_3$, hence finitely many rational $J$. For these finitely many non-CM invariants J.-P. Serre's open image theorem (*Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, 1972) bounds the exceptional projective primes even allowing twists. This proves existence of a noncuspidal contact at such a $q$ for all sufficiently large $p$; the denominator was arbitrary.

For the first two centers write $E_1=E$. At the last two choose one of the three geometric cyclic two-subgroups whose reduction gives the dual isogeny back to the respective first or second center, and take $E_1$ to be its quotient. Such a subgroup exists by lifting the special kernel over a good-model extension using the prime-to-$q$ finite étale property. Transport the marking to $E_1$ by the isogeny. The special invariant of $E_1$ is 0 or 1728. This uses only the special isomorphism and the lifted subgroup, not CM in characteristic zero.

Let $P$ be this point on the arithmetic curve. The extra automorphism of the reduction acts nontrivially on projective $p$-markings and with determinant one. Its matrix on the whole marking gives $a\in G$ preserving the component such that $P$ and $aP$ have identical reduction but are different in characteristic zero. These points are defined over $L$, since quotient isogenies commute with transport and scalars on both factors are forgotten. Locally their ramification index is at most six: at $q>5$ good reduction is obtained after an unramified extension and a tame scaling of ramification degree dividing one of $1,2,3,4,6$ (use a short equation and scale by a twelfth root of its discriminant; $j$ integral makes both new coefficients integral). All prime-to-$q$ torsion is then unramified. Thus for a smooth parameter centered at either lift the separation has valuation at least $1/6>1/(q-1)$.

## 2. A nonzero stable space for each specified system

Let $n=2s$, $R_n=\mathbf Z/3^n$. Write $W_n$ for the kernel of the natural projection
$$
 \mathbf Q[\mathbf P^1(R_n)]\longrightarrow\mathbf Q[\mathbf P^1(R_{n-1})].
$$
It is the orthogonal complement of the sums of the fibers. The principal subgroup $K_{n-1}$ in $G_3$ has precisely these fibers as orbits. Thus on the permutation representation $W_n$ is the image of one minus the $K_{n-1}$-average.

For each $g$ consider all the maps from the marked curve to $X_0(p^2)$ obtained as follows. Choose an ordered pair of distinct $p$-lines, and a cyclic subgroup of order $3^n$. Quotient by the latter, transport the two lines, and take the cyclic $p^2$-chain from the first quotient through the middle curve to the second, as in [the ordered-pair argument](R2119-every-large-order-principal-type-on-the-original-marking.md). The maps are rational, using labels, and permuted by the marking group. Compose the induced maps on the product Jacobian with projection to $A_g$. Take their span with differences in $W_n$ at 3. On the target choose the $g$-embedding on differentials, using any one fixed algebraic embedding into $\overline{\mathbf Q}_q$. The resulting subspace of differentials upstairs is $G$-stable.

This space is nonzero, as can be seen already on one complex component. Write $E_\tau=\mathbf C/(\mathbf Z+\tau\mathbf Z)$. Choose the $3^n$-line generated by $\tau/3^n$; its quotient has parameter $\tau/3^n$. Order the $p$-lines so that the first quotient has parameter $\tau/(p3^n)$, and the cyclic chain out of it has kernel the horizontal subgroup of order $p^2$. Indeed the first quotient is by the vertical line and its dual followed by quotient by the horizontal line gives just this kernel. Thus the pullback of the normalized eigen-differential on this branch is a nonzero scalar times
$$
                    g(\tau/N)\,d(\tau/N).
$$
Translation by $N/3$ on $\tau$ fixes the $p$-marking and changes the $3^n$-line only within its fiber at $n-1$. It multiplies the degree-one Fourier coefficient in $\exp(2\pi i\tau/N)$ by a primitive cube root of unity. Hence the difference has nonzero pullback and belongs to the required space. This works at every coefficient embedding by normalization of $g$. No congruence prime at the chosen $q$ need be inverted in the integral model.

## 3. Saturated differentials and the actual point

Over a sufficiently large finite extension of $\mathbf Q_q$ take the intersection of the above characteristic-zero space with the lattice of regular differentials on the smooth model. This is a nonzero saturated $G$-stable lattice; its reduction is a nonzero space of special-fiber differentials by the exact sequence of multiplication by a uniformizer. There is no common base point of this reduction at a noncusp. Indeed, a single common zero would give all the points in the geometric fiber over its invariant by transitivity of changes of marking. On a component of degree $I$ over the $j$-line there are at least $I/3$ such points by the automorphism bound. But $2g_{\rm geom}-2<I/6$ by Riemann–Hurwitz on the complex component (branch indices at most three and two at the elliptic points, and total cusp contribution strictly below $I$). This contradicts the degree of a nonzero differential on any component where it is nonzero.

Choose a differential in the intersection reducing to a nonzero value at the common specialization of $P,aP$. Its abelian integral from $P$ to $aP$ is nonzero. In a parameter centered at $P$ the power series has integral coefficients and unit constant term before integration. If the separation has valuation $h>1/(q-1)$, then for each $i>1$ the inequality
$$
              (i-1)h>v_q(i)
$$
makes the integrated term of degree $i$ strictly smaller than the first. Here the abelian integral agrees on the residue disk with the local primitive by the formal logarithm on the original Jacobian. Thus saturation has only been used **upstairs**, without asserting smoothness of reduction of an optimal quotient.

For precision about arithmetic descent, let $\Omega$ be a singleton in the first two cases and the three original two-lines otherwise. Let $\mathcal P$ denote the ordered pairs of distinct $p$-lines. There is an $H$-equivariant map
$$
  \mathbf Q[\Omega]\otimes\mathbf Q[\mathcal P]\otimes W_n
                    \longrightarrow A_g(L)\otimes\mathbf Q .        \tag{2}
$$
Use the indicated original curve or neighbor, the indicated ordered pair and the weighted sum over the $3^n$-lines; project the resulting degree-zero divisor on $X_0(p^2)$ to $A_g$. The degree is zero by the defining fiber-sum condition. Transport by a two-isogeny is invertible at $3,p$. The operations use the original subgroups, so Galois acts simultaneously on the three label sets as indicated, even for entangled division fields.

Composing one of the weighted maps of §2 with the divisor $[aP]-[P]$ gives a difference of two values of (2): the marking change only reindexes the pair and the $3^n$-lines and preserves $W_n$. If (2) were zero on the chosen coefficient coordinate after extending scalars, every such difference would pair to zero with the corresponding eigen-differential by functoriality of logarithms and the coefficient action. This applies equally after identifying that algebraic coefficient embedding in $\overline{\mathbf Q}_q$: vanishing of a projection on a rational finite-dimensional point span is an algebraic linear condition. The nonzero integral contradicts this. Consequently the point module contains a constituent of the displayed source at the specified coefficient coordinate. We require no descent of a single differential modulo $q$ from an integral newform quotient.

## 4. The same deep subgroup for every actual joint image

By K. Arai, [*On uniform lower bound of the Galois images associated to elliptic curves* (2008), Theorem 1.2](https://www.numdam.org/item/JTNB_2008__20_1_23_0.pdf), choose an absolute $a_0\ge1$ such that the original 3-adic image contains $1+3^{a_0}M_2(\mathbf Z_3)$. Use any $s\ge 2a_0$ and $n=2s$. In $H$ the group
$$
       U=\{1+3^s X:\ X\in\mathfrak{sl}_2(\mathbf Z/3^s)\}
$$
at 3 with the other two entries trivial actually occurs. Here we identify the projective kernel with traceless matrices, since two is a unit. To prove this, the common quotient of the 3-primary marking image and the other two images together is a quotient of a subgroup of a dihedral group times $S_3$. Its 3-Sylow groups are abelian, as are those of every such subgroup or quotient. Thus the image of the principal pro-3 group at depth $a_0$ in the common quotient is abelian. Its commutators lift with both other components trivial by the elementary subdirect-product description.

For each $s\le i<2s$ the commutators at depths $a_0,i-a_0$ have leading matrices $[X,Y]$ at depth $i$, since both depths are positive. These span the three traceless elementary directions over $\mathbf F_3$ (use diagonal matrices and the two opposite off-diagonal units). Successive lifting through the finite filtration gives all of $U$. This proof allows arbitrary entanglements.

Write $R=\mathbf Z/3^s$. The action of $U$ on the lines over $R_n$ preserves each fiber over $\mathbf P^1(R)$ and acts on that fiber by translations through a surjective linear form $X\mapsto\ell(X)$ on $\mathfrak{sl}_2(R)$. For the first coordinate line, writing its lifts as $(1,3^s t)$, this is $\ell(X)=X_{21}$. The characters in $W_n$ on this fiber are exactly the characters of $R$ of conductor $3^s$ pulled back by $\ell$, since taking the last fiber sum kills precisely the primitive frequencies. By the trace pairing their matrices have form $uE_{12}$ with $u$ a unit of $R$. Conjugation supplies the other fibers. Hence every weight in the source of (2) on $U$ reduces to a nonzero nilpotent in $\mathfrak{sl}_2(\mathbf F_3)$.

The actual mod-three image has no fixed line, since a rational three-isogeny is excluded by [P. Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies* (2019)](https://arxiv.org/abs/1702.01985). Thus it is transitive on the four lines or has two orbits of size two. In the latter case the permutation group is contained in the group generated by the two disjoint transpositions. Transitivity within each pair and the presence of complex conjugation, a single transposition, would force the whole group of order four.

A nonzero nilpotent over $\mathbf F_3$ has kernel equal to its image, and there are two choices per line. Complex conjugation has eigenvalues $1,-1$ and swaps the two choices over either of its eigenlines. In the transitive case the eight nilpotents thus form one orbit. In the two-pair case a transposition fixing either pair pointwise is present, and acts on a lift of its fixed line with opposite eigenvalues; consequently both orbits of nilpotents have size four. In both cases $c$ fixes no nonzero nilpotent since its centralizer consists of diagonal matrices in an eigenbasis.

In any irreducible constituent $\sigma$ of (2) the $U$-weight spaces are permuted by $H$. Grouping them by their reduced labels, the dimensions are constant on each reduced orbit. This proves $4\mid\dim\sigma$ (in the transitive case $8\mid\dim\sigma$), and the fixed-point-free permutation by $c$ gives trace zero. Thus the negative eigenspace has even dimension, proving (1). The solvability and degree assertions follow directly from the dihedral group of order $2(p+1)$, the solvable group $\mathrm{PGL}_2(\mathbf F_3)=S_4$ with a 3-group kernel at higher level, and $S_3$ at two.

Finally if $g_p$ is principal series, the unitary parameters of $g$ at **every** finite place are reciprocal characters $\mu_v,\mu_v^{-1}$. For self-dual $\sigma$ the local tensor is a dual pair, with root number $\det(\mu_v\sigma_v)(-1)$ by local epsilon-factor duality. Multiplying, the character contributions disappear by even dimension and the remaining product is $\det\sigma(c)=1$. The infinite factor is $(-1)^{\dim\sigma}$ for weight two, also positive. This is the dual-pair calculation of [R1933 §6.4](R1933-original-octahedral-rank-bridge-and-forced-zero.md) without any disjointness of conductors.

The new quantifier is that **each specified** $g$ has actual point support. It costs a variable constituent of (2). To contradict an exceptional prime via a rank-zero statement it would suffice, for one $g$ for that same original input, to kill all the relevant constituents simultaneously. A positive proportion of nonvanishing twists with no such simultaneous assertion is not enough.
