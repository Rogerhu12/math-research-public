# R457. A true first-moment zero inside the positive fourth-moment strip

On the regular R422 family with the complete frozen R407 primitive \(Q_*\), write \(d_j(t,s)=\langle(C_{g_{t,s}}[Q_*]-C_*)\cos(2j\theta)\rangle\), where \(\langle\cdot\rangle\) is the normalized material \(\pi\)-average. There is an actual \(0<s_0<1/16\) such that
\[
 d_1(0,s_0)=0,\qquad d_2(0,s_0)>0.0000039461 .
\]
Every first-moment zero on this closed low strip has the same strict lower bound on the fourth-cosine defect. The endpoint inequalities are
\[
 d_1(0,0)>0.0000086426,\qquad d_1(0,1/16)<-0.0000016439 .
\]
The selected positive disk has the full frozen mixed datum, meridian length below \(1.658139\), and full shape below \(7.27\). [R445](R445-a-true-fourth-cosine-sign-on-a-closed-interval-of-genuine-positive-caps.md) certifies the second inequality at *every* point of the low strip. The first component is continuous there by R412, so the endpoint inequalities imply the assertion without choosing a continuous root as another metric parameter varies. Simultaneous vanishing and the full circular-profile match remain open.

## The two actual root potentials at one symmetry angle

