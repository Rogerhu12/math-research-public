# R2814. Two further full sphere time slabs with the required thickness

All R2742 motions satisfy the R2790 reach bound $>.3307>.1D_0$ throughout
$$
 [0,.01953125]\ \cup\ [.951,.972].
$$
Use stored binary64 endpoints. Add to R2790 the complete third and penultimate intervals of the 26-piece motion. They are common to the entire homotopy. This concerns the actual B path and excludes the separate changes of reference in R2798.

Use R2778 with global Chebyshev conversion throughout, $965$ shoulder and $634$ polar radial cells on each slab. Retained mass is below $6.826$, with discarded mass below $4\cdot10^{-51}$. Each row lists the lower singular and signed margin bounds for both charts. Every cell passed for both signs. Hence the principal curvatures are bounded in absolute value by $3.02378$ and R2742 gives the stated reach.

Interval|Time degree|Shoulder singular|Margin|Polar singular|Margin
---:|---:|---:|---:|---:|---:
2|22|.21048|.00000547|.81765|.00714
24|34|.22464|.00003713|.81765|.01170

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/173cbf71b8ca269e2e447345044929ef9bdd141c/.github/workflows/larger-6b811939-physical-curvature-over-the-earlier-common-polynomial-motions.yml) · [Public run 48975627174](https://github.com/Rogerhu12/math-research-public/actions/runs/48975627174) parts 0–1 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/333e4abb92b91d354f362ae0aaff529ba52a1db6/.github/workflows/larger-6b811939-control-curvature-on-the-inner-early-and-late-intervals-in-a-global-chebyshev-basis.yml) · [Public run 48973774173](https://github.com/Rogerhu12/math-research-public/actions/runs/48973774173) parts 2–3, using checked R2586 data. SHA-256 of coupled-report.json in interval then chart order follows.

```
487339c50dae329d05e8b09bc7605616004d11b59aadb1f58de53a7e34c80600
6d53e0e7102ec12b663aa64fc7970a7beeb131cbc5f2cef649f6648f809e9e68
5bd60c4688da1b5131f9ba55baece4108124f826a01be95d67f0155b2308ec6b
18eb3c739f324f837ec40e52d9b5939472ae7f3d2aad922b6c31a1df52c884d7
```
