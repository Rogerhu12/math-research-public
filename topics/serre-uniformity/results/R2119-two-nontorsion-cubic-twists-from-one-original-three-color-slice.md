# R2119 — Two nontorsion cubic twists from one original three-color slice

Full amended source: blob `0c2f6a328bb0f8ff4aaa03af407f90dae9d7b533`, 18,199 characters. This replaces the previously published 18,580-character source by applying Furiò–Lombardo, Theorem 1.5, to the actual original input. Root checked the primary theorem directly and read every changed passage. The preceding full torsion and descent audits are retained.

Let \(E/\mathbf Q\) be non-CM with \(J=j(E)\), discriminant \(\Delta\) of a rational Weierstrass model, and an actual nonsplit-normalizer prime \(p>37\). Denote the quadratic Cartan field by \(K=\mathbf Q(\sqrt{k})\) and the sign squareclass of \(E[2]\) by \(\delta=[\Delta]=[J-1728]\). Suppose
\[
        p\equiv5\bmod6,\qquad 3\parallel(p+1).
                                                                       \tag{1}
\]
Assume the selected color field \(H\) in §1 does not contain an original nonzero two-torsion point, and one of the following torsion conditions holds.

1. \(\delta\notin\{1,-3\}\).
2. \(\delta=1,\ K\ne M_0=\mathbf Q(\sqrt{-3})\).
3. \(\delta=-3,\ K\ne M_0\) and, on writing \(\Delta=-3u^2,\ t=(c_6-72u)/(144u)\), neither \(t\) nor \(t+1\) is twice a rational cube.

The condition on \(H\) holds whenever \(\delta\ne k\), or whenever a quadratic twist of \(E\) has good reduction at \(p\). These are separate sufficient conditions and include \(\delta=k\) in the good-twist case. The possible prime residues here are \(2,5\bmod9\) among primes \(5\bmod6\). Let \(b=-1728/\Delta,\ C=B_b:y^2=x^3+b\), and \(M_0=\mathbf Q(\zeta_3)\). Put \(D=\mathbf Q(\sqrt{-3k})\), interpreted as \(\mathbf Q\) if \(K=M_0\). The field \(D\) is real. The construction below determines a pair of inverse cubic classes \(d,d^{-1}\) in \(D^\times/D^{\times3}\) from the actual action on three sets of original \(p\)-lines. Then the two curves
\[
                      B_{b/d^2},\qquad B_{bd^2}                         \tag{2}
\]
have explicitly marked \(D\)-points. If \(K\ne M_0\), **both** points are of infinite order. If \(K=M_0\), at least one of the two specified rational points is of infinite order. In either case one obtains an actual non-torsion point on \(C\) over a non-Galois cubic field with its specified real embedding, given by the stabilizer of a set of lines. These three conjugate marks span a copy of the standard representation of \(S_3\) modulo torsion, giving a rank increase over the original rational curve. The two curves in (2) are nonisogenous even over \(DM_0\). These assertions allow integral \(J\), a single attained prime with no greater prime, and wholly shallow pole orders. They apply in particular to eligible primes \(11\bmod12\), as well as to those \(5\bmod12\).

## Three equal sets of lines and a rational cubic class

