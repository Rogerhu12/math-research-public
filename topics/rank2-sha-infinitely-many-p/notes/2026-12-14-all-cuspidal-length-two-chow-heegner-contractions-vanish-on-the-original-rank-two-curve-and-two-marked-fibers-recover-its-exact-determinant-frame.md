# All cuspidal length-two Chow--Heegner contractions vanish on the original rank-two curve and two marked fibers recover its exact determinant frame

Let $E/\mathbf Q$ be a modular elliptic curve with $L(E,1)=L'(E,1)=0$. This includes the original curve $y^2=x^3+225$. Let $X=X_0(M)$, with $M$ any multiple of the conductor, let $o$ be a rational cusp, and let $\phi_*:J_0(M)\to E$ be any rational modular quotient map, including any rational linear combination of old degeneracy projections after clearing denominators. For a rational algebraic correspondence $Z$ on $X\times X$, let $P_Z(o)$ be the Darmon--Rotger--Sols point given by its length-two Hodge contraction with basepoint $o$. Then
$$
                            \phi_*P_Z(o)=0\quad\text{in } E(\mathbf Q)\otimes\mathbf Q.                \tag{1}
$$
This covers all $\mathbf Q$-defined divisor correspondences, using the full rational old endomorphism algebra at $M$. No separate sign test for an auxiliary eigenform or restriction to squarefree level is required.

There is a different outcome when the basepoints are genuinely marked. Use a nonconstant modular morphism $\phi:X\to E$ with $\phi(o)=O$, write $d=\deg\phi$, $g=g(X)$, and suppose $g>1$. Let $\Delta_X$ be the diagonal in $X^2$. For every $P\in E(\mathbf Q)$, one has the integral identity
$$
 \sum_{b\in\phi^{-1}(P)(\overline{\mathbf Q})}
     e_b\,\phi_*\big(P_{\Delta_X}(b)-P_{\Delta_X}(o)\big)
                         =d(2g-2)P \quad\text{in }E(\mathbf Q),                         \tag{2}
$$
where $e_b$ denotes the multiplicity in the fiber. Each point in the difference is the actual point of the diagonal correspondence at its indicated basepoint. Formula (2) does not require a rational section of $\phi$. Applied to the original pair of independent rational points, it gives a fixed characteristic-zero length-two frame for **both** columns of the identity-Frobenius determinant. The normalization is one explicit integer. It is independent of either auxiliary or study prime.

## Algebraic form of the length-two point

If $i_\Delta:X\to X^2$ is the diagonal and $i_{1,b},i_{2,b}$ are the horizontal and vertical embeddings through $b$, put
$$
 D_Z(b)=i_\Delta^*Z-i_{1,b}^*Z-i_{2,b}^*Z,\qquad
 d_Z=\deg D_Z(b).
$$
The degree is independent of $b$. In additive divisor-class notation one has
$$
                         P_Z(b)=[D_Z(b)-d_Z b].
