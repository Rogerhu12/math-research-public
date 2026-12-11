# The single-discriminant Gross factor and the actual auxiliary Steinberg representation

**Proved.** Let $p>37$ be an attained original prime, $p\equiv3\bmod4$. Put $k=\mathbf Q(\sqrt{-p})$. Take a canonical CM form $\pi$ for the discriminant $-p$, of weight two, conductor $p^2$, and trivial central character. Any ordinary ideal-class character twist of its inducing Hecke character is allowed. Let $A$ be any finite-image orthogonal Artin representation of $G_{\mathbf Q}$, in particular an actual scalar or two-dimensional dihedral angle from the original $p$-marking. For any auxiliary prime $d\ge5,\ d\ne p$, let $S_d$ be the augmentation representation on the actual $d+1$ geometric cyclic lines of $E[d]$. For full projective image it is the Steinberg representation of $\mathrm{PGL}_2(\mathbf F_d)$.

**Theorem.** In unitary normalization,
$$
 w(\pi\otimes A\otimes S_d)=
       w(\pi\otimes A)\left(\frac{-1}{d}\right)^{\dim A}.
 \tag{1}
$$
The conclusion holds for every actual auxiliary image and for every reduction type at $d$. In dimension two the root number is preserved. For scalar angles it changes precisely at $d\equiv3\bmod4$.

The representation $S_d$ occurs in the ordinary old space. The generic spherical representation $\pi_d$ has full first principal-congruence invariants the finite permutation representation on $\mathbf P^1(\mathbf F_d)$, namely $1\oplus S_d$ before pullback to the actual marking. This follows by restricting unramified principal induction to $\mathrm{GL}_2(\mathbf Z_d)$ and reducing the inducing Borel modulo $d$. Thus (1) uses the unramified CM parameter of the fixed single-discriminant factor at $d$.

## Proof of the local identities

The determinant of $S_d$ is the determinant square class $\epsilon_d=\chi_{d^*}$ on the actual marking, by the Weil pairing. The character is the sign of the natural projective-line permutation. Indeed a primitive split diagonal rotation acts as a $(d-1)$-cycle on the nonzero affine points and fixes the other two. The sign factors through the order-two abelianization of $\mathrm{PGL}_2(\mathbf F_d)$. The dimension of $S_d$ is the odd integer $d$.

At each finite $v\ne p$, $\pi_v=\lambda\oplus\lambda^{-1}$ for an unramified character $\lambda$. For any orthogonal $T$, local duality gives $w_v(\pi_v T)=\det T_v(-1)$. Comparing $T=A S_d$ and $T=A$ therefore yields the local ratio $\epsilon_{d,v}(-1)^{\dim A}$. This equals one away from $d$ and $(\frac{-1}{d})^{\dim A}$ at $d$. At the real place the weight-two parameter is invariant under the sign twist, and odd $d$ preserves its multiplicity modulo two.

At $p$, put $\tau=\pi_p A_p$, which is symplectic and invariant under every quadratic twist. Indeed $\pi_p$ is the induction from the unramified quadratic extension of the tame quartic character with conjugate its inverse and determinant of the induction one. The unramified quadratic is a self-twist by induction. The two ramified quadratic characters restrict on the inducing field to the square of its quartic inducing character, again giving self-twists. This property holds for every ordinary class character twist since the ramified prime of $k$ is principal.

We give the needed inertia bound at $p$ explicitly. The original curve must have potentially good reduction: a potentially multiplicative $p$-adic Tate representation fixes a line and realizes the projective cyclotomic ratio on inertia of order $p-1$. A rational projective line stabilizer meets the nonsplit Cartan trivially and its normalizer in order at most two. For potentially good reduction at $p\ge5$, the prime-to-$p$ torsion inertia over the strict unramified field is cyclic of order dividing $2,4,$ or $6$, by the automorphism groups of the good special fiber. Projectivization removes its unique possible order-two scalar element, so the auxiliary projective inertia order is $1,2,$ or $3$.

