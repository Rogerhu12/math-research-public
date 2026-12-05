# R447. A zero of the true fourth-cosine discrepancy on the regular double-pulse family

Let \(Q_*,C_*\) be the complete frozen boundary data of the actual [R407 negative disk](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md). For the regular [R422 double-pulse metrics](R422-two-pulse-positive-metrics-with-common-whole-cap-budgets.md) there exists \(0<t_*<1\) with
\[
 \frac1\pi\int_0^\pi(C_{g_{t_*,0}}[Q_*]-C_*)\cos(4\theta)\,d\theta=0 .
\]
The same disk has the complete frozen mixed row, meridian length below \(1.658139\) and full shape below \(7.27\). At the high-frequency midpoint the actual fourth-cosine discrepancy is strictly below \(-0.0000079060\). At \(t=0,s=0\) it is strictly above \(0.0000039461\) by [R445](R445-a-true-fourth-cosine-sign-on-a-closed-interval-of-genuine-positive-caps.md). This proves one scalar matching condition. The first-cosine zero proved in [R412](R412-genuine-first-circular-moment-zero-on-a-positive-metric-homotopy.md) belongs to a separately selected metric; simultaneous cancellation on one disk and the full circular equality remain open.

## Whole-cap comparison at the high midpoint

Fix \(t=1,s=0\), so \(\omega=6.1,c=.0573\). Use [R427](R427-curvature-weighted-moment-transfer-on-the-two-pulse-rectangle.md)'s genuine shooting bracket \([3.513769631,3.513769640]\) and its exact corrected primitive \(\widehat Q_{192}\). For both signs, the [root and pole certificates](../notes/2026-12-06-e68bc6c3-matching-high-center/root-and-pole.md) give genuine R405 characteristics on the entire collar \(0\le y\le y_2=.08006859925326625\), with the first overlap circle at \(y_1=.04000786875623167\). Their oppositely signed R405 residuals have magnitudes exceeding \(.00037791\); their angular first and second derivative trial errors are below \(.000000763,.000093\). The polar comparison uses the two complete circles at \(1.3178819205432497\) and \(1.4885973205985712\). The upper gap exceeds \(8.95724\,10^{-7}\) and the lower gap is below \(-7.74451\,10^{-7}\).

Let \(v=a_y,\ G=1-v^2,\ \rho=aK/G^{3/2}\). The outer 1105 leaves, covering \(.6417390278666693\le y\le1.4885973205985712\), have both signed R403 numerators greater than \(2.21268\,10^{-8}\) and the positive denominator greater than \(.13588527\). On the remaining 2848 leaves starting at \(y=.0399744679535616\), the unchanged signed numerator has lower bound \(-.000025254\). The [continuous Fourier and radial enclosure](../notes/2026-12-06-e68bc6c3-matching-high-center/mesh-proof.md) and its backward nonnegative scalar correction \(p\) verify both true signed inequalities for weight \(W+\rho p\). On each leaf \(0\le p<2.75903\,10^{-7}\); the adjusted lower bounds are \(1.05605\,10^{-12}\) for the signed numerator and \(.10154926\) for positivity. At the outer switch \(p=0\). The added area on the root crossing satisfies
\[
 \int_{y_1}^{y_2} a\rho p\,dy <1.983023\,10^{-9}.
\]

On the root side use the normalized forward correction from the [R445 root calculation](../notes/2026-12-06-e68bc6c3-matching-inner/root-correction.md), with the actual high root fields. To bound pressure and angular field derivatives on each physical cell, the [high root checker](../notes/2026-12-06-e68bc6c3-matching-high-center/root-boost.mjs) takes the hull of all four cubic Hermite Bernstein controls per Fourier coefficient, adds the signed pressure width and transported angular errors, and encloses the actual \(a,v,K,K_y\) by R395. Substitute these intervals and the high signed residual margin \(\mu=.00037791\) in that normalized differential inequality. On the 500 complete cells from \(y=.005044618025759031\) through \(y_2\), its piecewise affine multiplier starts at zero, never exceeds \(.00003\), preserves a normalized strict residual above \(10^{-7}\), and preserves positive denominator above \(.0114148\). On the two crossing circles its contribution to either desired potential difference is at least
\[
 \int_{y_1}^{y_2}a\rho p_{\rm root}\,dy
      >2.20054314079\,10^{-7}.
\]
This correction vanishes on an open rim collar.

