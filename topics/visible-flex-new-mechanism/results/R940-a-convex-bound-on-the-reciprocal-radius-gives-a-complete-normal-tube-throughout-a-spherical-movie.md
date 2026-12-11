# A convex reciprocal-radius bound gives the whole tube throughout a sphere deformation

Let \(U>0\) be a smooth function on the unit sphere with its round metric \(\sigma\). Write \(q=\nabla U,\ w=\sqrt{U^2+|q|^2},\ A=\nabla^2U+U\sigma\). For the physical surface
\[
 X(n)=C+n/U(n)
\]
the outward unit normal is \(N=(Un+q)/w\). In particular \((X-C)\cdot N=1/w\). The first and outward second fundamental forms, with the latter defined by \(dN\cdot dX\), are
\[
 G=(U^2 I+q q^\top)/U^4,\qquad II=A/(Uw).
\]
One can verify the second identity by substituting \(\rho=1/U\) in the radial expression
\((\rho^2 I+2\,d\rho\,d\rho^\top-\rho\nabla^2\rho)/
\sqrt{\rho^2+|d\rho|^2}\).

Suppose \(r\|A\|_{\rm op}\le 1\) and \(r w\le1\) everywhere. For each nonzero tangent vector \(v\),
\[
 \frac{|II(v,v)|}{G(v,v)}
 =\frac{U^3}{w}\frac{|A(v,v)|}{U^2|v|^2+(q\cdot v)^2}
 \le \frac{U}{w}\|A\|_{\rm op}\le 1/r .
\]
Both signed principal curvatures are therefore bounded. The support relative to \(C\) is at least \(r\). For a signed offset \(|s|<r\), the tangent map \(I+s\,dN\) in physical coordinates is nonsingular, and \((X+sN-C)\cdot N>0\). Radial projection of that closed offset to the sphere is an orientation-preserving local diffeomorphism and a covering. Since the sphere is simply connected and the domain is connected it has one sheet. At a fixed ray direction \(e\), its intersection radius has derivative \(1/(e\cdot N)>0\) with respect to the signed offset, so distinct offsets never share a point. Every point at distance below \(r\) has a nearest point on the compact surface, hence is on one of these normal offsets and has a unique nearest point. This gives reach at least \(r\).

Both hypotheses are convex in \(U\). The tensor \(A\) and the vector \((U,\nabla U)\) are linear in \(U\). Thus **any convex interpolation of a finite set of such positive radial reciprocals**, with arbitrary time-dependent spatial translations, retains the complete tube. A smooth choice of interpolation weights gives smooth physical time evolution. The criterion allows a permanent saddle: at one fixed direction and one fixed orthogonal tangent pair, require one directional value of \(A\) to be strictly positive and the other strictly negative on every section. Those two linear inequalities persist through the interpolation and imply negative Gauss curvature there. Material registration and equality of metrics are separate conditions.

If \(U\) is the restriction of a polynomial in \(n\) of degree at most \(d\), a finite spherical net can certify both bounds. For a unit tangent \(v\) at \(n\), the tensor value is
\[
 A(v,v)=D^2P(n)[v,v]-DP(n)\cdot n+P(n).
\]
Simultaneous rotation of \(n,v\) by a one-parameter rotation of unit angular speed makes this scalar a trigonometric polynomial of degree at most \(d\). The same holds for \(\alpha U(n)+\beta\,dU(v)\) when \(\alpha^2+\beta^2=1\). The maximum absolute value of the first family over \(n,v\) is \(\max\|A\|\); the maximum of the second family is \(\max w\). At a global maximum of either family, the first derivative along any such rotation vanishes after choosing the sign. Bernstein's trigonometric inequality applied twice bounds the second derivative by \(d^2\) times that global maximum. Rotate a maximizer to a net point by at most the angular covering radius \(\delta\), carrying its tangent vector along. If \(d^2\delta^2<2\), then
\[
 \max\|A\|\le\frac{\max_{\rm net}\|A\|}{1-d^2\delta^2/2},
 \qquad
 \max w\le\frac{\max_{\rm net}w}{1-d^2\delta^2/2}.
\]
At each net point the two tangent eigenvalues and the full gradient suffice. No net of tangent directions or times is required. For a cubed sphere with each coordinate in \([-1,1]\) divided into \(m\) equal intervals, use the normalized face-cell centers. A segment in the unnormalized cube face has length at most \(\sqrt2/m\) from its cell center; normalization shortens its speed because the face is distance one from the origin. Thus \(\delta\le\sqrt2/m\).

