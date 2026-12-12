# Simultaneous separation of the complete dyadic tower and every odd residual level

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM with one sufficiently large nonsurjective prime. Write $A=\mathbf Q^{\rm ab}$ and $L_t=\mathbf Q(E[t^\infty])$. Over $A$, the field $AL_2$ and the fields $A(E[t])$ for all odd primes $t$ are jointly linearly disjoint. In fact all $t>37$ can be taken at infinite level here.

We use [the full large-tower separation theorem](R2119-all-large-division-towers-are-independent-of-the-complete-complement-over-the-abelian-closure.md), so it remains to treat the primes at most 37. All derived groups below are closed. At any single or joint level the image of $G_A$ is the derived group of the actual rational image. We retain all characters with their actual conjugation action from $G_{\mathbf Q}$.

## 1. Single factors and the small nonsplit list

By [simultaneous primitive transitivity](R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime.md) and the classification in [the odd first-failure proof](R2119-an-absolute-bound-for-every-minimal-odd-primitive-failure.md), the possible odd residual groups are the full group, the full nonsplit normalizer, and the full linear inverse image of a projective $S_4$ at $5,11$. The full group at 3 will also be called a linear $S_4$ factor. The full groups at primes $t\ge5$ split off independently over $A$, even at all powers, by perfectness and the distinct $\mathrm{PSL}_2$ simple quotients as in that proof. All remaining groups are solvable at finite levels. Write $\delta$ for the binary sign and $\lambda_t$ for the odd quadratic determinant.

Among the fixed primes $13\le t\le37$ there are no nonsplit cases once the nonsurjective prime is sufficiently large. Here are the geometric checks used in this and later fixed-level arguments. For an open subgroup of full determinant containing the scalars, the geometric index, cusp cycles and elliptic fixed cosets are computed in the product of the determinant-square projective groups, by the Chinese remainder theorem. Equivalently work in $\mathrm{PSL}_2$ at each residue prime. A fixed curve of genus at least two leaves only finitely many rational invariants by Faltings. On the finite non-CM list Serre's open image theorem bounds all nonsurjective primes, uniformly in twists since a large nonsurjective image has projective nonsplit normalizer image. This also works with any finite list of subgroups. If needed one can enlarge a subgroup by all scalars, without changing the sign or projective conditions in these arguments.

For $X_{\rm ns}^+(t)$, $t\ge5$, the geometric subgroup is dihedral of order $t+1$ with rotation subgroup of order $(t+1)/2$. The index is $t(t-1)/2$, and all cusps have width $t$, so their number is $(t-1)/2$. The numbers $e_2,e_3$ of elliptic fixed cosets satisfy
$$
                     e_2\le(t+3)/2,\qquad e_3\le1 .
$$
Indeed the fixed coset count is the number of elements in the relevant conjugacy class in the subgroup times the centralizer order divided by the subgroup order. There are at most $(t+1)/2+1$ involutions and two elements of order three. The centralizer order of an involution is $t-(-1/t)$, that of an element of order three at most $(t+1)/2$. These formulas follow by diagonalizing over the split or nonsplit torus, with the inverting coset also centralizing an involution in the projective group. The genus is at least
$$
        1+t(t-1)/24-(t+3)/8-1/3-(t-1)/4>1
                 \qquad(t\ge13).
$$
Thus the remaining odd nonsplit set $T$ lies in $\{3,5,7,11\}$. Its joint derived image is the full product $L=\prod_{t\in T}U_t$ of linear norm-one groups, by [the attained-normalizer theorem](R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point.md). In particular only 2 and 3 divide $|L|$.

## 2. The dyadic image and its invariant pairings

Let $B$ be the actual dyadic image and $D_2=B'$. Its residual image is $S_3$ by [R2065](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md), and the kernel on the derived group down to $A_3$ is pro-two. In particular every order-three character of $D_2$ is a multiple of the binary rotation with conjugation sign $\delta$.

