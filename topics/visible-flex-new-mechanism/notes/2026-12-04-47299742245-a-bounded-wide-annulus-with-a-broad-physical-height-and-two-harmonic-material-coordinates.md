# A bounded wide annulus with a broad physical height and two harmonic material coordinates

The accepted Cartesian annulus has maximum absolute principal curvature 6.041478 over six measured grids. On the independent full angular grid its registered relative metric error is 0.502769, its ordered phase excess is 1.217147, and its two directed tangent balls penetrate by 0.023452 / 0.011892. A directed test on all 76 by 320 material cells certifies this finite physical annulus is embedded and contained in the original ball. The physical curvature and tangent balls still fail the required reach budget. The earlier small-penetration ambient position remains available as a separate shape.

## Starting position and height

The source loads the certified Cartesian position `46f2374f037437f38712b6da92c8f7136c4bf275881b058ee30e025d043cd31a`, the complete Green position `f5ea5537a27f6f4f04ef9cc9ddd19d12866cbb44ae9acd1e1e15f9d377e00908`, the original finite rim triples `a01768ffbbd5f55f910788fc5ebc0cf820b7c883942055a3c2a7c5a73e0814ca`, and the complete fixed metric `a6fae966e9e45c866a9935dab5b1bc10fe383365ce5a3557b0f27f4f8d1898a9`. It retains the five previously accepted spatial corrections. Removing the earlier uniform interior height change of 0.004 changes the primary height, its physical first derivative and its physical second derivative by up to 0.004000 / 0.137108 / 18.640270 at the radial knots. This identifies a narrow second-derivative layer introduced by that seed.

With horizontal position fixed, the flow-area numerator is affine in a new height and its first derivatives. The origin ball gives an upper bound on height. A 33-variable linear program imposed 119,625 sampled position, flow and derivative inequalities and returned scaled derivative epigraph 0.473918. The four actual height amplitudes and both material maps were measured against the same target. Each certified graph and ball budget at this stage refers to the whole finite annulus. The five columns after amplitude below give relative metric error, curvature multiplied by the design ball radius, ordered phase excess, and the two penetrations divided by 0.04.

| Height amplitude | Metric | Scaled curvature | Phase | Negative ball | Positive ball |
|---:|---:|---:|---:|---:|---:|
| 0.900000 | 0.586385 | 3.252768 | 2.455015 | 1.676961 | 0.868137 |
| 1.000000 | 0.578817 | 3.258287 | 2.399076 | 1.678711 | 0.905800 |
| 1.180000 | 0.578878 | 3.268219 | 2.301782 | 1.681409 | 0.982023 |
| 1.400000 | 0.589064 | 3.280353 | 2.190930 | 1.683940 | 1.076627 |

The selection retained amplitude 0.9. The design ball radius equals one fifth of the original enclosing radius.

## Two material coordinates and the actual spatial changes

The two finite Ritz assemblies used three radial quadrature points per span with 48 angles, then five with 72 angles. Each assembly solved a radial and an angular system of rank 55. The maximum coefficient difference was 3.855815e-6. The finer assembly changed the combined linearized Dirichlet energy from 12.181858 to 11.924364. Radial proposals linearize the conformal target coordinate. The following integrals use its actual nonlinear value; all metrics use the true inverse material coordinates. Finite Ritz energies are numerical trial values.

| Fraction of the common label scale 0.558626 | Actual radial energy | Actual angular energy | Relative metric | Ordered phase excess |
|---:|---:|---:|---:|---:|
| 0.250000 | 6.638171 | 5.476825 | 0.558693 | 2.124624 |
| 0.550000 | 6.586580 | 5.461507 | 0.522252 | 1.771782 |
| 1.000000 | 6.530126 | 5.444728 | 0.786221 | 2.056287 |

Amplitude 0.55 was selected. Four fresh 209-column Cartesian least-squares directions then used the registered relative-metric rows and physical curvature and contacts on both coordinate grids. The actual nonlinear selection used the same five scales as in the height table.

| Stage | Fraction | Metric | Scaled curvature | Phase | Negative ball | Positive ball | Accepted |
|---:|---:|---:|---:|---:|---:|---:|:---|
| 1 | 1 | 0.549383 | 2.578431 | 1.887821 | 1.143814 | 0.590263 | yes |
| 1 | 0.55 | 0.492137 | 2.866437 | 1.481342 | 1.384552 | 0.718977 |  |
| 1 | 0.25 | 0.507656 | 3.072828 | 1.631164 | 1.545571 | 0.804683 |  |
| 2 | 1 | 0.502694 | 2.269810 | 1.527238 | 0.899574 | 0.460152 | yes |
| 2 | 0.55 | 0.485767 | 2.402546 | 1.675707 | 1.009175 | 0.518669 |  |
| 2 | 0.25 | 0.520921 | 2.496548 | 1.786757 | 1.082520 | 0.557711 |  |
| 3 | 1 | 0.440339 | 2.020921 | 1.322767 | 0.716041 | 0.366231 | yes |
| 3 | 0.55 | 0.457392 | 2.130854 | 1.380283 | 0.800065 | 0.408434 |  |
| 3 | 0.25 | 0.482014 | 2.206013 | 1.447866 | 0.854778 | 0.436626 |  |
| 4 | 1 | 0.575412 | 1.730152 | 1.522691 | 0.506802 | 0.242834 |  |
| 4 | 0.55 | 0.488655 | 1.849901 | 1.217471 | 0.588443 | 0.297821 | yes |
| 4 | 0.25 | 0.436018 | 1.939541 | 1.210332 | 0.658161 | 0.335063 |  |

