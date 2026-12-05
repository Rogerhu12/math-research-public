# R1161 — The exact inert coefficient content of the original theta Toda polynomials at every size

**已证明，中间结果。** 根与专职 global 已分别完整核查；内容因子和指定特化的额外整除分开计。

Fix a prime $p>17$ inert in $\mathbf Q(\sqrt{-3})$, set $Q=p^2$, and use one of the three actual sections of [R307](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md) on $E:y^2=x^3+17$. Absorb the factor $7$ of [R1149](R1149-short-integral-moments-and-exact-toda-for-the-original-entire-theta.md) into $U=\sigma^{34}f(x)$, and let $A_N(f)=\sigma^{-34N}\det(U^{(i+j)})_{0\le i,j<N}$. Define
$$
 B(i)=\sum_{a\ge1}\left\lfloor i/p^{2a}\right\rfloor,\quad
 L(i)=\sum_{a\ge0}\left\lfloor i/p^{2a+1}\right\rfloor,\quad
 e_N=2\sum_{i<N}B(i).
$$
Then for every $N\ge0$,
$$
 \boxed{v_p(\operatorname{cont} A_N(f))=e_N.}                 \tag{1}
$$
Put $T_N=p^{-e_N}A_N(f)\bmod p$ in $\mathbf F_p(E)$, with $T_0=1$. For $g\in\mathbf F_p(E)$ set $\mathcal A_r(g)=\det((D+34\zeta)^{i+j}g)_{i,j<r}$, $\mathcal A_0=1$, where $Dx=2y$, $Dy=3x^2$, and $D\zeta=-x$. There is also a reduction formula on every full interval:
$$
 T_{mQ+r}=(-1)^m T_m^Q\,\mathcal A_r(T_{m+1}/T_m)
       \qquad (m\ge0,\ 0\le r\le Q).                         \tag{2}
$$
The functions $\mathcal A_r$ on the right are formed in characteristic $p$ before any further normalization. The result concerns the coefficient content. A prescribed nonzero specialization may have additional divisibility.

## 1. The translated kernel and its low coefficients

Use the torsion translation of [R1158](R1158-the-exact-inert-content-at-every-even-digit-length.md). Namely, for a lift $P$ of any geometric residue point away from $O$ and $\operatorname{div}(f)$, its prime-to-$p$ order $n$ gives a normalized section $V(0)=1$ for which
$$
 A_N(f)(x(P))=f(P)^N n^{-N(N-1)}
       \det(V^{(i+j)}(0))_{i,j<N}.                             \tag{3}
$$
The coefficients are over a finite unramified extension. Recall its construction: $V(z)=e^{-34\eta(nz_P)z}U(z_P+nz)/U(z_P)$ represents the line bundle $\mathcal O(34n^2[O])$ with integral coefficients in its Weierstrass basis. The section has a unit leading value at $O$ by the good reduction of $P$ and of the original translated line bundle. The exponential gauge preserves all consecutive derivative determinants and the factor $n^{N(N-1)}$ in (3) comes from the change in argument.

Set $h=p+1$, $D_0=34n^2$, $c_0=[z^h]\log(\sigma/z)$ and $\kappa=hD_0c_0$. Thus $c=\overline{p\kappa}\in\mathbf F_p^\times$; the coefficient $c_0$ is on the original rational $E_{17}$. After removing the two separate axial factors $\exp(D_0c_0 z^h)$ and $\exp(D_0c_0 w^h)$, the kernel $V(z+w)$ is
$$
 \exp(\kappa(z^p w+zw^p))\,H(z,w),\qquad H(0,0)=1,\qquad
 v_p(H_{ij})\ge-\lfloor(i+j)/(2p)\rfloor .                    \tag{4}
$$
This is R1158, Section 2, using [R301](R301-jzero-inert-analytic-half-factor-and-exact-first-denominator.md). We also need that $H_{ij}$ is integral whenever $i+j<4p$. In fact this holds for $i+j<6p$. The coefficients of $X=z^2x$ and $Y=-z^3y$ up to that degree are integral by the height-two bound for $X$ and $Y^2=X^3+17z^6$. In the positive degrees $m<6p$ of $\log(\sigma/z)$ one has $6\mid m$ and the possible denominator in $[z^m]\log(\sigma/z)=-[z^m]X/(m(m-1))$ only contains $p$ at $m=p+1$. After deleting that term, the logarithm is integral in the stated range and has order at least six. Its exponential is integral through degree $6p-1$ because only powers below $p$ can contribute. The polynomial factors $z^{D_0}x^a y^b$ in the normalized Weierstrass expression have integral series in that range since $2a+3b\le D_0$. Finally, the remaining mixed terms from $(z+w)^h$ have integral coefficients in the exponent and total degree $h$, so their exponential also remains integral through degree $6p-1$. This proves the additional assertion in (4).

