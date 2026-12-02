# A whole initial diameter bound for the mobile-sector family

The unbent rotational core with physical map `a08b298f31846444004d9e5139bd93410955f0e6c66130944d62fe730b1ae69b` and correction archive `f584457a436ac46902203ac8d4cb2cfdb31f4158ac65a3d151204296a3e897b6` has initial diameter between 3.66258524480651 and 3.66738133135046. This improves the own dimensionless curvature threshold of several released-rim descendants. For example the five-time C3 field `3a5348e2e0f6642030216dceee4c9be676c02abaf5eabbbb2e610ac047a745e0` has initial diameter less than 3.67171876221750. Its permissible normal radius can be taken as .36718, with focal ceiling 1/.36718 > 2.72345988. Its independently observed off-grid curvature 2.70858145 lies below this ceiling. A whole-time tube at this radius requires an independent normal-map proof for this physical field.

**The two curved outer charts.** At material time zero the world map is expressed by its fixed radial meridian, the retained native tensor, the fitted shoulder patches and the actual overlay `f584457a…`. The interval reader evaluates the actual Cartesian positions at all corners of a meridian–azimuth partition, and encloses both pure spatial second derivative vectors on each whole rectangle. If their norm bounds are A and B and the coordinate widths are Δv and Δθ, the image on that rectangle lies within

$$
(A\Delta v^2+B\Delta\theta^2)/8
$$

of the convex hull of its four physical vertices. Apply the one-dimensional linear interpolation remainder in v, then in θ at the two v endpoints, and use the nonnegative endpoint weights. The rotating-frame components already represent Cartesian derivatives, so their Euclidean norms are the required world norms. The partition has 100 uniform meridian subdivisions with additional true branch boundaries, and 96 azimuth cells per half-circle. The node reader encloses 46080 positions, including duplicate batch-boundary vertices. Its combined position-enclosure and interpolation error is at most .001627004528. The outward meridian parameter used in its labels equals material x on chart 5 and 1−x on chart 0.

For an initial diameter chord with unit direction w, take the nearest normalized lattice direction n on a cube face with step 1/m. The raw lattice has nearest-point distance ≤√2/(2m). Normalization is 1-Lipschitz on each such face because the intervening vectors have norm at least one. Consequently n·w≥1−1/(4m²). The actual width in direction n is bounded by the directed node width plus twice the combined enclosure error. Dividing by the angular factor bounds the diameter whenever w falls in that direction cell. Adaptive face meshes 6, 12 and 24 tested 507, 628 and 1092 directions, respectively. The remaining direction counts are 140, 216 and zero. The resulting outer-chart diameter upper bound is 3.667381331350452. A vertex pair with upper v=11/25, θ=π and lower v=47/100, θ=0 gives the reported lower bound.

**All remaining points.** On the two inner walls the original signed meridian polynomials enclose the radius and height. On each stationary marked annulus the planar radius is at most 51/50 and the height change from the static sheet is at most 3×10⁻⁶. The fitted shoulders have r=√G and height excursion bounded by v_cut³/30 using the verified √(P/G)≤.1. On the rest of the flat charts the reader encloses the actual position with its native and fitted corrections over the full azimuth. Together these regions have origin radius less than 1.638866227. On the outer charts the convex hull of the enclosed nodes and the interpolation remainder give origin radius less than 1.844749243. Any pair involving the other regions therefore has distance less than 3.483616, below the recorded outer diameter chord.

**Own bounds for the descendants.** For a new map Y with pointwise initial displacement at most H from this actual core, the triangle inequality gives D(Y) ≤ D(core)+2H. The common world warp contributes at most the exact rational

$$
82063791044350421773423438331392041989910435999/58153724815590069439541558887265075200000000000000.
$$

It is less than .001411152790378. Each row below adds its own already certified time-spline displacement to that common warp. Every released field in the table uses the same complete metric `89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178`.

| Physical field | Own additional displacement bound | Own initial diameter upper bound |
|---|---|---:|
| `e6e2a96d50810408540daacbd823e58d59bb289fd8682ae74e873e4a4b8610a5` | 0 | 3.67020363693121 |
| `f54571fbeb74bb16f8f8999bbd9a4763942f7631c2cdc6e01b13526ddb2821e9` | 23662661443269817131/37778931862957161709568 | 3.67145632779760 |
| `8f19e2e234a67b173fa01a50939f93915a8e4b8de478528ee8e178774c59412b` | 75799832619650152603/75557863725914323419136 | 3.67221004179450 |
| `3a5348e2e0f6642030216dceee4c9be676c02abaf5eabbbb2e610ac047a745e0` | 228959259817804858469/302231454903657293676544 | 3.67171876221750 |

The separate strict focal obstruction for 8f19e2e2 uses an actual chord lower bound and still applies with this smaller diameter upper bound. For any subsequent corrected field, use its own pointwise displacement against the common bent seed.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/2f975-closure-sector-core-diameter.py "$native" "$metric" "$a291" /tmp/a291-initial-width.json
```

The consumer SHA-256 is `5cce0e8ae2f4d9b2722c62e1410793f084d20b187a6aa6562c5e2d55b9dc40fe`. The scalar receipt SHA-256 is `c25cb3975893ba94e4e8de8f658bf7bc4d8302d09920660a57c5688385bcb585`.
