# Lengthening an interior radial metric on a fixed pair of rims

**已证明。** 这是在寻找整闭载体时选择新度量的方法。给定原材料两端和一条完整候选曲面，可以先改变中环的径长，再在新度量上检验全部硬口条件。下面的充分不等式能同时支付一组指定弦方向的端切代价。真正同一度量的细化从冻结选中的度量开始。

## Preserving the two ends

Let $r_0\le r\le r_1$ be a material annulus with the same angular label $u$ on both registered rims, and put
$$
 g_\beta=\lambda_\beta(r)^2\,dr^2+P(r)^2\,du^2,\qquad
 \lambda_\beta=\lambda+\beta h,\quad \beta\ge0.
$$
Take smooth positive $\lambda,P$ (respectively $C^1,C^2$ suffice for the calculations), and $h\ge0$ smooth, nonzero and supported in the free interior. Every metric agrees on the two original open collars. This operation leaves their material labels, endpoint positions, tangent frames and curvatures fixed. At a given trial world position it also leaves every spatial normal, surface curvature and two-point normal ball unchanged. Its conformal modulus increases by $\beta(2\pi)^{-1}\int h/P\,dr$ for angular period $2\pi$. In particular this is a change of metric even allowing a relative relabeling of the annulus.

The radial curvature is
$$
 K_\beta=-\frac{M_0+\beta M_h}{P(\lambda+\beta h)^3},
 \quad M_0=P''\lambda-P'\lambda',\quad M_h=P''h-P'h'.
$$
For example, if the initial curvature satisfies $|K_0|\le B^2$ globally and on the support of $h$ the margin $B^2P\lambda^3-|M_0|$ exceeds $m>0$, then $\beta\|M_h\|_\infty\le m$ preserves the full curvature gate. On a flat interval with constant $P$ the curvature there stays zero for arbitrary such additions. If a curvature-sign pattern or a separate bound on $\lambda_\beta$ is required, certify it on the chosen interval of $\beta$. A fixed reach budget and fixed world diameter must still be checked on the final world surface.

## The same two endpoint labels at every trial

Fix any lifted azimuthal advance $\omega$, including its winding number. Suppose the original metric has an increasing-$r$ crossing with signed Clairaut constant $|c_0|<P_{\min}=\min P$. This excludes turning points and tangent departures. Set $\mu(r,c)=\sqrt{1-c^2/P(r)^2}$. For a meridian $c_0=\omega=0$. Otherwise $c_\beta$ has the same sign as $\omega$ and satisfies $0<|c_\beta|\le|c_0|$ on the whole positive ray. Indeed, at fixed nonzero $c$ the absolute angular advance increases with $\beta$, and its derivative with respect to signed $c$ is positive. The intermediate value theorem and the implicit function theorem give a unique smooth continuation through the same two endpoint labels. This assertion concerns the through branch and does not require that the crossing minimize distance. Its signed advance and actual length are
$$
 \omega=\int\frac{\lambda_\beta c_\beta}{P^2\mu}\,dr,\qquad
 L_\beta=\int\frac{\lambda_\beta}{\mu}\,dr,\qquad
 J_\beta=\int\frac{\lambda_\beta}{P^2\mu^3}\,dr.
$$
Here and below $\mu$ inside an integral is evaluated at $c_\beta$. Differentiate the first identity and use $L_\beta=\int\lambda_\beta\mu\,dr+c_\beta\omega$. This gives
$$
 c_\beta'=-\frac{c_\beta}{J_\beta}\int\frac{h}{P^2\mu}\,dr,\qquad
 L_\beta'=\int h\mu\,dr>0. \tag{1}
$$
In the actual orthonormal outward-along-the-crossing frame at each fixed endpoint, the initial or final forward tangent makes signed angle $\alpha_i=\arcsin(c_\beta/P_i)$ with the radial direction. Write $P_h=\min_{\operatorname{supp}h}P$, $H_h=\int h\,dr$, and $\mu_{h0}=\sqrt{1-c_0^2/P_h^2}$. Then
$$
 \beta H_h\mu_{h0}\le L_\beta-L_0\le\beta H_h.
