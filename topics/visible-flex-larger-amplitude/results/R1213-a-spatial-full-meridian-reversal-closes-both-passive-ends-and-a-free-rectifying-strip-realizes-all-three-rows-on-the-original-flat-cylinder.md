# R1213. A spatial full-meridian reversal closes both passive ends, and a free rectifying strip realizes all three rows on the original flat cylinder

2026-11-30 UTC. The reference is the actual R1205 metric, with its original meridian arclength and longitudinal station. The first construction returns an entire function of the meridian, both end positions and all seam jets on one closed sphere. It changes both cap tangents spatially and solves the passive-end position equation left open by R1209. Its two coordinate speeds are exact throughout the active cylinder. There is a strict mixed obstruction for the controls used here. The second construction solves all three entries on an entire original flat cylinder, including the formerly planar pieces of both caps, by releasing their prescribed shapes. Its joins to the curved longitudinal regions are boundary data. These are distinct constructions. The revised material-displacement criterion is evaluated separately from the former grip-dependent quantity.

## 1. A reversible normal mixed derivative on the actual closed perimeter

Use R1205's $h=.27$, $W=.245$, $\beta=.205$, $k=3.9$, $w=\beta/k$, $b=.225$, convolution radius $e_m=.00025$, and $d=.051(1-2t)$. Write $P_0=(C'_x,0,C'_z)$ for the original closed unit meridian derivative of period $L_u$. Its opposite labels half a period apart have opposite tangents. Over the entire moving longitudinal interval $I=[-.20,.425]$ the original comparison is $F_d=(C_x,X_d,C_z+Z_d)$ with unit longitudinal direction $T_d=(0,\cos\theta_d,\sin\theta_d)$. The actual frozen mixed entry is $a_0=C'_z\sin\theta_{d_0}$, $d_0=.051$.

Put $y_c=d+b/2$ and
$$
J_d=[d-w-e_m-.010,\ d+b+w+e_m+.010].
$$
These intervals lie strictly between $-.12$ and $.345$ for the whole phase range. The base angle there equals $-\beta$. The reflected station $2y_c-y$ has exactly the same $\theta_d$ as $y$, including both convolved joins, because the fixed pulse and convolution kernel are symmetric about the pulse midpoint. Both boundary buffers have angle $-\beta$. A central plateau has angle $+\beta$. The smallest distance from that plateau to $y=0$ exceeds $.001$, including at the last phase.

Let $e(y)$ be a smooth unit vector in the physical $YZ$ plane, equal to $T_d$ off the correction windows described below and even about $y_c$ on $J_d$. Choose a smooth scalar $s(y)$ odd about $y_c$, with compact support inside $J_d$, $|s|<1$, and $c=\sqrt{1-s^2}$. The letter $s$ denotes a dimensionless control. For the physical unknown $P$ put
$$
 v=P\cdot e,\quad r=|(I-ee^\top)P|,\quad q=(P-ve)/r,\quad
 Q=ce+sq,\quad P_y=s\,\partial_u q,\quad P(u,\inf J_d)=P_0(u).
 \tag{1}
$$
Then $Q_u=P_y$. Since $q_u$ is perpendicular to $q$ and $e$, both $P\cdot P_y=0$ and $Q\cdot Q_u=0$. Both directions remain unit. The spatial $m$ of R1209 is the actual normal component of $s q_u$ whenever the two directions are independent. Equation (1) conserves $\int P\,du=0$ exactly. The state and its direction field are periodic in $u$.

Differentiating $q$ in $P$ gives $D_Pq=(I-ee^\top-qq^\top)/r$, a symmetric rank-one matrix for $r>0$ in three dimensions. The reversal on the second half of $J_d$ is exact: $P(u,2y_c-y)$ solves the equation on the other half with the identical middle trace, since $s$ changes sign and $e$ does not. We use a subclass integrable explicitly over every period, so existence and the specified control size are independent of a continuation assertion for an arbitrary symmetric system.

Choose an odd smooth nonzero $S_0(z)$ supported in $|z|<.018$, with $\|S_0\|_\infty\le1$. Take $s(y)=\epsilon t S_0(y-y_c)$, $|\epsilon|\le .01$. Its full support lies strictly inside the $+\beta$ plateau. Keep $e=e_+=(0,\cos\beta,\sin\beta)$ throughout this support, including its gaps. For $v_0=P_0\cdot e_+$, $r_0=\sqrt{1-v_0^2}$ introduce the true periodic coordinate
$$
 x'(u)=r_0,\qquad q_0(x(u))=(P_0-v_0e_+)/r_0,\qquad
 S(y)=\int_{\inf J_d}^y s.
