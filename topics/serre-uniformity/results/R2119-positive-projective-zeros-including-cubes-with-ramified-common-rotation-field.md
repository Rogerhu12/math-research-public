# Positive projective zeros, including cubes with ramified common rotation field

**Proved.** Suppose $E/\mathbf Q$ is non-CM, $p$ is a sufficiently large actual exceptional prime, and its rotation field $K$ is different from $M=\mathbf Q(\sqrt{-3})$. Let $T$ be the standard representation on the three pair partitions of the original three-lines. It factors through the splitting field of $X^3-J$, where $J=j(E)$. For a rational cube this means $T=1\oplus\eta$, $\eta=\chi_{-3}$. Let $\lambda$ be any character of the true projective rotations of order exceeding an absolute constant. Write $U=\operatorname{Ind}_K^{\mathbf Q}\lambda$.

Assume $U$ is tame at 3, i.e. $\lambda$ kills the image of wild inertia at 3. This allows at least $(p+1)/3-O(1)$ distinct characters, counting inverses separately, since that image has order one or three. For **each** such character the following assertions hold, with no integrality assumption.

* If $J$ is not a rational cube there is a non-CM weight-two newform $f$ of exact level $9p$ and **trivial character**, supercuspidal at 3, such that
$$
               \operatorname{ord}_{s=1} L(f\otimes U\otimes T,s)\ge2 .
                                                                  \tag{1}
$$
  The Artin tensor is irreducible; all local triple signs are positive.
* If $J$ is a rational cube and $3$ ramifies in $K$, there is such an $f$ for which at least one of
$$
                 L(f\otimes U,s),\qquad L(f\otimes U\eta,s)         \tag{2}
$$
  has order at least two at $s=1$. **Both** factors have positive global sign. This includes $K=K_3$ with 3 ramified, where the principal-series argument in [the level $3p$ theorem, §4](R2119-all-individual-principal-systems-of-level-three-p-on-original-rational-cubes.md) gave two automatic negative signs.

## 1. One prescribed rotation with trivial center

Take the bound of [the full-weight theorem](R2119-all-but-boundedly-many-full-weights-and-the-entire-projective-rotation.md) enlarged to at least 36. Its projective assertion gives $f$ and nonzero localized finite classes at every auxiliary embedding in $V(f)\otimes U\otimes T$. The tame hypothesis at three is independent of the rotation order threshold: at 3 there is potentially good reduction and the special automorphism group has 3-part of order at most three. Wild inertia lies in the rotations. Killing that subgroup leaves the entire character group of a quotient of degree at least $(p+1)/3$; only an absolutely bounded number have order below the threshold.

Use the biquadratic lift of [the even resolvent theorem, §2](R2119-the-even-resolvent-and-positive-zeros-through-the-tame-order-four-obstruction.md) for $F=KM$, with $X=\operatorname{Ind}_K a=\operatorname{Ind}_M b$ and $a=b$ on $G_F$. Write $T=\operatorname{Ind}_M\psi$, taking $\psi=1$ in the cube case. Then
$$
     R=\operatorname{Ind}_K(\lambda a),\qquad
     S=\operatorname{Ind}_M(\psi b^{-1}),\qquad
     R\otimes S\simeq U\otimes T,\qquad \det R\det S=1 .
$$
Both are irreducible and odd also for $\psi=1$: the conjugate ratios are $\lambda^{-2}\eta|_{G_K}$ and $\psi^{-2}\chi_K|_{G_M}$. The first has order greater than two and the second has order six or two. In the noncube case the four characters over $F$ are distinct by §2 there. For a cube the two summands are exactly $U,U\eta$, both irreducible.

## 2. The special prime $p$

At $p$ the local parameter of $f$ in unitary normalization is $\delta\otimes\operatorname{sp}(2)$ with $\delta$ unramified of square one. The index of the actual projective inertia in the rotations is at most twelve by [R2118 (1)](R2118-full-depth-inertia-and-principal-ideals.md): its twelfth powers give the twelfth powers of the fundamental-character image. Thus both characters on inertia in $U$ have order strictly greater than three. In $T$ inertia has order at most three, since its sign is $\eta$, unramified at $p$. Consequently
$$
                     (U\otimes T)^{I_p}=0 .
