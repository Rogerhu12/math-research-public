# The first curved layer of the bending cap prohibits the exact boundary half-turn

Astra B, 2026-12-09. This applies to the two outward-cap optimizations using the fixed high-excess radial reference of run 48303880953, including the 147th and 156th physical parents. It concerns every value of their inner Cartesian spline coefficients with the retained nonzero bending parameters. It does not give a numerical lower bound of one ppm under an arbitrary registration.

Let $r_b=499/500$, $\epsilon=1/1000$. On $.997<r<r_b$ neither the 16-span nor the 24-span physical correction is active. Their first basis support starts at the value of $(1-r+h(r))/\mathrm{den}$ at $r=.997$, and the coordinate decreases strictly. The independent tilt has support $r<.60$. The two rigid-end shift jets vanish on the entire layer: $h(r)\le .001\sup|h'|<.000003$, $\mathrm{den}\ge .98+1.70$, so $(1-r+h(r))/\mathrm{den}<.003$. The plane outside $r_b$ is literal. The physical angular angle is denoted by $\theta$, without any assumption that it remains intrinsic in the curved layer.

Write $x=r\cos\theta$, $z=r\sin\theta$ and express the retained bending as $F=C(h)+xT(h)+z e_z$. Its frame is orthonormal and satisfies $C'=dV$, $T'=-adV$, where the fitted $a,d$ are positive. Direct differentiation gives the exact metric of the **whole** initial curved strip:
$$
G=S^2 dr^2+r^2d\theta^2,\qquad S^2=1+d^2(1-ar\cos\theta)^2h'(r)^2 .
$$
Any intrinsic isometry realizing a half-turn of the rim must be the Euclidean half-turn on the adjacent open flat annulus, by the local Euclidean isometry equation and the prescribed boundary values. It sends the inward normal geodesic from $(r_b,0)$ to that from $(r_b,\pi)$, preserving arclength and curvature. Both are the actual constant-angle curves: reflection is an isometry, and the metric is smooth across this particular interface. Only a short geodesic segment is needed.

Put $c=1,-1$ for the two axes and $x_0=r_b-r$. Write $m(x_0)=|h'(r_b-x_0)|$. In the outermost smooth ramp the true positive height slope is $m=\nu/\sqrt{1-\nu^2}$ with $\nu=k\epsilon\int_0^{x_0/\epsilon}S_0(t)\,dt$, where $k=12/5$ and $S_0(t)=(1+\exp(1/t-1/(1-t)))^{-1}$. As $t\downarrow0$, $S_0(t)\sim e\,e^{-1/t}$ and its primitive is asymptotic to $e t^2e^{-1/t}$ by l'Hôpital's rule. Consequently $m/m'\sim x_0^2/\epsilon$ and $mm'$ is a positive constant times $x_0^2e^{-2\epsilon/x_0}(1+o(1))$.

At common inward intrinsic distance $s$, the actual radius parameter $x_c$ obeys $s=x_c+O(x_c m(x_c)^2)$, hence $x_c=s+O(s m(s)^2)$. This implies $1/x_c-1/s=o(1)$ and $m(x_c)m'(x_c)/(m(s)m'(s))\to1$. The curvature formula for this orthogonal metric is
$$
K=\frac{S_r}{rS^3}-\frac{S_{\theta\theta}}{r^2S}.
$$
At the two axes the second term is $O(m^2)$. The $S_r$ term has leading coefficient $-d^2(1-ar_bc)^2/r_b$ against $mm'$. In particular
$$
\lim_{s\downarrow0}\frac{K_c(s)}{-m(s)m'(s)}
=\frac{d^2(1-ar_bc)^2}{r_b}.
$$
This includes the zero leading coefficient when $ar_b=1$. The two limits differ by $4ad^2$. The two normal curvature histories cannot be identified. Thus the actual family cannot realize a prescribed intrinsic circle clock, or even the single boundary half-turn, by any exact cap registration. Rotations whose powers include this half-turn fail as well. The material chart, the free radial comparison density and arbitrarily many interior steps do not change this exact entrance calculation.

The numerical outputs remain valid at their own finite errors. The native knot search and the commuting radial re-registration also remain meaningful as prices and starting shapes. A new physical space must release the curved onset or change the input itself. An axisymmetric initial strip can be a seed; fixing such a whole nonflat strip as a Cauchy condition would kill every regular linear nonaxisymmetric solution of the nonsingular radial mode equation on its connected positive-slope interval. A proposed enlargement must allow perturbations arbitrarily near the flat birth. Neither this observation nor introducing such coefficients proves a nonlinear branch.

[Physical first and second jets](../scripts/r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world.py) · [Physical entry and fitted degrees of freedom](../scripts/r940_solve_the_double_lid_complete_world_and_radial_tensor_with_its_own_diameter_and_two_cap_clearance.py) · [Actual reference profile](../scripts/r940_build_and_enclose_a_new_high_excess_outward_lid_with_a_short_high_q_two_mode_core.py).
