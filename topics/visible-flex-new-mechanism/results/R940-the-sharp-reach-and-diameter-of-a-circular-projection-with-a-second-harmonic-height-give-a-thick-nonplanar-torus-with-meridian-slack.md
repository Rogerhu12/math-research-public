# A sharp two-point reach and diameter calculation gives a nonplanar closed torus with meridian bending room

**Proved.** For \(R>0\) and real \(a\), the analytic closed embedded axis
\[
 \Lambda(t)=(R\cos t,R\sin t,a\cos 2t)
\]
has reach \(R^2/\sqrt{R^2+16a^2}\). If \(|a|\le R/2\), its diameter is \(2R\). In particular, at \(R=11/5,\ a=9/50\), the ordinary tube boundary of radius one is an analytic embedded closed torus of exact reach one and exact diameter \(32/5\). Its specified reach threshold is \(16/25\). It has room for a \(9/25\) decrease of reach in a subsequent genuine deformation.

## Complete pair calculation

Write \(e_r(t)=(\cos t,\sin t,0)\), \(s=\sin \delta,\ c=\cos\delta\). Subtract the tangent \(\sin\delta\,\Lambda'(t)\) from the chord \(\Lambda(t+\delta)-\Lambda(t)\). The horizontal remainder is \(R(c-1)e_r(t)\); the vertical remainder equals
\[
  2a(1-c)\big[-(1+c)\cos 2t+s\sin 2t\big].
\]
The transverse length is therefore at most \((1-c)\sqrt{R^2+16a^2}\), while the horizontal part of the full chord has squared length \(2R^2(1-c)\). The reach two-point criterion for smooth compact embedded curves gives the stated lower bound, including pairs arbitrarily close to the diagonal. At \(t=0\), the velocity is orthogonal to the acceleration, the speed is \(R\), and \(|\Lambda''|=\sqrt{R^2+16a^2}\). Its focal radius gives equality.

Setting \(v=\sin^2(\delta/2)\) and maximizing the vertical chord over \(t\) gives the exact squared maximal chord at this separation, \(4R^2v+16a^2v(1-v)\). Its derivative in \(v\) is at least \(4R^2-16a^2\), so when \(|a|\le R/2\) its maximum occurs at \(v=1\), where every horizontal antipodal pair realizes \(2R\).

For any \(0<\rho<\operatorname{reach}\Lambda\), the radius-\(\rho\) boundary has reach at least \(\min(\rho,\operatorname{reach}\Lambda-\rho)\). This follows by composing the unique normal projection to the axis with radial projection within its normal disks, both inside and outside the solid tube. The axis has multiple nearest boundary points at distance \(\rho\), giving the upper bound \(\rho\). The diameter of the solid parallel body is the axis diameter plus \(2\rho\) by the farthest-pair support direction, and a diameter of this body is attained on its boundary. For \(R=11/5,\ a=9/50\) the squared reach of the axis is \((11/5)^4/((11/5)^2+16(9/50)^2)>4\), so equality of the boundary reach with one follows.

Continuous scaling of the ambient construction preserves these ratios. Holding every later image within the class of round tubes can impose strong intrinsic restrictions. The proven initial object supplies no later image, common metric family or macroscopic motion.