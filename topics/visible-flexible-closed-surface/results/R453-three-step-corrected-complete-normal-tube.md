# R453. A three-step corrected waist has a full normal tube at its own initial diameter

For every phase $h$ of the actual closed torus family `56068180`, the two-sided reach is at least $367/1000$. For the diameter $D$ of its initial image and the unrestricted orthogonal registration of its material labels,
$$
D\le3.6685086914405443,\qquad
\frac{\operatorname{reach}(X_h)}{D}>.10004065,\qquad
\frac{\delta_{\rm mat}}{D}>.05091816,\qquad \delta_E>0 .
$$
The frozen complete metric is the actual initial first fundamental form $g_*=X_0^*\delta$. The complete relative strain of this field on $g_*$ lies between $.0039060547805734$ and $.0048320357126238$. The three bounds obtained during the computation are recorded below. The field exceeds the $10^{-6}$ threshold. Convergence under refinement of this fixed metric remains open.

## The physical field and its fixed metric

| Object | SHA-256 |
| --- | --- |
| Complete R452 parent | `0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad` |
| Four-step exterior coefficients | `8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a` |
| Exterior archive | `ad723dcf526ca963ad34e5c0d4090e916e42d93f0922e2bdd4dc40d4446d13e0` |
| Parent reference manifest | `2416877783d4f22116c0a7aa5e58bd174e5070bcc38579c7fc00b902e44df3ea` |
| Actual complete correction coefficients | `6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b` |
| Actual correction archive | `bdd15e2baa605206c9b9285f0998a571ae6bbe490cdd6821b4118987f5634e90` |
| Resulting complete family | `56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e` |
| Frozen induced initial metric | `03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8` |

Add to the closed [R452 parent](R452-fitted-four-step-waist-complete-normal-tube.md) the Cartesian displacement obtained by rotating its vector Fourier series through $h$ and evaluating that series at $\phi=u-h$. Its radial basis is the 12-span periodic cardinal quintic in the full normalized meridian arclength $q$. The nine angular modes use sine and cosine in all three Cartesian directions as well as a constant. All three Legendre time slots of degrees $0,1,2$ are present. The $2{,}052$ unknowns range over all six charts. In particular all four Frenet disks receive the same complete correction at their true material coordinates. The global $q$ and periodic angular and time bases preserve the material seams to order two.

The three actual discovery steps selected `7eb01500`, `ffd6d729`, and then `6c751f8e`. They reduced the finite residual comparing each time to the candidate's own initial form, using the parent's old metric as a scale. Freezing $g_*$ took place after these steps. The largest measured final peak on the three grids was $.003945964638481835$. The earlier [full initial metric and diameter calculation](../notes/2026-12-01-3f95-r262-actual-three-step-r447-diameter.md) rigorously gave
$$
 .7959661018438684\,g_{\rm old}\le g_*\le1.2272717964759067\,g_{\rm old}.
$$
It bounded the true initial radius on the four active charts after summing the native and selected Cartesian positions in the same frame on 1,536,000 closed cells. Its separate bound on all remaining charts gives the displayed diameter. The current run reproduced the same archive, coefficients, reference, physical family and induced metric before consuming that result.

## Six spatial derivatives and the full angular and temporal domain

At each point write $p=X$, $V=X_v$, $U=X_u$, $A=X_{vv}$, $M=X_{vu}$, $L=X_{uu}$ in a common orthonormal reporting frame. Four pieces use the actual two outer walls and the two active flat annuli of R452, including the original shooting solution, the cooriented correction, and the trained exterior spline. Two further pieces use the original inner walls. The remaining two pieces are the entire upper and lower planar collars from $r=1$ to $1.02$, including the four replacements. This gives eight parameter pieces for the six charts. Each covers $0\le v\le1$, both half-circles of $\phi$, and every time $0\le h/H\le1$.

On either marked collar the Cartesian displacement from the reporting plane is below $.0000033$, its first derivative norm is below $.000696$, and its second derivative norm is below $.431$. The transition bounds are those of R447. For a core of radius $.0031$, the native curvature bound $.045$ and the R446 bounds $|b|<5.666\,10^{-9},\ |Db|<.000116,\ |D^2b|<.135208,\ |D^2n|<7913.383$ give first derivative difference below $.000256$ and second derivative norm below $.181$, including $2|Db||Dn|+|b||D^2n|$. The angular and mixed derivatives include all derivatives of the polar basis. These estimates keep the true local mark at every phase.

On each temporal interval the exact binary control values are transformed to rational Bernstein controls of the restricted Legendre polynomials. On an intersected periodic radial span the order-$d$ derivative controls are $12^d\Delta^d c$ with degree $5-d$. At its rational midpoint the nonnegative cardinal weights sum to one. Multiplying the bound on the next derivative controls by the half-width encloses the derivative throughout the closed span. Each meridian primitive uses the directed composite integration and the true unfinished end-cell speed. For the curved pieces the signed $q_v$ and $q_{vv}$ are obtained from the speed and its derivative. The contact with the piecewise meridian at $v=.045$ includes both formulas. The padding covers the exact rational and literal binary constants in the mathematical arclength definition.

