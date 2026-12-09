# Signed actions of the original controlled Gauss residual on seven complete material trials

At the selected R607 rotation lock, let $(f,0)$ be the original raw Gauss source and its two genuine gauge rows, with zero rotation datum. Use the complete meridional operator $B_4$ on physical material orders 0 through 354 with the two original polar maps, the scaled metric and frozen coordinate. Consider the unshifted residual $e'=f-B_4 a$. Its comparison is the one already used in the [axial-column and complementary estimate](2026-12-09-e68bc6c3-R628-axial-polar-columns-and-the-original-material-source.md):
\[
 a=x+P_{354}L-\kappa_* e_\kappa-d+e_U .
\]
Here $x$ is the complete five-control trial, $d$ the zero-node narrow collar difference and $e_U$ the comparison absorbing the unrestricted original stencil error on the measured fine intervals. All three controls of the underlying first variation are included. The other two changes, including the unchanged raw quadratic and its five controls, retain their earlier errors. The total product norm of $a$ is below $4.395\,10^{-17}$. All entries below allow the entire original R596 stencil selection.

| Original unnormalized test | Strict upper bound for the absolute action of $e'$ |
|---|---:|
| Physical meridian wave 1 | $5.286297\,10^{-18}$ |
| Physical meridian wave 3 | $5.155013\,10^{-18}$ |
| Reference transpose phase trial $q_0$ | $5.141996\,10^{-18}$ |
| Transpose scaled-metric trial $q_\eta$ | $3.972798\,10^{-16}$ |
| Unadjusted pulse trial $p_0$ | $6.097534\,10^{-24}$ |
| Southern unit-mean trial $p_S$ | $2.159190\,10^{-17}$ |
| Northern unit-mean trial $p_N$ | $4.484143\,10^{-17}$ |

In particular the actual calibrated phase *trial* costs less than $1.674027\,10^{-17}$ and the actual calibrated pulse trial less than $6.098709\,10^{-24}$. For an action of $f$ itself, add the action of $B_4a$. The higher-order Gauss terms at the updated R628 field are a separate calculation.

## The common signed functional

Read the signed increment from [the seven measured intervals](2026-12-09-e68bc6c3-R628-common-weak-source-on-seven-meridian-intervals.md) and its 512 distinct original element indices. For each of the five Bernstein controls and every test use both true signed endpoint heights and all five uncondensed radial bubbles in every angular coefficient. If $s_{ikjb}$ is the signed moment and $y_{ikj}$ the test coefficient, the center is
\[
 C_b(y)=\sum_{i\in I,k,j}s_{ikjb}y_{ikj}.
\]
The physical cosine masses and material time integral occur in the supplied moments. The first two tests have zero scalar test components. Both components of each other trial use their original orientation and units. The source retains the two outward normal rows and both original gauges.

For waves 1 and 3 these five-control increments have centers respectively in $[4.1326,5.0742]10^{-29}$ and $[-2.1875,-1.7405]10^{-28}$. For the transpose phase and metric trials their ranges are $[1.8497,3.4362]10^{-22}$ and $[-2.0337,-1.5445]10^{-19}$. These are the increments relative to the original nominal source. The artifact gives each actual center and rounding half-width separately. These signs have only this specified scope.

## Positive errors on these same tests

For the original seven radial shapes, use the five bubbles $(P_k-P_{k-2})/(2k-1)$, $k=2,\ldots,6$, in the parent coordinate $u\in[-1,1]$. Their derivatives in $u$ are $P_{k-1}$. Use the exact Legendre square norm and the two linear endpoint functions to bound on each cell the three squared integrals $E_{id}(y)$ of the radial derivative, angular derivative and value. The mode factor is $3j$ and the angle masses are $m_0=1, m_j=1/2$ for $j>0$. Include both ends before squaring. This preserves cancellation in the derivative of the two endpoint shapes. The extended-precision calculation adds a coefficientwise absolute guard of $3\,10^{-15}$ times the sum of the input magnitudes, with division by the physical parent width for the radial coefficient. The signed pairing has an independent absolute product-sum guard before promotion to binary64. The local energy, retained center and all errors belong to the same continuous P6 polynomial, including both one-sided derivatives at a material knot.

