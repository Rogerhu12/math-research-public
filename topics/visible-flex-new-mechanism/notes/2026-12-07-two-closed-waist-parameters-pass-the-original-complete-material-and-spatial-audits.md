# Two actual closed-waist parameters preserve the complete hard material metric and pass independent derivative audits

The new nonlinear kernel changes two normal-angle profiles inside each former strong arc, uses two implicit scalar endpoint corrections to close the changed arc in both position coordinates, and develops the actual isometric shoulder from the changed Cauchy data. It leaves the entire true radius-300 material seat, its arclength clock, period, and positive hard caps unchanged. The six array entries are position, the two first derivatives, and the three second derivatives.

The physical adapter uses **131 central-wall levels**, not the whole hemispherical row count. The original complete field has 2,113 rows, 256 angles, and 540,930 stations including both poles. It exposes 16,566 affected stations, 50 distinct local angles, and 94 outward levels through 0.28. The other cap rows are excluded from the central-wall coordinate. No original complete carrier or prior joint step was recomputed.

## Original native run and unchanged tests

Run [47906565718](https://github.com/Rogerhu12/math-research-public/actions/runs/47906565718), job **146932521529**, completed in **9.245957994 seconds**. Trigger **0986367c3904fbd679b7bfc60d4c77bf5bc20f39** pinned audit blob **158c8005906192ddb422e6448d94ac4e4cba999e** and shoulder kernel blob **da713533eda2b8c87c499d74f9a47d155c85664f**. The native configuration SHA-256 is **0316663bd40af8cd8993a1777b2847ee43b2c263f68df8b029af883468b2f01e**.

At the independent new parameters (0.015,-0.02), the two closure corrections are approximately (-0.002042714626899689,0.0008525704898689239). The nonlinear endpoint defect was below 6.78e-21 and the implicit closure determinant was -0.010670123128780592. The sampled auxiliary curvature range was [0.9283116397864927,1.0458983998886346]. These sampled numbers are distinct from a continuous interval bound.

| Independent check | Actual value |
| --- | --- |
| Original hard position/first/second-derivative registration | 9.317073487862882e-14 |
| Zero-parameter change | Exactly zero |
| Complete hard relative Gram error after the change | 1.1324274851176597e-14 |
| Unchanged positive hard derivative data | Exactly zero |
| Full six-entry parameter difference, step 2e-5 | 2.952656447049677e-9 |
| Full six-entry parameter difference, step 6e-6 | 8.90446955844092e-9 |
| Adjoint relative error | Zero in this audit |
| Actual angular zero-boundary derivative data | Exactly zero |
| Independent spatial first-derivative error, step 3e-5 | 1.2117933371993402e-10 |
| Independent spatial second-derivative error, step 1e-4 | 3.667448952974683e-8 |

The spatial audit uses 36 actual continuous material probes, including both angular cutoff boundaries. Its second-derivative subtraction at the smaller step 3e-5 gave 2.887116907284902e-7; the two original tolerances were retained. All stated kernel gates passed.

On this independently changed original carrier, the full finite geometry test also passed: working radius 0.943, diameter epigraph 9.42, maximum absolute principal curvature 1.0535140261180478, minimum focal pencil 0.006536273370681259, minimum support 0.0794382153598513, centered point diameter 9.412928135655566, inward-ball diameter 9.412949553038185, and zero reversed faces. This is not a certificate between samples.

## Retained failures and exact provenance

The first host used an unquoted YAML command containing a colon followed by a space. GitHub rejected that workflow before creating any jobs. It did not execute a mathematical trial. The block-command repair was committed as 0ce7c4b4c182b58c5bd21b34ebe6715d084f683c.

The first actual job, run **47905766906**, job **146929736645**, restored the correct original archive but rejected the mistaken assumption that upper_wall_y covered all 1,057 hemispherical rows. It stopped after 0.273868776 seconds, before initializing the shoulder kernel. Its partial artifact **16097487532** has 409 bytes and SHA-256 **5b9d841b6030cbb92f6793ccbbdf146ca97f1ca880f1a68abd854a5ff4e35099**. The corrected adapter sets non-wall rows outside the wall chart. Neither initial failure counts as a failed Cauchy development, a failed parameter derivative, or a repeated scientific solve.

The successful archive **16097782543**, **49487491 bytes**, SHA-256 **7291d8bbf97f6a0786b9d945cbca5da81e706920c17610f476186cfc78ebec26**, retains:

- original-strong-waist-and-shoulder-material-map.npz;
- actual-two-waist-parameter-change-and-jacobian.npz;
- complete-new-two-waist-parameter-sphere-on-the-original-carrier.npz;
- summary.json and the pinned-source native receipt.

This new complete field is an audit on the original carrier. It **does not replace** the saved sixteen-step joint parent. The continuation restores only its adapter and passing receipt alongside that actual later parent.

The [registered nonanalytic shoulder theorem](../results/R940-a-single-rotational-metric-sphere-with-a-wide-moving-rigid-circular-seat-reduces-the-closed-isometry-problem-to-one-static-embedding.md) supplies the earlier existence framework. The new local support estimate and exact interval closure are separate continuous statements. A changed whole-carrier tube and the full fixed common metric remain open.
