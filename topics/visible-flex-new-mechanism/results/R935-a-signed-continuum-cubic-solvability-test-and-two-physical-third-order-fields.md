# A solvability test at third order for the unique twofold quartic

Let $b_*$ be the [unique calibrated quartic](R935-a-unique-twofold-calibration-and-a-second-order-bending-of-the-whole-quartic.md), $S=1-z^2$, $R=\sqrt{b_*+(1-b_*)z^2}$, and $\rho=\sqrt S R$. Write $a=S^{3/2}A$ for the positive even twofold ground state with $A(0)=1$. This result gives computable error budgets for the signed cubic coefficient. A nonzero enclosed coefficient excludes a thrice differentiable isometric branch with this initial velocity in the stated smooth spatial class. It gives no numerical lower bound on the metric defect of arbitrary continuous families.

## Enclosing the first bending without a singular pole evaluation

Suppose $a_0=S^{3/2}A_0$ where $A_0$ is a positive even polynomial with $A_0(0)=1$. Let $d=\sup|S(a_0''+3(\rho''/\rho)a_0)/a_0|$, and $r=d(\max A_0/\min A_0)^2<1$. For $v=a/a_0$,
$$
 (a_0^2v')'=-a_0^2 v\, (a_0''+3(\rho''/\rho)a_0)/a_0 .
$$
The regular polar forms imply that $a_0^2v'$ tends to zero at the north pole. On $0\le z<1$, integrating back from that pole bounds $|v'|$ by $r\|v\|_\infty$. Indeed $\int_z^1 S(x)^2dx\le(1-z)S(z)^2\le S(z)^3$. Since $v(0)=1$, both $|v-1|$ and $|v'|$ are bounded by $r/(1-r)$. In particular $A$ lies within $\max A_0\,r/(1-r)$ of $A_0$, and $B=-3zA+SA'$ within $(\max|B_0|+\max A_0)r/(1-r)$ of $B_0=-3zA_0+SA_0'$. All these initial quantities reduce to rational polynomial bounds once the closed interval for $b_*$ is specified.

## The regular residual of the even fourth harmonic

In this calculation assume $2/11\le b_*\le1/4$. On the even half interval with zero value at $z=1$, put $L_4=-\partial_z^2-15\rho''/\rho$. Testing on the twofold null vector gives $\lambda_1(L_4)\le-\pi^2$. On the codimension-one subspace of zero mean on $[0,2/5]$, the Neumann bound on that interval is $(5\pi/2)^2-15(9/2-1)>8$. On $[2/5,1]$ the value of $-15\rho''/\rho$ is greater than $8$. To see the uniform estimate put $c=(1-b_*)/b_*$ and $t=z^2$. Each term of $-1/(1-t)^2+c/(1+ct)^2-2ct/[(1-t)(1+ct)]$ decreases with $t$. At $t=4/25$ the upper estimate obtained by taking $c=9/2$ for the middle term and $3$ for the last term is less than $-8/15$. Hence $\lambda_2(L_4)\ge8$. With $T_*=107/2$, the energy norm from $L_4+T_*I$ dominates $\|u'\|_2$, since $\rho''/\rho\le9/2-1$. The norm of $L_4^{-1}$ from its dual energy norm to the energy norm is at most $\sup_{\lambda\in\operatorname{spec}}|(\lambda+T_*)/\lambda|<8$ by these gaps.

Set
$$
 T=-zR+SR',\quad L=(ST'+zT)/R,\quad C=(3zRA)/2-S(RA'+3R'A)/4,\quad E=-TB .
$$
Then $\rho'=T/\sqrt S$, $\rho''/\rho=L/S^2$, $c_0=SC$ and $c_0'=E$. For $d_z=S\partial_z$ one has $d_z A=B+3zA$, $d_z B=zB-3LA$, $d_z C=E+2zC$ and $d_zE=-(d_zT)B-Td_zB$. Define
$$
 F=((9/16)SA^2+C^2)/R,\qquad G=((9/8)SAB+2CE-TF)/R,
 \quad D_1=(3/4)SAB+CE,\quad B_4=-[(3/4)SB^2+E^2]/4 .
$$
In the equations of the [separated fourth harmonic](R935-which-second-order-fields-can-change-the-twofold-cubic-obstruction.md), $A_4=S^{3/2}F$, $A_4'=\sqrt S\,G$, $D_4=SD_1$. Let the trial in its even weak equation be $w_0=S^{5/2}W_0$ for any even polynomial $W_0$. Put
$$
 J=-5zW_0+SW_0',\quad K=4G/3-4D_1/R-SJ,\quad
 U=-4LF+4TD_1/R^2+16B_4/R+15SLW_0+zK-d_zK .
$$
After integrating the $v'\sqrt S K$ term by parts, the residual of this weak equation, right-hand side minus $L_4w_0$, is $\int vU/\sqrt S$. The boundary term at $z=0$ vanishes by parity. For $v(1)=0$, $|v(z)|\le\sqrt{1-z}\|v'\|_2$ and $\int_0^1|v|/\sqrt S\le\|v'\|_2$. Thus the true fourth-mode correction satisfies
$$
 \|(w-w_0)'\|_{L^2(0,1)}\le8\sup|U| .
$$
This uses a true inverse on both sides of its negative eigenvalue.

## Signed whole-sphere cubic integral

