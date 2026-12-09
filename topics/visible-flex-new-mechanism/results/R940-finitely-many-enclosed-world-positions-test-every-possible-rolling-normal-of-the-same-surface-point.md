# Testing every possible rolling-ball normal using finitely many enclosed positions

For a compact embedded $C^2$ surface of reach at least $r$, the two open balls centered at $x_0\pm r n$ and of radius $r$ avoid the entire surface. Thus a single unit vector must satisfy

$$
\left|(x_j-x_0)\cdot n\right|\le |x_j-x_0|^2/(2r)
$$

for every chosen point $x_j$. The same criterion applies to any closed hypersurface where the two signed normals have this rolling property. It needs only positions, including an enclosure of the central material point.

Suppose $Qx_i$ lies in an integer coordinate box $[l_i,h_i]$. Define $a_j=l_j+h_j-l_0-h_0$ and $e_j=h_j-l_j+h_0-l_0$. The true doubled chord is in $2Q(x_j-x_0)\in a_j+[-e_j,e_j]$. Since $|n_i|\le1$, every permissible unit normal lies in the rational slabs

$$
 |a_j\cdot n|\le b_j=\left\lceil \frac{\sum_i(|a_{ji}|+e_{ji})^2}{4Qr}+\sum_i e_{ji}\right\rceil .
$$

For positive widths and rank-three normals the slabs form a bounded polytope containing an open neighborhood of zero. Every vertex is the solution of three independent active equations. Opposite signs yield opposite vertices, so it suffices to test four sign assignments per nonsingular triple. Integer cross products implement Cramer's rule and exact slab membership. The maximum squared Euclidean norm occurs at a vertex. If its exact rational upper bound is strictly below one, the stored closed surface cannot have reach $r$. Otherwise the outer test is inconclusive.

The test contains no finite-difference estimate of curvature. Position intervals need to enclose their genuine common world geometry. Curvature witnesses obtained on an ancestor do not automatically yield position intervals after a material displacement. The current implementation is `scripts/r940_test_every_possible_unit_normal_against_enclosed_world_chords_at_an_actual_material_point_of_a_closed_surface.py`, blob in commit `92877757`. A moving physical material point may use a new normal in every time slice; only the common normal for a single slice is required.

## Enclosing a material point defined by centered signed distances

For the torus used here the underlying raw surface has reach at least $r_0=0.08$. Its signed distance $s$ is one-Lipschitz and $\|D^2s\|\le (r_0-w)^{-1}$ on the open $w$-tube. Each sample point $q$ on the raw surface, with its true unit normal $n(q)$ and $|a|<r_0$, gives the exact identity $s(q+a n(q))=a$. Hence a proposed normal foot yields a directed interval for the signed distance of any query $x$:

$$
|s(x)-a|\le \lvert x-(q+a n(q))\rvert.
$$

Rounding the parameter of $q$ and the signed offset $a$ to dyadic rationals allows the right side to be bounded directly with interval evaluation of the raw zero and first jets. An iterative nearest-point search supplies the proposal and has no bearing on the proof.

Let $V$ be the three Cartesian centered differences of $s$ with step $h=1/512$ around $p$ on the raw surface, and $U=V/|V|$. Each component differs from $n(p)$ by at most $h/[2(r_0-h)]$. Thus $|V-n|<.022$, $|U-n|<.044$. For $0\le l\le.03$ the segment between $p+l U$ and $p+l n$ stays within the $0.03$-tube, where the signed-distance gradient has local Lipschitz bound 20. Consequently

$$
|\nabla s(p+lU)-U|\le (1+20l)\, .044\le .0704,
\qquad
\frac{d}{dl}s(p+lU)=1-\frac12|\nabla s(p+lU)-U|^2>.9975 .
$$

This proves existence and uniqueness of $s(p+lU)=17/625$ on $[0,.03]$. At a dyadic proposal $l_0$, divide the certified signed-distance residual by $.973$ for a conservative interval containing the true parameter, provided $l_0$ belongs to this interval of transversality. The remaining physical maps and the actual material spline displacements must each be enclosed on the same registered points. This argument uses neither a presumed exact normal on the final moved surface nor numerical differentiation of its material chart.

