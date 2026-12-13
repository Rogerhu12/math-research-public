# R2854 — The entire exterior commutator of strict usual marks and simultaneously unobstructed symmetric-square planes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-entire-exterior-commutator-of-strict-usual-marks-and-simultaneously-unobstructed-symmetric-square-planes.md)。以下保留全部证明正文。

# The entire exterior commutator of strict usual marks and simultaneously unobstructed symmetric-square planes

Let $E:y^2=x^3+5x^2-12x$ be the fixed rank-two non-CM elliptic curve used in R2826. Let $T=T_pE$, $F_b=\mathbf Q(E[p^b])$ and $S=\{\infty,p\}\cup\{\ell:\ell\mid N_E\}$. Denote by $G_S$ the Galois group over $\mathbf Q$ unramified outside $S$. All assertions below hold for **every sufficiently large** $p$, with a finite exceptional set depending only on $E$. At the infinite place use Tate-modified cohomology. All $p$ considered are odd.

R2826 constructed an unramified class-two extension of a pure torsion field whose commutator retained the Weil-pairing projections. Here we retain the complementary irreducible three-dimensional constituent of the exterior square, for every pair of distinct marks. At most two label vectors in this constituent need to be killed in the entire construction. Moreover, for integral marks one can retain **all** pair components on a saturated sublattice of at least half the rank, choosing the sublattice once at infinite precision. The loss estimates are independent of the number of labels, their depths, and the torsion field.

## A class extension at finite precision

Fix $b\ge m\ge1$. Let $B$ be the finite group of strict usual marks in R2826. Equally, one may use any subgroup of usual $p^m$-Selmer marks whose localization in $H^1(\mathbf Q_p,E[p^m])$ vanishes. Choose elementary divisors $B=\bigoplus_i\mathbf Z/p^{a_i}$ with $a_i\le m$ and set
$$
 \begin{aligned}
 D&=\operatorname{Hom}(B,E[p^m]),\\
 U_+&=\bigoplus_{i\le j}\mathbf Z/p^{\min(a_i,a_j)},&
 U_-&=\bigoplus_{i<j}\mathbf Z/p^{\min(a_i,a_j)}.
 \end{aligned}                                                     \tag{1}
$$
The label groups $U_\pm$ have trivial arithmetic action. There exist a cyclic subgroup $L_+\subseteq U_+$ and an at-most-two-generated subgroup $L_-\subseteq U_-$ such that over $F_b$ there is an everywhere-unramified Galois extension $Z/F_b$ with translation quotient $D$, commutator subgroup exactly
$$
 C=\big(\mathbf Z_p(1)\otimes(U_+/L_+)\big)
       \ \oplus\
   \big(\operatorname{Sym}^2 T\otimes(U_-/L_-)\big),                \tag{2}
$$
and $C$ is central. The primes of $F_b$ over $S$ split completely. Over the translation field $Y=Z^C$, (2) is a quotient of the ordinary ideal class group even after dividing by these primes. The field $Z$ is Galois over $\mathbf Q$, and conjugation on (2) is the stated Galois action. The full group-theoretic center can contain translations when some commutator components have been projected out.

For $s$ labels of common order $p^m$ this retains at least $\max\{0,s(s+1)/2-1\}$ full cyclotomic copies and $\max\{0,s(s-1)/2-2\}$ full symmetric-square copies at depth $m$. For arbitrary elementary divisors the loss at each exponent threshold is at most one and at most two labels, respectively. For R2826 the elementary divisor type of $B$ dominates that of $\mathbf Z/p^m\oplus\Sha(E/\mathbf Q)[p^m]$.

### The two global obstruction coefficients

The trace-zero adjoint $A=\operatorname{ad}^0 T$ satisfies
$$
 H^0(G_S,A/p)=0,\qquad H^2(G_S,A/p)=0,\qquad
 \dim_{\mathbf F_p}H^1(G_S,A/p)=2.                                 \tag{3}
