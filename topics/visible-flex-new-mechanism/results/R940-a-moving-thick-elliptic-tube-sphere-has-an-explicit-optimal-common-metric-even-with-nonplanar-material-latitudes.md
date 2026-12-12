# A moving thick sphere with elliptic sections and an optimal common metric

On a single closed \(C^2\) sphere family, the best full registered relative squared-metric error over all static positive metrics is exactly
\[
 E_*=\frac{1-(897/1000)^2}{1+(897/1000)^2}=.10827331571548\ldots .
\]
Every physical section has two-sided reach at least .26890939411. The actual initial diameter is below 2.687369. Both signs of the marked displacement exceed \(.30161047D_0\), and the unmarked displacement exceeds \(.14470429D_0\). The full area, enclosed volume, and total mean curvature stay constant. At every positive time a labeled closed latitude in each arm is nonplanar. The upper and lower error bounds apply to this same physical family and its stated material registration.

## Construction of the surface

Use the pieces and smoothstep ramps of the [two-speed circular bridge](R940-independent-speed-and-bending-on-both-arms-gives-a-thick-closed-sphere-with-nonplanar-material-rings.md). The middle half-length is \(l=.355\), the initial elbow radius \(\rho=.553\), turn \(\phi=1.56\), easing width \(e=.001\), previous straight-leg length \(\ell=.92\), and \(b=\rho\phi+e\). Replace the physical circle with an ellipse
\[
 \beta(\vartheta)=(r\cos\vartheta,\sigma r\sin\vartheta),\qquad r=.276,\quad \sigma=.9975 .
\]
It travels in a **parallel normal frame** \(E_1,E_2\) along the center, so all longitudinal derivatives of the frame are tangent to the center curve. Each end cap receives the same transverse contraction in its own end frame. The material angular speed of the ellipse along a section is \(L_\beta=|\beta'|\).

In the spatial middle take \(\alpha=-.1285tf,\ \beta_0=.002tf(1-f)\), using the old middle profile \(f\). For the moving tangent \(T=(\cos\alpha,\sin\alpha\cos\beta_0,\sin\alpha\sin\beta_0)\), rotate the latitude frame \((T_\alpha,(0,-\sin\beta_0,\cos\beta_0))\) by the true parallel angle
\[
 \chi(f)=-.002t\int_0^f(1-2u)\cos(.1285tu)\,du .
\]
Thus \(\chi'=-\cos\alpha\,\beta_0'\) in the longitudinal variable. The finite physical evaluator uses the ten cosine-series terms, while the uniform proof uses the defining integral and its derivative. The dropped angle is bounded by \(.002(.1285)^{20}/20!<2\cdot10^{-38}\).

In each arm start the planar bend in the terminal \(T,E_1\) plane of this middle. Let \(W\) be the quintic-eased window on \([0,b+\ell]\). Put \(c=.98,\ d=.103\), and use the same easing for a second window \(W_l\), now confined to the **last** \(r\phi/c+e\) of the old straight leg. In the old material coordinate \(q\), set
\[
 C_t'=v_t T,\quad v_t=1-tdr\kappa_0+tdcW_l,\quad
 \theta_t'=\mu_t=\kappa_0-td(W-cW_l)/r.
\]
The integral of \(v_t\) is independent of time. The terminal arm angle is in \((1.05540449,1.05540450)\). The curvatures of the new leg before and inside the tail plateau are \(-td/r\) and \(-td(1-c)/[r(1+tdc)]\), respectively. The half-turn construction at the waist uses the original frame orientation and reversed material angle. At the rim and cap boundaries the curvature and frame twisting speed vanish continuously. At the waist \(T(0)=e_x,\ E_1(0)=e_y,\ E_2(0)=e_z\). The first transverse derivative of \(T\) has only an \(e_y\) component, and the derivative of that curvature component vanishes there. The parallel frame and its second derivatives therefore match under the same half-turn. This gives a closed spatially \(C^2\) film.

## The fixed chart and the exact optimal error

The raw Gram on the arms is \(\operatorname{diag}(J_t^2,L_\beta^2)\) with \(J_t=v_t-r\mu_t\cos\vartheta\). Start with the raw static metric \(\bar g=\operatorname{diag}((J_0^2+J_1^2)/2,L_\beta^2)\). As on the circular arms, \(|J_t/J_0-1|\le d\) by comparing the two extremal values of \(\cos\vartheta\). On the middle use \((1+(1+r\cdot.1285 f'\cos\vartheta)^2)/2\) for the longitudinal entry and \(L_\beta^2\) for the angular entry. The parallel frame makes the mixed term exactly zero. For \(x=r\cdot.1285 f'\) the deviation of the true longitudinal coefficient from \(1+tx\cos\vartheta\) is at most \(x(.002)(5/4+.1285^2/4)\), using \(|\chi+\beta_0|\le .002(.1285)^2/4\). The resulting complete middle squared-metric error is below .10641835. The caps are rigid.

Change the physical material map by \(\Phi_t(q,\vartheta)=(q+tB\psi(q)h(\vartheta),\vartheta)\), where \(B=.001\),
\[
 \psi=(1-((q-.43)/.32)^2)_+^4,\qquad
 h=(1-((\vartheta-\pi/2)/.4)^2)_+^4
\]
on the angular window around \(\pi/2\), extended periodically by zero. Take **one** static metric \(g=\Phi_{1/2}^*\bar g\). The full source of \(\Phi_t-\mathrm{Id}\), with a .001 enlargement, lies in the constant part of the old bend. Both \(\bar g\) entries are independent of \(q\) there. The coordinate maps have strictly positive determinant.

On this angular sector, \(a=r/\rho,\ u=\sin(.4)\) give
\[
 |J_1/J_0-1|\le d(a+u)/(1+au).
\]
This follows directly from \(W=1,\ W_l=0\) and the increasing function \((z-a)/(1-az)\) for \(z=\cos\vartheta\). The unwarped local error is below .07955081. In a \(\bar g\)-orthonormal frame write \(D\Phi_t=I+tV\). With \(H=8(6/7)^3/\sqrt7\) and \(J_g\le(1+d)(1+au)\),
\[
 \|V\|\le B H\sqrt{(.32)^{-2}+(J_g/(.4\sigma r))^2}<.02354307 .
\]
Hence \(\|D\Phi_tD\Phi_{1/2}^{-1}-I\|\le \|V\|/(2-\|V\|)<.01191175\). Multiplying the two-sided squared-length bounds gives error \(<.10542267\) on the complete warped sector. The other arm directions retain the raw bound \(E_*\).

In particular \(q=.43,\vartheta=\pi\) stays outside the altered sector, and its longitudinal length has the endpoint ratio \(J_1/J_0=1-d\). For any positive comparison value on that single tangent vector, the larger of its two relative errors is at least \([1-(1-d)^2]/[1+(1-d)^2]\). This attains the whole-sphere upper bound, even allowing arbitrary nondiagonal static metrics.

To check nonplanarity directly, on the original ring \(q=.43\) the feet at \(0,\pi,3\pi/2\) remain in the same normal plane. Their triangle has double area \(2\sigma r^2\). The fourth foot, at \(\pi/2\), has tangent displacement \((v_t/\mu_t)\sin(\mu_t tB)\) from this plane. Their absolute four-point determinant is strictly positive for every \(t>0\) and exceeds .00014415871 at \(t=1\).

## Complete two-sided tube, moments and displacement

The ellipse has minimum radius of curvature \(\sigma^2r>.27462172\). Every signed parallel on the smaller tube has a simple closed planar section. In a parallel frame the true side normal is the ordinary planar cross-section normal. Its full normal offset is in the old center normal disk of radius \(r+.270259\). The arm satisfies \(|\mu_t/v_t|\le1/\rho\) and all its angles are in \([0,\phi]\); the tail has positive speed, \(W-cW_l\ge0\), and the terminal angle stays positive. The [center-disk and rim-plane proof](R940-independent-speed-and-bending-on-both-arms-gives-a-thick-closed-sphere-with-nonplanar-material-rings.md) applies with lower margins .01218987 in each arm, .76734246 in the middle and .28207184 for the right/left separation. Hence there are no two normal feet within these sides, including pairs across the middle.

Inside a rigid contracted cap, affine transfer gives reach at least \(R=\sigma^2(.270259)>.26890939411\): the minimum and maximum stretches are \(\sigma,1\). This uses the old closed round reference for any two feet on the cap. For the separating end plane the new axial normal component is \(N_T/\|L^{-T}N\|\) under the cap contraction \(L\). Its absolute value is at most the old value; the cap position along the axis is unchanged. Thus all its positive and negative normal layers stay on the prescribed exterior side of the rim plane. This combines the cap pair tests with the side-disk tests. At time zero every current foot lies in the segment between two points of the former round section, including through the caps. Consequently the true initial diameter is bounded by the former upper limit of 2.687369.

In cross arclength \(w\), writing \(b(w)\) for the elliptic boundary position and \(\nu(w)\) for its outward normal, the side first form is \((v-\mu\cdot b)^2dq^2+dw^2\). Its principal curvatures are the signed planar curvature \(\kappa_\beta\) and \(-\mu\cdot\nu/(v-\mu\cdot b)\). The boundary integrals of \(b,\kappa_\beta b,\nu\) vanish, as does the filled ellipse's first moment. Each section contributes \(v\operatorname{Per}(\beta)\) to area, \(\pi v\) to total mean curvature and \(v\operatorname{Area}(\beta)\) to volume per \(dq\). Combined with the conserved center lengths and rigid caps, these formulas prove the three exact identities.

The original polar half-chord is below .92201947. The positive end-pole \(x\) coordinate at time one exceeds 1.73255792 by directed quadrature over 16,384 intervals of the actual speed and angle. The angular modulation and cap contraction leave these two pole labels fixed. Their separation and the initial diameter give the two signed marked and unmarked bounds stated above. A five-time direct evaluation of the actual two-jets includes 8,853,600 ordered ordinary-foot tests at each time.

[Source and interval certificate](../scripts/r940_carry_closed_elliptic_sections_in_parallel_normal_frames_and_enclose_the_exact_registered_metric_radius.js) · [Bounds and physical samples](../computations/20261212-closed-bishop-ellipse-tube-sphere-and-its-optimal-static-metric.json).
