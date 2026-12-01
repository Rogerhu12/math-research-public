# A nonzero coefficient in the determinant-one kernel of the two marked split CM packets

**已证明。** 在 $E_{219}$ 与 $K=\mathbf Q(\sqrt{-23})$ 的同一拆素射线上，可在原三次参考的有限–奇异配对为单位时，另使一个真正的行列式一核系数也是单位。这个系数在固定有向 $32$ 分支上保留原属的全部下降标、参考类角色和两端完整的 $q$ 轨道。在下面选定的代数微分下，它来自三个带号项。相应完整核的全纯投影在任意规定的高权整倍数列上有无穷多个非零首 Fourier 系数。指定 Gaussian 本征直线上的投影及通常 $\Sha$ 的无穷素数结论仍待证明。

## The actual two point arrays

Let $K=\mathbf Q(s)$, $s=\sqrt{-23}$ and $\omega=(1+s)/2$. Use the fixed split auxiliary ray for $m=p^a$ in the discriminant $-23$ construction. Here $q$ splits in $K$, $\mathbf Q(i)$ and both quadratic genus fields. The cyclic $p$-quotient of its ring kernel is the quotient of $\mathbf F_q^\times$ by the prime-to-$p$ part, in the coordinate given by the ratio of the two actual $K$ components. Fix the primitive digit $d$ by the study-prime Artin symbol. The two omitted lines, denoted $0$ and $\infty$, are the horizontal ones. Keep every other line with its digit. Take fixed integer lifts of the digit values when forming complex theta sums. All the congruences below concern their reductions modulo $m$.

The source array is the complete cubic maximal-order row, with its $q$ descendants. The target array has all the $3$-, $73$- and $q$-descendants, with the actual quadratic genus $\Gamma$ at $3,73$. The order-three class character on the maximal row is whichever of $\lambda,\lambda^{-1}$ gives the unit at the chosen study place. Conjugating a character in the complex pairing inverts it. At the principal class its value is one. The choices below work for either character. Fix the same oriented fifth-power flag at $2$ on the two arrays. These are the actual one-flag rows of the elliptic system. In the target the signed point is recovered by the two-flag Fricke and twisting identity, including the imaginary quadratic Gauss sum at $3$. The cubic point uses the indicated oriented point and its class translates. One may keep the opposite reference and target orientations as separate arrays. The calculation below concerns the specified one-flag presentation. Passing between presentations uses the equality of the complete periods. A term in their archimedean expansions need not be preserved under such a change. [The two-flag twisting identity](R1082-the-two-signed-descending-three-isogenies-for-the-twist-from-E73-to-E219.md) [The oriented cubic point](R1082-a-primitive-cubic-hilbert-class-reference-for-the-discriminant-minus23-system.md)

Choose a prime ideal $\mathfrak l$ above a split nonprincipal rational prime $L$ of $K$, outside all supports below. We use lattice representatives $\Omega\mathfrak l^j$, $0\leq j\leq2$, at the maximal parents. Here $\Omega$ is one period of a fixed algebraic differential on the principal curve. At the children take the actual superlattices and the differential $dZ$. All these differentials are algebraic and primitive at the good study prime after the common normalization. Replacing the inverse ideal representatives of the quotient isogenies by these integral representatives can multiply differentials by rational powers of $L$. Retain those powers if working with the inverse ideal frames. Equivalently use the stated frames for a high-weight lift of the study-prime array. Their rational change factors, raised to $\kappa$, are $1\bmod p^a$ when $\varphi(p^a)\mid\kappa$ and $p\nmid L$. Work with the stated choice throughout the following complex calculation. Write $A_0$ for the area of the principal maximal lattice.

## The first holomorphic Fourier coefficient

Apply Nelson's split Shimizu kernel on $\Gamma_0(32)$ to these actual pairs of curves. Take its linear combination with the product of the two digit weights and the fixed finite characters. For the positively directed map from source $j$ to target $i$, write a real-linear rational map of the common $K$-space as $T(z)=u z+v\bar z$, with $u,v\in K$ in the common $\Omega$ coordinates. In physical complex coordinates the antilinear coefficient is multiplied by $\Omega/\bar\Omega$, of absolute value one. The complex-linear coefficient is still $u$. Let $A_j,A_i$ be the actual areas of the two child lattices. Its normalized determinant label is
$$
       n=(Nu-Nv)A_j/A_i .
