# R1357. An embedded Frenet belt with a conditional material displacement above 0.6866

Define a unit-speed closed waist by its Frenet data. All decimals in these definitions are rational. Put \(w=.07,\ \epsilon=.04\), and set
\[
 h=1.403\cos 2u-.072\cos 6u,\quad z=-.013\cos4u-.007\cos8u,\qquad
 \kappa=k e^z\frac{1-w\sqrt{\epsilon^2+(h')^2}}{1+h^2},\quad \tau=\kappa h.
\]
Use \(\gamma(0)=0,\ (T,n,B)(0)=(e_y,-e_x,e_z)\) and \(\gamma'=T,\ T'=\kappa n,\ n'=-\kappa T+\tau B,\ B'=-\tau n\). Write \(e=\pi/2\). Take \(k\) to be the least root of \(n(e)\cdot e_x=0\) in \([2.838,2.842]\). The signed enclosures below and continuous dependence on \(k\) define this parameter. The curvature is strictly positive since \(w\sqrt{\epsilon^2+(h')^2}<1\).

**Closure.** At \(i=0,e\) the two Frenet coefficients are even about \(i\). Uniqueness for the frame gives \(\gamma(i-v)=A_i\gamma(i+v)\), where \(A_i\) is the proper half-turn about \(\ell_i=\gamma(i)+\mathbb R n(i)\). The tangent and binormal change sign under this reversal. At \(e/2\), curvature is even and torsion is odd. The reversing isometry there is reflection in the plane through \(\gamma(e/2)\) normal to \(T(e/2)\). It exchanges the two end axes. They are nonparallel by the root equation, and hence each meets the reflection plane at the same point \(O\): a line parallel to that plane has a parallel reflected line. The axes are perpendicular and intersect, so their half-turns commute and their product has order two. Continuing by those isometries gives a closed smooth curve of period \(4e=2\pi\). In the original frame use \(O=(\gamma_x(e),0,0)\), horizontal basis \(e_x,-n(e)\), and their cross product as vertical. The two waist endpoints of this quarter lie on the positive horizontal coordinate rays by the interval bounds below.

**The physical belt.** At \(|s|\le w\), let \(q=u+s h(u)\pmod{2\pi}\). Its derivative \(J=1+s h'\) is at least .77334. The rectifying construction of R1213 is
\[
 X=\gamma(u)-O+s[B(u)+h(u)T(u)],\qquad X_q=T,\quad X_s=B .
\]
Thus the material metric is exactly \(ds^2+dq^2\). In the \((s,q)\) directions the normal \(\nu=T\times B=-n\) gives
\[
 (L,M,N)=-\frac{\kappa}{J}(h^2,-h,1).
\]
The absolute nonzero principal curvature is at most \(2.842e^{.020}<2.899413\), since the smooth factor \(1-w\sqrt{\epsilon^2+(h')^2}\) is no larger than \(1-w|h'|\).

Write \(P=\gamma-O\), \([V,W]=V_x W_y-V_y W_x\), and use the horizontal basis just specified. The directed bounds over the first quarter give
\[
 [P,T]-w|[B,T]|>.5863376,\quad P\cdot\nu>.5658837,\quad
 P_{xy}\cdot\nu_{xy}-w|(B_z+hT_z)\nu_z|>.1849966.
\]
They apply to both signs of \(s\) and extend around the waist by the half-turns and parameter reversal. In particular \(X\cdot\nu=P\cdot\nu\), \([X,T]>0\), and \(X_{xy}\cdot\nu_{xy}>0\). At \(s=0\), \(|P_{xy}|>.58\) and the increasing horizontal angle has derivative at most \(1/|P_{xy}|<2\). The first quarter therefore goes from the positive \(x\)-ray to the positive \(y\)-ray through exactly \(\pi/2\); the full curve winds once. The nonzero horizontal projection preserves this winding for each \(s\). At fixed azimuth the height increases strictly with \(s\), since the Jacobian of \((q,s)\mapsto(\arg X_{xy},X_z)\) is \(X_{xy}\cdot\nu_{xy}/|X_{xy}|^2\). This proves embedding including the two boundary circles.

**Material witness.** At the four diagonal arclength labels \(u=e/2+je\) on \(s=0\), the alternating signed average of the four positions is \(H e_z\). Here \(H=(\gamma(e/2)-O)_z\); the two horizontal half-turns give the successive horizontal signs and alternating vertical signs. Under a material quarter shift that average becomes \(-H e_z\). Suppose a closed continuation fixes its two poles under the shift and their difference is \(2a e_z\). For any linear isometry \(U\in O(3)\), the alternating average and the polar half-difference each have total absolute weight one and cancel every translation. A uniform matching error \(d\) satisfies \(|H||(U+I)e_z|\le d,\ a|(U-I)e_z|\le d\). The sum of the squares of the two unscaled norms is four, giving
\[
 d\ \ge\ \frac{2a|H|}{\sqrt{a^2+H^2}}.
\]
For \(a\ge .8\) the directed lower bound is .686606646178. Thus a future such closed continuation with initial diameter \(D\le3.433\) meets the requested material threshold, and the belt meets its local curvature budget \(0.1D\,|\kappa_i|<1\). This result supplies the embedded belt and its actual boundary data. The global polar extension, its diameter and reach, image motion and final movie remain open.

**Directed computation.** From this topic run

    node computations/199e704e_intrinsic_waist.cjs ../visible-flex-held-10pct/scripts/resume_980f70e5/joint_positive_annulus_guard.cjs

The second file supplies outward fixed-point intervals and the certified roots-of-unity table. Machin's formula with 22 terms and the alternating remainder encloses \(\pi\). The exponential uses degree nine with error below \(10^{-22}\) on \(|z|\le .021\). There are 4096 subintervals of the first quarter of length \(d=\pi/(2\cdot4096)\).

For the skew frame generator \(A\) one can take \((\|A\|,\|A'\|,\|A''\|)\le(6,30,950)=(M,M_1,M_2)\). Indeed through order three the bounds for \(h\) are \(1.475,3.238,8.204,26.776\), and through order two those for \(z\) are \(.020,.108,.656\). For \(b=\sqrt{\epsilon^2+h'^2}\), \(|b'|\le8.204,\ |b''|\le26.776+8.204^2/.04<1710\). The first two derivatives of \((1+x^2)^{-1}\) have magnitudes at most \(1,2\). The product rule yields bounds \(2.901,11.5,453\) for \(\kappa\) and \(4.3,26.5,770\) for \(\tau\); use their Euclidean pair norms. Compared with frozen midpoint transport, a row of the true orthogonal frame has local error at most \((M_2/24+MM_1/6)d^3\le70d^3\). In the Duhamel integral the odd linear Taylor term cancels with both transporting rotations held at the midpoint; moving either rotation costs at most \(M|u-u_m|\). The position increment costs at most \(M_1d^3/4\) by partial-frame comparison. A fourth-degree polynomial advances the augmented frozen frame and position. The center component guard \(|x|\le4\) gives row norms below 8. The respective truncations cost at most \(16(6d)^5/120\) and \(16d(6d)^4/120\).

After each step, the code charges the full row rounding radius and recenters. Rotation preserves the previous Euclidean orientation error; \(7/4>\sqrt3\) converts its componentwise rounding radii. For position one additionally charges \((\pi/2)\) times the accumulated orientation error. Every bound includes the whole indicated parameter interval. The wedge, support and cylindrical quantities between nodes lose at most \(11d/2,20d/2,25d/2\) respectively: differentiate the displayed formulas using \(|P|\le\pi,\ |T'|<3,\ |B'|<4.3,\ |\nu'|<6\). The receipt returned the following outward bounds, scaled by \(10^{12}\).

| Quantity | Certified integer bound |
|---|---:|
| \(n(e)\cdot e_x\) at \(k=2.838\) | \([-71447681,-39105543]\) |
| \(n(e)\cdot e_x\) at \(k=2.842\) | \([52269853,84611991]\) |
| diagonal height \(H\), whole parameter bracket | \([-403810407198,-380078528165]\) |
| wedge, signed support, cylindrical lower bounds | \(586337623497,\ 565883749477,\ 184996600010\) |
| endpoint positive coordinate lower bounds | \(854401621190,\ 849759270519\) |
| absolute principal curvature upper bound | \(2899412208357\) |

The source SHA-256 is `f8ba6186f0358dd3d1730ccda1b436887a19c3998b7e45ef53c5eb2e22a3cd55`, guard `e60cab5f5e3a8995c33c3976748f6da9b5c5e630c85d6c80294c70c2b480b48a`, and the newline-terminated local receipt `6843537e713c25f156f80803c5ed13b315ced4721b20c515208177b1e874b0aa`.
