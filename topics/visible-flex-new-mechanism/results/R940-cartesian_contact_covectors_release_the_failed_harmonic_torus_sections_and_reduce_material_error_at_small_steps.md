# Cartesian contact covectors on the direct harmonic torus

We start with the [quarter-step physical world and its positive common tensor](R940-eight_world_directions_and_one_globally_positive_tensor_reduce_two_unresolved_contacts_on_the_same_harmonic_torus.md). We retained the [four previously identified subcell contacts](R940-directed_initial_chords_and_reproducing_subcell_witnesses_exclude_the_actual_reach_of_two_harmonic_world_tori.md), their two original segment endpoints, both independently selected material feet and the intervening material midpoint. Each selected interior time becomes a genuine new control section by evaluating and rounding the original spline world there. All subsequent physical trials therefore have their own frozen control arrays.

For the normal-curvature response in direction $v$ with $v^TGv=1$, put $Z=D^2X[v,v]$ and $k=N\cdot Z$. The control covector applied to $\dot X$ is

$$
 N\cdot D^2\dot X[v,v]
 -(G^{-1}DX\,Z)_j\,N\cdot\dot X_j
 -2k(DX[v]\cdot D\dot X[v]).
$$

Here the matrix $DX$ in the middle term stores the two tangents as rows. For the ordered chord let $d=X_j-X_i$, $a=2N_i\cdot d/|d|^2$. Its variation is
$2((N_i-a d)\cdot\dot d+d\cdot\dot N_i)/|d|^2$. The two signs and both full generalized Gram eigenvalues supply separate rows. We spread these actual Cartesian covectors over the periodic material lattice and keep 28 integrable world directions at each control time. The shared complete tensor has 297 additional components. The knot derivatives passed the central finite-difference check at the two endpoints and a middle time with the declared relative tolerance $2\cdot10^{-4}$. All updates move the actual periodic world. The six finite step sizes were separately reconstructed and priced.

| Step / 256 | Initial diameter numerator over $2^{22}$ | Proper / $D_0$ above | Improper / $D_0$ above | Absolute image gap above | Lower / upper eigenvalues | Focal | Ordered ball |
|---|---:|---:|---:|---:|---|---:|---:|
| 0 | 11232816 | 0.32405691 | 0.36075705 | 0.08107490 | 0.4994250 / 1.5074787 | 1.0253975 | 1.0254646 |
| 8 | 11232816 | 0.32405470 | 0.36075660 | 0.08107506 | 0.5013321 / 1.5055697 | 1.0262238 | 1.0220078 |
| 24 | 11232813 | 0.32405038 | 0.36075580 | 0.08107572 | 0.5051562 / 1.5043238 | 1.1823848 | 1.0992127 |
| 64 | 11232811 | 0.32403943 | 0.36075362 | 0.08107674 | 0.5073859 / 1.5300676 | 1.5883141 | 1.4442853 |
| 128 | 11232806 | 0.32402197 | 0.36075020 | 0.08107857 | 0.4968554 / 1.5841252 | 2.2486244 | 2.0052727 |
| 256 | 11232799 | 0.32398702 | 0.36074328 | 0.08108188 | 0.4752763 / 1.7017225 | 3.5803685 | 3.1668717 |

The step $8/256$ lowers the independent full spectral error from .507479 to .505570 and the ordered-ball price from 1.025465 to 1.022008. Its focal price increases to 1.026224. At $24/256$ the tensor price improves slightly again while the measured focal excess becomes substantially larger. The retained endpoint motion bounds apply to each stated trial. These runs do not close the reach or fixed-metric requirements. The follow-up gives whole physical sections distinct fourth-order smoothing choices and permits a single simultaneous translation path on the material torus.

[World covectors, positive tensor and physical stage reconstruction](../scripts/r940_move_both_ends_and_the_full_registered_torus_with_preconditioned_world_covectors_for_strain_focal_and_nonlocal_contact_rows.py), blob 158e0aadc490dbe2b744724e4fe3aa7680e8f59d. Run 48320269165, job 148360563645, artifact 16293248189, 59,402,007 bytes, SHA-256 c5db3e2e80102f77178939dc0be34f24a72d20aad5185dc8626008f743d6fb21.
