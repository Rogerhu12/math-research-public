# A thick moving sphere preserves both principal curvatures and the area element at every material point

There is a continuous family of closed \(C^2\) embedded spheres with \(D_0<2.650502\), two-sided reach at least .270259, material motion greater than \(.31294696D_0\) for both rigid signs and unmarked motion greater than \(.15118356D_0\). At each individual material point its two principal curvatures and its area element remain exactly constant. The entire covariant tensor \(\mathrm{II}_t-\mathrm{I}_t/r\) is constant too, with \(r=.276\) and the convex-positive choice of shape operator. Every parallel surface at a common regular signed distance has the same pointwise area density throughout this motion.

The optimal common registered metric on this family has relative error between .23689 and .236891. At the terminal time the intrinsic Dirichlet energy of Gauss curvature is greater than its initial value by more than 133.06659. This last conclusion rules out exact isometry even with arbitrary changes of material registration. Its proof does not supply a one-ppm obstruction for unrestricted registration.

### The actual spatial curve and its two end caps

In a unit-speed moving frame \(T,n,b\), prescribe \(T'=\kappa n,\ n'=-\kappa T+t\tau_1 b,\ b'=-t\tau_1 n\). Start the positive half at \(C(0)=0\) in the standard \(x,y,z\) frame and integrate \(C'=T\). In the middle of half-length \(l=.355\) take \(\kappa=.045 f'\) and \(\tau_1=.6 f'\), with \(f\) the same increasing coordinate as in the [spatial middle construction](R940-a-spatially-bending-round-bridge-carries-two-macroscopic-rigid-arms-and-its-full-circle-registration-has-a-quantitative-obstruction.md). Its derivative is \(1/.352\) up to \(l-.006\), then tapers smoothly to zero with \(f(l)=1\).

Next take a bend of total angle \(\phi=1.515\), radius \(\rho=.553\) and length \(\rho\phi+.001\). The curvature increases from zero on a .001 quintic ramp, stays at \(1/\rho\) on the central part, and decreases to zero on the last .001. Choose \(\tau_1=.475\kappa\) throughout the bend. Follow it by a straight .92 leg and the same rounded cap with meridional radius .2704 and excess arclength .0002 as in the spatial construction. Reflect this entire half by the half-turn \((x,y,z)\mapsto(-x,y,-z)\), replacing the circular coordinate \(\theta\) by \(-\theta\). All changing curvatures and twists and their first derivatives reach zero at transitions. Around the middle section the coefficients are constant and the constant-generator rotation obeys that half-turn symmetry, giving matching two-jets. Both the middle and the two side bends contain open genuine helical pieces at positive times.

These frames have explicit real positions. On the first block the frame is obtained by Rodrigues rotation about \((.6t,0,.045)\), with angle \(|(.6t,0,.045)|f(s)\). On the second block rotate in the actual terminal middle frame about \((.475t,0,1)\), with angle \(\sqrt{1+(.475t)^2}\int\kappa\). The attached cap again follows the true terminal frame.

### All material values and the common metric

The circular tube is \(X_t=C_t+r u\), \(u=\cos\theta\,n+\sin\theta\,b\). Write \(J=1-r\kappa\cos\theta\), \(B=d\theta+t\tau_1 ds\). Its forms and area are
\[
 \mathrm I_t=J^2 ds^2+r^2 B^2,\qquad
 \mathrm {II}_t=-\kappa\cos\theta\,J ds^2+rB^2,\qquad
 dA_t=rJ\,ds\,d\theta .
\]
Hence the principal values are \(1/r\) and \(-\kappa\cos\theta/J\) at the very same material point for every \(t\). Also \(\mathrm{II}_t-\mathrm I_t/r=-(J/r)\,ds^2\). On both caps the entire forms are individually unchanged. The regular parallel area formula now gives the claimed pointwise area equality for every signed offset in the tube. The enclosed volume is constant by integrating the normal disk Jacobian along the fixed length of the central curve.

