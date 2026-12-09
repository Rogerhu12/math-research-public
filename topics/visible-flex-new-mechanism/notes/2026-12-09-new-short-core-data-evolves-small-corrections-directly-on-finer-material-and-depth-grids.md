# A new short-core input evolves small corrections directly at higher material and depth resolution

The [actual high-order defect measurement](2026-12-09-the-frozen-one-ppm-core-needs-new-high-order-data-for-the-true-GC-bridge.md) showed that the old literal 1024-angle, .005-depth Hermite core is not a useful close-GC approximation in its differentiated quantities. Its complete one-ppm Gram proof remains valid. The response is a new short-core input, not a repeated certification of the old function.

## New actual discretization and representation

Only 0≤z≤.02 is evolved. The old evolution to .45 is not repeated. The true closed waist, λ=3/25 quartic metric and incoming height remain the same.

- 131072 concentrated Gauss angles, with ratio .065.
- 8192 actual fixed-material rays, eight times the old number.
- 80 output depth intervals, spacing .00025.
- Maximum RK4 step .0000625, also restricted by the actual angular CFL.
- Four-point periodic interpolation on the concentrated Gauss grid.

The ray state stores the deviations of position, frame and material variations. In particular the physical position is represented by Γ+ℓ(z)e_y+δX, and δX itself is integrated. If V=e_y+δV, then δXz=δV/J. No subtraction of two order-one Cartesian positions is used to recover δX.

The other frame deviations use the same Gauss–Weingarten equations, reconstructing the complete frame only on their right-hand sides. The output first jets use stable expressions such as

$$\delta X_u=R[(J-1)T_0+J\delta T],\qquad
J-1=\frac{\lambda^2z^4/6}{J+1}.$$

The same actual position supplies the six saved correction slots. The incoming correction two-jet is projected to exact zero and the measured size of that projection is reported, as in the original literal-core definition. A single tensor-quintic shared-jet definition is then saved on the new exact angular grid. Its being a C² function does not by itself make it an exact GC solution.

## Independent quantities on the new actual function

After the new data returns, every new angular/depth cell is priced at two angular and three depth offsets. This gives 3,932,160 evaluations of its own third jets, both fixed-material GC equations, normalized frame and full algebraic two-jet defects. These are new inputs at new points; no old Gram or residual calculation is repeated.

All depth profiles and the complete material address of each worst defect are saved. The full new shared polynomial, direct six-jet data and integrator checkpoints are retained as native artifacts. Only small UTF8 source/configuration/results enter the repository.

[Actual new configuration](../computations/20261209-new-direct-deviation-short-core-with-8192-material-rays-and-80-depth-intervals.json). [Source](../scripts/r940_evolve_new_short_core_deviations_with_finer_material_and_depth_data.py).

This calculation does not replace the core in any running outer world. Its finite residual maxima are not continuous error certificates. The new full-cell residual and world-two-jet bounds must be established before a verified true-GC transfer is claimed.