## 2. The integral coefficient ring and the entire reduced kernel

Normalize each coefficient of bidegree $(i,j)$ by multiplying by $p^{L(i)+L(j)}$. As $L$ is superadditive, arrays integral in this normalization form a degree-complete ring. Its univariate reduction has a first variable $X$, corresponding to $z$, with $X^p=0$, and further variables $u_j$, $j\ge1$, corresponding to $z^{p^{2j-1}}/p^{L(p^{2j-1})}$, with $u_j^Q=0$. To see this, use the basis $z^i/p^{L(i)}$ and expand $i$ in one initial base-$p$ digit followed by base-$Q$ digits. In this expression $L$ is additive over its digits. Reaching the limit of any one digit adds at least one power of $p$ in the multiplication of basis monomials. Thus reduction gives exactly the stated truncated rings. For the column variable use $Y,v_j$. All infinite products or series below are degreewise.

In this ring $H$ reduces to an actual polynomial $h_0(X,Y)$ of degrees $<p$ in each variable. Indeed for $i+j<4p$ use the integrality just proved; multiplying by $p^{L(i)+L(j)}$ gives zero in the residue field if $i\ge p$ or $j\ge p$. For $i+j\ge4p$ put $b=\lfloor(i+j)/p\rfloor$. Since $L(i)+L(j)\ge b-1>\lfloor(i+j)/(2p)\rfloor$, (4) gives strict positivity. In particular $h_0(0,0)=1$.

For a pure term of the exponential write $i=pa+b$, $j=a+pb$, with coefficient $\kappa^{a+b}/(a!b!)$. These $a,b$ are uniquely determined when they exist. Since $L(pa)=a+B(a)$ and $L(a)+B(a)=v_p(a!)$, superadditivity proves integrality of the normalized pure kernel. To identify its reduction, denote by $x_e$ the variable of degree $p^e$: $x_0=X$, $x_{2j-1}=u_j$ and $x_{2j}=u_j^p$ for $j\ge1$; use $y_e$ on the other side. Put $E(Z)=\sum_{k=0}^{p-1} Z^k/k!$ and $c_e=(-1)^e c$. The entire normalized kernel reduces to
$$
 \mathcal K=h_0(X,Y)
 \prod_{e\ge0}E(c_e x_{e+1}y_e)\,E(c_e x_e y_{e+1}).         \tag{5}
$$
Indeed, expanding the base-$p$ digits of $a,b$, the unit part of $a!$ is $(-1)^{v_p(a!)}\prod a_e!\bmod p$, and likewise for $b!$. The digit of weight $p^e$ therefore contributes $\bar{(p\kappa)}^{p^e}(-1)^{(p^e-1)/(p-1)}=(-1)^e c$. Products carrying across a truncated boundary acquire an extra power of $p$ and vanish. Carries internal to a base-$Q$ digit remain ordinary powers, exactly as in the actual coefficient ring. This proves (5), including all surviving carries.

Write $D_N$ for the first $N$ coefficient determinant of (5) at this chosen $P$, with $D_0=1$ in determinant subscripts. Before reduction the same normalized determinant is integral at every such lift. The axial factors removed before normalization preserve the ordinary coefficient determinant, even though they need not be integral in this normalization separately. The raw derivatives in (3) restore the two factorials in each row and column. Since $v_p(i!)=L(i)+B(i)$, we obtain $v_p(A_N(x(P)))\ge e_N$ for all these lifts. They include all but finitely many residue points on $E(\overline{\mathbf F}_p)$. A primitive coefficient polynomial is nonzero at some such point, proving $v_p(\operatorname{cont}A_N)\ge e_N$ for all $N$. With $i!_* =i!/p^{v_p(i!)}$ the residue form of (3) is
$$
 T_N(x(P))=\bar f(P)^N\bar n^{-N(N-1)}
             \left(\prod_{i<N}\overline{i!_*}^{\,2}\right) D_N .\tag{6}
