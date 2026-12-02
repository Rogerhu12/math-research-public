# All-time tube inequalities on the two moving shoulders of the five-time C3 field

The field `8f19e2e234a67b173fa01a50939f93915a8e4b8de478528ee8e178774c59412b`, with complete fixed metric `89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178` and archive `6c3f9108bed600aaceb4d616ae9aff562477bb9f0c1734f4fd19a1ff35d2a32f`, passes the R398 tube inequalities on both entire moving shoulder patches at radius 37/100. This radius exceeds one tenth of its own certified initial diameter upper bound 3.699551878. The calculation covers the azimuth circle, the time interval 0≤h≤π/3 and both fitted radial intervals 0≤v≤1379227385882213/2814749767106560. A separate point test on the outer wall, recorded below, excludes the full-field reach requirement.

| Test on both moving patches | Certified lower bound |
|---|---:|
| Both signed Sylvester first minors and determinants for (100/37)I±II | .01867784916 |
| Outward star support minus .370 | .81277572825 |
| 2 minus the offset ordering quantity | 1.99999590292 |
| Cylindrical radius minus .370 | .64999557516 |
| Co-rotating first coordinate minus 69/80 | .15749557516 |

**Physical map.** The seed is e6e2a96d, obtained by applying the three-sector world-fixed ambient bend to the moving a291bb15 surface. On each fitted shoulder the pre-bend meridian is r=√G(v) with signed height ±z(v), where z′=v²√(P/G). The shared positive primitive starts at the static sheet level. Checking √(P/G)≤.1 on every radial cell bounds its increase by v_cut³/30. In the co-rotating orthonormal frame at the actual azimuth, angular derivatives are Cartesian world derivatives. In meridian coordinate v the six pre-warp slots are

$$
(r,0,\pm z),\quad (r',0,\pm z'),\quad (0,r,0),\quad
(r'',0,\pm z''),\quad (0,r',0),\quad (-r,0,0).
$$

Apply the directed chain rule to the sector map at the true laboratory angle β=θ+h. The C3 descendant adds a physical spline tensor after this bend. Its two independent spatial phases include both cosine and sine controls, with a signed pairing of Cartesian harmonics determined by k modulo 3. The five time coefficients are multiplied by 1, cos(3h), sin(3h), cos(6h), sin(6h). On each time interval the proof computes a correctly quadrant-reduced midpoint enclosure and enlarges it by the maximum argument change. The signed control packing only copies the actual floating values or their negatives. No refit of the spline or of the reference metric takes place.

The coefficients use the original normalized active meridian length q. On the lower fitted shoulder q=(v/10)/L, and on the upper q=1−(v/10)/L. Each nonzero time fiber uses the actual degree-five meridian spline with triple equatorial knot, the model’s active control mask and three zero-padded endpoint controls. Its value, first derivative and second derivative are enclosed by conversion to Bernstein control polygons and radial interval restriction. The reader adds the resulting six vector slots in the frame at θ+h, then computes both forms and the R398 inequalities directly on their sum. The proof uses a Cartesian spatial derivative at fixed material time. The time dependence enters all five fibers as well as the laboratory angle in the warp.

Each half-azimuth has 96 cells, each side has 48 radial cells and the time axis has 8 cells. All 147456 closed product cells passed, including their edges. The four material marks and the entire two inner walls have identical two-jets to the certified sector seed for every phase. Indeed charts 2 and 3 have no added controls; on the marked parts of charts 1 and 4 the q mask excludes the perturbation, with three clamped zero endpoint controls at its boundary. Their previous bounds allow the radius increase from .36976 to .370: the ordering quantity scales by at most [(.430457528−.36976)/(.430457528−.370)]³<1.013, and curvature ≤2.597059881, support >.404341756 and cylindrical radius >.430457528 there. The earlier shoulder bounds for e6e2a96d supplied no active-shoulder inequalities for the five-time field.

The D3 and two-time C3 readers use the same control consumer. A separate two-time check used a111576b at four outer-wall meridian values, 48 angular points and five phases. All 17280 nonzero coordinate differences between its actual six-slot evaluator and the seed were inside the directed fiber intervals. The largest tested component had absolute value .30802305454; the widest interval measured 3.436×10⁻⁷. This numerical check supplements the signed packing and actual radial/time interval construction.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python scripts/2f975-closure-moving-shoulder-tube.py "$native" "$metric" "$a291" "$five_step2" /tmp/moving-shoulders.json --kind c3-five
```

The scalar receipt SHA-256 is `871111d0dbd7287d6ab84c383513a44ae4426f996a338339a452998bbe44885b`. The moving-shoulder source has SHA-256 `81a4b5470776aed79dffb1a95b6fdeb4fe3ed2c748b3d87f701ff62824f60450` and the signed fiber consumer has SHA-256 `993bb6c5655a7848874164ca2c1c3f358e6544fc191300aed1c1508e9b48f093`.

**Full-field focal obstruction.** The local shoulder certificate remains valid, but this physical field violates the requested whole-time reach ratio. The two initial material points (chart, x, θ/(2π)) = (0,11217/20000,1/6) and (5,46903/100000,2/3) have a directed chord enclosure [3.6625875522531834,3.6625882762918396]. On chart 5 at x=2444761/50000000, θ/(2π)=40511/200000 and h/(2π)=20383/200000, the largest absolute principal curvature belongs to [2.7334502486897074,2.7334560088448003]. Both intervals use this exact physical field and the laboratory azimuth θ+h. Their directed product has lower endpoint 10.011500855554289. The focal bound on reach and the initial-diameter chord therefore give inf_h reach(X_h)/D < 0.1 for this field. The separate relative Gram observation on chart 0 at x=19488657/20000000, θ/(2π)=74567/500000, h/(2π)=1/6 belongs to [.00040976613072628694,.00041004577238333204]. The fixed reference is unchanged throughout these evaluations.

```sh
OPENBLAS_NUM_THREADS=1 python scripts/2026-12-02-2f975-fixed-c3-curvature-diameter-point.py "$native" "$metric" "$a291" "$five_step2" /tmp/8f19-own-focal.json --arc 16384
```

The point verifier has source SHA-256 `acb1becb0ccfcabc1ff99bb61bf36ede2ef9637f2e2ecd2c09765793e8089662`. A separate sign/parameter check on the two fitted shoulders compared the physical five-time six-slot evaluator against the independently packed full physical interval map at three meridian radii on each side, 24 angular points and five phases. All 12960 components lay inside their directed intervals with zero added tolerance. The upper radial chart derivative was scaled by −.1/flat and the lower by +.1/flat, including the squared scale in the two-meridian derivative.