$$
Absolute irreducibility and $p\ne2$ give the first equality. For the second use Weston's proof of Theorem 5.5, with Proposition 2.2 and Proposition 4.4, in *Unobstructed modular deformation problems*. He proves the vanishing of $H^2(G_S,\operatorname{ad}E[p])$ for all sufficiently large good $p$ satisfying $a_p^2\not\equiv1\bmod p$ for the weight-two newform of trivial nebentypus. His definition of unobstructedness is cohomological, and his proof establishes that definition before concluding formal smoothness of the ring. The curve has the rational point $(0,0)$ of order two, so $\#E(\mathbf F_p)$ and $a_p=p+1-\#E(\mathbf F_p)$ are even at every odd good $p$. The Hasse bound gives $|a_p|<p-1$ for all sufficiently large $p$. Thus $a_p\equiv\pm1\bmod p$ is impossible. The trace-zero representation is a direct summand. Finally complex conjugation has two negative eigenvalues and one positive eigenvalue on $A$; the global Euler characteristic gives the third assertion.

The same argument controls coefficients integrally. Vanishing of $H^2(G_S,A/p^a)$ follows by dévissage. There are no invariants at any finite precision, since there are none at precision $p$. The transition maps on $H^1$ are surjective. Passing to the limit and using the exact sequence for multiplication by $p$ gives
$$
       H^1(G_S,A)=\mathbf Z_p^2,\qquad H^2(G_S,A)=0,\qquad
       H^1(G_S,A/p^a)=H^1(G_S,A)/p^a.                              \tag{4}
$$
Here finite-level cohomology is finite, so the inverse-limit exact sequences have no derived-limit term. The displayed integral $H^1$ is torsion-free by the invariants assertion and is finitely generated by reduction modulo $p$ and completeness.

Write $H_c^i$ for global compactly supported cohomology relative to the local complexes at $S$. The Weil pairing identifies the dual lattice $(\operatorname{Sym}^2T)^*(1)$ with $A$; the identification is integral for $p\ne2$. Poitou–Tate duality, (4), and a single choice of basis of $H^1(G_S,A)$ give for each finite $p$-primary trivial module $U$ natural identifications
$$
 H_c^2(G_S,\operatorname{Sym}^2T\otimes U)=U^2,\qquad
 H_c^2(G_S,\mathbf Z_p(1)\otimes U)=U.                             \tag{5}
$$
Indeed the Pontryagin duals are $H^1(G_S,A\otimes U^\vee)$ and $\operatorname{Hom}_{\mathrm{cont}}(G_S,U^\vee)$. For the first apply (4) on cyclic modules. The description is functorial for the reduction and inclusion between two cyclic groups since all classes lift integrally; equivalently the natural tensor map from $H^1(G_S,A)\otimes U^\vee$ is an isomorphism. For the second, the maximal abelian pro-$p$ quotient unramified outside $S$ is $\mathbf Z_p$ by Kronecker–Weber: omit the finitely many $p$ dividing $\prod_{\ell\mid N_E}(\ell-1)$. A basis of this quotient has been chosen as well. Passing to inverse limits gives the respective integral compact groups $\mathbf Z_p^2$ and $\mathbf Z_p$.

### Lifting the full exterior square

A mark of order $p^{a_i}$ can be taken at its own precision in $H^1(G_S,T/p^{a_i})$. Indeed $E(\mathbf Q)[p]=0$, and the cohomology exact sequences for the inclusion and multiplication maps identify the subgroup killed by $p^{a_i}$ in $H^1(G_S,E[p^m])$ with the image of this smaller precision. More explicitly, the map to $H^1(G_S,E[p^{m-a_i}])$ vanishes on that subgroup because its composition with coefficient inclusion is multiplication by $p^{a_i}$ and that inclusion induces an injection. The same argument works locally at finite $v\in S$: $E(\mathbf Q_p)[p]=0$ for the large $p$ above, by good reduction, the absence of formal $p$-torsion over $\mathbf Q_p$, and $p\nmid\#E(\mathbf F_p)$. At fixed bad places there is no local $p$-torsion for large $p$ and the ordinary Kummer condition is zero. Thus each mark is a coboundary at all $v\in S$. Choose representative cocycles, combine them into $x:G_S\longrightarrow D=\bigoplus_i T/p^{a_i}$, and choose local primitives.

