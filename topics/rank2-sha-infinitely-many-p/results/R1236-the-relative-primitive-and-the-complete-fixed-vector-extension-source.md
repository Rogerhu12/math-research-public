# R1236：相对单极原函数与固定向量扩张上的完整原平方来源

**状态：已证明。** 会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。

本结论把 R1235 的原二次变形系数完整归还到一个固定代数群 $E_0^\#$ 上的固定函数 $(y+xu)^2$。两次整算子都保留真实的竖直修正；原始本原标记及有限角色不变。其加权值在无穷不同素数上的非零性尚未证明。

根独立核对相对 Cartier 公式、极部与加法律，固定 $x$ 的变形，三个向量场的全部交换子，以及二次交换时剩余竖直项确实作用于不含 $u$ 的原函数而消失。根亦从同一 translated theta 的 $zv$ 项另算 $a_T'(0)=-(x_Ta_T+y_T)/6$，核对真实扭点提升；最后的两个 Lamé 恒等式和全 $p$-曲率最高项的原投影在下文直接验证。

## 固定原输入与已付转换

取 R1231 的两原曲线 $E_{37^j}:y^2=x^3+37^j$，$j=1,3$，共同 $E_0:y^2=x^3+1$、$\eta=dx/(2y)$、$f=2\sqrt{-3}\,37$。所有 $T=T_b$ 仍是同一本原 $f$-扭点，$e_T=-w_j(b)^{-1}$，$a_T=\mathcal E_1^*(T)$。$D=d/\eta$，$C_p$ 是 R1232 原单极 primitive 的首系数。$p>5$ 充分大、好且惰性，写 $p=6l-1$。

在 $\mathscr E_t:y^2=x^3+tx+1$ 上提升全部原标记并令
$$
 H_*(t)=[X^{p-1}](X^3+tX+1)^{(p-1)/2}
       \equiv h_p t\pmod{t^3},\qquad
 h_p=\frac{(3l-1)!}{(2l-1)!(l-1)!},                       \tag{A}
$$
以及 $L_{H_*}=(D^p-H_*D)/p$、
$g_t(P)=\sum_T e_T(y(P)+y(T(t)))/(x(P)-x(T(t)))$。
[R1235](R1235-two-integral-invariant-operators-on-one-fixed-deformation.md) 已完整证明
$$
 \frac{h_{3,j}^{1/p}}{C_p^2}
 =\overline{\frac{72p^2}{(3p-1)!}
 [t^2](L_{H_*}^2D^{p-3}g_t)(O)}.                         \tag{B}
$$
这里 $h_{3,j}$ 非零即充分推出该固定曲线的整个通常 $\Sha[p^\infty]$ 有限。式 (B) 的分子先作两次整除，最后对全值约化。

## A relative single-pole primitive and its actual values on the moving marks

In the special-fibre family write $f_t=x^3+tx+1$, $H=[x^{p-1}]f_t^{(p-1)/2}$, $K=[x^{p-2}]f_t^{(p-1)/2}$. Let $s=-x/y$. The odd rational function
$$
 R=D^{p-2}x,\qquad dR=(Hx-K)\eta,\qquad
 \operatorname{pp}_O R=s^{-p}-Hs^{-1}                         \tag{10}
$$
is defined even on ordinary fibres. Here is a direct check of the differential. For the relative Cartier operator in a local separating parameter with derivation $D$ dual to $\eta$, the coefficient function of $F^*C_{\rm rel}(g\eta)$ in the Frobenius-twisted differential frame is $Hg-D^{p-1}g$. Indeed apply Cartier after writing $\eta=\alpha\,du$ and $D=\alpha^{-1}d/du$, or check the equality on the $p$ local basis elements over relative Frobenius pullbacks. On the Weierstrass model write $x\eta=x f_t^{(p-1)/2}dx/(2y^p)$. Only the coefficient of $x^{p-1}$ contributes, giving $K$ in that frame. This proves (10). For its principal part $x\sim s^{-2}$ and $D s(O)=1$ give the coefficient $1$ of $s^{-p}$ by Wilson's congruence. Equation (10) excludes all remaining terms except $-Hs^{-1}$. There are no other poles. An odd primitive in this pole bound is unique, since any difference comes by relative Frobenius from a function with at most one simple pole on a proper genus-one curve. Thus $-R$ is the unique odd primitive of $(K-Hx)\eta$ with this bound. At $t=0$ it equals $K(0)S_p$, with $K(0)C_p=-1$.

Write $m(P,Q)=(y(P)-y(Q))/(x(P)-x(Q))$. The exact addition law is
$$
 R(P+Q)-R(P)-R(Q)=m(P,Q)^p-Hm(P,Q).
