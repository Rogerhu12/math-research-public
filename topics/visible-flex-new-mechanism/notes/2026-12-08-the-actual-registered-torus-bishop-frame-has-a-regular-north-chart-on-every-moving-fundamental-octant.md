# Bounding the moving Bishop frame in one spherical chart

In the [actual repaired torus motion](../notes/2026-12-08-a-geometry-only-repair-on-the-actual-sixteenth-torus-opens-both-rolling-margins-before-the-next-metric-update.md), write \(W(t,h)\) for the unnormalized tangent on \(0\le t\le\pi/4\), \(T=W/|W|\), and \(0\le h\le 7/10\). If \(b=-99h/200\) and \(g=4\sqrt{3/10}(1-h)\), then
\[
 W_z=\cos(2t)\,[g+b(4\cos^2(2t)-3)]\ge 0.
\]
Indeed \(g+b>0\) on the full time range and \(b\le0\). Define the tangent-plane orthonormal basis of the sphere
\[
 E=(1-T_x^2/(1+T_z),-T_xT_y/(1+T_z),-T_x),\quad
 F=(-T_xT_y/(1+T_z),1-T_y^2/(1+T_z),-T_y).
\]
It satisfies \(E\times F=T\). The registered material normal generator on this octant is \(\cos(\alpha+u)E+\sin(\alpha+u)F\) where
\[
 \alpha(\pi/4)=-\pi/4,\qquad
 \alpha'=\frac{W_xW_y'-W_yW_x'}{|W|(|W|+W_z)} .
\]
Differentiating the basis gives \(\alpha'=-E'\cdot F\). At the right endpoint \(T=(-1,1,0)/\sqrt2\), and \(u=0\) gives the vertical material generator. This identifies the Bishop frame including its constant of integration.

Let \(P(x,y,z)=(y,x,z)\), \(Q(x,y,z)=(-y,x,-z)\). Octant \(o=2k+j\), \(0\le k<4,\ 0\le j<2\), is obtained with \(Q^kP^j\). Before applying this spatial transformation, take angle \(\alpha+u\) for even \(k\) and \(\alpha-u-2\alpha(0)\) for odd \(k\). To check the signs, use the horizontal-tangent frame \(e=(-T_y,T_x,0)/|(T_x,T_y)|,\ f=T\times e\) at the symmetry points. Under reflection with reversal of the spine clock both \(e,f\) map by \(P\). Under \(Q\), \(e\) maps by \(Q\) while \(f\) maps by \(-Q\). At the initial point \(T_x=0,T_y>0\), the angles in the two gauges differ by \(\pi\). These identities give the stated angle, including its clock origin. Computationally, the odd angle can be evaluated as \(\pi/4-u+\int_0^{\pi/4}\alpha'+\int_0^t\alpha'\), which avoids subtracting two broad enclosures of the same phase.

The actual material turning-clock condition is \(I_0(t_0)=I_h(t)\), where \(I_h(t)=A/(A+B)\), \(A=\int_0^t\omega_h\), \(B=\int_t^{\pi/4}\omega_h\), \(\omega_h=|W\times W'|/|W|^2\). Direct interval bounds for the ratio are \(A_-/(A_-+B_+)\) and \(A_+/(A_++B_-)\); they retain the exact endpoints 0 and 1. Independently center the ratio at the middle time of each slab and enclose its derivative from
\[
 \partial_h I_h=(A_h B-A B_h)/(A+B)^2.
\]
The angular integral on each cell uses its midpoint and the integral-remainder bound \((\Delta t)^2 f''/24\) for its average. The code applies this formula both to \(\omega_h\) and to the connection. Partial cells keep bounds on the integral over *any* prefix of the cell. Every operation used by a numerical certificate is enclosed by Arb or by directed integer sums.

The [source](../scripts/r940_bound_the_bishop_rotation_of_the_moving_spine_in_a_single_regular_spherical_chart.py) computes the same base tube, Gaussian source centers and material angles as the [registered endpoint construction](../scripts/r940_enclose_the_actual_endpoint_bishop_frames_and_both_macroscopic_displacements_of_the_new_displaced_torus.py). These changes tighten bounds for unresolved time and material intervals.
