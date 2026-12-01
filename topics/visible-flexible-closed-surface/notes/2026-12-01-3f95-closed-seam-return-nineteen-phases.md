# Paired observations of the closed cross-seam return

The fixed complete target is `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. The two fields are the nine-phase nonplanar Cauchy return `bc4ec776f926f2fd063594f43b1aac5a8cd578d82094be3da5ece7d2705f5ba5` and its curved/flat seam correction `69899568dca9f4b8a1c261e71617fbedc6323554132b373a83a55cbfae357e3f`. The second uses the same real-analytic material radius on the two sides of each seam and restricts the correction on curved walls to the seam-side branch $v<3/5$. The two unchanged central charts retain their registered observations. Both complete families use the same material coordinates.

Nineteen times in $[0,\pi/3]$ and all six charts gave 114 completed records and 1,433,550 chart/time/material samples. The four changed charts include material radial breakpoints and midpoints of both the existing Cauchy front and the new quintic control lattice. Every curvature and metric value uses the first and second derivatives of the actual positions. Positive target-curvature sites use $K_g>10^{-10}$ and the sign of that field's initial trace at the same material point.

| On these material samples | Parent | Cross-seam child |
| --- | ---: | ---: |
| Largest relative metric error | 0.009219391031599645 | 0.008291144056002585 |
| Largest absolute principal curvature | 2.794568091550845 | 2.796927787802132 |
| Lowest principal curvature signed by the initial trace on positive target sites | −0.05497049429866568 | −0.6660175830444868 |
| Largest lower-curvature shortfall measured against $K_g/2.7$ | 0.07757373474079449 | 0.6669551425624064 |

The child's metric peak is on chart 5 at $(x,u,h)=(.9670833333333333,4.67722518892872,.4654211338651545)$. Its negative signed root is on chart 4 at $(.3639130434782608,1.5907481959282213,.5817764173314431)$. This second observation limits attempts to refine the fixed target while retaining the same positive-curvature branch. The new displacement reduced the observed metric maximum and worsened the signed curvature. A continuous whole-field metric estimate and a normal-tube bound remain open for this family.

The paired observer is `scripts/3f95_strong_waist_cauchy_across_flat_observer.py`, SHA-256 `45af0f11d4d9a5a47ae376a0904306745a5ebab972b89c35aba78044e8cac918`. Starting from the bound seven inputs in the previous cross-seam note, use the positional order `PRIOR9 RAW_SEAM PRIOR_PAIRED_ROWS OUTPUT F105 EXTERIOR TENSOR REFINED FRONT --grid 24 57`. The binary position and metric inputs remain bound inside the consumer. The complete output is `observed-f105-cross19/complete.json`.