As in R2826 the restriction of $x$ to $G_{F_b}$ has full image $D$. For completeness its reductions in each elementary coordinate are independent residual classes: their images under the injection $H^1(G_S,E[p])\to H^1(G_S,E[p^m])$ are the distinct socle generators. The residual classes stay independent on restriction to $G_{F_b}$ by inflation-restriction, since a residual nonidentity central scalar of $\operatorname{Gal}(F_b/\mathbf Q)$ kills the inflation group by the scalar lemma. Here the $p$-adic image is full for the fixed non-CM curve and every sufficiently large $p$. The residual image is an arithmetic submodule of a direct sum of copies of the absolutely irreducible $E[p]$ with scalar endomorphisms. Independence excludes any proper submodule. Nakayama gives the integral mixed-precision image.

Use the group $D\times\bigwedge^2D$ with multiplication
$$
       (d,z)(e,w)=(d+e,z+w+\tfrac12 d\wedge e).
$$
Its commutators are $d\wedge e$. By separating diagonal labels and distinct pairs one has
$$
 \bigwedge^2D =
    \big(\mathbf Z_p(1)\otimes U_+\big)\oplus
    \big(\operatorname{Sym}^2T\otimes U_-\big).                      \tag{6}
$$
Indeed each distinct pair contributes $T\otimes T$ at the minimum of its two precisions, which splits into the two interchange eigenspaces because $p$ is odd. A single label contributes its determinant only.

The obstruction to lifting $x$ with the chosen local trivializations lies in $H_c^2(G_S,\bigwedge^2D)$. To see this directly, the defect of the section $(x(g),0)$ in the cocycle equation is $\frac12 x(g)\wedge gx(h)$. At each $v\in S$ lift the local coboundary to a coboundary in the new group, using the local primitive with central coordinate zero. Its central coordinate supplies a primitive for the restricted defect with the consistent sign. These data form a relative degree-two cocycle for the cone of global restriction shifted by $-1$. If it is a boundary, a global central cochain corrects the section and at $S$ it differs from the prescribed local correction by central coboundaries. The resulting crossed cocycle is therefore locally a coboundary. This construction is natural for every equivariant quotient of the center, even when the local primitives have been fixed beforehand.

By (5) and (6) this obstruction consists of one vector in $U_+$ and two in $U_-$. Take for $L_\pm$ the spans of those actual vectors and pass to the quotient. Naturality in (5) kills the entire relative obstruction. Use the resulting cocycle together with the action on $E[p^b]$ to define the extension. Over $F_b$ the action is trivial and the restricted image is a subgroup of $D\times C$ surjecting onto $D$. Commutators of its lifts of $D$ span $C$, by the definition of the exterior square and the surjection in (6). It follows that this subgroup is the full group. The local coboundary is zero on $G_{(F_b)_w}$ for $w\mid S$ as the coefficients and group are trivialized; all other places were unramified from the start. This proves (1)–(2) and the assertion on the ideal class group of $Y$.

## An integral isotropic sublattice

Let $X$ be the lattice of strict integral usual marks, namely the kernel of localization at $p$ on $\operatorname{Sel}(T)=\varprojlim_m\operatorname{Sel}_{p^m}(E/\mathbf Q)$, or a saturated sublattice of this kernel. Put $s=\operatorname{rank}_{\mathbf Z_p}X$. This lattice injects modulo $p$ into global residual cohomology: the integral usual Selmer subgroup is saturated in $H^1(G_S,T)$ since its local finite conditions are intersections with rational finite conditions at these good coefficient primes. Alternatively, if $p x$ is usual, the images of $x$ in the local inverse-limit Weil–Châtelet groups $T_pH^1(\mathbf Q_v,E)$ are killed by $p$ and hence zero; these Tate modules are torsion-free. The local target at $p$ for the extra strict condition, $E(\mathbf Q_p)^\wedge_p$, is torsion-free as well. There is no global $H^0(G_S,T/p)$, so the integral cohomology has no $p$-torsion. Reduction on each such saturated lattice is therefore injective into $H^1(G_S,E[p])$.

Take integral cocycles forming a basis of $X$, and integral local primitives at $S$. Extend these local choices linearly on $X$. The $\operatorname{Sym}^2T$ component of the above construction on every ordered pair gives a single alternating bilinear map
$$
        \Omega:\bigwedge^2 X\longrightarrow
        H_c^2(G_S,\operatorname{Sym}^2 T)=\mathbf Z_p^2.             \tag{7}