$$
The equality with the Hodge-theoretic point and its expression by genuine iterated integrals follow from [Darmon, Rotger and Sols, Theorem 1, Lemma 2.1 and Theorem 2.5](https://web.mat.upc.edu/victor.rotger/docs/DRS1.pdf). Horizontal and vertical summands in $Z$ give zero. For two basepoints the definition gives the exact difference formula
$$
        P_Z(b)-P_Z(o)=-(Z_*+{}^tZ_*+d_Z\,\mathrm{id})[b-o].             \tag{3}
$$
Indeed the two varying restrictions in the divisor formula give the correspondence and its transpose applied to $[b-o]$. This holds over any common field of definition. For the diagonal its self-intersection is the tangent bundle, so $P_{\Delta_X}(b)=(2g-2)b-K_X$ in $\operatorname{Pic}^0(X)$. On subtracting the formula at $o$, applying $\phi_*$ and summing over the whole fiber with multiplicities, one obtains (2). For integral geometric $\Delta_X$ the divisor identity does not need rational coefficients.

## Rational correspondence classes give CM and cuspidal supports

Over $\mathbf Q$, the group of rational divisor correspondences modulo pullback from the two factors, tensored with $\mathbf Q$, is $\operatorname{End}^0_{\mathbf Q}(J_0(M))$. Its newform decomposition is a product of full matrix algebras over the Hecke fields. The good Hecke operators give the center, and the finite Hecke correspondences together with degeneracy correspondences generate the full algebra. This includes the off-diagonal matrix entries between different copies of an old factor. See [Darmon, Daub, Lichtenstein and Rotger, Section 3.1, including (3.1.2)](https://www.wstein.org/papers/mcom2927-chow-heegner.pdf).

These correspondences and their compositions are finite rational combinations of modular correspondences given analytically by double cosets: composing two finite Hecke correspondences counts their composite isogenies, with the multiplicities in the finite double-coset product. The pull-push correspondences between degeneracy maps have this same description at the level dividing $M$. Thus it suffices to use these geometric representatives in the divisor formula. Each takes a cusp to cusps in both directions. For a component different from the diagonal, a noncuspidal point in its intersection with the diagonal has a lift $z$ in the upper half-plane fixed by a nonscalar matrix in $\mathrm{GL}_2^+(\mathbf Q)$. In fact the equality of the two images allows one to multiply a double-coset representative by an element of the modular group. If the resulting matrix were scalar, its component would be diagonal. A nonscalar rational matrix fixing $z$ makes $z$ imaginary quadratic. Multiplicities at the intersection do not change this support.

For a diagonal component use the canonical class $-K_X$ by self-intersection. The map $j:X_0(M)\to X(1)$ is ramified only above $j=0,1728,\infty$. Riemann--Hurwitz expresses $K_X$ as a rational divisor class supported over these three values, hence on CM points and cusps. We have shown that $P_Z(o)$ is represented over $\mathbf Q$ by a rational degree-zero combination of cusps and full Galois orbits of CM points. The argument does not restrict the CM discriminant, its common divisors with $M$, or the relative orders of the two isogenous elliptic curves at such a point.

## The trace of any of these CM orbits on the original curve

Let $x$ be any CM point on $X$, with CM field $D$. Its orbit over $D$ is a finite torus orbit by Shimura reciprocity. With total Haar mass one, its trivial-character torus average is the orbit sum of $\phi_*[x-o]$ divided by the orbit size. The Haar convention in the height formula rescales that average by a nonzero factor. More precisely, passing from normalized Hodge base divisor to $o$ does not change its image modulo torsion: the Hodge bundle is a rational multiple of a cuspidal divisor by the discriminant modular form, and degree-zero cuspidal divisors are torsion. The central finite ideles of $\mathbf Q$ act trivially on the modular curve at this level, since they are rational scalars times central level units. A finite-adelic translate giving a different CM point simply changes the local test vectors.

If a finite local toric functional at trivial character is absent, the vector-valued period map vanishes: composing with any linear functional on its image would otherwise give a nonzero toric functional. The local criterion is Tunnell--Saito. When all the local conditions hold, the general Gross--Zagier formula of Yuan, S. Zhang and W. Zhang applies to arbitrary test vectors. Its height factor contains
$$
              L'(E/D,1)
             =\left.\frac{d}{ds}\big(L(E,s)L(E^{\chi_D},s)\big)\right|_{s=1}=0.
$$
Use the principal polarization and the positive definite Néron--Tate height modulo torsion: every such trivial-character period is zero in $E(D)\otimes\mathbf Q$. The height identity is bilinear for all vectors, by linearity from its pure-tensor statement. This is the general period formula, so no newvector hypothesis on the given embedding of orders is needed. Its period integral, local epsilon condition and general form can be found in [Tian, Yuan and S. Zhang, Appendix A, Theorems A.1 and A.8](https://web.math.princeton.edu/~shouwu/publications/cn.pdf) and [Yuan, S. Zhang and W. Zhang](https://doi.org/10.23943/princeton/9780691155913.001.0001). A rational Galois orbit is a union of at most two such orbits over $D$. This proves (1). For related applications with Heegner divisors and restrictions on the levels see [Dogra and Le Fourn, Section 4](https://doi.org/10.1007/s00208-020-02112-3).

There is an elementary check at the original new level for the Fricke-invariant correspondences. Their cusp-based classes are invariant modulo torsion under the simultaneous Fricke action by Manin--Drinfeld and (3), while on the original elliptic quotient Fricke acts by the negative of its positive global root number. Their image therefore vanishes rationally. The CM-orbit proof also handles correspondences for which this elementary check does not apply.

## What the marked frame measures

In the setting of (2) let $m=d(2g-2)$. The two marked point constructions produce $mP_1,mP_2$ on the same elliptic curve. If Frobenius is the identity on $E[n]$, taking divisions and the Weil pairing of their translations gives $m^2$ times the Weil logarithm for $P_1,P_2$, and its square gives $m^4$ times the original squared determinant. Thus the two genuine length-two constructions give precisely the geometric side, with the scale $m^4$ removable outside its fixed finite prime support. The [semiabelian formula](2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md) compares the actual even modular-symbol moment to this squared determinant by $c_p$. At [the explicit prime eighty-nine](2026-12-14-positive-density-unit-second-modular-symbols-at-eighty-nine-on-the-actual-identity-frobenius-branch-of-arbitrarily-high-depth.md) the actual moment has unit readings.

Formula (1) concerns algebraic Hodge contractions defined over $\mathbf Q$. The statement does not set uncontracted higher-cycle realizations, nontrivial moving torus characters, or arbitrary iterated periods equal to zero. Formula (2) uses noncuspidal data deliberately and explains exactly where their rational point directions enter. Comparing this rational normalization to the coefficient of the actual tame modular symbol still requires an arithmetic relation beyond the existence of the two length-two frames.
