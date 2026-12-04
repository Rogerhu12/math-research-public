# Two open hard pieces agree to roundoff at the rims, and the position between their two plane feet loses its curvature bound

The selected .0017 canal and both of its material coordinate fields were restored from [the preceding run](2026-12-04-47336471235-the-resolved-wide-canal-and-two-positive-harmonic-material-coordinates.md). Along each rim the new surface coincides on a positive open band with the archived donor position. The lower donor is the 2048-angle Cauchy continuation with physical extent $.005978756698678757$. The upper donor is the original scale-two polar disk at physical cut $.375$ and height $1.43$. The cut is strictly inside the archived disk, so its original position supplies both sides of that rim.

At 197 displaced independent angles the six differences in physical radial units, ordered as $(X,X_s,X_u,X_{ss},X_{su},X_{uu})$, were

| Rim | $X$ | $X_s$ | $X_u$ | $X_{ss}$ | $X_{su}$ | $X_{uu}$ |
|---|---:|---:|---:|---:|---:|---:|
| Lower | 2.24e−15 | 1.91e−15 | 2.67e−15 | 5.28e−16 | 2.12e−15 | 4.91e−15 |
| Upper | 4.62e−16 | 1.14e−15 | 1.72e−16 | 1.62e−15 | 1.12e−15 | 1.77e−16 |

The input fields matched the previous six stored fields identically at the replay points. Registering the previous raw canal directions back to their material sites recovered the old positions within $1.17\cdot10^{-12}$. These are checks of the identified, finite Fourier and Hermite donors. The angular and radial discretization error of the underlying analytic solutions is a separate quantity.

## Three new physical joins

For each material longitude both surfaces were developed over the same instantaneous tangent plane of the hard rim. Each plane foot was solved independently. The plane point and the two normal heights were interpolated with one quintic material cutoff. The literal donor occupied the inner 24 percent of each width. The two coordinates of the preceding surface and the Cauchy evolution were reused without new optimization or time integration.

| Physical width | Literal donor width | Plane-foot results | Whole spatial result |
|---:|---:|---|---|
| .0009 | .000216 | Maximum residual $5.66\cdot10^{-12}$, minimum oriented Jacobian .17791 | A resolved right-hand peak of $8.1625414320\cdot10^{10}$, severe two-sided normal-ball penetration |
| .0025 | .000600 | Residual .00011808 exceeded the selected tolerance | The attempted transition ended before the first complete grid |
| .0044 | .001056 | Residual .00033318 exceeded the selected tolerance | The attempted transition ended before the first complete grid |

For the completed .0009 case both open strips had zero difference in all six fields from their donor at the additional test ring. The ordinary two grids returned maximum curvature $3.287824$ and $3.287819$ and local ring-RMS Gram error $12.63564$ and $12.04294$. Their positive area and small curvature do not extend to the transition. At material radial fraction $.9995392857142857$ and longitude $4.139351920394605$ the resolved new spatial row attained the large peak above. The minimum sampled area in the transition was $.000115289$. At the old canal witnesses that moved, curvature attained $72.60784$ on the lower side at fraction $.0004298181991148238$. The 4464 old witness sites outside the changed bands kept their original positions. Of 3600 old sites inside, a strided set and the 24 previously largest curvature sites were included in the new measurement.

The greatest measured origin radius was $1.476996$. At design radius $.30049$ the lower and upper signed-flow minima on the reported union of grids were $-.577361$ and $-.315935$. The measured inward/outward ball penetrations were $.280120/.144236$ at radius $.286$, $.295499/.147904$ at $.30049$, and $.298905/.149272$ at $.3058$. The donor matching and measured plane-foot Jacobians therefore coexist with a badly distorted spatial transition. The normal height and tangent-plane point moved with the *same material cutoff*. A common physical transverse coordinate represents a different geometric join. The negative signed-flow measurements are direct observations. A classification of the exact singular set of this join would require a further argument.

## Reproducibility

[Run 47340003016](https://github.com/Rogerhu12/math-research-public/actions/runs/47340003016), [job 145065091261](https://github.com/Rogerhu12/math-research-public/actions/runs/47340003016/job/145065091261). The new join source is `47f4eb72748cc59f5a3c8fe4c4a7cab850ed3909`, entry `71ed10a04571ffc0935cf680a8cc516ff19b7f84`, configuration `0afffface4306580d1776dac884dd6baad332e4c`, workflow `20fa740d1adf2a3340bb70f58f83679e0a156aab`, and trigger `7acb96ae53b7d19011290ec210138acea6666044`. Inner scientific time 16820632425 ns and outer command time 17407454916 ns. Three previously uncomputed widths were attempted, one completed. No previous harmonic fit, Cauchy evolution, initial canal-width measurement, or LP was repeated.

The selected hard mouth is `ec3658183ccb4335f57aa1040c3a736c7a682228a9ceef741fe89858a451f8ce`, the lower donor `5186600aceeea4f5aea760e9064dbf0dfd1a4e7b7e1d81d410924abf7d6b1020`, the upper donor `513f84137059c0f13b0f19187e972829a5ca4520fdfa8efe1fe71db35c7524bb`, the returning spatial controls `9c37633d73ce07a777cafe9eedaac0618dbe5bc38d663285695b89718a8fcd06`, and the two returning material labels `111cedecd4a31196da483b7301803e7600c27fc9e456e74ca344106cb9c6d1b8`. The output [artifact 15843806521](https://github.com/Rogerhu12/math-research-public/actions/runs/47340003016/artifacts/15843806521) has 1877080 bytes, SHA-256 `23fe510aafeed9a0c5441b6a24606552d5c11a4450d4a0c42c9785f0881afe14`. The summary has 5341 bytes, SHA-256 `d9668738978beb55da78e9756c8c1fc9fad7ca06ac5f6407af9c949cd12edbac`. The two complete-grid outputs have 434165 and 830376 bytes, SHA-256 `cabc99f78b90679dcacbeca2939ea7ceef3d0fffe2b0031cee1969b1769c095a` and `485895f582883f4debe8b814e495439c56a8be7723c43e5cf7ff77b8d94c6678`. The resolved transition has 612072 bytes, SHA-256 `32f9c4ba4ab263579657af5e42636b671e4f6606070ef818f5f25005d9db6921`.