$$
A matrix belongs to the Eichler-order kernel precisely when it takes the source lattice into the target lattice, taking its cyclic $32$-subgroup into the target one. For $n=1$ the first lattice map is an isomorphism of underlying oriented rank-two lattices. Holomorphicity is not a condition on this real-linear map.

Here is the frame computation in the archimedean summand. For the chart $\xi(\mathbf Z+\mathbf Z z)$ put $y=\Im z$. The matrix $\sigma_z^{-1}$ in Nelson's formula followed by $(r,t)\mapsto r-it$ gives $(r-zt)/\sqrt y$. The function $X(M)=(M_{11}+M_{22}+i(M_{12}-M_{21}))/2$ is the complex-linear coefficient in this convention. Thus
$$
 X(\sigma_{z_i}^{-1}M\sigma_{z_j})
     =u\,\frac{\xi_j\sqrt {y_j}}{\xi_i\sqrt {y_i}}.
$$
On multiplying $\bar X^{-\kappa}$ by the Hodge factors from $\overline F_i F_j$, the result is exactly $(2\pi)^{2\kappa}A_j^{-\kappa}\bar u^{-\kappa}$. This follows directly from $A_j=|\xi_j|^2y_j$ and its target counterpart. In particular subdivisions at $q$ all have the same source area $A_0L^j/q$. The first Fourier coefficient of the holomorphic projection of the entire kernel is, up to the common nonzero scalar $(\kappa-1)(2\pi)^{2\kappa}(q/A_0)^\kappa/(8\pi)$,
$$
             \sum_{U\in K^\times} c_q(U)\bar U^{-\kappa},
             \qquad U=L^j u .                                      \tag{1}