If the projective decomposition image at $p$ is abelian, the self-dual $S_d$ decomposes there as inverse pairs and quadratic or trivial characters. A pair $\eta,\eta^{-1}$ contributes $\det(\tau\eta)(-1)=1$ by duality: $\det\tau=1$ and $\dim\tau$ is even. Each remaining character leaves $\tau$ unchanged. There are an odd number of these characters with multiplicity, since $\dim S_d=d$ is odd. Thus $w_p(\tau S_d)=w_p(\tau)$. This covers every inertia of order at most two (it is central) and all order-three cases in which Frobenius centralizes inertia.

If Frobenius inverts inertia of order three, it acts on its centralizing torus by inversion, and its square is one in $\mathrm{PGL}_2(\mathbf F_d)$. The decomposition image is $S_3$. On a three-cycle $S_d$ has trace $t=1$ or $-1$, according as the torus is split or nonsplit. Indeed the projective-line fixed-point count is two or zero. The multiplicity of the standard two-dimensional representation in $S_d|_{S_3}$ is $(d-t)/3$, an even integer. Its tensor with $\tau$ is symplectic and therefore has root number of square one. Its even multiplicity removes this contribution. The odd number of one-dimensional constituents contributes $w_p(\tau)$ as before. This proves (1).

## The actual neighbor algebra and Selmer consequence

Let $D/\mathbf Q$ be the actual projective $d$-marking field and let $F_{\rm lines}$ be the finite étale algebra of cyclic order-$d$ subgroups. For a full marking it is the degree-$d+1$ fixed field of a Borel. In the rational representation ring
$$
               S_d=\mathbf Q[\mathbf P(E[d])]-1.
$$
For any abelian variety $C/\mathbf Q$ this gives both the geometric multiplicity
$$
 \dim\operatorname{Hom}_{\operatorname{Gal}(D/\mathbf Q)}
   (S_d,C(D)\otimes\mathbf Q)
  =\operatorname {rank} C(F_{\rm lines})-\operatorname {rank} C(\mathbf Q)
$$
and the identical formula using $\mathbf Q_\ell$-rationalized dual Selmer groups and their coranks. For an étale algebra ranks denote the sum over its field factors. Frobenius reciprocity and restriction and corestriction prove the formulas. The representation $S_d$ in these equalities is pulled back along the actual image, so no transitivity assumption is needed.

There is a concrete parity consequence for the canonical Gross abelian variety $C=\operatorname {Res}_{F/\mathbf Q} C_0$, $F=\mathbf Q(j(\mathcal O_k))$, and any rational quadratic or trivial twist $A$. Here $C_0/F$ is the Gross elliptic curve, with $\mathfrak p$-isogeny for the unique prime $\mathfrak p$ over $p$. The kernel $C_0[\mathfrak p]$ is stable even under conjugation of CM endomorphisms since $\overline{\mathfrak p}=\mathfrak p$. The same $p$-isogeny exists after any quadratic twist and after arbitrary finite base change. The $h(k)$ two-dimensional constituents of $C$ are the ordinary ideal-class twists of the canonical factor (Gross; Miller–Yang, §6). Their root numbers after the scalar twist $A$ are equal. At $p$ an unramified class character is trivial on its principal ramified prime; elsewhere away from $p$ the untwisted local parameters are unramified inverse pairs and their scalar twists have local signs independent of the class character. The infinity type is common. By genus theory $h(k)$ is odd. Write $\pi$ for any one of these constituents.

Apply the $p$-isogeny parity theorem of Česnavičius to $C_0\otimes A$ over $F$ and over every factor of $F\otimes F_{\rm lines}$. Artin formalism for restriction of scalars, the preceding multiplicity identities and (1) give
$$
 (-1)^{\operatorname {corank}\operatorname {Sel}_{p^\infty}
       (C\otimes A/F_{\rm lines})-
       \operatorname {corank}\operatorname {Sel}_{p^\infty}(C\otimes A/\mathbf Q)}
  =w(\pi\otimes A)\left(\frac{-1}{d}\right).
