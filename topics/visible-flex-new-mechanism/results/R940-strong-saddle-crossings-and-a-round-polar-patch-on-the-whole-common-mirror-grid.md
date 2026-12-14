# Four moving saddle patches and two round patches on a single open mirror grid

## Two applications to the eleven-region motion

Use either of the following inputs.

* The [calibrated motion with an open product grid](./R940-a-flat-open-grid-on-one-thick-macro-motion-with-all-six-axis-feet-preserved.md#the-calibrated-eleven-region-physical-input) has whole-surface relative error strictly below $.00346$ against the metric of a preselected clock $c$.
* The [motion with the area correction and subsequent grid surgery](./R940-a-vertical-area-correction-with-the-three-mirror-arcs-fixed-on-the-eleven-change-quartics.md) has exactly the same area form at every clock on the whole material sphere.

For each input there is a family of spatial $C^2$ embeddings continuous in that norm with the following properties.

1. All three coordinate reflections, the six axial tracks and all twelve quarter lengths are retained. For each clock the same full tensor $H$ is induced on **one open neighborhood of the entire grid** of mirror circles. One can take $H$ to be the metric of the changed real pose at $c$ on the whole sphere.
2. On fixed open disks at each of the four horizontal axis points the common Gauss curvature is $-6.76$. It is $+1$ on fixed open disks at both vertical axis points. Given **arbitrary continuous** functions $\kappa_x(t),\kappa_y(t)$ in $[2.6,3.2]$, the equatorial and vertical signed principal curvatures at each horizontal vertex, using the outward axis direction and the normal component of the position Hessian, are $-\kappa_i(t),6.76/\kappa_i(t)$. Thus the disks can genuinely change shape. For instance on the clock $0\le t\le142$ take $\kappa_x=2.9+.3\cos(\pi t/142)$ and $\kappa_y=2.9-.3\cos(\pi t/142)$.
3. With $D$ the new initial diameter, both constructions satisfy
$$
 D<2.986464750,\qquad \operatorname{reach}\ge R=.2986469>.10000014D,\qquad
 \delta_{\mathrm{mat}}>.300145D,\qquad \delta_{\mathrm E}>0
$$
with the last two tests at one time. The negative curvature at the four crossings satisfies $6.76>1/(2R^2)$.
4. The first construction retains the strict $.00346$ comparison against its new $H$. The second retains equality of the area forms on the entire sphere. Each assertion uses the corresponding input. The remaining full-tensor problem is on eight disks. No error bound of one ppm is claimed on them.

The construction uses one positive width after the choices below. Its derivative estimates permit arbitrarily small changes in $C^1$. The old second derivatives at the six vertices are deliberately changed.

## Models at a vertex

Use the arclength strip coordinates of the input. Near a vertex the old immersion is planar, with orthonormal material coordinates $(x,y)$ along the two arcs. Work at the positive first axis with position $P$. The two old tangent directions are $e_2,e_3$ into the positive octant. Write $h=2.6$, $\kappa=\kappa_x(t)$ and use
$$
 \rho(r)=\cosh(hr)/\kappa,\qquad Z(r)=\int_0^r\sqrt{1-\rho'(w)^2}\,dw,
$$
$$
 Y(s,r)=P+(\rho(r)\cos(\kappa s)-1/\kappa)e_1+
           \rho(r)\sin(\kappa s)e_2+Z(r)e_3 .
$$
This is regular on a uniform small disk. Its metric is $dr^2+\cosh^2(hr)\,ds^2$, and its second derivatives give the two signed curvatures in the statement. In the old material coordinates set
$$
 r=y,\qquad s=h^{-1}\operatorname{arsinh}\big(\sinh(hx)/\cosh(hy)\big).       \tag{1}
$$
Each arc has its true arclength as parameter, with the other coordinate vector a unit constant world vector along it. In particular at $x=0$ one uses $s_x=1/\cosh(hy)$. The same material description works from the perpendicular arc in its own normal geodesic coordinates by exchanging $x$ and $y$ in (1). Indeed the hyperboloid coordinates
$$
 h^{-1}\big(\cosh(hr)\cosh(hs),\ \cosh(hr)\sinh(hs),\ \sinh(hr)\big)
$$
have spatial entries $\sinh(hx)/h,\sinh(hy)/h$. Exchanging these entries interchanges the two geodesics and their normal coordinates by the intrinsic symmetry. Thus the transition is the same at every clock, even though $\kappa$ varies.

Exchange world axes for the other positive horizontal vertex. At the positive vertical vertex use
$$
 Y(x,y)=P+\sin x\,e_1+\sin y\,e_2+
            (\sqrt{1-\sin^2 x-\sin^2 y}-1)e_3 .
$$
This is a translated unit sphere with the same unit-speed and unit-transverse conventions on the two arcs. Use coordinate reflections at all other vertices. All vertex formulas have the required reflection parities.

## Closing the altered planar sections

Choose $b>0$ small compared with the old planar squares. On each quarter arc measure the distance from each end by arclength. For distance through $5b$ prescribe the unit-speed traces of these models. From $5b$ to $6b$ multiply the continued signed angle rate by a smooth cutoff decreasing from one to zero. Up to $6b$ its magnitude is at most $3.21$ by continuity and compactness. The old curve here is straight. Restore the original tangent direction by adding an angle rate on $[7b,20b]$ proportional to a smooth nonnegative bump bounded by one with integral at least $8b$. Its magnitude is at most $6\cdot 3.21/8$. Use the same procedure at the other end with the reversed arclength direction there.

Relative to the old arc this changes the unit tangent by $O(b)$ and gives an integrated endpoint error $O(b^2)$. Take two smooth angle bumps of unit integral supported strictly inside the two old straight end intervals, independent of $b$ and disjoint from the changed portions. The derivative of the endpoint displacement with respect to their two coefficients has columns the left normals of the two old end tangents, up to signs. These are perpendicular. The implicit function theorem gives unique small coefficients $O(b^2)$ depending continuously on the clock that restore the exact endpoint. Uniformity follows from the fixed bump bounds and the orthogonal derivative. Integrate the resulting unit tangent from the first endpoint. Thus each revised arc has the same length and endpoints. Near either vertex it is the model trace, since its endpoint, unit tangent and signed angle rate agree. The displacement $\Delta$ has norm $O(b^2)$, first derivative $O(b)$ and bounded second derivative, with second derivative $O(b^2)$ outside the $20b$ end pieces.

Use the [transverse lift](./R940-a-flat-open-grid-on-one-thick-macro-motion-with-all-six-axis-feet-preserved.md#lifting-the-change-to-both-sides-of-every-crossing) to make a closed guide $G$. Add $\chi(r/d)\Delta(s)$ on each strip, using a fixed smooth even cutoff equal to one near zero and supported in $(-1,1)$ with values between zero and one. Sum both terms at crossings. Fix $d$ so small that all overlaps and all portions at distance through $20b$ from a vertex lie inside old planar squares, then take $b$ sufficiently small. Since $\Delta(0)=\Delta'(0)=0$ at each end, $G$ has exactly the new traces and the old unit transverse vectors on the grid. It is uniformly $C^1$ close. Outside the planar squares the change is small in $C^2$. Inside, the new second derivatives are diagonal in the two pure directions up to $o(1)$, with entry norms at most $3.21+o(1)$ and mixed derivative $o(1)$. These bounds follow by differentiating the two terms with $d$ fixed. The old metric there is the identity. This gives a uniform strict two-sided curvature bound below $1/R$ for the guide.

## An exact neighborhood of the whole grid

At each horizontal endpoint take the common smooth profile $q=h$ through $3b$, decreasing smoothly to zero before $4b$. Use $q=0$ elsewhere except for the profile at another horizontal endpoint. The signed curvature of the relevant trace has magnitude above $2.10$ through $5b$ for small $b$, since its magnitude at the vertex is at least $6.76/3.2=2.1125$. Thus $q^2/|k|<3.22$ on its support. Apply the [strip construction with vanishing speeds](./R940-attaching-a-prescribed-negative-curvature-profile-to-a-cylinder-without-a-positive-lower-curvature.md). One can apply it just on the extended model arcs up to $5b$ and use the identical cylinder outside the support buffer. This accommodates $C^2$ curves of lower regularity elsewhere on the grid.

In its normal geodesic coordinates this strip agrees exactly with the vertex model through length $2b$ for sufficiently small transverse width. To see this, at the endpoint extend the data by reflection. In the region $q=h$ the vertex model in the corresponding normal coordinates has exactly the specified metric, trace and initial transverse vector. Its mixed second form entry vanishes on that trace since the transverse vector there is constant. Its tangential second form stays away from zero on a smaller strip. The diagonal transport uniqueness and finite speeds of the cited construction now give the agreement on the shorter interval. This argument applies also to the perpendicular arc, using its own normal coordinates.

Use (1) to pull the strip back to the material chart for longitudinal distance below $b/2$. Taper the change $s-x$ to zero by distance $b$, keeping $r=y$. This fixed smooth coordinate map is locally invertible after shrinking the transverse width, since its first derivative on the centerline is the identity. It is identical for all clocks. In the overlap of two narrow strips at the endpoint, (1) and its exchanged version therefore give literally the same function $Y$ of the material point. In particular the metric there is independent of time.

At a vertical endpoint take the translated spherical model through length $b$ of each incident arm. On $[b,2b]$ blend with the straight transverse cylinder on the same circular arc, by a smooth convex interpolation depending on longitudinal distance. The two maps have exactly the same first jet on the arc. Each is independent of time up to the same translation. Thus the new metric in this portion is also common to all times. The principal curvature magnitudes on the centerline there are at most one, by the first-jet agreement and convex combination of the two second forms. Beyond $2b$ use the cylinder until a profile is reached.

For the assembled $Y$ on narrow strips the two-sided curvature test is strictly satisfied at the centerlines. The bounds are $3.22$ on the new end pieces, and on the intervening cylinders the bounds for the revised plane traces. All margins can be chosen independently of small $b$. For each fixed $b$ extend the bounds with a small loss to a common transverse width by compactness. The full second derivatives are uniformly bounded there too, taking a smaller width if needed. Indeed in normal coordinates the Christoffel symbols vanish on the centerline, and the coordinate transition (1) has bounded second derivatives there. The spherical interpolation costs no extra second derivative there since both first jets agree.

In the smooth version of the construction the strips are smooth in space with continuous dependence in all spatial norms at the fixed widths. For the transport argument this follows also from the characteristic proof. Smooth iterates have uniform first derivative bounds. At spatial order $j\ge2$, differentiate their scalar transports $j$ times in the longitudinal variable. Given the lower order bounds, the highest order terms are linear in the order $j$ derivatives of the preceding and current iterates with bounded coefficients. Along the characteristics a bound for these derivatives is then given by the integral majorant $B(z)=B(0)+C\int_0^z(1+2B(v))\,dv$ on the same width. Here $B(0)$ also majorizes the initial iterate. The equations recover mixed derivatives by induction. Compactness in successively lower norms and the uniform limit give the claimed regularity and continuous parameter dependence. Use smooth data inside the outer buffer for this argument.

## Inserting the strips in the closed surfaces

The maps $Y$ and $G$ agree to first order on each centerline. Use an inner cutoff equal to one on a smaller strip, vanishing outside the available width, with
$$
             |r\chi'(r)|+r^2|\chi''(r)|<\eta
$$
as in the [two-sided tube argument](./R940-attaching-a-prescribed-negative-curvature-profile-to-a-cylinder-without-a-positive-lower-curvature.md#retaining-a-full-cap-computation-with-a-strict-budget). At crossings use $1-(1-\chi(x))(1-\chi(y))$. Write $W=Y-G$. In an overlap $W=O(\min(x^2,y^2))$ and $dW=O(\min(|x|,|y|))$, by the uniform second derivative bound and first-jet agreement on both axes. In particular the mixed cutoff cost is $O(\eta^2)$ even arbitrarily close to the crossing. Elsewhere use just the corresponding one-axis bounds. The blended map changes $G$ arbitrarily little in $C^1$, with Hessian the convex combination up to $O(\eta)+O(\eta^2)$. The two-sided curvature bounds therefore persist with strict margin. The cutoff and transverse width can be chosen after $b$.

For the first input, this suffices. All maps stay $C^1$ close to the input, so the whole-sphere comparison against the changed designated pose remains below $.00346$. For the second input, take its smooth product-grid version and use smooth bumps above. Restore the original total area by the [scalar adjustment away from the grid](./R940-a-flat-open-grid-on-one-thick-macro-motion-with-all-six-axis-feet-preserved.md#a-physical-area-correction-away-from-the-strips). Indeed a fixed cutoff dilation which vanishes near the mirrors has area derivative uniformly positive when its excluded neighborhood is small. The total errors tend to zero, so the correcting scalar tends uniformly to zero. The spatial second derivative bounds make this adjustment small in $C^2$.

Now the area densities on each octant have identical mass by symmetry and coincide in an open boundary collar because the new grid metric is common. Their ratios to the density of the preselected clock tend uniformly to one, by the common starting area form and small physical $C^1$ changes. They have uniformly bounded first derivatives by the Hessian estimates above. Apply the [compactly supported transport on the fixed triangle](./R940-a-flat-open-grid-on-one-thick-macro-motion-with-all-six-axis-feet-preserved.md#compactly-supported-density-transport-on-each-disk). Its estimates are independent of the thickness of the collar. The resulting material changes are smooth, $C^1$ small and identity on a common narrower open grid. They give exactly the same area form on the whole sphere.

Before any final material change, use the two-sided tube argument cited above. The old family has a strict reach margin over $R$. Pairs outside the local charts remain separated, and on separated labels the old normal chord inequalities have a uniform margin. On close pairs the uniform bound $|\kappa|\le K<1/R$ gives the normal chord inequalities by the short-geodesic estimate. Thus the new embeddings have reach at least $R$. Reparametrizing does not affect that conclusion. The physical changes can be taken sufficiently small to retain the stated strict diameter estimate. All axial tracks are unchanged. In particular the same margin
$$
 .89648629622149-2(1.493223)(e^{.000036}-1)-5\cdot10^{-7}
       >.300145(2.986464750)
$$
is available. Apply the [critical-value argument for the simultaneous tests](./R940-a-flat-open-grid-on-one-thick-macro-motion-with-all-six-axis-feet-preserved.md#full-tube-and-landmarks) to the new initial sphere and the unchanged terminal interval of the axis trajectory. This proves the two displacement claims at one time.