$$

## 3. A complete block reappears with two fewer digits

Write $u=u_1$, $v=v_1$, $S=u^p$, $T=v^p$, so $S^p=T^p=0$. In the two copies of the coefficient ring make the separate substitutions $X\mapsto X+S$, $Y\mapsto Y+T$. They respect the truncations, have inverses, and are triangular with diagonal one on arrays in increasing physical degree: each replacement of a factor of degree one by $S$ or $T$ increases its degree by $Q-1$. Every first square determinant is therefore preserved.

In (5) the four factors incident with $u,v$ and the first two edges were
$$
 E(cuY)E(cXv)E(-cuT)E(-cSv).
$$
After substitution the ratio
$$
 \frac{E(cu(Y+T))E(-cuT)}{E(cuY)}
$$
depends on $u$ only through $S=u^p$. In fact the derivative in $u$ of this ratio is zero: $E(uA)'=A E(uA)$ when $A^p=0$, and all three relevant $A$ have this property. In $k[u]/u^{p^2}$ the kernel of $\partial_u$ consists exactly of the polynomials in $u^p$, with the same assertion over the other independent truncated variables. At $Y=0$ the ratio is one because $E(a)E(-a)=1$ for $a^p=0$. The second pair yields the symmetric factor, depending on $v$ only through $T$ and equal to one at $X=0$. Consequently the transformed kernel is
$$
 E(cuY) E(cXv)\, J(X,Y;S,T,u_2,v_2,\ldots),
$$
where the specialization $J(0,0;S,T,u_2,v_2,\ldots)$ is precisely (5) with its first two digits removed. Its low factor is $h_0(S,T)$ and its remaining edge constants satisfy $c_{e+2}=c_e$. Replacing the degree-$Q$ variables $S,T$ by degree-one variables reidentifies this tail with the same kernel $\mathcal K$.

For a physical row write its first two digits as $a+pb$, $0\le a,b<p$, with the remaining digits indexing a tail row. Write $d+pe$ for a column. Relative to the basis $X^a u^b$ times tail monomials in $S,u_2,\ldots$, its entry can be nonzero only if $a\ge e$ and $d\ge b$. In detail, all the low powers $u^b,v^e$ must come respectively from the two displayed $E$ factors, giving the scalar $c^{b+e}/(b!e!)$ and leaving the coefficient $[X^{a-e}Y^{d-b}]J$. Group rows by $(a,b)$ and columns by the swapped labels $(e,d)$. Any total ordering extending $a$ increasing and $b$ decreasing makes the full low-label matrix block triangular. For $N=mQ$ each of the $Q$ diagonal blocks is the first $m$ square of the identical tail, times the label scalar $c^{a+b}/(a!b!)$. For $N=mQ+1$ only the label $(0,0)$ has one more tail row and column, hence its block is the first $m+1$ square instead; its label scalar is one. The ratio of the permutation signs for these two reorderings is unchanged: the added physical row and column have the same low label $(0,0)$, which is fixed by the digit swap, and moving them to their block crosses the same number of row and column positions modulo two. Equivalently, digit-swap on all complete low labels is a permutation of the first $mQ$ indices whose extension fixes the added index, and subsequently one makes simultaneous row and column reorderings. It follows, whenever the denominators are nonzero, that
$$
                       \frac{D_{mQ+1}}{D_{mQ}}=\frac{D_{m+1}}{D_m}.
                                                                    \tag{7}
$$
This is an identity of coefficient determinants at the *same* translated point.

The unit parts satisfy $\overline{(mQ)!_*}=\overline{m!_*}$, since stripping two base-$p$ digits gives the sign $(-1)^{mp+m}=1$. Also $n^{2m(Q-1)}\equiv1\bmod p$. Therefore (6) and (7) imply
$$
                   \frac{T_{mQ+1}}{T_{mQ}}=\frac{T_{m+1}}{T_m}
 \tag{8}
$$
as rational functions whenever $T_{mQ},T_m,T_{m+1}$ are nonzero. Indeed one can exclude the finitely many further residue fibers where one of those three polynomials vanishes. Formula (6) verifies every denominator there, (7) applies, and the remaining points are Zariski dense.

## 4. Toda fills every intervening order

