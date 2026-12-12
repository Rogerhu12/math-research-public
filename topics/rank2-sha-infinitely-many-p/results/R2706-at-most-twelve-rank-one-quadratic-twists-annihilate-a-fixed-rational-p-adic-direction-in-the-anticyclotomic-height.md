# R2706 — At most twelve rank-one quadratic twists annihilate a fixed rational $p$-adic direction in the anticyclotomic height

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-at-most-twelve-rank-one-quadratic-twists-annihilate-a-fixed-rational-p-adic-direction-in-the-anticyclotomic-height.md)。以下保留全部证明正文。

# At most twelve rank-one quadratic twists annihilate a fixed rational $p$-adic direction in the anticyclotomic height

## The arithmetic statement

Let $E/\mathbf Q$ be the curve $y^2+y=x^3+x^2-2x$ of conductor $389$. Write $P_1=(0,0)$ and $P_2=(1,0)$ for the two independent points spanning $D=E(\mathbf Q)\otimes\mathbf Q_p$. Let $p\ge5$ be a prime of good ordinary reduction. Consider the imaginary quadratic fields $K$ in which $389$ splits and for which $E^{\chi_K}$ has analytic rank one. Choose any nontorsion $Q_K\in E(K)^-$, where the superscript denotes the minus eigenspace of complex conjugation. Such points exist by Gross–Zagier and Kolyvagin. Murty–Murty's Corollary and Remark 1 give infinitely many fields in this family, using the root number $+1$ of $E$.

Fix any nonzero normalization of the anticyclotomic idele class character of $K$ with values in $\mathbf Q_p$. Let $h^{\rm ac}_{K,p}$ be its Mazur–Tate height with the ordinary local splitting above $p$.

**Theorem.** For every $0\ne v\in D$ there are at most twelve fields $K$ in the family for which
$$
h^{\rm ac}_{K,p}(v,Q_K)=0.
$$
If $v$ is proportional over $\mathbf Q_p$ to a nontorsion point of $E(\mathbf Q)$, there are at most four. Both bounds are independent of $p$, the direction, the discriminants, the choice of points and the scalar normalizations. They apply to split and inert $p$, and the same argument includes ramified $p$.

In particular, for any thirteen distinct such fields, the two height rows evaluated at $P_1,P_2$ have rank two. There is a stronger three-row statement below involving the elliptic logarithm. The input for the bound is the arithmetic of rational points on a fixed extension of $E$ by a split torus.

## Integral algebraic lifts of the twist points

Use the principal polarization to regard a point $P$ as an element of $E^\vee$. Write $G_P$ for the extension of $E$ by $\mathbf G_m$ obtained from the rigidified Poincaré biextension with its second argument fixed at $P$. For the first bound take
$$
G=G_{P_1}\times_E G_{P_2},\qquad d=\dim G=3,\qquad T=\mathbf G_m^2 .
$$
For the second bound take $G=G_P$, $d=2$, $T=\mathbf G_m$, with $P$ a nontorsion rational point representing the chosen direction. Let $\pi:G\to E$ be the projection.

We first construct a $K$-rational lift $U_K$ in $G$ with
$$
\pi U_K=m_K Q_K,\qquad cU_K=-U_K,\qquad m_K\in\mathbf Z_{>0},
$$
integral in the Néron biextension at every finite place of $K$. The displayed model has $b_2=4$, $b_4=-4$, $b_6=1$, $b_8=-3$, hence $\Delta=389$ and $c_4=112$. The fibre at $389$ has type $I_1$ and all fibres over $K$ have trivial component group because $389$ splits there. The integral Poincaré extension on the identity components therefore evaluates on our two sections over $\mathcal O_K$. Its fibre over $Q_K$ is an invertible $\mathcal O_K$-module with its zero section removed. Replacing $Q_K$ by $h_KQ_K$ with $h_K$ the class number trivializes this module, by the biextension law. For two marks this applies to both modules. Choose a common integral lift $V_K$ of $h_KQ_K$, and put $U_K=V_K-cV_K$, with subtraction in $G$. Then $m_K=2h_K$. The operations preserve the integral models. A different integral choice only introduces units of the imaginary quadratic field, which are roots of unity. No bound on $m_K$ or condition on its $p$-part enters the argument.

