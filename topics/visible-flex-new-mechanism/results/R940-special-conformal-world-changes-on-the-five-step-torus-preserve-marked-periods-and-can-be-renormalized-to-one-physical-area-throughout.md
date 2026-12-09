# World conformal changes with one physical area throughout the torus motion

Let $X_t$ denote the [five-step world field](R940-five-nonuniform-world-steps-on-both-endpoints-preserve-an-initial-diameter-bound-and-reduce-the-full-registered-torus-metric-error.md). For a vector $b=b(t)$ with $b(0)=0$ define
$$
 q_b(x)=1-2b\cdot x+|b|^2|x|^2,\qquad
 Y_t= s_t\frac{X_t-|X_t|^2 b}{q_b(X_t)},\qquad
 s_t^2=\frac{A(X_0)}{\int_{T^2} q_b(X_t)^{-2}\,dA_{X_t}}.
$$
Where the world pole stays off the surface and the original physical area is positive, this defines an actual spatially transformed surface at every time. Its total area equals the initial physical area by construction. The first fundamental form at each point is multiplied by $s_t^2/q_b^2$. In dimension two the entire marked harmonic energy matrix is therefore preserved at each time, so any original variation of that matrix still requires a separate change of physical conformal class. The initial shape and its directed diameter bound $D_0\le2.634433801231$ are preserved.

For an old surface point $x$ with unit normal $n_x$, and another point $y$, write $k_{xy}=2n_x\cdot(y-x)/|y-x|^2$. With the transported orientation the new signed ratio is
$$
 k^{\rm new}_{xy}=s_t^{-1}\bigl(q_b(x)k_{xy}-2n_x\cdot(b-|b|^2 x)\bigr).
$$
This follows by substituting the world map into the chord and using $|M_b(y)-M_b(x)|^2=|y-x|^2/[q_b(x)q_b(y)]$. Taking limits along a principal direction gives the corresponding principal curvature. The affine dependence on the old signed value preserves the ordering for a fixed originating point. The ordinary and opposite signed contacts are tested separately.

There were eight accepted changes of the nine vector controls. The objective included all three physical Gram entries, both endpoint motion witnesses, both signed ball tests, and focal curvature. On 61 working times the complete relative metric peak fell from $.40654587$ after area normalization alone to $.40506307$. At 49 independent times and 11,413 material quadrature stations, the resulting metric peak was $.40553117$, the normalized focal maximum $.99983935$, and the signed ball maximum $.99954990$. The two terminal signed displacement estimates were $.30339885D_{\rm cap}$ and $.46645807D_{\rm cap}$. Independent sampling gave scale factors in $[.97589186,1.00637085]$. The working and independent initial area estimates were $14.77155889$ and $14.77155973$. These calculations use two quadratures for the integral in the defining formula. They leave its full spacetime enclosure, the continuous reach and the common-metric condition open. [Physical area and joint contact calculation](../scripts/r940_fit_actual_world_conformal_maps_after_exact_total_area_normalization_while_testing_the_same_torus_curvatures_chords_and_common_metric.py) · [Run 48226688039](https://github.com/Rogerhu12/math-research-public/actions/runs/48226688039), job 148040036611, artifact 16247543327, SHA-256 `348e9403383fc1a389f5111ea92086d119650a6b86a3d487e42d08235e7a6028`.
