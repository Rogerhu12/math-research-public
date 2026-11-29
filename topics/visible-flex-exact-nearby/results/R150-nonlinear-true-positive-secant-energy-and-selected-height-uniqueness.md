# R150. Nonlinear finite differences of the true positive boundary, weighted stability and uniqueness at the selected far height

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved within the actual UP domain and original selected-height admission.**

Let $T_i=Q_b+p_i$, $i=0,1$, be two ordinary positive fields in [UP](R150-nonlinear-uniform-full-positive-inverse-and-both-root-charts-on-a-true-neighbourhood.md), on the same selected positive metric with the same actual full even nonmean root profile (alternatively the same full odd root profile). All internal jumps of their difference are zero. Assume the two actual endpoint height/cap inputs are in the original admitted balls. Differences below are always indexed $1-0$. Put $h=T_1-T_0$, $g=\Delta(T_r-F(T))$, $Y=\|P_{\ne0}\Delta v_R\|_2$, $F_B=\||D_\theta|^2\Delta f_B\|_2$. Let $D_B$ and $D_C$ be the $L^2_\theta$ nonmean Robin difference and absolute independent mean difference of the true *nonlinear residuals*, in the fixed physical-angle chart. Put $B_\partial=.007F_B+37D_B+21D_C$. With the complete energy norm $E_b$ and its source dual majorant $J_b$ of [WEIGHTEDDUAL](R150-finite-actual-weighted-three-block-dual-and-true-physical-waist.md), we prove
$$
 \lambda E_b(h)^2+.20w_RY^2\ \le\ 2E_b(h)J_b(g)+w_RB_\partial^2,\qquad
 \lambda=1-\rho/1.0679-(5500+2400/1.0679)\rho/.0000271267>.428,           \tag{1}
$$
where $\rho=\max_i\sup\|p_i\|_{A^1}\le2\,10^{-9}$. This holds for two actual states even if neither solves the zero-residual problem. In particular the nonlinear positive boundary problem has at most one state in this entire admitted domain for fixed full root chart, volume source and physical terminal residuals, including when the true far height is selected from the physical cut. No isomorphism for an averaged normalized exterior graph is assumed. This is an inverse estimate on the image, and does not establish that zero residual belongs to the image.

## The measured weighted form survives along the whole moving-state chord

Write $H_b=(wS)'/w+A_b^*S+SA_b$ for the complete unweighted matrix under the integral defining $E_b^2=\int w\langle H_bh,h\rangle$. For every $T$ on the linear chord $T_s=T_0+sh$, UP gives $H_T\ge P H_bP-5500\rho I$, where $k=(\Pi T_2)/(\Pi(Q_b)_2)$ and $P=\sqrt k$ on all nonmean slots, one on the mean. The unbounded physical principal parts agree in the congruence; so does the actual complete mean slope $q'$. This is an inequality of forms and does not differentiate $k$. Decompose $H_b$ into its full nonmean block $A$, its cross $c$, and its mean diagonal $D$. Both $A,D$ are positive by the original energy. UP's bounded remainder estimate gives $\|c\|\le4800$, since the unbounded principal and $q'$ have no such cross. For $\kappa=\min(1,k)$, the diagonal terms of $P H_bP-\kappa H_b$ are $(k-\kappa)A$ and $(1-\kappa)D$, both nonnegative. Its cross costs at most $|\sqrt k-\kappa|\|c\|\le |k-1|\|c\|/2$, including the actual independent mean. As $|k-1|\le \rho/1.0679$ and $H_b\ge.0000271267 I$, this gives $H_T\ge\lambda H_b$ with (1). The numerical lower at maximal $\rho$ exceeds $.42879$. The averaged differential of the actual bulk now has exactly the same bound by linearity of the signed form. The original weighted dual of the source is unchanged: its proof gives $|\int w\langle S h,g\rangle|\le E_b(h)J_b(g)$ for every $h$. The explicit original three gains bound this one common source readout, not three independent solutions.

## Comparison of differing physical angles at two genuine endpoints