Write $f_s=-F/3+SW_0$, $q_s=(F-f_s)/4$, $f_1=-G/3+SJ$, $q_1=(G-f_1)/4$. Use
$$
 h_1=(RG-TF-4D_1-Rf_1-15Tf_s)/16,\quad v_4=B_4-Tf_1,\quad v_0=-[(5/4)SB^2+E^2]/4+TG .
$$
For the true solution these give $f=S^{3/2}f_s$, $q=S^{3/2}q_s$, $f'=\sqrt S f_1$, $q'=\sqrt S q_1$, $h=S h_1$, $h'=v_4$ and $h_0'=v_0$. In evaluating the trial use exactly $v_4=B_4-Tf_1$. This defines a particular linear extension of the true cubic integral to an arbitrary trial and avoids any second derivative of its error. The three bearing integrals of the true tensor $dV^\top dW_2+dW_2^\top dV$ have coefficients $e,Sf,S^2g$, where
$$
\begin{aligned}
 e&=2[-SBG+Ev_0]+SB f_1+Ev_4-SBq_1/2,\\
 f&=S[-7B f_s/4+Bq_s/2+BF/2+3AG/2+3Af_1/4]-2Eh_1-2Cv_0+Cv_4,\\
 g&=(3/2)SA(4f_s+q_s)+8Ch_1 .
\end{aligned}
$$
With $t_1=2(B/R-TA/R^2)$ the signed coefficient for the polynomial trial is the integral on $[-1,1]$ of $S[-2Ae/R+t_1f-2ALg/R]$. This is obtained by multiplying the real sine and cosine coefficients at angular orders two and four in the cylindrical frame. The reflection-odd companion is zero. Subtracting the trial from the exact integral gives the integral of $\sqrt S Z(w-w_0)'+Y(w-w_0)/\sqrt S$ on the same symmetric interval, with
$$
\begin{aligned}
 Z={}&-9SAB/(4R)+2AET/R+t_1(ER/8+3SA/4-CT)+ALC,\\
 Y={}&t_1[-15SB/8+15ET/8]-(2AL/R)[45SA/8-15CT/2].
\end{aligned}
$$
Consequently the absolute uncertainty from the fourth mode is bounded by $16(\sup|Z|+\sup|Y|)\sup|U|$. The previous section bounds the separate uncertainty from the first mode. An outward integration of the regular trial integrand and these remainders can decide the sign at $b_*$. The floating value from the separately frozen binary quartic has its own identity and cannot decide this sign by itself.

If the final interval excludes zero, the stress identity for the exact ground prohibits $L_XW_3=-(dV^\top dW_2+dW_2^\top dV)$. The second-order solution can change only by a homogeneous correction. The rotational selection rules, the elimination of ambient rigid contributions and invertibility of the even fourth-mode channel give the same surviving cosine functional as in the previously proved [second-order selection result](R935-which-second-order-fields-can-change-the-twofold-cubic-obstruction.md). This exclusion concerns thrice differentiable continuations of the specified velocity with spatial derivatives sufficient to differentiate the three metric equations, including smooth or analytic deformations. A remaining finite residual is open until a directed run encloses its sign.

## A third-order spatial correction on both numerical legs

On the separately frozen binary tensor one can reduce the third-order forcing directly. Let $H=-[dV^\top dW_2+dW_2^\top dV]$ use the actual retained polar field for all positions and derivatives. In the cylindrical frame it has orders $k=2$ and $k=6$. For each order let $A_k=H_{pp,\cos k}/(2\rho)$, $B_k=H_{zz,\cos k}/2$, and $D_k=H_{zp,\sin k}$. The same elimination as at order four sets $f=-A_k/(k-1)+w$, $q=(A_k-f)/k$ and
$$
 k^2h=\rho A_k'-\rho'A_k-kD_k-\rho f'-(k^2-1)\rho'f .
$$
The symmetric weak equation on the regular polar trial space is
$$
 Q_k(v,w)=\tfrac{k}{k-1}\int v'A_k'
 -k\int v(\rho''/\rho)A_k-k\int(v/\rho)'D_k+k^2\int vB_k/\rho.
$$
For $k=2$ impose $\int aw=0$ with a Lagrange multiplier. Its reported value keeps the unresolved component visible at the near-singular operator. For $k=6$ solve the signed system and record its finite spectrum. If $w=S^{(k+1)/2}W_k$, then its horizontal displacement is
$$
 \frac{k-1}{2k}W_k\zeta^{k+1}
 +\left[-\frac{A_k}{(k-1)S^{(k-1)/2}}+\frac{k+1}{2k}SW_k\right]\bar\zeta^{k-1}.
$$
Its vertical displacement is $(h/S^{k/2})\operatorname{Re}\zeta^k$. The solver retains a single real polynomial per radial coefficient, uses its own derivatives at every point including both poles, and measures the resulting third-order tensor on all three spatial grids. The spatial functions of orders two and six are added before trial selection. The original two trajectories, an endpoint-compensated cubic replacement and a direct new cubic path compete on their full physical merits. Higher Cartesian corrections act on both legs and the measured diameter, full Gram tensors, curvatures, both ordered balls and both material registration components are reevaluated. The continuum cubic certificate and the binary spatial continuation use independent jobs. A nonzero third-order residual on the exact root does not change the measured arrays of the distinct binary metric.
