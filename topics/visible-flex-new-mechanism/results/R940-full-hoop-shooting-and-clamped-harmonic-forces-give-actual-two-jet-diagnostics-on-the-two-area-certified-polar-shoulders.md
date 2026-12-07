# A full-periodic shooting trial and a hard-clamped physical body-force shoulder on two compact metrics

Both inputs are the area-certified radial metrics of the large Enneper disk and the radius-.25 lower polar disk, with intrinsic lengths 6.2 and 6.45. These traces are retained as diagnostics for this specific pair, including its later independent hard-piece obstruction. No accepted embedding was produced.

The first solver used the mean curvature and all its periodic Hopf transports. Eight-node Gauss integration on each exact scalar piece replaced the coarse endpoint quadrature. Its full rotation/exponential Jacobian transported each directional sensitivity through the actual spatial frames. The loss included the whole terminal circle and its spatial frame at 24 angles and the transported hoop tangent at eight interior circles. Directional finite differences gave relative errors below \(2.57\,10^{-9}\). The two work-grid linear endpoint residuals stayed below \(1.23\,10^{-15}\). On the 280-by-80 independent grid the Gauss residual peaks were 2.89227 and 3.55923. The actual spatial endpoint position errors were .666454 and .635938. Maximum Gram errors were 108.20 and 436.65. Both curvature and opposed-ball checks failed. Run 47743934255, job 146381305156, artifact 16027456223, 3,045,630 bytes, SHA-256 897cf4b5f4d1b99c6d3327593280687fd3b6e9be837f77d8c097bed4af3ed00a.

A second solver directly clamped both spatial two-jets. Write \(dv=ds/P,\ T=v(L)\). For one real or complex coordinate mode \(n\), let \(h_0,h_1\) solve \(h''-n^2h=0\) on \([0,T]\) with unit Dirichlet traces at the respective ends and zero traces at the opposite ends. Prescribe \(y\) and \(y'_v\) on both ends. The field \(f=(y''_v-n^2y)/P^2\) then has two moments \(\int P^2 h_j f\,dv=[h_jy'_v-h'_jy]_0^T\). With \(\eta=16(s/L)^2(1-s/L)^2\), the least weighted force with these moments is \(f=\eta\sum_j\lambda_j h_j\). Its coefficients solve the positive definite two-by-two moment Gram matrix. Dirichlet Green reconstruction gives the whole actual spatial surface. At its endpoints \(f=0\), matching both the minimal donor and the planar disk. Together with the true \(P,P'\) endpoint jets, this recovers the full radial second derivative. The original angular boundary functions and their radial derivatives give the angular and mixed components.

The construction matches both full six-traces, with a maximum measured discrepancy \(3.13\,10^{-14}\). The following values come from independent 96-by-96 world layouts; no spatial congruence, offset or fitted registration was applied.

| Quantity | Length 6.2 | Length 6.45 |
|---|---:|---:|
| Total actual sampled area, with exact donor and plane contributions | 90.90015 | 97.05170 |
| Diameter lower bound from actual world points | 5.47158 | 5.51982 |
| Full peak Gram error | 3.78983 | 3.82299 |
| Positive/negative largest absolute principal curvature | 2503.28 | 2918.49 |
| Minimum distance found between material radii separated by more than \(\pi r\), \(r=.49\) | .01068 | .01311 |
| Smaller of the two mirror-meridian true lengths | 4.00211 | 4.50603 |
| Larger of the two mirror-meridian true lengths | 7.16651 | 7.51015 |

The diameter must not exceed 5 for a surface containing the central Enneper curvature and satisfying reach \(\ge D_0/10\). These two clamped shapes already fail that test, independently of the substantial two-sided ball defects and the target metric errors. The force is a coordinate forcing term on a prescribed metric. It agrees with twice the extrinsic mean-curvature vector only when the actual metric agrees with that prescribed metric.

The complete four true six-jet fields, mode coefficients, focal data and quadrature outputs are in run 47744687995, job 146383671936, artifact 16027326652, 2,943,474 bytes, SHA-256 df2191ac162b01255692d010e3aacd495f41f2cdac8830354d9449393c2c6517. The fine fields have SHA-256 da121ef1f2408e7ddd2c0a353e2a2ff1f0a909b4285f8f90c7a8cc0123febd55 and f00bcf927ae05cc87e9279578530a99a3492e6c4950db80f978b20a8de0399ff. Source ba334b6d9eb032eeac6d858e71758357ab692ff1, config e40445c5f473f6e1a9454784a9cd676f365bba5b.
