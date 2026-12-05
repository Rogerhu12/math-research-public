# Crossing the material boundary of the tapered shoulder and developing the four complete annuli

**已计算。** These calculations use the actual C² initial geometry, the full 23-ring tapered shoulder, the screw disks at the eleven-parameter pose, and the third material layout evaluated from the original initial surface. The source reference for the shoulder continuation remains fixed. A separate joint spatial calculation changes the physical initial geometry and uses its induced tensor on all four later states.

## The first free radial strip

The material coordinate is $x=(s-s_{23})/1.24$, with $x=0$ on the completed shoulder. The direct evaluator supplied both tangent vectors and all three second derivatives. At $x=0$ the independent existing native six jets agreed in all six components; neither prior interpolated material grid supplied the interior connection. On each new station we tested the Gaussian curvature and the angular second form on the entire angular grid. At $x=.0017$ the 193-angle inspection found $K$ in $[-.66034,-.65992]$. At $x=.0025$ the range was $[-.65959,.06251]$. The hyperbolic continuation stopped at $.0017$. These are finite station tests.

The four stored actual moving boundary values supplied the initial relative second forms, spatial frames and positions. Each of the 320- and 640-angle solves used seven accepted radial steps. Each step evaluated the true reference at its own midpoint and endpoint. The physical positions, radial velocities and accelerations came from angular primitives and radial Hermite interpolation. The lower-interface angular modes omitted by the coarser interior grid were restored from the physical boundary trace. The six jets at that interface agreed with the prescribed moving trace to approximately $5\,10^{-12}$. On distinct angular sites in the free strip the 640-angle fields gave the following ranges.

| Time | Relative squared stretches | Signed principal curvatures |
| --- | --- | --- |
| 0.25 | 0.999594064 to 1.000430410 | -3.21888 to 3.02856 |
| 0.5 | 0.999710398 to 1.000338107 | -3.21778 to 2.00160 |
| 0.75 | 0.999759892 to 1.000298424 | -3.89241 to 3.98034 |
| 1 | 0.999757849 to 1.000295064 | -3.21780 to 3.71601 |

These values measure hundreds of ppm in the free strip and exceed the curvature budget at later times. The measured sub-ppm error on the original 23 rings therefore does not extend automatically through this material interface. Run 47576962928, job 145852383242, took 81.131 scientific seconds. Archive 15956302756 has 25903611 bytes and SHA-256 `9285d49ce6c9073f58c7c811b35f1d1e8cadc59970da3d1c38f2ea3a2968e193`. [Free reference evaluation and moving Cauchy data](../scripts/r939_propagate_the_tapered_second_form_across_the_actual_material_interface_into_the_first_negative_gauss_curvature_part_of_the_shared_free_spindle.py)

The same run enclosed the initial waist chord from material labels 0 and 480 below by 2.76311213540. The complete terminal waist has diameter $2[P+(P-.31)263801/495495]$ by the [positive-square axial-radius result](../results/R939-five-positive-square-angular-factors-have-exact-axis-radii-and-monotone-radius-on-every-quadrant.md). The full directed perimeter interval for $P$ gives terminal diameter below 2.734711. Consequently the two **waist curves** have unmarked Hausdorff separation greater than .0142005 after every spatial orthogonal transformation and translation. The separate width of the convex hull of the two complete cap point tables and the waist point table was approximately 1.5765 at the terminal pose. A directed physical enclosure is needed to compare this with the whole initial weak slab.

## A two-boundary calculation with the actual position and angular tangent

Write $T=X_x$, $U=X_u$, $e=U/|U|$. The residuals compared $|U|$, $T\cdot e$, $|T|$, and $T\cdot e_u$ to the fields of the same physical reference. The last target can also be written $\partial_u(T_0\cdot e_0)-\partial_x|U_0|$. Thus every row used position derivatives of order at most two. All four finite spatial differential checks were below $2.89\,10^{-11}$ in the reported relative normalization. Two grids fitted the spatial changes while the 94-by-109 grid remained independent. Five later-body changes were accepted at each quarter time with the initial tensor frozen. Both physical rims retained their true material jets.

A final Schur solve admitted one common physical initial displacement as well as all four spatial coefficient fields. In the upper half the initial displacement was $c[1-((2z-.96)/.42)^2]_+^3$, reflected on the lower half. The compact support lies between the native shoulder and the retained polar disk. The single accepted joint step gave $c=(1.3502887443,-3.3959206138,-1.0413661662)10^{-6}$. The second proposed joint step was rejected. The global bounds on the first and second derivative norms were .0000310750 and .000517007. Applying the ambient reach transfer to the established initial radius .297887 gives reach greater than .2978133 for this changed initial surface and diameter below 2.962893. Its reference is its own first fundamental form.

| Time | Independent relative squared stretches | Independent principal curvatures | Negative / positive ball penetration |
| --- | --- | --- | --- |
| 0.25 | 0.5457322 to 1.2491101 | -5.49906 to 6.17117 | 0.029042 / 0.015219 |
| 0.5 | 0.3612078 to 1.3474687 | -11.92951 to 13.13060 | 0.091170 / 0.044647 |
| 0.75 | 0.2331435 to 1.3691583 | -14.78104 to 14.88042 | 0.156260 / 0.068808 |
| 1 | 0.1649133 to 1.6789919 | -20.41114 to 17.37012 | 0.273822 / 0.119113 |

The changed initial geometry retains the required static diameter and reach. The later fields violate all three whole-bridge goals in the table. The two-grid objective fell from 11.42354 to 10.86091 at the accepted common step. At terminal time the independent positive ball penetration grew from .11083 before the common step to .11911 after it. Run 47577004110, job 145852519045, took 24.490 scientific seconds. The 39,259,536-byte archive 15956259775 has SHA-256 `0010853c2f9073b2929d5c4473ef525a1cd7f3fc88179b9c29620d02c4501412`. [True spatial first and second derivatives and the common initial solve](../scripts/r939_fit_the_complete_moving_cartesian_annuli_to_the_angular_curvature_and_radial_velocity_of_one_actual_initial_spindle_by_a_two_boundary_spatial_solve.py)
