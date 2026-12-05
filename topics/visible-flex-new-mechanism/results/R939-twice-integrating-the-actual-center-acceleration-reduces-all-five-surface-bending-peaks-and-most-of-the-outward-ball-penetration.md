# Two exact acceleration moments reduce the focal peak and most of the outward-ball penetration on the widening family

**已计算。** Starting from the complete .73 family of [the coupled shape step](R939-two-real-coupled-curvature-and-material-steps-reduce-the-five-state-metric-and-bending-peaks-but-enter-the-outward-normal-balls.md), keep its two material coordinates and use 390 new spatial controls at each time. The inside-to-surface offset remains $r_0=.2997$. The tested physical normal-ball radius is $.288$ and its corresponding initial diameter allowance is $2.88$. At this radius the unchanged parent's worst measured penetration is .00365630 before applying the new spatial controls.

The correction acts on $h_{zz}$ *after* the two actual donor splices. For every normal longitude, cubic B-spline acceleration controls have zero mass and zero first moment on the physical height interval. For a degree-three B-spline with knots $t_j,\ldots,t_{j+4}$, its mass is $(t_{j+4}-t_j)/4$ and its centroid is $\sum_{i=0}^4t_{j+i}/5$. The program uses the exact rational values of the dyadic knots to eliminate two independent control coefficients. The first and second primitives give $\delta h_z$ and $\delta h$, with both zero also at the opposite port. Endpoint accelerations vanish. The correction is identically zero on two true open collars. The recorded binary64 residuals of the two normalized endpoint primitives are below $2.0\cdot10^{-17}$.

On each physical state three exchanges fit the signed acceleration, the two measured normal-ball signs, relative metric variations and positive sectional radii. The work grids contain 8743 to 8839 actual center points, with separate grids of 20790 to 20895 points. All five amplitudes .24, .48, .69, .86 and 1 were tested on both complete center grids before rebuilding spatial material surfaces. At .86 or 1 some independent sectional radii became negative. At .48 and .69 both inversions were carried out on all ten actual material layouts.

| Measured quantity | Unchanged parent, same ball test | Amplitude .48 | Amplitude .69 |
| --- | ---: | ---: | ---: |
| Worst previously recorded surface curvature over the five times | 5.63637 | 4.34353 | 4.47264 |
| Worst positive-ball penetration, both material layouts | .003657 | .001172 | .000512 |
| Worst absolute log relative eigenvalue, work | 1.33142 | 1.33145 | 1.33147 |
| Worst absolute log relative eigenvalue, held | 1.34801 | 1.34712 | 1.34807 |
| Initial measured diameter, held | 2.85630 | 2.85602 | 2.85589 |

The fresh geometric grids locate the .48 focal maximum at quarter time and the .69 maximum at three-quarters time. Negative-ball penetrations remain zero on the reported clouds. At the larger step the quarter, middle and terminal states have no measured outward penetration, while the initial and three-quarter states retain positive contacts. The necessary curvature limit is $1/.288=3.47222\ldots$. The two complete changed families still exceed that limit, and their initial-metric errors remain large. Each new family uses its own genuine initial first form on the two material layouts.

[Official run 47502990936, job 145620967419](https://github.com/Rogerhu12/math-research-public/actions/runs/47502990936/job/145620967419) completed 633.673 seconds of scientific work. Artifact 15925833130 stores the five post-splice acceleration fields and twenty full new material fields. Its 3816622-byte ZIP has SHA-256 <code>f5751992acbef8e9967fd0a695094cb680f8602b1f10f789446598d9030ecb4d</code>. Summary SHA-256 <code>7c3b4fab985ff64ea039b182ad44a45be8dd4461178182302ca4c3e94b6eba37</code>.
