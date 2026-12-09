# Subcell contacts exclude the required reach of both direct harmonic tori

The base and quarter step of the [eight-direction construction](R940-eight_world_directions_and_one_globally_positive_tensor_reduce_two_unresolved_contacts_on_the_same_harmonic_torus.md) each fail the reach required by their **own actual initial diameter**. The new test is independent of a control-hull diameter upper bound. It evaluates exactly specified material coordinates and blend fractions on the saved periodic world controls. The two endpoint motion bounds previously established for each object continue to hold.

Write $D_L$ for an initial chord length, $n$ for the oriented unit normal, $\xi$ for any fixed parameter tangent direction and $p,q$ for two distinct surface positions with $d=q-p$. A regular surface of reach at least $D_0/10$ satisfies both

$$
 \frac{D_L}{10}\frac{|D^2X[\xi,\xi]\cdot n|}{|DX[\xi]|^2}\le1,\qquad
 \frac{D_L}{10}\frac{2|d\cdot n(p)|}{|d|^2}\le1 .
$$

The second inequality follows by testing both tangent balls at $p$. The first follows by taking the diagonal limit in a regular chart. At an interior blend fraction $w$, the evaluated world net is $(1-w)K_j+wK_{j+1}$. Every $w\in[0,1]$ is achieved by the original cubic time interpolation. The material translation does not affect a section's curvatures or allowed pairs of points.

| World step | Actual initial chord above | Normal-curvature expression above | Distinct-foot expression above |
|---|---:|---:|---:|
| Base | 2.65522060957 | 1.03953641918 | 1.03951690527 |
| 64/256 | 2.66915770736 | 1.01251239268 | 1.02191020071 |

All entries are strict lower bounds. The contact locators use floating-point minimization only to select candidates. The final 180-bit Arb computation uses the exact rational values and derivatives of the tensor-product quintics. The rows below give integer numerators with common denominator $2^{30}$. An initial chord row lists two points. A focal row lists the blend fraction, one point and a tangent direction. A two-foot row lists the fraction and the two independent points. The section index $j$ is zero based.

| World | Test | $j$ | Numerators |
|---|---|---:|---|
| Base | Initial chord | 0 | 786646802, 152703794, 259338993, 689455566 |
| Base | Focal | 328 | 597903094, 255494034, 589107701, 2344697, 1073741824 |
| Base | Two feet | 328 | 594890544, 255096687, 589662483, 255092690, 587717303 |
| 64/256 | Initial chord | 0 | 259301152, 691355693, 784933565, 154214868 |
| 64/256 | Focal | 328 | 584591662, 252763227, 590973014, 2079014, 1073741824 |
| 64/256 | Two feet | 196 | 0, 643412819, 616785014, 641413042, 618968005 |

These give two independent geometric obstructions on each of the stated physical families. Changing the positive comparison metric or translating the material chart preserves them. A subsequent direction includes the actual two time sections, the interior blend times and the two independent material feet as physical degrees of freedom.

[Exact subcell and initial-chord evaluator](../scripts/r940_locate_actual_subcell_focal_and_two_foot_contacts_on_the_rebuilt_registered_harmonic_torus_using_a_directed_lower_initial_diameter.py), blob d56849cb4085031545fee41fa204c01fd62ae805. Run 48319735372, job 148358660067, artifact 16292932600, 906 bytes, SHA-256 4b2d74ba220010cb4b9cabdff9c2b092c9d625112f266a610c25b2dbae0f424d.