On $I$ use the true three-slot model errors and the complete original slope-selection allocation with $\lambda=1$. This retains the unabsorbed pilot and boundary cells, and the coefficient change on every included fine interval. Pair each slot's local $L^2$ error with $\sqrt{E_{id}(y)}$ before adding cells. Use the local weighted norm for the two original frozen-bin errors. Promote the three original nonnegative allowances to the same five controls. On the complement pair the 47 actual force error squares against the 47 modal time integrals of $|y_j|^2$. Pair the higher-order force price only with the energy of orders 47 through 354. The pure field-and-parameter model squares use the full local weighted test energy. Every complement cell lies in the original 33,043-leaf force certificate. This constructs one valid radius for each entire control and each reserve. Intersect the two upper radii on that same functional before taking the five-control hull.

For the two physical boundary covectors a less expensive test is available. On each side and in each angular order extend the actual endpoint height to zero at another material node by a function affine in physical time. Leave the rest zero. Southern and northern supports are disjoint. On a parent of width $h$ the value square of a unit extension with end heights $A,B$ integrates to $h(A^2+AB+B^2)/3$. Its radial derivative square integrates to $h/L^2$, with $L$ its support length. Multiply each square by the corresponding true upper weight, cosine mass and angular factor, and minimize over the admissible support lengths separately for each order. The resulting continuous P1 test has the original two traces. Thus multiplying its full weighted norm by the previously proved boundary dual is valid. For the supported compact-source measurement retain the complete P6 test on elements 3142 through 3158, attaching two such continuous extensions at the endpoints. The corresponding control radius is $3.694098\,10^{-8}|\xi|$ at the larger reserve. Its other regular terms are bounded by $8.51\,10^{-16}$, from the old and incremental trial residuals, the known five weak controls and mixed body. Compare with the original whole regular price. The ordinary subtotal $.449667\,10^{-18}$, the known narrow-collar difference, the pole and scale terms and both gauge errors remain. The radial-complement functional has zero action on an actual P6 test. Its full cost remains in the inverse comparison for a general continuous test.

Finally use the original enclosures $|\lambda_\eta|<.029194208$, $|c_S|<3.358096\,10^{-11}$, $|c_N|<1.002192\,10^{-11}$ in $q=q_0+\lambda_\eta q_\eta$ and $p=p_0+c_Sp_S+c_Np_N$. No sign of an unresolved calibration parameter is assumed. The completed trial pairings above coexist with the continuous adjoint defect, the surviving curvature row and the original positive pulse/phase budget.

## Calculation and identities

Run 48311909823, job 148331008398, pulled commit `e0c04133fb309995dbe1a02abf24fef4f5b48785` at 13:24:29.565680131 UTC on 9 December 2026 and checked both original rule blobs. The seven-interval signed correction, all eight original phase/pulse bubble blocks, the two BK recovery halves with their shared border record and both original physical trial fields were verified against their pinned archives or supplied member digests. The original four-input host was checked before extracting the historical `lower.zip` actually used for the two physical waves. Input artifact **16291076064**, ZIP SHA-256 `06c459149c6c55926cf9c3a170c997848488cd27c30b7e359184e69623872873`, preserves the source archives and that nested wave archive at their read identities.

Output artifact **16291600970**, ZIP SHA-256 `ddff68b166a9e8cef2b0799752c0d2c9acd034fd068dc7d982ff32acaec4eb0a`, contains `original-test-actions.json` with the complete disjoint fees at both reserves and `original-test-actions.npz` with SHA-256 `636fa9f80f1731b6939a9a2cdf5e4a3588828ee5902e6355e70cd38780755698`. That array retains the signed center and arithmetic error by element, the actual three test energies, the higher-band energies, the first 47 value energies and the seven original test port pairs. [Signed evaluator](r508_physical_material_integral/r628_complete_original_source_tests.py) · [Actual run](https://github.com/Rogerhu12/math-research-public/actions/runs/48311909823)