$$
In detail the off-diagonal part of the exterior defect at labels $i,j$ is proportional to $x_i(g)\odot g x_j(h)-x_j(g)\odot g x_i(h)$, with $\odot$ the symmetric product. The off-diagonal local correction for a lifted coboundary obeys the same alternating rule with the linear local primitives. This proves bilinearity and alternation, including the signs on interchanged labels, without choosing independent primitives anew for new labels. Continuity and functoriality of the integral obstruction follow either from the cone of continuous integral cochains or by reduction at every level; the finite cohomology groups satisfy the Mittag-Leffler condition.

There is a saturated $X_0\subset X$ of rank at least $\lceil s/2\rceil$ such that $\Omega(\bigwedge^2X_0)=0$. If a primitive vector $u$ is prescribed, it can be included in a saturated $X_0$ of rank at least $\lfloor s/2\rfloor$ (and at least one). Here is a proof over $\mathbf Q_p$ of the two-form assertion. Write the forms as $A_0,B_0$. If $A_0$ has nonzero radical, choose $v$ in it. Take the $B_0$-orthogonal of $v$ and quotient by $v$; both forms descend and the dimension drops by at most two. Induction gives the claimed bound by lifting and adjoining $v$. If $A_0$ is nondegenerate, write $B_0(x,y)=A_0(Hx,y)$. The operator $H$ is $A_0$-self-adjoint. Each cyclic subspace generated by $v,Hv,\ldots$ is isotropic for both forms because $A_0(v,H^kv)=0$ by alternation and self-adjointness. Its $A_0$-orthogonal is $H$-stable and the orthogonal quotient inherits both forms with nondegenerate first form. Induction gives half the dimension, including the whole cyclic subspace. To force an arbitrary $u$ in the general case, take the common orthogonal of $u$ for the two forms, quotient by $u$, and apply the already proved bound in dimension at least $s-3$. Finally intersect the rational space with $X$; the intersection is saturated and contains the prescribed primitive vector.

Project the class-two group onto the cross symmetric-square centers for these independent labels. The entire relative obstruction vanishes on $X_0$, so we obtain a single integral unipotent lift with **all**
$$
              \operatorname{Sym}^2T\otimes\bigwedge^2 X_0^*
                                                                         \tag{8}
$$
as commutators. Take a basis of $X_0$ to interpret this as one copy for each unordered pair. The integral cochain correction exists by vanishing in compactly supported cohomology. Reduction gives compatible finite extensions at every depth, with relative degree and ramification properties as above. The residual independence and the scalar lemma also work over $\mathbf Q(E[p^\infty])$, and then topological Nakayama gives the full integral translation image. If desired, retain the determinant components modulo their one vector at the same time, independently of (8).

Write $r=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. The integral usual Selmer exact sequence has quotient $T_p\Sha$ of rank $r$ and rational-point lattice of rank two. Localization at $p$ has target of rank one. Thus $s\ge1+r$ for the full strict lattice. In particular $r\ge2$ forces a pair of compatible strict marks giving an entire $\operatorname{Sym}^2T$ commutator at arbitrary depth with complete splitting at $S$. For prescribed $u$ the estimate gives such a pair whenever $s\ge4$. At $s=3$ the freedom to vary the plane is important: two alternating forms need not have a common isotropic plane through a prescribed line.

## Complete splitting on the same interval

Write $b=m+j$ and $P=p^{j+1}$. In the full extension of (2) every good $\ell\ne p$ such that
$$
   P\nmid\ell-1,\qquad P\nmid\ell+1-a_\ell,\qquad
                              P\nmid\ell+1+a_\ell                    \tag{9}
$$
splits over $F_b$. In particular one can still split every rational prime up to $2P-4\sqrt P$. Compared with the determinant-only construction R2850 there is one extra residue test, on the order of the quadratic twist over the residue field. It does not reduce the indicated interval for this curve.