The resulting Cartesian correction contributes the derivatives $c_q q_v$ and $c_{qq}q_v^2+c_q q_{vv}$, the true angular derivatives, and their mixed derivative. Its six vectors are added to the six native vectors at the same relative azimuth before any quadratic form is bounded. All ordinary interval operations use outward endpoints. The run also checked 84 actual small boxes through the independent $2^{-128}$ implementation of the native packet, the full relative-azimuth correction, and the generic normal predicates. All 84 passed.

## Full normal tube

Let $a=69/80$, $r=367/1000$, $\rho=|p_{xy}|$, $W(p)=(\rho-a)e_\rho+ze_z$, and $n$ the true outward unit normal. Its orientation in the local parameter is $-\operatorname{sgn}(dx/dv)(V\times U)/|V\times U|$ with $x$ increasing along the global material meridian. The whole cover checked
$$
 I+r\,II\succ0,\qquad I-r\,II\succ0,\qquad
 \rho>r,\qquad W(p)\cdot n>r,\qquad
 \frac{a(p_x n_y-p_y n_x)^2}{(\rho-r)^3}<2 .
$$
Here $I=(E,F;F,G)$ and $II=(\ell,m;m,k)$. Each signed matrix can be certified by its two diagonals and determinant. An equivalent lower-bound evaluation uses the two diagonal minima and $\det I+r^2\det II-r|G\ell+Ek-2Fm|$, with $\det I=|V\times U|^2$. The program uses the better of the two rigorous tests.

Only unresolved closed boxes are split into two children in each of the three parameters. The second angular column counts cells on **one** half-circle.

| Radial divisions | Angular divisions per half | Time divisions | Newly certified leaves | Unresolved |
| ---: | ---: | ---: | ---: | ---: |
| 1,000 | 192 | 4 | 11,895,394 | 392,606 |
| 2,000 | 384 | 8 | 2,788,855 | 351,993 |
| 4,000 | 768 | 16 | 2,122,780 | 693,164 |
| 8,000 | 1,536 | 32 | 5,018,012 | 527,300 |
| 16,000 | 3,072 | 64 | 4,218,400 | 0 |

Each row after the first contains exactly eight times the preceding unresolved count. The 28,008,504 tests yielded 26,043,441 terminal certified leaves. Their total rational parameter mass is exactly 16, one for each of eight pieces and each of its two half-circles. The all-time displacement from the R452 parent is at most $.0286017243704817$, obtained from the physical Bernstein and angular controls of this field.

For $|s|\le r$, the principal curvature bounds give regular $p_s=p+sn$ with the same outward normal. Write $J=p_xn_y-p_yn_x$ and $\rho_s=|(p_s)_{xy}|$. Then
$$
 \frac{d}{ds}\bigl(W(p_s)\cdot n\bigr)=1-aJ^2/\rho_s^3 .
$$
Since $\rho_s\ge\rho-r$, this derivative lies in $[-1,1]$ and $W(p_s)\cdot n>0$. The projection to the two angles $(\arg(x+iy),\arg(\rho-a+iz))$ is a local diffeomorphism. At $s=0$ its degree agrees with R452 because the straight homotopy moves points by at most $.028602$, and the parent stays more than $.4304575$ from the axis and more than $.37999085865$ from the generating circle. The degree has absolute value one for every offset. Every projection is a one-sheeted covering of the angular torus. Along a fixed angular fiber with radial unit direction $\omega$, the radial coordinate of its unique offset point has derivative $1/(n\cdot\omega)>0$ with respect to $s$. Offsets are pairwise disjoint and each is embedded. Closest points of a compact smooth surface lie on its normal lines, which proves the reach bound.

## Material motion and image motion

Use the six actual material labels at the outer equator $u=j\pi/3$. At $q=0$ the periodic quintic weights for this correction are $(1,26,66,26,1,0)/120$. At the two phase endpoints its time coefficients use $\sum_\ell(-1)^\ell c_\ell$ and $\sum_\ell c_\ell$. The native equator and this correction are both evaluated with their genuine rotated Cartesian modes. A derivative bound covers the possible roundoff of the binary endpoint $H$ relative to $\pi/3$.

For a triple, center its three position vectors and take their root mean square length. Translation drops out and every element of $O(3)$ preserves this length. The absolute difference of the endpoint lengths is a lower bound for the greatest material displacement under any single Euclidean alignment, by the reverse triangle inequality on the centered triples. The directed evaluation of labels $(0,2,4)$ yielded
$$
 \delta_{\rm mat}\ \ge\ \frac{186793742596199075802507}{10^{24}}.
