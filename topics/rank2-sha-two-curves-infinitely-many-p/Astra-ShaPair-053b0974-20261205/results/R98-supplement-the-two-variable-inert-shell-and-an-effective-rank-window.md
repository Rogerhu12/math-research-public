# The additive Hankel kernel on the first inert Gross–Hopkins shells

Keep the eight fixed Gaussian isogenies, the scalar $A_b$, and the original function $K_b(u)=\sum_{n>0}h_nu^n/A_b(n)$ from the single-scalar supplement to R97. Here $h_n=P_{137,n}P_{219,n}/n!$, with both original markings, and its support lies in $4\mathbf Z_{>0}$. The entries of the divided Hankel matrix are the two-variable coefficients of $K_b(u+v)$. Substituting independent coordinates with unit tangent and multiplying by separate frame factors with unit constant changes an initial principal determinant by the corresponding diagonal units. This explains the relevance of testing that same kernel on a product of physical disks.

**Statement.** Let $q>5$ be any sufficiently large good rational prime inert in $\mathbf Q(i)$, and choose a place over it in the coefficient field. On the original physical disks at both copies of the marked CM point, the germ
$$
 K_b(u(s)+u(t))
 \tag{1}
$$
cannot be a meromorphic function on the product of the two closed first-shell disks. The obstruction already holds on the good-reduction affinoid (5) inside that product. The same conclusion holds for $K_b((u+v)/(1+cuv))$ for every fixed algebraic $c$ at its good places. One may include the usual meromorphic frame factors, or either original one-axis algebraic Hodge frame. These assertions apply independently of $s_q$ and of generation by the eight directions.

There is a coefficient form of this assertion in R70's fixed tame-linear Gross–Hopkins coordinates on both axes. Arbitrary smooth integral changes preserve the finite-prefix lattice but need not preserve the exact coefficient equality below. Write $a_{ij}=[s^it^j]K_b(u(s)+u(t))$ in the unchanged horizontal frame with $v_q(q)=1$, and put $M=q+1$. For each $q$ above, each integer $h\ge0$, and each $N\ge1$, some $i_1<\cdots<i_N,\ j_1<\cdots<j_N$, all at least $h$, satisfy
$$
 v_q\det(a_{i_rj_s})_{r,s=1}^N
 =\frac{4N-\sum_r i_r-\sum_s j_s}{M}.
 \tag{2}
$$
One can choose $i_r\equiv d,\ j_s\equiv4-d\bmod M$ throughout. The indices may depend on $q,h,N$. Formula (2) gives no estimate for the initial principal determinant at these places.

**The original sector at the boundary.** Work over a complete finite extension containing $e$ with $e^M=q$ and the $M$-th roots of unity, enlarging the unramified coefficient field as needed. Its residue field may be extended to an algebraic closure $k$. Use the normalized Gross–Hopkins periods and Schwarz coordinate in R70 and R72. They give
$$
 u(s)=c_q\Phi _1(s)/\Phi _0(s),\qquad
 H(u(s))=\Phi _0(s)f(s),\qquad
 f(s)\in\mathcal O[[s]],\quad f(s)=f_4s^4+O(s^5),\quad f_4\in\mathcal O^\times.
$$
The fixed smooth frame has been absorbed into $f$, exactly as in R70. R70's first Newton edges and normalized partition formulas give, on $|y|\le1$,
$$
 \overline{\Phi _0(ey)}=1-a y^M,\qquad
 \overline{\Phi _1(ey)/e}=y,\qquad a\in k^\times .
$$
The two series before reduction belong to the integral Tate algebra. The corresponding tame actions are exact in this coordinate: $\Phi _0(\delta s)=\Phi _0(s)$, $\Phi _1(\delta s)=\delta\Phi _1(s)$ for $\delta^M=1$. Set
$$
 Y(y)=u(ey)/(c_q e),\qquad F(y)=y/(1-a y^M).
$$
Then $Y\in\mathcal O[[y]]$, its linear coefficient is a unit, and $\bar Y=F$ as Taylor series at zero. The compositional inverse is coefficientwise integral. It follows that $e^{-4}H(c_q e W)$ is integral as a Taylor series. Upon substituting $W=Y(y)$ its reduction is $\bar f_4 y^4(1-a y^M)$, which has pure tame weight $4$.

Let $\Pi_4$ select weights congruent to $4\bmod M$. At the chosen place all $\gamma_i$ are units, with reductions in the norm-one group of order $M$. Thus $A_b(n)\equiv A_b(4)$ whenever $n\equiv4\bmod M$. The fixed algebraic $A_b(4)\ne0$ is a unit after excluding finitely many primes. This argument covers the places that split in the scalar coefficient field as well. Consequently
$$
 G(W)=e^{-4}(\Pi _4K_b)(c_qeW)\in\mathcal O[[W]],\qquad
 \bar G(F(y))=C y^4(1-a y^M),\quad C=\bar f_4/\overline{A_b(4)}\ne0.
 \tag{3}
$$
No assertion of simultaneous integrality of the other tame components enters (3).

