# Opening two elbows and bending both straight legs on a spatially moving sphere

A closed \(C^2\) family changes the original bent arms themselves. With the same initial body used for the [two-rim restriction](R940-two-complete-rim-circles-restrict-arbitrary-rigid-arm-poses-even-when-the-entire-middle-surface-is-replaced.md), it has \(D_0<2.687369\), reach at least .270259 at every time, material displacement greater than \(.30056296D_0\) for both rigid signs, and unmarked displacement greater than \(.14365677D_0\). A single explicit metric on the full material sphere gives \(E<.136116\). The surface area, enclosed volume, and integrated mean curvature are exactly constant. The required \(10^{-6}\) metric bound is still open.

Let \(r=.276,\rho=.553,\phi=1.56\) and \(e=.001\). The initial half consists of a straight middle of length \(l=.355\), a planar bend of length \(b=\rho\phi+e\), an outgoing straight leg of length .92 and a round cap with meridional turning radius .2704. Use the same curvature ramps and cap as the [spatial bridge](R940-a-spatially-bending-round-bridge-carries-two-macroscopic-rigid-arms-and-its-full-circle-registration-has-a-quantitative-obstruction.md). With old center arclength \(q\in[0,b+.92]\) measured from the rim, write \(\theta_0(q)\) for its initial angle and \(\kappa_0=\theta_0'\). Choose \(w\) to rise from 0 to 1 by the same quintic smoothstep over the first \(e\), to stay 1 through \(b+.92-e\), and then to decrease to 0 over the last \(e\). Put \(d=.128\) and
\[
 \theta_t(q)=(1+td)\theta_0(q)-\frac{td}{r}\int_0^q w,\qquad
 \kappa_t(q)=(1+td)\kappa_0(q)-\frac{td}{r}w(q).
\]
Integrate the unit tangent \((\cos\theta_t,\sin\theta_t)\) in the actual moving rim frame at every time. On the old straight outgoing leg the final curvature is \(-.46376811594\ldots\) except on its last easing. The terminal angle changes from 1.56 to .93292985507. Both caps follow their respective new end frames.

The central tube uses \(T=(\cos\alpha,\sin\alpha\cos\beta,\sin\alpha\sin\beta)\) with \(\alpha=-.1515tf,\ \beta=.009tf(1-f)\), and material normal frame angle \(q_m=.005tf-\beta\) relative to \(\partial_\alpha T,(0,-\sin\beta,\cos\beta)\). The same \(f\) as in the spatial bridge has \(f(0)=0,f(l)=1,\ 0\le f'\le1/.352\). Its derivative reaches zero at the rim. Reflect the half-body across the original half-turn and reverse the angular parameter. The old waist matching still applies with the new three amplitudes. The curvature and angular speed vanish at the rim and where each cap is attached. These give genuine \(C^2\) joints, continuously in time. For \(t>0\) the middle tangent sweeps more than one plane through the axis, so its center is truly spatial.

## The common metric

On each arm the two orthogonal metric lengths in old center and circular arclength coordinates are \(J_t=1-r\kappa_t\cos\vartheta\) and 1. Since \(0\le r\kappa_0\le w\le1\), one has \(|J_t/J_0-1|\le td\) for every material point. Use \(g_{qq}=(J_0^2+J_1^2)/2,\ g_{qv}=0,\ g_{vv}=1\). For fixed \(q,\vartheta\), \(J_t\) lies between its two positive endpoints. Thus the worst relative squared-metric error here is at most
\[
 e(d)=\frac{1-(1-d)^2}{1+(1-d)^2}<.136116.
\]
The cap is rigid and extends this metric through the end where \(J_0=J_1=1\).

On the middle put \(x=r(.1515)f'\), \(g_{ss}=[1+(1+x\cos\vartheta)^2]/2,\ g_{sv}=0,\ g_{vv}=1\). In its actual area-adapted coordinates the Gram matrix has entries \(J_t^2+h^2,h,1\). The exact curvature projections in the material directions give
\[
  |J_t-(1+tx\cos\vartheta)|\le j=x(.005+.009/4+.009),\qquad
  |h|\le H=rf'(.005+.009(.1515)^2/2).
\]
Indeed \(\kappa\cdot u=\alpha'\cos(\vartheta+q_m)+\sin\alpha\,\beta'\sin(\vartheta+q_m)\) and \(h=r(q_m'+\cos\alpha\,\beta')\). Write \(g_m=(1+(1-x)^2)/2\). The diagonal comparison with the two endpoints, the axial correction and the off-diagonal norm give the all-angle bound
\[
 e(x)+\frac{j[2(1+x)+j]+H^2}{g_m}+\frac{H}{\sqrt{g_m}}<.134920 .
\]
The common metric from the two pieces agrees at the rim.

## Complete tube and endpoints

All changing arm angles stay in \([0,1.56]\). The old and new initial curvature ramps are positive multiples of each other, the middle of the bend has positive curvature, and its final ramp decreases to the negative curvature of the outgoing leg. Thus the minimum angle is at one of the two endpoints, and the verified terminal angle stays positive. The upper bound follows from \(\kappa_t\le\kappa_0\). Also \(|\kappa_t|\le\max(1/\rho,d/r)=1/\rho\). For \(R=.270259\) each arm normal disk of radius \(r+R\) has longitudinal factor at least \(1-(r+R)/\rho>.01218\). Choose a planar coordinate whose derivative on every parallel is positive. At fixed value of this coordinate the allowed offsets form an interval by the two affine end inequalities, and their other coordinate is strictly ordered by the positive Jacobian. The binormal coordinate completes the injective normal disk map. This proof includes the change of curvature sign.

In the spatial middle, \(\cos(2\cdot.1515)-(r+R)(.1515)(1+.009)/.352>.71722\) separates all its normal disks by their final tangent. The normal plane at each rim separates the two adjacent pieces. Take any constant Bishop offset of norm at most \(r+R\) and project the parallel onto the rim tangent. Its derivative stays positive throughout each side up to the attached cap. In the right arm the \(x\)-component of its own tangent is \(\cos\theta_t\cos(.1515t)+\sin\theta_t\cos(.005t)\sin(.1515t)>0\). The entire initial right rim disk is in \(x>.26849\), so the left and right arm neighborhoods remain separate. The cap radius and end-plane inequalities from the original reference apply in the new terminal frames. This proves the stated two-sided reach for the entire closed sphere and every time.

The initial diameter and upper polar half-chord are unchanged. The terminal \(x\)-coordinate of the positive cap center is bounded below by
\[
 l\cos(.1515)+\int_0^{b+.92}P(\theta_1(q))\,dq+
 .2704 P(\theta_1(b+.92)),\qquad
 P(u)=\cos(.1515)\cos u+\sin(.1515)\cos(.005)\sin u .
\]
The true cap axial advance is at least .2704. An outward interval sum over 8,192 cells puts this expression above 1.72974285. The initial half-chord is below .92201947. Reflection, the triangle inequality and the initial diameter give the two marked signs and the claimed unmarked difference.

For any length-parametrized spatial axis, its circular tube of fixed radius \(r\) has area element \(r(1-r\kappa\cdot u)\,ds\,d\vartheta\), where \(u\) runs over the unit normal circle. For the usual outward choice of positive curvature on a convex sphere the two principal curvatures are \(1/r\) and \(-\kappa\cdot u/(1-r\kappa\cdot u)\). Integrating over \(\vartheta\) gives area \(2\pi r\) and total mean curvature \(\pi\) per unit axis length. The same normal-disk Jacobian gives volume \(\pi r^2\) per unit length. The axes retain their lengths, and the rigid end caps add constants to all three quantities.

[Physical reconstruction and interval proof](../scripts/r940_open_both_elbows_and_bend_both_previous_straight_legs_on_the_true_spatial_S2_bridge.js) · [Five sampled sections, four million ordered pairs each, and the complete uniform bounds](../computations/20261212-opening-both-physical-elbows-and-bending-the-two-straight-legs.json).