$$
The finite characters, the integer lifts of both angular weights and every matrix of determinant one are included in $c_q$. The sign of one digit is reversed if its Artin variable is inverted. This multiplies the mod-$m$ statements below by $-1$. Formula (1) can be used for $\kappa>4$. More explicitly, for a determinant-one matrix the identity $P(M)+1=2|X(M)|^2$ turns the usual holomorphic-projection integral of $\tfrac12 y X(M)^\kappa e^{-2\pi yP(M)}$ into $(\kappa-1)\bar X(M)^{-\kappa}/(8\pi)$. The gamma integral is absolutely convergent here. This supplies the coefficient used in (1) directly at the fixed level $32$; no squarefree-level expansion at other cusps is required. The unfolding and absolute convergence are those of the marked Shimizu formula. In particular its individual archimedean values are not being reduced termwise at $p$. [Paul D. Nelson, Evaluating modular forms on Shimura curves (2012), Theorem 5.2 and Appendices A–B](https://arxiv.org/pdf/1210.1243) [Marked Hodge frames and holomorphic projection, equations (1)–(5)](R1082-a-fixed-level-shimizu-integral-and-its-first-fourier-coefficients-for-the-complete-marked-cm-pair.md)

## Two different local determinant-one shells

For a fixed parent pair at $q$, a normalized determinant-one isomorphism takes one child lattice to the other. If its displacement on the tree between the two parent vertices is zero, it gives the graph of its reduction $g$ on the lines. If the displacement is two, the geodesic between the vertices has one middle vertex. Its preimage and image specify a unique child at each end. Greater displacements contribute zero. In the second case a horizontal child on either side removes the term.

In the first case set $D(x)=d(x)$ for $x\in k^\times$, $D(0)=D(\infty)=0$, $k=\mathbf F_q$. Suppose $g(x)=k_0(x-r)/(x-t)$ with $r,t,k_0\in k^\times$ and $r\ne t$. The coefficient of its graph, modulo $m$, is
$$
 \sum_x D(x)D(gx)
 =(d(t)-d(r))(d(t)+d(r)-d(r-t))-d(k_0)(d(r)+d(t)).                \tag{2}
$$
For verification put $C(z)=\sum_{x\ne0,z}d(x)d(x-z)$. On $k\setminus\{0,1\}$, $x\mapsto x/(x-1)$ is a permutation. Also $\sum_{k^\times}d(x)=\sum_{k^\times}d(x)^2=0\bmod m$, since $p>3$ and all fibers have equal size. Expanding $d(x/(x-1))^2$ gives $C(1)=0$. Rescaling by $z$ gives $C(z)=-d(z)^2$, since both linear sums vanish and $q-2=-1\bmod m$. Subtracting the excluded $r,t$ in the two terms gives (2).

Use the ratio $x=x_+/x_-$ in the two $K$ embeddings at $q$, on both parent lattices. For principal parents the $3,73$ markings use their ideles at those primes with $q$ component one. They have prime-to-$p$ order over the principal class. Thus they give the same $q$-origin; they cannot introduce independent shifts of the digit. The projective action of $T$ on the two actual $K$ coordinates is $(u x+v)/(\bar v x+\bar u)$. Write $\delta=Nu-Nv$. When $u,\bar u,v,\bar v,\delta$ are $q$-units, (2) becomes
$$
 d(u)^2+d(\bar u)^2-d(v)^2-d(\bar v)^2
                  -d(\delta)\{d(Nu)-d(Nv)\}.                       \tag{3}
$$
Indeed $r=-v/u,\ t=-\bar u/\bar v,\ k_0=u/\bar v$ and $r-t=\delta/(u\bar v)$. Digits of fixed $K$-elements mean their reductions at the chosen prime over $q$. If $u,\bar u,\delta,Nv$ are units and a component of $v$ has negative valuation, the two valuations of $v$ are opposite. A contributing map can have denominator depth at most one by the tree description. At depth one its leading matrix has just one nonzero off-diagonal entry. Both its image and kernel are horizontal eigenspaces, so it contributes zero. This removes the entire second shell at the particular $U$ below, without discarding it at other $U$.

## A complete coefficient with an odd number of signed terms

Choose
$$
 \eta=73+\omega,\quad N\eta=5408=2^5\,13^2,\quad
 A=\eta-219\bar\eta,\qquad U_*=\frac{A}{219s}.
$$
Take $L>N A/(23\cdot219)$ above. There are arbitrarily large split nonprincipal primes in $K$ by Chebotarev in its Hilbert class field. If $U=U_*$ in (1), and the indices of the source and target maximal parents are $j,k$, then
$$
        Nv=L^{-2j}NU_*-\frac{L^{k-j}}{219}.
$$
The right hand side is negative for $j+k\ge1$. Consequently the entire coefficient at $U_*$ has $j=k=0$. The cubic character is one. For one map in this coefficient take $T(1)=1,\ T(\eta)=\eta/219$. It has $u=U_*$ and $v=218\eta/(219s)$. We now count all possible $v$.

Let $B=219s v$. The lattice condition gives $B\in\mathcal O_K$ and
$$
              B\equiv-A\bmod s,\qquad NB=218^2 N\eta.             \tag{4}
$$
Indeed $219T(1)$ and $219T(\omega)$ must be integral, and $\omega-\bar\omega=s$. These two conditions are also sufficient for integrality into $219^{-1}\mathcal O_K$. At $q$ the possible extra denominators have just been excluded; discard the finite set of $q$ meeting the fixed norms in (4). At $r=3,73$ the determinant of $219T$ has valuation one and both $A$ and $B$ have both components units. Its image modulo $r$ is therefore a unique nonhorizontal line. This specifies exactly one admissible descending marking at each $r$, with genuine genus weight $+1$ or $-1$. The determinant then gives equality to the resulting target lattice. No sum over unmarked axes replaces those signs.

The rational prime $109$ is inert in $K$: its residue $17\bmod23$ is a quadratic nonresidue. It follows that $B=109B_1$, with $N B_1=2^7 13^2$. The primes $2$ and $13$ split. At $2$, the components of $\eta$ have valuations $0,5$ because its coordinates are $(73,1)$ in the basis $(1,\omega)$, the roots of $X^2-X+6$ modulo $32$ are $10,23$, and $v_2(N\eta)=5$. Thus $A$ has unit value in both components at $2$. Preserving the chosen $32$-flag means that the off-diagonal entry from that eigenspace vanishes modulo $32$. In terms of the two exponents $e,7-e$ of the ideal of $B_1$ at $2$, this selects exactly $e=0,1,2$, or exactly $e=5,6,7$ if the opposite common flag is fixed. A map switching the two flags is impossible since its diagonal entries are units.

There are three choices $t,2-t$ for the exponents at the two primes above $13$. For each fixed $t$, precisely one of the three permitted values of $e$ gives a principal ideal. The class group of discriminant $-23$ has order three; the prime over $2$ is nonprincipal, as $x^2+xy+6y^2=2$ has no integral solution. Increasing $e$ by one multiplies the class by the square of this generator. Each principal ideal gives two generators differing by sign. Exactly one satisfies (4): conjugation is trivial modulo $s$, so $B^2\equiv NB\equiv NA\equiv A^2\bmod s$, and $A$ is nonzero there. These are all the candidates. In particular, for either specified common flag there are precisely three maps at $U_*$. Denote their actual signs at $3,73$ by $\varepsilon_i$ and their antilinear coefficients by $v_i$, $1\le i\le3$. The integer $\sum_i\varepsilon_i$ belongs to $\{-3,-1,1,3\}$, independently of any choice of orientations for the two descending torsors.

## Compatibility with the same two affine tests

At every prime over $109$, $U_*,\bar U_*,1/219$ and each of $v_i/109,\bar v_i/109$ are units. For $U_*$ this follows also from $219\equiv1\bmod109$, and for the three others from (4). Adjoin the $m$-th roots of these fixed units and their conjugates to the fields in the split auxiliary construction. They are unramified at $109$ for $p>137$. The fixed Hilbert, torsion, study-prime radical and fixed-ray fields are unramified there, too. The two affine tests in the cubic reference are unramified at $109$: the point is finite at this good prime and the second cohomology class has the usual condition away from $p$.

For clarity, these extra fixed radicals need not be given arbitrary prescribed symbols. One may first impose the original Frobenius and the two affine evaluations. Extend it arbitrarily to the extra radical extension. Over the field containing $\mu_m$ and all the preceding fields the polynomial $X^m-109$ is Eisenstein locally at $109$. The resulting cyclic Kummer extension is totally ramified of degree $m$ there. Its full Galois action over the preceding field changes the symbol of $109$ while fixing all previous data. Chebotarev in the normal closure, followed by the choice of the designated prime over $q$, realizes the corresponding lifts. Since the original Frobenius fixes $K$ and $\mu_m$, the orientation already fixed by the digit of the study prime is unchanged. Thus $d(109)=b$ can take any value of $\mathbf Z/m$, with the symbols of the other fixed elements and both original affine evaluations held fixed. These are precisely the same $q$ for which at least one of the two cubic references is primitive.

For $U=U_*$, (3) now gives a polynomial in $b$ modulo $m$: both $d(v_i)$ and $d(\bar v_i)$ increase by $b$, whereas $d(U_*)$, $d(\bar U_*)$ and $d(1/219)$ are fixed. Its quadratic coefficient is
$$
                 -2\sum_{i=1}^3\varepsilon_i
$$
up to reversal of one digit. This is a $p$-unit. Excluding at most two classes of $b\bmod p$ makes the entire $c_q(U_*)$ nonzero modulo $p$. Changing integer lifts of the digits preserves this assertion. The identical calculation applies to the opposite common flag; if both separate values are required to be units, exclude at most four classes of $b\bmod p$. This last assertion concerns the separate one-flag coefficients.

## Consequence for arbitrarily high weights

Fix one such $q$, and use the same marked points, integer digits and Hodge frames at all even weights. For fixed $q$ the possible $U$ in (1) lie in a fixed fractional ideal of $K$. The coefficients have at most polynomial growth: for each parent pair and each fixed $U$ the remaining $v$ lie in a bounded-denominator lattice and have a prescribed norm; there are only finitely many marked pairs, and their integer weights are bounded. Moreover $c_q(-U)=c_q(U)$ by $T\mapsto-T$. For any prescribed even $M$, the powers $\bar U^M$ coincide exactly on the pairs $U,-U$ since the roots of unity in $K$ are $\{\pm1\}$.

Take $h_0$ sufficiently large for absolute convergence. The generating function of the normalized first Fourier coefficients for $\kappa=Mh$, $h\ge h_0$, is the meromorphic function
$$
     \sum_U \frac{c_q(U)\bar U^{-Mh_0}}{1-z/\bar U^{M}} .
$$
Indeed the series converges normally on compact sets away from the displayed discrete poles; the equality near zero follows by absolute convergence. At $z=\bar U_*^M$ its two residues add because $2c_q(U_*)\ne0$. The function cannot be a polynomial. This proves nonvanishing for infinitely many multiples of $M$, including progressions imposing any fixed study-prime weight precision. The conclusion is a complex nonvanishing statement for the **entire first Fourier coefficient of the holomorphic projection of the marked kernel**. The integer unit above is a coefficient in its regrouped archimedean expansion. No conclusion about divisibility of the full archimedean series follows term by term. To apply the split-prime criterion for $E_{219}$ one still needs the value on the specified Gaussian newform at the study prime.