**Reduction in two variables.** Define $x=F^{-1}(F(y)+F(z))\in k[[y,z]]$ at the origin. The scaled projection of (1) under the simultaneous rotations of its two arguments is $G(Y(y)+Y(z))$. Its exact reduction is
$$
 H_0(y,z)=C x^4(1-a x^M),\qquad F(x)=F(y)+F(z).
 \tag{4}
$$
It does not belong to $k(y,z)$. Indeed $H_0(F(y)+F(z))/C=x^5$, where here the juxtaposition denotes multiplication of $H_0$ by $F(y)+F(z)$. The rational functions $F(X),X^5$ generate $k(X)$: over $k(X^5)$ the Galois group consists of $X\mapsto\epsilon X$, and comparison of the linear terms shows only $\epsilon=1$ fixes $F$. If $H_0$ were rational, $x$ would therefore be rational. Over the algebraic closure of $k(z)$, the degree in $y$ of $F(y)+F(z)$ is $M$, so $x$ would be Möbius in $y$. In characteristic $q$, $F'(y)=(1-a y^M)^{-2}$. Its finite poles are simple and unramified, its derivative is nonzero elsewhere on the finite line, and infinity maps to zero with ramification index $q$. Thus $F$ has just one branch value, zero. Precomposition by a Möbius map preserves that branch value; adding the nonzero $F(z)$ shifts it. This contradicts (4).

For the meromorphic assertion choose any integral lift $\tilde a$ and consider the good-reduction affinoid
$$
 |y|,|z|\le1,\qquad
 |1-\tilde a y^M|=|1-\tilde a z^M|=1.
 \tag{5}
$$
It contains the origin tube and the Gauss point. Its special fibre has ring
$k[y,z,(1-a y^M)^{-1},(1-a z^M)^{-1}]$, a domain injecting into $k[[y,z]]$. An element of the meromorphic function field with integral Taylor series at the origin has rational Taylor reduction. To see this, express it as a quotient of two affinoid functions, scale both to make their maximum Gauss norm one, and multiply through in the formal Taylor ring. If the denominator's reduction vanished, so would the numerator's, by the injection just noted and integrality of the Taylor series. Both cannot vanish after normalization. Reducing the quotient now gives the claim. Equivalently one may use the residue field $k(y,z)$ of the multiplicative Gauss norm. The usual global meromorphic functions on this smooth irreducible affinoid are fractions of affinoid functions: the coherent ideal of denominators on a reduced affinoid has a nonzero global section, which clears the poles. Affinoid (5) is stable under the simultaneous tame rotations. Thus meromorphicity of (1) there would give meromorphicity of its projected scaled sum and rationality of (4), which is impossible. Any nonzero meromorphic multiplier can first be removed in that field.

**Rank in deep mixed coefficient windows.** For each fixed $j$, $[z^j]H_0\in k(y)$. One can solve (4) for $x$ in $k(y)[[z]]$ with constant $y$, since $F'(y)\ne0$. Its coefficients agree with the same branch chosen originally, by uniqueness. By symmetry the individual columns likewise belong to $k(z)$. Removing finitely many rows and columns therefore changes the bivariate series by a rational function. If the remaining infinite coefficient matrix had finite rank $r$, choose $r$ rows and $r$ columns giving an invertible matrix $B$. The coefficient matrix is exactly the product of the chosen columns, $B^{-1}$, and the chosen rows. As their generating functions are rational, its bivariate generating function would also be rational. This contradicts (4). Every deep tail therefore has infinite rank. Since all its entries have total degree $4\bmod M$, the matrix is the direct sum of $M$ residue pairs of row and column indices. At least one such block has infinite rank. Selecting a nonsingular $N$-minor in that block takes entries of the unprojected (1) itself, because every selected total weight already lies in the required residue class. The integral normalized entries before reduction are $e^{i+j-4}a_{ij}$. Taking determinants proves (2).

**A fixed Möbius denominator.** Put $\eta=c(c_q e)^2$, so $|\eta|<1$. On (5), $Y(y),Y(z)$ are bounded, and $Y'(z)$ is a unit, by its reduction $F'(z)$. Put
$$
 W'=\frac{Y(z)}{1-\eta Y(y)(Y(y)+Y(z))}.
$$
There is an analytic $z'\equiv z$ modulo the maximal ideal with $Y(z')=W'$. Indeed $W'-Y(z)$ is strictly small, and the Taylor Hasse coefficients for $Y(z+v)$ are integral on (5) for $\lVert v\rVert<1$. This follows directly from the quotient of integral Tate series defining $Y$ and the unit denominator there. Newton iteration from $z$ converges because its derivative stays a unit and the error is squared at every step. The result still has $1-\tilde a(z')^M$ a unit and fixes the origin. The map $(y,z)\mapsto(y,z')$ induces the identity on the special fibre and is dominant, so meromorphic pullback exists. Directly,
$$
 \frac{Y(y)+Y(z')}{1+\eta Y(y)Y(z')}=Y(y)+Y(z).
