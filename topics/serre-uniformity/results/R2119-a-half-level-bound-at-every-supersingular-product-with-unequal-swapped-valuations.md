# An upper bound at supersingular primes supporting a swapped ratio

Use the [matching of the free theta orbit](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). Let $q>3$, $q\ne p$, and assume only **potentially good supersingular reduction**. Retain $p>37$ and $r\ge5$. Use the original basis and notation of the [Frobenius-fixed supersingular product test](R2119-frobenius-fixed-projections-and-the-supersingular-product-test.md) and the [ordinary free-orbit calculation](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md). Suppose a swapped free pair has unequal valuations at a common place over $q$ and the geometric principally polarized threefold is a product.

**Theorem (proved).** Necessarily $q<p/2$. If some lift of arithmetic Frobenius has negative Cartan sign, a product of an elliptic curve and an indecomposable surface with a dependent projection cannot give unequal valuations at any such prime, regardless of size. In the positive-sign case even without the valuation hypothesis any decomposition forces $q<2p$.

## 0. Frobenius without a good quadratic twist

Choose a finite Galois extension of the original local field over which the curve has good reduction, and work over the completed compositum with the maximal unramified extension. Denote its integer ring by $\mathcal R$ and the algebraic closure of the residue field by $k$. Each lift $\sigma$ of arithmetic Frobenius induces an isomorphism from the conjugate good model to the good model by uniqueness of extension of isomorphisms of abelian schemes. On the geometric special fibre $E$ compose the relative $q$-power Frobenius $E\to E^{(q)}$ with that isomorphism to obtain an endomorphism $\Pi$ of degree $q$. Its trace is zero. Indeed both this purely inseparable isogeny and its dual have zero differential, the latter since there is no separable degree-$q$ isogeny out of a supersingular elliptic curve. Thus $q$ divides their scalar sum and the reduced trace bound $2\sqrt q<q$ gives the assertion. In particular $\Pi^2=-q$.

On all prime-to-$q$ torsion this action agrees by specialization with the chosen $\sigma$. Identifying the third factor geometrically with $E$, the threefold in isogeny coordinates carries the action
$$
                  \operatorname{diag}(\Pi,\Pi,\varepsilon(\sigma)\Pi)
$$
because the third curve is the Cartan twist. This is also the action on geometric points, so on endomorphisms the induced action is conjugation by the displayed matrix. The graph and polarization specialize since $q\nmid 2p$. This proves precisely the inputs of §§1–3 of the Frobenius-fixed supersingular product test, with the positive and negative signs of this particular lift in place of splitting and inertia degree two. In the sequel “split” and “inert” denote these two signs, even when the character ramifies. For positive sign that test gives $q\mid dm$ with $0<d,m<2p$ for a dependent projection, already giving the last assertion.

## 1. A dependent projection in a quaternionic endomorphism ring

Write $B=\operatorname{End}^0(E)$ for the rational endomorphism ring of the geometric elliptic fibre, $\Pi$ for its Frobenius, with $\Pi^2=-q$. Let $f=(w_1g,w_2g,h)$ be the composite of a dependent projection and the graph quotient, as in the [dependent projection theorem](R2119-a-dependent-elliptic-projection-at-any-good-fibre-and-the-odd-degree-condition.md). Put
$$
           d=\deg g,\quad m=\deg h=n-dL,\quad
           L=w^t\operatorname{adj}(M)w,\quad \beta=g^*h .
$$
The element $\beta$ is trace zero, scalar modulo two, with $\deg\beta=dm$. Use the quadratic field $C=\mathbf Q(\beta)$ and the order $\mathcal O=\operatorname{End}(E)\cap C$, of discriminant $\Delta$. The fixed projector $G^{-1}f^*f$ has entries in $C$ and is unchanged by $\mathcal J:X\mapsto D\overline X D$, with $D=\operatorname{diag}(1,1,-1)$ and bar restricted to $C$.

Consequently §1 of the ordinary free-orbit calculation applies to this projector. Indeed the projector matrix in the intermediate cube after the two-graph belongs to $M_3(\mathcal O[1/p])$ by integrality and intersection with $C$. The action of $\mathcal O/2\mathcal O$ is faithful by the same intersection argument, the scalar condition gives $\beta=\pm t\sqrt\Delta$, and the computation of the two-adic row uses only odd $d$. In particular the free marks odd on this plane are stable under the swap. In the $1+2$ case the first normal derivative argument of §3 there forces a unique exceptional free mark for unequal valuations, so the decomposition group must be trivial on the bitangent field. This excludes inert $q$.