## The local height on these lifts

We explain the precise coefficient field in the logarithm calculation. Fix an embedding $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$. For a finite collection $K_j$, write $F=K_1\cdots K_s$ for their compositum, and let $F_w\subset\mathbf C_p$ be the induced completion. All group logarithms below are taken on a compact subgroup, where one can first multiply by an integer into a small exponential chart and then divide the resulting logarithm by that integer.

Over $\mathbf Q_p$, the ordinary unit-root splitting yields, for each fixed rational $P_i$, a linear functional $\ell_i$ on $\operatorname{Lie}G_{P_i}$, restricting on the torus Lie algebra to the identity under $d\log$. On compact points the local splitting for the field-valued logarithm has value $\ell_i(\log_{G_{P_i}} U)$. This is the fixed-second-argument description of the unit-root Poincaré splitting. The restriction is an analytic group homomorphism, hence equals its differential on logarithms. The invariant differential here and the unit-root splitting extend by scalar extension to every finite extension of $\mathbf Q_p$. Composing the field-valued logarithm with a $\mathbf Q_p$-linear form $t$ on the local field composes this local splitting with $t$. An additional unramified component of the local character has zero splitting on integral lifts. These properties follow from the construction of Mazur–Tate and its unit-root description by Coleman and Iovita–Werner.

Pull $\ell_i$ back to $\operatorname{Lie}G$. Let $\ell_0=\log'_E\circ d\pi$ with $\log'_E$ the invariant differential at the identity. The rows $\ell_0,\ell_1,\ell_2$ form a basis of $(\operatorname{Lie}G)^\vee$ for the two marks. Indeed the last two restrict to the coordinate forms on $\operatorname{Lie}T$, and $\ell_0$ induces a basis on the quotient. With one mark, $\ell_0,\ell_P$ form a basis. Write
$$
z_{i,K}=\ell_i(\log_G U_K)\in K_w
$$
with the induced place of $K$, where $\ell_0$ is included. All these entries are coordinates of actual local logarithms before applying any trace.

Let $\rho$ denote the chosen anticyclotomic character. Away from $p$ its local characters are unramified and the height splittings vanish on the chosen integral lifts. At an archimedean place the continuous character to $\mathbf Q_p$ is zero. At $p$ there are the following possibilities.

* If $p$ splits, write $w,\bar w$ for the two places and identify the completions with $\mathbf Q_p$. On local units the two characters have the form $a\log_p,-a\log_p$, with $a\ne0$. The two field-valued height entries are $z_{i,K}$ and $-z_{i,K}$ by $cU_K=-U_K$. The sum in the global height is $2a z_{i,K}$. Any unramified component at these places vanishes on the integral lifts.
* If $p$ is inert, there is one place. Put $L=K_w$, the unramified quadratic extension of $\mathbf Q_p$, and $L^-=\{z:\bar z=-z\}$. The local character on units is $t\circ\log_p$, where $t:L\to\mathbf Q_p$ is $\mathbf Q_p$-linear and satisfies $t(\bar z)=-t(z)$. It is nonzero on $L^-$: otherwise it is zero on all of $L$, and the global character is unramified at every finite place and hence factors through a finite class group. With any $\delta\in L^-\setminus\{0\}$ one may write $t(z)=b\,\operatorname{Tr}_{L/\mathbf Q_p}(\delta z)$ for $b\in\mathbf Q_p^\times$. All the $z_{i,K}$ belong to $L^-$ by Galois equivariance and the anti-invariance of $U_K$. On that line $t(z)=(t(\delta)/\delta)z$ inside $L$. Thus a single nonzero scalar rescales the whole column; the ordinary trace alone would kill it. There is only one local summand.
* For ramified $p$ use the same argument with $L$ ramified quadratic. The logarithm identifies a finite-index subgroup of the local units with a lattice spanning $L$. Anticyclotomicity and the finite-class-group argument again give a nonzero $t|_{L^-}$. Any ambiguity in extending the unit character off the units is unramified and has zero value on the integral lifts.

