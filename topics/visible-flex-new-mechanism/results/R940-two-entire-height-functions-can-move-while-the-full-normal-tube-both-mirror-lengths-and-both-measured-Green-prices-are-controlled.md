# Two entire axial support profiles on a thick moving carrier

The two height laws of the [last continuously verified carrier](R940-a-signed-whole-annulus-step-decreases-both-actual-Green-prices-and-retains-the-full-continuous-rolling-tube.md) can both change. The new closed carrier preserves the actual negative shoulder, the two registered nonplanar radial pole disks and the original moving seat. Its full family has reach greater than .93456 and initial diameter at most 9.315360609. It has a choice of height for which the two mirror meridians have equal length. The whole-annulus trace and interior Green prices both decrease on two physical discretizations of the numerically length-matched member.

## Geometry at every intermediate height

Use the horizontal convex support and the degree-13 height functions of the [axial construction](R940-an-external-axial-length-correction-loses-the-actual-tube-and-a-length-bracket-inside-one-convex-rolling-set-avoids-that-loss.md). The extra support is $g(q)h_\Gamma+v(q)h_E$, where the two vectors of Bernstein profile weights are $10^{-8}[(1-\xi)A+\xi B]$. Here $\xi=8223501061021729/9007199254740992$ exactly, and the two integer arrays are

```
A = [[-5666205,1794664,-1199266,14084001,-35407999,58627310],[3670993,-8045069,13113047,-23065721,34219868,-48899058]]
B = [[19320052,-25091224,20757926,-15963056,3551935,35829110],[-611488,-1132137,3251834,-9517480,14232069,-39217998]]
```

The extra term and its first three height derivatives vanish at both endpoints of the modifier. The earlier signed angular term and all its coefficients are retained. On all heights $2.14\le L\le2.16$, the [directed checker](../scripts/r940_enclose_both_complete_axial_lengths_and_the_projected_normal_tube_on_the_new_jointly_improved_shape.mjs) gives the following bounds on the whole modified region $.18\le q\le1.96$. Each of 768 height intervals is combined with each of 768 horizontal normal-angle intervals using integer outward rounding and a fixed denominator of $10^{12}$.

| Quantity | Directed bound |
|---|---:|
| Minimum core horizontal radius of curvature | 0.000940628378 |
| Minimum original waist support multiplier | 0.281929279740 |
| Minimum added ellipse multiplier | 0.000007678767 |
| Maximum projected meridian curvature | 0.523197783421 |
| Initial diameter upper bound on this sector (central symmetry) | 9.30731349 |

The multipliers are positive, so the lower radius estimate uses their correct sign. The upper curvature bound is strictly less than $1/1.88$. The projected exterior-disk proof from the [cubic carrier](R940-a-projected-rolling-disk-produces-a-thick-cubic-contraction-beyond-the-previous-jet-box-and-one-Green-field-tests-its-entire-annulus.md) therefore applies to every core foot across this sector. The unchanged complement retains the previous curvature, tube and diameter bounds. For the protection at the moving seat, put $b=h'_n/\sqrt{1+(h'_n)^2}$. The bound $b'\le1/(2R)$ and $b(H)=0$ imply that the height of the outer parallel is at least $H+(y-H)/2$ before the existing upward translation. The entire side remains beyond the protected slab. The top and bottom small graph replacements retain their original open neighborhoods and separation conditions. The regularity claim uses the actual level surface. At the top, in the original regular parameter $t$, the remaining vertical distance is $O((1-t)^4)$, whereas the inward horizontal support derivative has nonzero magnitude $3h_\Gamma/.98$. The top section has strictly positive angular radius. Thus the side is a graph in top section coordinates and agrees with the horizontal plate through second derivatives there. Reflection gives the bottom. All polar and shoulder corrections and their chosen relative regularizations retain the same radius margin.

## Both complete meridian lengths

The new profiles vanish at both endpoints, so their change in length on a mirror side is exactly the change in core arc length. Indeed the arclength of an outer plane parallel differs by the signed accumulated turning multiplied by its fixed radius, and the endpoint tangent angles are unchanged. The two axial endpoints, top reaches and both hard corrections also stay unchanged. If the original axial graph slope is $p$ and its increment is $d$, integrate the stable identity
$
\sqrt{1+(p+d)^2}-\sqrt{1+p^2}
=\frac{d(2p+d)}{\sqrt{1+(p+d)^2}+\sqrt{1+p^2}} .
$
The checker evaluates the difference between the two axes in 1024 height intervals, with the original directed waist semiaxis boxes. At $L=2.14$ the resulting difference in length changes by $[-0.002613355854,0.002008892821]$; at $L=2.16$ it changes by $[-0.001930958151,0.002639145215]$. The previous complete signed lengths therefore remain respectively greater than .01865 and less than −.02042. Continuity leaves at least one exact common-length height, with the full projected rolling certificate valid at every such height. These open sign margins also survive the previously budgeted relative regularization.

## A measured bulk change on the same full shape

Run 48009562129, job 147283920044, used the saved previous geometry and Green field, recomputed the interior adjoint there, and priced the actual new surface on each complete annulus. The selected numerical height is 2.1494070916424635. The signed mirror-length change there is $-3.88\times10^{-18}$ at the computational precision. The geometry and existence of a common-length height above hold independently of this numerical root.

| Measured quantity | Coarse prior | Coarse new | Fine prior | Fine new |
|---|---:|---:|---:|---:|
| Half the two-ended nonconstant trace energy | .00096285415 | .00094324993 | .00091671631 | .00089777610 |
| Full piecewise linear coarea defect | 2.18602170 | 2.07614713 | 1.98829678 | 1.87997367 |

The fine waist and pole second harmonics have magnitudes .00589119360 and .00011151518. The artifact `16144876912` contains 123319435 bytes, SHA-256 `d83f2d2185b45c689327099770bff315fa357e6371d5463866c63bed525b36c0`. For each mesh it retains physical vertices and faces, ordinary six jets, both boundary registrations, the true source parameters, potential, trace load, integral levels and the corresponding left and right faces. A continuous estimate of both Green prices at the true common-length height remains open. The complete common metric still requires both continuous prices to vanish or a controlled fixed-metric realization of the same carrier.