## 2. Three factors at a large prime

Suppose $q\ge p/2$. In the split case the Frobenius-fixed supersingular product test supplies a dependent Frobenius-fixed row with
$$
        q\mid |\operatorname{disc}\mathcal O_\Pi|\mid d m .
$$
Since $d<2p/r<q$, this forces $q\mid m$. If Frobenius exchanges two factors of a triple, their vertical degrees coincide, so the remaining degree $m$ is even. As $g$ has odd degree, $h|_{E[2]}=w_2g|_{E[2]}$ must be zero in this case, giving $4\mid m$. This contradicts $4q\ge 2p>m$. Otherwise all elliptic factors are fixed. Their projectors have entries in $\mathbf Q(\Pi)$, and the involution in the split part of the Frobenius-fixed supersingular test preserves this set and fixes at least one of them. Thus §§1–2 of the ordinary free-orbit calculation apply with $\mathcal O=\mathcal O_\Pi$ to the fixed row there. Indeed all the matrices have entries in this single field and are integral at two in the intermediate cube. A free zero requires even discriminant, hence $|\operatorname{disc}\mathcal O_\Pi|=4q$. This again gives $4q\mid m$, impossible.

Now suppose $q$ inert. Frobenius on $E[2]$ is nonidentity. Otherwise the action on the marks is the pure swap, precluding unequal valuations. Consequently $\operatorname{disc}\mathcal O_\Pi=-4q$, since the other possibility $-q$ would make $(1+\Pi)/2$ integral. For any Frobenius-fixed elliptic factor with independent binary row, the determinant bound in the Frobenius-fixed supersingular product test would give $4q<2p$. Thus every fixed row is dependent. By §1 we need only consider triples.

If all factors are fixed under Frobenius, write $f_{(i)}=(w_{i1}g_i,w_{i2}g_i,h_i)$ for the three rows and $\beta_i=g_i^*h_i$. Summing the three pullback matrices gives
$$
         M=\sum_i d_iw_iw_i^t,\qquad \sum_i w_i\beta_i=0.
$$
The columns $w_i$ span dimension two. The one-dimensional rational kernel of this binary matrix makes the three nonzero $\beta_i$ proportional over $\mathbf Q$ by expansion in any rational basis of $B$. Hence there is one common field $C$ as in §1. All projectors are fixed by $\mathcal J$ in it. The all-fixed case of §2 of the ordinary free-orbit calculation uses only this field containment and the three integral projectors, so there are no free zeros.

Otherwise label the Frobenius-fixed row by 1, the exchanged pair by 2 and 3. Use $f_{(1)}=f$ and $\beta$ as in §1. The Frobenius action on matrices is conjugation by $\operatorname{diag}(\Pi,\Pi,-\Pi)$, so $\Pi\beta=-\beta\Pi$. Put $C_i=f_{(i)}^*f_{(i)}$. The real parts of the binary blocks of $C_2,C_3$ coincide, and these Hermitian quaternionic blocks sum to $M-dww^t$. Thus the binary block of $C_2$ is
$$
                B_2=\frac{M-dww^t+J_2\theta}{2},\qquad
                     J_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
$$
for $\theta\in\operatorname{End}(E)$ of trace zero, with $\Pi\theta=-\theta\Pi$. Here $\theta$ is the difference between opposite off-diagonal entries. Its degree is
$$
           \operatorname{Norm}\theta=\det(M-dww^t)=n-dL=m ,
$$
because the norm of the mixed composition is the product of the two diagonal degrees. Set $v=\operatorname{adj}(M)w$. Writing $c_2$ for the top two entries of the last column of $C_2$, orthogonality gives
$$
       B_2 v g^*+c_2 h^*=0,\qquad
       c_2=-B_2v\,\beta/m
            =-\frac{w\beta+J_2v\,\alpha}{2},\qquad
                  \alpha=\theta\beta/m.                         \tag{1}
$$
The order of quaternionic multiplication in these identities is as displayed, from multiplication on the right by $h/m$.

