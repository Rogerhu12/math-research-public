# Equality of all p-division fields in a plane of actual points and an all-height equivalence

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM, $p>37$ an actual nonsplit-normalizer exceptional prime, $K$ its imaginary quadratic field and $\mathcal C=\mathbf F_{p^2}$ the marked Cartan algebra. Choose **any** $a\in\mathcal C\setminus\mathbf F_p$ with norm $-1$. There exist a separable polynomial $f\in K[T]$ of degree six, a finite place $v$ of $K$ and a nonempty open ball $\mathcal U\subset K_v$ with the following property.

For **each** $t\in K$ in that ball, write $B=E^{f(t)}$ over $K$ and $T_B=K(B[p])$. There are $P,Q\in B(K)$ independent modulo $p$ with
$$
        \kappa(Q)=a\,\kappa(P)\quad\text{in }H^1(K,B[p]).
$$
Here $a$ acts on the twist over $K$ since the twist adds a scalar character. For every $(i,j)\in\mathbf Z^2$ nonzero modulo $p$ one has
$$
      T_B\big(p^{-1}(iP+jQ)\big)=T_B(p^{-1}P,p^{-1}Q),\qquad
          [T_B(p^{-1}P,p^{-1}Q):T_B]=p^2.                         \tag{1}
$$
Adjoining one preimage or all preimages is equivalent over the torsion field. The equality and degree also hold after passing to $L=K(\sqrt{f(t)})$ and using the original $E$ over $L$, with base $L(E[p])$. There is no restriction on the height or denominator of $j(E)$.

In the reverse direction, if the original residual image is full then the joint degree is $p^4$ for **every** quadratic field $K$, every quadratic twist over it and every two points independent modulo $p$. Consequently Serre uniformity is equivalent to a uniform strict inequality
$$
                 [T_B(p^{-1}P,p^{-1}Q):T_B]>p^2                  \tag{2}
$$
for large $p$ in these quantifiers, even restricting to imaginary quadratic $K$ and pairs for which all nonzero combinations individually have degree $p^2$. The weaker requirement that the joint degree exceed the individual degrees in that restricted family gives the same criterion.

## 1. A genus-two cover with a prescribed graph

Write $H=\{(x,ax):x\in E[p]\}$ and let
$$
                      \pi:E_K^2\longrightarrow A=E_K^2/H .
$$
By the [single-surface construction](R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md), $H$ is defined over $K$, and $p$ times the product polarization descends to a principal polarization on $A$. Every elliptic subvariety has restriction degree at least $p$, so the polarization is geometrically indecomposable. By genus-two Torelli descent it is the polarized Jacobian of a smooth genus-two curve $C/K$. In genus two the hyperelliptic involution gives the sign on the Jacobian, so no extra descent character is necessary. The canonical pencil realizes $C$ as a double cover of $\mathbf P^1_K$ with six geometric branch points. Choose infinity away from them, giving an equation $y^2=f(t)$ as in the theorem. Denote the involution by $\iota$.

The morphism
$$
             D:C\longrightarrow A,\qquad R\longmapsto[R-\iota R]
$$
is defined over $K$ and changes sign under $\iota$. Set $Y=C\times_{D,A,\pi}E^2$. This is a geometrically connected étale cover of degree $p^2$ with translations by $H$. Indeed geometrically $D$ is twice an Abel map up to translation. On integral homology over $\mathbf C$ the Abel map induces an isomorphism, while the isogeny corresponds to a sublattice with quotient $H$ of exponent $p$. Multiplication by two still surjects onto that quotient, proving connectedness of the pullback. In particular $Y$ has genus $1+p^2$.

## 2. One open local condition for all specializations

Choose a finite place $v$ of $K$ of arbitrarily large residue size splitting completely in $K(E[p])$, away from $2p$ and the bad places of the fixed curves, cover, torsion identifications and maps. This is possible by Chebotarev and spreading out the smooth geometrically connected curves and étale cover. Over the residue field all deck translations are rational. Fix a nonzero element $h$ of $H$. There is a point $\bar R$ of the reduced $C$ rational over this residue field, away from branch points and infinity, with Frobenius on its $Y$-fibre acting by translation by $h$. Indeed twist the reduced $Y$ by the constant translation cocycle so its rational points correspond to $\mathrm{Frob}(y)=y+h$. By the Weil bound their number is at least $N v+1-2(1+p^2)\sqrt{N v}$, exceeding the at most $8p^2$ points over the excluded locus for sufficiently large $v$. Either Frobenius convention gives a nonzero translation.

Take a ball of parameters reducing to the coordinate of $\bar R$. Each has a lift to $C(K_v)$ reducing to $\bar R$ by the simple root in the $y$-coordinate. We may and do take an integral residue ball. The fibre of $Y$ at that lift has nonzero unramified translation class in $H^1(K_v,H)$ by finite étale reduction. In particular $f(t)$ is a nonzero local square throughout, and this class stays nonzero over the local torsion field, which is just $K_v$.

## 3. Two points and one extension

Let $\pi^\dagger:A\to E_K^2$ be the polarized adjoint, so $\pi^\dagger\pi=[p]$. For $t$ as above choose $R$ over $t$ with the local choice just made. With $\eta$ the character of $L/K$, the point $D(R)$ transforms by $\eta$, hence is a $K$-point of the twist $A^\eta$. Its image by the twisted $\pi^\dagger$ gives the desired pair $(P,Q)$ on $B$. Choose a preimage under the twisted $\pi$. Its boundary cocycle takes values in the twisted graph, so it is of the form $(z,az)$. The preimage is also a $p$-division pair for $(P,Q)$, giving the stated Kummer identity.

Restriction to $G_{T_B}$ makes these cocycles homomorphisms. The image of $z$ is nonzero by §2: the local character is trivial and the local torsion is rational. This image is stable under the torsion action and must be all of $B[p]$. Indeed over $K$ the untwisted projective orbit of any line has size at least $(p+1)/2$ by [prime-level transitivity](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md) and the index-two restriction. Twisting changes no lines. For each indicated pair $(i,j)$ the element $i+ja$ is invertible. Thus the kernels of all the nonzero linear combinations on $G_{T_B}$ coincide with the joint kernel and the images have order $p^2$. This proves (1), including independence modulo $p$. Passing to $LT_B=L(E[p])$ costs degree at most two and preserves the degree and kernel equalities. This also proves independence over $L$.

## 4. The full-image comparison

Suppose now the mod-$p$ image over $\mathbf Q$ is full. The image on $B[p]$ over $K$ contains $\mathrm{SL}_2(\mathbf F_p)$: even after passing to the field trivializing the twist, of degree at most four over $\mathbf Q$, each elementary unipotent group meets the resulting subgroup in index at most four, hence is contained in it. In particular $-I$ belongs to the image, so the first cohomology of that finite group on $B[p]$ vanishes by the central scalar argument. By inflation-restriction the Kummer classes of independent points remain independent on $G_{T_B}$.

Their joint image is a submodule of $B[p]^2$ for the diagonal action. The two elementary unipotent directions generate the full matrix algebra by taking differences from the identity and products. Every proper submodule is consequently killed by a nonzero scalar linear combination of the two projections, as is seen by applying the matrix units. This contradicts independence. The joint degree is therefore $p^4$. The known nonsplit-normalizer reduction for large exceptional primes and §§1–3 prove the equivalence.

A lower bound for a single point, even applied to every nonzero combination, is compatible with (1). It remains to exclude the joint phenomenon uniformly.
