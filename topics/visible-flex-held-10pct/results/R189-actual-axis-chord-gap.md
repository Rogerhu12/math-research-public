# R189 — Actual material chord gap at the cloud cap and shoulder

For the actual finite cap of R186 and the actual cloud shoulder tensor, every relative rigid placement, including a reflection, leaves a maximum positional error on the material seam greater than **3.4868915149e−6**. This assertion concerns these two fixed returned patches with their existing material labels.

The field is `a253c500ea999435c495987a3dfaebac133f944fa29f3475a798a2bca2e9233f`, the full geometry file is `479440e5e1e9c97875e6c11d7e55975f871c76b65142f62462d44c38107cbc0d`, and the shoulder tensor is `112e276af632280ebe885c3b3375450f33bb0ce54984f3a6d8383477ab3c03c2`. The cap receipt and all parent certificates are bound in the [original interval receipt](../scripts/resume_980f70e5/parameters/strong-cartesian-rim/axis-collar.json).

## Proof

The reflection symmetries make the radial connection vanish on each of the two material axes. The horizontal radial speed there is

\[
 a(r)=\sqrt{1+w(r)^2-p(r)^2},\qquad p=w+v.
\]

The analytic pole and corrected first span are bounded by R186's actual position support. Before the first regular radius, the unchanged background satisfies \(|w|\leq 3r\), while its actual correction satisfies \(|v|\leq Cr\). The resulting position uncertainty is included explicitly. On all subsequent intervals, split at every macro-control edge, the code integrates the exact rational polynomial coefficients in the fourth-order expansion of \(\sqrt{1+z}\), where \(z=-2wv-v^2\). The dyadic coefficient error and the full geometric remainder \(|z|^5/(1-|z|)\) are included outwards. The actual shoulder radii are evaluated directly from its stored tensor.

This gives the following intervals for the cap radius minus the shoulder radius:

| Material ray | Enclosed radius difference |
|---|---:|
| \(0\) | [3.4868915149767086e−6, 3.486891516241008e−6] |
| \(\pi/2\) | [−3.4625039855391045e−6, −3.4625039787614387e−6] |

Each antipodal material pair has equal height, so its chord length is twice the corresponding horizontal radius. For any two labeled endpoint pairs \(x_+,x_-\) and \(y_+,y_-\), and any \(Q\in O(3), b\in\mathbb R^3\),

\[
\left|\,|x_+-x_-|-|y_+-y_-|\,\right|
\leq |Qx_++b-y_+|+|Qx_-+b-y_-|.
\]

The larger endpoint error is therefore at least the absolute radius difference. The first certified interval proves the claim for the full Euclidean group.

## Concrete collar exclusions

The [same original computation](../notes/2026-12-02-980f70e5-two-axis-collar.md) also evaluates the true physical metric of twelve specified shoulder-side quintic Hermite corrections. Each correction vanishes to order two at its inner end and matches all three actual cap endpoint jets at the outer end. Its width is the last 1, 2, 4, 8, 16, 32, 48, 64, 96, 128, 160, or 196 shoulder spans. A certified interior point on each axis violates the relative metric threshold 1e−6 for every tested width. Even at 196 spans, the two lower bounds exceed 3.1338520741e−5 and 3.1539861000e−5.

This excludes these specific repairs. It does not exclude other collars, a change of the returned field, or a different material identification. It supplies no global impossibility theorem for the topic. The exact common boundary, all-time closed embedding, and genuine fixed-metric refinement remain open.

Source: [cartesian_axis_collar.py](../scripts/resume_980f70e5/cartesian_axis_collar.py), SHA-256 `f3ee873cacf1b8207819562108b1e71d5c315dff721665de4d34054e3681f56a`. Receipt SHA-256 `8b33f15e5be0e90f11de8a9c0149a136f75b9ae4ed0917feb76cc2158e18acee`. Root independently reran the complete interval computation on the cloud inputs and obtained the identical receipt.
