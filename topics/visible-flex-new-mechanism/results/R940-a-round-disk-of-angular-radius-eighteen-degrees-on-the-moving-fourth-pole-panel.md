# The fourth spherical panel includes a geodesic disk of angular radius 18 degrees

On the [fourth pole of the moving handle](R940-a-fourth-genuine-spherical-pole-at-the-second-meridian-of-the-moving-three-pole-handle.md) there is one rigidly moving spherical panel of area greater than **.7258**, including a genuine round disk of intrinsic radius \(.9\pi/10\). The sphere and its own cylindrical stem add more than **.7368** units of exact common-metric material beyond the previously certified area-1.854 wing. The panel retains the entire angular neighborhood of the axial pole. The larger geodesic disk is centered off axis. Both orders of rolling centers at radius **.87** were checked over every pitch against the entire original screw, its full sweeping tongue, all three earlier polar regions and the polar return. The initial mixed inward-center diameter is below 6.910324.

## Spherical material and its area

Use the same centered vertex \(p_h\), cylinder axis \(E_h\), terminal height .82 and spherical radius .9. In the moving rigid frame let \(\theta_c(h)\) be the planar normal angle of the point at material arclength 5.32. This is the midpoint angle on the certified circular outlet. Measure longitude relative to \(\theta_c(h)\). Thus both the angular aperture and the material coordinate on the sphere are fixed throughout the motion. Let \(\beta\) be latitude above the equator of this sphere.

| Latitude in degrees | Retained longitude on either side of the center |
|---|---:|
| 0 through 5 | \(.025/.9\) radians |
| 5 through 10 | \(5^\circ\) |
| 10 through 20 | \(10^\circ\) |
| 20 through 30 | \(20^\circ\) |
| 30 through 35 | \(30^\circ\) |
| 35 through 45 | \(35^\circ\) |
| 45 through 60 | \(42^\circ\) |
| 60 through 89.5 | \(50^\circ\) |
| 89.5 through 90 | all longitudes |

With \(\lambda_j\) the total longitude width of a row, the sphere area is \(.9^2\sum_j\lambda_j(\sin\beta_{j+1}-\sin\beta_j)>.72590418\). The stem has area \(.05(.82-.60)=.011\). Smooth the corners of the material boundary inward on arbitrarily small neighborhoods. Both area inequalities retain strict slack.

The spherical disk of angular radius \(18^\circ\) centered at \((\theta-\theta_c,\beta)=(0,55^\circ)\) has latitude between \(37^\circ\) and \(73^\circ\). Its longitude has absolute value at most \(\arcsin(\sin18^\circ/\cos55^\circ)<33^\circ\), as follows by minimizing angular distance from the center to a meridian. The retained panel has angular half-width at least \(35^\circ\) throughout those latitudes. Thus the entire disk is present, with positive margin to its physical boundary.

## Both center orders, including the original cylinder

The original narrow outlet and the axial polar disk retain their [previous verification](R940-a-fourth-genuine-spherical-pole-at-the-second-meridian-of-the-moving-three-pole-handle.md). For the new off-axis portions, an inward center on the sphere has projected distance at most \(.03\cos\beta\) from \(p_h\in K_h\), where \(K_h\) is the plane convex core. An exterior center of the old cylinder has projected distance \(1.77\) from \(K_h\). Hence their separation is at least \(1.77-.03\cos5^\circ>1.74\).

In the other order the sphere exterior center has planar projection \(q\) and height \(z=.82+1.77\sin\beta\); the old cylinder inward centers have planar projections in \(K_h+.03\overline B\) and heights at most .60. For each unit planar direction \(u\) a lower bound on the squared distance is
\[
 (z-.60)^2+\max\{0,q\cdot u-h_{K_h}(u)-.03\}^2.
\]
The interval checker uses 128 candidate directions and the true upper support values on the two active convex profiles, interpolated with the original Minkowski weight. The choice of a direction may use box midpoints; its price uses the full interval. Longitude and latitude cells in this self-comparison have size at most half a degree. The cover took **206 visits and 115 accepted clock intervals**, with minimum lower bound greater than **1.74004252**. The small continuing stem above .60 has the same center vertex as the spherical panel. For any two of its rays the spherical center and its continuation on the stem have horizontal and axial components of the form \(p_h+(a\pm R)n+zE_h\); increasing axial separation away from the equator only increases distance. At the equator the two radii differ by \(2R\). More explicitly the sphere-to-stem squared separation is bounded below by \((l_1\cos\beta-l_2)^2+(l_1\sin\beta)^2\ge(l_1-l_2)^2\) for \(l_1,l_2\) equal to .03 and 1.77 in either order. All added sphere points belong to one radius-.9 sphere. The local smooth shoulder and global strict separation therefore preserve radius .87 under the same preparation of the stem as before.

The [panel driver](../scripts/r940_a_positive_area_cylindrical_extension_of_the_second_complete_material_meridian.js) accepts `wide-fixed`, `wide-screw` and `wide-self`, each followed by a clock group from 0 through 23. The [relative-frame evaluator](../scripts/r940_price_every_convex_crosscut_pose_against_the_three_complete_polar_materials.js) encloses the enlarged spherical sectors before rotating them to the old physical frames. Against the screw and its entire .805-wide tongue the 3,072 old latitude cells, each with 16 quadrature subdivisions, gave **574 visits, 299 accepted clock intervals, zero unresolved**. The two distance bounds were **1.740175** and **1.74001041**, with initial mixed inward diameter below **6.905726**. Against the earlier three-pole return and the older waist the result was **108 visits, 66 accepted clock intervals, zero unresolved**; both distances exceed **1.74001204** and **1.8169079**, and the initial mixed inward diameter is below **6.910324**. These are tests of the enlarged fourth panel. The remaining old-latitude tests on the full second meridian and the two positive-thickness disk completions have their own entries in the gap list.
