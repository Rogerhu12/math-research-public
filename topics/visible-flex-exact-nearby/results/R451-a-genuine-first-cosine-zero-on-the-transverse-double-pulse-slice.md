# R451. A true first-cosine zero on the transverse slice of the same regular double-pulse family

Fix \(t=1/2\) in the [R422 regular family](R422-two-pulse-positive-metrics-with-common-whole-cap-budgets.md), and retain the actual complete mixed primitive \(Q_*\) and circular row \(C_*\) of [R407](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md). With \(\langle f\rangle=\pi^{-1}\int_0^\pi f(\theta)\,d\theta\) and \(d_1(t,s)=\langle(C_{g_{t,s}}[Q_*]-C_*)\cos2\theta\rangle\), one has
\[
 d_1(1/2,-1)>.00037006775118532,\qquad
 d_1(1/2,1)<-.00012830658867780 .
\]
In particular some \(s_*\in(-1,1)\) has \(d_1(1/2,s_*)=0\). Every disk along this path has the complete actual mixed row, meridian length below \(1.658139\) and full shape below \(7.27\). The [R447 longitudinal slice](R447-a-genuine-fourth-cosine-zero-on-the-regular-double-pulse-family.md) of this same parameter rectangle attains a true fourth-cosine zero. These one-dimensional conclusions do not yet supply a common zero on a single disk.

## Genuine endpoint metrics and the root collar

The early and late shooting brackets of [R427](R427-curvature-weighted-moment-transfer-on-the-two-pulse-rectangle.md) are \([3.265767901,3.265767911]\) for \(s=-1\) and \([3.250220996,3.250221005]\) for \(s=1\). Apply the R431 and R447 comparison method to the same exact corrected boundary primitive \(\widehat Q_{192}\). Use the pressure pair \(P\pm(.00036-.0028y)\) and independent root and annular trials for each actual endpoint. The [finite selectors](../notes/2026-12-06-e68bc6c3-matching-first-faces/select.mjs) use 208 pressure indices, 330 generating radial cells and 49 relaxation iterations for the root. They use 192 indices, 490 cells and 49 iterations for the annulus. Only the output trial coefficients enter the checked inequalities.

Each root has 386 selected states. The two comparison circles are actual nodes 242 and 365. For \(s=-1\) they are \(y_1=.04001652294498314,\ y_2=.08037474916247678\). For \(s=1\) they are \(y_1=.04001652680371204,\ y_2=.08037709904577889\). The R405 transport uses 384 angular indices for the characteristic trial. For its bounding polynomials use a 4096-angle grid and 48 radial cosine subintervals. In the R431 half-range bound, replace the norm-enlargement factor by \(\sec(\pi d_\theta/4096)\sec(\pi d_r/96)\) for bidegree \((d_\theta,d_r)\), applied to the polynomial minus the midpoint of its sampled range. Odd polynomials use zero midpoint. The bound is the two successive univariate Bernstein grid estimates of R445, with the tested degrees up to \(1536,20\); the fixed lower cosine Taylor bound through degree six is used for each denominator. All original radial/angle trial errors, root primitive comparisons, Taylor jet losses and characteristic first-exit tests remain part of the [checker](../notes/2026-12-06-e68bc6c3-matching-first-faces/run.mjs).

On the entire root collar the genuine signed R405 residual has magnitude greater than .00167559 for both branches of the early disk and .00168963 for both branches of the late one. The derivative errors at the last circles are below \((.000001204,.0001360)\) and \((.000001268,.0001444)\), respectively. The scalar root errors used for gluing are the signed lower and upper values at both circles in the [receipt](../notes/2026-12-06-e68bc6c3-matching-first-faces/receipt.json).

## Annulus, pole, and the two strict crossings

Use exactly the continuous R403 angular/radial bounds and backward radial correction from the [R447 annulus proof](../notes/2026-12-06-e68bc6c3-matching-high-center/mesh-proof.md). In each case \(W\) is the locally selected affine annular weight, \(\rho=aK/(1-a_y^2)^{3/2}\), and \(p\) is certified piecewise affine, zero on the outer band. The following are outward-rounded bounds for the genuine metric and every angle.

