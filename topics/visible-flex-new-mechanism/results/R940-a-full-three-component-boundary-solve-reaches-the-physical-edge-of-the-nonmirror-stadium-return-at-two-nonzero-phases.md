# A full three-component return solve at two nonzero stadium phases

The input is the fixed $d=.18$ initial return metric and the genuinely shifted material circles of [the Cauchy calculation](R940-two-genuine-shifted-hard-boundaries-enter-the-same-strong-stadium-return-and-expose-its-positive-curvature-cauchy-instability.md). The $3072$-angle, $273$-station reference was read from its retained artifact. The solve uses the complete $0.30\le v\le1.34$ return. All three covariant components of $b-b_0$ are independent interior unknowns. The spatial hard two-jet fixes all three at $v=.30$.

Let $L,M,D$ denote the $ss,sv,vv$ entries. The two Codazzi equations are linear in their differences for fixed $g$. Each radial interval contributes its exact difference operator on the left and the mean of the two nodal right sides. The angular derivative uses the periodic centered four-neighbor stencil of order four. The third row is the actual nodal nonlinear Gauss defect divided by $\det g$,

$$
(D_0\Delta L+L_0\Delta D-2M_0\Delta M+\Delta L\Delta D-(\Delta M)^2)/\det g .
$$

Successive least-squares steps retain the entire hard edge. The terminal second form and terminal position are free. Cubic interpolation of the recovered components defines the input to separate midpoint spatial-rotation developments, at 6 and 12 substeps per retained interval. In particular, the full physical six-jet uses angular derivatives of the integrated position and of its real radial velocity. Six angular or radial entries of a virtual frame cannot replace these spatial derivatives.

| Phase | Rays × radial stations | Physical maximum Gram spectral error | Physical maximum absolute principal curvature | Physical opposite-edge chord at $v=1.34$ |
|---:|---:|---:|---:|---:|
| 0 | 64 × 42 | $1.49\,10^{-14}$ | 1.000000000000003 | 2.67692308 |
| .025 | 64 × 42 | .01479001 | 1.036774 | 2.83016474 |
| .025 | 128 × 83 | .00741068 | 1.199183 | 2.83018178 |
| .10 | 64 × 42 | .02105444 | 1.046055 | 3.29197441 |
| .10 | 128 × 83 | .00966969 | 1.153426 | 3.29083128 |

The finest virtual last-step Codazzi RMS values are $3.82\,10^{-7}$ and $5.03\,10^{-7}$. Upon the independent physical readback the maximum endpoint discrepancy between an actual and a virtual second-form entry is $.17555$ and $.24014$. At the zero calibration it is below $4\,10^{-14}$. Thus the virtual residual gives no ppm-level physical bound.

At the flat-side entrance the trial values $q=-M/L$ on the fine grids have maximum magnitudes $.05240$ and $.06841$. The conservative whole-maximum-width estimates for $1+vq'$ attain $-.570$ and $-1.468$. These are finite sufficient tests for the complete variable-width material side. They supply neither a verified immersed side nor a proof of a fold in the actual width domain. The last column of the table stops at the entrance of the flat side. Comparing that column directly to a shortcut that ends at the far edge of the side would compare different material points.

The simultaneous problem produces two full physical returning surfaces where the one-ended scheme stopped in the positive-curvature region. Both remain numerical candidates outside the metric tolerance, and the finer ones exceed the focal-curvature budget. The retained true position and derivatives are suitable starting data for an independent physical correction; no existence or nonexistence result for a complete isometry follows from these trials.

## Computational record

[Run 47694326831](https://github.com/Rogerhu12/math-research-public/actions/runs/47694326831) used [the three-component solve](../scripts/r940_solve_all_three_second_form_components_on_the_whole_mixed_type_stadium_return_with_the_true_nonmirror_boundary.py) and [the fixed-material ruling readback](../scripts/r940_transport_the_exact_flat_side_rulings_and_their_two_outer_chord_forces_from_a_saved_full_return.py). The target metric and both hard boundary solutions are identical to the frozen inputs identified in the Cauchy record. Each archive includes the actual six-jets, both independently integrated physical fields, and all three solved shape components at every node. The moving runs use case 0.

| Phase | Rays | Artifact | Bytes | SHA-256 |
|---:|---:|---:|---:|---|
| 0 | 64 | 16005973160 | 1302270 | `871082a9a2c44e5e802c0255988b4de22140365014db2ab4b83f2a3a3719739a` |
| .025 | 64 | 16006780524 | 1321858 | `bc39ec60771a8008f06ea18e9b88f3d701c81a5a118390024172cd1e6ef4d6a5` |
| .025 | 128 | 16005964785 | 5205414 | `423c097be4501bada92038fb422979078683522726ef9c225e53b87a05145108` |
| .10 | 64 | 16006123906 | 1334208 | `44ec0c5b87f759ec5c472f17ac910beda45fdd7fe6a1d6a81f65d8822a8e1385` |
| .10 | 128 | 16006830550 | 5306586 | `9266d66fa7b9f98760159aa89f8ae7b9c39ec28b21713d533acd0c20f5b41abe` |
