# R454. Complete closed refinement on the marked full meridian

For the original R395 fixed metric, the exact physical family with Cartesian controls ending in `e296e81f` satisfies
\[
\varepsilon_{\rm child}\le .09025396878028692
< .09037589167571611\le\varepsilon_{\rm start},\qquad
\operatorname{reach}(F_t)\ge .3833,\quad D\le 3.830617167198755.
\]
The two endpoint materials have \(\delta_{\rm mat}>.19300000000663\), including comparison under reflections. In particular \(\operatorname{reach}/D>.10006220\) and \(\delta_{\rm mat}/D>.05038352\). The endpoints have noncongruent images. The time interval is \([0,\pi/2]\). The current global upper bound is above one part per million.

## Physical identity

| Part | SHA-256 |
|---|---|
| Retained 216-piece R443 band | `9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e` |
| Complementary native Cartesian Hermite data | `221df1fa71782a592bcbf515396bbebc73beb8f502bac02b467d4b604b99df91` |
| Common meridian and angle material map, 130 real controls | `30c4e1a54538057bc77cd0623360c052d37df0e40894151fb4fa2002c2c58e77` |
| First Cartesian correction, 14 radial spans and angular order 7 | `2f5019365443595fcc94b39d54247860528f9279568994a66b450bd720de6990` |
| Second Cartesian correction, 22 radial spans and angular order 10 | `e296e81fe300396f76d26549b77dd9f70bf29fa3a6d76daafd8299c5d5de42f5` |

Both new displacements are evaluated at the true arclength and angle in the body frame, then co-rotated. The family uses the inverse of the fixed material map and the prescribed four stationary physical marks. The opposite three charts are obtained by the same original reflection convention. The table read from disk must end with the exact last R443 position, velocity and acceleration record. The corrections and the displacement of the material chart vanish through order two at the cut. The native flat seams have the arc-jet conversion factors \(25\sqrt{2}/4,625/8\), and the inner equator has the reflection factor \(-400/391\). One traverses the genuine complementary arclength through the internal seams. The fields are \(C^2\), including across the cut and all six seams. The common-start lower bound refers to the same finite native field and registration with both extra Cartesian corrections set to zero.

## Whole certificate

Let \(q\) be the original unmarked meridian arclength, \(g(q)\) its squared parallel radius, \(S=\operatorname{diag}(1,g(q))\), and write the true material map as \((q+d,u+b)\). The unmarked target in the old chart is
\[
 T=d(q+d)^2+g(q+d)d(u+b)^2 .
\]
Here each squared differential denotes its symmetric tensor square. The actual field uses both Cartesian groups at \((q,u)\) before the inverse material map is applied. Its induced first form is \(I\). The closed equality at the retained cut and the original antipodal upper charts continue to hold because all new columns vanish there through order two.

The source encloses \(q,g,g_q,g_{qq}\) on all three complementary charts. It integrates the original Volterra equations using outward integer endpoints of denominator \(2^{112}\) and includes the exact original flat and inner-ring cases. Replace \(g(q+d)\) temporarily by \(g(q)+g_q(q)d\) to form \(T_b\). The omitted tensor is bounded in the \(S\) norm by \(\tfrac12\sup |g_{qq}|\,\sup|d|^2\sup\|d(u+b)\|^2_{S^{-1}}\). The bound applies even when the displaced label crosses a native chart seam. The first derivative of \(g\) agrees at the true arclength seam and the piecewise second derivatives are bounded.

For each sign \(s=\pm1\) and \(a=.0899\), evaluate
\[
 S^{-1/2}[s(I-T_b)-a(T_b-S)]S^{-1/2}.
\]
At a fixed meridian point each signed scalar Rayleigh evaluation is a trigonometric polynomial of degree at most 160. The radial graph reaches angular degree 80 in position. The chart terms have lower degree. On 3,072 angles the entire circle is bounded using the factor \([1-(160\pi/3072)^2/2]^{-1}\). At every node, the actual center matrix plus the enclosed radial derivative of that same matrix times the true arclength offset bounds the complete cell. The Taylor error is included with factor \(1+a\). Both signs satisfy the cutoff, so \( -aT\preceq I-T\preceq aT\). The fixed material marks and physical marks contribute independently. The chart comparison has minimum singular value above .6824503, and each mark's derivative is below .000115681 in its native plane. The additional bound is .000353968780287. The angular rotation and antipodal reflection cover every phase of both halves.