| Bound | \(s=-1\) | \(s=1\) |
|---|---:|---:|
| Corrected / unchanged complete physical leaves | \(1621/828\) | \(1878/806\) |
| Outer switch \(y\) | .6655838833877468 | .6650493909477381 |
| Lower signed numerator, unchanged outer band | \(2.23359\,10^{-8}\) | \(2.23672\,10^{-8}\) |
| Lower signed numerator, corrected inner band | \(1.12657\,10^{-12}\) | \(1.04735\,10^{-12}\) |
| Lower inner positivity \(A-W-\rho p\) | .13626128 | .10742817 |
| Upper \(\int_{y_1}^{y_2}a\rho p\) | \(1.34204\,10^{-10}\) | \(2.20504\,10^{-10}\) |
| Upper pole crossing lower bound | \(9.07555\,10^{-7}\) | \(9.60696\,10^{-7}\) |
| Lower pole crossing upper bound | \(-8.00855\,10^{-7}\) | \(-8.27983\,10^{-7}\) |
| Paid upper root crossing lower bound | \(4.8929918\,10^{-6}\) | \(2.9527546\,10^{-6}\) |
| Paid lower root crossing lower bound | \(4.8925170\,10^{-6}\) | \(2.9479465\,10^{-6}\) |

The early corrected annulus starts at .03998523127657509 and ends, through its outer band, at 1.4883628089595784. Its exact spherical comparison uses the two full circles at 1.310630409207242 and 1.4883628089595784. The late annulus similarly starts at .03998523508861078 and ends at 1.4892540369379041, with spherical overlap starting at 1.3104309257796904. Both spherical pairs lie in the exact \(K=.025\) region. The original root-to-annulus gains, including the signed scalar transports, full angular differences, mean-potential integrals and original affine weight, already exceed \(4.89265\,10^{-6}\) and \(2.94816\,10^{-6}\), respectively. Deducting the displayed added areas suffices for the two signed crossings in each disk. The root remains the original characteristic pair. These strict crossings give the full R405 barriers all the way from the unchanged collar to the regular pole, hence
\[
 |a_*C_{g_{1/2,s}}[\widehat Q_{192}](\theta)-P(0,\theta)|\le .00036
 \quad (s=-1,1)
\]
at every rim angle.

## Complete input and donor subtraction

The pressure band costs less than \(.000199322264027\) for the normalized first cosine. For the exact R407 input the R427 transfer is at most \(92(.000000090968+.00000001823609)=.00001004677628\). For the early positive sign subtract the *upper* true negative moment \(-.04726533032148238\). For the late negative sign use the *lower* endpoint \(-.04726647973123653\). They are the two ends of the [same frozen negative row](../notes/2026-12-05-a95a6ced-negative-rim-circular-moments.md). The exact fixed-point subtractions in the receipt give the inequalities above. Weak moment continuity on this compact R422 path follows by the R412 compactness and polar cutoff argument, now with the fixed test \(\cos2\theta\). Thus the zero belongs to the genuine disk for one actual shooting parameter.

## Reproduction

In the [first-face source directory](../notes/2026-12-06-e68bc6c3-matching-first-faces/common.mjs), run the following for \(s=-1\) and \(s=1\), giving each its own output directory.

~~~sh
export R422_FACE="$s"
node select.mjs table "$DIR"
node select.mjs root "$DIR"
node select.mjs inner "$DIR"
node run.mjs parts "$DIR" "$DIR/parts"
node run.mjs root "$DIR/parts" "$DIR/metric-table.json" "$DIR/hj" -1 0 365
node run.mjs root "$DIR/parts" "$DIR/metric-table.json" "$DIR/hj"  1 0 365
node run.mjs polar "$DIR" > "$DIR/polar.json"
node finish.mjs angular "$DIR" > "$DIR/angular-b.json"
mkdir -p "$DIR/gauge" "$DIR/outer"
node run.mjs gauge "$DIR" 141 "$SWITCH" > "$DIR/gauge/all.jsonl"
node run.mjs outer "$DIR" "$SWITCH" "$END" > "$DIR/outer/all.jsonl"
node finish.mjs budget "$DIR" > "$DIR/budget.json"
node finish.mjs join "$DIR"
~~~

Use \((\texttt{SWITCH},\texttt{END})=(1762,2590)\) and \((2019,2825)\) respectively. Consecutive strips of 20 indices were used for the recorded mesh runs. The [merger](../notes/2026-12-06-e68bc6c3-matching-first-faces/finish.mjs) checks adjacency and the full physical endpoints. Its receipts retain SHA256 digests over the canonical sorted rows, both true metric tables and all uncompressed selector inputs.
