# Actual M32, M40 and M48 native cut operators at a253

The fixed annulus field is `a253c500ea999435c495987a3dfaebac133f944fa29f3475a798a2bca2e9233f` and its metric is `25b778686096cf8417a479edb23b968cc88d16c6c73f7599170d08bec1d34931`. The original RK16 mesh, depth eight, 1,152 physical stages, 512 angular evaluation points (256 independent), 32 prescribed height coefficients and 32 cut inputs agree across these levels. Added prescribed input coefficients are zero. The 40- and 48-mode nonlinear systems have all their own nodal variables, original stage Jacobians, and respectively 40 and 48 independent tangent columns.

Run 46878999779 used the two previously accepted nonlinear high roots. It imposed the exact affine first height as recorded in the prior paid-root note, reread all original shooting and boundary equations, and reconstructed the full binary128 graph and physical cut. Both jobs finished successfully. The M40 physical ZIP is artifact 15602691521, SHA `8151a339b24180ae8f549c6f15aa9adc8f424e8db0ebf3e7424c55c258e01c71`. The M48 physical ZIP is 15602681528, SHA `640a87613da1d5df3419146c63280de5521a19abc9e257f0ef8f98cac8583820`. Both downloaded digests and all 59 members of each archive were checked. The chart roots are `4c1e876f155df1bb2955dc5b6733e801495b0e9dc5bd874c334fad7e7a308ba0` and `13d6b2a451f8a41ea4760a05ef4d8be0024a78ce3162dd9fc759456a1196c163`. Each has normalized shooting residual 3.2049911460e-11, zero cut residual and far residual 3.3178879810e-45. Both rounded all-node tangent arrays have absolute scaled row residual 1.3953701282e-4. The corresponding relative backward errors are 1.80237e-28 and 1.95200e-29. Their finite angular accuracy requires a separate comparison.

## Complete represented operators

The comparisons use the fixed original nodal scaling. At each degree the complete physical matrix was exported from the original first-cell equations at the genuine center and graph. The derivative with respect to the normalized physical cut height uses the published factors R for slope and Rw/h for the physical second derivative. These figures are entrywise absolute maxima. An input or output mode is labeled by its physical frequency, so column 40 has frequency 80. The mean output has frequency zero.

| Increase | Common slope block | Common original 32-input, 33-output slope block | Added slope outputs on all old directions | Added second-derivative outputs on all old directions | Added momentum-tangent rows on old inputs across all nodes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32 to 40 | 6.1779631e-10 | 6.1779631e-10 | 6.8316791e-4 | 9.3242885e-3 | 8255.4339 |
| 40 to 48 | 7.5027706e-11 | 6.1872819e-17 | 2.2411031e-4 | 1.0326897e-2 | 1417.1441 |

The actual normalized slope *values* on the added outputs differ by 1.0000219e-24 and 2.5191762e-28 respectively. At 40 to 48 the largest change on added slope outputs when restricted to the original 32 input columns is 1.75302965e-15. The larger 2.2411031e-4 is attained at output 82, input 80, which requires an input added at M40. The complete node, value, slope and second-derivative tables are in `true-angular-ladder.json`.

## Separate angular projection, changed nonlinear state, and changed graph

For the high angular order, first pad the preceding true cut state and its graph with zero new Fourier entries and evaluate the original high first physical cell. Next change only its state to the actual new high state. Finally insert the genuine new full graph. Every evaluation differentiates the implicit physical momentum root. On the two old input bases the low first-cell exporter reproduced the paid cut jets, and on the actual high roots it reproduced every entry of the separately returned physical matrix. In the full M40 to M48 comparison the M40 exporter reproduced every material field in the archived M40 first-cell packet. The isolated slope check also uses the original ODE derivative at the padded state, agreeing to 7.01e-19 at output 66, input 64.

| Increase and entry | Pure angular change | Change from the state | Change from the graph | Total |
| --- | ---: | ---: | ---: | ---: |
| 32 to 40, slope 66 from 64 | +9.17921070e-4 | +1.33e-19 | −1.60108898e-3 | −6.83167906e-4 |
| 32 to 40, physical second 66 from 64 | +9.32428850e-3 | +3.84e-16 | +2.17e-14 | +9.32428850e-3 |
| 40 to 48, slope 82 from 80 | +1.53274336e-3 | 0 at stored precision | −1.75685367e-3 | −2.24110307e-4 |