$$
For fixed general $Q$ both sides have the same polar parts at $P=O,-Q$ by (10) and the addition law for the short model. In the translated $s$-coordinate the respective residues of $m$ as a function are the coefficients $-1,+1$ of $s^{-1}$. The difference is constant in $P$ and then in $Q$ by symmetry. Simultaneous inversion kills the constant. Hence $(P,u)\mapsto u^p-Hu-R(P)$ gives an additive homomorphism on the vector extension with affine addition cocycle $m$. On each fixed prime-to-$p$ torsion section $T(t)$ let $a_T(t)$ denote its canonical vector-extension torsion lift in this frame. At $t=0$ this specializes to the $a_T$ of the Fay formula. Since the additive group has no nonzero prime-to-$p$ torsion,
$$
 R(T(t))=a_T(t)^p-H(t)a_T(t).                                 \tag{11}
$$
In particular its coefficient through base order two uses just $a_T(0)^p$ and $-H'(0)t(a_T(0)+ta_T'(0))$.

There is a short formula for the deformation with $x$ fixed. All following derivatives are in the special fibre. Put $J=(2/3)tH'+H/6$, where primes denote $d/dt$. Then
$$
 \left.\partial_tR\right|_x=\frac{H'x^2+K'x+J}{y},\qquad
 3H'+2tK'=K/2,\qquad 3K'=tJ.                                 \tag{12}
