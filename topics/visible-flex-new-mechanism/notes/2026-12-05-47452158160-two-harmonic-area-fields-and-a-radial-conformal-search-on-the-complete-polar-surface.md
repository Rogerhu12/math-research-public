# The effect of a radial conformal change and two harmonic area fields on the complete polar surface

Run 47452158160 retained the incoming radial metric and accepted 29 of 32 new joint directions for the spatial annulus and its two material coordinates. The two layouts measured a reduction of the maximum relative Gram error from .151557 to .149101 and .148835. The maximum absolute curvature and first signed ball penetration decreased. The opposite penetration increased by about .000076.

The radial search allowed the original lapse and latitude radius to change by the same positive factor $\sqrt c$. This preserves the conformal modulus and permits a different area density. All tested nonconstant choices failed the selection criteria, so the selected coefficient vector is zero. Its original target area is 12.02774588 and its conformal length is 1.78680578. The original Gauss curvature range on the inspection grid was [−2.60405, 3.68314]. The saved clock reproduces the original lapse and radius on both hard openings.

| Final independent reading | 56,277-point layout | 69,715-point layout |
|---|---:|---:|
| Maximum relative Gram error | .14910117 | .14883530 |
| Smallest and largest metric eigenvalues | .86859880, 1.14910117 | .86859229, 1.14883530 |
| Maximum absolute principal curvature | 3.32702365 | 3.33311631 |
| First radius-.36 ball penetration | .01351991 | .01348227 |
| Opposite radius-.36 ball penetration | .00293002 | .00292895 |
| Maximum radius from the origin | 1.79410798 | 1.79409322 |
| Sampled diameter including the reflected partner | 3.58821596 | 3.58818643 |
| Minimum material Jacobian | .73410290 | .73391005 |
| Minimum horizontal support margin | .00001975 | .00002393 |
| Physical area | 12.02904451 | 12.03113917 |
| Inferred tolerance from the finite boundary energy matrices, allowing every rotational reference and terminal phase | .03142503 | .03147369 |
| Inferred tolerance from one boundary alone | .02872929 | .02876191 |

The genuine Cartesian displacements from the inherited field reached .02746443/.02746469, with radial label displacements .01462299/.01462921 and angular label displacements .01357858/.01357837 radians. Every nonlinear step used its own radius $\max(.36,R_{\max}/5)$ for both ordered ball tests, including the horizontal reflection and half turn. Both final layouts selected .36. The local curvature allowance is $1/.36=2.777\ldots$. The required embedding and common metric remain open for this object.

The finite 17-trace boundary forms used 2,993/3,645 working sites and 5,757/7,085 independent sites. The final refits gave moduli 1.77439668/1.77461994 and phases .00031527/.00032027 radians. The degree-one angle trial and radial capacitary trial had normalized energy products above the exact lower bound by .00279288/.00247498. The largest of nine complex area amplitudes divided by area was .02722709/.02718038. Its corresponding trial-error allowances exceeded .20 on both layouts. The separate centered radial area discrepancies were .00334331/.00334788 against allowances .01806208/.01700143. The two all-clock boundary-energy values in the table require continuous Dirichlet energy enclosures before they can exclude a tolerance for the continuous surface.

The centered perturbation check for the log Gram eigenvalues differed from the analytic derivative by $2.76\,10^{-10}$ against a change of .15159. The errors for the boundary-response derivative, physical area derivative, four capacity-area derivatives, and nine angular mixed area derivatives were $8.24\,10^{-11}$, $7.76\,10^{-14}$, $7.41\,10^{-12}$, and $2.02\,10^{-12}$ respectively. The three fully rejected directions had indices 1, 10, and 13, counting from zero. Across all full trial amplitudes the metric and curvature guards each appeared eight times, and the joint objective guard appeared twelve times. Several guards could reject the same amplitude.

## Reproduction

- Run 47452158160, job 145456416045, attempt 1, trigger `c64bdb6f4fb4c9d2ae2c58d239123c3e8f80f0ab`, recorded scientific interval 1079398986546 ns.
- [Joint solver](../scripts/r938_select_one_complete_polar_metric_from_the_actual_capacity_area_and_vary_the_world_with_both_harmonic_boundary_fields.py) at blob `f830507566563a971f0f6cc17486f2a3f84ebb02`, [configuration](../computations/20261205-capacity-distribution-selected-radial-conformal-metric-and-two-optimized-harmonic-fields-of-the-complete-polar-surface.json) at blob `b075f0d827c98fa58f327621a8a542d3d7cc80cf`, workflow blob `329480353f86c9329178aec25092b1b81cd5f0f2`.
- Archive 15903347793, 43218185 bytes, SHA-256 `8e0cd7813ff3ea4f4d571b68c49ebac14d3e5eaccd93e85abf55140231af5a3d`. Summary 453309 bytes, SHA-256 `a216ed168ccf412ed1a951f5c67f03607b4691167d3b3919c4f6452394cbdeae`.
- `complete-polar-capacity-area-conformal-clock.npz`, 134416 bytes, SHA-256 `ae002990e629ccd406679df44abd65da8be5b80443c3627dc1dfc6173613d84c`.
- `complete-world-on-the-polar-capacity-area-metric.npz`, 6653 bytes, SHA-256 `e4c082cef0f59251fb99201326852504fb72ae17cb05d3f37250648dbe18387f`.
- `conformal-polar-capacity-shape-and-registered-labels-0.npz`, 18582189 bytes, SHA-256 `f625cf8bd87992f7be5e73a99d3a9262ab6bc63d82d74a38aef4676fc5c5631b`.
- `mixed-physical-capacity-areas-and-two-rim-matrices-0.npz`, 288474 bytes, SHA-256 `e9dee0e388bab0d876f71a92aa23a9ed6b26970a1cc85ed9ea495c9f7ce8d89f`.
- `conformal-polar-capacity-shape-and-registered-labels-1.npz`, 23805718 bytes, SHA-256 `a4c554f45c72b2e7a6294828ae84e4247330e5a8eacb39d25c2c2e506671f1cf`.
- `mixed-physical-capacity-areas-and-two-rim-matrices-1.npz`, 317464 bytes, SHA-256 `6ca8adb5fe4a9dc194404e4f348b3ea6f894365022518fdb95ba1065ca68e13e`.

Each layout carries all six material and working Cartesian jets, both material coordinate jets, the true normals and curvatures, and the metric eigenvalues. The two separate energy archives preserve the working indices, capacities, degree-one angles, physical area weights, and both marked boundary forms.
