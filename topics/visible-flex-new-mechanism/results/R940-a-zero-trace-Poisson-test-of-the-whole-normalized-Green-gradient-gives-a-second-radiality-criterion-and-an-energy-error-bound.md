# A weak normalized-gradient pressure for the complete physical annulus

In the [true two-ended Green problem](R940-both-exact-hard-ends-of-the-wide-carrier-give-a-one-ppm-bound-on-the-entire-free-annulus.md) let $u$ be the actual harmonic potential on the free annulus $A$, with $h=|du|_g>0$. For a zero-trace scalar test on both boundary circles define
$
 {\cal L}_u(\phi)=\int_A du\wedge d\phi/h .
$
A smooth compactly supported test suffices and the definition extends continuously to $H^1_0(A)$. For any positive scalar function $m(u)$, $\int_A m(u)\,du\wedge d\phi=0$ by Stokes and the zero trace. Thus
$
 |{\cal L}_u(\phi)|\le \|1-m(u)h\|_{L^2(A)} \,\|d\phi\|_{L^2(A)}.
$
The dual norm can be evaluated by a single ordinary zero-trace Poisson solve. Namely $a(\psi,\phi)={\cal L}_u(\phi)$ for all $\phi$, and $J=\frac12a(\psi,\psi)$ has $\sqrt{2J}=\|{\cal L}_u\|_{H^{-1}}$ with the energy seminorm. The generalized comparison of [the continuous annular coarea budget](R940-a-thick-rotational-comparison-in-any-registered-free-annulus-chart-bounds-the-full-continuous-Green-coarea-defect.md) therefore bounds $\sqrt{2J}$ by its same right-hand side, using the particular comparison $m$, including comparisons in different free registrations.

If the nonconstant traces at both true registered ends vanish, the two circles are levels and the annular harmonic function has connected regular level circles. Indeed uniformization by a conformal round annulus identifies its constant-boundary Dirichlet solution with a radial logarithm. Then $J=0$ says $d(h^{-1})\wedge du=0$ weakly. On those connected circles $h$ depends only on $u$. The induced metric is radial in $(u,v)$, where $v$ is the periodic conjugate, and it matches both already radial hard pieces in their inherited angles up to constant phase and simultaneous orientation. This yields a second pair of full scalar zero conditions, the two-end trace energy and $J$. Positivity of $J$ away from a zero neither supplies the continuum defect nor certifies a lower floor for later changed shapes.

For a separate rigorous a posteriori test, suppose $w$ is a computed material potential on the *same smooth geometry*, and $\|d(u-w)\|_2\le e$. Then
$
 |{\cal L}_u(\phi)-{\cal L}_w(\phi)|
 \le 2e\left(\int_A |d\phi|^2/|dw|^2\,dA_g\right)^{1/2}.
$
It suffices to have the right weighted integral finite. The pointwise inequality is $|p/|p|-q/|q||\le 2|p-q|/|q|$, with $p=du$ and $q=dw$ on the test support. This condition can use the [existing equilibrated energy bound](R940-both-exact-hard-ends-of-the-wide-carrier-give-a-one-ppm-bound-on-the-entire-free-annulus.md), plus enclosure of actual curved material integrals. Where the complete true levels tested have flux $2\pi$, $I\ge2\pi|{\cal L}_u(\phi)|^2/\|d\phi\|_2^2$ by the weighted coarea minimum. For open arcs the registered metric comparison bound applies directly to ${\cal L}$.

## Complete physical derivatives

On a consistently oriented P1 triangle put $P=\nabla u$, $b_i=\nabla \lambda_i$ for its barycentric coordinates and $D_i=(u_{i-1}-u_{i+1})/2$ in cyclic local order. Then ${\cal L}_u(\phi)=\sum_{f,i}D_i\phi_i/|P|$. With $Q=\nabla\psi$, $M_f=\sum_iD_i\psi_i$, and face area $A_f$, the direct world gradient of $J$ at vertex $i$, keeping the potential coefficients fixed, is
$
 M_f (b_i\cdot P)P/|P|^3+
 A_f\big((b_i\cdot Q)Q-|Q|^2b_i/2\big).
$
The load from changing $u_i$ is $(\psi_{i+1}-\psi_{i-1})/(2|P|)-M_f(b_i\cdot P)/|P|^3$. Apply the existing two-ended harmonic adjoint with these assembled nodal loads to obtain the total world derivative, including all dependence of $u$ on the geometry. The first formula includes the variation of the Riesz Laplacian. Global dilation yields the independent check $G\cdot X=2J$, translation and rotation have zero work. Convexity of this physical shape functional is not assumed. The [numerical kernel](../scripts/r940_differentiate_the_whole_normalized_Green_gradient_against_its_actual_zero_trace_Poisson_Riesz_field.py) uses the actual physical triangles on both edge-flipped surfaces; its numerical values and gradients are mesh-specific.
