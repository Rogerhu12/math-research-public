# Two smaller Enneper donors with complete free caps

For $q=43/40$ and $11/10$, there are complete numerical initial spheres with positive thickness margin, compatible physical ball obstacles on opposite sides of the entire hard disk, and a single material chart for each entire closing cap. The two weak axial material distances exceed their terminal chords. Other, oblique label pairs take shorter routes through the actual cap. The measured initial metrics therefore require a change for the prescribed motion.

| Material radius $q$ | Finite centers | Initial diameter bound | Full finite-envelope radius | Radius margin over $D/10$ | Both weak route lower bounds | Weak chord at $t=.70$ |
|---|---:|---:|---:|---:|---:|---:|
| $1.075$ | 31,305 | 4.265709 | .479512 | .052941 | 2.949004441396 | $<2.943453$ |
| $1.10$ | 37,628 | 4.416193 | .478283 | .036663 | 3.053363184328 | $<3.050584$ |

The diameter and full finite-envelope radius in this table are floating all-cell computations. The reference topology computation gives one surface component, zero first Betti number and zero enclosed voids at both resolutions for each shape. The path lower bounds and terminal chord upper bounds use directed estimates for the actual source geometry, with a physical center tolerance reserved in the finite ring estimates. Their interpretation for the true hard-open-patch problem uses the exact Enneper source and the associated signed ball constraints.

### Initial body and hard part

Write $z=p e^{iu}$. The initial patch is
$$F(z)=\left(z-\overline z^3/3,\ \Re z^2\right),\quad
N(z)=(-2p\cos u,2p\sin u,1-p^2)/(1+p^2),$$
with the first component read as two Cartesian coordinates, and $p\le q$. All curves, convex-center enclosures and material budgets were recomputed at each new $q$. The time-dependent hard data are $R_z(-t)F(e^{it}z)$ for $0\le t\le .70$. The closing disk has no fixed lower receiver or prescribed pole. In the stored field its material radius derivative is $\partial_s$, where $s=p+p^3/3$.

With $R=.50$, the true hard inward centers are $F-RN$. A finite new family of solid-ball centers is chosen below the disk and reflected to the exterior via $J(x,y,z)=(y,x,-z)$. Every extra inside center clears both the entire upper exterior and the reflected obstacle disks. The construction first certifies all cells of the new hard disk, then prices full material routes of the actual new obstacles. After that it solves the global Delaunay-cell gradient problem for several actual source configurations. The independent refinement uses 88 radial intervals and 256 angles on the hard disk. The finite Delaunay calculations record their small generic displacements and do not yet constitute a continuity argument for the full continuum of hard zero jets. [Physical source](../scripts/r940_construct_two_smaller_free_Enneper_caps_with_both_signed_path_obstacles_and_active_admissible_interior_centers.py) · [Two-obstacle argument](R940-one-signed-pair-of-solid-obstacles-forces-both-weak-material-distances-on-the-free-cap-of-the-large-Enneper-disk.md)

### Complete world and material charts

For $q=1.075$, 13,418 projected surface stations and 26,832 surface triangles describe the entire initial zero set. For $q=1.10$, the corresponding counts are 14,198 and 28,392. Additional hard stations identify the true material labels. The maximum sampled scalar residual is $1.53\times10^{-15}$ or less, with the oracle's separate primal-dual gap below $5.0\times10^{-16}$. Each free side was trimmed at the actual hard radius and developed with positive barycentric weights. At 43-bit dyadic coordinates every free triangle has strictly signed area and the polygonal boundary is strictly convex.

| $q$ | Free triangles | Cyclic rim vertices | Maximum interpolated cut displacement from exact hard target |
|---|---:|---:|---:|
| 1.075 | 21,231 | 577 | .001840 |
| 1.10 | 22,398 | 606 | .001880 |

The array `mesh_xyz[ring]` is the interpolated physical cut of the projected surface mesh. The separately stored `ring_target_six` and `boundary_six` evaluate the analytic hard patch at the registered material angles. They have the order $F,F_s,F_u,F_{ss},F_{su},F_{uu}$. The chart supplies a whole-domain numerical reference and exact target jets for subsequent fits. An actual $C^2$ joining surface must still meet those targets. [World field and chart implementation](../scripts/r940_extract_two_whole_free_Enneper_caps_with_positive_thickness_margin_and_preserve_the_material_paths_and_disk_coordinates.py)

### The oblique routes

On every complete finite sphere, compare 321 upper material labels over the interval $[0,.70]$ against graph routes through the actual projected zero set. Edge costs are $2r\arcsin(d/(2r))$ with a conservative decrement from the computed global finite radius. Each path keeps its ordered physical stations and the oracle reports. These numerical path prices depend on the measured finite reach and the finite realization of the continuous hard data.

For $q=1.075$, the material bearings $13\pi/32$ and $51\pi/32$ have a 29-station route of length $2.53415476$, while their terminal chord is $2.85433953$. The route crosses near $(1.17774,.00680,-1.46060)$, more than one length unit from the nearest sampled hard point. At $q=1.10$ the worst sampled pair has a 24-station initial route $2.64536863$ against terminal chord $3.00959685$. The positive thickness margins and the two protected axial pairs survive these oblique failures. Overall there are 48 and 53 sampled pairs with an excess of more than .008 respectively. Substantial positive signed length response occurs on both lower side flanks, particularly near $|x|=.8$, $|y|=.7$, $z=-1.4$. [Physical route-load calculation](../scripts/r940_locate_the_new_oblique_material_shortcuts_on_both_complete_Enneper_spheres_and_test_their_actual_intermediate_sections.py)

The initial centers are in run 47768874840. The $q=1.075$ archive is 16037801098, SHA-256 `d00cabc583559b5f433ba0e81485406a65f207f534a44849295d0acbc09f8f40`. The $q=1.10$ archive is 16036639509, SHA-256 `9b529759443b7cf5ec8637acf648a694f58d18529f1e43e6708dc4e3bcae1e22`. [Initial-body run](https://github.com/Rogerhu12/math-research-public/actions/runs/47768874840)

The whole $q=1.075$ world and material chart is in run 47769332293, job 146461773460, archive 16036729850, SHA-256 `8ffe32eae9fd99e287c1fc506733d33e3ac933d86319c11be1535b2a050cf7b7`. The $q=1.10$ archive is 16037618206, SHA-256 `958260ab8ed7fcf338b5497cd9e9835f9068a30015936cd06048cbca2151c7fd`. The full zero-set data and the whole free-side chart are separate NPZ members. [Complete world and charts](https://github.com/Rogerhu12/math-research-public/actions/runs/47769332293)
