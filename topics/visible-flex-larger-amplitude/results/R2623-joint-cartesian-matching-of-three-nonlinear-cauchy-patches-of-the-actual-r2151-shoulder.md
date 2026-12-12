# R2623. Joint Cartesian matching of three nonlinear Cauchy patches of the actual R2151 shoulder

Use the same initial $F_0,g_0$ at each test clock. Begin the Cartesian developments of R2619 at $x=.19,.25,.31$ and extend each by .06 in both directions. On each of the four consecutive intervals in $[.13,.37]$, the quintic gate $w=1-10u^3+15u^4-6u^5$ interpolates the two world positions. The extreme positions are the unchanged original sphere. The first two gate derivatives vanish at the endpoints, so these are physical $C^2$ positional joins.

For a corrected seed trace with arclength $s$, curvature $\kappa$, unit tangent $T$ and principal normal $C$, vary its position by $pT+(p_s/\kappa)C+w(T\times C)$. This preserves squared speed to first order. At each seed solve for $\delta Y_x$ in the same noncharacteristic three-frame as R2603 and develop its true linearized Cartesian equations on both sides with RK4. Use even sine modes for $p$ and even cosine modes for $w$, divide by $1+k^2$ and scale by $10^{-9}$. The three starts have independent coefficients. The final physical position consists of the nonlinear background plus the chosen linear combination of position fields. Its measured Gram includes all quadratic cross terms.

At angular/radial-step/order settings $(144,24,18)$ and $(224,48,32)$, fit the whitened three Gram entries by three successive weighted least-squares steps either on the inner $[.19,.31]$ or on the entire $[.13,.37]$. Include the zero-control chain. Re-evaluate the seven candidates on twice the radial training density and an angular grid shifted by .371 angular spacing. The table gives fine-grid spectral peaks in ppb. Minima in different columns may use different candidates.

| Original clock | Original full collar | Unfitted chain full | Best full | Best inner |
|---:|---:|---:|---:|---:|
| 0.015225380246798 | 1.674978 | 3.008234 | 3.008234 | 2.321184 |
| 0.5 | 0.411486 | 1.394738 | 0.849624 | 0.574519 |
| 0.972 | 0.378880 | 3.056391 | 1.455571 | 0.788636 |
| 0.07050112985249479 | 0.546734 | 1.120232 | 1.056385 | 0.775927 |
| 0.9288468826073166 | 0.505259 | 3.998649 | 2.173945 | 0.601353 |
| 0.9857955337261094 | 0.528539 | 4.851627 | 2.835731 | 0.945834 |

Including both exterior joins in the fit can lower the unfitted defect, e.g. from 3.05639 to 1.45557 ppb at $t=.972$. None of the six tests lowers the original full-collar peak. Interior-only fits can have outer peaks far larger than the unfitted chain. These are finite-grid measurements and do not extend the established R2151 full-time certificate.

Reproduce with the workflow at commit `edc417c4e5c5b667b5b8c6429b152a448808fcf4`, public [run 48961575257](https://github.com/Rogerhu12/math-research-public/actions/runs/48961575257). The workflow includes material geometry reconstruction, all Cauchy equations, Fourier signs, gates, solver weights and independent evaluation nodes. SHA-256 of each full JSON by case 0–5:

- `f38d86b747e1f3f63e5567afa7307b14ec34c4ef866d5b0add5933e36c17e0e6`
- `f854d06f44966dcb1fe57e4ab21a2d8d69ca28fd67edcb7070d4ae165ea96b11`
- `b0776cf51e45f44ff15b74bab6b6e1fcc116bed4f28ff07db68d27a66ac3ef23`
- `4c85d3bf8cc9fe5c67f10921a4024071c86d0c0b1791bfa493b2e1af64173e1e`
- `ca2aa7951b599fab00a868f5691f787e7f75c772964ee4432de0f058fd80ce9e`
- `d6ef0b5d34c8264afb11a556e2fc17a8aece2f092936187b8a2f665f708cd2ed`
