# The original rim still forces both motion margins at terminal parameter 0.817

Keep the initial phase $261125/262144$, sphere radius $3.991$, fixed kernel radius $10^{-9}$ and material arclength of the entire planar rim. Its closed initial diameter is bounded above by $9.978+4\,10^{-18}$. At final parameter $0.817$ the same material rim forces
\[
 \delta_{\mathrm{mat}}>2.99369646589, \qquad
 \delta_{\mathrm{mat}}-0.3D_0>0.00029646589,\qquad
 \delta_E>0.87620238965 .
\]
These statements hold for every closed completion carrying the prescribed terminal rim. Existence of a completion matching the initial metric remains open at this phase.

For a finite probability measure on the actual material labels, the greatest point displacement is at least its weighted RMS. Complete each chosen point by its genuine partner under the material reflection of the rim. In horizontal coordinates $(x,z)$ the mean $x$ and both off-diagonal entries of the centered initial/terminal cross covariance then vanish. Minimization over all three-dimensional orthogonal maps and translations has the same squared value as
\[
 \min_{\sigma,\tau=\pm1}
 \mathbb E_w[(x_1-\sigma x_0)^2]+\operatorname{Var}_w(z_1-\tau z_0).
\]
Indeed the translation aligns the weighted means; the maximum orthogonal trace of the centered covariance is its nuclear norm, including the zero third singular value. No orientation restriction enters this formula. The four hypograph constraints for the displayed objective are second-order cones. They determine candidate weights. The certificate chooses nonnegative rational weights of exact sum one, evaluates true position boxes at the fixed material longitudes, and computes each variance as a sum of weighted pairwise squared differences. A separate terminal diameter witness pays the image-motion bound at the same phase.

| Terminal phase | Certified lower bound for material displacement | Certified lower bound for image displacement |
|---|---:|---:|
| .815 | 3.01535794 | .88778493 |
| .816 | 3.00452740 | .88200739 |
| .817 | 2.99369646 | .87620238 |
| .818 | 2.98281554 | .87038716 |
| .820 | 2.96095168 | .85870452 |
| .824 | 2.91679994 | .83511690 |

Only the first three rows pay the original $0.3D_0$ threshold by these bounds. The values are lower bounds, so a smaller value cannot rule out other witnesses. A proposed independent initial radius of $3.920$ would give a different metric and diameter. Its own geometry and path tests must be evaluated with the modified initial roof.

[Full Procrustes fit and true interval witnesses](../scripts/r940_enclose_the_full_euclidean_motion_quotient_from_optimized_symmetric_weights_on_the_whole_cropped_crown_rim_at_later_terminal_phases.py), [pinned inputs](../computations/registered-true-weighted-rigid-motion-quotients-and-diameter-witnesses-across-the-shortened-terminal-crown-window-20261207.json), run 47737237510, job 146360021703, scientific time 0.9724 seconds. Artifact 16024336548, 63354 bytes, SHA-256 `a7853bccb29efe200e4b66a35855f53d66d550c38309c684d0c2896fa9e4a71e`. The initial search reuses 226 genuine longitudes at each saved phase. New full-profile samples refine their neighborhoods; certificates use the original material curve independently.

## Geometry of the earlier finite short placement

The [simultaneous upper-distance placement](R940-the-cropped-crown-excludes-every-terminal-phase-through-seventy-six-hundredths-and-admits-a-jointly-short-sampled-placement-at-four-fifths.md) at $0.8$ obeys all 491920 frozen upper edges. At radius $0.9978$, a fresh check at the same 440 free points and 226 true terminal longitudes finds 798 penetrations among the two signed families of complete vertical center segments, with nearest distance $0.45290847$. A further 8608 reflected or same-side edge lengths violate the lower chord inequality supplied by reach and the initial Euclidean chord. Thus the saved short placement cannot serve directly as a thick embedding. The chosen sufficient halfspaces for the ball exterior did not produce a new point placement. These failures of a particular placement alone do not exclude the phase. A separate directed high-wall path computation in run 47737112090, artifact 16024791081, excludes the entire original terminal range $[.76,.815]$; together with the earlier material paths the excluded range is $[.02,.815]$.

[Full hard-normal test](../scripts/r940_constrain_a_jointly_short_position_field_by_both_rolling_ball_centers_and_all_actual_boundary_normals_of_the_four_fifths_crown.py), run 47736671815, job 146358205238, artifact 16024242131, 15898829 bytes, SHA-256 `873281da7948b4544f946298729312f962f6b70ac05eb1d120d553529552bddd`.

## Direct evaluation at prescribed initial directions

The [upper-cap inverse](../scripts/r940_invert_arbitrary_star_directions_on_the_fixed_initial_rolling_crown_and_evaluate_the_whole_nonuniform_material_cap.py) accepts an arbitrary upper direction at the true star center or polar disk coordinates whose boundary is exactly the material height $y=.30$. It recovers the original point on the wall, rounded edge or sphere, then applies the same fixed smoothing. The angular change of variables supplies the area density $|X-O|^2/(N\cdot u)$. A direct 319-point rim test recovers original physical positions within $9\,10^{-15}$. Away from seams the independent finite-difference test on all six radial jets achieved a maximum relative discrepancy below $4.60\,10^{-7}$.

Uniform polar integration visibly undersamples the almost tangent directions. Two grids yield cap areas $131.29596$ and $143.98915$, compared with the independent raw physical-chart value $136.82045$. At the wall/rounded-edge junction tiny incoming-coordinate discrepancies, of order $2\,10^{-14}$ on the measured points, produced differences up to $0.000345$ in the physical second fundamental form at this smoothing scale. The physical patch rules and separate seam treatment are important for higher-order integrations. [Independent direction, seam and finite-difference checks](../scripts/r940_audit_the_arbitrary_direction_two_jet_inverse_of_the_complete_fixed_initial_rolling_crown_and_measure_its_cap_on_two_polar_rules.py), run 47736652840, job 146358144657, artifact 16024555352, 3835813 bytes, SHA-256 `538cd7b81d8ba9433a502c3be053d92bb228983c6e101eceb0eb08136a6ead97`.