$$
A continuation of the Möbius germ on (5) would therefore continue the additive one. This proof uses no rotation invariance of the Möbius denominator. The obstruction concerns simultaneous continuation at the two independent Gauss directions. It is compatible with the one-variable continuation results for $K_b$ and imposes no change on the original local Selmer conditions.


## An effective rectangular window

This supplements the bivariate inert-shell calculation and uses its notation. The coordinate $s$ is R70's tame-linear Gross–Hopkins coordinate. The following finite bound applies to the actual coefficients $a_{ij}=[s^it^j]K_b(u(s)+u(t))$ before the angular projection. Fix a residue $0\le r<M=q+1$ and $N\ge1$. Put $j_s=r+(s-1)M$ for $1\le s\le N$, $L=j_N$ and
$$
 D_q(L)=(2M-1)L+M+4+M\lfloor L/(q-1)\rfloor.
$$
There are $0\le i_1<\cdots<i_N\le D_q(L)$ congruent to $4-r\bmod M$ for which
$$
 v_q\det(a_{i_tj_s})=\bigl(4N-\textstyle\sum i_t-\sum j_s\bigr)/M .
 \tag{1}
$$
In particular every fixed column residue works, and these prescribed columns start at their first nonnegative representative. Before splitting the normalized reduction into $M$ individual angular blocks, all $L+1$ columns through $L$ are independent on the rows $0,\ldots,D_q(L)$.

Put $w=F(z)$, $x=F^{-1}(F(y)+w)$ with $x(y,0)=y$, and $B_n(y)=[w^n]C x^4(1-a x^M)$. These coefficients are polynomials. Indeed, at $x=y+v$,
$$
 w=F(y+v)-F(y)=\frac{v(1+a y(y+v)v^{q-1})}
 {(1-a y^M)(1-a(y+v)^M)},\qquad
 \frac{dw}{dv}=\frac{1}{(1-a(y+v)^M)^2}.
$$
Formal substitution in the residue $C\,\mathrm{Res}_{w=0}x^4(1-a x^M)w^{-n-1}dw$ therefore gives
$$
 B_n(y)=C(1-a y^M)^{n+1}[v^n]\,
 \frac{(y+v)^4(1-a(y+v)^M)^n}{(1+a y(y+v)v^{q-1})^{n+1}} .
 \tag{2}
$$
This residue identity holds in all characteristics. For example it follows from the integral change-of-variable identity for an invertible formal parameter over a torsion-free universal coefficient ring and reduction. No division by $n$ is required. Expanding the denominator uses only powers $k\le\lfloor n/(q-1)\rfloor$. Its $k$-th term supplies $y^k(y+v)^k v^{(q-1)k}$. Including all numerator factors, the largest possible degree in $y$ after extracting $v^n$ is $(2M-1)n+M+4+Mk$. This proves $\deg B_n\le D_q(n)$.

At any root $y_0$ of $1-a y^M=0$, $h=1/F(y)$ is a simple local parameter and $y=\phi(h)$, $\phi(0)=y_0\ne0$. Write $Cx^4(1-a x^M)=C x^5/F(x)$. In a neighborhood of that root, the branch $x(y,0)=y$ is exactly
$$
 x=\phi\!\left(\frac{h}{1+wh}\right).
$$
The identity follows by substitution and uniqueness of the local inverse. Thus
$$
 B_n(y)=(-1)^n C y_0^5 h^{n+1}+O(h^{n+2}).
 \tag{3}
$$
In particular all $B_0,\ldots,B_L$ have distinct orders at $y_0$ and are independent. Replacing $w$ by $F(z)=z+O(z^{M+1})$ is a unitriangular change among these first $L+1$ columns; it acts separately on each class modulo $M$. The degrees stay within $D_q(L)$, so the finite matrix on that many rows already has full column rank. For the prescribed column class $r$, the rows on which it may be nonzero all satisfy $i\equiv4-r\bmod M$. Select $N$ independent rows from that block. The coefficients are precisely the reductions of $e^{i+j-4}a_{ij}$ from the original, unprojected $K_b$, since every selected total degree is $4\bmod M$. This proves (1).

The column congruence, row indices and bound depend on $q$; (1) concerns local minors of an explicit rectangle. It gives neither a simultaneous nonzero minor for several primes nor an estimate for their combined contribution to the same initial principal Hankel determinant.


## Registered inputs and limits

The original Hodge and tame-linear Gross–Hopkins coordinates, normalized first Newton edges, and original coefficient-unit input are the registered R70/R72 constructions, not a replacement formal group. The fixed scalar is [R97](R97-supplement-one-fixed-fourth-order-scalar-and-its-uncovered-cost.md), commit `295330a26fd71d5a42b435b6d23d7da185287eff`. The actual initial Hankel determinant and its eight direction-place credit are [R98 Hankel](R98-supplement-one-actual-hankel-minor-and-the-direction-credit.md), commit `caef32b1b5de1616ad052935ea0e1373f95f8452`. The local full-rank rectangles here need not select the same minor at different primes. Neither the obstruction nor the rectangle bound supplies nonvanishing of either original principal Mellin derivative or finiteness of a usual primary Tate–Shafarevich group.