The exact R403 mean comparison on 1373 common knots, the whole-circle Fourier bounds and the R405 scalar error transports give the two unadjusted crossing lower bounds \(-5.0593680\,10^{-8},-5.0686106\,10^{-8}\). Add the root area and subtract the inner-annulus area. After rounding, the two final gaps exceed \(1.6747761\,10^{-7}\) and \(1.6738518\,10^{-7}\). One can therefore shift the annular barriers by constants to cross the root pair, then independently shift the spherical pair to cross the outer annulus as in R405. The upper minimum and lower maximum give whole-disk comparisons. All joins are away from the rim, and the root correction vanishes there. The pressure trace consequently satisfies
\[
 \left|a_* C_{g_{1,0}}[\widehat Q_{192}](\theta)-P(0,\theta)\right|\le .000066
\]
on the complete circle.

## Signed moment and continuity

The trial coefficient gives
\(\langle(P/a_*)\cos4\theta\rangle<.003024894580439\).
The normalized integral of \(|\cos4\theta|\) is \(2/\pi\). The pressure band therefore costs less than \(.000036542415072\). R427's whole-family transfer from \(\widehat Q_{192}\) to this actual \(Q_*\) costs at most \(97(.000000090968+.00000001823609)=.00001059279673\). The [true negative moment enclosure](../notes/2026-12-05-a95a6ced-negative-rim-circular-moments.md) has lower endpoint \(.0030799358833203273\). The exact subtraction gives
\[
 \langle C_*\cos4\theta\rangle
 -\langle C_{g_{1,0}}[Q_*]\cos4\theta\rangle > .00000790609108014 .
\]
All signs compare the same frozen negative datum in the same physical angle. The R422 metrics on \(s=0,\ 0\le t\le1\) have continuous shooting amplitude, regular pole and uniform compactness estimates. The R412 weak continuity argument applies with the fixed smooth test \(\cos4\theta\): on interior compact sets use compactness and uniqueness, and the uniformly bounded shape gives a uniformly vanishing polar term. Together with the R445 opposite sign this proves the stated zero.

## Reproduction

Use the [high root and pole instructions](../notes/2026-12-06-e68bc6c3-matching-high-center/root-and-pole.md) for the exact selector inputs, angular coverage, signs and table checksum. From the same directory use the following commands, with the two root continuation states at nodes 396 and 596 in the fine workspace. The final join reads the R431 \(\texttt{hj-1.json}\) and \(\texttt{hj--1.json}\) records keyed by those node numbers. The high center uses the same actual R427 root primitive as R445.

~~~sh
mkdir -p "$WORK/gauge" "$WORK/mesh"
node angular-b.mjs "$WORK" > "$WORK/angular-b.json"
node root-boost.mjs "$WORK/fine" "$WORK/metric-table.json" > "$WORK/root-boost.json"
node gauge-mesh.mjs "$WORK" 172 3020 > "$WORK/gauge/inner.jsonl"
node annulus-mesh.mjs "$WORK" 3020 4125 > "$WORK/mesh/outer.jsonl"
node gauge-budget.mjs "$WORK/gauge" "$WORK/mesh" "$WORK/angular-b.json" > "$WORK/annulus.json"
node join-paid.mjs "$WORK/fine" "$WORK/root-boost.json" "$WORK/annulus.json" "$WORK/metric-table.json"
~~~

The two mesh commands may be split at any integer weight index and their complete nonoverlapping JSONL pieces put in the respective input directories. The [annular receipt](../notes/2026-12-06-e68bc6c3-matching-high-center/gauge-budget-receipt.json) includes the canonical SHA256 digests of all sorted rows. The [root receipt](../notes/2026-12-06-e68bc6c3-matching-high-center/root-boost-receipt.json) records the normalized positivity and area. The [final join receipt](../notes/2026-12-06-e68bc6c3-matching-high-center/join-paid-receipt.json) records the enclosed angular and mean terms, both net gaps and the true-input moment subtraction.
