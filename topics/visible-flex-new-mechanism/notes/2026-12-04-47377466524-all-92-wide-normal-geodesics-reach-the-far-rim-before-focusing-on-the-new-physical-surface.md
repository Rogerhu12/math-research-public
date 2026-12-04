# All 92 sampled wide normal geodesics reach the far rim before focusing on the changed physical surface

Run **47377466524**, job **145196259622**, kept the complete receiving spindle at $h=0.9968014551107535$, $H=1.45$, $S=1.14$ and cut $0.52$. Five physical steps changed the Cartesian annulus while preserving both donor strips. On two independent sets, 58 of 58 and 92 of 92 normal geodesics reached the far rim before a detected focal point. The parent had 10 focal events on its 84-ray layout. The continued Jacobi field still varies strongly with angle at equal arclength, the receiving angles are imperfect, and both signs of the required normal balls have sampled penetrations.

## Independent reads of the same final world

| Measured quantity | First layout | Second layout |
| --- | ---: | ---: |
| Normal rays reaching the far rim | 58 / 58 | 92 / 92 |
| Detected focal points, returns to the first rim, unfinished rays | 0, 0, 0 | 0, 0, 0 |
| Minimum signed Jacobi field along the height march | 0.07274231 | 0.05954670 |
| Largest arrival azimuth defect on the arclength integration, radians | 0.17477377 | 0.17508769 |
| Largest absolute tangential component on arrival | 0.14725186 | 0.15230097 |
| Range of arrival arclengths | 1.36667080–1.39776167 | 1.36668159–1.39768976 |
| Range of Jacobi widths at arclength 1.24 | 0.29781984–1.06196222 | 0.29019294–1.07348318 |
| Largest spread in fixed-end graph path lengths at equal shift | 0.08137811 | 0.08078833 |
| Maximum absolute physical principal curvature | 3.54277708 | 3.65710188 |
| Maximum norm from the origin | 1.53934710 | 1.53943335 |
| Minimum physical area density | 0.83959799 | 0.83951601 |
| Local-ring RMS Gram diagnostic in the inherited material chart | 0.70682724 | 0.93419558 |
| Latitude phase diagnostic in that chart | 2.04667457 | 3.00025721 |

On the finer arclength read at $s=1.30059524$, $J$ ranged from 0.20121022 to 1.04574427, with relative squared spread 0.92860110. The fine shooting-table six-field comparison against direct evaluation was bounded on its test points by 0.00016534. The nonfocal observation applies to these numerical integrations. A whole-angle certified lower bound and a common rotational metric remain open. Fixed-end curve minimization used 36 iterations and did not converge on either layout. Its lengths give feasible paths. The 108-shift chord-chain scan gave a worst discrepancy of **−0.04147162** at shift 92 (1.60953267 against 1.54411116). Other paths remain untested.

The first physical curvature peak lies at $(x,\phi)=(0.13793103,3.26483579)$, while the second lies near the lower rim at $(0.03508772,5.91289373)$. The two measured mirror lengths were 1.4033793276716229 and 1.4033793276716213. The six endpoint fields on both material grids agreed with their registered donors within $1.6\times10^{-13}$. The inward and outward penetrations were 0.00119568 and 0.000045606 at radius 0.30049. They were 0.00020459 and 0.000024386 at the necessary radius 0.29 from the pole separation. The parent had an inward penetration of 0.00065531 and an outward value at roundoff at this radius. The new branch improves the inward relation and incurs a measured outward penetration. Actual diameter could require a larger radius.

## Differentiating the physical fan

At each shooting station the calculation differentiated the Cartesian traces, unit normal, metric, Christoffel symbols and Gaussian curvature, including displacement of the ray in angle. It transported the physical arclength and the scalar Jacobi equation with the ray, then evaluated the differential of $J$ at a fixed common arclength. The random centered difference check used step $1.1\times10^{-5}$. The largest error was $2.25\times10^{-8}$ against a largest measured directional derivative 3.79309. The six Cartesian source arrays from run 47374422720 replayed with differences 0, 0, 0, 0, 0, 0.

The 78 physical columns comprised 42 original mirror-root and radial variables and 36 new interior modes. The latter have zero value and first angular derivative on the two mirrors. Each of five linear programs imposed 864 signed fan rows, 500 curvature rows, 160 ordered-contact rows, 52 chord-chain rows, 96 origin-radius rows and 3,456 sampled Cartesian trust inequalities. Post-solve whole-work-grid six-field scales were 0.465645, 0.540675, 0.596604, 0.739226 and 0.799253. Of twenty attempted amplitudes, two stopped at the realized six-field guard and eighteen received work and held evaluations. All five directions accepted an amplitude, respectively 1, 1, 1, 0.42 and 0.42. The former fifteen-column difference optimizations were not repeated.