$$
Indeed the fixed-$x$ derivative has at most a simple pole at each nonzero two-torsion point. There $y$ is a local parameter and $R$ is an odd polynomial of $x$ times $y$. At $O$ it has at most a simple pole by (10), since $(s^{-p})'=0$ and $\partial_t s=-sx/(2y^2)$ is regular and vanishes to order five. Thus this odd function has the form $(A x^2+B x+C)/y$. Differentiating $DR=Hx-K$ at fixed $x$ gives $D(\partial_tR)=H'x-K'-x(Hx-K)/(2f_t)$. On multiplying by $f_t$, comparing successively powers $x^4,x^3,x^2,x,1$ proves (12). In particular $K(0)=6H'(0)$, and at fixed $x$, with $y_0^2=x^3+1$,
$$
 [t]R=\frac{H'(0)x^2}{y_0},\qquad
 [t^2]R=H'(0)\left(\frac{5}{12y_0}-\frac{x^3}{4y_0^3}\right).
$$
This uses $H=H'(0)t+O(t^4)$ and $K=K(0)+O(t^3)$ from their binomial definitions. For a primitive mark with $y_T\ne0$, differentiating (11) at zero and using $DR|_{t=0}=-K(0)$ now yields
$$
 \left.\frac{d x(T(t))}{dt}\right|_{0}=(x_T^2+y_Ta_T)/3.
 \tag{13}
$$
All quantities in (13) are reductions of fixed algebraic numbers attached to the étale torsion lift over the characteristic-zero family. The equality at infinitely many inert primes therefore also proves (13) in characteristic zero. This computes the motion of the marks. The horizontal target (9) still requires the two further fibre primitives in $D^{p-4}x$ and the complete action of $L_{a_*}^2$.

## The entire second derivative returns to one fixed function on the vector extension

Use universal short coefficients $a,b$ and, in characteristic zero, let $u$ denote the affine coordinate of the vector extension with the slope addition cocycle above. Extend the invariant derivation by $Du=-x$, and put $V=\partial_u$. There is a lift of the Serre derivation to this group with
$$
 \begin{aligned}
 Sa&=6b,& Sb&=-4a^2/3,\\
 Sx&=2x^2+2yu+4a/3,& Sy&=3xy+(3x^2+a)u,& Su&=-xu-y.
 \end{aligned}                                                    \tag{14}
$$
Here $S$ computes the derivative on the actual moving prime-to-$p$ torsion lifts. One way to check this directly is to define (14) as a derivation: it preserves $y^2=x^3+ax+b$. At $O$ use $s=-x/y$ and $v=u-s^{-1}$ as regular coordinates. Then $x=s^{-2}+O(s^2)$, $y=-s^{-3}+O(s)$, $Ds=1+O(s^4)$. The expressions for $Ss,Sv$ are regular: the coefficient of $u$ in $Ss$ is $Ds$, and its remaining term is $-s^{-1}+O(s^3)$. Hence $Ss=v+O(s^3)+O(vs^4)$ and $Sv=O(s)+O(vs^2)$. The lifted field is tangent to the zero section. Directly on the generators
$$
 [S,D]=-aV/3,\qquad [S,V]=-D,\qquad [D,V]=0.                    \tag{15}
$$
The two fibre fields $D,V$ are invariant. For $D$ this is the zeta addition law, or its derivative $D_P m=x(P)-x(P+Q)$. The difference between the pushforward under addition of the diagonal lift of $S$ and $S$ on the sum is vertical. By (15) its coefficients in the invariant basis are constant in both fibre variables: differentiating in either factor with $D,V$ gives zero because the bracket coefficients come from the base. Evaluating at the two zero sections makes this constant zero. Thus $S$ respects addition and multiplication by integers. Its tangent on a prime-to-$p$ torsion section is the derivative of that section, by étaleness in characteristic zero. This also gives $a_T'(0)=-(x_T a_T+y_T)/6$ and $x_T''(0)=(y_T+x_Ta_T)^2/6$ independently of cohomological splitting.

Take the integral homogeneous lift $H=[X^{p-1}](X^3+aX+b)^{(p-1)/2}$ and put $J=SH$. On the affine group in characteristic $p$ one has
$$
 D^p=H D+K V,\qquad SH=K,\qquad SK=aH/3,\qquad
 K=[X^{p-2}](X^3+aX+b)^{(p-1)/2}.
$$
The first identity follows on $x,y$ from the Hasse identity and on $u$ from (10). Commuting it with $S$ using (15) proves the other two. Thus the following characteristic-zero operator preserves the integral algebra:
$$
 \widehat L=(D^p-HD-JV)/p.
$$
It restricts to $L_H$ on elliptic functions independent of $u$. Its full commutator is
$$
 [S,\widehat L]=-\frac a3 D^{p-1}V-\frac{S^2H-aH/3}{p}V.        \tag{16}
$$
The second multiplier is integral by the characteristic-$p$ identities. It has weight $p+3$, hence vanishes **in characteristic zero** at the level-one locus $a=0$. Both coefficients in (16) vanish identically on that fibre. The derivative by $S$ of (16) there has a factor $V$ in every surviving term. These observations also hold for $[S,D]$ and its derivative. Consequently, for $U=\widehat L^2 D^{p-4}$, $[S,U]$ specializes to zero at $a=0$. Moreover $[S,[S,U]]x$ specializes to zero there. Indeed expand by the product rule. The terms differentiating (16) or $[S,D]$ contain $V$ acting on a word in $D,\widehat L$ applied to $x$, which is still independent of $u$. All terms with undifferentiated commutator-coefficients vanish on that fibre; $D,\widehat L,V$ differentiate only along the fibre. Hence
$$
 (S^2 Ux)|_{a=0}=(U S^2x)|_{a=0}.
$$
By (14), $S^2x=6(y+xu)^2$ at $(a,b)=(0,1)$.

Finally $D^{p-3}g_t(P)=-\sum_Te_T(D^{p-4}x)(P-T(t))$ by the zeta addition law. Substituting in (B) and carrying each true marking through $S$ gives
$$
 \boxed{\quad
 \frac{h_{3,j}^{1/p}}{C_p^2}
 =\overline{\frac{6p^2}{(3p-1)!}
       \sum_Te_T\,\big(\widehat L_0^{\,2}D^{p-4}(y+xu)^2\big)(T,a_T)},
 \qquad
 \widehat L_0=\frac{D^p-6H'(0)V}{p}.
 \quad}                                                         \tag{17}
$$
Here $H'(0)$ is the integer multinomial in (A), and $D,V$ act on the **fixed** characteristic-zero $E_0^\#$ before reduction. The sign in (17) uses that the final function is odd under simultaneous inversion: the square is even, $p-4$ is odd and the two odd operators $\widehat L_0$ occur twice. Thus evaluation at $(-T,-a_T)$ contributes another minus sign. Formula (17) contains the vertical correction at both divided derivatives and evaluates one fixed algebraic function at the actual torsion lifts. Although the source function is a square, the weighted sum of its divided derivatives has no established nonvanishing for infinitely many $p$.

The source in (17) is the symmetric square of a fixed second-order equation. In fact $v=y+xu$ and $x$ both solve $D^2s=6xs$ on this $b=1$ curve, with $xDv-vDx=-2$. Thus
$$
 D^3(v^2)-24xD(v^2)-24y v^2=0,\qquad D(v/x)=-2/x^2 .
$$
These are identities before reduction and retain the same $u=a_T$ at every mark.

## The highest ordinary p-curvature term is killed by the original lower gate

The fixed Lamé equation above has nonzero $p$-curvature at every sufficiently large inert prime. This fact alone does not evaluate (17). Put $\kappa=6h_p\bmod p=K(0)$. On the fixed vector extension,
$$
 D^p=\kappa V,\qquad
 (D^p)^2(v^2)=\kappa^2V^2(v^2)=2\kappa^2x^2,\qquad v=y+xu.
$$
Since $D^2x=6x^2$, the further derivative in the actual reader gives
$$
 D^{p-4}(D^p)^2(v^2)=\frac{\kappa^2}{3}D^{p-2}x
                   =\frac{\kappa^2}{3}R.
$$
But the same zeta addition formula as above yields
$F_1(E_0)=-\sum_T e_T R(T)$.
R1235's first lower gate says $F_1(E_0)=0\bmod p$. Thus the **complete original weighted** value of this highest term is zero. The vertical subtractions and the two divisions in $\widehat L_0^2$ are therefore essential; nonzero ordinary $p$-curvature of the fixed equation has not supplied the required native nonzero residue.

The remaining sufficient assertion is nonvanishing of the whole right side of (17), for one of the two original markings and infinitely many distinct inert $p$.