The same finite-class-group argument gives $a\ne0$ in the split case. In all cases there exists $b_{K,p}\in F_w^\times$ such that for every mark
$$
h^{\rm ac}_{K,p}(P_i,Q_K)=b_{K,p}\,z_{i,K}.
$$
Here the common scalar includes division by $m_K$ and any chosen overall sign convention. Symmetry in the two entries is that of the principal polarization with the ordinary splitting. The proof of this equality uses actual local homomorphisms on each local field. It does not treat the inert $\mathbf Q_p$-valued trace functional as $L$-linear on $L$.

## Rank over the completed coefficient field

Here is the interpolation estimate used in both dimensions. Let $U_1,\ldots,U_s$ be the lifts from $s$ **distinct** quadratic fields in the family. Their projections are independent in $E(F)\otimes\mathbf Q$. Each belongs to its own nontrivial character space for $\operatorname{Gal}(F/\mathbf Q)$, and those characters remain distinct on the compositum. This argument allows relations among the quadratic characters under multiplication.

Every proper connected algebraic subgroup $H\subset G_{\overline{\mathbf Q}}$ lies in $T$. To see this, suppose $H$ maps onto $E$ and set $T'=(H\cap T)^0$. If $T'=T$, dimension gives $H=G$. Otherwise $H/T'$ is an elliptic curve mapping isogenously to $E$. Choose a nonzero character of $T/T'$. Push out $G/T'$ by that character. Pulling this extension of $E$ by $\mathbf G_m$ back to $H/T'$ splits it, using the given lift of $H/T'$ in $G/T'$. The class of the extension is therefore torsion, since the dual of an isogeny has finite kernel. The class is a nonzero integral combination of the $P_i$ (or a nonzero multiple of $P$ in dimension two), a contradiction. Consequently, the images of $\pi(U_j)$ distinguish all integral combinations even modulo any proper connected subgroup of $G$.

We claim
$$
\dim_{F_w}\langle\log_G U_1,\ldots,\log_G U_s\rangle_{F_w}=d
\quad\text{if}\quad s>2d(d-1).
$$
Equivalently the logarithms span after extension to $\mathbf C_p$. The equality of these two ranks follows from the minors of the same matrix over $F_w$. In particular, the assertion is stronger than a lower bound for the $\mathbf Q_p$-dimension of an additive subgroup of $F_w^d$.

We give the details of the interpolation argument to handle the nonsimple semiabelian group and the local coefficient field. Choose a projective embedding over $F$ of a compactification of $G$ with affine coordinate ratios $x_1,\ldots,x_d$ regular at the identity and algebraically independent. One can use general linear coordinates in a sufficiently ample embedding and subtract their values at the identity. Put all the $U_j$ in a sufficiently small exponential chart by multiplying all of them by one fixed positive integer. Their original integrality places them in a compact subgroup, so this is possible. Such a multiplication preserves the dimensions and independent projections. In what follows $U_j$ denote the points after this multiplication. On the resulting small chart the affine denominator is nonzero.

