# The two physical returns from the finite R446 motion

The reference in these calculations is the fixed marked metric `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. The original material coordinate on the inner wall is (v), with (v=0) on the circle (r=1). The exact finite deformation of the marked annulus and the independent closed six-chart outer return are recorded in [R446](../results/R446-finite-frenet-isometric-marked-annulus.md) and [the original-equator experiment](2026-12-01-3f95-finite-frenet-physical-returns.md).

The outer return integrated and fitted actual Cartesian fields. Run 46583741875, job 142424419773 produced complete family `b47e9d56c72426e4e9d4e1feafdc9b9aadeaf59130e33f5ba3b2b0216bcbd077`. At three independently observed times the outer-region Gram peaks were .01884622, .02216604 and .01743873. Across eleven times and all six charts the observed peak was .02891101, on inner chart 2. The observed maximum absolute principal curvature was 2.78020 on inner chart 3. The largest remaining signed-curvature debt was .32577. Those values identify different problems on different pieces of the same physical family.

An independent computation used the actual inner-circle Cauchy data of the finite Frenet motion. Its source is `400c23378b3a1afbf4fb80e08da113f41fb23b22`, run 46584364851, job 142426507524. In target arclength (s) with meridian radius (f), the Gauss equation gives (a=(K+b^2)/c). Codazzi gives (b_s=a_u/f-2 f_s b/f) and (c_s=b_u/f+f_s(a-c)/f). The position, two tangents and normal are integrated at the same time. The compact numerical position uses all Fourier modes through the quoted degree and quintic radial Hermite interpolation. Gram and curvature below are evaluated from the derivatives of that position, independently of the transported frame. The first row of its coefficients is zero after checking the actual original edge to better than (4.1\cdot10^{-17}). There were 385 by 439 observation points on each positive-length partial strip.

| Frenet parameter B | Spatial degree | Last v | Relative spectral Gram peak in ppm | Maximum observed absolute principal curvature |
|---:|---:|---:|---:|---:|
|0|72|0.009059858|0.79574|3.946559|
|0.2385|72|0.007150829|25.25164|3.578600|
|0.477|72|0.002635238|31.40138|3.528405|
|0.477|120|0.002483175|23.39317|3.617331|

All four integrations reached their search cutoff of absolute shape eigenvalue 4. The cutoff for the normal coefficient (c) triggered on zero runs. At (B=0), the substrip through (v=.00199680) gave Gram (9.59\cdot10^{-11}) and curvature 1.05646. At (v=.00496957) these rose to (6.04\cdot10^{-9}) and 1.38974. At (B=.477), the 72- and 120-mode physical fields already had curvature 3.05267 and 3.03492 respectively near (v=.001998). These are finite spatial Cauchy developments from an entire prescribed circle. The complete closed-surface problem permits changing the position and the normal derivatives there. The present calculations supply neither an impossibility theorem nor a continuous Gram or curvature certificate for the returned walls.

The four produced archives, in table order, were

- `7031f9f6fd6ed8ae26d127d8af352b0d9be789ec53f976aa64a6eba447a9777b`
- `ec9a264ddd76a1a15d9bb9d46cae7e8d79f5c8c884dc1f0c6fcacfbdbd2e17b5`
- `42776d614cc2fb130bf126c0fd172978126f274ce05395941a341756fe7838c9`
- `c76a11d0152ca0371d100dc89f2dc32d4c86abbc934eccd185946e8b58feb3b8`

On 2026-12-01 at 05:40:36 UTC the runner executed the literal public and private pulls. The respective heads were `8a5e73238ce71aec7785641d0bb3c9255834c6bf` and `a417a9c9b07922cd142277c6025fa276f2d7cfad`. The public-root, topic and private-root README blobs were `7995ed481ede27c17bd5bc67b80604612403a328`, `0fcd0958b4c11d310601a8add083087d6c038b90` and `ed9da425aff9f33396e31bb43abfdf086c20f3f7`. The session entry was verified. The next complete physical field uses one world-Cartesian quintic through both (r=1) curves and the inner equator. Only the two circles (r=1.0065), lying strictly before the marked neighborhoods, retain zero correction jets. This changes the Cauchy boundary condition itself.
