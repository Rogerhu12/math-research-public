# Nine rotated wide rolling-center surfaces retain their two hard collars and six later frames have a positive-side ball penetration

**Computed.** The initial body is the previously diameter-bounded ring-23 sphere with $r_0=0.30$, $S=1.10$, $h=0.69$ and pole height $1.44$. The terminal upper polar disk has $h=1$, height $1.38$, and a Euclidean rotation of $-0.25$ radians relative to the lower shoulder. The physical yaw is $-0.25t^2(3-2t)$. The entire shoulder, polar patch and actual hard openings are retained. The upper disk keeps the round material metric with radius $S$. The complete auxiliary receiving body is trimmed at the true opening. The fixed metric for the two-coordinate registration is the actual induced tensor of the initial material map.

Each center section has support $H(Z,\phi)$. At each physical height the three source sections are the original section and its rotations through the instantaneous upper-cap yaw and $\pi/2$. Their nonnegative radial quintic spline coefficients have total between $0.82$ and $1.18$. The first and last three controls select the original and genuinely rotated donors respectively. Outside the working interval the exact donors are retained. The measured outer surface is $X=C+0.30N_C$. For the section curvature radius $\rho=H+H_{\phi\phi}$ the same nonnegative combination applies at each $Z$. Two further compact material fields change the actual registration in the fixed orbit chart.

For the area calculation write $p=H_Z$, $b=H_{Z\phi}$, $a=\sqrt{1+p^2}$ and $q=p/a$. Angular integration by parts on each closed latitude gives the free-band plus upper-cap formula
$$
 A=A_{\rm cap}
 +\int\!\left[aH-H_\phi qb+r_0(1+p\arctan p)\right]dZ\,d\phi
 -r_0\left[\int\!\left(H\arctan p-H_\phi b/a^2+r_0q\right)d\phi\right]_{Z_l}^{Z_r}.
$$
The cap integral covers the outer patch above the actual rolling-center cut. Rotation preserves its area. The lower part through the shoulder stays fixed as a physical area term. The two shells therefore have the same full closed-surface area exactly when their half areas in this formula agree. The working and finer angular cubatures use 100 and 139 longitudes, three and five Gauss nodes per common radial cell. Independent boundary integrations use 1080 and 1537 angles. The initial half-area totals are 8.4432332902 and 8.4431855734.

| Time | Accepted updates | Smallest center curvature | Smallest outer curvature | Fine half-area difference | $+0.30$ penetration | Fine material spectrum |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | -1.6674519 | -3.336476 | 0.0000000 | -0.00000039 | 1.000000, 1.000000 |
| 0.125 | 1 | -1.6469735 | -3.255480 | 0.0102256 | -0.00018422 | 0.722220, 1.337503 |
| 0.25 | 2 | -1.6339950 | -3.205159 | 0.0091780 | -0.00004615 | 0.586721, 1.675981 |
| 0.375 | 2 | -1.7385913 | -3.634007 | 0.0083544 | 0.00010967 | 0.461006, 1.980224 |
| 0.5 | 2 | -2.0371130 | -5.238597 | -0.0000338 | 0.00470033 | 0.424267, 2.342727 |
| 0.625 | 2 | -2.1368834 | -5.953399 | -0.0151462 | 0.00779306 | 0.383773, 2.724778 |
| 0.75 | 2 | -2.2808816 | -7.224026 | -0.0346978 | 0.01867508 | 0.406120, 3.009390 |
| 0.875 | 2 | -2.4050316 | -8.635955 | -0.0362055 | 0.02592350 | 0.404463, 3.256030 |
| 1 | 3 | -2.3938343 | -8.493301 | -0.0355619 | 0.02312672 | 0.352475, 3.162012 |

The center target is $S_C\succeq-I/0.599$. Each update coupled the actual center-curvature constraint, the complete area variation and both relative material eigenvalues. The outer spectrum is evaluated independently from the center shape operator by $k\mapsto k/(1+0.30k)$. The curvature and area columns above use the finer angular cubature, also inspected during line selection. The signed-ball values use a separate 54 by 87 free net and hard cloud. Its negative-side signed penetration is strictly negative at all nine times. Both members of every positive-side contact in the last six frames lie in the free domain. In the terminal frame the recorded contact is between $(-0.781538,-0.381968,0.479795)$ and $(-0.724984,-0.486683,0.626340)$. Material metrics were separately evaluated on two radial/periodic grids with 27 and 43 angles. The maximum observed hard two-jet difference over both grids and all frames was below $6.9\,10^{-9}$. The analytic locking of the end rows and the actual numerical donor comparisons are distinct checks.

The original diameter estimate $D_0<2.979086$ is preserved at time zero. The terminal curvature and ordered-ball violations persist after the accepted physical and material updates. The computed finite-time registration has not supplied a common metric at one part per million or a complete positive reach bound.

[Source](../scripts/r939_rotate_the_whole_upper_wide_center_donor_and_fit_positive_horizontal_sections_to_the_two_true_principal_curvatures_area_and_registered_metric.py) · [configuration](../computations/fit_a_genuinely_rotated_wide_center_donor_to_the_signed_curvature_area_and_two_material_metric_columns_20261205.json) · [initial diameter and widths](../results/R939-the-enlarged-wide-rolling-sphere-has-an-initial-diameter-below-2-point-98-and-its-two-initial-material-mirror-arcs-have-different-lengths.md) · [run 47525513331](https://github.com/Rogerhu12/math-research-public/actions/runs/47525513331) · job 145691078280. Source blob `4e80b0b5f73b294e72f0dd67125d2b69240ea3d0`. Artifact 15934488749 is 10567162 bytes, SHA-256 `a094f0c93f444cd76555c50854cf318a26c0b137ee63615e97b7b4a2d2c19c1b`. The summary is 33809 bytes, SHA-256 `5178d8eb07903b6b649b913ae005ad7002bb7da503e6bc386853ea0e72c903f2`. All nine center coefficients, both actual material nets and the independent physical clouds are archived. The earlier binding-only attempt 47525427261 stopped before computing a surface.
