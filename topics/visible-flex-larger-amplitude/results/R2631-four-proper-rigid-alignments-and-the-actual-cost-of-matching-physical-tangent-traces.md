# R2631. Four proper rigid alignments and the actual cost of matching physical tangent traces

On the R2623 three developed Cartesian annuli, use the original outer pieces and the four circles $x=.16,.22,.28,.34$. For two angular derivatives $V_i=Y_{i,q}$ define the sampled positive tangent discrepancy
$$
 J(S)=\tfrac12\int |V_1-SV_2|^2/|F_{0,q}|\,dq,\qquad S\in SO(3).
$$
A proper SVD fit to $\int V_1 V_2^T\,dq/|F_{0,q}|$ gives the minimizing rotation. Choose the translation by minimizing the arclength-weighted squared position mismatch on the same circle. Compose the four relative rigid motions, then apply the R2623 three-dimensional quintic joins. Thus the positioned right outer piece is allowed its own rigid motion.

The free periodic functions and spatial resolutions are those of R2623. Solve the simultaneous linearized tangent-trace fit, with the three independent seed coefficient vectors and four infinitesimal proper rotations. Use either the two interior or all four interfaces with scaled singular-value regularization floors .001 and .000001. Also evaluate zero seed controls. Recompute each actual rotation and translation from the unshifted angular grid and independently measure the positioned seams and genuine spectral Gram on the shifted material grid. The table shows fine-grid values $(224,48,32)$. $J_{\rm sum}$ uses the four held-out circles. The fifth candidate (all interfaces, floor .000001) minimizes their sum among the five at every tested clock.

| Clock | Zero controls $J_{\rm sum}$ | Minimum $J_{\rm sum}$ | Original whole collar ppb | Best positioned whole collar ppb |
|---:|---:|---:|---:|---:|
| 0.015225380246798 | 8.24720e-16 | 7.10525e-16 | 1.674978 | 3.091623 |
| 0.5 | 8.49811e-17 | 4.69704e-17 | 0.411486 | 1.315622 |
| 0.972 | 8.24407e-17 | 2.56883e-17 | 0.378880 | 3.319484 |
| 0.07050112985249479 | 2.31688e-16 | 1.71408e-16 | 0.546734 | 1.243507 |
| 0.9288468826073166 | 9.68656e-17 | 3.14776e-17 | 0.505259 | 5.281861 |
| 0.9857955337261094 | 7.85123e-17 | 3.27375e-17 | 0.528540 | 7.731338 |

All six sums decrease under the simultaneous fit, but the best actual full-collar Gram among the five at each clock is obtained with zero seed controls. The collar is $[.13,.37]$. It includes both outside transitions. These finite numerical sums do not give the all-time convergence hypothesis or the uniform regularity constants of R2627. The table distinguishes its positive seam diagnostic from the observed physical Gram after gluing.

Reproduce the geometry, proper placements, free trace solves and unrounded values with the corrected workflow at commit `cfd58aba2fbb3543a93f080a90f0ca5498ab6312`, public [run 48963645681](https://github.com/Rogerhu12/math-research-public/actions/runs/48963645681). The complete JSONs, including actual rotations and translations, have SHA-256 by case 0–5:

- `48bdf37e1493ca12c633d31c380f371132b316ee6b916a807609a06d297fe3db`
- `fc2d0fc11ffbf78fd097026ae0271bbf93388c8b32f47e11934c656cd79e00ef`
- `5782ed5f8977a530609d65cb95e77b0157e255ac4406c0b89d4422c3208cb8bf`
- `ca058836d656af7e48dc16fd3f1e73954ba99472f476f5b1843290a35d0d1834`
- `a5d646943507e637802fd750f35b08456b6f90b7576afd864f6cbe0ff5f05575`
- `30629f6a00826e6cef793fb61806025e2faf4971de9cac2e1e6f213eb5a67596`