$$
Thus a negative right side forces a positive auxiliary Steinberg Selmer multiplicity. For the full marking this is an actual Selmer-corank increase in the degree-$d+1$ neighbor field. An assertion about Mordell–Weil growth would additionally require control of the corresponding divisible Tate–Shafarevich part.

## A genuine Mordell–Weil direction at a pole in the complete original type

There is a geometric statement before projection to an individual original angle. Suppose $E$ has a pole at a finite rational prime $q$, put $m=-v_q(j(E))$, and suppose $d<q-1$ is full. Then the complete $p$-type of the Gross factor gives a nonzero auxiliary Steinberg Mordell–Weil direction over the original marking field after adjoining $k$. This uses the actual $d$-neighbors of $E$. It holds with either sign in (1).

Here are precise fields and a proof. Write $L=k\,\mathbf Q(E[p])$ and let $D$ be the full *projective* $d$-marking field. The original marking group is solvable, so $\operatorname {Gal}(LD/L)$ contains $\mathrm {PSL}_2(\mathbf F_d)$. This follows from simplicity of the latter and the order-two abelianization of $\mathrm{PGL}_2(\mathbf F_d)$. Denote that perfect subgroup by $S$. It acts doubly transitively on the $d+1$ lines. The corresponding points $x_U$ of the full modular curve are the quotients $E/U$ with the transported original $p$-basis. They all belong to the same determinant component over $L$.

Take the modular map from this component of $X(p)$ to the Gross quotient $C$, with cusp as base point, and use all its deck translates. The map comes from $X_0(p^2)$ by conjugation $z\mapsto z/p$: conjugating $\Gamma(p)$ gives integral matrices with lower left entry divisible by $p^2$. The corresponding degeneracy morphism on marked elliptic curves is defined over the cyclotomic field of the component (one chooses a labeled cyclic $p$-subgroup to make the intermediate quotient). The normalized CM newform pulls back, up to a common nonzero factor, to the differential with series $\sum_{n\ge1}a_n t^n\,dt/t$, $a_1=1$, in the cusp parameter $t=e^{2\pi iz/p}$; all $a_n$ are algebraic integers. The translates provide this series, allowing a root-of-unity change in $t$, at any chosen geometric cusp. Write $\Phi$ for the product map to the corresponding product of copies of $C$, all over $L$.

If the $S$-equivariant map from the permutation module on the $d+1$ lines to the Mordell–Weil space, $U\mapsto\Phi(x_U)$, annihilates the augmentation, the images differ by torsion. The action of $S$ on the torsion of $C(LD)$ is trivial: all CM endomorphisms are defined over $k$ for this Gross variety, and over $k$ the actions on its Tate modules factor through the commutative centralizers of its maximal CM algebra. Hence for a fixed image $y$, $\sigma\mapsto\sigma y-y$ is a homomorphism from the perfect $S$ to an abelian torsion group. It vanishes. Transitivity now gives equality of the actual images.

At the pole one has $q\ne p$ by potential good reduction at $p$, and $p\mid m$: otherwise the projective Tate representation contains nontrivial unipotent $p$-inertia, which cannot belong to the nonsplit normalizer. Work in an algebraic closure of $\mathbf Q_q$, use a Tate parameter $Q$ with $v_q(Q)=m$, and choose compatible roots of $Q$. Excluding the multiplicative subgroup $\mu_d$, the other $d$ quotients have Tate periods $\zeta_d^j Q^{1/d}$. Their transported $p$-bases have the *same* underlying cusp marking: the quotient sends $\zeta_p$ to $\zeta_p$, and $Q^{1/p}$ is the $d$-th power of $\zeta_d^{j/p}Q^{1/(pd)}$, with $1/p$ read modulo $d$. An arbitrary original $p$-basis changes this common cusp by one deck transformation. Thus a coordinate of $\Phi$ supplies the preceding normalized differential at all these points, with cusp parameters $\zeta_d^j t$, after relabeling, where $v_q(t^d)=m/p\ge1$.