$$
For a cube the same holds separately on $U$ and $U\eta$. For any of these self-dual factors $B$ the local sign of $f\otimes B$ is the square of the root number of $\delta B$ because the monodromy correction on the inertia invariants is empty. By duality this square is $\det(\delta B)(-1)$; see D. Prasad, [*Trilinear forms for representations of GL(2) and local $\epsilon$-factors*, 1990, §8, (8.1.3), (8.1.7) and the special representation case](https://www.numdam.org/item/CM_1990__75_1_1_0.pdf#page=34). It is one: $\det(U\otimes T)=1$ and $\det U=\det(U\eta)=\chi_K$ is unramified at $p$.

At every other finite prime except three, the parameter of $f$ is principal and has determinant one. The same dual-pair formula gives $\det B(-1)$ there. At infinity the factors are an even number of copies of the weight-two parameter up to sign twist, hence give $+1$.

## 3. A uniform sign at 3

Since $U$ factors through the true projective dihedral group and kills wild inertia, its inertia image at three has order at most two. Indeed the inertia on $E[p]$ is through the special automorphism group in characteristic three, of order dividing twelve. Its prime-to-three cyclic quotient has order at most four, and the order-two element in the full determinant-one inertia is the scalar $-I$ if the order is even. Passing to projective rotations or reflections kills that element. Equivalently the projective special automorphism group has order dividing six. Frobenius centralizes any inertia group of order at most two, so the local $U$ is reducible.

Write $A$ for the local unitary parameter of $f$ at 3. It has determinant one and is unchanged by **every quadratic twist**. Indeed it is tame irreducible with exponents $2,6$ on $\mathbf F_9^\times$. A quadratic twist either preserves or interchanges these exponents and does not change the determinant, which determines the square of Frobenius on both lines. This proves the assertion, including the unramified quadratic twist.

The self-dual $U$ locally consists of either a pair of inverse characters $\xi,\xi^{-1}$ or two characters of order dividing two. For the pair of inverses, $A\otimes U\otimes T$ has sign $\det(A\otimes T\otimes\xi)(-1)=+1$, since $\det(A\otimes T)=1$. In the second case we obtain two copies of $A\otimes T$ by the quadratic twists just proved, with product of signs $+1$ by self-duality and determinant one. When $T=1\oplus\eta$, the same proof omitting $T$ gives sign $+1$ separately for $A\otimes U$ and $A\otimes U\eta$.

Consequently in the cube case each individual global sign is
$$
           \prod_{r\ {\rm finite},\ r\ne3}\chi_{K,r}(-1)
                      =-\chi_{K,3}(-1),
$$
since $K$ is imaginary. This is $+1$ exactly when 3 ramifies in $K$: the ramified quadratic character is nontrivial on the residue units. If 3 does not ramify, both signs are negative. In particular we have not produced a positive-sign obstruction on the four fixed CM comparisons in [the full-six sign audit](R2119-the-actual-full-six-marking-preserves-negative-central-signs-for-four-fixed-cm-comparisons.md).

## 4. The localized class

Use the two weight-one forms of the odd induced representations $R,S$ of §1. Their determinants balance, and the full tensor is self-dual. All finite signs are positive. The projective dihedral group for $R$ has rotation order greater than two, so has only its imaginary inducing field. For $S$ the order is six or two. In the latter case use a Frobenius inert in the unique real quadratic field of its four-group, multiplying the group element by complex conjugation if necessary to keep $R$ nonscalar. Otherwise use the class of complex conjugation. This gives the ordinary embedding and both regular weight-one forms as in [the common-level argument, §4](R2119-the-unique-local-sign-obstruction-on-original-octahedral-three-types.md).

Thus Bertolini–Seveso–Venerucci, *Reciprocity laws for balanced diagonal classes* (2022), Theorem B and §9.1, applied with the four ordinary stabilizations as there, would force zero localization of every finite class if the central product were nonzero. This contradicts §1. The products are holomorphic at the center by tensor transfer and Rankin–Selberg (or two individual Rankin convolutions for a cube). Positive global signs now give (1) and the assertion on (2). Neither the form nor the vanishing factor of (2) is asserted to be the same at all $\lambda$.