$$
For each end $i$,
$$
 \frac{|\alpha_i'|}{L_\beta'}
 =\frac{|c_\beta|}{P_i\mu_i J_\beta}
 \frac{\int h\mu\,(P^2-c_\beta^2)^{-1}\,dr}{\int h\mu\,dr}
 \le G_i:=
 \frac{c_0^2}{|\omega|P_i\mu_{i0}(P_h^2-c_0^2)}. \tag{2}
$$
Use $J_\beta\ge|\omega/c_\beta|$, $|c_\beta|\le|c_0|$, and put $G_i=0$ on the meridian. At the same current metric and with the same added radial length, placing more of the increment where $P$ is larger gives more geodesic length and less endpoint-angle drift. This comparison concerns these optical quantities. Other constraints on the trial shape may favor another interval.

## A sufficient step for previously recorded projected chords

Consider a finite list of through rays, with possibly different $\omega$, pairs of physical endpoints $Y_0,Y_1$, and unit test directions $w$. Suppose a solution is sought with spatial normal curvature bounded by $B>0$. A unit-speed geodesic then has spatial turning speed at most $B$. Let $\theta_i(\beta)$ be the angle of its prescribed forward endpoint tangent to $w$. Splitting the arc at $\sigma L_\beta$, $0<\sigma<1$, gives the necessary chord bound
$$
 w\cdot(Y_1-Y_0)\le C_\beta,\quad
 C_\beta=\int_0^{\sigma L_\beta}\!\!\cos\bigl(\max\{\theta_0-Bs,0\}\bigr)\,ds+
          \int_0^{(1-\sigma)L_\beta}\!\!\cos\bigl(\max\{\theta_1-Bs,0\}\bigr)\,ds ,
$$
The bound follows by bounding the angle to $w$ from each end. In the following test use $\bar\theta_i=\min(\pi,\theta_i(0)+G_i\beta_*H_h)$. Certified upper bounds on $\theta_i(0)$ may be used instead. If
$$
 B\sigma L_0\ge\bar\theta_0,\qquad B(1-\sigma)L_0\ge\bar\theta_1,\qquad
 b=1-\frac{1}{B}\sum_{i=0,1}(1-\cos\bar\theta_i)G_i>0,
$$
then for $0\le\beta\le\beta_*$
$$
 C_\beta-C_0\ \ge\ b(L_\beta-L_0)\ \ge\ b\beta H_h\mu_{h0}. \tag{3}
$$
Indeed the two angular turn allowances both fit, so $C_\beta=L_\beta-\sum_i(\theta_i-\sin\theta_i)/B$. The spherical triangle inequality gives $|\theta_i(\beta_2)-\theta_i(\beta_1)|\le|\alpha_i(\beta_2)-\alpha_i(\beta_1)|$. Integrate (2) using the Lipschitz constant $1-\cos\bar\theta_i$ of $\theta-\sin\theta$ on the indicated interval. A single curvature-admissible $\beta_*$ for which $b\beta_*H_h\mu_{h0}$ exceeds a rigorous **upper** bound on $w\cdot(Y_1-Y_0)-C_0$ for every member pays all these registered directional tests. A positive lower bound from an old exclusion alone does not give the required increment. If the sufficient estimate loses too much, (1) and the two original positive-part integrals give a one-dimensional direct evaluation.

To choose support on an actual whole trial $Y$, one can first compare its measured radial Schur complement $|Y_r|^2-\langle Y_r,Y_u\rangle^2/|Y_u|^2$ with $\lambda^2$ on the candidate intervals. This locates places where an increase is also compatible with the measured metric. After the choice one must check the full angular Gram, all other endpoint, frame, curvature and normal-ball conditions on that single metric. Passing (3) does not construct the joining annulus or establish a time family. The [two actual diagonal exclusions](R938-the-exact-registered-relief-shoulder-and-spindle-cannot-be-joined-thickly-on-the-admitted-rational-metric.md) furnish two concrete directions on which to try this operation with unchanged true rims.
