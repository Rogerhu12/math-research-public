# Curvature evolution and reconstruction of the same physical scalar

On the conformal material annulus put $u=(\log w)_\tau,\ k=u'=-w^2K$, with $k>0$ on the negative piece. Write $p=v_\tau,b=v_\theta,\rho=\sqrt W,\ \pi=p/w,\ \beta=b/w$ and set
$$
 q=-wC/\rho,\qquad m=wM/\rho,\qquad a=-wX/\rho,\qquad
 N=w^2F/\rho^3 .
$$
Use the actual annular orientation with $q>0$ throughout the negative band. Directly from the same physical field and metric, the three Gauss–Codazzi residuals are exactly
$$
 aq-m^2+k=\rho N,\qquad q_\tau+m_\theta-ua=-\pi N,\qquad
 m_\tau+a_\theta+um=-\beta N.                                      \tag{1}
$$
For example, before dividing by $w\rho$ use $P=w^2-v_{\theta\theta}-up,\ B=v_{\tau\theta}-ub,\ A=w^2-v_{\tau\tau}+up$. The commuting derivatives give $P_\tau+B_\theta=u(A+P)-kp$, $B_\tau+A_\theta=-kb$, and $AP-B^2=-w^2kW+w^4F$. These identities hold distributionally for a real $C^2$ scalar. In particular all three weak residuals in (1) measure the *one signed original source*. For actual R607 their joint $H^{-1}$ norm on the full negative interval, tested by three $H^1_0$ components with Euclidean product norm, is below $8.6876\,10^{-14}$. Indeed the source test is $\rho z_0-\pi z_1-\beta z_2$; its $H^1$ norm is at most 71.210 times the input norm by the frame equations below. Extend by zero at both genuine turns and use the whole $1.220\,10^{-15}$ raw measurement. General free traces need their original endpoint contributions. [Original physical field and full Gauss source](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md)

**Exact reconstruction.** Let $z=(\pi,\beta,\rho)^T,\ e_1,e_2$ be the first two standard vectors. The two frame equations are
$$
 z_\tau=U z+w e_1,\qquad z_\theta=V z+w e_2,\qquad
 U=\begin{pmatrix}0&0&-a\\0&0&m\\a&-m&0\end{pmatrix},\quad
 V=\begin{pmatrix}0&u&m\\-u&0&-q\\-m&q&0\end{pmatrix}.
$$
They follow using $W=2v-(p^2+b^2)/w^2$, even off the equation. In the compatibility matrix $V_\tau-U_\theta+VU-UV$, its entries $12,13,23$ are respectively the first, third and negative second left sides of (1). Its affine compatibility term vanishes since $w'=uw$. At a zero of all three rows a consistent periodic starting section therefore reconstructs the field on the cylinder, with $v=|z|^2/2,\ (v_\tau,v_\theta)=w(\pi,\beta)$ and the specified Hessian wherever $\rho>0$. For smooth coefficients this is the commuting frame system; uniform limits with the same initial section retain these integral identities. Periodicity of the starting data and coefficients persists under time propagation. For two frames on a radial leg the reconstruction difference costs only the initial vector error plus the integral of $\|\Delta U\||z_{\rm ref}|+|\Delta w|$: the real propagator of $U$ is orthogonal. The northern cut, polar slope, gauges, actual phase, Euclidean registration and grip constraints still apply to the reconstructed field. At original R607 the bounds on $w,W,M,C,X$ in the physical reference give $\|z\|_\infty\le\sqrt{4.426+1.530^2+.708^2}$. The two frame derivative costs are $w+\|U\|\|z\|$, $w+\|V\|\|z\|$, where $\|U\|=\sqrt{a^2+m^2},\ \|V\|=\sqrt{u^2+m^2+q^2}$. Adding their Euclidean combination to $\|z\|$ gives the multiplier above.

**Closed equations for the two negative speeds.** Put $c=m/q,\ d=1/q,\ s_\pm=c\pm\sqrt{k}\,d$ and $D_c=\partial_\tau+c\partial_\theta$. At $N=0$, eliminating $a=(m^2-k)/q$ from (1) gives
$$
 D_c c-kd\,d_\theta=-u c(1+c^2-kd^2),\qquad
 D_c d-dc_\theta=-u d(c^2-kd^2).                                  \tag{2}
$$
Off equation the extra right sides are $-ucF/C^2-(F/C)_\theta/C$ and $-dF[u/C^2+p/(CW)]$. Thus eliminating the instantaneous Gauss component introduces precisely one angular derivative of the actual source. The conservative three equations (1) keep its full weak cancellation.

