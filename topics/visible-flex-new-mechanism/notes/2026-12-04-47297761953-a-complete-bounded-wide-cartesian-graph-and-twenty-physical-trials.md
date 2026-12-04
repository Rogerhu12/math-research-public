# A complete embedded wide Cartesian annulus with a verified bound on its spatial radius

[Run 47297761953](https://github.com/Rogerhu12/math-research-public/actions/runs/47297761953), job 144921426830, returned a single Cartesian annulus whose angular graph and enclosing ball are certified on its entire parameter domain. It uses the fixed wide reference `a6fae966e9e45c866a9935dab5b1bc10fe383365ce5a3557b0f27f4f8d1898a9`. The position is `complete-canonical-wide-cartesian-annulus.npz`, 1508683 bytes, SHA-256 `46f2374f037437f38712b6da92c8f7136c4bf275881b058ee30e025d043cd31a`. This is an independent branch of the wide construction. The earlier physical world `e2b359ecd6b7636f947bbd5a4a952103200f7a7414db89dafdd7251a084b8528` retains considerably smaller sampled normal-ball penetrations.

The initial finite Green coefficients came from the completed [two-rim calculation](2026-12-04-47295472163-the-two-rim-green-position-and-the-physical-wide-curvature-peaks.md). At each interior knot one set of dyadic Cartesian position, first radial derivative and second radial derivative specifies the two adjacent quintics. The two outer triples are taken directly from the original finite Fourier rims. Each half of the spatial surface uses this one Fourier–Hermite map, with 481 harmonics and 76 radial spans. A separate error estimate is required to compare the finite rims with the true smooth donor positions.

## Whole-annulus certificate

Write $T=X_t$, $U=X_u$ and $A=\\mathrm{diag}(1,1,0.23)$. The physical azimuth is $\\phi=\\arg(X_1+iX_2)$ and the height coordinate is $\\eta=X_3/(X_1^2+X_2^2)^{0.23/2}$. On 320 angular cells in each of the 76 radial spans, the complete retained finite graph satisfies

| Quantity | Directed bound |
| --- | ---: |
| $X_1 U_2-X_2 U_1$ | at least 0.1523874724398510 |
| $(U\times T)\cdot AX$ | at least 0.1628161217153361 |
| Left-rim horizontal projection on its unit material ray | at least 0.5555027308304687 |
| Upper-half height | at least 0.2734033575400910 |
| Squared distance to the origin | at most 2.343222236242538 |
| Distance to the origin | at most 1.530758712613631 |

The first two inequalities give an increasing physical azimuth around each material circle and increasing height coordinate at fixed azimuth. The left-rim projection certifies winding one. They give a global physical graph between the two finite registered rim functions. The positive height separates it from its lower reflected copy. These statements concern the entire free annulus. Complete attachment to the original smooth hard pieces, curvature and all normal balls remain open.

The proof uses the actual dyadic nodal triples, Bernstein convexity and exact integer trigonometric dot products with directed root-of-unity errors. The primary-control enclosure charged 1.301e-13 per Cartesian component and the first radial-control enclosure charged 2.441e-9. Direct evaluation against the original six Fourier fields at both endpoints gave maximum finite precision differences of 6.94e-9 and 1.41e-8, both in the second radial derivative.

## Genuine initial positions and finite steps

The unchanged Green surface satisfied the graph test and exceeded the former ball on sampled points. The whole-ball upper bounds were 1.5344771 and 1.5344195 at two certification levels. Four separate inward height offsets on the free radial spline coefficients were tested. The zero, 0.004, 0.012 and 0.025 offsets gave finest available radius upper bounds 1.5344195, 1.5308156, 1.5235078 and 1.5160708. The 0.004 and 0.012 cases passed both full graph determinants and the original enclosing-ball test. The 0.025 field lost the transverse-flow sign. The 0.004 field was selected. Its sharp transition in the radial control coefficients increased the sampled curvature relative to the original Green body.

Five new 208-variable physical least-squares directions then used the full generalized curvature directions, ordered phase, both actual ends of active normal-ball contacts, and the two graph determinants. All five unit steps were accepted. Every accepted surface passed a fresh continuous graph and radius check. All twenty amplitudes were read on both selection grids. The table gives the initial five columns of each actual objective vector: fixed-metric Gram, design radius times absolute principal curvature, ordered phase, negative and positive penetrations divided by 0.04.

| Direction | Amplitude | Five finite objectives |
| --- | ---: | --- |
| 1 | 1 (retained) | 0.700041, 4.753832, 4.092738, 2.907869, 0.833562 |
| 1 | 0.5 | 0.703104, 4.863134, 4.240975, 3.020602, 0.867252 |
| 1 | 0.23 | 0.704774, 4.922258, 4.324494, 3.081610, 0.885395 |
| 1 | 0.09 | 0.705643, 4.952943, 4.368358, 3.113279, 0.894789 |
| 2 | 1 (retained) | 0.693119, 4.536839, 3.799600, 2.687757, 0.768188 |
| 2 | 0.5 | 0.696507, 4.645420, 3.942749, 2.797678, 0.800928 |
| 2 | 0.23 | 0.698374, 4.703984, 4.023118, 2.857148, 0.818564 |
| 2 | 0.09 | 0.699388, 4.734331, 4.065368, 2.888015, 0.827696 |
| 3 | 1 (retained) | 0.685770, 4.330368, 3.512057, 2.473672, 0.705073 |
| 3 | 0.5 | 0.689417, 4.434843, 3.652969, 2.580416, 0.736648 |
| 3 | 0.23 | 0.691410, 4.490225, 3.731226, 2.638306, 0.753645 |
| 3 | 0.09 | 0.692449, 4.518661, 3.772677, 2.668392, 0.762444 |
| 4 | 1 (retained) | 0.671548, 4.107034, 3.250744, 2.273769, 0.646882 |
| 4 | 0.5 | 0.678286, 4.220717, 3.376666, 2.374203, 0.676037 |
| 4 | 0.23 | 0.682235, 4.280421, 3.446874, 2.428039, 0.691731 |
| 4 | 0.09 | 0.684384, 4.310923, 3.486102, 2.455841, 0.699855 |
| 5 | 1 (retained) | 0.652270, 3.919147, 3.042729, 2.116136, 0.601975 |
| 5 | 0.5 | 0.661827, 4.014668, 3.141766, 2.194862, 0.624456 |
| 5 | 0.23 | 0.667059, 4.064931, 3.199415, 2.237453, 0.636573 |
| 5 | 0.09 | 0.669789, 4.090637, 3.230414, 2.259555, 0.642849 |

| Retained read | Relative Gram | Absolute curvature | Ordered phase | Negative ball penetration | Positive ball penetration |
| --- | ---: | ---: | ---: | ---: | ---: |
| First selection grid | 0.65226996 | 7.88197727 | 3.04272940 | 0.08464545 | 0.02404003 |
| Second selection grid | 0.65212170 | 12.79930533 | 3.04238364 | 0.08461767 | 0.02407899 |
| Independent full azimuth | 0.65225520 | 7.91667178 | 3.04223423 | 0.08473610 | 0.02420646 |

The independently sampled full-azimuth hard-source penetrations were 0.02185727 and 0.00045125. The more restrictive all-source measurements and the 12.79931 curvature witness on the second selection grid preclude a claim of target thickness for this field. The need to improve the near-rim bend persists even though its graph is embedded everywhere.

The three complete spatial grids were

- `physical-canonical-wide-harmonic-grid-0.npz`, 379329 bytes, SHA-256 `42c352e94d1a25e9f5f0a245c27ed705432cd4b6dcda97d95d089a682a6d7af5`.
- `physical-canonical-wide-harmonic-grid-1.npz`, 678992 bytes, SHA-256 `428cdbff3cea44212046cdb97e61b05d017dc6037e18265d104222319ed2b832`.
- `physical-canonical-wide-harmonic-grid-2.npz`, 1398042 bytes, SHA-256 `7417451991f05e7a8d0bdf1a02662aa33b6c5a995e92d31bba90ad53bea1d5f2`.

The official artifact is 15821484843, 3941745 bytes, SHA-256 `0c9449ae7f84beb990b64aab4fb10e4ed6c5cb81d9a6001f33daebc5bbd72d13`. The official summary has 56955 bytes, SHA-256 `093919fc32b4e8949e325ab26646be41d2eb3185fbcbdadaa3dd8cb6435cd0bb`. The measured operator and outer process times were 34431718127 ns and 35176404270 ns. The successful trigger was `71e253118a4220ce1c91730ddfbdb677b3dd428e`.

The first attempt, [47297569695](https://github.com/Rogerhu12/math-research-public/actions/runs/47297569695), could not parse the archived rational radial length as a Python float. It ended before any seed, direction or trial, after 253088310 ns of operator time and 1015414049 ns of outer process time. Its 1182-byte summary SHA-256 was `cf795c516bfc0275d54ccd8fa4fa1232f736614c2bbb58f1844c0e9348ac41e5`, and its 1536-byte artifact 15823005979 had SHA-256 `a254fec16645d419cc18bbe96101dd94de74a638aad88e1148a171ae68ac9903`. The recovery parsed the original fraction and paid for each new geometry evaluation once.
