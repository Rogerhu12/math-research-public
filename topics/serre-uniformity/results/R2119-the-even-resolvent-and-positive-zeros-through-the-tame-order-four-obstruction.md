# The even resolvent and positive zeros through the tame order-four obstruction

**Proved.** Let $p$ be a sufficiently large actual exceptional prime of a non-CM $E/\mathbf Q$, let $J=j(E)$ not be a rational cube, and let its nonsplit rotation field $K$ differ from $M=\mathbf Q(\sqrt{-3})$. Assume inertia at 3 has order four on $E[p]$ and is tame on $E[3]$. These hypotheses include the entire negative situation (2) of [the cubic projector theorem](R2119-forcing-any-wild-cubic-weight-simultaneously-from-one-original-pole.md) with $K\ne M$. They do **not** require a pole.

Let $\alpha$ be an even character of conductor $p$ and order greater than two. Fix a square root $\beta$ of $\alpha$ modulo $p$. Take the non-CM weight-two newforms $f$ of level $9p$, character $\alpha$, **supercuspidal at 3**. There are $(p+1)/6+O(1)$ such forms. On the true projective rotation group of order $p+1$ write $\lambda$ for a character, pulled back to $G_K$, and put
$$
        U_\lambda=\operatorname{Ind}_K^{\mathbf Q}\lambda,\quad
        T=\operatorname{Ind}_M^{\mathbf Q}\psi,\quad
        g=f\otimes\beta^{-1},
$$
where $T$ is the two-dimensional standard representation of the actual splitting field of $X^3-J$, and $\psi$ either nontrivial cubic character from that field over $M$.

For **each** such $f$ some $\lambda$ satisfies
$$
                  \operatorname{ord}_{s=1}L(g\otimes U_\lambda
                                                \otimes T,s)\ge2. \tag{1}
$$
All finite signs and the global sign of this tensor are positive for **every** label. If $\lambda^2\ne1$ the Artin tensor is irreducible. If $\lambda^2=1$ it splits into two pieces and **both** individual convolutions have positive global sign. Thus (1) never comes merely from two negative signs.

With a pole there is a common set of at least
$\lceil(\sqrt{8p+9}-1)/2\rceil-2$ characters with $\lambda^2\ne1$ satisfying (1) for **all** the indicated forms. This counts characters, not inverse pairs. With $K=M$ the separate [spin recombination theorem](R2119-recombining-the-true-dihedral-inductions-in-the-eisenstein-noncube-case.md) already supplies positive zeros at level $3p$.

## 1. The family and its true three-label

