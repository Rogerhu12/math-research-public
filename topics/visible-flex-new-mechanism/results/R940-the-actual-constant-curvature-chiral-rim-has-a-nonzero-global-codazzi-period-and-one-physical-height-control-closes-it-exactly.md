# The periodic mixed curvature of the actual chiral edge

## A constraint at the regular pole

Consider a rotational disk with metric \(d\ell^2+J(\ell)^2du^2\), \(u\) of period \(2\pi\). Write \(k,m,n\) for the angular, mixed and radial entries of \(dN\) in the orthonormal angular/radial frame of a \(C^2\) immersion. A cross term depending only on the radius is removed by an angular shift on each annulus. Codazzi gives
\[
 (J^2m)_\ell=J\,\partial_u n .
\]
For example \(\nabla_{e_u}e_u=-(J'/J)e_\ell\), \(\nabla_{e_u}e_\ell=(J'/J)e_u\), and the frame is parallel in the radial direction. At \(C^2\) regularity, equality of the mixed derivatives of the normal and the Gauss formulas give this identity in distributions. Integrating over the circle first shows that \(J^2\int m\,du\) is constant. It vanishes at any regular pole by boundedness of the second form and \(J\to0\). It also vanishes at a product circle of a cylindrical spatial collar. Consequently
\[
                         \int_{\rm rim}m\,ds=0 .
\]
Reversing the chosen radial direction changes the sign. Marking a given curve by any speed does not change the zero condition. This concerns a prescribed orbit of an exact rotational metric. The result supplies no positive ppm lower bound for approximately matching metrics.

## The integral on a real marked space curve

Let \(T=X'/|X'|\), \(n_F,b_F\) be its Frenet frame, and let \(N=a n_F+b b_F\) be the prescribed normal, where \(b=c/\kappa\), \(a=-\sqrt{1-b^2}\). For \(V=N\times T\), \(m=N_s\cdot V\). Since \((a,b)\) lies in one open semicircle, its accumulated angle is zero. The Frenet equations give \(\int m\,ds=-\int\tau\,ds\).

Let \(\theta\) be the azimuth of \(X'_h=(X'_1,X'_2)\). In the tangent plane of the tangent indicatrix the basis \(e_\theta=(-\sin\theta,\cos\theta,0)\), \(T\times e_\theta\) has connection \(T_z\,d\theta\). The Frenet normal lies in the semicircle centered at \(e_\theta\) when the horizontal turning determinant is positive. Thus its relative angle also has zero period. It follows that
\[
 \int\tau\,ds = I(X) = \int_0^1
 \frac{X_z'\det(X'_h,X''_h)}{|X'|\,|X'_h|^2}\,dt .
\]
For the curve with member SHA `26962c54494a9d0d1f18f6474791db6914d731a40fab1c61ec488c180b72917c`, the determinant is everywhere \(>64.21442\). The directed result is
\[
            -5.314272446\,10^{-9}<I(X)<-5.314270579\,10^{-9}.
\]
In particular its given boundary cannot be an orbit of *any* exactly rotational regular disk realizing these space curve and normal data. Its earlier complete positive geometric cap and both prescribed boundary curvature jets remain valid. A separate direct integration of \(\det(X',X'',X''')|X'|/|X'\times X''|^2\) is wider and by itself does not establish the sign.

## A new physical port with an exact zero

