# Uniform continuation through the inner portion of the two-pulse annulus

For the same genuine R422 metrics as R438, namely \(t=0,\ 0\le s\le1/16\), use \(z=y-.005s\). The comparison pair of R438 can be continued from its left edge \(z=.6032064861910349\) down to \(z=.07962849204647687\), at a new left additional R403 weight less than .000019188. The entire angular and parameter domains are covered. The true admissibility lower bound is .89846. The new lower bound on both signed comparison numerators is \(1.0128\,10^{-9}\). The root collar has its own comparisons through \(y=.0809975075090277\); identifying a physical overlap does not establish a crossing there.

## Coordinate and geometry

Use the same quadratic-in-\(s\) material Hermite trial as R438, now on an expanded interval of its center radii. The local Hermite data and all three weight splines coincide exactly at the shared R438 circle. The companion tight-shooting certificate gives \(|A_0(s)-P_0(s)|<1.5\,10^{-9}\). Tight new metric tables at \(s=0,1/32,1/16\) enclose all fixed offsets \(e\) in that tube, using the same R395 outward algebra. For \(a,v\) retain the larger third-order material derivative bounds from R438; they already cover this narrower amplitude tube.

Write \(K=F(y)+(P_0(s)+e)J(5.3(z-.0196))\), where \(F\) contains the stationary leading pulse and floor. At fixed \(z\), the third normalized derivative of \(K\) is \(.005^3 F'''/6+P_{0,3}J\). For \(K_y\) it is \(.005^3F^{(4)}/6+P_{0,3}\partial_y J\). Use the R427 smoothed positive-part pulse fourth-derivative bound 63733 in its stationary trailing transition and the sharp sine or zero bounds elsewhere. The clipped quintic floor has physical fourth-derivative magnitude less than 372 away from its smoothing seams. At a seam its physical third derivative is bounded by 25. For \(K_y\) there, subtract the affine Taylor polynomial and use the bound \(1.125h^2(.005)^2\,25\) on the interpolation error for parameter halfwidth \(h\): the factor is \((1+1.25)/2\) from the three-point Lebesgue bound. This is covered by applying the common \(.385h^3\) loss to \(75(.005)^2/h\). The flagged seams include the smoothing support. Thus all true fields entering the R403 inequalities have continuous uniform enclosures even where the fixed-\(y\) and material charts differ significantly.

## Radial weight with cancellation

Let \(G=1-v^2>0,\ D=K+B^2,\ Z=A+\sigma W\). Use the physical weight correction \(d=\rho p,\ \rho=aK/G^{3/2}\). This quantity is the homogeneous variation of the untwisted radial Riccati solution \(aK/\sqrt G\). Expanding R403 exactly, the signed numerator changes by
\[
 -aD\rho p'+\rho Hp-\sigma(B_\theta+3vZ)\rho^2 p^2-v\rho^3p^3,
\quad
 H=a(2BB_y-B^2K_y/K)-2ZB_\theta+3v(a^2KD/G-Z^2).
\]
In particular \(H=0\) on the untwisted radial field with zero original weight. To avoid interval division in the angular estimate, form the full polynomial
\[
 KG H=aG(2KBB_y-B^2K_y)-2KGZB_\theta+3v(a^2K^2D-KG Z^2).
\]
For each sign use the three parameter Bernstein controls and degree-graded tail estimates of R438, with the complete Fourier and radial products. The input Fourier polynomials may discard high angular coefficients only after adding their complete exact integer coefficient norm to the error. The allowance for a discarded tail is at most \(10^{-12}\) in each individual input field. The same construction gives lower bounds on each uncorrected signed flux and \(A-W\).

The metric factor check independently bounds \(a,v,K,G,\rho\) on every leaf, includes the true parameter interpolation remainder, and checks that the stored interval encloses \(\rho\) and that the stored derivative coefficient is below \(aK\rho\le aD\rho\). It computes the square root again in R395 decimal outward arithmetic. Bounds on the last three coefficients in the signed identity, and direct verification of the bootstrap and strict inequalities, then use the same backwards scalar method as R438. Each leaf has its own positive cap on \(p\); the program proves the chosen \(p\) remains below that cap and below .001.

## Checked region

Start at the common R438 circle with \(p=.00000477\). Its actual physical right weight is at least .0001747625 and covers the R438 requirement .000174325. On the 2919 material intervals numbered 1200 through 4118 inclusive, the true flux and admissibility lower bounds stated above hold with no further splitting. The greatest physical weight anywhere in this interval is less than .000345918. At the new left edge the normalized weight is below .00000901987, and the physical weight there is below .000019188. The additional weights can depend on the true metric through the smooth radial factor \(\rho\); they are independent of angle.

The selected trial file has uncompressed SHA256 a8ba6973314a79c0ad76a022c116dccbf768c0be86b3b5d5043c8eb5ceae6775. It uses the same original three inner trials as R438, now resampled on 285 material nodes with 4237 weight knots. Prepare their source directories as in the R438 translated-gate proof. The large generated arrays are reproducible. The guard and budget receipts give the final decimal integer bounds at scale \(10^{30}\).

~~~sh
node trial.mjs "$WORK" "$WORK/inner-trial.json.gz"
node merge-geometry.mjs "$WORK/trans-geometry.json" "$WORK/inner-geometry.json"
node run-parts.mjs "$WORK/inner-trial.json.gz" "$WORK/inner-geometry.json" "$WORK/inner-parts" 1200 4119
node guard.mjs "$WORK/inner-parts" "$WORK/inner-geometry.json" 1200 4119
node budget.mjs "$WORK/inner-parts" 1200 4119
~~~