As in [the two odd central types theorem, §§1–2](R2119-two-odd-central-types-and-a-positive-triple-product-zero-for-every-individual-form.md), the dimensions at $p,3p,9p$ are respectively $(p+1)/12,(p+1)/3,p+1$ up to absolute bounded errors. The conductor at $p$ is exactly one with distinct inertia characters, hence the local type there is principal. The old multiplicities give new dimensions $(p+1)/12,(p+1)/6,5(p+1)/12$ at the three levels. At 3 with conductor two and unramified determinant the nonsupercuspidal types are exactly the quadratic twists by $\eta=\chi_{-3}$ of exponent-zero principal series or exponent-one unramified twists of Steinberg. Indeed two conductor-one inducing characters must both equal $\eta$ on units, and a ramified twist of Steinberg of exponent two uses the same unit character. Conversely these twists have exact exponent two. Removing those two smaller new families leaves $(p+1)/6+O(1)$. We use the standard local conductor formulas (R. Schmidt, [*Some remarks on local newforms for GL(2)*, 2002, §1](https://math.ou.edu/~rschmidt/papers/gl2.pdf)).

CM accounts for $O(1)$ forms. The inducing quadratic field cannot ramify at $p$, since a reducible local induction there would have inertia ratio of order at most two. The discriminant therefore leaves only $M$. The CM conductor formula requires exponent one at the ramified prime over three and a single degree-one prime over $p$. At three the residue character is unique; at the selected prime over $p$ it is prescribed by restriction to the rational units. The infinity type has two choices and the class number is one, giving the bound.

Use the full arithmetic $3p$ marking and exactly the rational maps of §2 of the two odd central types theorem: take the quotient by the vertical cyclic subgroup of order $3p$, the horizontal generator at $p$ and the summed lifts under the dual at 3. The nonzero differential at the standard cusp and the equivariant section of the differential image work unchanged. The center now acts by $\alpha$ at $p$ and trivially at 3. As there, a unipotent invariant at 3 would give, after a determinant twist, an exponent at most one, impossible for a supercuspidal. With trivial center the finite type factors through $S_4$, and only the two-dimensional standard representation of its quotient $S_3$ has no invariants under a three-cycle. Indeed the one-dimensional types are trivial there, the two three-dimensional types are the deleted permutation module and its sign twist with a fixed line, and the remaining two-dimensional type has both nontrivial cube roots. The pair partitions yield precisely $T$ by [the spin recombination theorem, §1](R2119-recombining-the-true-dihedral-inductions-in-the-eisenstein-noncube-case.md).

At $p$ divide the normalizer type by $\beta$ of the determinant. Its center is trivial, so the constituents are the dihedral $U_\lambda$ or individual one-dimensional constituents of $U_\lambda$ for $\lambda^2=1$. This normalization does not change the arithmetic tensor: $V(f)$ paired with the dual of the original type gives $V(g)$ paired with the normalized type, which is self-dual.

By [the unconditional original contact](R2119-an-unavoidable-elliptic-contact-on-the-original-curve-without-neighbors.md) the canonical evaluation at the original full marking has nonzero logarithm on this system. More explicitly the two translates in the common smooth residue disk are separated with valuation at least $1/3$, and the saturated marking space has a differential unit at the common point by transitivity and the degree bound. Their integral is nonzero, hence some single map has nonzero evaluation. Decompose as above and use [logarithm transport](R2119-transporting-the-actual-detected-logarithm-to-every-ordinary-place.md). For some label we get a finite global class with nonzero localization at every auxiliary embedding on
$$
                         V(g)\otimes U_\lambda\otimes T .          \tag{2}
$$
In the split case simply include the detected one-dimensional factor in the induction. The finite Kummer class and its nonzero localization persist under this direct-summand inclusion.

## 2. Two odd inductions with balanced determinants

The unmodified determinants of $U_\lambda,T$ are $\chi_K,\eta$. Their product is nontrivial. We need a different factorization, not a twist of (2).

Put $F=KM$ and realize $\operatorname{Gal}(F/\mathbf Q)$ in $\mathrm{PGL}_2$ by the classes of $\operatorname{diag}(1,-1)$ and the coordinate swap. Lift the resulting projective Galois representation to a finite linear representation $X$ by Tate's theorem (F. Calegari and B. Mazur, [*Nearly ordinary Galois deformations over arbitrary number fields*, 2009, §5.2, Theorem 5.4](https://math.uchicago.edu/~fcale/papers/ordinary.pdf#page=38), using discrete algebraic coefficients). This is irreducible since its projective image is not cyclic. Write $D=\det X$.

Over each of $K,M$ the projective image has order two, so $X$ splits there and is induced from either line. Take
$$
              X=\operatorname{Ind}_K a=\operatorname{Ind}_M b .
$$
On $G_F$ both $a$ and $b$ are the same scalar character. The conjugate/initial ratios of $a,b$ are respectively $\eta|_{G_K},\chi_K|_{G_M}$. Set
$$
          R=\operatorname{Ind}_K(\lambda a),\qquad
          S=\operatorname{Ind}_M(\psi b^{-1}).
$$
The determinant formula for induction gives $\det R=D,\ \det S=D^{-1}$: both original rotation characters are anticyclotomic with trivial transfer (at complex conjugation evaluate its square). By Mackey's formula and the scalar cancellation on $G_F$,
$$
        R\otimes S=\operatorname{Ind}_F^{\mathbf Q}(\lambda|_{G_F}\psi|_{G_F})
                       \simeq U_\lambda\otimes T,                 \tag{3}
$$
where the middle expression denotes induction of the product restricted to $G_F$. This is an isomorphism on the full Galois group, including ramified places.

Both $R,S$ are irreducible and odd. Oddness follows from induction over imaginary fields. For $S$ the conjugate/initial ratio has order six, being the product of a nontrivial cubic and the nontrivial quadratic $\chi_K|_{G_M}$. For $R$ reducibility would mean $\lambda^2=\eta|_{G_K}$, in particular $\lambda$ has order four. The unique quadratic character of the true projective rotations is the quadratic character of the norm on $C$, hence the mod-$p$ quadratic cyclotomic character restricted to $G_K$. It is ramified at $p$, since $p$ is inert in $K$; $\eta$ is unramified there. This also shows that whenever $\lambda^2\ne1$, $\lambda^2|_{G_F}$ remains nontrivial.

For such a label, $\psi|_{G_F}$ still has order three, and the four choices $\lambda^{\pm1}\psi^{\pm1}$ on $G_F$ are distinct. Indeed a possible cross-equality would identify $\lambda^2$ with $\psi^{\pm2}$ there; the nontrivial element over $K$ in $\operatorname{Gal}(F/\mathbf Q)$ fixes the former and inverts the latter, impossible. They form one orbit, proving the asserted irreducibility of (3). If $\lambda^2=1$ it extends to a quadratic or trivial character of the dihedral group by assigning either sign to a reflection. Then $U_\lambda$ is the sum of the two extensions.

## 3. Signs of the same tensor

Use unitary normalization so that $g$ has trivial central character. Off 3 it is principal at every finite place. The identity (3) and $\det R\det S=1$ give positive local triple signs at all these places by the dual-pair formula. At infinity four copies of the weight-two parameter give $+1$.

At three the parameter $A$ of $g$ is tame irreducible of conductor two and determinant one. Its exponents on $\mathbf F_9^\times$ are $2,6$ by the calculation of [the octahedral sign theorem, §2](R2119-the-unique-local-sign-obstruction-on-original-octahedral-three-types.md). Therefore $A\otimes\eta\simeq A$: the local twist adds four to the exponents, interchanging them, and leaves the determinant fixed. The two inertia lines are exchanged by Frobenius, whose square is then fixed by that determinant. Also $T|_{G_{\mathbf Q_3}}=1\oplus\eta$. In fact tame inertia on the pair partitions is cyclic and maps onto the sign group by the mod-three cyclotomic determinant, so is generated by a transposition. Its normalizer in $S_3$ has order two.

The representation $U_\lambda$ at three is a sum of characters of order at most two. To see this, take the order-four generator on $E[p]$. Its square is $-I$ and Frobenius inverts it, so its nontrivial projective involution commutes with Frobenius. If the generator is a rotation, Frobenius is outside the Cartan because it inverts an element of order four. Its projective image then has order at most two. If the generator is outside the Cartan, the centralizer of a reflection in the projective dihedral group has exponent two. This proves the claim in either case.

For either such local character $\delta$ the tensor $A\otimes\delta T$ consists of two identical copies of $A\otimes\delta$, a self-dual parameter of determinant one. Its sign is consequently positive by duality. This proves positivity at three for the full tensor. In the split case of §2 each global summand $g\otimes\delta T$ separately has sign $+1$: at finite places other than 3 the principal-series pairing gives $\det(\delta T)(-1)=\eta(-1)$ locally, which is one since $\eta$ is unramified there. At three use the preceding calculation, and at infinity there are two copies of a weight-two parameter up to sign twist, also giving $+1$.

## 4. The common-level implication and simultaneous support

Apply [the octahedral sign theorem, §4](R2119-the-unique-local-sign-obstruction-on-original-octahedral-three-types.md) with the following substitutions. The weight-two form can be taken to be $f$ itself with weight-one duals of $\beta R,S$: by (3) this gives exactly (2), since $\beta^2=\alpha$, and the Artin tensor before the $\beta$ twist is self-dual. The determinants balance, and the finite signs were checked on that same tensor. Both weight-one forms are dihedral cuspidal theta series. The projective rotation order for $S$ is six, so it admits only the imaginary inducing field $M$. For $\beta R$ only projective rotation order two could give a real inducing field. In this case choose the auxiliary Frobenius inert in that real field, multiplying the group element by complex conjugation if necessary to keep the $S$ image nonscalar; otherwise use complex conjugation. Thus the regularity and real multiplication conditions, and the choice of an ordinary embedding of $f$, are exactly as there.

The existence argument of Bertolini–Seveso–Venerucci, *Reciprocity laws for balanced diagonal classes* (2022), Theorem B and §9.1, therefore gives (1) by the four stabilizations and local duality against the nonzero localization of (2). No coprimality of conductors of the two new lifts has been assumed. Holomorphy at the center follows also by automorphic tensor transfer and Rankin–Selberg with the different infinity types. In the split case one can use the two separate cuspidal Rankin convolutions. The sign computations then give the order assertion.

Finally at a pole use [the common Fourier support theorem, §§1–3](R2119-square-root-simultaneous-angular-support-on-a-whole-principal-family.md). Its arithmetic proof uses just the quotient maps, the first coefficient and the conjugate family. The formula there is unchanged for our even $\alpha$: the three-label is held fixed, the summed lifts still contribute three and the $p$-diamond gives $\alpha$ as before. A paired block with a fixed weight now means its entire isotypic space, allowing one-dimensional summands; the evaluation argument in §1 includes them. Conjugation preserves the supercuspidal family with inverted character, so the reciprocal product again forces at least $\lceil(\sqrt{8p+9}-1)/2\rceil$ common detected weights. Dividing by $\beta$ of the norm identifies the weight torsor with the projective characters $\lambda$. Remove the two with $\lambda^2=1$. Every remaining one proves (1) for all the forms, with irreducible Artin tensor.