$$
Its actual period is $\int_0^{L_u}r_0du$, and $r_0\ge\cos\beta>.979$. On the central interval containing the support the solution is
$$
 P=v_0e_++r_0q_0(x+S),\qquad Q=ce_++s q_0(x+S).                    \tag{2}
$$
Thus $P_y=r_0s q'_0(x+S)=Q_u$ in the whole period. The primitive $S$ vanishes at both ends; off this region $P=P_0,\ Q=e$. These vectors are derivatives of a common position integral. This finite example has a spatially varying genuine $F_{uy}$ wherever $s\ne0$ and the shifted projected meridian is curved. The solution is smooth through the initially straight sections, the equatorial collar, both genuine cap joins, and all boundaries of the controls.

## 2. The two end-position moments and the material returns

For every $u$, reflection gives $\int_{J_d}s q\,dy=0$. Equivalently (2) integrates the single-valued primitive of $q_0(x+S)$ on a real path in $S$ with identical endpoints. The position change across $J_d$ equals the same vector $\int ce\,dy$ throughout the closed meridian. Both planar coordinates must equal those of $\int T_d\,dy$. Merely using $e=T_d$ would make the displacement too short.

Use two nonnegative smooth windows $b_-,b_+$, even about $y_c$ and of integral one. The first is the sum of two bumps of mass $1/2$ centered in the length $.010$ negative-angle buffers, each with support radius $.003$. For the second take two bumps of mass $1/2$ centered at $y_c\pm.035$, each of radius $.003$. These lie strictly inside the positive-angle plateau and outside the support of $s$. Each bump can be a rescaled and normalized $\exp[-1/(1-z^2)]$ on $|z|<1$, extended by zero. Each combined window has supremum below $240$ by the lower bound $e^{-4/3}$ on $|z|\le1/2$ and numerator at most $e^{-1}$. All supports translate with $d$. Put
$$
 e=(0,\cos\widehat\theta,\sin\widehat\theta),\qquad
 \widehat\theta=\theta_d+\lambda_-b_-+\lambda_+b_+ .
$$
At $\lambda_\pm=0$ the derivative of $\int ce$ has as columns the two true plane normals to $T(-\beta),T(\beta)$, since $s=0$ on the windows. Its least singular value is $\sqrt2\sin\beta>.287$. The initial mismatch has norm at most $.036\,\epsilon^2/(1+\sqrt{1-\epsilon^2})<.01801\epsilon^2$. Inside $|\lambda|\le.0001$ the derivative changes by at most $240|\lambda|$ in operator norm, using the column bounds $240|\lambda_i|$. Subtract the residual after applying the inverse at zero. The resulting map has Lipschitz constant below $.084$ on this ball and its value at zero has norm below $.063\epsilon^2$. For every $|\epsilon|\le.01$ the ball maps into itself and its unique fixed point satisfies $|\lambda|<.069\epsilon^2$. It is smooth in $t,\epsilon$ and zero at phase zero. Consequently
$$
 \int_{J_d}Q(u,y)\,dy=\int_{J_d}T_d(y)\,dy
 \quad\hbox{at every }u.                                             \tag{3}
$$
The left endpoint has the entire original section. Integrating $Q$ in $y$ gives $F$, and differentiation gives $F_u=P$. At the other end the whole true position and frame equal the original right section. The control and correction vanish on open collars of both endpoints. Both long tails, the four rounded corners, the floor marks and the passive endcaps of R1205 therefore join with all their original positional jets, without separate translations. This is one closed sphere with the original material labels. Both $g_{uu}$ and $g_{yy}$ are the exact original unit entries on the moving product. Elsewhere the original passive geometry is unchanged. Outside $J_d$ on the moving product the original R1205 comparison field applies, including its original mixed error.

The old grip patch lies in the rising arc, separated from the windows and central control. The first negative-angle window is already past; the only change there from R1205 is the same translation on all its points. Its magnitude is at most $|\lambda_-|$. Uniformly on the sphere the pointwise change from the unregistered R1205 comparison is at most
$$
 .036|\epsilon|+.01801\epsilon^2+|\lambda_-|+|\lambda_+|
 < .036|\epsilon|+.116\epsilon^2.                                    \tag{4}
