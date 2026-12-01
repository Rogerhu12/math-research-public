# The full residual mixed-weight symbol on the actual two-step isogeny tree of the original curve

**2026-12-01 后续结论。** [原完整局部行](R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md) 已证明本篇最终指定完整树和 $\Phi_p(C_p)$ 对每个充分大的惰素数都模 $p$ 为零。逐路径、逐多项式的完整树比较仍成立；单条边或单个矩非零不能改变这项已证明的全和消失。

**已证明。** 在同一原级、同一超奇异研究素下，权 $p+3$ 模符号的完整剩余函数可逐多项式、逐路径从 $E_{137}$ 的权二模符号恢复。公式只用原路径的值、每条第一层边下全部 $p$ 个真实第二层同源的首矩，及一个显式的固定归一。应用于原绕行数的整除 $p$ 链，就得到混合临界系数的首位。此公式保留所有首旗、次旗及原 $137$ 扭定标，不断言相应完整数值已知非零。

Use the notation and polynomial conventions of [the primitive winding comparison](R1082-a-primitive-integral-winding-and-its-single-forced-factor-in-the-mixed-supersingular-value.md). Thus $E=E_{137}$, $N=32\cdot137^2$, $p\equiv3\bmod4$ is sufficiently large, $k=\mathbf F_p$, $F_p=\theta(\psi_{137}^{p+2})$ and $\Gamma=\Gamma_0(N)$. For $g\in\mathrm{GL}_2(k)$ act on polynomial arguments by
$$
 \rho(g)P(v)=P(\operatorname{adj}(g)v).
$$
Let $h$ be the original primitive weight-two plus modular symbol of $E$ reduced in $k$. Write $D$ for a rational cusp path. Let $h_v(D)$ be its pullback by the actual $p$-isogeny marked by the vertex $v$ of the Bruhat–Tits tree; write $h(D)$ at the root. Equivalently choose $g_v\in\mathrm{GL}_2^+(\mathbf Q)$ carrying $v$ to the standard root at $p$, integral invertible in $K_0(N)$ away from $p$, and take $h_v(D)=h(g_vD)$. Here we use the hyperbolic action on paths, and scalar matrices have no effect. Such representatives are the usual matrices for the cyclic isogeny cosets: an index $p^j$ lattice with cyclic quotient can be represented by an integer matrix of determinant $p^j$, and its left basis can be adjusted in $\mathrm{SL}_2(\mathbf Z)$ to fulfill the level structure modulo $N$ by Chinese remaindering. Any two representatives for a vertex yield the same original period. Weight-two pullback along $g$ has the factor $\det(g)/(cz+d)^2$, which is exactly the differential of the path substitution.

The first flags are $e\in\mathbf P^1(k)$. Use the actual Teichmüller lifts $v_a=(1,[a])$, $w_a=(0,1)$ for $a\in k$, and $v_\infty=(0,1)$, $w_\infty=(1,0)$. The $p$ forward second flags over $e$ are the lines through $v_e+pk w_e$ modulo $p^2$, with the summation variable $k$ in this expression ranging over $\mathbf F_p$. To avoid ambiguity write $h_{e,j}$ for the flag with second index $j$. Put
$$
 M_e(D)=\sum_{j\in\mathbf F_p} j\,h_{e,j}(D),\qquad
 Q_P(v)=\sum_{e\in\mathbf P^1(k)} P(\bar v_e)\det(\bar v_e,v)^{p-3}.
$$
Both finite sums are unnormalized. For every $P\in k[X,Y]_{p+1}$ define
$$
 \begin{split}
 \mathcal B(D,P)={}&
 \frac{[X^pY]P-[XY^p]P}{2}\,h(D)\\
 &+\sum_e Q_P(\bar v_e)\det(\bar v_e,\bar w_e)\,M_e(D).
 \end{split}                                                       \tag{1}
$$
Then $\mathcal B$ is precisely the residual high modular symbol normalized by
$\mathcal B(D,X^pY-XY^p)=h(D)$. In particular for the high primitive generator $\Phi_p$ taking value $1$ on the $136$-term chain $W_\chi$,
$$
                \bar\Phi_p=\mathcal B/\mathcal B(W_\chi).
 \tag{2}