Write $v_i=m_i+y_i$, $\Pi y_i=0$, $u_i$ odd, and $\theta_i=\phi+I(y_i/m_i)$ with the original phase convention. Let $C_i^\sharp z=z\circ\theta_i$ denote pullback. The actual physical functions are $\mathcal C_i\circ\theta_i=1/v_i$ and $\mathcal B_i\circ\theta_i=u_i/v_i$. In particular $\Pi_\theta\mathcal C_i=1/m_i$ by the true measure change $d\theta_i=(v_i/m_i)d\phi$. Set $Z_i=P_{\perp,\theta}(\mathcal C_i-C_{\rm ref})$. The reference is the same angular constant. By [QN.25--31](R144-supplement-actual-whole-positive-high-inverse-in-a-full-tail-neighbourhood.md) and [N.26--29](R133-supplement-final-regular-negative-window-and-height-ports.md), integration of the physical long nonlinear graph along the straight $(Z_i, |D|^2 f_{B,i})$ chord gives
$$
 \begin{split}
 \|J_\theta\Delta\mathcal B+q_*\Delta Z\|
      &\le(.0012+2^{-512})\|\Delta Z\|+.000134F_B+D_B,\\
 |\Delta(1/m)|&\le .00015\|\Delta Z\|+.00001675F_B+D_C .
 \end{split}                                                             \tag{2}
$$
The two original physical balls in these input coordinates are convex. The first line keeps the fixed regular Fourier multiplier $Q_\theta-q_*P_\perp$ and the actual long $d$ loss; the second is the independent holonomy scalar $c_0$, including its own height derivative.

Put $z=|\Delta m|$, $V=Y+z$, $U=\|\Delta u\|_2$. The real derivative QN.23 along the straight $v$ chord gives $\|\Delta Z\|_2\le .03 V$. For clarity its two terms after pullback are $-h_2/v^2+(v_\phi/v^3)I(h_2-(\Pi h_2)v/m)$; $\|I\|_2\le1/4$, $|v|,|m|>5.8$, the measure norm is below 1.000001, and the actual angular slope is $<5\,10^{-9}$. For the last bound [OHR](R149-supplement-strong-physical-outer-residuals-and-complete-independent-right-hand-sides.md) gives $\|y_b\|_{A^0}<10^{-11}$, $\|u_b\|_{A^0}<2\,10^{-12}$ with largest physical frequency 384 at $R$, and UP allows at most $9\,10^{-10}$ in $A^3$ there. Thus throughout the chord $\|y_i\|_\infty,\|u_i\|_\infty<10^{-9}$, $\|(u_i)_\phi\|_\infty<2\,10^{-9}$ and $\|(v_i)_\phi\|_\infty<5\,10^{-9}$. Also $|m_i|\le7.001$. Applying $|m_0m_1|<49.02$ to (2) and absorbing its $.000221z$ yields
$$
                    z\le .00023Y+.00084F_B+49.1D_C.                      \tag{3}
$$

To compare the *ordinary* angular functions do not subtract two pullback operators in operator norm. The true primitive gives $\|\theta_1-\theta_0\|_2\le .044 V$. Both $(\mathcal B_1)_\theta$ and $(\mathcal C_1)_\theta$ have supremum $<10^{-8}$ by the slope bounds above and the actual $v_1/m_1$. Pull both signed differences back by $\theta_0$ only. Pointwise comparison for the fixed smooth endpoint functions, followed by the identities for $u/v$ and $1/v$, gives
$$
 \|C_0^\sharp\Delta\mathcal B-\Delta u/m_0\|\le10^{-8}(U+V),\qquad
 \|C_0^\sharp\Delta Z+\Delta y/(m_0m_1)\|\le10^{-8}V .                  \tag{4}
$$
Indeed for the first use $\Delta(u/v)=\Delta u/v_0-u_1\Delta v/(v_0v_1)$; for the second use $\Delta(1/v)=-\Delta v/(v_0v_1)$ and subtract $\Delta(1/m)=-\Delta m/(m_0m_1)$ exactly. The differences of reciprocals from the mean reciprocals cost $<10^{-9}$. Thus the mean in the physical nonmean projection is accounted for at both endpoints.

QN.33 bounds $C_0^\sharp J_\theta(C_0^\sharp)^{-1}-J_\phi$ by $6\,10^{-7}$ at this true background. The pullback itself costs at most $1.000001$. Pull back (2), use (4), $q_*<1.5$ and $|m_0|<7.001$, to get, with $p_1=q_*/(-m_1)>1/8$,
$$
 P:=\|J_\phi\Delta u+p_1\Delta y\|_2
       \le10^{-5}U+.0003 V+.001F_B+7.1D_B .