$$
The four distinct Hölder exponents of the marked points persist on every phase of this same field. All six distinguished endpoint chord changes are separated from zero, with the smallest lower bound exceeding $.00007187$. The endpoint images are embedded, so these chord changes exclude every Euclidean congruence, including reflections. Compactness of $O(3)$ and boundedness of translations for converging compact images imply $\delta_E>0$. A [separate projection argument](../notes/2026-12-01-3f95-r262-6c751-all-phase-embedding-and-image-motion.md) already proves embedding without the curvature calculation.

## Reproduction and scope

The full run is `46610531263`, job `142514316089`. Its complete decoded log has SHA-256 `9cc000a75759a300aa776f874f4023afa2e71e956072d0533449f0e5198fcbc1`. The workflow commit is `c646f006aad719a7b0fa94c9371b605f4642a0a0` and the science and driver tree is `f0de99f0964bd7889e7d3b4cc68cc4173b94c0d7`. From that tree the driver first reconstructs the 16-span exterior and all three actual common-metric discovery steps, then runs the material and shape consumers on the current archive. The main invocations after that reconstruction are

```sh
python scripts/3f95_r262_r447_candidate_material.py \
  --exterior "$exterior" --candidate "$candidate"
python scripts/3f95_r262_r447_candidate_normal_tube.py \
  --factory scripts/3f95_root_r447_complete_family.py \
  --exterior "$exterior" --reference "$reference" --candidate "$candidate" \
  --rad 1000 --angles 192 --time 4 --arc 16000 --levels 5
```

The complete normal-tube reader has SHA-256 `3dfdcda6180ab88e0520654019aa55eea37e845b73c0869f2ce860d97b277db0`. The six-label reader has SHA-256 `6310898480d250a69b3dea502cc4487c2cc5775bf5acb86bada69abd7a88335f`. The independent initial diameter, full-rank and four-mark computation was run `46607881990`, job `142505202147`, log SHA-256 `8359e7fba3e033bd1a17a9ab8f88574d383152e5d8398fe233de27a08e0b7297`. The pair of completed computations identifies one field. The normal-tube and material estimates apply to that field over the complete phase interval. Future positions obtained by optimizing for its frozen metric require their own geometric estimates.

## Complete strain on the frozen initial metric

For these same coefficients and the same complete frozen $g_*=$ `03bc2d7e…`, a subsequent operator comparison gives
$$0.0034420002596136\ \le\ \max_{v,u,h}\|I_h-g_*\|_{g_*}
\ \le\ 0.0074871665376451.$$
The earlier upper bound $0.5493208118865647$ and the new interval refer to the unchanged family above. At fixed rotating longitude the physical Gram entries have time degree four. At fixed material longitude the initial form instead has a shifted angular argument. A six-node time interpolant, an outward sixth-derivative remainder for this shift, and all-angle trigonometric norming give the complete time and angle bounds. Radial mean-value bounds include all second physical jets. Four native material marks use the certified whole-disk derivative error. Across the eight radial pieces, the three passes retained 1,956, 263, and 2 terminal intervals, with final mass eight and zero pending. The 2,221 intervals cover 30,703,104 angular-time cells. All 240 independent physical comparisons lay within the point intervals.

Run 46619307316, job 142544617696, reproduced the exterior and full field SHA values established above. The kernel is `3fab5ac27f791749e29fad2f089fa5c5679d5ce6`, the driver `92d8c555f545add3fb4f48d88751f84ecf4ec9aa`, the workflow `6a22843e6a2be4bea2183c3436c0b6af3ff775c5`, and the complete log SHA-256 `c3f290b7a5f6b0fbb0d74900107e41aba40662502f3b42b3e915b44a6f79d8cd`. The remaining $10^{-6}$ threshold requires further position refinement, as witnessed by the positive lower bound above. The complete derivation and exact replay parameters are in [the frozen-metric comparison](../notes/2026-12-01-3f95-r453-tight-complete-frozen-gram.md).

A second complete enclosure of the same field uses the lower metric bound on each radial interval itself. It gives
$$0.0039060547805734\ \leq\ \max_{v,u,h}\|I_h-g_*\|_{g_*}\ \leq\ 0.0048320357126238.$$
The 2,499 terminal radial rows cover 34,546,176 angular-phase cells. Their exact total radial mass is eight. All 36 rows above the working cutoff .00465 contribute to the reported upper bound. The same job independently checked 240 evaluations of the separate discovery and fixed correction archives against their exact combined representation. The quantitative result above is for the original three-step position. Run 46621850634, job 142553350493, complete log SHA-256 `071ddd374b51885ca1006cf17946aa8f8518ea238df11cd2b1550df82161f814`. [Radial metric proof and replay parameters](../notes/2026-12-01-3f95-r453-local-rank-and-separate-fixed-archives.md).

[R456](R456-area-obstruction-for-all-registrations-of-the-R453-images.md) proves that every registration preserving these two endpoint images has relative Gram error above 14.48908813295 ppm.
