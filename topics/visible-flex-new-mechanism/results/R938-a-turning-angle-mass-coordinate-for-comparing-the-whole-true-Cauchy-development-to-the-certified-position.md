# A turning-angle mass coordinate for comparing the true negative shoulder with the frozen physical potential

**状态：已证明的后验比较定理；真实全肩上的系数及严格超解仍待验证。**

Use the original negative meridian and the actual single-moment potential $F$. The [whole-circle exact development](R938-the-whole-original-wide-waist-develops-exactly-to-point-eighteen-and-four-barriers-can-continue-it.md) exists through $.18$. The following scalar test aims at the uncut $.3013154110$ or $.3265170052$ material latitudes. It needs bounds over time and over the whole angle.

Write $q=\sqrt{p''/p}$, $v=p'$, $B=vp''\ge0$, $D=(\log(p^2q))'$, $L=p\ell$, $r=(1+m/q)/L$, $s=(1-m/q)/L$. The two diagonal sources are $f=-D(r-s)/2+Br^2s$ and $h=D(r-s)/2+Brs^2$. Use the mirror $m(t,0)=0$. Set
$$
 a(t)=\frac1{2\pi}\int_0^{2\pi}L(t,u)\,du,\qquad
 x(t,u)=a^{-1}\int_0^u L(t,z)\,dz,\qquad
 \mathcal P g(x)=\int_0^x(g-\langle g\rangle)\,dy ,
$$
where brackets denote average with respect to $x$ on its fixed $2\pi$ period. The physical initial mass is $a(0)=1$ by total turning, and $x(0,u)$ is the outward normal angle of the strictly convex waist. Where $L>0$, this is a degree-one orientation-preserving change of coordinate.

Along the original two characteristics the derivative of $\int_0^u L$ is $\pm q+v\int_0^u n$. Indeed $L_t=m_u+vn$, $m+qsL=q$, $m-qrL=-q$. Since $du/dx=a(r+s)/2$ and $n=-2p''rs/(r+s)$, the diagonal equations in $(t,x)$ have speeds and mass law
$$
 c_\pm=\pm q/a-B\mathcal P(rs),\qquad a'/a=-B\langle rs\rangle .
$$
The $r$ equation takes $c_+$ and the $s$ equation $c_-$. Their common spatial speed derivative is $-B(rs-\langle rs\rangle)$. Thus $q$ multiplies only the scalar reciprocal mass in this transport law.

Overbars denote functions constructed from $F$ using their **own** mass coordinate. Until the last step differences compare equal numerical values $x=\bar x$. Let $w=\bar L\bar n-p\bar m^2+p''$, $g=w/\bar L^2$. The reference has the extra terms
$$
 \bar a'/\bar a=-B\langle\bar r\bar s\rangle+v\langle g\rangle,\qquad
 \bar c_\pm=\pm q/\bar a-B\mathcal P(\bar r\bar s)+v\mathcal P g .
$$
Indeed $\bar n=-2p''\bar r\bar s/(\bar r+\bar s)+w/\bar L$ and $\bar L_t=\bar m_u+v\bar n$ exactly. Write
$$
 E_L=vw/\bar L,\quad E_m=p^{-1}\partial_u(w/\bar L),\quad
 E_r=-\bar r E_L/\bar L+E_m/(q\bar L),\quad
 E_s=-\bar s E_L/\bar L-E_m/(q\bar L).
$$
The last two are exactly the additive sources in the transformed reference equations: using $\bar c_\pm$ yields the same material directional derivatives as before the coordinate change. Across native time knots take the appropriate one-sided bounds.

Let
$$
 U=\langle|r-\bar r|+|s-\bar s|\rangle,\quad
 V=\max(\|r-\bar r\|_\infty,\|s-\bar s\|_\infty),\quad
 d=|\log(a/\bar a)|.
$$
Take $M$ to bound the magnitudes of the exact and reference states. One may bootstrap $M=\max(\|\bar r\|_\infty,\|\bar s\|_\infty)+V$ with a scalar comparison upper bound substituted for $V$. With $\eta=\langle|g|\rangle$ one obtains
$$
 h_0=B M U+|v|\eta,\quad d'\le h_0,\qquad
 \max_\pm\|c_\pm-\bar c_\pm\|_\infty
 \le b_0=(q/\bar a)(e^d-1)+2\pi h_0 .
$$
For the constant, the kernel of $\mathcal P$ at $x$ is $1_{[0,x]}-x/(2\pi)$ and has modulus at most one. The product difference has mean absolute value at most $MU$. No one-sign condition on the individual invariants is needed.