| Level | Radial intervals tested | Newly accepted | Still open | Largest newly accepted score |
|---|---:|---:|---:|---:|
| 0 | 176 | 116 | 60 | .089830841250 |
| 1 | 120 | 64 | 56 | .089832497974 |
| 2 | 112 | 112 | 0 | .089160281752 |

The final covered complementary length is exactly \(13273736040497248972947137341947904/2^{112}\). Each open interval was bisected, and its exact two child lengths were checked against the parent length. R443 covers the remaining band on the same finite field. The complete upper bound is 0.09025396878028692.

On the common start, take chart 5, the exact binary64 number \(t=.2187667887667888\), \(u=4513\cdot2\pi/16384\) and phase zero. At this point both Cartesian corrections are absent, and the material registration is still active. The source recomputed the genuine point on 16,384 reference panels per regime. The dyadic Rayleigh vector \((1,-.46484375)\) gives the directed lower bound 0.09037589167571611. Its displaced arclength lies above 1.86762 while its flat seam lies below 1.63083, so the marker terms vanish here.


## Closed embedding, normal tube, and endpoint images

Use the two angular coordinates about the vertical axis and the horizontal circle of radius \(A=69/80\). Write \(P_s=P+sn\) for the oriented normal offset. For \(\rho_s=|(P_s)_{xy}|\), let \(C(s)=P_s\cdot n-A(P_s)_{xy}\cdot n_{xy}/\rho_s\). Set \(J=P_xn_y-P_yn_x\). Then
\[
 C'(s)=1-AJ^2/\rho_s^3 .
\]
On each cell the consumer encloses the six true Cartesian jets in the original coordinates. The inverse material map preserves this image. Time is fully included through rotation, reflection and uniform enclosures of all mark jets wherever their radial support can meet the cell. The oriented unnormalized normal is \(-P_t\times P_u\) on the complementary charts. Two positive definite forms \(I/.3833\pm II\) enclose both principal curvatures. Each entry of \(II\) is enclosed using both its normal dot product and the same dot product after subtracting fixed tangent components. The two enclosures are intersected. The determinant also uses the area identity for \(\det I\). For \(s\le0\), \(C(s)\ge C(0)-.3833\); for \(s\ge0\), bound the same derivative on the full interval or directly enclose \(C(s)\) on the 32 subintervals. The remaining tests enclose \(\rho-.3833\) and \(\max(|P_z|, A-\rho)\).