For $S\ge1$ write $\Gamma(S)$ for the sums $\sum_j n_jU_j$ with integers $0\le n_j<S$. It has exactly $S^s$ elements and every proper connected algebraic subgroup gives the same cardinality for its image in the quotient. Use the zero estimate for algebraic groups without multiplicities, in the form of Brown, Theorem 2.1. If a homogeneous form of degree at most $dT$, nonzero on $G$, vanishes on $\Gamma(S)$, apply the theorem with $d$ copies of $\Gamma(\lfloor S/d\rfloor)$, whose sum is contained in $\Gamma(S)$. There is a proper connected subgroup $H$ with
$$
|\Gamma(\lfloor S/d\rfloor)\bmod H|\,\deg(H)
\ \le\ C_G T^{\operatorname{codim}_G H}.
$$
After choosing $S=\lceil C T^{d/s}\rceil$ with sufficiently large fixed $C$, this is impossible. The monomials $\prod_{i=1}^d x_i^{e_i}$ with $0\le e_i<T$ are linearly independent as functions on $G$. Homogenizing with the common affine denominator gives degree at most $dT$. Therefore their evaluation matrix on $\Gamma(S)$ has row rank $L=T^d$; choose an invertible square minor with determinant $\Delta_T\in F^\times$.

For the fixed projective height, $h(\sum_j n_jU_j)\ll 1+S^2$. One verification uses the projective-bundle compactifications of the one-torus extensions in the fibre product. The canonical height there is the sum of a degree-one homogeneous relative contribution and a pullback of an abelian Néron–Tate height of degree two under positive multiplication. With a sufficiently positive base contribution it differs by a bounded function from an ample Weil height. In particular $h([n]U_j)\ll 1+n^2$. Applying the fixed addition morphism on $G^s$ gives the stated bound for the box: in finitely many affine charts the coordinate polynomials of this fixed morphism give $h(\sum_j Z_j)\ll 1+\sum_j h(Z_j)$. Ample heights for different fixed compactifications used here admit the same upper bound on $G$, by the rational coordinate maps between the embeddings. See Chambert-Loir, Sections 4–5, especially Remark 4.7 and Theorem 5.5.

Expanding the determinant by columns at each place and summing their height contributions gives
$$
h(\Delta_T)\ll LT S^2 + L\log L.
$$
Indeed at a nonarchimedean place one uses the maximum of the products and at an archimedean place incurs a factor at most $L!$. The sum over places for each column is bounded by $dT$ times the affine-coordinate height of that point. The number field product formula now gives
$$
-\log|\Delta_T|_w\ll_{F,w} L\big(TS^2+\log L\big).
$$

Suppose the $F_w$-linear span of the logarithms has dimension $r<d$. The logarithm of a nontorsion point in this compact group is nonzero, so $r\ge1$. Choose an $F_w$-basis of the span. The formal exponential restricted to it is analytic in $r$ variables on an $F_w$-polydisc. Rescale its basis and multiply the chosen points by a further common fixed power of $p$, if necessary, so that all integral combinations of their logarithms lie in a strictly smaller concentric polydisc. This choice is made before constructing the evaluation matrices. The coordinates $x_i$ are bounded analytic functions on the larger disc. On the unit polydisc after rescaling, the Gauss norms of all row monomials are bounded by $B^{dT}$ for a fixed $B\ge1$. Evaluation points lie in a ball of fixed radius $\eta<1$.

Expand each row function in its $r$ variables. A nonzero determinant contribution requires $L$ distinct monomial exponents, since repeating one gives proportional rows in the matrix of monomial evaluations. The minimum sum of the total degrees of $L$ distinct monomials in $r$ variables is at least $c_r L^{1+1/r}-O_r(L)$, by counting the monomials of total degree at most $n$. Convergence on the smaller disc and the ultrametric inequality thus give
$$
-\log|\Delta_T|_w\ \ge\ c_{r,\eta} L^{1+1/r}-O(LT+L).
$$
The inequalities are incompatible if $d/r>1+2d/s$, since $L=T^d$ and $S\asymp T^{d/s}$. When $s>2d(d-1)$ this strict inequality holds for every $1\le r\le d-1$. This proves the claim. All constants may depend on the selected fields, lifts and place. The threshold depends only on $d$. This is the interpolation-determinant argument of Waldschmidt with the proper-subgroup step verified for these extensions.

## Deduction of the bounds

