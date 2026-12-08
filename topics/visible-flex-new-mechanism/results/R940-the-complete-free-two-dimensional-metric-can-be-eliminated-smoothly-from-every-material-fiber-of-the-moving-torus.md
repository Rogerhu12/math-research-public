# A smooth, coordinate-independent common tensor with a tunable comparison to every SPD target

Let $G_i$ be the complete two-dimensional material Gram matrices at $m$ registered phases. Write $a_i=\frac12\log\det G_i$ and $X_i=e^{-a_i}G_i$. Determinant-one positive matrices form the hyperbolic plane for the distance $d(X,Y)=\operatorname{acosh}(\operatorname{tr}(Y^{-1}X)/2)$. For a candidate $H=e^bY$, the two generalized log eigenvalues of $(G_i,H)$ are $a_i-b\pm d(X_i,Y)$. The log-spectral error is exactly $|a_i-b|+d(X_i,Y)$.

At fixed $Y$, put $U=\max_i(a_i+d_i)$ and $V=\max_i(-a_i+d_i)$. The exact scalar minimizer and error are $b=(U-V)/2$ and $R=(U+V)/2$. This eliminates the area scale without requiring equal determinants across phases.

## A spatially regular target

Lift each $X_i$ the same distance $\eta>0$ in an orthogonal direction into hyperbolic three-space, and keep $Y$ in the equatorial hyperbolic plane. The distance to that lifted point is

$$d_i^\eta=\operatorname{acosh}(\cosh\eta\cosh d_i),\qquad d_i\le d_i^\eta\le d_i+\eta.$$

Its Hessian on the plane is $\coth d_i^\eta (g-d d_i^\eta\otimes d d_i^\eta)$. The gradient norm is strictly below one because the target is off the plane. In fact $1-|\nabla d_i^\eta|^2=\sinh^2\eta/\sinh^2 d_i^\eta$. Each distance is strictly convex. Replace the two maxima by the unnormalized log-sum-exp with inverse scale $\beta>0$, using $d_i^\eta$ in both. Denote their half-sum by $F_{\beta,\eta}(Y)$. This function tends to infinity at infinity. Its Hessian is the sum of positive distance Hessians and two nonnegative gradient covariance matrices. It has a unique minimizer. The implicit function theorem supplies a target with the same material regularity as the input Gram data. The half-difference of the two log-sums at that minimizer supplies $b$.

If $R_*$ is the optimum over all positive target tensors, the resulting actual maximum log error is between $R_*$ and $R_*+\eta+(\log m)/\beta$. This holds at each material point. It follows by bounding each log-sum between its maximum and the maximum plus $(\log m)/\beta$, and applying the two distance bounds. Under any common change of material basis $C$, all $a_i$ change by $\log|\det C|$, the $X_i$ undergo a single hyperbolic isometry, and the target changes by $H\mapsto C^T H C$. In particular the construction supplies a single tensor field on the material torus. At the finite phase list it depends on both components of shear and the area scale. Control between these phases needs an additional time estimate or an independent check.

## Whole-field derivative and optimization error

Let $p_i,q_i$ be the softmax weights for $a_i+d_i^\eta$ and $-a_i+d_i^\eta$. Set $w_i=(p_i+q_i)/2$, $s_i=(p_i-q_i)/2$, and $c_i=\cosh d(X_i,Y)$. At the minimizer, the Gram covector for the value of $F_{\beta,\eta}$ is

$$
L_i=\frac{s_i}{2}G_i^{-1}+
 \frac{w_i\cosh\eta}{2\sinh d_i^\eta}
 \left(e^{-a_i}Y^{-1}-c_iG_i^{-1}\right).
$$

This follows by differentiating the trace formula and using vanishing center gradient. For an immersion with tangent rows $T_i$ the physical two-derivative load is $2L_iT_i$. Conversion to world/material controls therefore uses their actual first-jet derivatives. A nonstationary numerical center has a separately reported residual.

