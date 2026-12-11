# R2024. A fully clamped two-boundary shoot across the balanced outer shoulder

The inner data are the 768-angle R2016 tensor and Euclidean frame on $x=27/16$ of the fixed numerical balancing parameter. The outer data at $x=16/5$ are the two covariant R2020 rows of the retained R1878 finite height cap with the same parameter. The endpoint compatibility checks of the cap-to-shoulder coordinate conversion passed at both ends. All sampled cap rim gradients had $1-|dZ|_g^2>.0601$. Interior cap data in this computation come from a finite height expansion.

[Run 48871142776](https://github.com/Rogerhu12/math-research-public/actions/runs/48871142776) fixed both angular and mixed rows at both latitudes. The radial component is the exact algebraic Gauss value of the other two rows for the prescribed $g$. Its midpoint conservative equations use both Codazzi residuals. The original 14 radial intervals × 96 angles and 24 × 192 grids took 12 and 16 nonlinear steps at each interior time. Four time sections cover 9 or 17 distinct cosine phases. The position and orthonormal frame are developed from the stored inner frame on an independent grid with twice the radial and angular resolution. That grid uses the original boundary data at its own material points.

| Fitting grid | Half-time independent Codazzi maximum | Half-time outer Gram, Fourier | Half-time outer Gram, fourth-order | Largest sampled Fourier Gram across phases |
|---|---:|---:|---:|---:|
| 14 × 96 | 1.26063 | .402452 | .402584 | 9.17247 |
| 24 × 192 | 1.27558 | .402171 | .402175 | 12.16973 |

The larger peaks occur near $t=.96193977$. On the finer endpoint fits the independent Codazzi difference residuals are identically zero by the exact endpoint subtraction, and the physical Fourier Gram peaks are below $5.46\,10^{-9}$; the fourth-order peaks are below $6.33\,10^{-8}$. The same cap and inner row conditions are thus met in representation at both endpoints. In the interior, fitting the two fixed boundary traces and Gauss does not produce a sufficiently isometric development. The actual physical Gram is the decisive check. These two discretized attempts do not rule out another realization of the same boundary values, or a full motion with a different cap trace.

Use .github/workflows/larger-6b811939-osc-frozen-metric.yml at 34a54d8dd1eccc6e19d64c72233a678c8f770b4b. Each section retains the outer controls and final developed frame at all the computed phases. The four out-of-tree ZIP SHA256 values in phase order are 18a64d2cbcb9ded2444fc9b0dc0f8255bf0f984eb7f6b52e21359d42bcde7311, 29c1ab9865ea9e0ae7ac12afdcfeb3a25055a24bb7cdb204d9fc3c37a2833ef8, f5a1b3670d05df917414d53a52a5d87705f96dcb8a4a6843da39aa00628a7cda, and 962c884af0eb9fc22072ed2d429e688417dd9647a20a5f14f4c68f4be7683e2b.