For the two marks take any thirteen distinct $K_j$. Applying the basis of functionals $\ell_0,\ell_1,\ell_2$ to the logarithms gives a matrix of rank three over $F_w$. Columnwise multiplication by $b_{K_j,p}$ leaves the rank unchanged. The last two rows are then the two true global anticyclotomic heights. The first row is the elliptic logarithm of $m_{K_j}Q_{K_j}$ with that same column normalization. Any extra common multiple used to reach the exponential chart cancels upon dividing back. In particular the two height rows have rank two, also over $\mathbf Q_p$ since their entries are $\mathbf Q_p$-valued.

Write $v=aP_1+bP_2$ with $a,b\in\mathbf Q_p$. If the pairing with $v$ vanishes for thirteen distinct fields, the row combination with coefficients $a,b$ vanishes on all thirteen columns, and the rank calculation forces $a=b=0$. If $v$ is proportional to a rational point $P$, use the one-mark extension and any five fields. Its two coordinate rows have rank two because $5>2\cdot2\cdot1$. The $\ell_P$ row cannot vanish on all five. No height estimate depends on which generator of the rank-one twist was chosen.

For example, take $v$ on the line $\ker(\log_E:D\to\mathbf Q_p)$. The map is nonzero since a nontorsion rational point has nonzero local elliptic logarithm. Outside at most twelve fields, the elliptic logarithm and $P\mapsto h^{\rm ac}_{K,p}(P,Q_K)$ are independent on $D$. Thus this height has an exactly one-dimensional kernel on $D$ and its kernel maps nontrivially under the elliptic logarithm.

A compatible family of usual ordinary Selmer classes up the anticyclotomic tower specializes into the radical of its first derived height. Indeed its specialization lifts modulo the square of the augmentation ideal, so its connecting homomorphism for the first augmentation quotient vanishes. This applies to the Kummer classes of compatible norms of Mordell–Weil points. Thus the number of these fields where a fixed nonzero geometric direction can be such a universal norm obeys the same upper bounds. No assertion about the existence of a geometric universal norm at a given field is needed.

The estimates concern the rational-point subspace $D$. For the full ordinary rational Selmer group the quotient by $D$ is $T_p\Sha(E/\mathbf Q)\otimes\mathbf Q_p$. This proof provides no upper bound on the dimension of that quotient. R2694 and R2702 study evaluations at varying auxiliary primes, whereas the present estimate keeps the ordinary study prime fixed and bounds exceptions among all the imaginary quadratic fields.

## Sources

* M. Ram Murty and V. Kumar Murty, “Mean values of derivatives of modular $L$-series”, Annals of Mathematics 133 (1991), Corollary and Remark 1, pp. 448–449. [Article](https://williamstein.org/sage_summer/bsd_comp/Murty-Murty-Mean_Values_of_Derivatives_of_Modular_L-Series.pdf)
* A. Iovita and A. Werner, “$p$-adic height pairings on abelian varieties with semistable ordinary reduction”, and A. Werner, “Local heights on Abelian varieties and rigid analytic uniformization”, §2. [Iovita–Werner](https://arxiv.org/abs/math/0209362) · [Werner](https://ems.press/journals/dm/articles/8964978)
* M. L. Brown, “The density of rational and integral points on algebraic varieties”, Ann. Sci. ENS 25 (1992), Theorem 2.1. [Article](https://www.numdam.org/article/ASENS_1992_4_25_2_135_0.pdf)
* A. Chambert-Loir, “Géométrie d’Arakelov et hauteurs canoniques sur des variétés semi-abéliennes”, §§4–5. [Article](https://arxiv.org/abs/math/9805111)
* M. Waldschmidt, “On the $p$-adic closure of a subgroup of rational points on an Abelian variety”, §§3–7. [Article](https://arxiv.org/abs/1012.4823)
* M. Bertolini and H. Darmon, “Derived $p$-adic heights”, American Journal of Mathematics 117 (1995). [Article](https://www.math.mcgill.ca/darmon/pub/Articles/Research/13.Derived-p-adic/pub13.pdf)