Take the static metric \((\mathrm I_0+\mathrm I_1)/2\). At a fixed material point write \(m=r|\tau_1|/J\). In the frame shifted by half of the angular shear the two end matrices have the same diagonal and opposite off-diagonals. Directly testing their two determinants shows that every intervening shear is within \(m/\sqrt{4+m^2}\) of their average. For completeness, after whitening the average the normalized difference has form \(\left(\begin{smallmatrix}(u^2-k^2)/(1+k^2)&u/\sqrt{1+k^2}\\u/\sqrt{1+k^2}&0\end{smallmatrix}\right)\), with \(k=m/2,\ |u|\le k\). The two determinant inequalities at \(k/\sqrt{1+k^2}\) are affine in \(u^2\) and hold throughout. The two extremes alone force this same lower bound for every possible static positive tensor since their larger generalized eigenvalue is \((\sqrt{4+m^2}+m)^2/4\). The maximum \(m=.276(.6)/(.352-.276(.045))\) occurs on a constant-curvature part of the middle at \(\theta=0\). The two end caps can use their own fixed metric.

### A normal-disk separation valid in space

A unit-speed space curve of total absolute turn less than \(\pi\) has disjoint normal disks of radius \(b_*<1/\|\kappa\|_\infty\). Given any two different feet \(s_1,s_2\), choose \(s_*\) halfway through their accumulated absolute turn. Each intervening tangent has positive scalar product with \(T(s_*)\). For either candidate offset \(W\) transport it separately parallel in the normal plane. Then
\[
  (C+W)'=(1-W\cdot C'')\,T .
\]
The projection on \(T(s_*)\) grows strictly, and both transported offsets at \(s_*\) have zero projection on that direction. The two original points therefore lie on opposite sides of its normal plane. This includes straight pieces and straight extensions at the ends.

Here the complete center curve has total absolute turn \(2(.045+1.515)=3.12\) at every time and curvature bounded by \(1/.553\). Apply the preceding argument to \(b_*=r+.270259\), for which the longitudinal factor exceeds .01218987. The meridional cap tests \(A+.270259\cos\vartheta<r,\ B\ge .270259\sin\vartheta\) hold in the straight end extensions as in the [closed cap proof](R940-both-ends-of-the-warped-Hu-annulus-admit-a-closed-initial-sphere-with-the-required-diameter-relative-reach.md). All their signed normal offsets are in the corresponding straight-end coordinate range, so that caps and tube also have unique feet jointly.

A directed integration of the center coordinates encloses the initial body in a ball about \((0,.93,0)\), using the norm at the two ends of each straight segment and the unit-speed interval bound between each pair of curve samples. Adding the tube and cap radius gives the stated initial diameter. The same 4,000 interval cells per true curvature block enclose the initial polar half-chord in \([.89615627,.89649648]\) and its terminal value in \([1.72596276,1.72669995]\). The half-chord change gives the two marked signs. Comparing the final full chord with the old diameter gives the unmarked distance.

### A curvature observable that detects the motion

On the tube \(K=-\kappa\cos\theta/(rJ)\), a material function independent of \(t\). Its intrinsic energy nevertheless changes. \(K_s\) is even and \(K_\theta\) odd in \(\theta\). Thus in the full angular integral the mixed term in \((K_s-t\tau_1K_\theta)^2\) vanishes and
\[
 \int|\nabla K|^2\,dA_t-\int|\nabla K|^2\,dA_0
 =t^2\int\frac{r\tau_1^2 K_\theta^2}{J}\,ds\,d\theta
 =\frac{\pi t^2}{r}\int\kappa^2\tau_1^2
       \frac{1+(r\kappa)^2/4}{(1-(r\kappa)^2)^{7/2}}\,ds .
\]
For the second equality, differentiate \(\int_0^{2\pi}(1-v\cos\theta)^{-3}d\theta=\pi(2+v^2)(1-v^2)^{-5/2}\) and integrate \(\partial_\theta[\sin\theta/(1-v\cos\theta)^4]\) over the circle. The two constant-curvature elbow interiors alone give the terminal lower bound. Curvature is continuous across the joints and piecewise Lipschitz on this sphere, so its weak Dirichlet energy has no additional seam contribution. Exact isometry preserves this intrinsic scalar energy for every registration.

[Physical reconstruction and interval checks](../scripts/r940_turn_the_Hu_center_and_both_elbows_into_space_curves_with_the_same_two_principal_curvatures_at_every_material_point.js) · [Directed bounds and all five world checks](../computations/20261212-spatial-tube-with-the-same-two-principal-curvatures-and-area-at-every-material-point.json).