For any $g\ne0$ in $\mathbf F_p(E)$, R1151, Section 2, gives
$$
       \mathcal A_r(g)\ne0\quad(0\le r\le Q),\qquad
       \mathcal A_Q(g)=-g^Q.                                   \tag{9}
$$
Here are the details for a rational seed. Work in $K(\zeta)$ with $K=\mathbf F_p(E)$. By R1151, $D^p=\eta\partial_\zeta$, $\eta\in\mathbf F_p^\times$. For $T=D+34\zeta$ one has $T^p=\eta\partial_\zeta+B_0$, $B_0=34(\zeta^p-D^{p-2}x)$, $C=DB_0=34\eta\ne0$. Since $\partial_\zeta g=0$ and $[\partial_\zeta,T]=34$, the $K(\zeta)$-linear functional $\ell(Y^j)=T^j g$ satisfies $\ell((Y^p-B_0)b)=C\ell(\partial_Y b)$. This uses no regularity or coefficient assumption on $g$ beyond $g\in K$. Repeated use of this identity in the monic basis $Y^b(Y^p-B_0)^k$, $0\le b,k<p$, makes the Gram entries vanish when the two $k$ indices sum to at least $p$. When they sum to $p-1$, the two $b$ indices must also sum to $p-1$, since a higher falling factorial crosses $p$. The surviving entry is $C^{p-1}(p-1)!g=-g$. Double reversal has sign $(-1)^{Q(Q-1)/2}=1$ since $p$ is odd and $Q\equiv1\bmod8$. This yields $\mathcal A_Q(g)=-g^Q$. If a prefix were dependent over $\ker D\subset K(\zeta)$, choose a relation with last coefficient one. The operator $T$ is linear over $\ker D$, so the span of that proper prefix would contain its next $T$-iterate and then all subsequent iterates, contradicting the nonzero full determinant. The ordinary $D$-Wronskian on the prefix equals its $T$-Wronskian by monic triangular row change. Over any differential field, including this one in characteristic $p$, such a Wronskian is nonzero for functions independent over $\ker D$. For completeness, division of all columns by the first nonzero function yields, by the product rule, a determinant with first column $1,D1,\ldots$. A vanishing minor then gives a relation with constant coefficients among the derivatives of the remaining ratios by induction on the size. The same linear combination of the ratios lies in $\ker D$, a dependence among the original functions. Translation $\zeta\mapsto\zeta+t$ shows that every $\mathcal A_r(g)$ belongs to $\mathbf F_p(E)$: for this assertion use an independent indeterminate constant $t$, so invariance gives literal independence of $\zeta$ even in characteristic $p$. The monic differential Hankel identity is
$$
 \mathcal A_{r+1}(g)\mathcal A_{r-1}(g)
   =\mathcal A_r(g) D^2\mathcal A_r(g)
       -(D\mathcal A_r(g))^2-34r x\mathcal A_r(g)^2.
 \tag{10}
$$
It follows from the integral jet determinant identity of R1149 by differential specialization, or by the same Desnanot–Jacobi expansion with $T=D+34\zeta$.

The first interval $0\le r\le Q$ in (2) follows from (9), since $e_r=0$ there. Induct on the complete intervals. Suppose the interval through $mQ$ is proved and $m\ge1$. We already have $T_{mQ}=(-1)^m T_m^Q\ne0$ and $T_{m+1},T_m\ne0$ because $m+1\le mQ$. By (8), the new first ratio is $g=T_{m+1}/T_m\ne0$. For $0\le r<Q$, $B(mQ+r)=m+B(m)$, so $e_N$ has constant first difference from $N=mQ$ through $N=(m+1)Q$. The integral Toda recurrence divides by these exact powers of $p$ with no residual factors at each interior index. Modulo $p$, $mQ+r=r$, and $D(T_{mQ})=0$ because it is a $Q$-th power times a scalar. Dividing the reduced recurrence by $T_{mQ}^2$ now gives precisely (10), with initial terms $1,g$. Induction in the field $\mathbf F_p(E)$ uses the nonzero previous terms in (9), yielding $T_{mQ+r}=T_{mQ}\mathcal A_r(g)$ throughout. At $r=Q$ this gives $T_{(m+1)Q}=(-1)^{m+1}T_{m+1}^Q$, the next endpoint. This proves (2) and all nonvanishings in (1).