Choose a nonsplit torus containing the rotations of the original image and identify its residual plane with \(\mathbf F_{p^2}\). The lines form a torsor under the cyclic group
\(\mathbf F_{p^2}^\times/\mathbf F_p^\times\) of order \(p+1\). Choose one of the two surjections of this group onto \(\mathbf Z/3\) and an origin line. Denote by \(j(U)\in\mathbf Z/3\) the resulting value for a line \(U\). Each fiber contains \(m=(p+1)/3\) lines. For every Galois element \(g\),
\[
           j(gU)=e_K(g)j(U)+t(g),\quad
           e_K(g)=\begin{cases}1&g|_K=1,\\-1&g|_K\ne1.\end{cases}         \tag{3}
\]
Indeed a torus element translates the cyclic group; conjugation \(x\mapsto x^p\) inverts it modulo scalar multiplications. For the original task the actual image is the full nonsplit normalizer by [Furio–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780#page=3), since \(E/\mathbf Q\) is non-CM and \(p>37\). Thus all three color translations occur. Changing the origin translates all labels, and the other cubic character reverses them. The Galois permutation group on the three colors contains a reflection since \(K\) is imaginary. It is therefore \(S_3\), with sign cutting out \(K\).

Choose the color fixed by a complex conjugation. Its stabilizer field \(H\subset\mathbf R\) is a real-embedded non-Galois cubic field, and has no quadratic subfields. Its normal closure is the \(S_3\) color field with unique quadratic subfield \(K\). Write \(e_3\) for the sign of the action on \(\zeta=\zeta_3\). On \(G_D\) one has \(e_K=e_3\). Equation (3) gives the \(\mu_3\)-valued cocycle
\[
                \chi(g)=\zeta^{t(g)},\qquad
                 \chi(gh)=\chi(g)\,g\chi(h)\quad(g,h\in G_D).
\]
Its Kummer class \(d\) is specified by \(s^3=d\in D^\times\), \(g(s)/s=\chi(g)\). Such an \(s\ne0\) exists by Hilbert 90, and changing \(s\) multiplies \(d\) by a cube of \(D\). In particular this is a prescription from the original line permutation, without a choice of an unrelated cubic field. One explicit form requiring only that finite Galois action is this. In the compositum of \(D(\zeta)\) with the color field take its finite Galois group \(G\) over \(D\). Take any \(\beta\) for which \(s=\sum_{g\in G}\chi(g)^{-1}g(\beta)\ne0\). Independence of distinct field automorphisms guarantees such a \(\beta\), and applying \(h\) to this sum gives \(\chi(h)s\). Translation of all labels changes \(\chi\) by a \(\mu_3\)-coboundary, leaving its cubic class; reversal interchanges the two classes. A nontrivial color rotation occurs also over \(DM_0\): the full color field has degree six and its intersection with the elementary abelian \(2\)-extension \(DM_0\) is \(K\) if \(K\ne M_0\), and is \(K\) also for \(D=\mathbf Q,\ K=M_0\). Its rotation over this intersection has order three. Thus \(d\ne1\) even modulo cubes of \(DM_0\).

## The actual slice contains an infinite-order point

Let \(R_U\in C(\overline{\mathbf Q})\) be the original quotient mark for \(E/U\), on the common curve of exponent \(-1\) by the [degree-p eta normalization](../notes/2026-12-08-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md). These points satisfy \(g R_U=R_{gU}\). The unsigned correspondence for \(p=5\bmod6\) in [the divided neighbor theorem](./R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md) gives \(\sum_U R_U=O\). Put \(S_j=\sum_{j(U)=j}R_U\) in the group of \(C\). The mark for the chosen color belongs to \(C(H)\).

The incoming three-isogeny for \(C=B_b\) is \(\pi:B_{-27b}\to B_b\). Let \(i\) range over the three nonzero points of the original \(E[2]\). The [marked three-isogeny theorem](./R2119-the-marked-three-isogeny-and-the-virtual-unit-of-the-actual-neighbor.md), §§1–2, supplies the actual preimage \(P_U(i)\) of \(R_U\). The original three preimages \(P(i)\) of \(R=(c_4,c_6)\) lie on \(B_{46656\Delta}\); after transporting \(i\) on the odd isogeny \(E\to E/U\) and scaling the coordinates by \(a_U^{-2},a_U^{-3}\), where \(a_U^6=\Delta_U\Delta\), the points \(P_U(i)\) lie on \(B_{46656/\Delta}\). The original and target three-element isogeny kernels have nonzero ordinates \(\pm216\sqrt{\Delta}\) and \(\pm216/\sqrt{\Delta}\). Match these to define the Galois-equivariant isomorphism \(I\) of kernels. By the same theorem there is a sign \(\eta\in\{\pm1\}\), independent of \(U\) and of the pair of labels, such that
\[
       P_U(i')-P_U(i)=\eta I(P(i')-P(i)).
\]
It follows by transport of the ordering and geometric connectedness of \(X_0(p)\); it does not permit a new sign chosen at each individual line.

For a fixed color \(j\) write \(Q_j(i)=\sum_{j(U)=j}P_U(i)\). Its image is \(S_j\); over the stabilizer field of that color the cocycle for this preimage is
\[
        gQ_j(i)-Q_j(i)=m\eta I(P(gi)-P(i)).
\]
The integer \(m\) is prime to three by (1). Thus the three \(Q_j(i)\) are pairwise distinct, give the complete fiber of \(\pi\) above \(S_j\), and the Galois action on it is precisely the action on the three original two-labels. In particular its class is exactly \(m\eta I_*\kappa_\pi(R)|_{H}\) for the selected color. There is no claim that a nonzero rational Kummer class stays nonzero after arbitrary cubic base change.

