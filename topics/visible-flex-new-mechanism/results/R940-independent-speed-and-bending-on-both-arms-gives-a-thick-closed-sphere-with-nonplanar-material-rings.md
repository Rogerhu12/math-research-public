# Independent material speed and bending in two arms of a closed moving sphere

A spatially bending middle, two opening elbows and two curving legs give a closed \(C^2\) family with \(D_0<2.687369\) and two-sided reach at least .270259 throughout. Both signs of the marked rigid-motion displacement exceed \(.30156962D_0\). The unmarked displacement exceeds \(.14466344D_0\). A positive common metric on the entire sphere has relative squared-metric error below **.124098**. The area, enclosed volume and total mean curvature are constant. At every positive time an entire registered latitude in each bent arm is nonplanar. The target of one ppm remains open.

## Material speed on the genuine moving elbows

Use the initial body, middle, rigid end disks and curvature ramps of the [previous two-elbow sphere](R940-opening-the-two-actual-elbows-and-bending-both-straight-legs-retains-the-full-tube-and-both-macroscopic-witnesses.md). Write \(r=.276,\rho=.553,\phi=1.56,e=.001,\ell=.92,b=\rho\phi+e\). On a half-arm \(0\le q\le b+\ell\), let \(\kappa_0=\theta_0'\) be the old turning rate, \(w\) the unit window on the full arm and \(w_\ell\) the unit window on the old straight leg. Both windows use the quintic smoothstep on the first and last intervals of length \(e\) of their respective supports, with a unit plateau between them. Let \(c=r\phi/(\ell-e)\), \(d=.11\). Integrate the actual center from its moving rim frame using
\[
   C_t'=v_t T(\theta_t),\qquad
   v_t=1-tdr\kappa_0+tdc w_\ell,\qquad
   \theta_t'=\mu_t=\kappa_0-\frac{td}{r}(w-cw_\ell).
\]
Here \(\int\kappa_0=\phi\) and \(\int w_\ell=\ell-e\), so every arm has exactly its initial total length. The straight-leg interior at time one now has signed physical curvature
\(-d(1-c)/[r(1+dc)]\in[-.20144439,-.20144438]\). The final arm angle is in \((1.02111159,1.02111160)\). The middle has angles \(\alpha=-.129tf,\ \beta=.009tf(1-f)\) and material normal rotation \(.005tf-\beta\) in the same moving frame as the previous sphere. Its center is spatial at positive times. All changes meet the same caps with the original joint jets. The lengths give the three conserved integrals by integrating the circular-tube Jacobian; the cap integrals are unchanged by their rigid motions.

In axial and unit angular arclength coordinates the unregistered arm metric is \(\operatorname{diag}(J_t^2,1)\), \(J_t=v_t-r\mu_t\cos\vartheta\). Set \(J_g^2=(J_0^2+J_1^2)/2\). At \(t=1\) the fraction \((J_1/J_0-1)/d\), as a function of \(u=\cos\vartheta\), equals
\[
 \frac{-a+cw_\ell+(w-cw_\ell)u}{1-au},\qquad a=r\kappa_0.
\]
Its two endpoint values lie in \([-1,1]\), using \(0\le a\le w\le1,\ 0\le cw_\ell\le w\). The denominator is positive, so the same bound holds throughout. The ratio \(J_t/J_0\) is affine in time. Relative to \(\operatorname{diag}(J_g^2,1)\) the full unregistered arm error is at most \([1-(1-d)^2]/[1+(1-d)^2]<.11600916\). In the middle the previous static axial entry with amplitude .129, unit angular entry, and zero mixed entry gives error \(<.11444427\). It matches across the arm joints and extends through the rigid caps.

## The actual registered latitude

Use on each arm the smooth change of axial material coordinate
\[
  Q=q+tB\psi(q)\cos\vartheta,\qquad B=.0006,\qquad
  \psi(q)=\bigl(1-((q-.43)/.32)^2\bigr)_+^4 .
\]
The initial chart is unchanged. This map is one-to-one with positive Jacobian. Its support, increased by \(B\) at either end, lies strictly in the constant-curvature part of the old elbow. The reference coefficient \(J_g\) is independent of \(q\) throughout this enlarged support. In a reference orthonormal frame the single varying row of the derivative minus identity is
\[
  t B\left(\psi'\cos\vartheta,-(J_g/r)\psi\sin\vartheta\right).
\]
Its norm is below .00361739 because \(\max|(1-z^2)^4{}'|=8(6/7)^3/\sqrt7\) on \([-1,1]\) and \(J_g\le(1+d)(1+r/\rho)\). The full two-sided relative error after the chart change is bounded by
\((1+.116009152)(1+.003617384)^2-1<.124098\). This also bounds the lower error by expanding both products. The change of material coordinates spends some of the improvement obtained from the independent physical speed and turning rate.

On the original material circle \(q=.43\), the two feet with \(\vartheta=\pm\pi/2\) have midpoint \(C_t(.43)\) and separation \(2r\) in the binormal direction. The other two feet, at angles 0 and \(\pi\), are on opposite sides of this station by true turning angles \(\pm\mu_t tB\). With \(\rho_t=v_t/\mu_t>r\), their four-point determinant has absolute value
\[
 4r\sin(\mu_t tB)\,[\rho_t^2-(\rho_t^2-r^2)\cos(\mu_t tB)].
\]
It is positive for all \(t>0\) and exceeds .00007113542 at \(t=1\). This supplies nonplanarity for fixed actual material labels, and places this family outside the registered circle hypothesis of [the normal-circle obstruction](R940-a-closed-tube-with-two-free-caps-cannot-move-macroscopically-at-one-ppm-while-all-its-material-rings-remain-normal-circles.md).

## Full tube and the two displacement witnesses

On the old bending part, \(w_\ell=0\). The upper physical curvature bound \(\mu_t/v_t\le1/\rho\) follows from \(a\le w\) and \(r/\rho<1\). A negative turning rate has magnitude at most \((d/r)/(1-dr/\rho)<1/\rho\). On the old straight leg the speed is at least one and \(|\mu_t|\le d/r\). All arm angles stay in \([0,\phi]\). They increase to the final bend ramp and then decrease to their positive end value. The same bound holds on the initial increasing ramp by the common smoothstep in \(w,\kappa_0\).

Every normal disk of radius \(r+.270259\) in an arm has positive longitudinal Jacobian, with normalized lower bound .01218987. Projection onto a direction bisecting the arm tangent interval is strictly increasing along each of its planar parallels. At a fixed projected value, the allowed parallel offsets form an interval, and the other projection is strictly ordered by the Jacobian. The arm's constant binormal coordinate gives the full three-dimensional disk separation. The middle-disk separation margin is greater than .76490897. At each rim the shared rim tangent orders all neighboring disks on either side. The entire right rim disk lies in \(x>.28177818\), and all right-arm parallels advance in \(x\) through the attached rigid cap's end plane. The left half is its original half-turn image. These are the complete two-sided normal-disk and cap separations of the previous body. Changing the speed multiplies the axial derivative by a positive factor, and the registration leaves the physical surface intact.

For the terminal right pole write \(P(u)=\cos(.129)\cos u+\sin(.129)\cos(.005)\sin u\). Its \(x\)-coordinate is bounded below by
\[
  .355\cos(.129)+\int_0^{b+\ell}v_1(q)P(\theta_1(q))\,dq
       +.2704P(\theta_1(b+\ell))>1.73244813 .
\]
This integral uses 16,384 outward-rounded cells. Combining it with the true initial polar half-chord \(<.92201947\) and the initial diameter limit gives both signed marked bounds and the unmarked bound above. The directed proof is uniform in the material and time variables. A separate audit evaluates the true two-jets and 7,703,400 ordered two-foot tests at each of five times.

[Physical reconstruction and directed proof](../scripts/r940_change_material_speed_and_curvature_of_both_spatial_arms_with_nonplanar_registered_rings.js) · [All bounds and finite samples](../computations/20261212-spatial-arms-with-exact-length-compensation-and-nonplanar-material-rings.json).
