# A tilted intrinsic polar disk on the moving-reference spindle

[Run 47529527658](https://github.com/Rogerhu12/math-research-public/actions/runs/47529527658), job 145703374342, completed in 160.763 seconds. It retained the changed actual initial surface from [475273](2026-12-05-47527370240-moving-the-actual-diameter-bounded-reference-and-the-nonround-terminal-cap-on-five-registered-spindles.md). Starting on the round Cartesian terminal parent from 475240, it replaced the complete marked upper polar disk with a different tilted spindle disk, applied the already accepted terminal Cartesian field once, and evaluated the resulting complete surface.

A material disk tilt changes which part of the nonround spindle receives the original spherical coordinates. It can be combined with a rotation about the vertical axis. The [complete map and open-collar estimates](../results/R939-a-relative-rotation-of-the-true-polar-cap-breaks-the-reflection-and-gives-a-computable-distortion-budget-for-changed-spatial-sections.md) give a constant physical lower region through height .06971987 and a lower bound 1.17810275 on the changed complete upper hard collar. On the specified full shape interval, the smallest quoted vertical and lateral derivative bounds were .39561 and .12304. At the four poses and the two extreme anisotropies, the independently evaluated full hard-disk coordinates, tangents, Hessian, normal, and principal curvatures agreed with their images under the ambient map to at most 3.1e−14 on the comparison grid.

Four poses were tested. Their intrinsic tilt and additional heading were respectively (0,0), (.15,0), (.15,.62), and (.084,−.47). Each pose has six anisotropy samples on its own solved area level. Only the centered pose gave a sign bracket for a simultaneous fine area and scalar-capacity root. That root had anisotropy 1.1361916801, upper translation .0122106803, and relative capacity residual 4.88e−10. Thirteen complete physical candidates were measured.

| Quantity | Selected tilted disk | Selected disk with prescribed visible displacement |
| --- | ---: | ---: |
| Intrinsic tilt, additional heading | .15, 0 | .084, −.47 |
| Anisotropy and vertical translation | .981, 0 | 1.071, .065 |
| Lower bound on unmarked displacement from the two actual poles and the initial radius | .01131904 | .07562649 |
| Fine forward and reverse nine-mode ratios | 1.06661648, 1.06666367 | 1.08750741, 1.08759827 |
| Coarse forward and reverse ratios | 1.06297708, 1.06302133 | 1.08397287, 1.08405376 |
| Relative fine area difference | .00068235 | .03554576 |
| Relative fine scalar-capacity difference | .01196918 | −.02209198 |
| Fine physical peak absolute curvature | 3.056047 | 3.738916 |
| Two independent material errors | .294312, .294249 | .603031, .604241 |
| Two independent material-grid curvature peaks | 3.060923, 3.074914 | 3.789275, 3.767714 |
| Largest observed signed-ball depth on those layouts at radius .36 | .00490114 | .00447449 |

The small tilted disk gave a slight improvement in the nine-mode ratios compared with the previous centered anisotropy .981. The marked metric and signed-ball tests still fail on the stated grids. The centered area-capacity sign bracket concerns its own discrete area level and finite-element capacity. The three unbracketed poses do not furnish exclusions. The displacement statement uses the diameter of the opposite physical pole pair and the bound 1.785 on the initial enclosing radius.

The five-frame [common-coordinate reader](../scripts/r939_restore_the_five_physical_spindles_at_arbitrary_common_material_points_with_the_polar_change_and_the_moving_reference_surface.py) was separately checked against the stored positions, first and second derivatives, and principal curvatures on 37 or 38 sites of each frame. The largest differences were respectively 1.18e−12, 3.10e−11, 6.05e−9 and 1.79e−9. Three centered differences of the terminal tangent frame gave radial-column Hessian errors 1.66e−4, 1.49e−5 and 1.35e−6 and angular-column errors 3.09e−6, 2.79e−7 and 2.51e−8.

[Configuration](../computations/20261205-tilted-intrinsic-polar-disk-on-the-two-actual-moving-spindle-endpoints.json) `1b131bda74c591131cc72881f480af7cd96e5c89`. [Physical driver](../scripts/r939_change_the_intrinsic_polar_center_and_solve_the_actual_area_and_modulus_on_the_registered_spindle_with_both_real_endpoint_updates.py) `51314519334fd247301570522328b2f835b487be`. Artifact 15936153764 has 101023052 bytes and SHA-256 `b32f7f3e804164f5b95069bdb0c3ebd35ee093717093ea7a441ded1a75a88719`. Its ten NPZ files contain the two distinct physical definitions, both complete material layouts for each selection, their two physical energy meshes and their nine primal, dual-stream and flux fields.
