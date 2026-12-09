# The two unshifted material responses, their independent adjoints and two continuous turning corrections

Work at the original R607 locked field. Let \(H_F,H_R\) denote the two complete scalar weak fields of R623, including their physical Poisson continuations. Let \(f_F,f_R\) be the **encoded** positive-Gauss weak rows on the original meridian grid. Each contains the signed negative-region load and both corrected physical conormals. Each root lies strictly inside its original material element. A source at a root is evaluated on all seven shapes on that element. There are 4119 elements, 355 physical cosines including the mean, and both original border equations. The SHA256 of the two encoded rows as one NPY is 3bc9b378e6a56ccfd4bd8f225c9eecba1c158f638013fddfab18e57b1bee8279. [Original tests and the corrected southern row](2026-12-09-e68bc6c3-R623-original-observations-on-each-complete-positive-wing.md)

Apply the stored unshifted Bunch–Kaufman factors to these two rows in each orientation. Four more applications carry the two unit domain gauges in the normal solve and the unit scaled-metric and frozen-curvature columns in the transposed solve. The 357-dimensional meeting system is solved in both orientations. Its two meridian halves share exactly their physical nodal trace. Back-substitution restores all five interior Legendre coefficients on every cell. The signs of the two parameter rows and the two domain-gauge rows keep their respective orientations. Heights at a source turning circle and those at a physical outer cut represent different functionals.

Write \(x_j\) for the recovered normal field with encoded row \(f_j\) and zero gauge data. The measured entries \(M_{ij}=f_i(x_j)\) are

| Test | Forward normal field | Reverse normal field |
|---|---:|---:|
| \(f_F\) | 0.0016697838824839004 | −0.0007649341412667637 |
| \(f_R\) | −0.0007649341412750277 | 0.00042591953396160234 |

These are interval centers for the literal dyadic trial fields. The four absolute radii from summing the weak rows are \(1.738\,10^{-10},8.907\,10^{-11},1.002\,10^{-10},5.169\,10^{-11}\), respectively. Direct evaluation uses the nodal pair and the five integrated Legendre coefficients, with the same cosine moments as the original right-hand side. Each rounding charge is at least \(2\,10^{-8}\) times the positive sum of the absolute products, with a separate allowance for merging halves. The difference with the independently computed transposed matrix, after transposition, has maximum absolute entry \(1.040\,10^{-14}\) at the printed centers.

| Column | Upper bound on material field \(H^1\) norm | First border coefficient | Second border coefficient |
|---|---:|---:|---:|
| Normal forward | 92.506271 | −9.395518e−12 | 3.348249e−14 |
| Normal reverse | 47.566627 | 6.939822e−12 | −2.021528e−14 |
| Transposed forward | 92.506271 | 1.034724e−14 | 4.729997e−14 |
| Transposed reverse | 47.566627 | −6.205075e−15 | −3.601688e−14 |
| Normal unit cut-mean gauge | 1.595739 | −0.002192633 | −0.000031626 |
| Normal unit amplitude gauge | 3.109229 | 0.426524990 | 0.000010226 |
| Transposed unit scaled metric | 532.702143 | −0.002192633 | 0.426524990 |
| Transposed unit frozen curvature | 5.035655 | −0.000031626 | 0.000010226 |

The border numbers in this table are rounded displays. The stored parameters are exact binary64 entries of the explicit candidates. In the normal orientation the two entries are \(16\dot\eta,\dot\kappa\). In the transposed orientation they are the multipliers for the two original gauge rows. The largest observed reference border residual of the four nonunit loads is \(6.78\,10^{-16}\). The largest over all eight loads is \(3.824\,10^{-11}\), on a unit transposed column. All bank, discretization and physical-source errors for replacing the encoded trial responses by the continuous low inverse remain separate.

## A numerical target for the true low correction

Let \(G\) be the **true** scalar two-by-two Galerkin matrix of \(H_F,H_R\) from the cited R623 proof. Subtract only \(\operatorname{sym}M\) just measured. Throughout the entire certified box for \(G\), the mixed comparison \(G-\operatorname{sym}M\) has one positive and one negative eigenvalue, with \(\lambda_+>0.00000683855\) and \(\lambda_-<-0.0004288060\). The weak-meridian normalization is unchanged on either side of this subtraction. [The two true diagonals and their common off-diagonal](2026-12-08-e68bc6c3-R623-seventeen-neighbouring-polar-tests-and-a-positive-two-dimensional-material-form.md)

For reproducibility, the end points of \(G_{11},G_{22},G_{12}\) are \((.0001563193916080,.002768028053103),(.00004518331200652,.000382975828625),(.0000026802109,.0000069692250)\). Use the table centers in the diagonal entries and the mean of the off-diagonal entries. The resulting off-diagonal is strictly positive at both extremes. Hence the smallest possible \(\lambda_+\) occurs at the three lower endpoints, and the largest \(\lambda_-\) at the upper diagonal endpoints and lower off-diagonal endpoint. At these corners the determinant of \(G-\operatorname{sym}M-6.8389112\,10^{-6}I\), respectively \(G-\operatorname{sym}M+.0004288063715I\), is strictly negative by multiplication of the displayed decimals. The norm fee for all four entries, including their printed last digits, is below \(3.5\,10^{-10}\). This proves the displayed margins. An operator-norm enclosure below \(6.8385\,10^{-6}\) for the further replacement of this comparison by a proposed two-coordinate continuous Schur would suffice for invertibility. This threshold is a sufficient target. The true low inverse, original phase elimination, and the other Fourier coordinates require their own enclosures.