No rational two-isogeny of \(E\) is possible at this original exceptional prime, by Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Theorem 1.1, as in the marked three-isogeny source. Hence the original two-label cubic is irreducible over \(\mathbf Q\). A root in the selected \(H\) would force \(H\) to equal that cubic root field, and their normal closures to coincide. If \(\delta=1\) its root field is cyclic cubic, and cannot equal the non-Galois cubic \(H\). Otherwise its normal closure is \(S_3\) with unique quadratic field \(\mathbf Q(\sqrt\delta)\); hence equality is impossible when \(\delta\ne k\). There is also the following local sufficient condition even when \(\delta=k\). Suppose that a quadratic twist of \(E\) has good reduction at \(p\); the original local theorem forces it to be supersingular. Its projective inertia on \(E[p]\) over \(\mathbf Q_p\) has the cyclic niveau-two image of order \(p+1\), by [Serre, *Propriétés galoisiennes des points d’ordre fini des courbes elliptiques*, Proposition 12(b)](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=18) for good supersingular reduction over an unramified base. In particular the cubic rotation action is ramified at \(p\). The quadratic twist leaves the projective action and the original \(E[2]\) unchanged, whereas good reduction makes \(E[2]\) unramified at \(p>3\). Thus the two normal closures cannot coincide. This applies in particular to each actual [five-field simultaneous comparison](./R2119-the-original-dyadic-three-line-and-a-complete-single-prime-class-test.md) satisfying (1), with \(k=\delta=-d_K^{\rm abs}\) for \(d_K^{\rm abs}\in\{11,19,43,67,163\}\), where there is such a good twist. Here (2) is over the fixed real field \(\mathbf Q(\sqrt{3d_K^{\rm abs}})\) for the chosen comparison, and the true three-color action is transitive. This proves that the displayed Kummer class is nonzero over \(H\).

To exclude rational torsion on the same fiber, the nonzero three-torsion of \(B_b\) has abscissa zero or \(x^3=-4b\), by the three-division polynomial \(3x(x^3+4b)\). The first case requires \(\sqrt b\in H\), the second requires \(\sqrt{-3b}\in H\) since its ordinate squares to \(-3b\). Here \([b]=[-3\Delta]\) and \([-3b]=[\Delta]\) rationally. In case 1 the exclusions \(\delta\ne-3,1\) and the absence of a quadratic subfield in \(H\) rule out both. Therefore \(C(H)\) has no three-primary torsion. Its remaining torsion lies in the incoming isogeny image, because multiplication by three factors through that isogeny and is invertible on finite groups coprime to three. The selected \(S_j\) is consequently of infinite order in case 1. Cases 2 and 3 are proved below with the same conclusion. All colors are conjugate, so each \(S_j\) is of infinite order. Their sum is zero; the invariant line in the three-letter permutation module maps to zero, and the complementary standard representation is irreducible over \(\mathbf Q\). Since the image is nonzero, it realizes that standard representation on the Mordell group modulo torsion. In particular the selected \(S_j\) is independent of the rational Mordell group there.

## The two squareclasses with possible three-primary torsion

