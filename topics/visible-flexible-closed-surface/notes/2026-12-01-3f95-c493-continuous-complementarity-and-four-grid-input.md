# C493: continuous two-sign compatibility, six true steps, and a larger material grid

This is a discovery of the initial position. It is not a fixed-metric refinement or a whole-surface certificate. The physical input is the original six-chart c493 field, the same four stationary Holder marks, the original material labels and the entire time interval. The unchanged 53d form supplies numerical units. The input identity is `7f69704561851aedb133dbf4bdbd13be9dbdd7d0aa15d5260f16f4fb72e2d733`.

## A continuous objective in both actual surfaces

Let S_h denote the actual shape operator with the fixed chart orientation. At each material point put

\[
 a_\sigma=[\lambda_{\min}(\sigma S_0)]_+,\qquad
 b_{\sigma,h}=[-\lambda_{\min}(\sigma S_h)]_+,\qquad
 P=N^{-1}\sum_{x,h,\sigma\in\{-1,1\}}a_\sigma^2b_{\sigma,h}^2.
\]

The sum includes both signs and every point of the chosen grids. It uses no cutoff for the initial Gaussian curvature and no fixed-reference branch mask. The eigenvalues and the positive part are continuous, so P is continuous on immersed positions. Where the contributing eigenvalues are simple its derivative is

\[
 dP=N^{-1}\sum(2a_\sigma b_{\sigma,h}^2\,d\lambda_{\sigma,0}
 -2a_\sigma^2 b_{\sigma,h}\,d\lambda_{\sigma,h}).
\]

The implementation differentiates the true normal and the first and second fundamental forms, then applies the complete coefficient adjoint at both phases. For a normalized principal material direction q, the covector is the differential of the generalized Rayleigh quotient: d(lambda)=sigma q^T d(II) q-lambda q^T d(I) q. It does not freeze the initial position. Repeated active eigenvalues are counted separately; the numerical derivative fixture refuses such a point instead of treating an averaged projector as a unique derivative.

At an initially definite point, P=0 requires the subsequent signed shape operator to be positive semidefinite. This includes excluding a subsequent saddle direction of the wrong sign. At an initially saddle or parabolic point the corresponding initial positive parts vanish. This is a necessary compatibility condition for an exact regular isometric path at initially elliptic points; it does not suffice for such a path and does not bound its metric error. In particular, reducing P is not convergence to an isometric family.

The true absolute-curvature, paired-metric, normal-pose, material and persisted initial-principal-ray guards remain hard on every selected grid. The old discontinuous branch-maximum guides are replaced by the displayed P objective; their maximum is still reported, but need not decrease in this discovery. This permits a new initial surface without silently changing a fixed target in a refinement claim.

## Complete actual derivative fixture

On the literal nonzero 571da9 field, the original three grid coordinate SHA is `62148e771c57097d0258fc8c65af16b24a8cc1452c200215bbb66fa4d587194c`. The grids contain 30,504 + 87,780 + 162,640 = 280,924 material-time points. There are 17,018 positive product terms and zero active repeated eigenvalues. The actual P is 1.6362973310931483e-6 and the largest unsquared product is .03601271970455293.

For the seeded complete coefficient direction the analytic derivative is 4.046344215420322e-9, with initial-surface contribution 2.778465072952366e-9 and later-phase contribution 1.267879142467952e-9. Centered differences at steps 1e-3, 2e-4 and 4e-5 differ by 9.435980119637408e-20, 2.2327755402398855e-19 and 2.4237004061457e-18 respectively. These are floating-point numerical checks, not directed error enclosures. Probe log SHA: `267dd4a0a93f4a4d83644fe27e07ec1382ff254abb925dd486d873c313f005b0`.

## Six actual 756-coefficient steps

The spatial/time space is 12 radial spans, angular orders through 3 and time degree 2. All original three grids are retained, with the hard paired-metric threshold .0002. The 137 initial saved principal rays are reconstructed; each accepted step preserves the accumulated material directions and their actual floors. All six parent + alpha*direction identities have been rechecked bit for bit against their saved coefficient archives.

| Step | Actual coefficient SHA prefix | alpha | P | Old mask squared-debt mean | Largest paired error, ppm |
|---:|---|---:|---:|---:|---:|
| 1 | `341f50b559d55dfe` | 0.5 | 1.4384450622e-06 | 0.00560224510601 | 178.593140214 |
| 2 | `5441e125e791ee71` | 0.5 | 1.22555256363e-06 | 0.00535133316372 | 188.852906111 |
| 3 | `39a2081cbe3acfaf` | 0.25 | 1.17307690807e-06 | 0.00528278967565 | 193.805295088 |
| 4 | `e8de0ca39cced02e` | 0.125 | 1.14958774023e-06 | 0.00524195385272 | 196.449022761 |
| 5 | `bfedf38a8f2eb4ac` | 0.125 | 1.13074998788e-06 | 0.00520371098302 | 197.470321972 |
| 6 | `524955246f5b43c2` | 0.0625 | 1.12182932583e-06 | 0.00519333880003 | 198.427787794 |