## Receipt

Workflow commit `2b6f03fe44f503d4eedb82897414e830c492088a`. Scientific blobs `3612c1839fbd4cb75d883e3064b3ac4653c1243f`, `16dd7db9ac232766f39db152349b8d31e02b29e6` and `0dddaee1037a841a333e0fa630dca9e162b8b6a5`. Configuration blob `769d5f6da034ca7a8b054e603718c7af0a36e83b`, SHA-256 `95705e47c5fb9b19ee9d2da61a1b852535a90f47859b6de78ba0c6ef0d415842`. Parent artifact 15860383094, 4,635,519 bytes, SHA-256 `3e4256a5760578a174c4984521aafac49edbe7448edacec3726ce4076eb96dda`. New artifact 15861103402, 6657251 bytes, SHA-256 `e2396d1af78f21413f12b6dea41b06063a606ff8d4a604bd72353a5b83fe6c7e`. Summary 64432 bytes, SHA-256 `c4e6a81174c14ae26fb5662265a53db2df32ed1b08115f656e87076e459e5782`. Inner science 164639467175 ns. Outer execution 165554202593 ns.

| Archived member | Bytes | SHA-256 |
| --- | ---: | --- |
| `wide-real-fan-variation-and-geometry-step-0.npz` | 195296 | `865c87b9108c59966c8d4fe6cc806fbafc5c2cc86edf77bb93014520eece93fb` |
| `wide-new-physical-jacobi-controls-0.npz` | 967 | `3e6b92be49186e0dec031724ea77009032bbe58975a8bb653c1981245b4ad0dc` |
| `wide-real-fan-variation-and-geometry-step-1.npz` | 195562 | `1ef5b2144d5581d0aae1ec316be71183a24eb342ae76406a3521332b5502e40c` |
| `wide-new-physical-jacobi-controls-1.npz` | 1020 | `654162e3f7f888f7e4cba3ffee024bbc4fe0c529ccd072a5e5c7b99a2938f7fc` |
| `wide-real-fan-variation-and-geometry-step-2.npz` | 195409 | `bc52ef3151d6df35dd9238326ebc4ea7881f6630b6b0847dfacf04aa475b4bee` |
| `wide-new-physical-jacobi-controls-2.npz` | 1024 | `bdc0833d16073b2dafe3ef9dada71f696b4c7b68d9c22677cbee6bf60c75aea9` |
| `wide-real-fan-variation-and-geometry-step-3.npz` | 195660 | `bf2513a99707420cb0e0b730fff60227c95804b061c929dc06727600bc5de85c` |
| `wide-new-physical-jacobi-controls-3.npz` | 1039 | `148ea56f14a86fd5bcf4f931ad6447b4bbc4974d8b6d33d884eeb6bdb96764fc` |
| `wide-real-fan-variation-and-geometry-step-4.npz` | 195645 | `0382932a92c356d83b5bcebf626573ce995d5ef1567feb490cd37071c19647af` |
| `wide-new-physical-jacobi-controls-4.npz` | 1038 | `d7259d991f1f92918d4568091b4df87fd87ffd4ca46cea0150d2a7fa6f76bb87` |
| `wide-linearized-fan-physical-0.npz` | 1209988 | `3d00edda1a5a1532a27fc971f64ce41f19675c6169e6b31bff0d279180540847` |
| `wide-linearized-fan-physical-1.npz` | 2034428 | `041eb031a58168c195fc356d2617c2f9750aa632f54d87ebe14efb2bb001f093` |
| `wide-linearized-fan-material-0.npz` | 169479 | `85bdd70efc034a88f852cb2ac7aa9081f9ec1c450548bb9bd836a0b52ced467a` |
| `wide-linearized-fan-material-1.npz` | 371716 | `145fd8873895da6255ddd5d88ccf1bb67112f432878d9f9be2c1b910ef35b37d` |
| `wide-deformed-physical-rays-and-paths-0.npz` | 533183 | `861f59e5e031acc347cc299fb73bf043a21058baf413d12eba7b06f2fddb43f3` |
| `wide-deformed-physical-rays-and-paths-1.npz` | 1515925 | `a50c2850ae55bc2e9fb9d368a6b493bf3653f86591cef0e37a23c97ea754c97c` |