Use the current curvature parameter $Y_\theta=q/\bar q,\ \bar q=\langle q\rangle_\theta$, with the physical angular period. The drift velocity is $\mathcal B=D_cY$, and $\mathcal B_Y=u(s_+s_- -\langle s_+s_-\rangle_Y)$. The two angular principal coefficients in (2) are $k/\bar q,1/\bar q$, depending only on time. More precisely
$$
 (\partial_\tau+(\mathcal B\mp\sqrt{k}/\bar q)\partial_Y)s_\pm
 =-us_\pm(1+s_+s_-)\ \pm (u+k'/2k)(s_+-s_-)/2 .
$$
This is an equation of the original nonlinear zero. Let $L_\pm=\partial_Ys_\pm$, with finite starting slopes on the middle circle. The differentiated equations along the same two feet have right sides
$$
 -[\mathcal B_Y+u(1+2s_+s_-)]L_\pm-u s_\pm^2 L_\mp
       +(u/2+k'/4k)(L_\pm-L_\mp).
$$
The potentially singular last matrix is dissipative in the maximum norm whenever its scalar coefficient is negative in the direction of integration.

Here are explicit prices from the true middle latitude $5.45176731631273$ to the two true roots for the R607 metric clock. Write $A_0=5.017972,\ B_0=2.654876$ for upper bounds on $\int u\sup c^2$ and $\int uk\sup d^2$ in the real strong tube. They follow from the two positive endpoint values of $u$, the actual root radii and the enclosed $C,M,W$. On the frozen clock the two root boxes can be filled out to their certified ends. [Directed root and density bounds](2026-12-10-e68bc6c3-R634-the-first-angular-derivative-on-both-negative-characteristics.md)

In forward time the upper logarithmic growth rate of $\max\|L_\pm\|_\infty$ is bounded by
$$
 u[\sup c^2+(9/2)k\sup d^2]+(k'/2k)_+ .
$$
To see this, add the absolute off-diagonal term and bound $-2c^2+2|c|\sqrt{k}d\le kd^2/2$; the $u/2$ difference row costs at most $u$, cancelling the diagonal $-u$. Backwards the bound is $u[1+(9/2)\sup c^2+k\sup d^2]+(-k'/2k)_+$, now using $-2kd^2+2|c|\sqrt{k}d\le c^2/2$. The positive parts of the two clock integrals are below .976024 towards the south and .414424 towards the north. On every cell with uncertain zero lower endpoint for $k$, the derivative is of the dissipative sign. Thus the uniform middle-to-south multiplier is below $3.9230\,10^{11}$ and the middle-to-north multiplier is below $3.5299\,10^7$, including the limiting end. These prices require no prior control of an angular derivative of the Hessian on the traversed interval. The two clock-variation numbers apply to the frozen R607 clock. On a different metric the same proof uses its own positive log variations.

Finally, $c_Y=(L_++L_-)/2$ and $\sqrt{k}\,d_Y=(L_+-L_-)/2$. In the drift chart the second equation of (2) is
$$
 (\partial_\tau+\mathcal B\partial_Y)d=c_Y/\bar q-Hd,\qquad H=u s_+s_-.
$$
Its right side is bounded all the way to a simple root. At distance $t$ the separate angular price for $d$ is $O(t^{-1/2})$. Transport two angles from distance $t$ to the end; the bounded drift derivative and bounded drift-time derivative give a terminal modulus $C(t+|\Delta Y|/\sqrt{t})$. Taking $t=|\Delta Y|^{2/3}$ gives a genuine $C^{2/3}$ trace of the reciprocal density. With two angular derivatives at the middle, differentiate the $L_\pm$ equations once more: the difference matrix and clock term are unchanged, the extra diagonal is $-\mathcal B_Y$, and the forcing consists of bounded multiples of $uL_i L_j$, since $\mathcal B_{YY}=u(s_+s_-)_Y$. This bounds $c_{YY}$ to the roots. The drift equation for $d_Y$ has forcing $c_{YY}/\bar q-dH_Y$ and coefficient $-(\mathcal B_Y+H)$; its first angular slope therefore also extends boundedly. These are interior transport and strong-trace estimates for the same field. Solving the two-ended matching problem remains necessary to obtain the middle data of an actual zero.

**A fixed-metric Newton correction.** The last two equations of (1) are affine in the three curvature components. Following any first correction that enforces those rows, a Newton step in their common kernel preserves them exactly. The remaining nonlinear Gauss error of that step, beyond its linearization, is precisely $\delta a\,\delta q-(\delta m)^2$. Equivalently, for $q,q+\delta q>0$, the quadratic remainder of $a=(m^2-k)/q$ is
$$
 \frac{(\delta m-s_+\delta q)(\delta m-s_-\delta q)}{q+\delta q}.
$$
In particular, an increment along a single characteristic ray has zero quadratic remainder. These identities apply pointwise at fixed metric. Changing the metric contributes the actual change of $k,u,w$; the full two-ended boundary problem and registration still have to be solved.

Run the [directed calculation](r508_physical_material_integral/r634_signed_clock_for_nonlinear_curvature_slopes.mjs) with the original R607 argument r607-wave-clock.json, SHA-256 c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599, from run 48202502790, artifact 16237197415. It intersects all 3483 signed rows with the two true legs and also evaluates the whole physical source multiplier.