## Three complete final comparisons

The first two layouts include the reflection axes and cover one quadrant. The third samples the entire angular circle at separate radial and angular offsets. The physical and registered rows evaluate the same Cartesian field at different physical points corresponding to their labels. The reported penetration is in physical length units.

| Grid and labels | Relative metric | Maximum curvature | Phase excess | Negative ball | Positive ball | Negative hard-source ball | Positive hard-source ball |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 physical | 0.578800 | 6.035403 | 1.405876 | 0.023070 | 0.011705 | 0.008577 | 0.000000 |
| 0 registered | 0.479076 | 6.041478 | 1.215776 | 0.023031 | 0.011870 | 0.008561 | 0.000000 |
| 1 physical | 0.586136 | 5.604206 | 1.406532 | 0.023474 | 0.011905 | 0.008555 | 0.000042 |
| 1 registered | 0.488655 | 5.629037 | 1.217471 | 0.023538 | 0.011913 | 0.008591 | 0.000042 |
| 2 physical | 0.588226 | 5.784360 | 1.408271 | 0.023534 | 0.011928 | 0.008584 | 0.000066 |
| 2 registered | 0.502769 | 5.803981 | 1.217147 | 0.023452 | 0.011892 | 0.008499 | 0.000066 |

For the accepted full physical field the azimuth numerator is at least 0.15238744 and the signed flow-area numerator at least 0.15236412. Height is at least 0.27340335 and the enclosing radius is at most 1.53006211. The initial winding test has margin above 0.55550. The exact rational bound on the normalized derivative of the two label changes gives a Frobenius norm below 0.485. Their actual maximum inverse residual over all three grids was 8.881784e-16. The fixed boundary jets belong to the finite archived rim fields. Continuous matching to the analytic donor geometry, the full ordered normal-ball estimates, and the target metric accuracy remain open.

## Official record

Public run [47299742245](https://github.com/Rogerhu12/math-research-public/actions/runs/47299742245), job 144928009419, completed successfully on workflow revision `47506cae21af3b36e2f231f2ab99470b2f8c74d8`. The outer timer was 149310957889 ns and included the scientific timer of 148703217272 ns. The new work comprises one height LP and four amplitudes, two independent two-channel Ritz assemblies and three label amplitudes, and four spatial directions with twelve nonlinear trials. Earlier Green integrations, spatial directions, and trial amplitudes were recovered from their immutable members.

| Object | Bytes | SHA-256 |
|---|---:|---|
| Public artifact 15824182593 | 7297380 | `091437efd0d28df045e4b7f5a16b2e9f1a138971bdecfc95beb0c002f69161e0` |
| Summary | 29552 | `0046f8e3ca249e4f9d54931b28e8c031d36e88285db8a1350e5e9c958353a833` |
| complete-wide-height-and-two-harmonic-labels.npz | 3015072 | `e1e3e759f28b4f496f8db55aa399c29299cd8fe96f9b9cedd8f10e123e4ac50e` |
| physical-and-registered-wide-conditions-0.npz | 597843 | `bc78b8e928fab02b25f9248e769dd45b24c276addd59606fc9eed772a9342500` |
| physical-and-registered-wide-conditions-1.npz | 1123485 | `092312211ee238bc07176e09bc84e031360654a4bacf14fbc9d95fb79243cea8` |
| physical-and-registered-wide-conditions-2.npz | 2627619 | `ec0dd0fb232dcacac01e18b28edad4e97ea1a22516097f930b954f96dee908f0` |

The three source blobs are `b4b2a2f1cd7c72bcc26e4ec7d8ff005ee520e39e`, `4a578e5f8545dc5737a527b9cfb7fb330e3285c4`, and `8d996b584a0bd75527e9c29f4cd8ae22bbe6eb33`. The configuration blob is `eaf1c6aa54075ae958b9d6a6a379ca488de2c4b1`, its SHA-256 is `0491666fdf78e14dde129de60336a9c46b47d609c9400aa9f3013f4c41a51c17`, and the workflow blob is `265df902acd9ae060ea06d7a0f3666fefec7012a`.