The first eight angular grids used the usual directed arclength sums. The next calculation revisited only the 91,713 open rectangles. Integrating the same speed \(w\) on a fixed radial panel of width \(h\), the trapezoidal remainder is bounded by \(h^2\operatorname{osc}(w')/8\). Indeed the error is an integral against a linear zero-mean kernel; the integral of its positive part is \(h^2/8\). Intersect this bound with the prior integral enclosure and evaluate the partial first and last reference panels at the real cell endpoints. No physical coordinate or arclength definition changes. At 32,768 angles the sine/cosine nodes use a directed half-step rotation of the earlier nodes with alternating Taylor remainders. Each step also includes the full angular half-width of its cell.

| Full-circle angle count | Newly certified cells | Remaining cells |
|---:|---:|---:|
| 128 | 3543 | 7721 |
| 256 | 12254 | 18630 |
| 512 | 48726 | 25794 |
| 1024 | 75179 | 27997 |
| 2048 | 73311 | 38677 |
| 4096 | 106890 | 47818 |
| 8192 | 136445 | 54827 |
| 16384 | 127595 | 91713 |
| 16384 | 85916 | 5797 |
| 32768 | 23188 | 0 |

Angular reflection halves the circle, so the angular denominator is half the tabulated count. Every new rectangle has the exact radial length and angle fraction inherited from its parent. On the repeated 16,384 grid the existing cell indices and radial endpoints are retained. At the last refinement 5,797 parents yield 23,188 children. The resulting exact covered mass is
\[
 \frac{217476891287506927172765898210474459136}{16384\,2^{112}}
 =\frac{13273736040497248972947137341947904}{2^{112}}.
\]
The minimum across the accepted lower bounds exceeds \(8.36\cdot10^{-8}\) for the simultaneous curvature test, \(4.33954\cdot10^{-6}\) for \(C(s)\), .04503958 for the clearance \(\rho-.3833\), and .41026119 for the ray-exclusion test at \(s=0\). Uniform support excludes the generating circle from every offset. The independently verified zero-offset embedding has \(C(0)>.24793827\) and ray exclusion greater than .40102836.

On the identical retained R443 field the original true receipt `60dd12d68779` gives \(C(0)-.385>.03927827\), \(1-AJ^2/(\rho-.385)^3>.96506106\), and \(\rho-.385>.99745854\). Thus \(C(s)>.04097827\) for \(|s|\le .3833\). The retained equator is the unique positive horizontal reference ray, with the azimuth making one full turn and a transverse meridian. The complementary ray exclusion prevents an extra preimage. The positive local Jacobian of each offset projection follows from \(C(s)>0\) and the two signed curvature inequalities. Its degree stays one throughout the normal interval. Each offset is consequently a graph on the same angular torus. Along each fixed angular ray its radial derivative with respect to \(s\) has positive sign, by the true unit-normal transversality. These graphs are ordered and give the claimed injective closed normal tube, hence reach at least .3833.

The initial diameter bound uses the two actual Cartesian corrections together at the interpolation nodes and bounds their complete second derivatives between nodes. The retained opposite chord is fixed in the registered material labels, giving the stated \(O(3)\)-invariant lower bound. The four marks have distinct Hölder orders. At all eight endpoint incidences the absolute vertical component of the unnormalized surface normal exceeds .10280684, so each mark remains detectable from the image. The entire image is embedded by the preceding proof. A chord between the uniquely identified centers differs between endpoints by more than .10865085903998, giving \(\delta_E>0\).

## Three delivered realizations and reproduction

Each ASCII STL contains 6,120 vertices, 18,360 edges and 12,240 triangular faces. Direct exact integer checks on its emitted decimal coordinates certify closed oriented incidence, Euler characteristic zero, strictly positive angular projection across the facets and one oriented regular-ray preimage. The triangulated realizations are embedded. The three mesh parameterizations use the original charts, which describe the same images under the material diffeomorphism. Material motion is certified on the analytic family above.

| Phase | Bytes | STL SHA-256 |
|---|---:|---|
| \(0\) | 3736652 | `16d71c21c1c2d5fceb7252750c202c6f7644f690d3ab37f61211e23e01c2e7cd` |
| \(\pi/4\) | 3733914 | `87194554f84d3a2cf44514c6b9c92b59eaed1c0bc7d6d103a61835812b240786` |
| \(\pi/2\) | 3742640 | `1586600a77f680c595e7775b7af9020354628ecbd53c98a40f0a4f5ca8df77fb` |

The delivered ZIP has 2,209,844 bytes and SHA-256 `89443db200151d4ebc1ed161bd2733051d51af56bc2436151f29f3879935af16`. The complete metric and initial-size commands are specified in the [marked meridian Gram proof](../notes/2026-12-01-3f95-d2-complete-marked-meridian-gram.md). The physical generator sequence and control counts are in the [Cartesian corrections record](../notes/2026-12-01-3f95-d2-marked-meridian-physical-corrections.md). With the recovered native and band directories and the three verified JSON control records named `chart.json`, `first.json` and `last.json` in `$FIELD`, execute

```sh
node "$S/3f95_short_waist_d2_marked_meridian_normal_tube.cjs" "$FIELD" tube 128 10 8192 "$OUT"
python "$S/3f95_short_waist_d2_marked_meridian_meshes.py" "$FIELD" "$MESHES"
```

The directed tube source is identified by SHA-256 `4b6b3749f08af5f6364512e028a7430f20a3c134d3cd7c875abaa753a5a074fb`. The meridian reference with the optional trapezoidal intersection has SHA-256 `407cfd6d824d1c6aead60694911bf01253ad51815d0ac6e3be378f0bfd673a9d`. Both commands read the same physical field.