One can require positivity of \(U\) by applying the same maximum bound to a centered polynomial \(U-a\), for example with \(a\) midway between the recorded upper and lower values. For an initial containing ball with center \(O\), radius \(B\), and \(C\) strictly inside it, the exact initial-diameter condition is implied by the additional pointwise inequality
\[
 U(n)\ge
 \bigl[-(C-O)\cdot n+\sqrt{((C-O)\cdot n)^2+B^2-|C-O|^2}\,\bigr]^{-1}.
\]
This lower bound need only be enforced at the initial time.

The numerical implementation fits polynomials expressed as Legendre functions of linear forms in the three Cartesian coordinates. It uses the actual three physically repaired rolling sections, true marked and width directions, and both signs at a prescribed saddle. Its finite optimization constraints are independent of an eventual directed whole-sphere net calculation.

[Physical fit and exchange of the signed directional constraints](../scripts/r940_fit_a_common_radius_budget_on_three_whole_reciprocal_spheres_by_actual_mark_and_signed_curvature_constraints.py).

## Three realized finite spherical polynomials

The fit uses the complete physical sections produced after the high-curvature repairs. At each of degrees 6, 9 and 12, it returns three polynomials. At degree six, the three maxima of \(r\|A\|\) on the 2,562-point exchange mesh are .816220, .879214 and .901642 at \(r=.987\). The three maxima of \(r w\) are .703257, .702229 and .715446. The minimum sampled values of \(U\) are .238226, .259379 and .194617. The largest displacement at an old marked direction from fitting the new radial polynomial is below .000312. The other degrees do not inherit any certificate for degree six.

These are new physical surfaces. The earlier exact endpoint widths, the earlier free registration and its full metric residuals do not refer to these polynomials. Directed verification below uses the polynomial coefficients themselves, including a smooth material clock through the chosen finite markings.