Use the two global R445 \(Q_{192}\) barriers, whose true root Hamilton--Jacobi fields \(H_-,H_+\) share their initial potential. They solve
\[
 (H_\pm)_y=(a^2K+(H_\pm)_\theta^2/a^2)/(P\pm\sigma),
 \qquad \sigma=.000066-.0006y.
\]
The minus sign gives the upper root. All data are even at \(\theta=0\); the exact smooth fields have zero angular derivative there. Consequently their actual difference on this axis equals
\[
 \int_0^y \frac{2\sigma a^2K}{P(y',0)^2-\sigma^2}\,dy'.
 \tag{1}
\]
Throughout \(0\le s\le1/16,\ 0\le y\le y_1=.04000773303589903\), the right side is below \(1.302114\,10^{-6}\).

The [axis checker](../notes/2026-12-06-e68bc6c3-matching-weak-low/axis.mjs) binds all three resampled root chunks to the SHA-256 checksums in the R445 root receipt. On each of 396 closed physical intervals form the four exact cubic Bernstein controls for \(P(y,0)\) by summing the actual Fourier coefficients and derivatives at the three material anchors. At each cubic control take the quadratic Bernstein controls on \(0\le 8s\le1/2\). Their joint minimum exceeds .68256344. Bound \(a\le1.15+.568y\) and enclose \(K\) on each full cell with the R427 four-jet calculation, taking \(2.993<A<2.995\) from R445. The outward integral of \(K\) is below .005026959. Integrating (1) proves the quoted bound. The same sum with \(p_r<.00003\), \(p_r=0\) before .005044, and \(1-v^2>1-.568^2\) gives
\[
 R(y_1):=\int_0^{y_1}a^2Kp_r/(1-v^2)^{3/2}\,dy<.366968\,10^{-6}.
\]
Here \(R\) is the actual radial addition already used by R445.

Let \(u_\pm\) be the respective angular Hermite root trials. R445's signed scalar comparison encloses \(H_\pm-u_\pm\), after a common radial term, by integrated lower and upper scalar residuals. The negative of its reported early sum, up to the first circle, is the sum of these interval widths. The two sums are below \(.071690\,10^{-6}\). The removed reference depends solely on \(y,s\); it cancels in the angular oscillation. Every prefix, including part of a cell, costs at most the sum of the full-cell widths because the residual interval after removing the radial reference bounds the complete closed cell. Including the initial \(2\,10^{-13}\) width gives, for either sign and every \(y\le y_1\),
\[
 \operatorname{osc}_\theta (H_\pm-u_\pm)<.07171\,10^{-6}.
 \tag{2}
\]
The trials use precisely the R445 normalization and absolute radii.

On the first circle the angular oscillation of each \(u_\pm-a^2U\), for the R445 material annulus reference, is below \(.26440\,10^{-6}\), by subtracting the two endpoints of the first-circle intervals in the [R445 overlap receipt](../notes/2026-12-06-e68bc6c3-matching-inner/overlap-receipt.json). Set \(G_0\) to the upper bound in (1), \(e=.07171\,10^{-6}\), and \(c=.26440\,10^{-6}\). Relative to that annulus reference the upper-root supremum minus lower-root infimum is at most \(G_0+2(e+c)\): subtract the corresponding values at the common axis first. The radial additions contribute at most \(2R(y_1)\). R427 gives \(\Delta=\operatorname{osc}(Q_*-Q_{192})\le.10920409\,10^{-6}\); the actual primitive comparison costs \(\Delta/2\) after centering the boundary difference. Thus the annular potential can be centered with first-circle error
\[
 \epsilon_1\le [G_0+2(e+c)]/2+R(y_1)+\Delta/2<1.409\,10^{-6}. \tag{3}
\]
For the original R431 annulus at \(s=0\) we evaluate both offsets against that actual trial directly. The two oscillations are below \(.264277\,10^{-6},.264241\,10^{-6}\). The unrounded calculation of (3), with a further \(10^{-12}\) pad, is below \(1.408597\,10^{-6}\).

For the root volume term in the R455 weak formula, the exact positive and negative Hamiltonians are ordered at equal slope. Their difference along the smooth linearized characteristics is nondecreasing, so \(\max_\theta(H_--H_+)(y)\le G_0+2(e+c)\) on the entire earlier interval. The R445 root barriers then trap the actual potential between \(H_+-R\) and \(H_-+R\), before transfer to \(Q_*\). A function of oscillation \(D\) has absolute first-cosine moment at most \(D/\pi\). Using (2), the true-root first cosine differs from the angular lower trial by less than
\[
 [G_0+2(e+c)+2R(y_1)+e+\Delta]/\pi<.920\,10^{-6}.
 \tag{4}
\]

## The exterior comparison and two weak integrals

Consider the exterior disk cut at \(y_1\). Its two annular comparison fields have already been continued to the regular pole. Either entire exterior barrier can be translated by a scalar; center them about (3) to dominate the true boundary values at the cut. The comparison principle on this disk bounds \(|q-\bar q|\) by \(\epsilon_1\) plus the integral of \(a\) times its actual positive annular weight. This use of the cut permits the narrow R431 annulus on the center disk, together with the independent true R445 bounds at the first circle.

At \(s=0\) use the original R431 weight and band \([.08,.5]\). At \(s=1/16\) use \(z=y-1/3200\), the original R445 material functions and the physical band \([.045,.56]\). The exact interpolation weights of the three material knots are \((-1/8,3/4,3/8)\). The [material endpoint checker](../notes/2026-12-06-e68bc6c3-matching-weak-low/edge.mjs) combines the three entire Hermite coefficient arrays in R395 fixed-point arithmetic before calculating any angular field. Translate the geometry by the exact rational \(1/3200\). The R445 shooting polynomial with \(1.5\,10^{-9}\) radius contains this actual metric. The certified physical weight is the interpolated affine weight plus \(\rho p\), \(\rho=aK/(1-v^2)^{3/2}\). The R445 backward recurrence proves its normalized \(p\) decreases toward the right. Up to the first stored radial sample use \(p<.000009798\). At later radii take the preceding available left value of \(p\) in the [R445 budget receipt](../notes/2026-12-06-e68bc6c3-matching-inner/budget-1200-receipt.json). Insert those radii into the common knot partition along with every material and weight knot. This gives a continuous-domain bound on the paid physical weight without recomputing the old annular inequalities.

Apply the exact [R455 weak equation and determinant energy](R455-two-negative-true-cosine-moments-on-the-same-high-double-pulse-disk.md), with \(h=2\eta^2/L,\ \eta=\sin(\pi(y-l)/L)\) on each chosen band of length \(L\). The root integral is checked with 16 outward interval subdivisions on each of its 396 cells. The signed annular integrals use 1024 angular nodes, a fourth-derivative trapezoidal remainder, 24 midpoint subpanels on each physical leaf, and the complete radial/angle field enclosures in R455. The comparison, linear, and nonlinear costs in the table use the same true full frozen solution. Only the final four cost rows are divided by \(a_0\).

| Quantity | \(s=0\) | \(s=1/16\) |
|---|---:|---:|
| Closed annular leaves | 760 | 2457 |
| Signed annular reference | \(-.022504141816444393\) | \(-.02253129080263973\) |
| Annular quadrature error | \(<5.080\,10^{-8}\) | \(<1.682\,10^{-8}\) |
| Root volume reference | \([-.005543532508,-.005543296072]\) | \([-.005549072580,-.005548838320]\) |
| Rim reference | \([-.026282450602,-.026282450601]\) | \([-.026282450602,-.026282450601]\) |
| Linear interior cost | \(<5.027168\,10^{-6}\) | \(<9.633540\,10^{-6}\) |
| Nonlinear interior cost | \(<.188727\,10^{-6}\) | \(<1.655068\,10^{-6}\) |
| True-root (4) cost | \(<.098528\,10^{-6}\) | \(<.098528\,10^{-6}\) |
| True-rim cost | \(<.014912\,10^{-6}\) | \(<.014912\,10^{-6}\) |

The physical root radius and the complete negative donor used in both columns are those of R407. The normalized negative first-cosine moment ranges from \(-.04726647973123653\) to \(-.04726533032148238\). Subtraction gives the two stated strict signs. All endpoint and first-circle projections concern the same normalized material angle. The compactness and continuity from R412 apply on the complete R422 closed interval.

## Reproduction

Use the original R431 center inner trial and metric table, the three resampled R445 root sets in \(\texttt{WORK/param-root}\), and the original three R445 inner selector directories. Their generation is documented by R431 and R445. Generate the R445 material trial with \(\texttt{matching-inner/trial.mjs WORK OUTPUT/inner-trial.json.gz}\). Generate \(\texttt{OUTPUT/edge-table-orig.json}\) as the decimal-string JSON serialization of \(\texttt{library(.0625,30200).buildTable()}\) from the R445 inner metric library; its SHA-256 is \(\texttt{369b14ce3b9b07874c8abf43794cf17a6f78209d84294bfa126d48c32cca017f}\). From the matching-weak-low source directory run the following commands. The two annular runs may be split into nonoverlapping half-open integer ranges. The summarizer checks the joined closed physical coverage.

~~~sh
node axis.mjs "$WORK/param-root"
node center.mjs "$WORK" 188 947 "$OUTPUT/center-188.json"
node edge-root.mjs "$WORK/param-root" "$OUTPUT/edge-table-orig.json" > "$OUTPUT/edge-root.json"
node edge.mjs "$WORK" "$OUTPUT" 0 2457 "$OUTPUT/edge-0.json"
node summarize.mjs center "$OUTPUT"
node summarize.mjs edge "$OUTPUT"
~~~

The compact [axis receipt](../notes/2026-12-06-e68bc6c3-matching-weak-low/axis-receipt.json), [center receipt](../notes/2026-12-06-e68bc6c3-matching-weak-low/center-receipt.json) and [material endpoint receipt](../notes/2026-12-06-e68bc6c3-matching-weak-low/edge-receipt.json) give the outward totals.