## Continuous correction of the two turning loads

For each original element containing a true root, form trial corrections with both endpoint heights zero and derivative orthogonal to the original Legendre modes zero through five. Use four subintervals with the specified dyadic representative of the root as an interior cut. Each angular order is retained, giving 6390 candidate coefficients. The reference bank uses all 709 angular coefficients in its four gradient/potential channels. A diagonal scaling and spectral truncation select explicit trial coefficients. Their validity follows from testing the resulting fields, including discarded directions.

For a test \(z\) in the original continuous complement, the residual of an encoded point load \(p\delta_{t_*}\) after using correction \(Y\) has derivative pairing with
\[
p\,\mathbf 1_{s<t_*}-P_Y(s)+\int_{t_{\rm left}}^s Q_Y(u)\,du .
\]
Here \(P_Y,Q_Y\) are the projected radial-flux and integrated angular/value parts of the reference weak operator. Subtract an arbitrary polynomial of degree five from this expression. Its endpoint terms vanish. On the certified partition the squared polynomial remainder has degree at most 20 and is integrated with 12 enclosed Gauss nodes. The physical coefficient error \((e_t,e_\theta,e_0)\) costs at most \(e_t+\min(1,1062h/11)e_\theta+(h/11)e_0\) per unit \(\|z_\tau\|_2\) on the corrected cell of length \(h\). The original root-location and pressure-radius charges and the smooth volume load are additional. The seven retained weak rows change by \(-B(Y)\) on the same element. Their signed centers and absolute radii are included in the output.

| Element and source | Reference continuous residual | Continuous residual including geometry | Material \(H^1\) norm of \(Y\) |
|---|---:|---:|---:|
| 1216, forward | 1.235e−26 | 6.161e−24 | 8.050e−22 |
| 1216, reverse | 1.485e−8 | 4.478248e−6 | 0.000514092 |
| 3159, forward | 1.707e−8 | 2.410642e−5 | 0.001335023 |
| 3159, reverse | 1.113e−26 | 1.260889e−22 | 6.948e−21 |

All entries in this table are upper bounds. The scalar-action table above uses the original P6 candidates. Incorporating either turning correction in a further physical solution also changes its retained right-hand side by the indicated seven-row amount and requires the stated physical transfer charge. The outputs retain each angular component, permitting subsequent directed tests.

## Reproduction

The eight-column source is r508_physical_material_integral/r623_two_material_responses.py at 758e87996b145a30d429e67b29944b101a449fe0. The read-only workflow .github/workflows/exact-nearby-e68-r623-two-material-responses.yml at c5ce2252f4db988a0c15bbf9d2acec6a71e89d79 produced run 48222798908. The final job 148049769093 produced artifact 16249901216, ZIP SHA256 4c7c81bbd9014ae4001fc2d1d70f223432b3880ce91e2668a281d8a80af84379. Southern traces/interiors are artifacts 16250070099/16248974100 and northern traces/interiors 16249896242/16249901105. The archive includes actual-pulls.json. The seven successful actual rule checks in order were

- sources joint, 2026-12-09T03:41:45.929439802Z, eea384b3034548c72303e5856f85d1e0aa1052e9.
- forward north, 2026-12-09T03:42:25.214621803Z, 1f06c6420dc4a0bf7f9802281f0a1a87f5fbc751.
- forward south, 2026-12-09T03:42:25.238958386Z, 1f06c6420dc4a0bf7f9802281f0a1a87f5fbc751.
- join joint, 2026-12-09T04:03:36.915073123Z, c0d2500143c827cc55c6c2d7daed33d8d89a01aa.
- recover north, 2026-12-09T04:04:17.157328975Z, 71d1e28a823506587062958378c607e8b997ac01.
- recover south, 2026-12-09T04:04:19.171155286Z, 71d1e28a823506587062958378c607e8b997ac01.
- results joint, 2026-12-09T04:35:23.419489847Z, 06177b0d2d028c85b0cebcb4197d0b73e3d0abae.

The new correction sources r508_physical_material_integral/r623_original_material_turn_correctors.py and r623_verify_material_turn_correctors.py are at 507baec1a77036cabdacd6d429e414b6a4bba48d and c48a7a486edfccc1e942dd63ac08f3c2a6b1e7f3. Workflow .github/workflows/exact-nearby-e68-r623-continuous-turn-corrections.yml at 6f76e8f0d27cd99d3a9236968e47701f765ca547 ran as 48229793236. The northern/southern jobs 148050440073/148050440449 produced 16250060546/16249881685. Their continuous residual NPZ SHA256 values are 646b90d740e7c9e0cfdf3b58aec72effe4c71e3b3dade4d0b43d7452d1fd8ce9 and e5f68a866442b081f29af9bfefe2548fc904ca0d1988079b104aeb3b761f4221. Their actual pulls reached that workflow commit at 04:36:58.836250857 and 04:37:01.518407571 UTC. All nine checks gave root README b9484a599d60e395cafa7258690df32bca330fc2 and topic README 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.