$$
All positional derivatives through order two converge uniformly to the R1205 comparison as $\epsilon\to0$, directly by (2), the smooth translated fixed windows and the implicit vector equation. Hence for all sufficiently small fixed nonzero controls the reach exceeds $.229$ uniformly over phase. Indeed on separated pairs the actual signed normal chord ratio $2|\nu(p)\cdot(F(q)-F(p))|/|F(q)-F(p)|^2$ varies uniformly continuously. On near pairs its limsup is bounded by the maximum absolute normal curvature, by chart Taylor expansion using the common $C^2$ modulus and uniform immersion. The original bound on the complete ratio is $1/.230$. Uniform $C^1$ closeness preserves embedding on these compact parameter sets by the corresponding near/far argument. These give a neighborhood with ratio less than $1/.229$. The initial field is untouched and $D_0<2.29$. This pays $.1D_0$ in that neighborhood, without certifying the entire interval $|\epsilon|\le.01$ for thickness. Endpoint separation modulo all Euclidean motions stays positive for sufficiently small controls, by continuity from R1205 and compactness of rotations and bounded minimizing translations.

## 3. The remaining mixed entry and the revised displacement criterion

In (2) one has $P\cdot Q=c v_0+s r_0$. At every control station $\int v_0du=\int a_0du=0$. Hence
$$
 \frac1{L_u}\int(P\cdot Q-a_0)\,du
       =s\frac1{L_u}\int r_0\,du,\qquad
 \sup_u|P\cdot Q-a_0|\ge |s|\cos\beta .                               \tag{5}
$$
This is a finite-amplitude effect. Allowing an arbitrary pointwise $s(u,y)$ would add $P\cdot Q_u=s_u(r-vs/c)$ and destroy the angular speed. More directly, on the rising arc near the former grip, $s=0$ and $\widehat\theta=\theta_d$. At $y=0$ and the terminal phase the original and final angles are $-kd_*$ and $+kd_*$, where $d_*=.051$. The true vertical meridian tangent has $|C'_z|=1$. The absolute mixed-entry error there is $2\sin(kd_*)>.39$ for this entire family. This identifies an actual uncorrected station.

The author's revision labeled 2026-12-01 uses
$$
 \delta_{\rm mat}=\max_t\min_{A\in E(3)}\max_{p\in M}|F_t(p)-AF_0(p)|.
$$
In the unregistered physical frame the only R1205 position difference is the directrix primitive $\Gamma_d-\Gamma_{d_0}$. On the moving pulse the stationary angle is $-\beta$. Subtracting its unit tangent makes each integrand a translate of the same compact vector function of supremum at most $2\sin\beta$. At the same material $y$ the difference of its two primitives is its integral over an interval of length $|d-d_0|$. Hence the unregistered supremum is at most $.102(2\sin\beta)<.04154$. The rest of the sphere is stationary in this frame. The inverse of the former registrations is admissible in the rigid-motion minimization. The initial diameter exceeds $1.6$: the two top points $x=0,y=-.23,1.44$ have physical horizontal separation at least $1.670-.625(1-\cos\beta)>1.65$. By (4) the present sphere has $\delta_{\rm mat}/D_0<.027$ for every $|\epsilon|\le.01$. It misses the new $.2$ requirement even where its normalized tube meets the thickness criterion. The former held estimate measures a different quantity.

## 4. A whole original flat band with free spatial traces on both caps

There is a distinct exact solution of the full metric on the entire initial rectangular band $y\in(-.12,d_0-w-e_m)$, including the full $u$ period and both cap pieces there. The initial tangent is $e_b=(0,\cos\beta,-\sin\beta)$, constant. Put $p_b=-\sin\beta,\ N_b=(0,-p_b,\cos\beta)$ and use
$$
 x'(u)=\sqrt{1-p_b^2(C'_z)^2},\qquad Y=y+p_bC_z(u).
