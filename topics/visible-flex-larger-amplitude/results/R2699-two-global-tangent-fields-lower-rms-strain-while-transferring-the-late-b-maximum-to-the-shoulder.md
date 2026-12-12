# R2699. Two global tangent fields lower RMS strain while transferring the late B maximum to the shoulder

Use R2663 candidate 3 and its original B initial metric at .972 and 1. Let $T=a e_r+b e_q$ in the unit material meridional and circular directions. For $T+h n$ the true first variation is $\mathcal L_Tg-2hII$. In the B-orthonormal frame represent symmetric forms by $(E,\sqrt2F,G)$. Eliminate the signed height by projecting perpendicular to $2II$. The remaining two tangent fields are fitted together in a $96\times44$ cubic radial/angular grid, with reflected even and odd angular amplitudes. Restore the projected height after each of three weighted least-squares solves, fit the full three-dimensional position displacement into the native 92-pair Cartesian quintic space with its pole and seam constraints, and recompute its complete physical Gram on the two held meshes.

| Time | Selected comparison | Original RMS | New RMS, .317 / .863 | New spectral peak, .317 / .863 |
|---:|---|---:|---:|---:|
| .972 | Third solve, half step | .012230 | .010179 / .010183 | .042789 / .042245 |
| 1 | Third solve, eighth step | .009619 | .009023 / .009023 | .033272 / .032757 |

All entries are in ppb. At .972 the new peaks lie at shoulder $x=1.05504,1.05437$, $q=1.48462,1.48689$. At 1 they move close to the waist at $x=.02354,.03508$. The actual original two-grid peaks are .018150/.018216 and .014989/.014943. The minimum of the tested full-sphere peak costs therefore selects the zero step at both times.

[Workflow and frozen inputs](https://github.com/Rogerhu12/math-research-public/blob/5df474f915aa4f72e31c6e2c479a363a58c14583/.github/workflows/larger-6b811939-eliminate-the-normal-height-and-fit-two-genuine-global-b-tangent-fields.yml) · [run 48973751432](https://github.com/Rogerhu12/math-research-public/actions/runs/48973751432). The SHA-256 values below are in state and report order.

- At .972 the hashes are `da769bee24bb0185ded2cb225c810ed6c59bdddc2ac4baea356ab8c20b487558`, `440d2f98dd99cdfaac3deb43e1fc0cd4ae3a499d9e9e55e32e46444275a8bd90`.
- At 1 the hashes are `caaa5b3c466cfbef6146901df89bcb8bca2150b08ebd48a06d67a8da6ef0d3b5`, `958197960df816ff11c6c0969ba201300d4d22c61f0cdc83d5173fade04342a4`.