There are two independent comparison bounds for a proposed numerical center. A minimizing center lies in the closed hyperbolic convex hull of the $X_i$: projection decreases each distance. Its distance from any candidate $Y$ is at most $D=\max_i d_i(Y)$. Convexity gives $R_*\ge F_{\beta,\eta}(Y)-D|\nabla F_{\beta,\eta}(Y)|-\eta-(\log m)/\beta$. For any probability vectors $p,q$, use the individual true distance supporting planes, with a zero subgradient allowed at coincidence, to obtain

$$
R_*\ \ge\ \sum_i (s_i a_i+w_i d_i)
             -D\left|\sum_iw_i\nabla d_i\right|.
$$

The actual maximum log error of the instantiated target gives the opposite bound. The implementation uses the hyperboloid model, a two-variable damped Newton iteration, both bounds, and complete world covectors. Mathematical inequalities above are exact. Numerical values require their own arithmetic and physical registration audit.

## Return loads from a time outside the 33 defining phases

The same target $H(x)$ is used for every tested time at a fixed material point. A phase evaluated between the defining knots can control the actual spectral error. Its source load therefore has a direct term at that phase **and** an implicit target term distributed over the defining Gram matrices. For a fixed material direction $v$, an extremal generalized eigenvalue $\lambda$, and sign $\sigma=\operatorname{sgn}\log\lambda$, normalize $v^THv=1$. The two covectors for the signed directional log ratio are $\sigma vv^T/\lambda$ on the query Gram and $-\sigma vv^T$ on the target. The expression is valid for a chosen supporting direction at a repeated eigenvalue. The finite acceptance test reevaluates both eigenvalues.

For an arbitrary target covector $P$, write $t_b=P:H$ and let $E_1,E_2$ be an orthonormal basis of the hyperbolic tangent plane at $Y$. The total covector on its center is $p_j=e^bP:(D_{E_j}Y)+t_b D_{E_j}b$. Stationarity of the two-variable minimizer supplies the adjoint $k=-(\operatorname{Hess}_Y F)^{-1}p$. With the center held fixed in the remaining differentiations, the total load on phase $i$ of the defining list is
$$t_b\,D_{G_i}b+k\cdot D_{G_i}(\nabla_YF).$$
The implementation evaluates both derivatives analytically in the hyperboloid model. It retains the derivative of the normalized area factor in $X_i=e^{-a_i}G_i$, the variation of both phase probability weights, and the dependence of the distance gradient on the data. It tests a nonzero combined world/material variation against finite differences of the actual fixed-ray quotient with the 33-phase target recomputed after both signed perturbations. The full error at the 97 audit times is then measured against this same rule on two independent spatial layouts. A continuous-time upper bound would additionally follow from an a priori Thompson-speed bound times the maximum distance to a sampled phase; no such accuracy is assumed for the reported finite audit.

Scaling the fitted tensor by $\cosh F_{\beta,\eta}$ also gives relative Gram bounds directly. Since each fitted log eigenvalue lies in $[-F_{\beta,\eta},F_{\beta,\eta}]$, every fitted relative eigenvalue of the scaled target lies in $[1-\tanh F_{\beta,\eta},1+\tanh F_{\beta,\eta}]$. The independent time audit measures both targets. For exactly two phases, symmetry and strict convexity give their geometric mean for every positive $\eta,\beta$. The implementation independently checks the matrix identity $HA^{-1}H=B$ and the adjoint of its Sylvester equation on genuine material samples.

In the time-query adjoint the cross Hessian of $d^\eta=f(d)$ transports tangent vectors parallel along the hyperbolic geodesic, with signed radial factor $-f''(d)$ and transverse factor $-f'(d)/\sinh d$. Their magnitudes are $\cosh\eta\cosh d\,\sinh^2\eta/\sinh^3 d^\eta$ and $\cosh\eta/\sinh d^\eta$. At coincidence they agree. Both the center Hessian and data response can be evaluated with positive radial/transverse factors, avoiding cancellation between terms proportional to $\beta$. The native driver also searches the time and both material coordinates around the most expensive held samples; those local searches give measured extrema rather than a continuous upper bound.

## A physical field from the measured complete tensor stress