We first record a fixed rank calculation for \(B_4:y^2=x^3+4\). Its incoming isogeny image quotient under the map \(y-2\) has dimension at most one in \(\mathbf Q^\times/\mathbf Q^{\times3}\): away from two the two factors \(y-2,y+2\) differ by a unit at an integral point, and at a nonintegral point both valuations are multiples of three. The kernel conventions at \(O,(0,\pm2)\) give the same support. On \(B_{-108}\), its rational three-isogenous companion, the corresponding classes \(y-6\sqrt{-3}\) lie in \(M_0^\times/M_0^{\times3}\). At two and three the norm being \(x^3\) makes all valuations multiples of three, since each has a unique place of residue degree one or two. All other valuations are multiples of three by the split-unit or unique-prime calculation. The Eisenstein integers have class number one, so only their units modulo cubes remain, represented by \(1,\zeta,\zeta^2\). They are distinguished by their residues in \(\mathbf F_4^\times\) at two. At an integral dyadic point of \(B_{-108}\), even \(x=2X\) would give an even \(y=2Y\) and \(Y^2=2X^3-27\), impossible since the right side is \(5,7\) or \(3\bmod8\). Thus \(x\) and \(y\) are odd and \(y-6\sqrt{-3}\) reduces to one. For negative valuation of \(x\), the ratio of \(y-6\sqrt{-3}\) to the cube \((y/x)^3=y(1-108/x^3)\) again reduces to one. Consequently the dual image quotient is zero. By the two composite isogenies factoring \([3]\), \(\#B_4(\mathbf Q)/3B_4(\mathbf Q)\le3\); its rational point \((0,2)\) has order three and forces rank zero. The original \(R\) has infinite order whenever an original \(p>37\) is exceptional, by [the original mark theorem](../notes/2026-12-08-the-quadratic-characters-of-all-the-neighbor-sums-on-one-original-mordell-curve.md).

In case 2, \(\sqrt b\notin H\). A nonkernel three-torsion point would require a root \(x^3=6912/\Delta\). If this root is not rational it generates a pure non-Galois cubic field with normal closure's quadratic field \(M_0\), which cannot equal \(H\) since \(K\ne M_0\). A rational root with \(\delta=1\) gives \(\Delta=4w^6\) rationally: the squareclass is one and the cube class is that of \(4\). Then the original \(B_{-1728\Delta}\) is a sixth scaling of \(B_{-6912}\), rationally three-isogenous to \(B_4\) because \((-27)(-6912)=4\cdot6^6\). Its point \(R\) cannot have infinite order. Thus \(C(H)\) again has no three-primary torsion.

In case 3 the map \(\mathbf Q^\times/\mathbf Q^{\times3}\to H^\times/H^{\times3}\) is injective: a noncube becoming a cube in \(H\) would produce exactly the impossible pure cubic field just described. The field \(H\) also does not contain \(\zeta_3\). The target has \(b=(24/u)^2\) and \(T=(0,-24/u)\) is rational of order three. The incoming three-isogeny is detected by the numerator \(y-\sqrt b\) in cube classes, with the usual values at abscissa zero; see the marked three-isogeny source, §1. In the original curve the corresponding radical is \(72u\). The computation there in §6 yields
\[
 [144u]=[t(t+1)],\qquad
     \kappa_\pi(R)=[t^2(t+1)],\qquad J=-6912t(t+1)
                     \quad\text{in the indicated cube classes and identity}.
\]
The abscissa-zero convention on the **negative-exponent** target instead gives \(\kappa_\pi(T)=[-48/u]=[4/(t(t+1))]\), since \(48\cdot144=4\cdot12^3\) and \(-1\) is a cube. Both kernel groups identify with \(\mu_3\); the isomorphism used in the slice may invert classes but does not change their generated lines. The class of \(T\) is nonzero even in \(H\), because if \(48/u\) were a rational cube then \(u=48w^3\), and \(B_{-1728\Delta}\) would be a rational sixth scaling of \(B_4\) (use \(1728\cdot3\cdot48^2=4\cdot12^6\)). This again contradicts \(R\) of infinite order. In particular \(T\) is not a rational triple over \(H\). Since \(H\) contains no third roots of unity, the Weil pairing forbids full rational three-torsion. Thus all three-primary torsion over \(H\) is generated by \(T\). The class of \(R\) is nonzero by the absence of an original two-label in \(H\). Its two possible nontrivial coincidences with the class of \(T\) are tested by their ratio and product: respectively they are trivial just when \((t+1)/2\) is a cube or \(4t\) is a cube. This is exactly the excluded pair of twice-cube conditions in case 3. Therefore the nonzero slice cocycle survives all torsion and \(S_j\) is of infinite order. If a denominator prime of \(J\) has order prime to three, its residue characteristic is at least five under an actual exception, and the two equal valuations of \(t,t+1\) there are half the negative pole order. Neither rational can then be twice a cube.

## The Fourier marks and their equations

Use the CM automorphism \([\zeta]:(x,y)\mapsto(\zeta x,y)\) of \(C\). Define actual points by the elliptic group law,
\[
                 P_\pm=\sum_{j=0}^2[\zeta^{\pm j}]S_j .
\]
For \(g\in G_D\), (3) gives \(gP_\pm=[\chi(g)^{\mp1}]P_\pm\). The induced \(D\)-rational points on (2) have coordinates
\[
 (s^{-2}x(P_+),s^{-3}y(P_+))\ \text{on }B_{b/d^2},\qquad
 (s^{2}x(P_-),s^{3}y(P_-))\ \text{on }B_{bd^2}.
\]
Use the identity point for these maps if the corresponding mark is the identity. The signs of the exponents follow because \(\chi^{-2}=\chi\) and \(\chi^2=\chi^{-1}\). These coordinate changes are isomorphisms over the finite splitting field.

Since \(S_0+S_1+S_2=0\), the inverse Fourier identities are
\[
              [3]S_j=[\zeta^{-j}]P_+ +[\zeta^j]P_-\qquad(j=0,1,2).
\]
Both \(P_\pm\) cannot be torsion. When \(K\ne M_0\) there is \(g\) with \(e_K(g)e_3(g)=-1\). Its action interchanges \(P_+,P_-\) up to a power of \([\zeta]\) by the same permutation formula. Thus both have infinite order. When \(K=M_0\) this exchange need not exist; only the conclusion with at least one is asserted.

The two twists (2) become \(C\) over \(DM_0(s)\). A nontrivial element of \(\operatorname{Gal}(DM_0(s)/DM_0)=C_3\) acts on the two twist identifications by opposite cubic characters. Every geometric endomorphism of \(C\) is defined over \(DM_0\), since the endomorphism ring for \(j=0\) in characteristic zero is \(\mathbf Z[\zeta]\). Hence an isogeny between the twists over \(DM_0\) would give a nonzero endomorphism of \(C\) on which these two different characters agree. This is impossible in the integral domain \(\mathbf Z[\zeta]\).

The earlier [R2119 two rational Mordell twists](../results/R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md) use the cubic cusp or principal constituent of the modular elliptic curves with parameters in its table, giving **rational** curves \(A_{s_0J^e}^{(\delta_0)}\). Its two rank conclusions when applicable are forced by the denominator bound (or a deep pole). Here the input points lie on one original degree-\(p\) neighbor family and their nonvanishing is detected by the three original two-labels on an index-one or index-three slice before applying the cubic weights. The curves (2) are over \(D\), with cubic classes prescribed by the actual color action; the argument applies at a single first-layer prime even for integral \(J\). There is no assertion that they add two pairwise new isogeny classes over every common base field to the two already in R2119.

## Arithmetic and descent audit

For the fixed rank calculation, the two curves used are exactly \(B_4\) and \(B_{-108}\), exchanged by the three-isogeny. The argument bounds the product of the two rational Kummer-image sizes by three, while \(B_4\) has a rational subgroup of order three. The exact index identity (equivalently [Cohen–Pazuki, Proposition 2.2](https://arxiv.org/pdf/0903.4963), with square parameter) therefore gives rank zero. In the case \(\delta=1\), the negative exponent of the receiving curve gives \(\Delta\in4\mathbf Q^{\times6}\); the constant is \(4\), rather than the constant arising for the original positive-exponent curve. The explicit isogeny and sixth scaling in the proof handle precisely that inverse-discriminant case.

In the case \(\delta=-3\), the two vectors of exponents in cube classes, for generators \(t,t+1,2\), are
\[
 \kappa(R)=(2,1,0),\qquad
 \kappa(T)=(-1,-1,2)\quad\text{in }(\mathbf Z/3)^3.
\]
Their difference is \((0,2,1)=2(0,1,-1)\) and their sum is \((1,0,2)\). Thus the exceptional alternatives are exactly \((t+1)/2\in\mathbf Q^{\times3}\) or \(4t\in\mathbf Q^{\times3}\), equivalently the two twice-cube conditions in the theorem. The absence of a pure cubic subfield with quadratic closure \(M_0\) proves that the calculation is still valid in the selected color field. It does not assume injectivity after an arbitrary degree-three extension.

The local input at a good quadratic twist uses good supersingular reduction over \(\mathbf Q_p\), whose base is unramified. The tame inertia characters have level two, so their quotient has order \(p+1\). This is the exact setting of Serre, Proposition 12(b); see also the use of Proposition 12 under the same unramified good-reduction hypotheses in [Freitas–Siksek, Proposition 2.1](https://www.numdam.org/item/10.5802/jtnb.894.pdf). A quadratic twist preserves the projective representation and \(E[2]\). Consequently the color field is ramified at \(p\), while the two-label field is unramified there. This is sufficient even when their quadratic signs agree.

Finally the nonisogeny assertion is over \(DM_0\), with the two opposite cubic descent characters kept fixed. The isogeny obstruction is the nonzero difference of those characters acting on \(\mathbf Z[\zeta_3]\). The two equations become the same CM curve over the displayed cubic extension; their distinct descent characters over \(DM_0\) are what the theorem measures. No upper bound for their ranks and no absolute bound for the original prime is inferred merely from their positive ranks.


## The actual image and the nontrivial color class

For the present input, [Furiò–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780#page=3) says that a non-CM rational elliptic curve at a prime \(p>37\) has either full general linear image or the full normalizer of a nonsplit Cartan. The exceptional input selects the latter. The rotation quotient on the three colors is therefore surjective. Its field is always an \(S_3\) extension, the selected real field is always cubic, and the true cubic class stays nonzero over \(DM_0\). The former conditional alternatives for an intransitive color action or a trivial cubic class do not occur for this task.

This is a strengthening of the same marked construction. The proof does not recount its already established nonvanishing or its rank calculation as additional conclusions. Positive ranks of the two twists alone supply no upper bound for \(p\); an exclusion still needs a constraint on these particular curves and points that is incompatible with the original input.