We will need the following statements at the full dyadic level:
$$
 L_2\cap A=\mathbf Q(\mu_{2^\infty})\,\mathbf Q(\delta),\qquad
       \text{each invariant quadratic pairing has form }
          \delta\wedge\eta,\quad
          \eta\in\langle\chi_{-4},\chi_8\rangle .                   \tag{1}
$$
Here $\mathbf Q(\delta)$ is the field of the sign and a pairing is the evaluation on commutators of a $B$-invariant character of $D_2$ of order dividing two. Such an evaluation is alternating and bilinear on the elementary abelian quotient of $B$, since the kernel of the character kills $[B,D_2]$. We use additive notation for pairings.

When $\delta$ has odd ramification, (1) is [R2073, I §2](R2073-cyclotomic-disjointness-of-small-and-large-towers-and-joint-large-prime-independence.md), including its commuting determinant lifts. Otherwise $\delta=\chi_8$: the trivial sign and $\chi_{-4},\chi_{-8}$ are excluded by [the fixed-small-sign theorem](R2119-fixed-small-signs-and-the-shared-ternary-quotient.md), (1) with empty subset. In this remaining case complex conjugation has image $I+2X$ with $X$ modulo two a trace-one idempotent, by its determinant and square. The first congruence layer in $B$ is full $M_2(\mathbf F_2)$. Indeed average $X$ over a residual three-cycle to obtain a trace-one element of the centralizing $\mathbf F_4$. Together with its reflection conjugate it spans that plane. The idempotent $X$ lies outside that plane, and the quotient is irreducible under the three-cycle. The first layer in $D_2$ consequently contains all of $\mathfrak{sl}_2(\mathbf F_2)$, by taking conjugation differences (their annihilator under the trace pairing is the scalar centralizer). The same is true in every higher layer since
$$
 [M_2(\mathbf F_2),\mathfrak{sl}_2(\mathbf F_2)]
                    =\mathfrak{sl}_2(\mathbf F_2)
$$
as a span of matrix brackets, and the commutator of layers $1,k$ gives this bracket in layer $k+1$. Thus the simultaneous kernel of determinant and sign equals $D_2$ by successive approximation. Here the sign is a determinant character, and the elementary abelian quotient of $B$ is generated dually by $\chi_8,\chi_{-4}$. This proves (1) in the remaining case. There is no assumption that the invariant pairing at level four vanishes.

## 3. The linear $S_4$ factors

Let $F_t$ denote the derived group of a linear $S_4$ factor. It is the binary tetrahedral group of order 24. Its image is $A_4$, with quaternion preimage of $V_4$ inside determinant one, since a lift of a nontrivial projective involution to determinant one has square $-I$. In particular its abelianization is $C_3$ with conjugation sign $\lambda_t$. The linear $S_4$ groups have abelianization exactly the determinant and are jointly independent over $\mathbf Q$: the determinants have disjoint cyclotomic fields and any nontrivial common quotient of the solvable groups has a nontrivial abelian quotient.

The joint image over $A$ of these factors and $B$ is
$$
                              D=D_2\times\prod F_t .
$$
Otherwise the common quotient of $D_2$ and $\prod F_t$ from Goursat's lemma has a nonzero character of order three, since any nontrivial quotient of the latter solvable group has one. On $D_2$ this must be the binary rotation. The conjugation signs $\lambda_t$ are distinct, so precisely one $S_4$ factor can occur and its sign equals $\delta$. An equality of these order-three characters on $G_A$ is an equality on the kernel of the common sign: their difference factors through an abelian quotient of $G_{\mathbf Q}$ there, but conjugation by an element of negative sign acts as inversion. Thus the two $S_3$ quotients agree up to isomorphism. At 3 this is excluded by the fixed-small-sign theorem. At 5 and 11 a stabilizer of a nonzero vector has order $24/(t+1)$ by transitivity, respectively 4 and 2. Its image in the common $S_3$ therefore cannot be transitive on the three nonzero binary points, contradicting simultaneous primitive transitivity. This proves the product assertion.