[All nine reciprocal-radius polynomials and sampled constraints](https://github.com/Rogerhu12/math-research-public/actions/runs/48748885364/artifacts/16502384738). ZIP SHA-256 9182c5d23c4d2d91c54c783613b4610c762608c29df1877f9fd0c0c71db6632c.


## An explicit analytic sphere movie with a material saddle and strict global geometry

Fix the three degree-six coefficient arrays. On each half of the time interval interpolate \(U\) and its center affinely in a smooth increasing time parameter, taken flat at both ends. This gives a smooth movie on the whole closed sphere. The certificate evaluates 6,144 normalized cube-face centers, using 160-bit arithmetic on the actual binary coefficients and axes. The angular Bernstein denominator is \(1-36/32^2=.96484375\).

| Quantity certified on the complete sphere | Initial | Middle | Terminal |
|---|---:|---:|---:|
| Lower bound for \(U\) | .23020369 | .25171434 | .18597581 |
| Upper bound for \(.987\|A\|\) | .847318 | .913166 | .936490 |
| Upper bound for \(.987w\) | .728423 | .727762 | .741387 |

The convex interpolation therefore gives **reach at least .987 for every time**. The full initial diameter is less than **8.687957971**, and the separation of the two designated terminal axial points is greater than **9.961350709**. The unmarked endpoint Hausdorff separation under all Euclidean isometries consequently exceeds **.6366963694**.

The ten designated material directions at each endpoint and the middle time are normalized from their stored vectors. Transport each along the normalized linear interpolation between the consecutive directions. Keep an eleventh direction, the saddle, fixed. A directed subdivision into eleven time intervals gives pairwise unit chord distance greater than .0130012 along the complete eleven-point paths and rules out a vanishing interpolating vector. To construct a smooth material flow, use disjoint spherical cutoffs around these eleven paths, with radii less than one quarter of the separation. At time \(t\), the ambient tangent field for center \(m_i(t)\) is the cutoff times \((I-nn^\top)m_i'(t)\). The sum gives the exact prescribed motion at each center. It has a smooth flow on the compact sphere; the common time parameter can be flat at the middle and outer endpoints. Alternatively the strictly positive-definite Gaussian Gram interpolant of the velocities gives a global smooth field with the same eleven tracks.

At the fixed saddle, the same tangent frame gives one value of \(A(v,v)\) below \(-.01199999\) and the orthogonal value above .45489495 on all three sections. Convexity of these two signed inequalities preserves strict negative Gauss curvature at the same material site throughout the movie. The actual width, both endpoint arrays of material positions, translations and the two determinant signs were enclosed again. For the two signs, the largest labeled motions after alignment are greater than **3.1426915711** and **3.0224700196**, whereas \(.3D_0<2.606387392\).

This is one whole smooth physical movie with a smooth material registration, a persistent nonconvex point, a uniform tube, both signed material margins and a strict unmarked endpoint gap. No common metric or fixed-input machine-precision refinement follows from these inequalities.

[Full angular enclosures and the continuous material paths](https://github.com/Rogerhu12/math-research-public/actions/runs/48749943774/artifacts/16501994445). Archive SHA-256 c202e1438751e461c080846e045368770cfc2a2a6b6d1af1374f8e0fb857f017.

## The actual full material flow and a common area and mean curvature correction

On the certified degree-six physical family, take the Gaussian tangent velocity described above, with kernel \(\exp(4(n\cdot m-1))\). Its derivative flow gives the full registered first fundamental form at every point where evaluated. A run followed 642 base directions plus the eleven material trajectories. Across 17 time stations the smallest sampled angular Jacobian was .2382937, and the largest error at the prescribed marks was \(7.90\,10^{-10}\). Relative to the initial physical metric, the middle full spectrum occupied [.11414,9.37976], and the terminal spectrum occupied [.04399,66.88024]. These are finite mesh diagnostics of this specific smooth registration.

For \(B=U^2I+qq^\top\), the exact integrands of the area \(A\) and total outward mean curvature \(M=\frac12\int(\kappa_1+\kappa_2)dA\), relative to unit spherical measure, are \(w/U^3\) and \(\frac12\operatorname{tr}(B^{-1}(\nabla^2U+U I))\). Two independent product rules of latitude orders 32 and 58 gave the following.

| Section | Area | Total mean curvature |
|---|---:|---:|
| Initial | 85.42470727 | 35.19568362 |
| Middle | 86.88671137 | 35.35873977 |
| Terminal | 125.98297161 | 43.53682100 |

The two rules changed these entries across all 17 stations by at most \(1.3\,10^{-8}\) and \(2.6\,10^{-7}\), respectively. The endpoint area mismatch motivates a genuine change in the physical surfaces. If the continuous excess \(E_t=M_t^2-4\pi A_t\) stays positive, set \(s_t=\sqrt{E_0/E_t}\), \(d_t=(M_0-s_tM_t)/(4\pi)+\delta\), and \(Y_t=s_tX_t+d_tN_t\). The signed parallel surface formulas then give the same area and total mean curvature at all times where the parallel is regular and preserves orientation. The raw degree-six movie and the corrected movie are separate physical objects. The sampled excess exceeded 116.68. Testing the full corrected differential \(s_tdX_t+d_t dN_t\) gives two competing signed curvature bounds: \(s_t/\kappa_++d_t\) and \(-s_t/\kappa_--d_t\). Positive radial support adds \(s_t/w+d_t\). The coarse station data suggest a common \(\delta\) close to \(-.1355\); continuous certification requires the integrals and both signs at intermediate times.

For an oriented, embedded parallel with unchanged outward normal the diameter satisfies **\(\operatorname{diam}Y_t=s_t\operatorname{diam}X_t+2d_t\)**, even for a nonconvex original body. For each unit \(e\), the old supporting point has outward normal \(e\) and yields the lower bound \(s_th_X(e)+d_t\) for the new support. A supporting point on the new body also has normal \(e\), giving the reverse bound at its preimage. Applying the identity at both \(e\) and \(-e\) gives the width and then the diameter formula. A fixed \(\delta\) can improve the normalized tube, while the difference of the two endpoint diameters is independent of it.

[Area, signed mean curvature, registered jets, and the two parallel trials](https://github.com/Rogerhu12/math-research-public/actions/runs/48750546487/artifacts/16503102997). Archive SHA-256 4ad0694df21d276045ca479d273b183cab3029aa61923f32c6da1a2eebc109d5.

## The balanced signed parallel has positive finite tube and marked margins

Use the same three polynomial coefficient arrays, a 64 by 128 positive product rule, and 97 physical times. At each time the two extreme signed principal curvatures and the least radial support were refined on the sphere from independent angular starts. The resulting common offset adjustment was \(\delta=-.13335506130809\). The lowest sampled admissible radius was .79902272168, with the positive side active at \(t=.77083333\) and the negative side active at the terminal time. The numerical ratio to the initial diameter was .10498806. The two physical integrals of the corrected initial section were \(A=76.2611371383\) and \(M=33.5198944986\).

Farthest-point iterations and a four-variable tangent optimization produced original diameter candidates 7.8773155592 and 10.2528710763. Under the oriented parallel formula they give corrected estimates 7.6106054366 and 7.7526637075. The two old marked weighted alignments, now evaluated on the actual changed positions, gave 2.6729644402 and 2.5298016475, versus the numerical threshold 2.2831816310. With the original Gaussian clock, the corrected full material spectrum over the 17 available positions still ranged from .02269822 to 45.66213921. All numbers in this paragraph and the preceding paragraph are finite numerical results. They identify a modest positive margin for a full-domain two-sided tube calculation and a separate need to change the material map and the physical shapes to approach one fixed metric.

[Balanced offset, actual facing directions, curvature contacts and all registered first derivatives](https://github.com/Rogerhu12/math-research-public/actions/runs/48751564217/artifacts/16504520328). Archive SHA-256 831e2178b69010f31779c4e5a9dd3107515efd0a84f95c5c00363d9a144014c1.

### An all-time integral certificate for these particular polynomial inputs

In the latitude and longitude frame, the three components \(V=(U,q_1,q_2)\) and four entries of \(A\) are trigonometric polynomials of degree at most six in either angle with the other fixed. Varying either angle rotates the full frame by a fixed-axis rotation. The earlier directed physical certificate gives \(|V|<.752,\ U>.1859,\ \|A\|<.95\) on the whole time interval. For imaginary angular displacement \(i\rho\), the perturbations in the real and imaginary parts of \(V\) have Euclidean norms bounded by
\[
R=.752(\cosh(6\rho)-1),\qquad I=.752\sinh(6\rho).
\]
This follows by applying the trigonometric Bernstein derivative inequalities to every real scalar projection of \(V\), then summing the even and odd Taylor parts. The matrix bound on complex \(A\) is \(2(.95)e^{6\rho}\). Thus \(\Re U>.1859-R\) and \(\Re(V^\top V)>(.1859-R)^2-I^2>0\) at \(\rho=.03\). The positive square root extends uniquely to each strip. If \(u=.1859-R,\ k=u^2-I^2,\ z=.752+R+I\) and the complex matrix norm is at most \(b\), the two integrands have absolute values bounded by
\[
M=\max\{z/u^3,\ b(1+z^2/k)/u^2\}.
\]

Average over longitude by the \(n\)-point positive trapezoid rule. The resulting latitude integrand is even when \(n\) is even, since opposite longitude samples are paired. The positive Fejér midpoint rule in latitude integrates the first \(n\) cosine modes against \(\sin\theta\) exactly. Its weights come from integrating the cosine interpolant, and are positive by telescoping \(2/(4k^2-1)\). In each variable the integral error is at most twice the uniform Fourier tail, so the full unnormalized spherical integral has error at most \(4\pi\,8M e^{-\rho n}/(1-e^{-\rho})\), independently of time. All polynomial values come from directed samples and exact degree-six trigonometric reconstruction with two length-16 interpolations. The implementation checks the real row sums below four; bounds for these two binary64 products, positive quadrature reductions and density evaluation are included in its budget.

Parametrize each temporal half by \(\tau=(1+\cos\xi)/2\). On \(|\Im \xi|\le.18\) the separate real and imaginary changes of \(V\) satisfy the same bounds above with \(6\rho\) replaced by .18, since each endpoint has norm below .752. This gives a uniform complex bound for both integrated moments. Cosine interpolation at 160 Chebyshev roots gives the full-time absolute tail \(4(4\pi M)e^{-160(.18)}/(1-e^{-.18})\). The cosine coefficients and retained-tail norm are recomputed in ball arithmetic. Finally the scale and offset interpolants are checked by substituting them into the two scalar identities \(s^2(M^2-4\pi A)=E_0\) and \(4\pi d+sM=M_0\); product-to-sum and the coefficient \(l^1\) bound control both residuals. Here \(d\) excludes the common additive \(\delta\). A positive lower bound for the excess and scale turns those two residuals into uniform errors in the physical controls.

For every orientation-preserving regular parallel and positive scale the Gauss map is unchanged, so the positive Gaussian mass can be tested on the original fields directly. Its density relative to unit sphere area is \(U(\det A)_+/w^3\). The angular calculation encloses that integral at each of the three original sections. On a latitude-longitude cell, bound the second pure coordinate derivatives of \(F=U\det A/w^3\), giving a bilinear interpolation error \(e\). Write \(I\) for its four-corner interpolant and \(I_+\) for the interpolant of the four positive parts. Jensen's inequality and the bilinear error give the cell bounds \((\int I-e|\text{cell}|)_+\le\int F_+\le\int I_++e|\text{cell}|\). Exact sine-weighted angular weights integrate each linear latitude factor. This tests exact equality or a refinement under appropriate curvature compactness; a single finite strain floor does not follow from a pointwise curvature difference.