Equality of the images forces the primitives of this differential at those $d$ parameters to agree. One can use the formal logarithm near the common cusp image; its pullback is the convergent series $\sum a_n t^n/n$ with zero constant after choosing the base value. Project the equality to the first nontrivial Fourier mode of the $d$ roots, and divide by $t$. It gives
$$
        0=1+\sum_{j\ge1}\frac{a_{1+jd}}{1+jd}\,(t^d)^j .
$$
For $j\ge1$ we have $1+jd<q^j$, by $d<q-1$, and hence $v_q(1+jd)<j$. Every term after the constant belongs to the maximal ideal. This contradiction proves the nonzero Mordell–Weil assertion. The augmentation remains irreducible upon restriction to $S$ by double transitivity. In particular the Mordell–Weil space of $C$ over $LD$ contains an actual Steinberg constituent on $S$; using all rows of $\Phi$ changes only the multiplicity in the target product.

The same Fourier calculation supplies a necessary condition after projection to a single original angle whenever torsion differences have been removed. For any $q$-integral series $\sum b_n t^n\,dt/t$ in that projected space, if its $d$ neighboring logarithms are equal and $d\le(q-1)/2$, then $b_n\equiv0$ modulo the maximal ideal for every $1\le n<d$. Indeed $q\nmid n$ and $n+jd<q^j$ for all $j\ge1$, so the $n$-th Fourier mode gives this congruence. The complete-type argument uses $n=1$ before any individual-angle projection.

There is also a qualitative conclusion without any pole hypothesis. For fixed $p$, the above complete-type assertion holds at every full $d$ outside a finite set depending only on the map $\Phi$, uniformly in the non-CM starting point. To see this, normalize the image of $\Phi$, writing $X(p)\to Y$. The deck group $G=\mathrm{PSL}_2(\mathbf F_p)$ permutes the coordinates of $\Phi$ and acts faithfully on $Y$: otherwise simplicity would give a factorization through $X(1)$, which has no nonconstant map to an abelian variety. The genus of $Y$ is at least two because the automorphism group of an elliptic curve has an abelian translation subgroup with solvable quotient. The quotient $Y/G$ is dominated by $X(1)$, hence has genus zero. The image of a cusp in $Y$ has cyclic stabilizer containing an element of order $p$, so its stabilizer has order $p$ since $G$ has no larger cyclic subgroup of order divisible by $p$. A hyperbolic genus-zero signature with a branch order $p$ has orbifold defect at least $1/6-1/p$: with three branch points the two other orders cannot both be two and with four or more the defect is larger. This is exactly the defect of $X(p)\to X(1)$. Riemann–Hurwitz gives $g(Y)\ge g(X(p))$, hence the normalization map from $X(p)$ has degree one.

Only finitely many points of $X(p)$ lie over the singular points of its image. If the augmentation vanished, the same perfect-group argument would make the $d+1$ neighbor images equal. Their source points are distinct for non-CM $E$: two degree-$d$ isogenies to isomorphic targets have the same kernel since $\operatorname {Hom}(E,E')$ is free of rank one. They must therefore all lie in that fixed finite set. This bounds $d+1$ by its cardinality, without giving a small numerical bound. Equal images at singularities are exactly why birationality alone cannot give the every-$d$ assertion obtained at the pole above.

References: S. D. Miller and T. Yang, *Non-vanishing of the central derivative of canonical Hecke L-functions*, §6; K. Česnavičius, *The $p$-parity conjecture for elliptic curves with a $p$-isogeny*, Theorem 1.4.
