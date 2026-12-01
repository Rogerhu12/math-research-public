# A second time, angle and radial enrichment of the actual fixed 23408 family

Use the unchanged initial metric `2340801b43ca697fed059cdf1247e59e1eb596681376b4a208643ea56f1756b1` at the same material point for every assessment. The incoming complete position is `1630f392f3298f857e370bcc2961274494a6bf4ae3b29b86d9d770c12cf0f7dd`. Its time-zero tangent pair is used in full, including its mixed Gram entry. Add a Cartesian correction in 128 periodic quintic radial spans, 33 real angular Fourier components, and eight independent temporal functions $tP_l(2t-1)$, $0\le l<8$. The coefficient tensor has 101376 entries. Nine actual directions in that space entered the reduced optimization. All original charts, marks and physical time endpoints remain active.

For a test direction in the orthonormalized initial tangent plane, the positive signed Gram error is affine plus the positive quadratic correction $|D w|^2$. Supporting planes of the quadratic are exact at their price point. On the negative branch, removing $-|D w|^2$ gives a global upper bound. At each iteration the code diagonalizes both matrices at all 190640 sampled points. It retains every previous cut. With a normalized coefficient one-norm budget of four, it priced 381280 signs and kept 178 planes. The final numerical upper is 0.8560930965 times the incoming union peak. The LP gap was $7.80\,10^{-8}$ in that normalization. This computation only optimizes the specified sampled model and finite direction family.

The selected physical step is exactly one. Its coefficient digest is `d43a6c2a28b86eb2573a765ed927c0b49638c930421325ba271962fef1faaa61`, archive `d1e94a3ce52311fbcf6273e1cb4e630147a7ae90d14637fa599f2b07a05f350a`, and composed physical family `f4e4ecf74ba438af8f9f9ef05869b4b6563113208e6dfc6ad105ea13d3098aff`. Direct nonlinear validation gave the following maxima in ppm.

| Grid | Incoming | Accepted |
| --- | ---: | ---: |
| 1 | 178.348718 | 153.947423 |
| 2 | 180.379720 | 157.442438 |
| 3 | 182.246467 | 161.412469 |
| 4 | 182.229146 | 158.314665 |
| Independent fifth | 181.994558 | 161.929586 |

The four grids contain 536304 sites. They give maximum absolute principal curvature 2.583191582, minimum area density 0.1204326560, material-motion witness 0.1959928335, and maximum normal-pose violation $1.78\,10^{-15}$. All 2910 retained curvature directions pass with minimum margin 0.0024080852. The independent grid contains 424440 sites and gives curvature 2.577233874. These checks and five decreases are finite observations. A complete continuous bound and further refinement of this new field are separate conclusions.

The sources are `scripts/3f95_r262_fixed_all_signed_waist_cone.py` and `scripts/3f95_r262_fixed_cone_chain_observer.py`. Read the previous ce1c physical-layer definition and its C493 native input, the exact enriched 1630 definition and 96-span direction. Pass these as `--definition`, `--inputs`, `--earlier-definition`, and `--earlier-direction`. Require the literal incoming physical and metric identities using `--expected-parent` and `--expected-metric`; use `--spans 128 --modes 16 --order 8 --radius 4`. The observer checks the complete incoming field again and takes `--sequential-scalar 1` and the same 2910-ray archive; the independent call adds `--fifth-enriched`. SHA-256 of the optimization log is `b46818478c475c96332886fa33057fcce3db023fc9979585e1672613f0672020`. The four-grid and independent logs are `d6cbf6f397eabeb1f686c58732f5dd1ce654d122af29044f58be7e6a9cdc3527` and `576b2171687109dc411c7f31685561397cb56957e01753024274bf6347774aef`.