$$
These coordinates are single-valued modulo $L_b=\int x'du$ and develop the initial metric exactly to $dx^2+dY^2$. The physical $y$ boundaries need not have constant $Y$. Up to a fixed translation the original immersion is $\eta_0(x)+Y e_b$ with $\eta_0(x(u))=C_xe_x+\cos\beta C_zN_b$. This projected closed planar meridian has unit speed, smooth tangent angle $\alpha_0(x)$ of monotone sign, two long straight sections, and opposite tangents half a period apart.

An explicit phase of closed, nonplanar directrices preserves that unit speed and period. Write the angular winding as $j2\pi$ with $j=\pm1$. Set $\alpha_\tau=(1-\tau)\alpha_0+\tau[\alpha_0(0)+j2\pi x/L_b]$. For $\tau>0$ its derivative has constant sign and magnitude at least $2\pi\tau/L_b$. Choose a smooth nonzero bump supported in the interior of a formerly straight cap segment; add its negative translate by half a period and call the result $g$. With $A_\tau=\cos\alpha_\tau e_x+\sin\alpha_\tau N_b$, put
$$
 T_\tau=\cos(\tau^4g)A_\tau+\sin(\tau^4g)e_b,\qquad
 \eta_\tau(x)=\eta_0(0)+\int_0^xT_\tau.
$$
The curves close because their tangents are antiperiodic. Off the bumps the curves are planar arcs. On the supports $|T_\tau'|\ge\cos(\tau^4g)2\pi\tau/L_b$ for every sufficiently small $\tau>0$. Choose the signed Frenet normal and binormal $N_\tau,B_\tau$ such that $B_0=e_b$ on the originally curved arcs and $\kappa_\tau=T_\tau'\cdot N_\tau$ has constant sign. Outside the bumps $B_\tau=e_b$, with the corresponding signed normal also defined on the originally straight portions. Let $\zeta_\tau$ be the signed torsion, $B_\tau'=-\zeta_\tau N_\tau$, and $h_\tau=\zeta_\tau/\kappa_\tau$, extended by zero off the bumps.

On the supports $\alpha_\tau'=j2\pi\tau/L_b$ is constant. There $B_\tau-e_b=O_{C^k}(\tau^3)$ for every fixed $k$: expand the cross product $T_\tau\times T_\tau'$ about its planar term of order $\tau$ and normalize. Thus $\zeta_\tau=O_{C^k}(\tau^3)$ and $h_\tau=O_{C^k}(\tau^2)$. The estimates join zero on open collars of the supports. Elsewhere $B_\tau$ is constant, including where $\alpha_0'$ approaches zero. For each positive small $\tau$ an open curved planar arc fixes the only plane that could contain the curve and a tangent on the support leaves this plane. The spatial curve is genuinely nonplanar.

In the true flat material coordinates solve $x=\xi+Yh_\tau(\xi)$ on the deck and set
$$
 R_\tau(x,Y)=\eta_\tau(\xi)+Y[B_\tau(\xi)+h_\tau(\xi)T_\tau(\xi)] .
 \tag{6}
$$
The actual range of $Y$ on the whole band is bounded. Since $\|h_\tau'\|_\infty=O(\tau^2)$, the derivative $1+Yh_\tau'$ exceeds $1/2$ for all sufficiently small fixed $\tau$. The inverse is unique on the correct periodic deck. The cancellation $B_\tau'+h_\tau T_\tau'=0$ gives $R_x=T_\tau(\xi)$ and $R_Y=B_\tau(\xi)$. All three metric entries agree exactly with the original, including on both variable-$Y$ boundary curves. The second derivatives in the flat coordinates have the common normal factor $\kappa_\tau N_\tau/(1+Yh_\tau')$ multiplied by $1,-h_\tau,h_\tau^2$ for $xx,xY,YY$ respectively. The boundary positions and six jets in $(u,y)$ follow by the stated physical change of coordinates. The formulas extend a little beyond both developed boundary curves and converge strongly in $C^2$ to the original as $\tau\downarrow0$. The actual former cap segments now have nonzero transverse curvature. Their ruling direction and their entire two boundary traces are outputs.

These two longitudinal boundary data have not been matched to a full isometric exterior with the original $g$. Continuing the same flat formula beyond the place where the metric becomes curved would impose zero Gaussian curvature there. The complete passive-cap return and whole-sphere shape estimates in Sections 1–3 concern (1)–(3). The original full mixed row is paid by (6) only on its specified band. In particular the new material amplitude cannot be inferred from a grip or from the existence of these free, exact local traces.