## 4. No common three-part with the nonsplit product

The remaining image over $A$ is a subdirect product of $D$ and $L$. Any common quotient is abelian. Suppose it has a character of order three. Choose a nonzero eigencharacter for the conjugation signs, by semisimplicity of the finite elementary two-group on these character spaces over $\mathbf F_3$. On $L$ it uses a nonempty subset of $t=5,11$, where the relevant rotation characters have sign $\varepsilon_t$, an imaginary quadratic character. These order-three characters are restrictions of the projective torus characters modulo cubes, since $3\nmid t-1$. On $D$ only the binary rotation and the $S_4$ rotation quotients can contribute. The $S_4$ factor at 5 has real sign and drops out.

If no $S_4$ factor at 3 contributes, use the attained-normalizer theorem on all the nonsplit coordinates in this relation including the binary one if present. In the latter case the sign is imaginary, so complex conjugation is a transposition as required at modulus two. If there is an $S_4$ at 11, fix also a primitive point at 11. Its stabilizer has order two, so its order-three contribution on $G_A$ is zero. The attained-normalizer theorem still gives all the other norm-one coordinates independently. This contradicts a relation with nonempty support on $L$.

Thus an $S_4$ factor at 3 must occur, and $\varepsilon_t=\lambda_3$ on all contributing nonsplit primes. For two contributing primes, on the determinant-one component each nonsplit image therefore lies in the torus $T_t^+$ of order $(t+1)/2$ in $\mathrm{PSL}_2(\mathbf F_t)$. For the pair $5,11$ the product cover has index $20\cdot110=2200$, cusp width 55, and 40 cusps. The number of elliptic fixed cosets of either order is at most four, since a torus has at most one involution and two elements of order three, giving at most two fixed cosets by the centralizers above. Its genus exceeds one. This is the geometric group of the full-determinant condition obtained by adjoining the 3-coordinate with $\varepsilon_t=\lambda_3$ at both primes and imposing no other condition.

With just one contributing $t$, the same sign constraint gives a torus there. If the binary rotation also occurs, then $\delta=\lambda_3$, and the added binary coordinate has geometric image $A_3$. The equality on $G_A$ extends over the common quadratic field as in §3. Thus in the geometric group the relation is one nonzero linear equation on the $C_3$ quotients of $A_4$ at 3, the torus at $t$, and $A_3$ at 2 if present. One may take the full projective inverse image of the relation on the common-sign kernel, extended by the actual coset of the opposite sign. More explicitly, in the product of the $S_3$ quotients the joint image lies in the subgroup of equal signs where the specified sum of rotation coordinates is zero, after choosing a common reflection as origin. Take complex conjugation for that origin. The resulting group has full determinant and contains the actual image. On the geometric group the sign at 3 is already trivial.

For the genus check first omit the binary coordinate if absent. The index is $3t(t-1)$ since the extra relation has index three over the torus condition. The cusp width is $3t$: at $t$ a nontrivial translation cannot lie in the torus, and at 3 every transvection survives $A_4/V_4$. There are $t-1$ cusps. For orders two and three at most six fixed cosets occur, since the torus base has at most two and the relative index is three. For $t=5$ the torus has odd order, so $e_2=0$. The genus is at least two for $t=5$ and greater than one for $t=11$. If the binary coordinate is present, the index is $6t(t-1)$ and the width is $6t$: an odd power of the binary translation has negative sign, and after the even powers the binary coordinate contributes nothing. There are again $t-1$ cusps, $e_2=0$, and $e_3\le12$ by the relative index six over the torus condition. The genus is at least
$$
                  1+t(t-1)/2-(t-1)/2-4>1 .
$$
All these are fixed-level conditions, excluded by the same Faltings argument. This rules out every common order-three character.

## 5. No common two-part

