# One Fricke return at level 32 gives a fixed scalar Manin relation and explicit angular kernels for the mixed value of the 137 twist

**2026-12-01 后续结论。** [原完整局部行](R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md) 已证明本篇指定的完整角向和在每个充分大的惰素数处模 $p$ 为零。因此原来此阶的单位判据没有适用素数。真实 Fricke 因子、全部端旗和固定路径公式保持有效，后续研究转到更高的完整读数。

**已证明。** 把 $137$ 扭移到实际 $136$ 条绕行路径后，低权对称分量由单个 Fricke 对应严格消掉，反对称分量是 $X_0(32)$ 上本就为零的一条固定权二整路径链。其高权首差因子模 $p$ 为 $2$。原混合临界值的单位判据因此只用这条固定普通 Manin 关系、$E_1$ 真二步同源与下面的有理 Cauchy 核。三个特殊首旗及原级 $137$ 的全部相位均保留。该最终数列在本阶的剩余值现由后续结论证明恒为零。

Let $d=137$, $\chi=(\cdot/d)$, $\Gamma=\Gamma_0(32)$, $D_a=\{a/d,\infty\}$, $L_a=X-(a/d)Y$ and $D_0=X^pY-XY^p$. The index $a$ runs over one complete reduced set modulo $d$. We use a bar on a complex path for conjugation only when required, taking the full even quadratic sum below. Set $F_p=\theta(\psi_1^{p+2})$ at level $32$, for all sufficiently large $p\equiv3\bmod4$. Use the full dual-polynomial symbol and $\rho(g)P(v)=P(\operatorname{adj}(g)v)$ conventions of the [primitive winding comparison](R1082-a-primitive-integral-winding-and-its-single-forced-factor-in-the-mixed-supersingular-value.md).

Work now at level $32$ with the weight-two symbol $h$ of $E_1:y^2=x^3-x$. In this copy the primitive high symbol can be normalized by its unit on $W=\{0,\infty\}\otimes X^pY$. Indeed the same residual-representation proof applies with $d=1$, and its restriction to $D_0$ is the low weight-two symbol. The determinant component of $X^pY$ is $D_0/2$ and $L(E_1,1)/\Omega_1=1/4$. Write $W_\chi=\sum_a\chi(a)D_a\otimes L_a^pY$. Its Mellin integral is $\tau(\chi)$ times the primitive $L(\bar\psi_{137}^{\,p+2},p+1)$: the untwisted form has conductor prime to $137$, and twisting its coefficients now gives precisely the primitive $137$ twist. By the rank-zero comparison of the preceding winding result,
$$
          v_p(\Phi_p(W_\chi))=1+v_p([z^p]K_{137}(z)).
 \tag{1}
$$
The fixed $\sqrt{137}$ period ratio and quadratic Gauss sum are $p$-units. The local tree formula [for every polynomial](R1082-the-entire-mixed-weight-symbol-on-the-actual-two-step-isogeny-tree.md) applies here with $h$ at level $32$. Denote it by $\mathcal B$. In this normalization $\bar\Phi_p=\mathcal B/\mathcal B(W)$, where $\mathcal B(W)=h(\{0,\infty\})/2$.

### The exact involution and the one fixed filling

Let $J$ act on the paths and their polynomials by the matrix $w_{32}=\left(\begin{smallmatrix}0&-1\\32&0\end{smallmatrix}\right)$, divided by $32$. This is the normalized Fricke correspondence in degree two and the indicated rational multiple of the Fricke operator in degree $p+1$. It normalizes $\Gamma$. In the high space it acts on the primitive line by a scalar $j_p$ independent of the orientation of a signed modular symbol (the normalized real involution has eigenvalue $+1$ or $-1$ on the newform and its conjugate). Its reduction on the primitive line is $-1$. Indeed $D_0$ transforms by $\det$ in the residue, so division by $32$ gives precisely the weight-two Fricke on $h$. The Fricke eigenvalue of $E_1$ is $-1$ (also directly from $f=\eta(4z)^2\eta(8z)^2$). This proves $j_p\equiv-1\bmod p$ without identifying two characteristic-zero normalizations of different weights.

