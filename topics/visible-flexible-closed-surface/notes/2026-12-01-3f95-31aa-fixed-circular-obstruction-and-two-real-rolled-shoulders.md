# Fitted upper and lower physical Cauchy shoulders on the actual 31aa metric

The third original position producer at 8f8b860e7158eb6816fb7bb905f89090819f41d4 reproduced the target 31aa3e97cd6b8b129b9cab21fc0488f769c3e3d1354a5693f8b7d2d036626be4, reference archive da0fbf1ccab3f39327284431b0fc2e5d4054bcff5d4f7561055502b72dbdef65. It is the same complete prescribed metric as the root's e8be physical experiment. The two ruled entry surfaces and their developed continuations in this note are different positions on that metric.

Public run 46573020716, job 142388529996, froze c69ea5fac1056b9446f0088d6a41117f75b3d90c. Its final rule check on 2026-12-01 at 04:06:06 UTC followed literal public and private pulls at 816d259b746c1fd49909a9dff6d4ad85c26bc534 and 077e2fcccc35707a3f2c3a5b73d0540c35f71668. The rule blobs remained 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18, 0fcd0958b4c11d310601a8add083087d6c038b90 and 1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a. The assigned private queue entry was present.

## The fixed rotational Cauchy data

Write v=(r−1.02)/.1 and W=1−(d√G/ds)² for true meridian arclength s. The checker used the exact identity W_v=K G_v, with its numerator factored before all interval evaluations. It covered all 2,048 rational cells in [.49,1] separately on each side. On the upper sheet it proved E>.01000114, G>1.14276229, G_v>.2138109, K<−.0003351947 and W(.49)>.00014347185, whereas W(1)<−.00005778637. On the lower sheet it proved E>.01000114, G>1.14276231, G_v>.2138109, K<−.0003352792, W(.49)>.00014344090 and W(1)<−.00005774946. No zero of W can be multiple on this interval. As a positive W tends to zero along a surface of revolution, |κ_s|=|K|√G/√W diverges. The noncharacteristic local Cauchy uniqueness proof 7255a38d forces any C² exact extension from the fixed **rotational position and first derivatives on v=.49** to coincide with this surface until W reaches zero. Therefore those particular Cauchy data have no complete C² extension through the entire indicated strip. No lower bound on an arbitrary approximate field follows from this proof.

## The actual nonaxisymmetric positions

Replace the full boundary Cauchy data with the periodic rolled r=1.02 data of R419. The shape evolution uses b=II(e_r,e_u), c=II(e_u,e_u) in an orthonormal frame, a=(K+b²)/c, and the actual side's metric, including its nonaxisymmetric fitted position contributions to the prescribed angular mean. The radial target has degrees at most 8 and 10 for E and G. Cross-checks against direct Fourier evaluation of the actual target had discrepancies at most 7.46e−13 (upper) and 2.20e−13 (lower), including its Gaussian curvature. Each position archive contains the true analytic entry jet plus a quintic Hermite radial and complete Fourier angular position correction. All reported derivatives differentiate that same field. The independent metric tests read the original position/reference tensor at the sampled material coordinates.

| Sheet | Angular modes | Archive SHA-256 | Independent operator peak | Largest sampled absolute curvature |
|---|---:|---|---:|---:|
| Upper | 36 | `8bb47c418cb8302593c137ac994f91bc30a09e34766a092d85c86028e07e2728` | 4.428650649e-6 | 0.521602049 |
| Lower | 36 | `0636172e7bc07c169714145b2255e9306205a9e4e2f947eb7fe4f754a031a3bc` | 4.428654701e-6 | 0.521602049 |
| Upper | 72 | `13b6bb9164240a7e3c1138e951a30ca07c65a7e3283664a1ab91948e9699155f` | 1.805117020e-7 | 0.521608819 |
| Lower | 72 | `937d197bad0e77268d1ee444be80f3fe449f226fabdc9175ef674e7936fc40d8` | 1.805120046e-7 | 0.521608819 |

The 36-mode check used 241 radial and 271 angular abscissae. The 72-mode check used 361 radial and 419 angular abscissae. These include both interior Gauss points of every original Hermite piece. The radial domain is [1.02,1.069] in all four cases. The largest discrepancy among all six jets at the true inlet was 8.33e−16. The four operator peaks are observations on the indicated grids. The full two-dimensional interval proof runs separately from these observations. All-angle Cauchy existence on some open rim neighborhood follows from its nonzero angular second form and the analytic target. Numerical continuation to the stated finite radius, rigorous domain-wide error on that finite field, and completion of an entire closed family are distinct claims.
