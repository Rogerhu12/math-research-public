# Trial and geometry terms in the two moving root overlap tests

Use the actual R422 geometry and coordinates of [the full inner annulus](inner-to-root-overlap.md), with \(t=0,\ 0\le s\le1/16\). Define \(y_1=.04000773303589903,\ y_2=.0809975075090277\). Write \(\eta_i^\sigma(\theta)\) for the difference of the nonconstant root and annulus potentials at \(y_i\), with \(\sigma\) the pressure sign. The root angular trial is the quadratic material interpolant of the original three exact binary arrays. The annulus one is \(a^2U(y-.005s,s,\theta)\). The following enclosures have been rounded outwards, in units \(10^{-6}\).

| circle | pressure sign | lower | upper |
|---|---|---:|---:|
| \(y_1\) | \(-\) | \(-.157791\) | \( .106592\) |
| \(y_1\) | \(+\) | \(-.106579\) | \( .157788\) |
| \(y_2\) | \(-\) | \(-.516141\) | \( .544897\) |
| \(y_2\) | \(+\) | \(-.544858\) | \( .516102\) |

For each circle subdivide the parameter interval into 32 equal cells. Expand \(s\) in its exact midpoint and local variable of radius \(1/1024\). The metric factor \(a\) is enclosed by its quadratic interpolant through the three narrow anchors and the previously bounded uniform third-derivative remainder at fixed physical \(y_i\). For each selected angular mode of each annulus reference, expand \(U(y_i-.005s)\) about the midpoint through first order and enclose the second-order Taylor term by the actual second derivative on all Hermite pieces intersecting that local variable. The piecewise Hermite prescription is \(C^2\). Multiply full local polynomials before taking absolute parameter coefficient norms. Apply the R403 fixed-point Laurent angular bound to the constant coefficient, and add the full coefficient norms of every nonconstant parameter term. This covers every angle.

The difference of the mean potential gains is
\[
 M(s,e)=\int_{y_1}^{y_2} a(y,s,e)
 [m_{\rm root}(y,s)-m_{\rm ann}(y-.005s,s)]\,dy,
\]
where \(e\) denotes a fixed offset from the cubic shooting approximation, in the full tight shooting tube. Integrate at the 33 parameter subdivision vertices on the exact common refinement of the root and translated annulus knots. All selected physical knots are binary64. The integer lattice of scale \(25\cdot2^{90}\) contains them and each vertex shift \(k/(512\cdot200)\). The code checks the exact exponents before integer conversion. The R403 local metric polynomial times the piecewise cubic difference has a directly enclosed exact mean on each segment. At all 33 vertices this gives \(-2.783\,10^{-11}\le M\le1.004\,10^{-9}\).

For the interpolation between vertices when \(e\) is fixed, \(a''_y=-Ka\) with fixed initial values. On \(0\le y\le.082\) one has \(a\le1.3,\ |K|\le4,\ |K_s|\le.09,\ |K_{ss}|\le.05\). For the last two bounds use the cubic amplitude and differentiate the R427 positive part of \(\sin(5.3(y-.0196-.005s))\), whose first and second physical derivative bounds are \(5.3\) and \((18.75+1)5.3^2\). The stationary base/floor have zero parameter derivative. Twice integrating the ODE gives
\[
 A_1\le\tfrac{.082^2}{2}(.09\cdot1.3+4A_1),\qquad
 A_2\le\tfrac{.082^2}{2}(.05\cdot1.3+2(.09)A_1+4A_2)
\]
for \(A_1=\sup|a_s|,\ A_2=\sup|a_{ss}|\). Hence \(A_1<.0004,\ A_2<.00024\). Differentiate the two exact root and annulus mean cubics in \(s\), remembering the term \(-.005\partial_z\) on the annulus. The means are \(C^1\) at their moving breaks and have bounded piecewise second derivatives. The product rule then gives \(|M_{ss}|<.000293912\). The linear interpolation loss on width \(1/512\) is below \(1.402\,10^{-10}\). These conclusions are uniform in the frozen \(e\) and apply at every genuine metric amplitude. Thus
\[
  -1.680\,10^{-10}<M<1.144\,10^{-9}.
\]

The original annular weight \(W\) is positive on the entire overlap. At every knot use the three parameter Bernstein controls of its quadratic family. Integrate the affine in \(z\) upper envelope between the neighboring knot bounds over the over-cover numbered 456 through 1208. After multiplication by \(a<1.197\) this gives \(\int aW<3.70642\,10^{-7}\).

Let \(L_i^\sigma,U_i^\sigma\) be valid lower and upper bounds for the scalar root error \(q^\sigma-\bar q^\sigma\) at circle \(i\). With the area bound for the outer correction and [the true root boost](root-correction.md), all costs in the two sufficient R405 crossing tests are now numerical. Both signed crossings follow if
\[
 L_2^- - U_1^->1.2889190\,10^{-6},
 \qquad L_1^+-U_2^+>1.2898426\,10^{-6}.
\]
Indeed the upper cost is \(-\inf\eta_2^-+\sup\eta_1^- -\inf M +\int a(W+\rho p_{\rm ann})-\int a\rho p_{\rm root}\); the lower cost uses \(\sup\eta_2^+-\inf\eta_1^++\sup M\) and the same weight terms. These exact-cost receipt integers use scale \(10^{30}\). No numerical assumption on the scalar root gains enters these threshold computations.

~~~sh
node overlap.mjs "$WORK/inner-trial.json.gz" "$WORK/param-root" "$WORK/root-low-geometry.json"
~~~

