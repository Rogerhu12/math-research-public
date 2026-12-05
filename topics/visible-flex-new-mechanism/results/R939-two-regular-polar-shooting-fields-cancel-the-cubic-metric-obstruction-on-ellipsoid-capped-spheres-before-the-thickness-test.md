# Two regular polar shooting fields cancel the computed cubic period on two exact-metric base spheres

This calculation changes the base metric across designs. After selecting each base, every forced metric equation uses the same induced metric throughout the calculation. Both simultaneous first- and third-order candidates obtained here exceed their allowable waist curvature for the full initial diameter. A subsequent search therefore has to shorten the physical caps or change the waist.

Use [the closed two-cap variation equations](R939-a-thick-closed-two-cap-sphere-carries-a-standing-infinitesimal-bending-and-a-scalar-third-order-fixed-metric-test.md). The waist radius below the Hermite splice is \(\tau\sqrt{1+z^2}\). Each ellipsoidal cap has center height, horizontal semiaxis, and vertical semiaxis
\[
 z_c=(1+\lambda^2\tau^2)x,\qquad S=\tau\sqrt{1+(1+\lambda^2\tau^2)x^2},\qquad H=\lambda S .
\]
Its profile is \(R=S\sin\Theta,\ z=z_c+H\cos\Theta\). The radius and first derivative match the sharp waist at \(x\); all three true radius jets are joined over \(x\pm.018\) for the actual closed surface. The two homogeneous order-\(n\) fields on the ellipse are
\[
 y_\pm=\tan^{\pm n}(\Theta/2)\big(\pm n\sin\Theta,(1\pm n\cos\Theta)/\lambda\big),\qquad
 \det(y_+,y_-)=2n R/H .
\]
These follow by direct substitution or the inverse-transpose transformation of infinitesimal bending fields under a linear spatial transformation. The regular field supplies the marked boundary condition. The real shooting parameter \(x\) closes the order-two field at both actual poles.

## Solving the forced fields without a fitted spline space

Write \((u,-u/2,h)\) for the real order-two field, \(P=3u/2,\ Q=2h\). For the quadratic equations set
\[
 D=(P^2+Q^2)/(4R),\quad
 A_0=-(u'^2+u'^2/4+h'^2)/4,\quad A_4=-(u'^2-u'^2/4+h'^2)/4,\quad
 C_4=(P u'+Q h')/2 .
\]
The zero mode is \(u_0=-D,\ h'_0=A_0-R'u'_0\); its constant vertical translation is immaterial. For the fourth mode take \(U=u_4-D,\ H_4=h_4+R'D\). Its forcing in the first-order two-component system is \(f=(f_u,A_4+R''D-R'f_u)\), \(f_u=-4C_4/R\). Shooting the particular solution and homogeneous waist solution to the beginning \(b\) of the true ellipsoid leaves one scalar waist value. The regular endpoint determines it by
\[
 \frac{\det(y_+(b),(U,H_4)(b))}{R(b)}
     =-\int_b^{z_{\rm tip}}\frac{\det(y_+,f)}R\,dz .
\]
The denominator of this scalar solve is the actual order-four mismatch, which is reported for every surface.

The two coefficients of \(y_+,y_-\) in the true cap are obtained by variation of constants. The coefficient of \(y_-\) is integrated back from the regular pole. The coefficient of \(y_+\) is integrated from the spatial join on bounded logarithmic intervals of \(\tan(\Theta/2)\). Thus the calculation does not propagate floating point contamination of a growing singular homogeneous solution into the pole. The third-order functional is evaluated from the two physical forced fields on the waist, the quintic join, and the positive cap. The identities hold in the continuous equations. The evaluations below are numerical quadratures.

Run **47583654691**, job **145873600236**, evaluated 26 survey pairs and 42 complete forced readings in total. On the previous \((\tau,\lambda)=(1,1)\) reference the independent forced result is −.004368584909, close to the earlier finest spline reading −.004368551982. At \((1.46,1)\) the new value is −.0006302254853. At \((1.8,.72)\) the cubic is −.0001014354864 with positive measured initial radius allowance .03418824; at \((1.8,.84)\) the cubic is +.0000077356841 and the radius allowance is negative. Two closed candidates gave the following held evaluations after the parameters were frozen.

| Waist aspect \(\tau\) | Cap aspect \(\lambda\) | Splice center \(x\) | Order-two mismatch | Held cubic | Two poles' distance | Exact waist curvature |
|---:|---:|---:|---:|---:|---:|---:|
| 1.8 | .824999533282506 | .3486625910650371 | \(-6.94\,10^{-16}\) | \(3.65\,10^{-16}\) | 5.73621133 | 1.8 |
| 1.796195100306473 | .84 | .3441875676574607 | \(-8.61\,10^{-16}\) | \(1.27\,10^{-15}\) | 5.81079186 | 1.79619510 |

Both upper tips have height \(z_c+H\), and the exact waist meridional curvature has magnitude \(\tau\). Even the rounded-down values \(2(z_c+H)>5.73,\ \tau\ge1.79\) give \(\tau\,2(z_c+H)>10\). Thus the displayed nearby finite base choices already violate the diameter-scaled focal condition. The two computed cubic zeros do not provide thick motions. The fifth-order conditions, any finite integration, and the material displacement are independent requirements.

[Two-ended physical shooting source](../scripts/r939_shoot_the_forced_second_variation_from_both_real_poles_and_change_the_ellipsoidal_caps_to_cancel_the_fixed_metric_cubic.py), [registered cap inputs](../computations/forced-real-pole-shooting-on-new-complete-ellipsoidal-cap-references-20261205.json). Artifact 15959337280, 741,718 bytes, SHA-256 c081a5f4e6b4fcc876a4cdc992dea4501eeeed4ef9bdc34eb422d3b756692156.