For each $a$ choose $b$ in the fixed representative set with $32ab\equiv-1\bmod d$. Put $A=(1+32ab)/d$ and $\gamma_a=\left(\begin{smallmatrix}A&b\\32a&d\end{smallmatrix}\right)\in\Gamma$. The matrix $\gamma_aw_{32}$ carries $(a/d,\infty)$ to $(\infty,b/d)$. On polynomial arguments its adjugate sends $L_a$ to $Y/d$ and $Y$ to $-32dL_b$. Here $\chi(b)=\chi(a)$ since $\chi(-32)=1$. The path reversal gives the exact high identity
$$
 J W_\chi=d^{1-p}\sum_b\chi(b)D_b\otimes Y^p L_b.
$$
Consequently for the actual antisymmetric chain
$$
 W_{\wedge,p}=\sum_a\chi(a)D_a\otimes (L_a^pY-Y^pL_a)
$$
one has
$$
 \Phi_p(W_{\wedge,p})=(1-d^{p-1}j_p)\Phi_p(W_\chi),
             \qquad 1-d^{p-1}j_p\equiv2\bmod p.
 \tag{2}
$$
These formulas keep the scale $d^{p-1}$ even though it is $1$ in the residue. In low tensor degree the same Fricke acts by $L_a\otimes Y\mapsto Y\otimes L_b$ after reversing the path. Thus the entire symmetric-square part of the $136$-term central chain is fixed, before any Hecke localization.

The fixed scalar chain $D_\chi=\sum_a\chi(a)D_a$ is zero in rational relative homology at level $32$. All $a/d$ represent the cusp $0$ because $\gcd(32,d)=1$, and the weights sum to zero, so it is absolute. It has plus sign by the even character. The absolute plus homology has dimension one since $X_0(32)$ has genus one. Integration against its unique normalized eigenform $f$ gives $\tau(\chi)L(E_{137},1)=0$ up to the nonzero complex period. Here the full original even winding is used. Thus the scalar chain is zero. Equivalently in the coinvariants of $\operatorname{Div}^0(\mathbf P^1(\mathbf Q))$ there is a finite rational expression
$$
 D_\chi=\sum_\nu c_\nu(\gamma_\nu D_\nu-D_\nu),\qquad \gamma_\nu\in\Gamma .
 \tag{3}
$$
Possible denominator constants are fixed once; equivalently clear them before choosing the presentation. This equivalence is the ordinary relative Manin-symbol presentation (rationally the cusp stabilizers contribute the ordinary relative cusp boundary). It may also be obtained by the tessellation of $\mathfrak H$ by ideal triangles. Only this scalar weight-two relation is required.

For constant linear forms $L=aX+bY$ put
$$
 U_L=\bigl(L^p-aX^p-bY^p\bigr)/p.
$$
It is coefficientwise integral at every sufficiently large $p$ by Fermat. In the actual high coinvariants
$$
 W_{\wedge,p}=p C_p,\qquad
 C_p=\sum_a\chi(a)D_a\otimes U_{L_a}Y+
       \sum_\nu c_\nu D_\nu\otimes
          \frac{\rho(\gamma_\nu^{-1})D_0-D_0}{p}.
 \tag{4}
$$
Indeed $L_a^pY-Y^pL_a=D_0+pU_{L_a}Y$ identically. In the other term apply (3) and the coinvariant relation $(\gamma D)\otimes P=D\otimes\rho(\gamma^{-1})P$. The Dickson polynomial is invariant under $\mathrm{SL}_2(k)$, so the displayed quotients are integral. If the two rows in the substitution $\rho(\gamma_\nu^{-1})$ are $L_1,L_2$, their determinant is $1$ and the last polynomial is precisely $U_{L_1}L_2-U_{L_2}L_1$, by expansion. In particular
$$
 \frac{\Phi_p(W_\chi)}p\bmod p
                  =\frac{\mathcal B(C_p)}{2\mathcal B(W)} .
 \tag{5}
$$
Different fillings (3) give the same actual value by (2)–(4). Unlike projection of an arbitrary path array, this formula starts from the original $136$ Mellin paths and uses a single explicit level-$32$ correspondence.

### The angular coefficients and the three distinguished first flags