For a finite set of material/time positions $(t_i,p_i)$ with tangent rows $T_i$ and symmetric Gram loads $L_i$, the physical work of an ambient displacement $V$ is $\sum_i M_i:DV(t_i,p_i)$, where $M_i=2T_i^T L_i T_i$. Both the directly observed phase and the 33 target-defining phase loads are included. A scalar spacetime Gaussian kernel gives the Riesz representative by differentiating its spatial source coordinate. The resulting vector field is a sum of $K(t,x;t_i,p_i)M_i(x-p_i)/\ell^2$ for common spatial width $\ell$ and temporal width. Its negative has nonpositive finite work, strictly negative when the resulting linear functional is nonzero. This is the reproducing property applied to the same finite collection of world derivatives. No claim about the unsampled maximum follows from that sign.

The driver protects complete world two-jets at a separate set of moving focal contacts. In each of their disjoint balls use the mask $\chi=1-(1-s)^5(1+5s)$, $s=|x-p|^2/R^2$, extended by one outside. The value, ambient gradient, and ambient Hessian vanish at each protected center. Normalize the mask by $m(t)=(1+\sum_iR_i(t)^{-1})^{-1}$; both $m$ and $m/R_{\min}$ are at most one. For a finite stress work applied to $m\chi V$, the Gaussian derivative sources are $m\chi M_i$ and the zero-order Gaussian sources are $mM_i\nabla\chi$. This step keeps the physical descent property while the field also acts outside the contact balls. The maximum mask gradient is less than $2.391/R$, so a normalized field has a uniform analytic spatial Lipschitz bound. The output saves all generating spacetime points, signed loads, source and guard widths, true material stations and a finite-difference test with the common target recomputed. A new finite physical step still needs the actual density, reach, and displacement gates on the whole torus.

## Returned three-step physical field

Run **48024735355**, job **147334619111**, started from the preceding six accepted steps and accepted three more. The full archived field is **16154075392**, 24,793,041 bytes, SHA-256 `c5cd53889e3ba7374619f8760c4fb15c7b54f45d2a10a543101da97a3cec41a4`. Its seven verified inputs were staged in **16151781369**, 171,036,622 bytes, SHA-256 `0efe273af90c3287cface23cb52e7c30999d2eb4e348b15ab330a10a12a64849`.

The independent 97-time, 113 by 47 material audit used the same 33-time rule for the target at every material point. The largest absolute log eigenvalue fell from **0.1940544842 to 0.1857527127**. Four spatial and temporal refinements around observed peaks changed the respective endpoint prices to **0.1946402104 and 0.1858110041**. The final ordinary maximum relative Gram error was **0.2041080481**. Balancing the target gave **0.1836454034**. The numerical lower bound on the log radius of *any* SPD at an included final material fiber was **0.1857173559**. The two-phase geometric mean and independent Sylvester adjoint checks gave relative errors **2.84e−16 and 4.77e−14**, and a nonorthogonal change of coordinates gave **1.59e−11**. In the original five-point joint derivative check all five worst 97-time queries were at the final defining phase; the last finite-difference errors were **5.19e−9 and 7.86e−9**. Testing the implicit target derivative on genuinely excluded phases requires choosing them explicitly.

The independent 65-time focal and rolling radii were **0.9489773234** and **1.1357109127, 0.9494015074, 0.9493995452**. The initial and terminal sampled diameters were **9.4792233752 and 12.9932842081**, the minimum sampled rolling margin was **0.0010549859**, and a fixed marked pair gave half-chord change **3.9998103686**. The four positive-density peak estimates were **0.24498324, 0.30009852, 0.34475980, 0.37107594**. The two period components and the area had log spans **0.0000781615, 0.0000176795, 0.0000508685** in source order.

All eleven inspected fibers had a negative principal load. The smallest normalized principal load was **−0.4999998854**. The pointwise sum of scale work had absolute value at most **2.40e−14**. For the 364-source Gaussian with eight protected moving contacts, the positive representative had measured signed work **0.001557090389**; its negative is the descent direction. Centered evaluations of the actual relative directional ratios had error below **7.5e−12**. This is a derivative on the measured atoms. On this changed physical field continuous reach and a fixed common metric within 1 ppm remain open.
