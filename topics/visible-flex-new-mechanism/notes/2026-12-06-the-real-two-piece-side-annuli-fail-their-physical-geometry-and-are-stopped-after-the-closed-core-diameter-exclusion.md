# The actual two-piece side annuli fail their geometry and their circular inputs are then strictly excluded

**2026-12-06 材料序更正：** 本文原混入 sampled hard normals 的 ordinary/opposite 和 inside-ball D 数值撤回，原因及正确索引见[完整更正](2026-12-06-correct-the-material-order-of-normals-in-two-preliminary-geometric-searches.md)。四个真实自由环带的曲率超限及独立的闭体拓扑排除不依赖该数组，仍成立。下文保留原计算记录以说明错误，不可引用其中这些旧硬球/D价。

Four complete two-grid free-surface computations returned before the new closed-core diameter theorem excluded both circular receiving inputs. Their actual curvatures, opposite-ball intersections and initial inside-ball diameters all fail. The remaining iterations were canceled once that independent theorem made further optimization of these circles unnecessary. All completed new fields were retained. The search continues with different geometry.

## The actual surfaces that were computed

The true d025-c040 upper cuts at \(s=1.2402592404322312\) and \(s=1.25\) are transformed by \(F_{\mathrm{world}}=\lambda\operatorname{diag}(1,1,-1)F+H e_z\), \(N_{\mathrm{world}}=-\operatorname{diag}(1,1,-1)N\). Their exact literal scaling, height, lower opening and larger eccentric lid parameters appear in the [configuration](../computations/20261206-two-actual-long-side-annuli-on-the-new-positive-exit-disks.json).

The two prescribed side circles are the literal data subsequently certified in the [hard-component and open-collar result](../results/R940-two-different-positive-rims-on-one-nonminimal-radial-metric-disk-fit-a-true-static-lid-with-large-all-rigid-marked-motion-and-a-full-thickness-hard-window.md): the inner cut uses \((h,y,z,a,\gamma)=(5.59,.086,.459,1.09,.06)\), elevation \(22^\circ\), and lid eccentricity .56; the outer cut uses \((5.486,.243,-.621,1.096,.0042)\), elevation \(32^\circ\), and eccentricity .42. In both cases \(e=(0,\cos\alpha,\sin\alpha)\), \(f=(-1,0,0)\), \(g=e\times f\), and \(C=he+yf+zg\).

Each free annulus comprises two quintic Hermite patches. The first has the actual upper rim value, radial tangent, radial second derivative, and their angular derivatives at one end. The second ends at the actual planar lower opening with its radial tangent and planar second derivative. At the middle both share the true side circle and its prescribed unit normal. The middle meridional curvature and the longitudinal parameter speeds are free controls. Circle orientation and angular phase are also explicit inputs. This retains the circle and normal used by the completion obstruction, even though it does not retain a whole fixed open conical strip.

All six position derivatives are evaluated analytically from the polynomials. At the upper rim, the angular derivatives of the radial frame and second form are computed from its actual Gauss–Codazzi connection and the retained true frame; no finite-difference surrogate for the upper rim is used. The physical two-jet conditions match after the specified regular radial changes of coordinate. The planar lower annulus joins the true C2 reflected lid. These formulas define candidate smooth free patches; the reported fields do not assert that their union is embedded.

## Returned new geometry

The working grids have 2,016 free points, with 7,512 or 7,560 hard points. Each completed candidate is independently read at 10,560 different angular/radial free points and 26,369 hard points. The independent angular labels are disjoint from the working angles. The following are measurements on those newly evaluated physical fields:

| Actual cut and retained start | Working max \(|\kappa|\) | Independent max \(|\kappa|\) | Independent inside-ball diameter | Independent opposite-center gap |
|---|---:|---:|---:|---:|
| inner, start 0 | 42.3803 | 1191.0261 | 12.10714 | -1.99258 |
| inner, start 1 | 167.6921 | 1795.0529 | 11.29873 | -1.99832 |
| inner, start 2 | 57.8297 | 1417.5406 | 11.47509 | -1.99357 |
| outer, start 0 | 92.0959 | 29205.2247 | 12.21120 | -1.99665 |

The intended radius is one, so both principal curvatures must have absolute value at most one and the last column must be nonnegative. Its reported quantity is the minimum distance between the actual \(F-N\) and \(F+N\) centers, minus two. Ordinary signed-ball tests also fail. Position and angular first/second traces at all polynomial joins agree to the reported zero floating-point difference. Thus seam matching alone does not repair these candidate surfaces.

The first completed start used 829 function evaluations; the other three used 900 each. No finite pass was returned. The much larger curvature on the independent grid is an additional witnessed failure; no refinement convergence is claimed.

## Why these circular inputs are no longer optimized

The separate [inward-parallel separation theorem](../results/R940-a-separating-circle-with-two-lower-marks-forces-an-additional-diameter-cost-on-the-inward-and-outward-normal-parallels.md), first commit 52a4e3ba4d0265fb2c4fb5b5bcd4281f05758c58 and strengthened in a056d688e65d56f9b99d1794d4c6addb07ccd3f3, applies to any complete embedded surface that retains the proposed separating circle and the two hard pieces.

At \(r=.99,d=.875\), the transported inside balls fill the circle's plane disk. A path on the high side of the inward parallel must leave the exterior forbidden ball ring before returning to its low hard mark. Its compulsory further support gives \(D_0>11.0040\) for the inner input and \(D_0>10.9972\) for the outer input. The actual fixed lower lid contains an open meridional arc of principal curvature \(1/1.002\), so any body satisfying reach at least \(D_0/10\) must instead have \(D_0\le10.02\). Both circular inputs therefore fail the topic's thickness condition regardless of how their remaining surfaces are chosen.

This proof excludes the specified separating circles. It does not exclude the true upper disks, the static lids, a noncircular connection or a construction using several differently placed sections.

## Exact provenance and preservation

The [source](../scripts/r940_construct_two_actual_smooth_annuli_from_the_new_radial_metric_cap_rims_through_large_side_receiving_circles_to_the_static_lid.py) is commit da4bdc890a5513225ad99cc493ad93d6dfde4366, blob 9785db3cab054ce465b720dd507eebb87c689d03. The configuration is commit 93b5864c7591d6bcf13e69de02921f97f7999faa, blob ffdee9b16c3f9d284f89268920e56fb4d9507bf6. The single trigger is 41832b5ad08de574efdf7415f2329f2eaf0d707b.

Actual run 47657984304, job 146108760850, computed from 13:57:52 UTC until cancellation at 14:06:43 UTC on 2026-12-06. The run's final artifact upload succeeded: artifact 15990519821, 22,427,654 bytes, SHA256 e71463875f2ea3ecbccb07fe6a033c6d58badfd368b4bc11b6c8ab35615d7b43. Its 17 files include both literal cap rims, the retained full actual cap, both actual hard fields, all four completed working and independent free fields, the initial choices and the completed inner-cut history. The unfinished outer iteration remains visible in the original job log.

Control run 47658851703 checked the exact target head and run name before canceling only this input. It completed successfully. No old cap development, failed short radial bridge or common-metric PDE was repeated. The continued spatial construction uses the new complete-core topology gate before committing to another circular receiver.
