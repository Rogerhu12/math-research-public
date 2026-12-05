# A common asymptotic direction continues two moving helicoidal caps by genuinely ruled wings with the complete fixed material metric

## The marked seam and the full metric

Use the sign-changing polar metric \(S^2(d\eta^2+a(\eta)^2dv^2)\) from [the two complete helicoidal disks](R939-two-complete-helicoidal-polar-disks-carry-the-same-sign-changing-metric-throughout-the-motion-and-pass-the-directed-normal-ball-tests.md). Fix a seam \(|\eta|=x_*\) in its open negative-curvature region. In the following formulas \(a,a',a''\) are evaluated at \(x_*>0\), and \(A=Sa\). Put \(k^2=a''/a\), \(U(h)=a^2(h^{-2}-a'^2)\), \(U_0=U(h_0)>0\), \(q=ka^2/\sqrt{U_0}\), \(e=(1+q^2)^{-1/2}\). With true screw pitch \(p\), choose
\[
 T=\frac{p}{Sh}=\frac{q(U(h)-U_0)}{\sqrt{U_0}+\sqrt{U_0+(1+q^2)(U(h)-U_0)}} .
\]
Use the real branch with both radicands positive and \(\sqrt{U-T^2}>0\). The equation it solves is \(T-q\sqrt{U-T^2}=-q\sqrt{U_0}\), with the positive square root on the continuous branch at \(h_0\). In the orthonormal \((E_\eta,E_v)\) frame, \(S b_{22}=-\mu,\ S b_{12}=\nu,\ S b_{11}=(k^2-\nu^2)/\mu\), where \(\mu=\sqrt{U-T^2}/a^2,\ \nu=T/a^2\). Hence \(d=\sigma e(E_\eta+q E_v)\), \(\sigma=\operatorname{sign}\eta\), is the same marked asymptotic direction at every time. In particular \(b(d,d)=0\).

Write \(C(v)=H(\sigma x_*,v)\), \(D(v)=dH(d)\). The actual new surface on the strip is \(Y(w,v)=C(v)+wD(v)\). Its full first form is independent of the time-dependent \(h,p,H\):
\[
 I_{ww}=1,\qquad I_{wv}=\sigma Aqe,\qquad
 I_{vv}=A^2+2weAa'+w^2(a'^2+k^2a^2e^2).
\]
Indeed \(D'\) has intrinsic tangent component \(\nabla_v d\) and normal component \(b(\partial_v,d)\), with square \(k^2a^2e^2\) by the Gauss equation and \(b(d,d)=0\). Meanwhile \(|\nabla_vd|^2=a'^2\), \(\langle C',D'\rangle=eAa'\). The determinant is \((Ae+wa')^2+w^2 k^2 a^2e^2>0\).

On the inner side use the material geodesics with initial velocity \(d\). Their ambient second derivative at the seam is zero, matching \(Y_{ww}=0\). The mixed and tangential traces match \(D',C''\). To implement this gluing on the original grid set \(x=S(\sigma\eta-x_*)\), \(l=\sigma qe/A\) and use the exterior coordinates
\[
 w=x/e-Aa'l^2 x^2/(2e^3),\qquad v_0=v-lw+(a'/A)elw^2 .
\]
This is the two-jet of the inverse geodesic chart from the inside. The positive derivative of \(w\) and the unit derivative of \(v_0\) in \(v\) give a common coordinate map in the deployed strip. Matched spaces, normals and second traces thus give a \(C^2\) physical extension. Each polar piece has two ruled regions at the two outer arcs of the disk. The remaining part of its circular opening still meets the separately fitted bridge.

## Initial and terminal size

At time zero \(p=0\). The original and ruled meridians at fixed \(v\) have identical position and first derivative on the seam. The directed arithmetic in the source integrates an upper bound for the sum of their ambient second speeds over the added radial interval. The resulting displacement on the two hard pieces is below \(0.002408\). The free-side modification at time zero has the additional spatial cutoff with displacement at most \(0.025\). From the earlier complete initial diameter upper bound this gives \(D_0<7.271842998\) for each new sphere. Their two original material poles retain the terminal separation at least \(7.30\). The simultaneous endpoint bounds are \(\delta_{\rm mat}>2.377\) and \(\delta_E>0.014078501\), the latter by half the difference of diameters.

## Three complete physical joins

The table gives numerical maxima over the five actual spatial and time layouts. The Gram error uses each family's new actual initial metric, the curvature uses the actual principal values, and a positive ball number measures penetration of an ordered test ball.

| Endpoint changes in \(h\) | \(x_*\) | Actual join interval | Relative Gram error | Principal curvature | Initial curvature | Ball penetration |
|---|---:|---|---:|---:|---:|---:|
| \(+.035,-.035\) | .585 | .21–1.29 | .24310914 | 7.391746 | 4.031208 | .047437 |
| \(-.060,+.045\) | .592 | .24–1.33 | .25439395 | 7.049096 | 4.029198 | .054968 |
| \(+.055,+.072\) | .584 | .30–1.55 | .24077990 | 6.927515 | 4.031504 | .060330 |

The runs sampled 11, 7 and 13 distinct hard ruled positions, respectively. The hard metric residual was at most \(3.34\,10^{-15}\). The computed pitch identity residual was at most \(2.23\,10^{-16}\). The formula proves the common metric also between the measured points on the two hard pieces. The three complete joins fail on their free regions. The directed reach result for the previous nonslaved helicoidal disks has different pitch data and cannot certify the new full body.

Source `scripts/r939_attach_two_real_ruled_wings_to_each_moving_helicoidal_disk_along_a_common_marked_asymptotic_direction.py`, blob `38fa88e45a2f47fbf0836a789bed165f2e00b1f3`, commit `97c5fca6e33a744dce82da3ce2fb144bf27f47bb`. Config `computations/common-asymptotic-rulings-on-the-two-true-helicoidal-polar-disks-20261205.json`, SHA256 `c7addcf8b4da3df89dcc91732a3b1e831b37de6acae08da118ee1d586372e62d`. Trigger `862f0694bb6510c05bdc68151ff2c140b24bde29`. Action `47572723755`, job `145839004960`. Returned artifact `15954837580`, 127056724 bytes, SHA256 `b7d6ab6a88e24c5e679263fb67db327e424dbbd111ef6bf31cbb26281788f76b`. The 20718-byte returned summary has SHA256 `1d5a334649bcfa6797783122ca45beab0332af42d90630fe2a533403f35e4606`.