The element $\alpha$ commutes with $\Pi$ and has norm $d$. It is integral in $\operatorname{End}(E)$. Indeed the gcd of the two entries of $v$ divides $n$ because $M v=nw$ and $w$ is primitive. Thus (1) yields integrality at all odd primes except possibly $p$, where $p\nmid m$ gives integrality directly. At two, if $w_2$ is odd, then $v_2$ is odd. Otherwise $w_1$ is odd, $\beta$ is even by the graph at two, and $v_1=n(cw_1-bw_2)$ is twice an odd number. Equation (1) again gives integrality. It follows that $\alpha\in\mathcal O_\Pi$. If nonscalar, the absolute discriminant of its order would lie between $4q$ and $4d$, impossible since $d<n/r<q$.

Write $\alpha=\pm e$ with $d=e^2$. Then $\theta=\mp\beta/e$, so all the matrices $C_i$ have entries in $C=\mathbf Q(\beta)$. On these matrices Frobenius now acts exactly by $\mathcal J$. In particular the exchanged-factors calculation in §2 of the ordinary free-orbit note applies. To see the required integrality of the scalar vertical description there, $\beta=\pm e\theta$ with $\theta$ integral and $(e,m)=1$ yields $g=[e]$ up to isomorphism by the same torsion argument. Therefore all free zeros belong to the groups odd on planes $1,2$ or $1,3$, and the set of free zeros is swap-stable.

## 3. Frobenius symmetry of the normal direction

It remains to exclude different valuations in these two groups. Put $k=\overline{\mathbf F}_q$ and $W=W(k)$. Use the good model over $\mathcal R$ of §0. Choose a symplectic level eight marking adapted to the three factors on the special fibre. This lifts uniquely to the given $\mathcal R$-model by finite étaleness. Use the completed local ring $R_0$ of the fine moduli scheme with this marking, at this special point, based over $W$. The actual lift gives a local map $R_0\to \mathcal R$. The geometric factors of the chosen marking are ordered $1,2,3$.

The locus retaining the first elliptic curve as a separate factor in the deformation problem is the image of the product chart of marked principally polarized varieties of dimensions one and two, with the induced markings, at the specified special decomposition. It is a formal closed immersion with smooth source of relative dimension four into a smooth chart of relative dimension six. Indeed the map on relative cotangents under Kodaira–Spencer is projection from the symmetric square of the total Hodge space onto the two same-block symmetric squares. It is surjective, which gives surjectivity of the completed local ring map by the formal power-series criterion over $W$. Let $I$ be the ideal of that chart. The relative conormal space $I/\mathfrak m_{R_0} I$ is the sum of two lines, the mixed terms $1,2$ and $1,3$. Choose parameters $T_{12},T_{13}\in I$ lifting nonzero generators of those lines. They generate $I$ by Nakayama and, with four additional lifts of parameters on the product chart, form relative formal coordinates over $W$.

For precision about Frobenius, use the arithmetic Frobenius on $W$ together with the constant change of the level basis carrying the conjugated marking back to the chosen one. If the primitive eighth root in the level convention changes, use the corresponding similitude carrying the conjugate level component to the original one. On the special fibre the resulting identification is the descent identification of the unmarked polarized variety, since the marking change was chosen to make this so. This gives a semilinear automorphism $\sigma$ of $R_0$. It preserves the product chart and exchanges the two indicated conormal lines, since the geometric descent fixes factor one and exchanges two and three. The level change used at the closed point works identically on the chosen lift by uniqueness of lifting the marking over $\mathcal R$, using the chosen $\sigma$ and the descent isomorphism of §0. In particular the trait map is equivariant. We can choose $T_{13}=\sigma(T_{12})$ from the start. Their values on the trait therefore have identical valuations. Both are nonzero because they generate $I$, and the generic fibre is indecomposable.

Each theta-null odd on planes $1,j$ and even on the remaining plane vanishes identically on this chart. Its conormal class spans the $1,j$ line, by the mixed derivative formula in §3 of the ordinary free-orbit note, since the odd elliptic derivatives and the remaining even elliptic value are nonzero. In a local trivialization the theta-null thus equals a unit times $T_{1j}$ modulo $\mathfrak m_{R_0} I$. All the theta-nulls in these two groups have exactly the same order on the trait by the equality of the two parameter valuations. A common fixed power used for modular normalization preserves this equality. This rules out the matched asymmetry and proves the theorem.
