# Four physical quarter-length registrations of the fixed .55 spindle bridge

**Actual computation, 4 December 2026.** All four new latitude-length solves completed. The selected closed position kept the two original material interfaces to within $5.53\,10^{-12}$ in the six reported position derivatives. Its independent samples had circumferential Gram errors below $4.81\,10^{-4}$. The radial Gram errors exceeded $8.23$, and both signed rolling tests failed. The fixed-metric, thickness and closed-sphere goals remain open.

## Object and work

The two mirror meridians, their poses and the rational radius came from the 7,646-byte field with SHA-256 `24607d2200f6386c25d674f78b8e094855a61c868b891e9fee205f6d5a3eb45c`. Their four end displacements had previously closed to $6.67\,10^{-15}$. The original hard rims came from the paid 32,768-angle shoulder and the physical spindle of radius $.55$. The earlier 408-cell certificate supplies the quarter-chord clearance $.05314809428502441$ on this reference.

Each trial constructed a bounded family of quarter curves joining the frozen mirror positions. It interpolated the circumference with one scalar convex length root at each sampled radial station, followed by a monotone angular inverse. The length functional used a fixed 256-panel trapezoid rule. The speed spline had the same integral. Derivatives of the inverse, the physical Gram matrix and the second fundamental form were all read on the same finite position. After reflection, a compact correction restored the difference between each projected end ring and the original finite ring in its original labels.

The workflow evaluated four new shape choices on 171 radial stations and 56 angles, selected one and evaluated that definition on two independent grids. It repeated zero optimization steps, shoulder solves, cap solves and directed quarter-chord tests.

| Mirror width | Vertical amplitude parameter | Maximum fixed Gram error | Maximum sampled absolute principal curvature |
|---:|---:|---:|---:|
| .145 | .040 | 8.207669 | 154.6012 |
| .078 | .080 | 23.877049 | 1567.297 |
| .037 | −.055 | 6.012827 | 650.0376 |
| .015 | .100 | 33.378116 | 35871.71 |

The selection combined fixed Gram error, excess of curvature times the observed diameter and deficits in both signed ball margins. It selected $(.145,.04)$ and retained the same angle spline and material reference on both independent grids.

## Independent reads

The three Gram columns below give the maximum absolute radial, mixed and angular errors in the fixed metric's orthonormal material directions. Their maxima may occur at different labels.

| Radial stations × angles | Radial | Mixed | Angular | Full spectral error | $\max|\kappa|$ | Curvature × observed diameter | Bridge radius from origin |
|---|---:|---:|---:|---:|---:|---:|---:|
| 187 × 108 | 8.232658 | .509039 | .000480517 | 8.249327 | 66.50643 | 160.4227 | 1.150979 |
| 197 × 136 | 8.285089 | .473148 | .000440978 | 8.307956 | 168.2305 | 405.7951 | 1.150717 |

Both radial and full Gram peaks occurred inside the $.046$ shoulder-side transition. The corresponding $(s,u)$ were $(.02396860219,2.61422799449)$ and $(.02660771739,3.62587392113)$. The bridge-and-donor point cloud reached radius $1.206043$ or less on both reads; the analytically retained poles lie at radius $1.206068864$. Its two prescribed poles give diameter at least $2.41213772747$ to the precision of this report. The signed ball margins at radius $.25$ were $(-.2480522,-.2474664)$ and $(-.2379458,-.2481574)$. Each negative value had an explicit ordered pair with nonzero chord close to $.25$.

On the finer independent read the center-to-target length margin ranged from $.0389316$ to $.122903$, the length-root derivative from $.149129$ to $.256661$, and the root amplitude from $.665792$ to $1.154485$. The smallest recorded speed-spline coefficient was $.344496$. The normalized cumulative inverse error was at most $7.78\,10^{-15}$ on either read. The discrepancy between the actual physical speed and its spline was $.000240288$ and $.000220514$, respectively. Thus the finite position has a directly measurable remaining circumferential error after the numerical length equation has closed. The source's archived `maximum_register_velocity_variation` is the maximum of the per-ring minimum registration velocities.

The six end errors on the 197 × 136 grid, in the order $(X,X_s,X_u,X_{ss},X_{su},X_{uu})$, had maxima $5.522\,10^{-12}$ on the shoulder and $7.511\,10^{-15}$ on the spindle. The largest stored nine-jet change made by the preliminary reflection projection was $4.594\,10^{-9}$ before restoring the original end. The 192-mode Fejér smoothing used in the interior differed by $3.6585114$ from the specified mirror transverse jet at the shared radial samples, whose largest source norm was $6.8686592$. The sampled end errors establish agreement with the saved finite donor definitions. The exact shoulder, continuous speed, mirror two-jet, global injectivity and signed reach need their own corresponding estimates for a certified realization.

## Reproducibility

The official run was [47239611137](https://github.com/Rogerhu12/math-research-public/actions/runs/47239611137), job 144727508705, on trigger `e27e3df5a617b343eb02c0280eb02fa9a7e9beaf`. The receipt duration was 221,536,869,347 ns, including the inner duration of 220,782,016,488 ns; they are not additive. The configuration SHA-256 was `c50252c7a961676acbebc7eda3cae0db3bab8b2ee274dff0dc46cfbae2c21211`. Artifact 15790697028 was 4,679,457 bytes, ZIP SHA-256 `2dc60c38370fe48cdb44519e302b51d130fdd83b069c5eb78f8c4bbd39670fd0`.

| Member | Bytes | SHA-256 |
|---|---:|---|
| `summary.json` | 15,938 | `9b491b14e3f50e81b626453d3b8adcd1e07e168487eae9e396276426d6d07dab` |
| `registered-full-quarter-frozen-bridge-0.npz` | 2,116,097 | `f402b0600eaa3b3cbfc268b39377d35aaf3c72c102811334cedb987aca33101c` |
| `registered-full-quarter-frozen-bridge-1.npz` | 2,870,172 | `d012b450c4302b65d726cefbde008f9ccb811ca4a1eed17677ea6a80edaece0a` |

The three new source blobs are `12ff2523f60f933586508c1a46921b457a6815aa`, `380c72dcc5f3b88dff954b97a6f7f27b81a3cc78`, and `5fb1bfa3c2fba69231dd30544a1593bfdcbf7f7d`; configuration blob `4c3878a9c4d3fdba4a328f32c708738df1fc7f67` pins every dependency and parent artifact, and workflow blob `7bbe56d2d9746a3905896c95315472b06970b831` verifies them before execution.