$$
The denominator in (2) is $\frac12\sum_{a=1}^{136}\chi(a)h(\{a/137,\infty\})$, a unit by the fixed rank-zero twist. There is no power of $p$ in either coordinate of (1).

### Construction before evaluating any modular symbol

Put $K=\mathrm{GL}_2(\mathbf Z_p)$. First work in the abstract $k$-space with a symbol $H$ for the root, generators $[e,j]$ for all second flags and the sole relations $\sum_j[e,j]=-H$ for each $e$. The group $K$ permutes the flags and fixes $H$. These relations hold after substitution of the actual $h,H$: the full $T_p$ sum at each first neighbor equals $a_p(E)h_e=0$, and its reverse edge contributes $h$. They do not require a relation between unrelated branches.

Each second fiber is an affine line over the tangent space $T_e$ at the first flag. Given a family $\lambda_e\in T_e^*$ form
$$
 \mathfrak M(\lambda)=\sum_{e,j}\lambda_e(jw_e)[e,j]
$$
where the tangent coordinate uses the lift of $v_e$; changing the chosen origin in that fiber changes the expression by a multiple of $H$. Modulo $kH$ the map from all these linear forms is injective because the sole fiber relations involve constant functions. Restrict it to the families
$$
 \lambda_{Q,e}(\dot v)=Q(v_e)\det(v_e,\dot v),\qquad
              Q\in k[X,Y]_{p-3}.
$$
Here $\dot v$ represents the displacement of $v_e$ and can be changed by a multiple of $v_e$. Rescaling both $v_e$ and $\dot v$ does not change the expression since the total homogeneous degree is $p-1$. The families form a $p-2$ dimensional space by injectivity of evaluation in degree $p-3$. An element $1+pA$ translates each fiber by the vector field $\dot v=Av_e$. Its effect on $\mathfrak M(\lambda_Q)$ is a multiple of $H$ with coefficient $\sum_e Q(v_e)\det(v_e,Av_e)=0$. Indeed the polynomial has degree $p-1$ and its sum over the projective lines vanishes: use $(1,a)$ and $(0,1)$ to sum individual monomials. Thus the span $\mathcal V$ of $H$ and these moments factors through $\mathrm{GL}_2(k)$.

The tangent-form convention gives $g\lambda_Q=\lambda_{(\det g)^{-1}Q\circ g^{-1}}$. Consequently the determinant twist of this span has an exact sequence of $k[\mathrm{GL}_2(k)]$-modules
$$
 0\longrightarrow \det kH\longrightarrow \mathcal V\otimes\det
  \longrightarrow \sigma\longrightarrow0,\qquad
 \sigma=\operatorname{Sym}^{p-3}V_{\rm std}\otimes\det^2 ,
 \tag{3}
$$
where the quotient can equally be written as ordinary polynomials $Q$ of degree $p-3$ transforming by $Q\circ g^{-1}$. To check nonsplitting, take $u=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$. It acts by $a\mapsto a+1$ on finite first flags, and the lift from $a$ contributes the carry $c_a=([a]+1-[a+1])/p\bmod p$. For $\mathfrak M_a=\sum_j j[a,j]$ this gives $u\mathfrak M_a=\mathfrak M_{a+1}+c_a H$. Their carries sum to $1$ by telescoping. The constant finite moment with zero infinity component therefore has $(u-1)\sum_a\mathfrak M_a=H$, although its class modulo $H$ is $u$-fixed. This proves nonsplitting on the cyclic subgroup generated by $u$.

On the polynomial side divide $k[X,Y]_{p+1}$ by the three-dimensional subspace
$$
 A=\langle X^{p+1},\,X^pY+XY^p,\,Y^{p+1}\rangle .