Use the saved, exactly periodic dyadic control heights \(b(t)\) of the degree-nine cardinal spline selected by the fourth sampled sine. Set \(X_\lambda=X+\lambda b(t)e_z\) and construct its normal from the same constant \(c\) using its own Frenet frame. The horizontal turning determinant is independent of \(\lambda\). Direct differentiation gives
\[
 I'(X_\lambda)=\int_0^1 b'(t)\frac{\det(X'_h,X''_h)}{|X_\lambda'|^3}\,dt .
\]
Let \(d\) denote the saved binary number whose decimal round-trip is 1.2572260206613837e-9. At every parameter in \([-d,d]\), the directed lower derivative exceeds \(8.45549429569\) and the upper derivative is below \(8.45549429739\). The curvature is \(>.24541518>|c|\) throughout, so the normal remains defined. Since \(-I(X)/I'([-d,d])\) lies strictly inside \((-d,d)\), the intermediate value theorem and monotonicity give a unique exact zero. Its enclosure is
\[
                  6.28499102809\,10^{-10}<\lambda_*<
                  6.28499323556\,10^{-10}.
\]
The definition uses the zero, the parent controls and the saved height controls, so no rounding of the root is part of the surface definition. This new spatial port has constant geodesic curvature and exactly zero mixed period. Its remaining spatial and intrinsic continuation conditions require verification on this specific object.

Native run **48474788330**, job **148907596328**, trigger **cada84258b79e4705c17137b05756005e4035f50**, artifact **16367647686**, ZIP SHA `999e6b083bcd1148117e840363a93a63440136a91732e127efd9fbc8b5f27e56`, member SHA `b3facff91ed2ab8c89171a5be0be8aa46fe519b82f3fcda8c3333c5415ddd89d`. The 192-bit Arb computation splits every one of 1024 exact knot intervals four ways. A centered Taylor integral uses its point coefficients through degree seven and bounds the next coefficient on the whole subinterval. It checks the derivative on the complete search interval.

## Whole physical meshes on the parent

Run **48472827637/J148901037275**, trigger **083afdc7dea3c57339ecbe70d2229afd2e8b13e2**, artifact **16365938058**, ZIP `f3b826e7eb2e1c061f84b28225a14922d165b767c95f1982d570f69adbdee895`, polygon member `fcc29f77626d384403573f737f5b294a378e50d759a827e0c7cd1e2aa9b7b2c0`. The 8192 true center-node intervals, complete derivative bounds and positive thermal comparison enclose the support between parallel convex polygons with ball radii .2999999995698904 and .30042090113626263 (convex hulls of a space polygon plus a Euclidean ball). They simultaneously enclose the exact perimeter in \([6.395658715553681,6.395658715559898]\), with all prefixes priced. The projected rim has angular derivative numerator \(>3.62773\) and horizontal radius \(>.56720\) about the chosen center.

For each of two independent angular/radial meshes, a dyadic convex combination of at most three sampled centers supplies an inner-ball ray intersection. A dyadic normal tested against every directed node supplies an upper support plane. Both are final witnesses independent of the floating feature search that proposes them. The resulting true radial ranges have maximum width below .000996 on both meshes. The ring labels use the same perimeter and spatial polar convention. The numerical piecewise-linear boundary energy relative to the corresponding flat mesh has spectra [.71172,1.40681] (1473 vertices) and [.71314,1.40278] (5249 vertices), rounded for display. Relative to independent ring mean tensors, the finer three-entry Gram extremes are .215144 and 3.836878. The worst elementwise vertex-to-smallest-edge singular-value uncertainty exceeds one on both meshes, so these spectral figures are discrete diagnostics. The ray position enclosures are directed. These computations all use the unadjusted 26962c54 shape.

Run **48474764189/J148907516516**, trigger **d1d98cc16378920905cf3038f21e5d36d885dbae**, artifact **16367336640**, ZIP SHA `aaa972790b0a5f5988ab0e37620f7a4fecc6e0a1e9248c9067c3d9ca3b7ffd1c`. See the [complete positive-cap certificate](R940-one-complete-thick-chiral-cap-has-constant-orbit-curvature-and-two-prescribed-intrinsic-curvature-jets-on-its-entire-parabolic-edge.md).


## The complete positive cap on the flux-closed port

The new input is the implicit exact root with member SHA `b3facff91ed2ab8c89171a5be0be8aa46fe519b82f3fcda8c3333c5415ddd89d`. Every polynomial coefficient of its height takes the interval (z+\lambda b) for the whole directed root interval. The old horizontal coefficients are exact. Those tables were used throughout the new near-contact and remote-pair proofs, thermal support integration, and two-jet correction.

All 1,035,264 remote ordered pairs passed with margin (>0.00008620395). The 16,384 fine boxes, with their 128 near neighbors in both directions, gave the local product (>3.41105219). The normal winds once around the vertical axis, its azimuth derivative numerator exceeds 1.12178660, and its vertical component remains below −.0441586868. The complete thermal correction loses less than .000004144770 of the regular curvature-radius budget. The new signed coefficient and its first two angular derivatives are bounded in absolute value by 600, 9,693,000, and 253,532,000,000, respectively. The positive singular coefficient exceeds (5.5086\,10^{23}) wherever the signed second-jet correction requires it. The remaining support-radius loss is (<1.454\,10^{-38}), and the marking Jacobian loss is (<7.613\,10^{-21}).

The resulting single positive cap has rolling radius (>.2999958552), center-based point radius (<1.409475032), and positive projected support at radius .286 with margin (>4.5199985\,10^{-6}). Its entire boundary has the prescribed constant geodesic curvature, exact zero integrated geodesic torsion, and transverse intrinsic curvature jets (K=0, K_\ell=\mathrm{binary}(.49), K_{\ell\ell}=0). This supplies a legitimate positive cap and keeps the remaining full-disk rotational metric and compatible negative collar as separate existence conditions. The directed mesh energy prices above continue to refer to the old port.

Native **48475418600/J148909661308**, trigger **ecc9fc46594cbbafaef563b03660c483f0997f41**, artifact **16368236095**, ZIP SHA `448aca5730bd782762de55c723cc1c846b971cfc92a87f7f4c252dd6b932f4f8`. The input digest and exact computation are in the [verification source](../scripts/r940_build_the_complete_positive_spatial_cap_on_the_exact_zero_codazzi_period_chiral_rim.py).


## Four semi-geodesic position derivatives and two full experimental disks

At the new rim let \(T,V,N\) be the angular, inward and normal frame, let \(s\) be boundary arclength and put \(\sigma=-c\), \(n=m^2/k\). Semi-geodesic Codazzi prescribes \(k_\ell=m_s+\sigma(n-k)\), \(m_\ell=n_s-2\sigma m\), and \(k n_\ell=\gamma-nk_\ell+2m m_\ell\). Differentiating once more uses \((f_s)_\ell=(f_\ell)_s-\sigma f_s\), \(\sigma_\ell=-\sigma^2\) at the rim and \(K_{\ell\ell}=0\). The full spatial edge derivatives are
\[
 X_\ell=V,\quad X_{\ell\ell}=-nN,\quad
 X_{\ell\ell\ell}=-n_\ell N-nmT-n^2V,\quad
 X_{\ell\ell\ell\ell}=[n(m^2+n^2)-n_{\ell\ell}]N-(2n_\ell m+nm_\ell)T-3nn_\ell V .
\]
They depend on the real nonharmonic data around the whole curve. The two calculations below evaluate the implicit height root at the midpoint of its isolating interval. Their sampling is numerical.

The first fits all three coordinates in a radial quintic spline and angular harmonics and restores all four transverse derivatives by the exact periodic boundary functions. The initial bulk uses the actual directed ray mesh as a position seed. In 48 complete trials the selected map has independent Gram eigenvalue range [.10946,3.83897], scaled absolute curvature peak 20.26231 at radius .9082551, and point radius 1.503230. The numerical pole coefficient \(X_{xx}\cdot X_{yy}-|X_{xy}|^2\) is \(-5.07023\,10^{-6}\). Native **48478078266/J148918489860**, trigger **af1e024b40b1c52dd3ff351e42eecd2a71db381b**, source **652e8cd8fa6b377f9850462a9383e9c5c15c58d7**, artifact **16368617711**, ZIP SHA `a590a82850fa922da2d03652b504b68c4d24ba4539df2aa2fcefee4f7d1fea90`, position SHA `8cd6274122a3d748f2b75c5febfe18d786068bd2ad502bb7a8b27e17a87c5d80`.

The second map imposes the pole constraints algebraically. For harmonic one the first three open-spline controls are \(0,c_1,3c_1\), for harmonic two the first two vanish, for higher modes all first three vanish, and for the constant mode the first two coincide. This changes the previously fitted binary controls by at most \(4.34\,10^{-19}\). A compact quadratic vertical term shifts \(X_{xx}\) and \(X_{yy}\) by the same vertical vector. The actual polar coefficient becomes \(+.00010337305\). The remainder of the circle trace is retained exactly after separating the first 256 angular harmonics for frequency-dependent extension. Eighteen new physical candidates were priced. Even the selected field's independent point radius is 5.82005 and its scaled focal peak is 948.54. The broad extension of its low angular modes carries the high transverse derivatives far into the cap. These two examples distinguish successful polar or boundary conditions from the full spatial requirements. Neither has a whole-cap tube certificate. The earlier rigorous whole positive cap is a different position function.

Native **48478352636/J148919385097**, trigger **8215a9ab8619e7a51d0253a6588e75db810def29**, artifact **16368737931**, ZIP SHA `f4cbbb8a8028e7b9fd007b52cae08abcfc198e85f19c052f577a4579cca330e2`, position SHA `cf7decd36659eef35f5a459d8e2b483eabecabe5fdbea050cf41bb05116bf7be`. See the [general polar second-jet test](R940-the-full-angular-mean-of-a-C2-disk-has-an-explicit-second-jet-polar-height-test-and-a-C2-revolution-completion.md).