Put $T_1=\langle|\bar r_x|+|\bar s_x|\rangle$, $G_1=\max(\|\bar r_x\|_\infty,\|\bar s_x\|_\infty)$, $E_1=\langle|E_r|+|E_s|\rangle$, $E_\infty=\max(\|E_r\|_\infty,\|E_s\|_\infty)$. Then the following three scalar equations give upper comparisons:
$$
 U'\le(D_-+5BM^2)U+b_0T_1+E_1,\qquad
 V'\le(D_-+3BM^2)V+b_0G_1+E_\infty,\qquad d'\le h_0,\qquad D_-=\max(0,-D).
$$
The derivatives of maxima are upper Dini derivatives. The singular term with positive $D$ at the waist is dissipative. In fact the reaction Jacobian has equal diagonals $-D/2+2Brs$ and off-diagonals $D/2+Br^2,D/2+Bs^2$. Its logarithmic row and column norms are at most $D_-+3BM^2$, since $-D/2+|D/2+C|\le D_-+C$ for $C\ge0$. Integrating the Jacobian along the segment between two states gives the same difference estimate. For $L^1$ integrate transport by parts. The possible positive contribution of $\partial_xc_\pm$ is at most $2BM^2$ times $U$, and the remaining speed-error term integrates against $T_1$. For $L^\infty$ follow exact characteristics. Thus $G_1$ multiplies the speed error after its average comparison and does not appear in the exponential reaction coefficient. One may sharpen the calculation by directly bounding both logarithmic norms and the one-sided divergence at the bootstrap widths.

No inversion of the computed angular map is needed to find these coefficients. For any computed reference scalar $\psi$,
$$
 \langle\psi\rangle_x=\frac{\int_0^{2\pi}\bar L\psi\,du}{2\pi\bar a},\quad
 T_1=\frac{\operatorname{TV}_u(\bar r)+\operatorname{TV}_u(\bar s)}{2\pi},\quad
 G_1=\sup_u\frac{\bar a}{\bar L}\max(|\bar r_u|,|\bar s_u|).
$$
The frozen potential gives $\bar L=\kappa+H_{uu}+J$ and $\bar a=1+\langle J\rangle_u$. Starting from the common waist, $U,V,d\to0$ since both solutions tend to $1/\kappa$ with the same angle and mass. Integrate from $\epsilon>0$ and pass to zero if the upper coefficients and defects are integrable. At the actual first quartic, $q/t$ is bounded above and below by positive constants. The saved polynomial has $F(0)=F_t(0)=0$ exactly. Its rounded bubble coefficient may leave a small nonzero $F_{tt}(0)$. Nevertheless $F_u=O(t^2)$, $\bar n=O(t)$ and $w,w_u=O(t)$ in every finite angular norm. Since $q/t$ is bounded below, the defects remain bounded and integrable.

A finite supersolution with $2V<\inf_x(\bar r+\bar s)$ throughout the interval keeps $r+s$ positive and both values bounded. The transported-gradient identities of the preceding theorem give continuation while $q>0$. To compare the original material labels observe that
$$
 |u(t,x)-\bar u(t,x)|\le\pi aU+2\pi(e^d-1).
$$
Indeed $u_x=a(r+s)/2$, $\bar u_x=\bar a(\bar r+\bar s)/2>0$, each label starts at zero, and $\langle\bar r+\bar s\rangle=2/\bar a$. Divide this bound by $\min\bar u_x$ to bound the displacement in the reference angle when evaluating at the same original material label. Adding $G_1$ times this displacement to $V$ bounds the state difference at that label. The skew radial-frame estimate then bounds the marked position and its first derivatives. The assumptions of this test past $.18$ still require actual verification.

For the two actual mirror symmetries the factor $2\pi$ in $b_0$ can be replaced by $\pi/2$. The change of coordinate preserves each marked mirror and commutes with translation by $\pi$. Reflection exchanges $r$ and $s$ and preserves $rs$, $g$, and $|r-\bar r|+|s-\bar s|$. The integral of any such scalar over any mirror quarter equals $(\pi/2)$ times its circle average. Its zero-mean primitive vanishes at each quarter endpoint. Restricting the indicator-minus-average kernel to the single quarter containing $x$ therefore gives $\|\mathcal P\psi\|_\infty\le(\pi/2)\langle|\psi|\rangle$. This applies to both terms of the nonlocal speed defect. In particular no smallness of an odd unobserved component is used in this improvement.