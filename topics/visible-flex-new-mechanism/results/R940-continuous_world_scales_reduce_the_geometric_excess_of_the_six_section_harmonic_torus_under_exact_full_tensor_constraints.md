# World scale and an entire positive common tensor

On the [six-section harmonic torus](R940-one_compatible_material_translation_path_selects_a_real_harmonic_torus_from_six_physical_sections_at_each_time.md) let the physical position be $s(t)X_t$, with $s(0)=1$. Write $\lambda=s^2$ and use positive two-knot interpolation of its dyadic coefficients. A spatially fixed tensor is defined by the previous scalar target's frame and an $11\times13$ periodic spline with three independent entries per control. Each increment component lies within $.17$, so the normalized target eigenvalues are at least $.66$ everywhere. At a fixed trial tolerance, both Loewner constraints are affine in all $\lambda$ and tensor controls. The corresponding true sampled contact constraint is also affine: if $k$ is the inverse focal or ordered-ball radius of $X_t$, then the new surface needs $\lambda\ge (D_0k/10)^2$. We used additional reserve on the working geometry. Generalized eigenvectors found on the working grid supply cuts.

The search evaluated true spectra repeatedly. Four lower thresholds were reported infeasible for their restricted finite LPs. The working exchange stopped after ten additions at $\varepsilon=.48659388$. Its best verified work error stayed at .50229046. Thus the retained full-scale branch is the geometrically constrained initial feasible scaling, with the unmodified scalar target. The code made the full positive tensor available, but did not achieve a simultaneous improved full-tensor value in this run.

| Fraction of squared-scale increment | Proper / $D_0$ above | Improper / $D_0$ above | Absolute image gap above | Independent eigenvalue interval | Focal | Ordered ball |
|---|---:|---:|---:|---|---:|---:|
| 0 | .32321321 | .36028007 | .06382188 | .4969904 to 1.5022905 | 1.0153451 | 1.0151873 |
| 1/2 | .32383145 | .36100692 | .06873121 | .5004773 to 1.5022905 | 1.0052691 | 1.0051129 |
| 1 | .32445388 | .36173601 | .07362347 | .5039642 to 1.5022905 | 1.0043646 | 1.0029787 |

The full squared-scale range is [1, 1.04177810]. At time zero all three have focal and ball prices .99058506 and .98997370 on the independent sites. At a later time the full-scale branch still exceeds the working geometric condition. All rows keep the identical initial surface and its directed diameter upper bound $11224846/4194304$. The terminal endpoint scale, both material witnesses and the image gap were recomputed with directed arithmetic for each row. Neither the finite geometric excess nor the finite common spectrum is a continuous reach or fixed-metric certificate.

[Exact scale and common-tensor solver](../scripts/r940_scale_each_actual_world_section_and_solve_its_complete_positive_common_tensor_with_unlinearized_spectral_and_contact_constraints.py), blob c649dfd1cce1bc7cf95c99ee96065faf597e964d. Run 48323286887, job 148371393793, artifact 16294064334, 24,721 bytes, SHA-256 788c2429c06c457c883d092c52f027d2122158468fc2b00a661116e896178f40.