Here are the details for the complementary weight. Let $F$ be Frobenius on $T$, $f=\operatorname{ord}(F\bmod p^b)$, and $d_0$ the prime-to-$p$ part of its residual order. Lift all labels to free integral coordinates at one precision before projecting to (2). A Frobenius in the semidirect product of the exterior group is represented faithfully on the affine space with successive blocks $\bigwedge^2 D,D,1$: a lift $(v,z,F)$ acts by
$$
   (w,e,1)\longmapsto
    ((\bigwedge^2F)w+\tfrac12v\wedge Fe+z,\ Fe+v,\ 1).
$$
Here $F$ acts diagonally on the free label copies, and arbitrary lifts of $v,z$ suffice. For its matrix $H$, the residual operator $H^{d_0}-1$ has nilpotence index at most six. The three diagonal blocks have respective indices at most $3,2,1$: the exterior square of a direct sum of size-at-most-two unipotent blocks is a subquotient of their tensor square, of index at most three. Thus $(H^{d_0}-1)^k$ is divisible by $p^{\lfloor k/6\rfloor}$. For $p\ge7$ this is at least $v_p(k)$ in the exponent. The binomial expansion gives $H^{d_0p^t}=1\bmod p^t$ for every $t\ge0$. Consequently $v_p(f)\ge m$ suffices to split every mark and commutator simultaneously. In particular all nonsemisimple residual Frobenius split because $v_p(f)=b$, by the integral two-dimensional unipotent calculation of R2850.

For semisimple residual $F$ let $d=d_0$. If $F^d\ne1\bmod P$ then $v_p(f)\ge m$ by the principal congruence order formula. If none of $\bar F$'s eigenvalues is $1$ or $-1$ and $\det\bar F\ne1$, then $F-1$ on translations and $\bigwedge^2F-1$ on all commutators are invertible over $\mathbf Z_p$: in the exterior layer the only possible eigenvalues are $\lambda_1^2,\lambda_1\lambda_2,\lambda_2^2$. Translation and then central conjugation therefore remove both entries integrally. Its $f$th power is trivial at precision $m$.

The remaining possibilities require $F^d=1\bmod P$ with $p\nmid d$. A fixed residual eigenvalue $\pm1$ lifts to exactly that root modulo $P$, by uniqueness of lifting the prime-to-$p$ root of unity. For distinct residual eigenvalues this follows from Hensel decomposition; for repeated eigenvalue $\pm1$ semisimplicity gives a scalar modulo $p$ and $F^d=1\bmod P$ forces the same scalar modulo $P$ by the simple-root factorization. Thus $P\mid\det(1\mp F)=\ell+1\mp a_\ell$. With $\det\bar F=1$, the same root-lifting gives $P\mid\ell-1$. This proves (9). For odd good $\ell$ all three positive integers in (9) are even, and the last two are at most $(\sqrt\ell+1)^2$. For $\ell\le2P-4\sqrt P$ each is strictly less than $2P$, so none is divisible by the odd number $P$. Any fixed exceptional small places can also be absorbed by increasing the threshold for $p$. This gives the interval.

## Scope and sources

The integral symmetric-square constituent and the simultaneous vanishing (7)–(8) concern non-CM marks in pure division fields, including marks from the full usual group. R2826 and R2850 treat the determinant constituent. R1541 and R1543 treat adjoint characters and strict classes in the CM setting by a different coefficient calculation. Weston's vanishing here is over $\mathbf Q$ for the trace-zero adjoint. The class quotient (8) is over the marked translation field, where its transgression is its nonzero commutator; the vanishing over $\mathbf Q$ alone supplies no upper bound there. An arithmetic upper bound on these unramified symmetric-square quotients strong enough to exclude the pair for infinitely many $p$ would be an additional input toward the rank-two finiteness problem.

- Tom Weston, *Unobstructed modular deformation problems*, §§2, 4, 5, especially Proposition 2.2 and Theorem 5.5. https://arxiv.org/pdf/math/0212091
- [R2826, strict usual marks over pure torsion fields](../notes/2026-12-13-arbitrary-splitting-intervals-for-the-complete-usual-group-in-a-pure-torsion-field-at-additive-extra-depth.md).
- [R2850, exact splitting in the determinant class-two extension](../notes/2026-12-13-exact-local-splitting-in-the-full-two-step-class-extension-at-the-same-division-depth-as-the-linear-quotient.md).
