# Two physical primitives for the complete R580 interior impulse

On the same [R580 solution](../results/R580-the-prescribed-physical-rotation-at-a-twenty-five-mode-meridional-zero.md), for any two interior material times the [full optical graph impulse](2026-12-07-e68bc6c3-R580-interior-graph-impulse.md) satisfies
\[
 J\sqrt{z_s z_t}\,\|\mathcal G(t,s)P_J\|
 < \min(19.215990,\ 6.878899+1547.901/J)
\]
on the southern half. Multiply this bound by .329 when the times are in different halves and by .104 on the northern half. Reciprocity gives the same bounds with the projection on the test graph. The statement holds for every integer \(J\ge1\), both angular signs and every intermediate angular order.

Let \(b=-C>0,\ Q=wb/\sqrt W,\ r=(r_++r_-)/2,\ x_\theta=Qr,\ f^2=z/(wW),\ D=1/(QwW)\). Here \(x,\theta\) have period \(2\pi/3\). Define \(p=v_\tau,\ a=v_\theta,\ P=pM/b-a,\ \ell=P/(w\sqrt W)\). The exact identity \(W_\theta=-2bP\) gives \(f_\theta=Q f\ell\). For an optical impulse \(F=P_JF\), let \(H_1=\partial_x^{-1}F,\ H_2=\partial_x^{-1}H_1\), both of zero mean in \(x\). The physical conormal is \(\pi=f x_\theta F(x)\). Two integrations by parts give an admissible physical primitive and its true mean,
\[
 \varphi=fH_1(x)-gH_2(x)+I_\theta[(g_\theta H_2(x))^\circ],\qquad
 \langle\pi\rangle=\langle g_\theta H_2(x)\rangle,\qquad
 g=f\ell/r.
\]
Here \(I_\theta\) is the zero-mean periodic primitive. Differentiation gives \(\varphi_\theta=\pi-\langle\pi\rangle\) exactly. With \(Z=1.724\sqrt{16.012}\), the operator \(h\mapsto (I_\theta h^\circ/\sqrt D,\langle h\rangle)\) has norm at most \(Z/3\). The principal term in \(\varphi/\sqrt D\) costs \(\sqrt{d z}\|H_1\|_2\), \(d=1.3637143\); the second costs \(d^{3/2}\sqrt z\|\ell\|_\infty\|H_2\|_2\). The last two components use
\[
 \frac{g_\theta}{\sqrt{z x_\theta}}
 =\sqrt{b/W^{3/2}}\,r^{-3/2}
 \left(2\ell^2+\frac{P_\theta}{w^2b}-\ell\, r_x\right).
\]
In the first-primitive formula alone the correction has amplitude at most \(\sqrt{d z}\|\sqrt{b/W^{3/2}}\,\ell\|_\infty\|H_1\|_2\) before applying that same operator.

**Material coefficients.** The [directed angular observer](r508_physical_material_integral/p24_primitive_angular_rows.py) checks, in the order \(|\ell|,\sqrt{b/W^{3/2}}|2\ell^2+P_\theta/(w^2b)|,\sqrt{b/W^{3/2}}|\ell|\), the upper bounds **.775490, 5.896817 and .779929**. It covers 3318 closed material pieces and 512 closed angular cells. It evaluates all 97 balanced background coefficients with their terminal bubbles and the R580 posterior plus the interior pulse. The background time polynomial is enclosed on each full subinterval; the two true turning germs use the same aligned metric data as the [shoulder proof](2026-12-07-e68bc6c3-R580-material-variation-prices.md). The perturbation has physical angular degree at most 72, so another angular derivative of a .0001 second-derivative increment costs at most .0072. The identity for \(P_\theta\) uses \(M_\theta=(v_{\tau\theta\theta}-u v_{\theta\theta})/w^2\) and \(b_\theta=-(v_{\theta\theta\theta}+u v_{\tau\theta})/w^2\).

**Angular derivative of the actual density.** In the finite northern coordinates let \(b_\pm^0=r_\pm/h'\), with \(h'\) evaluated at the corresponding finite foot. The [two-foot strip](2026-12-07-e68bc6c3-R580-reflected-feet.md) bounds the modulus of \(b_\pm^0\) by 2.168 on width .010 as a function of the opposite finite foot at fixed material time; reflection provides the other orientation. Its real range is contained in \(.981+[-.257,.257]\). For a real analytic function \(b_0\) with these bounds apply the Green function of \(\mathbb C\setminus[-1,1]\) to \((b_0-.981)/.257\). Its subharmonic extension vanishes at the real line and has upper bound \(\operatorname{arsinh}[(2.168+.981)/.257]\) at either strip boundary. The maximum principle bounds it by that value times the relative height. Taking its inward normal difference quotient on the real line gives \(|b_0'|\le .257\operatorname{arsinh}[(2.168+.981)/.257]/.010\). At a real endpoint of the interval the real derivative vanishes. This argument uses normalized period \(2\pi\).

In differentiating \(r_++r_-\) the two opposite-foot derivatives have respective factors \(3r_\mp/(r h'_\mp)\); the two \(h''\) terms have \(3r_\pm/(r h'_\pm)\). In each pair \((r_++r_-)/(2r)=1\). Use \(.989718<h'<1.010295\), \(|h''|<4.31\) from R582. This gives \(|r_x|<268.019\), where \(x\) now has physical period \(2\pi/3\). Consequently the full last source coefficient costs less than 342.285 times \(\sqrt z\|H_2\|_2\). Apply \(\|H_1\|\le\|F\|/(3J)\), \(\|H_2\|\le\|F\|/(3J)^2\) and the previous two physical energy gains at the common material section. The [160-bit evaluation](2026-12-07-e68bc6c3-R580-interior-graph-impulse.mjs) exports the resulting \(\min\) of the two estimates as `primitivePrice(J)`. No angular derivative of an intervening unknown wave is required.