$$
The resulting module has an extension of the same $\sigma$ by $kD_0=\det$, $D_0=X^pY-XY^p$. The explicit quotient map is $P\mapsto Q_P$ defined above. Rescaling each $\bar v_e$ in its defining sum leaves a term unchanged by degree $2p-2$, and direct substitution gives $Q_{\rho(g)P}(v)=Q_P(g^{-1}v)$. Its kernel contains $V^{(p)}\otimes V$ by the same projective summation in degree $p-1$ on the reduced polynomial values. The map is onto: the values of $P$ run over all functions on the chosen line representatives (modulo the Dickson kernel), and the pure powers of the determinants span all degree $p-3$ polynomials over $k$. The kernel therefore has dimension four. The extension is nonsplit: any retraction to $kD_0$ would yield a $\det$-linear functional on the full polynomial module. The diagonal torus allows such a functional to be supported only at $X^pY$ and $XY^p$. Applying the upper and lower unipotents to $X^{p-1}Y^2$ and $X^2Y^{p-1}$ forces both coefficients to vanish, since $2$ is a unit.

For completeness the extensions determine an isomorphism over $k$, without an unverified integral lifting assertion. Restriction of the relevant $\operatorname{Ext}^1$ to the unipotent cyclic subgroup $\langle u\rangle$ is injective: identify it with $H^1$ of the Hom module and apply corestriction, as $[\mathrm{GL}_2(k):\langle u\rangle]$ is prime to $p$. On this cyclic group $\sigma$ is one Jordan string of length $p-2$ (translate degree $p-3$ polynomials; successive finite differences have nonzero leading coefficient). The group $\operatorname{Ext}^1_{k[\langle u\rangle]}(\sigma,k)$ has dimension one by its cyclic free resolution. Both extensions above being nonzero, an isomorphism exists after a scalar adjustment; it is unique when $D_0$ is sent to $H$, since $\sigma$ is absolutely irreducible, differs from $\det$, and the extension is nonsplit.

We identify every coefficient of this isomorphism. Its quotient is a scalar multiple of $P\mapsto Q_P$. For $P=X^{p-1}Y^2$, one has $Q_P=-X^{p-3}$ (the sum of $a^{p-1}$ equals $-1$), while $(\rho(u)-1)P=-D_0\bmod A$. The fiber carry computed above therefore fixes the scalar to $1$. Subtracting the corresponding $\mathfrak M(\lambda_{Q_P})$ leaves an $H$-coordinate. For diagonal Teichmüller lifts, all first flag origins go to the corresponding origins with no affine translation in the second coordinate. Thus this coordinate is a $\det$-equivariant linear functional on the diagonal torus, supported only on the two monomials $X^pY,XY^p$. It vanishes on their symmetric sum and takes value $1$ on $D_0$. These conditions give exactly the first term of (1). This proof fixes the Teichmüller origins, affine orientation at infinity and determinant twist together.

### The actual global symbol

Substitute $h(D),h_{e,j}(D)$ in the resulting linear combination of abstract flags. On $\Gamma$ the determinant is $1$, proving that (1) satisfies the genuine path equivariance, in addition to additivity on adjacent paths. For a good prime $\ell\nmid Np$, write $g_i$ for the complete degree-$\ell$ Hecke coset representatives. The high symbol acts on each summand by $(D,P)\mapsto(g_iD,\rho(g_i)P)$. The local formula sends the polynomial coefficient to $\ell$ times the $g_i$-translate on flags. For each vertex $v$ the sum $\sum_i h_{g_i v}(g_iD)$ is exactly $a_\ell(E)h_v(D)$. Indeed at $p$ the product $g_{g_i v} g_i g_v^{-1}$ preserves the root, with harmless rational scalar if necessary. At $\ell$ the left multiplier is a unit and the fixed right multiplier permutes the complete $\ell+1$ cosets. At every other prime the actual level is preserved. This is the usual commutation of the two relatively prime isogeny correspondences, with all $\ell$-subgroups counted. It yields the eigenvalue $\ell a_\ell(E)$ for (1). The determinant carries the low plus sign into the required high minus sign. Since the value at $D_0$ is the nonzero primitive $h$, the residual single-line theorem for the full high symbol gives (2).

For the actual fixed-path divided chain $C_p$ of the winding comparison, evaluation of its entire Fermat polynomials in (1), followed by the single unit normalization (2), gives $\Phi_p(W_0)/p\bmod p$. In particular this is an explicit integral comparison between the complete original weight-two tree and the specified mixed critical test, including the weight-two level-$137$ data already present in $h$ and in the full quadratic normalization. Nonzero individual second neighbors or a nonzero moment at one path do not determine this final finite sum.