The new peak second-derivative response at 40 to 48 is −1.03268972e-2, with graph contribution +6.91e-15. The moving-edge computation uses all 40 actual low-order columns. The separate anchored comparison uses the original 32 directions at all three levels. Signed component sums were checked as exact differences of the represented numeric endpoints. The original angular truncation and implicit derivative approximations are still present in those endpoints.

## Action on the 45 physical control columns

At the a253 center the true M32 annular variational solution supplies a 32 by 45 matrix B of normalized inner cut heights. The 13 macro-coefficient and 32 physical outer-height columns come from `strong-columns/macro-columns.npz`, SHA `82c836bbc7a16181131179f5647e8bf21c1458540dc18f37fc01d27fbd96348c`. The first radial block of the complete independent annular node-tangent archive was checked byte for byte against B. To use these same physical directions at each angular order, pad the height inputs with zeros, apply the high true native cut derivative, and subtract the zero-padded lower output.

For the complete published 45-control trust box with component radii d_j, the supremum of the absolute change of any single output coefficient is exactly the largest row sum of |(J_high − J_low) B| diag(d). The output includes the mean and every represented output mode. All products, row sums and the two named target displacements were evaluated as rational numbers from the stored physical matrix entries, 45 controls and original physical conversion factors. The numerical display is rounded. The receipt stores exact numerator and denominator at every reported extremum.

| Increase | Trust-box maximum slope coefficient | Trust-box maximum second coefficient | Slope peak for the keep target | Slope peak for the floor2990 target |
| --- | ---: | ---: | ---: | ---: |
| 32 to 40 | 3.25613886e-25 | 4.44293331e-24 | +5.36472025e-30 | +4.64110233e-30 |
| 40 to 48 | 1.92240591e-28 | 3.60956233e-27 | −8.98687380e-35 | −8.98687379e-35 |

These bounds apply to the action of the finite native angular change on the frozen M32 annular tangent. True changes in the annular solution, its tangent, higher outer-height controls and nonlinear target remainders require independent returns. The separate annulus run 46880133796 accepted M40 residual-homotopy fraction 0.32327447143554694 before its minimum forward step was reached. This fraction retains a nonzero homotopy source.

The receipts are `angular-cut-projection.json`, `angular-cut-slope-consistency.json`, `true-angular-ladder.json`, `true-angular-three-increments.json`, `true-angular-moving-edge.json` and `true-angular-on-45-controls.json`. The new scripts are `native_angular_cut_projection.py`, `native_angular_cut_slope_consistency.py`, `native_angular_operator_decomposition.py`, `native_angular_moving_edge.py` and `native_angular_physical_controls.py`. The previously registered `native_angular_return_ladder.py` reconstructs the complete three-level node comparison by streaming every tangent block.

## Independent recomputation and continued original annuli

The root agent reviewed all five sources and the original operator conventions. It recomputed the complete rational action on all 45 physical controls and both signed targets from the actual paid M40/M48 physical matrices and the original all-node annular columns; the result is byte-identical to 99de08b7025bba7c2409b4c629538739833fccae1300635e646a25ab28a26dc9. The six receipts are preserved in [fixed-angular](../scripts/resume_980f70e5/parameters/fixed-angular). The high-order original roots and their strict node-zero recovery are documented in [the original paid-root record](2026-12-02-980f70e5-paid-angular-roots.md).

The M48 annulus also stopped at its minimum forward homotopy step, after accepting tau=0.02480370556640625 with original offset residual 1.12629960092e-11. Its actual partial artifact is 15605915625. Both fractions retain a nonzero source. The new native-angular-fold workflow resumes each corresponding original partial and solves the original full annular rows together with the physical weighted phase row; the homotopy parameter can turn. Only a separately recomputed, positive-domain, zero-offset tau=1 solution below 2e-9 can be passed to the full physical DN. Every accepted nonunit point remains explicitly an arc checkpoint. The root and runs agent independently checked the augmented signs and this endpoint gate. A local dense tangent attempt was killed by shared-memory pressure after the original M40 partial had been validated; no new arc point was claimed.