Any common order-two character is invariant, since the action on $L$ is by identities and inversions. On $D$ it uses only $D_2$. As in R2073 the pairing of the quadratic character of $U_t$ on rational commutators is $\lambda_t\wedge\varepsilon_t$: a generator of the linear Cartan has nonsquare determinant and its commutator with conjugation generates the norm-one group. By (1) we have
$$
           \sum_{t\in I}\lambda_t\wedge\varepsilon_t
                  =\delta\wedge\eta,
      \qquad \varnothing\ne I\subset T,\quad
             \eta\in\{\chi_{-4},\chi_8,\chi_{-8}\}.                 \tag{2}
$$
The pairing cannot vanish since the nonzero character on the independent product $L$ would then vanish on all commutators. Projecting modulo the span of the $\lambda_t$ shows $\delta\in\langle\eta,\lambda_t:t\in I\rangle$, since the dyadic character $\eta$ is nonzero there. Comparisons of exterior coefficients are legitimate by evaluation on the dual of the finite character span.

For $t\in I$ contract with an inertia element at $t$ on which $\lambda_t$ is nontrivial. Write the resulting equality additively:
$$
 \varepsilon_t=\delta(I_t)\eta+
          \varepsilon_t(I_t)\lambda_t+
           \sum_{u\ne t}\varepsilon_u(I_t)\lambda_u .              \tag{3}
$$
Here $u$ runs over the other members of $I$ and $I_t$ denotes the chosen element. All fixed places here are potentially good by the true-pole bound. At $t\equiv1\bmod4$ the ramification of $\delta$ or any other $\varepsilon_u$ requires defect four: this follows from the tame cyclic good inertia of order $1,2,3,4,6$, with only order four producing a transposition or an exterior projective involution. The good fibre would be ordinary of invariant 1728. A stable canonical line at $t$ forces the local image inside the nonsplit normalizer into scalars times one split reflection. All determinants there are squares, contradicting the cyclotomic inertia determinant. Thus (3) at such $t$ would make $\varepsilon_t$ even, impossible.

For $t,u\equiv3\bmod4$, (3) gives $\varepsilon_u(I_t)=\varepsilon_t(I_u)$. These entries cannot both be nonzero. At a place $t>3$ in such a pair the order-four exterior inertia $B$ at $u$ anticommutes with Frobenius. Writing $B$ in the outer coset, the Frobenius is $a$ or $aB$ with $a\in\mathbf F_{u^2}^\times$, $a^u=-a$, and $B$ has determinant one. Its norm $a^{u+1}=(a^2)^{(u+1)/2}$ is a square, so $(t/u)=1$. If $u=3$ this gives $t\equiv1\bmod3$, hence wild inertia at 3 is impossible since the finite good inertia would act faithfully on $E[t]$ inside a determinant-one group of order $2(t+1)$. Thus also at 3 the reverse ramification requires tame order four. Reversing places gives $(u/t)=1$, violating reciprocity.

Now $\delta(I_t)=1$ in additive notation for every $t\in I$, since otherwise (3) contradicts independence of the determinant and outer characters in the full linear normalizer. Consequently
$$
                     \delta=\eta^a\prod_{t\in I}\lambda_t
                            \qquad (a=0,1)
$$
in multiplicative notation. If $\eta$ is odd then (3) and oddness of all $\varepsilon_t$ give $\varepsilon_t=\eta$. Taking the complete subset $I$ in the fixed-small-sign theorem gives $\omega=\eta^{a+|I|}$, which satisfies its sign condition. If $\eta$ is even then $\eta=\chi_8$, $\varepsilon_t=\eta\lambda_t$ and $R_t=\eta$ for all $t\in I$. There is at most one such $t$, since two equal $R_t$ contradict independence of the real point characters in the attained-normalizer theorem. Thus $\delta$ is odd, and either the empty subset or this singleton makes $\omega$ of even conductor. The same theorem on fixed small signs again contradicts (2).

All prime-order common characters have now been excluded. Goursat's lemma and the full large-tower separation theorem prove the assertion.
