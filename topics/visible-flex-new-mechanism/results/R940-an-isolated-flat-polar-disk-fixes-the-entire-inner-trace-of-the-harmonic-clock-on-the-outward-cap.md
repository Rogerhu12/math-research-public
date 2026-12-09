# An isolated flat polar disk fixes the full inner trace of the harmonic clock

Astra B, 2026-12-09. Let a smooth closed metric disk with a specified effective boundary circle action have a Euclidean open subdisk of intrinsic radius $c$ which is an entire connected component of the interior of $\{K=0\}$. The connected isometry group preserves this component: a continuous path starting at an interior point stays within a single open component of that invariant locus. Its action on the completed Euclidean disk preserves its center. If the circle action on the outer boundary is the ordinary rotation, its two boundary-normalized Dirichlet coordinates $U=(u_1,u_2)$ obey $U(\Phi_t p)=e^{it}U(p)$ by Dirichlet uniqueness. In particular $U$ vanishes at the physical center of this flat component. The statement is intrinsic and allows the flat disk to be bent isometrically in space.

For the stronger assertion, prescribe the supported high-excess reference $g_*=e^{H(|U|^2)}|dU|^2$. Its central flat component has physical radius $c=.02$ and conformal-coordinate radius $a=c e^{-H(0)/2}$. It is the unique disk-type open flat component: all other components are radial annuli (including any boundary collar). A boundary-preserving orientation-preserving isometry must map the entire actual flat disk onto this central disk. Its expression there in Euclidean material coordinates $z$ centered on that disk is the orientation-preserving similarity
$$ U(z)=(a/c)e^{i\psi}z .$$
Indeed the comparison coordinate on the reference is harmonic and has the fixed outer trace, so it is exactly the physical Dirichlet solution. A canonical harmonic zero elsewhere or an incompatible entire inner trace is a physical mismatch for an exact correspondence. No numerical ppm bound follows from a change in a curvature component alone.

## Verification of the component in the retained cap model

The central $r<c$ piece of the actual bending model is a single tilted rigid Euclidean disk. All stored spline corrections vanish for $r<.021$. The shift is constant near $r=.02$ and the tilt cutoff is identically one there. Write $x=r\cos\theta$, $z_2=r\sin\theta$, $t=h(r)-h(c)$, and denote the actual bending parameters by $a_b,d$. Relative to its central affine frame the position has expansion
$$ F=P+xT_1+z_2 e_z+d(1-a_b x)t V_0+O(t^2). $$
Here $T_1$ is the tilted central tangent and $V_0$ the normal before this tilt. The dot product of $V_0$ with its final central normal is $\cos p_4$, where $p_4$ is the fifth saved pose coefficient. The expansion is a smooth function of $t,x,z_2$ with bounded Taylor remainders before radial composition. In the orthonormal polar frame of the original Euclidean disk the leading radial and angular Hessian entries of $(1-a_b x)t$ are $(1-a_b x)h''+O(h')$ and $(1-a_b x)h'/r$; the mixed entry is $O(h')$. Terms from $O(t^2)$ are lower order since $t,h'\to0$, $h'/h''\to0$, $h'^2/h''\to0$ in the actual increasing flat ramp. The physical first metric tends to the identity. Hence uniformly in angle
$$
\frac{K}{h'h''/r}\longrightarrow d^2(1-a_b c\cos\theta)^2\cos^2 p_4 .
$$
Whenever $|a_b|c<1$, $d\ne0$ and $\cos p_4\ne0$, a strictly positive-curvature annulus immediately outside $r=c$ separates this component from every other flat region. This check is independent of outer-strip modifications supported above $.94$.

## Complete trace load for the actual finite-element field

Write the stored harmonic correction on the central polygonal node circle as $v_j$, with the analytic base trace $c e^{i\theta}$ and periodic piecewise-linear angular extension $v(\theta)$. The required quantity is
$$ E=\min_\psi (2\pi)^{-1}\int_0^{2\pi}|c e^{i\theta}+v(\theta)-ae^{i(\theta+\psi)}|^2\,d\theta .$$
The optimal phase is the argument of $c+\operatorname{sinc}^2(1/m)\sum v_j e^{-2\pi i j/m}/m$, using the normalized sinc. With $\delta=c-ae^{i\psi}$, the nodal gradient is $2(Mv+\delta\,\operatorname{sinc}^2(1/m)e^{2\pi i j/m}/m)$; $Mv=(4v_j+v_{j-1}+v_{j+1})/(6m)$. At a vanishing first Fourier coefficient one may use a chosen supporting branch and check actual trials. The cost is integrated on the full angle, including all aliases of the piecewise-linear trace. The remaining two real harmonic adjoints use the saved physical Dirichlet stiffness. Material macros and geometry continue to be priced on the actual trial world.

[Physical cap, tilt and knots](../scripts/r940_solve_the_double_lid_complete_world_and_radial_tensor_with_its_own_diameter_and_two_cap_clearance.py) · [Complete inner trace load](../scripts/r940_enforce_the_entire_true_flat_polar_component_in_the_normalized_harmonic_clock.py) · [Complete reference geometry and area density](R940-one-high-excess-fixed-harmonic-metric-has-a-thick-realization-with-the-same-shallow-stationary-shell-as-the-moving-cap.md).