$$
Since the odd Hilbert transform is an isometry, $U\le P+.2Y$. Absorbing $10^{-5}P$ and using (3) gives the two genuine nonlinear finite-difference rows
$$
 P\le .0004Y+.0011F_B+7.2D_B+.016D_C,\qquad
 z\le .00023Y+.00084F_B+49.1D_C .                                      \tag{5}
$$
The full terminal flux is $2\langle J_\phi\Delta u,\Delta y\rangle+b(R)Y^2+q(R)(\Delta m)^2$. Use $b<1/512,q<.081$, reserve $.04Y^2$ to absorb the nonhomogeneous cross, and $(a+b)^2\le2a^2+2b^2$ for the mean. Its upper is
$$
 -.20Y^2+25(.0011F_B+7.2D_B+.016D_C)^2
                 +.162(.00084F_B+49.1D_C)^2\le -.20Y^2+B_\partial^2 .
$$
Here $\sqrt{.162}<.403$. The root flux is zero for either homogeneous full physical root difference because the independent root mean weight is zero. The same argument retains an additional nonnegative root term when the difference instead obeys $v_{1:96}(a)=0$ and $u_j(a)=M^{-1/3}v_j(a)$ for $j\ge97$. This last is a condition on the actual two-state difference. Integrate the full averaged differential against the unchanged original $wS$ and apply the signed source dual to obtain (1).

## Closing the height comparison at the actual cut

For the selected far height suppose both endpoint cut profiles obey their own two admission inequalities SCAP.3. The straight *physical* $\gamma$ chord then obeys both by convexity. [FHC.1](R149-supplement-selected-far-height-feedback-through-the-true-physical-cut.md) gives $F_B\le\omega\|\Delta\gamma\|_2$, $\omega=10^9\,2^{-31223222}$. Separately the inverse-angle formula on the straight moving-state chord at $c=9/10$ gives $\|\Delta\gamma\|_2\le.11\|h_2(c)\|_2$. This last chord needs only the lower $v$ and first-slope estimates already proved on UP. The SCAP.3 high bound is needed on the two actual selected inputs and their convex physical chord, without asserting it on arbitrary intervening moving states.

We record a cut bound also for nonzero volume differences. Set $X=\|h\|_{L^2}$ and $G=\|g\|_{L^2}$. The averaged high65 form on the cut ramp of UP retains its $\ge.00178 H^{1/2}$ lower, since each straight-chord physical differential has (UP.4). Its crossing from the low field costs $52.11X$. In UP's local cutoff energy for the high projection the added volume force contributes at most $2(9/8)XG$. Therefore its $L^2H^{1/2}$ norm on $I=[c-1/40000,c]$ is at most
$\sqrt{5050^2X^2+(2.25/.00178)XG}\le5100(X+G)$. The true $H^{1/2}\to H^{-1/2}$ generator bound $244$ and the $52.11$ low crossing likewise persist after averaging, so the high derivative norm is $\le244(5100)(X+G)+52.11X+G$ there. The low projection's derivative is $\le71000X+G$. Use at-most-average points and the high norm-square identity as in UP, with $|I|^{-1}=40000$. Orthogonality gives
$$
 \|h_2(c)\|\le115000(X+G),\qquad X\le E_b/\sqrt{.0000271267\,w_{\min}} .
$$
Solving (1)'s scalar quadratic first gives $E_b\le 2J_b(g)/\lambda+\sqrt{w_R/\lambda}\,B_\partial$. Substitute the preceding selected height bound. Since $w_{\min}>3.55\,10^{-13}$ and $w_R<2.95\,10^{-11}$, the coefficient of the returning $E_b$ is below $10^{-10}$, and that of $G$ below $2^{-31223150}$. In particular on this original selected domain
$$
 E_b(h)\le 4.68 J_b(g)+1.54\sqrt{w_R}(37D_B+21D_C)
                              +2^{-31223140}\|g\|_2 .                    \tag{6}
$$
In the identical-data case $E_b(h)=0$ forces $h=0$ throughout, including the same physical selected height and both true terminal means. No unknown commuting high cutoff or coincident physical angle was assumed. A free change in the root input or absolute height translation requires its own row. The proof does not assert any common nonlinear positive/negative matching profile or the existence of a closed flex.