The sixth field is `524955246f5b43c2382227b17442a37adf151e41b1cbcba8fa7857e52bd434c2`, archive `a0a1c31f072f38da8cb4fca76f1f0c031a58993ac8e24c64010f392e5c084796`. Its old branch maximum is .7296373689129243, its largest sampled absolute curvature is 2.5776416490639074, its all-O(3) numerical material lower is .19600153063052805, and its largest sampled normal-pose debt is 1.3322676295501878e-15. The retained count reaches 981 and the last accepted minimum margin is .003392408978356589. Its three paired peaks are 170.028906010938, 198.427787793619 and 190.880713293998 ppm. Full production log SHA: `d262098441cbb0862459e9523cb3b970d8a415261da5296850e5837166ea1db5`.

## The independent grid exposed a real budget violation

An independent fourth grid contains 255,380 points. On the actual sixth field its paired error is 209.881294336098 ppm at chart 0, x=.6307083333333333, u=2.829805611254953, h=.80333142146169. Its P is 1.4238344305006073e-6. Thus the three-grid acceptance did not establish a 200 ppm bound on this fourth grid, much less a continuous bound.

The larger-grid input is a separately computed Cartesian position. On all four grids, including all 981 saved principal rays, the actual combination

\[
 c_{\mathrm{new}}=c_{571}+\tfrac34(c_{5249}-c_{571})
\]

passes the physical and paired-metric guards. The multiplication and addition are the saved binary64 operations; the output is separately hashed. Its field is `1d8cf0c880b57aec2a00f50b5690d6ad0b587399c104b58a4fe38e5ed191cd8d`, archive `e4d93253672c9d23e692d12e01eacc9e33b0c76f0e785b5755b6759b352902c3`. Its four paired peaks are 150.085932819148, 177.622149553963, 166.784402327448 and 181.597711950328 ppm. Its P over the same four grids decreases from the original 571 value 1.7646489353504634e-6 to 1.3626234146159955e-6. Its old branch maximum is .7316860436160076, absolute curvature 2.5755228735120057, material lower .19600064833931885, normal-pose debt 1.7763568394002505e-15, and retained-ray minimum .007111618616857372.

The four-grid coordinate SHA is `83effa12e7c6d80fbc951b53d2104686b451a36b7b08e2bca06fdd3e5a609db4`, with 536,304 points. This new position and its full saved direction/ray set are the continuation input. The numerical family is still not fixed-metric convergence, a continuous geometric certificate or a completed example.

## Exact sources and replay

The six-step product/adjoint, discovery adapter and entry sources have SHA-256 respectively `aabe701ed6e98d674e6dfc5dacbae897e295d3452cbeb3b1e97810d51f64b859`, `514b3467bf3caad7e060013e0c9265486ce63434af620ab5f444d3257240ab25`, and `ab1a2b83fc8992b255d8297b588d59dcb67d05cf5cb903e562825f943f37dc11`. Their exact copies are in the position checkpoint. The current entry additionally routes the four-grid bridge; its unrequested branch does not change the six-step equations.

Use `scripts/3f95_root_c493_complementarity.py` with the original corotating solver arguments, the literal c493 family factory, `--positive-branch-mean`, `--near-metric-discovery .0002`, `--discover-common-metric --discover-own-coorientation --release-initial-curvature --normal-pose --feasibility-restoration`, and `--spans 12 --modes 3 --time-degree 2 --radial 7 --angles 67 --phases 3`. The derivative-only run adds `--positive-branch-probe`. The six-step run starts from the saved 571 field and uses `--previous-retained-field` pointing to its original zero correction.

For the bridge, give the sixth field as `--warm`, the original 571 field as `--continuous-grid-bridge-start`, and the saved fifth field, last direction and .0625 as `--retained-step`. The new observer parameters are `--exchange-radial 24 --exchange-angles 98 --exchange-phases 9`. The original physical inputs are the c493 direct128 and 53d waist-design archives. Arrays, directions and full logs are delivered separately, not committed to Git.

Checkpoint ZIP SHA: `609cf650422420efba50b300c992c2396a00df8bea4b7db57a1cd848f25f8575`; bytes: 549756. It contains the original inputs, seven actual low-order fields, every saved direction, the separate four-grid field/direction, exact solver source snapshots, logs and a full SHA manifest. The manifest confirms each accepted binary64 step and the selected bridge identity. This checkpoint closes reproducibility of these numerical results; the topic's complete fixed-metric and stronger geometry goals remain open.