Write $q_p(x)=(x^{p-1}-1)/p\bmod p$ for a rational $p$-unit or a unit in $\mathbf Z_p$, in the chosen local frame. In the notation of the two-step tree formula, for any homogeneous degree $p+1$ polynomial $P$ one has the polynomial identity
$$
                Q_P(1,t)=-\tfrac12\partial_Y^2P(1,t)
                                \quad\text{over }k.
 \tag{6}
$$
For the monomial $X^{p+1-i}Y^i$, $2\le i\le p-1$, sum $b^i(t-b)^{p-3}$ over $b\in k$. The sole exponent surviving the summation on $b$ is $p-1$, giving $-\binom i2t^{i-2}$; the four remaining monomials are in $V^{(p)}\otimes V$ on which both sides vanish. Interchange the two coordinates for the value at infinity.

For $P=U_{aX+bY}(mX+nY)$ with $a,b$ units and $r=-a/b\bmod p$, this yields
$$
 \begin{array}{ll}
 Q_P(1,t)=-ab(m+nt)/(2t(a+bt)) & (t\ne0,r),\\
 Q_P(1,0)=b^2m/(2a)-bn,\quad&
 Q_P(1,r)=-b(m+nr)/(2r)+bn,\\
 Q_P(0,1)=a^2n/(2b)-am.&
 \end{array}
 \tag{7}
$$
Indeed $U_{aX+bY}'(1,t)=b((a+bt)^{p-1}-t^{p-1})$, where the derivative is in $t$, and its second derivative is $(p-1)b(b(a+bt)^{p-2}-t^{p-2})$. All endpoints in (7) are obtained by polynomial evaluation. If $ab=0$, $U_L$ is a scalar multiple of $X^p$ or $Y^p$ and $Q_P=0$; retain the root coordinate from the tree formula in that case.

For clarity the regular sum in (7) can be written exactly in logarithmic coordinates. For a path $D$ write $h=h(D)$, $h_{e,j}=h_{e,j}(D)$ and $M_e=\sum_j jh_{e,j}$ in the same Teichmüller frame. Set $t_{e,j}=[e]+pj$ for finite first flags. Then
$$
 \begin{split}
 2\mathcal B(D,P)={}&(bm q_p(a)-an q_p(b))h\\
 &+\sum_{\substack{e\in k\setminus\{0,r\}\\ j\in k}}
 h_{e,j}\{bm q_p(t_{e,j})+(an-bm)q_p(a+b t_{e,j})\}\\
 &+2 Q_P(1,0)M_0+2 Q_P(1,r)M_r-2 Q_P(0,1)M_\infty .
 \end{split}                                                     \tag{8}
$$
In fact the slope in $j$ of the braced expression is exactly $2Q_P(1,e)$. Its constant is $(an-bm)q_p(a+b[e])$ since $q_p([e])=0$. The genuine sum of the $h_{e,j}$ on each branch is $-h$. Finally the product over $e\ne0,r$ is the divided difference $(a^{p-1}-b^{p-1})/(a+b[r])$. Writing $u=a/[a]$, $v=b/[b]$ gives the polynomial expression $[a]^{-1}\sum_{i=0}^{p-2}u^{p-2-i}v^i$ even if $a+b[r]=0$. Modulo $p^2$ one has $u\equiv1-pq_p(a)$, $v\equiv1-pq_p(b)$, so its Fermat quotient is $1-q_p(a)-q_p(b)$. Combining it with the root coefficient of $2\mathcal B$, which before the conversion is $an q_p(a)-bm q_p(b)+bm-an$, gives exactly (8).

In particular for the Dickson discrepancy attached to rows $a+bt,c+dt$ of determinant $\delta$, its regular angle $2Q$ is
$$
 \delta\left(\frac1t-\frac b{a+bt}-\frac d{c+dt}\right).
$$
For determinant one this is the logarithmic derivative of $t\gamma'(t)/\gamma(t)$ for $\gamma(t)=(c+dt)/(a+bt)$. Equation (7) or the original homogeneous polynomial supplies the flags excluded by these fractions, including coincident zero coefficients. Formulas (4), (5), and (8) express the unit test using the fixed elliptic symbol on all the indicated actual two-step paths. The nonzero derivative as a rational function and the nonzero rank-zero anchor by themselves do not evaluate the complete angular sum for the original quadratic twist.