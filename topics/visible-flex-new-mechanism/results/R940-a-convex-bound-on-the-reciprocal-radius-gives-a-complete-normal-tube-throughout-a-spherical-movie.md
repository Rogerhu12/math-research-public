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

## A smooth closed saddle movie with two exact integrals, a uniform tube, and a strict intrinsic obstruction

Fix the common offset at the exact decimal \(-.133\) on the original degree-six family. The continuous moment calculation proves \(M_t^2-4\pi A_t>116.5542\) on the first temporal half and \(>154.0195\) on the second. The stored cosine series approximate the exact scale and offset with respective errors less than .000311 and .001117 at every time. The underlying scaled, signed parallels consequently have exactly constant area and total mean curvature when evaluated with the exact controls.

For \(p=q/U\), write \(B_0=I+pp^\top\). At radius \(r=.773\) the two curvature tests are positivity of
\[
 B_0-\frac{r-d}{s\sqrt{1+|p|^2}}A,\qquad
 B_0+\frac{r+d}{s\sqrt{1+|p|^2}}A.
\]
The support test is \(s/w+d>r\). In each longitude, latitude and time cell the six physical field components lie between their corner values plus or minus the bilinear interpolation remainder. For angular widths \(h_1,h_2\) this remainder is at most \(36(h_1^2+h_2^2)/8\) since the real component norms are at most one. The underlying field is affine in the physical time fraction. In a box \(|p-p_0|\le e\), use \(\|pp^\top-p_0p_0^\top\|\le e(2|p_0|+e)\); the spectral uncertainty in \(A\) is bounded by the maximum absolute row sum of its interval radii. Concavity of the least eigenvalue reduces each remaining scalar coefficient interval to its two endpoints. Complete adaptive subdivision left zero unresolved cells, at angular resolution 128 and temporal resolution 256 on the first half, and 512 and 1,024 on the second. These inequalities hold also along the path from zero offset to either outer test offset. Each such surface is an immersion with positive radial support and hence a single radial graph. The radial speed of a parallel along each fixed ray is positive. This certifies **embedding at every time and reach at least .773**. The material saddle remains negative because its normal map and the sign of its Gaussian curvature are preserved.

A complete integer box tree computes the largest chord between angular net points, including the one-unit rounding error at both ends. At a true diameter pair both directional height derivatives vanish. Along a unit spherical great circle,
\[
 |(n/U)''|\le(2W+a)/l^2+2W^2/l^3,\qquad
 l\le U,\quad w\le W,\quad \|A\|\le a .
\]
Taylor's theorem at the two maximizing feet adds at most this bound times the squared angular covering radius. The raw initial diameter lies in \((7.8771929,7.8876615)\), and the raw terminal diameter lies in \((10.2521528,10.2707562)\). The oriented parallel diameter formula, the exact-scale enclosures and the true marked jets give
\[
 D_0<7.621662,\qquad \delta_E>.06290998,\qquad
 m_+>2.67118426,\quad m_->2.52817923,\quad .3D_0<2.28649845.
\]
All these are simultaneous statements about the same closed movie.

There are two different intrinsic obstructions. For this fixed physical path the positive Gaussian masses are rigorously enclosed by
\[
 [13.87365,14.09691],\quad [15.26647,15.51594],\quad [14.04784,14.37922]
\]
at the initial, middle and terminal sections. These enclosures rule out exact isometry under **any** material registration between the initial and middle sections. The separate finite metric lower bound uses the actual prescribed trajectories of just two marks. At \(t=13/16\), the spatial chord and its two end tangent-angle losses give intrinsic distance greater than 6.47542554 for zero-based labels 2 and 1. On the initial section the saved chain of fifteen true chords, each shorter than twice the relevant reach, gives intrinsic distance less than 2.91172032 by the reach arc bound. For any common comparison tensor and any maps preserving those two correspondences, the squared distance ratio is at most \((1+\epsilon)/(1-\epsilon)\). Hence **\(\epsilon>.66362860\)**. The positive-mass test and this two-label test have different registration and approximation hypotheses.

As an independent physical change, 25 reciprocal-radius coefficients and 84 positive spherical clock directions were released at both the middle and terminal sections, retaining both integral formulas. Finite differentiation of actual changed shapes and clocks agreed with the full spectral derivatives to \(9\,10^{-10}\). Both sections accepted 32 physical/material steps. On 2,573 independent directions at 17 times the changed terminal range was [.02954,34.06767] and the least sampled radius across the whole trajectory was .80277. The preceding strict geometry belongs to the pre-update body. A subsequent construction must release the two conflicting marked trajectories and correct the middle positive Gaussian mass.

[Continuous moment and positive Gaussian mass enclosures](https://github.com/Rogerhu12/math-research-public/actions/runs/48756754535/artifacts/16507281500). Archive SHA-256 40a2f75b8e7f8eacd049c92b0e0f1104b525a2c35c2be4cc6a82625ee9e514a4.

[Complete tube, signed alignments, diameter tree and finite marked chains](https://github.com/Rogerhu12/math-research-public/actions/runs/48756754535/artifacts/16507202358). Archive SHA-256 f8ad767fe8779a4572ebc6fb0c4613f86fc81a4bce8f21d4727f83434b3dea90.

[Changed physical arrays and the independently registered new path](https://github.com/Rogerhu12/math-research-public/actions/runs/48756754535/artifacts/16507871465). Archive SHA-256 01b7a432b1ae84636724163d286bfff596bede9b0b54a1b578be8da0c346ff30.

## Nine positive Gauss mass continuations with freely chosen mark trajectories

The two length obstructions and the four-label branched-cover obstruction concern specified labels on the previous balanced spheres. Starting from the actual 32+32 physical updates, this experiment changed both the surfaces and the trajectories. With the reciprocal radial function $U$, the donor is $V=1+\eta P_2(n_y)$ for \(\eta=0,-0.4,0.4\). Write \(w^2=U^2+|\nabla U|^2\) and \(A=\nabla^2U+U I\). We solved
\[
 P(U+\beta V)=P_*,\qquad
 P(U)=\int_{S^2} U(\det A)_+ w^{-3}\,d\Omega .
\]
For each new shape we again used the scale and parallel displacement from the preceding area and integrated mean-curvature identities. The mass $P$ is unchanged by a regular oriented parallel surface with positive differential and positive scaling. All nine donor/target choices had roots at all 17 times. At the common target 13.984344539928305 the largest mass residual on the 112-node latitude rule was below \(8\times 10^{-10}\). The uncorrected range on the search rule had been 13.69170468 to 15.38965878. The root derivatives had strictly negative sampled ranges separately in each candidate.

New material trajectories consist of a time-dependent spherical rotation and a spherical Möbius transformation. The actual candidates used terminal boost 0.45. Independent evaluation on 642 directions, with the two witness measures freely selected, gave the following numbers. Columns for the radius and diameter describe numerical checks.

| \(\eta\) | initial diameter | terminal minus initial diameter | radius / initial diameter | two terminal marked RMS bounds | generalized metric eigenvalue range over 17 times |
|---|---:|---:|---:|---|---|
| −0.4 | 7.92939035 | .13222052 | .11951779 | 2.45990420, 3.25483001 | .07200688 to 12.21641194 |
| 0 | 8.15789880 | .11757861 | .12176296 | 2.51096036, 3.43046810 | .06702726 to 14.75653833 |
| +0.4 | 8.24106276 | .10872793 | .12409413 | 2.51730476, 3.47802772 | .06850634 to 15.69800420 |

Each pair exceeds 0.3 times its own initial diameter. Every time and angular integration reported in this continuation is finite. A uniform root bracket, continuous geometric bounds and a common metric certificate remain open for these particular new shapes. The theorem above with radius .773 remains attached to its own earlier two-integral trajectory.

Source `scripts/r940_change_the_gauss_mass_of_the_actual_equal_moment_spheres_and_release_the_mark_trajectories.py` and its three-integral configuration reproduce the run from the retained physical arrays. The external source member for subsequent continuation is `actual-three-integral-released-mark-sphere-0.npz` in run 48758895729, artifact 16510105209, ZIP SHA-256 `4db02ae3e5c47e5c04dd6e50e9a7f7818c966f713ab24332bd30212fc513864e`.

## Changing the physical shapes and the positive coordinate maps on the same three-integral level

We continued the first saved candidate in the preceding table. For the donor \(v\) and the columns \(e_i\) of the reciprocal radial field, let \(P\) be the integrated positive Gauss curvature. The actual physical tangent to its prescribed value is \(T_i=e_i-v(DP[e_i]/DP[v])\). Each finite proposed step recomputes the scalar mass root and the scale and normal offset for the area and total mean curvature. The material update composes globally positive spherical maps. A small uniform part in the endpoint measures avoids the ambiguity that a maximizing signed measure can have among its best rigid motions. The full derivative checks at the initial two tested sections agreed with centered differences to below \(4.9\times10^{-9}\) in the metric and \(2.2\times10^{-9}\) for the two marked observables.

The middle section accepted 12 steps and the last section accepted 10. Their final working-grid eigenvalue intervals were [.23175305,4.37587626] and [.14633230,6.77275898]. At 17 times on an independent 2,562-direction grid, the complete interpolated physical and material movie gave [.13141900,7.36224361]. The signed terminal RMS values were 2.40918696 and 3.22900037, against 2.37881711 required on that grid. The new diameter changed from 7.92939035 to 7.80527564. The positive Gauss mass residual on the independent angular rule was below \(1.72\times10^{-11}\).

The radius supplied by the sampled signed focal and positive-star criteria over this movie was .72660131. The initial diameter requires .79293904. Both optimized working sections separately exceeded .82308. This difference requires checking the intermediate shapes and the independently located geometric contacts. The new physical shape change was .03316 and .08587 in coefficient norm at the two sections. Its finite geometry requires its own validation.

The reproducible next input is `changed-complete-registered-three-integral-movie.npz` in run 48761037802, artifact 16510483514, ZIP SHA-256 `1d0461918c0786385423cd9868bc78a33a8be60bae0dfc24d8bc619f5bbc1792`.

## Every section changes at its own signed focal and support contacts

A common parallel displacement of .03 and 192 accepted physical shape and material-map steps changed the preceding three-integral movie. Each of its 16 moving sections used the derivatives of both signed focal inequalities and of the center support on the actual spherical normals, retaining the independently located physical contacts.

At 33 times including interstitial times, on 2,562 directions, the three measured budgets were .77947547 for positive focal curvature, .92322115 for negative focal curvature and .99519199 for the center support. The new initial diameter 7.98939035 requires .79893904. The smallest positive focal radius occurred at time 23/32. The two signed marked values 2.40650155 and 3.31669398 exceeded 2.39681711. The terminal diameter was 7.71011343. The generalized metric eigenvalues spanned [.17378255,5.62482289], and the integrated positive Gauss mass residual was below 1.71e−11 on the stated rule. These are finite measurements of the changed family.

The newly measured imbalance allows another common parallel displacement, adding to the first and third budgets and subtracting from the second. Such a change also alters the marked motion and adds twice the displacement to the initial diameter. The source member `complete-three-integral-contact-corrected-spherical-motion.npz` and the 17 independent material-map corrections are in run 48761898094, artifact 16511705355, ZIP SHA-256 `d752eed45fc44d6cb89f8c891364c83f0b47aa60eab28a5b7f4947c4172a325a`.

## A nonquantized positive Gauss mass has a physical transverse variation

Let \(X:S^2\to\mathbb R^3\) be a closed real analytic oriented embedding, \(S=dN\), \(K=\det S\), \(M=\frac12\int\operatorname{tr}S\,dA\), and \(P=\int K_+\,dA\). If \(P\notin 4\pi\mathbb Z\), a smooth, locally supported normal velocity has \(DP<0\). If also \(M^2-4\pi A\ne0\), this gives three independent physical variations for the three functions \(P,A,M\), where \(A\) denotes total area.

For a normal velocity \(fN\), differentiation of the oriented Gauss map area form, or differentiation of the shape operator followed by the Codazzi identity, gives
\[
 \delta(K\,dA)=-\operatorname{div}(\operatorname{cof}S\,\nabla f)\,dA.
\]
The analytic zero set of \(K\) has area zero, since Gauss–Bonnet rules out identically zero curvature. Differentiation under the integral is therefore valid and gives the integral of this divergence, with its minus sign, over the positive region. Locally the real analytic zero set is a finite union of points and analytic arcs meeting at finitely many singular points; compactness gives a finite decomposition. Zero arcs with positive curvature on both sides cancel from the outward boundary integral. Points contribute no flux, as is seen by removing disks of shrinking perimeter. Thus only the arcs separating opposite signs enter the flux.

Suppose all these separating arcs have constant Gauss normal along their lengths. Their images and the singular boundary images lie in a finite set of directions. Take the interior of the nonnegative-curvature region, retaining zero arcs with positive curvature on both sides. The Gauss map degree on this domain is constant on the complement of its boundary image, since the complement of finitely many points on the sphere is connected. At every regular direction there the degree counts exactly its positive-curvature preimages. Sard's theorem and the area formula then give \(P=4\pi m\) for an integer \(m\). This contradicts the hypothesis.

Consequently some open separating arc has nonconstant Gauss image, and on a smaller analytic subarc its tangent \(T\) satisfies \(dN(T)\ne0\). The shape there has rank one, with unit kernel vector \(e_0\) and nonzero trace. The exterior conormal \(\nu\) to the positive region satisfies \(\nu\cdot e_0\ne0\). In a small patch containing only this arc, choose a smooth defining function equal to signed distance to the arc, increasing out of the positive region. Multiply it by a nonnegative bump and the locally constant sign of \(\operatorname{tr}S\). The outward flux of \(\operatorname{cof}S\nabla f\) is the integral of \(|\operatorname{tr}S|(\nu\cdot e_0)^2\) against that bump and is strictly positive. This construction applies also to higher odd orders of curvature vanishing. If the zero is regular everywhere on the separating arcs, the single velocity \(f=-(\operatorname{tr}S)K\) has the explicit price
\[
 DP[f]=-\int_{\{K=0\}}
  (\operatorname{tr}S)^2\frac{(e_0\cdot\nabla K)^2}{|\nabla K|}\,ds .
\]
A single ordinary fold suffices for strict decrease in this formula.

For a radial analytic embedding \(X=n/U\), the physical normal component of a variation \(\dot U=v\) equals \(-v/(Uw)\), \(w^2=U^2+|\nabla U|^2\). Approximate the required smooth \(v\) in \(C^2(S^2)\) by a finite spherical harmonic polynomial. The strict derivative persists by the integral formula. Parallel displacement and positive scaling keep the Gauss mass constant where the parallel differential preserves orientation. Their derivative on \((A,M)\) has determinant \(8\pi A-2M^2\). Together these are three physical directions with nonsingular derivative. Within any resulting finite analytic parameter family, the derivative of \(P\) is continuous by dominated convergence at every parameter, since the curvature zero set there has area zero. Hence the ordinary implicit function theorem gives exact nearby corrections of all three integrals. On a compact time path satisfying the same strict hypotheses, finitely many harmonic donors and a time partition of unity give a single time-dependent donor whose transverse derivative is uniformly negative.

This local theorem does not quantify the radius of the implicit neighborhood. The first directed computation for the changed spherical path, using a fixed donor and a \(192\times384\) angular grid, left all 64 terminal time boxes open. Its midpoint mass enclosures and derivative enclosures came from the exact identity \(P=4\pi-\int_{\{K<0\}}K\,dA\). The retained intervals are in run 48762418667, artifact 16510093734, ZIP SHA-256 `dcb8f74343d11fd197f56a0ee51e1af10baec49167dc9bbbcf5c97e7835bbc4c`. Separate enclosures on the two sides of the scalar root and a finer angular rule are required for the specific subsequent continuation.

## Balanced focal radii and an independent low spectrum on the same closed spheres

The 192-step physical path was reevaluated at 65 times on 10,242 directions. Its controlling positive focal, negative focal and support radii before the next displacement were .76900105, .92322115 and .99291517, occurring at three different times. A true common parallel displacement of .07711004982119735 balanced the two focal budgets. We then changed the terminal material correspondence through 26 positive spherical map updates, applied with a smooth temporal multiplier. The initial diameter was 8.14361045, the terminal diameter was 7.86433353 and the sampled radius was .84611110 against .81436105 required. The signed terminal displacements were 2.46900176 and 3.40553686 against 2.44308314 required. On 65 times and 2,562 independent material directions, the complete relative metric eigenvalues lay in [.17915315,4.77451842]. The positive Gauss mass residual was below 1.80e−11 on the finer integration rule. All these figures are finite checks on this particular changed movie.

The first eight ordered nonconstant Laplace eigenvalues were separately computed on the unmarked physical chord surfaces at five times, at two resolutions. On the finer mesh the second eigenvalue changed from .35498983 in the initial section to .25077749 at three quarters, and the seventh from 1.11970442 to .88921247. These intrinsic diagnostics are independent of the material clock. The corresponding physical shape derivatives include the normal offset, scaling and implicit positive mass correction. Centered perturbations checked all eight at both endpoints, with maximum absolute discrepancies 3.83e−10 initially and 6.40e−5 at the last section. Neither those numerical values nor a complementary nonconforming finite-element calculation constitute a continuum eigenvalue certificate.

The external next input is `actual-balanced-three-integral-sphere-with-new-positive-registration.npz`, accompanied by the saved eigenvalues and their 48 physical derivative columns, in run 48765064136, artifact 16513111265, ZIP SHA-256 `81ea23dc816e7a93e85fc47385816f5371c1a766f1f2b9e7573cf12b39a94e7d`.

## The low unmarked spectrum responds to changes of the initial, terminal, and three-quarter spheres

We varied the true initial and terminal physical reciprocal fields together, keeping one pair of integrated area and mean-curvature targets and correcting positive Gauss mass separately on every new shape. The ordered low Laplace eigenvalues supplied geometric derivatives independent of material registration. Eight paired endpoint steps reduced the maximum absolute logarithmic discrepancy of the first eight endpoint eigenvalues on the working mesh from .09078 to .02174. Ten further physical steps acted at three quarters of the time path.

On the independent finer mesh, eigenvalue number two was .34813352 initially, .34176403 at three quarters and .34085163 at the end. The preceding shape had given .25077749 at three quarters. Eigenvalue number seven was 1.11095138 initially, 1.13333665 at three quarters and 1.13456339 at the end. At the untouched middle time the second eigenvalue was .26205810, so the remaining spectral variation concerns an actual intermediate shape.

Across 33 times the complete material metric had sampled eigenvalues .18700588 to 4.76586232. The initial diameter grew to 8.24509060, the terminal diameter was 7.93887072 and both marked displacements, 2.48045696 and 3.33345907, exceeded 2.47352718. The middle interpolation had a sampled normal-tube budget of only .63156875 against .82450906 required, although both endpoint budgets exceeded .86107 on the working geometry grid. These results identify the intermediate shape and curvature constraints that an extension of these endpoint and three-quarter changes must meet.

Separately, on the preceding 192-step path, the directed whole-sphere computation at angular resolution 384 validated the integrated positive-mass root throughout 83 complete time intervals. There remained 47 intervals in only the original sectors 2, 3, 14 and 15. No global scalar-root conclusion follows from the open intervals. The saved proof covers are in run 48765285491, artifact 16512009035, ZIP SHA-256 `7f86ae4fdb475b993d8595f43105e111200c16066983bcfe4ccd96b63b33dba5`.

The actual next physical input `complete-spherical-movie-after-paired-spectral-shape-changes.npz` and the individual physical corrections are in run 48766878709, artifact 16513613323, ZIP SHA-256 `bfcde2e9b68db7f4d72cff380d352d060318b7c123eb8ceaebd0ccb3dff64b47`.

## A single positive-Gauss-mass root joins across all 130 closed time intervals

Use the 17 coefficient vectors of the 192-step physical sphere and their affine interpolation in the original segment coordinate. Add the donor field multiplied by a scalar. The target is the exact binary64 value stored as `target` in the physical input (approximately 13.98434454). The first certificate proved 83 closed time intervals using a root bracket centered at zero. The four original segments numbered 2, 3, 14 and 15 contained the 47 remaining intervals.

On those intervals the 65 saved physical coefficient vectors supply scalar center predictions. Each prediction is the binary scalar projection of the difference from the original segment onto the donor. Take its piecewise affine interpolation and use a parallel bracket of half-width .014. A directed angular calculation on 448 by 896 spherical cells bounds the mass at each of the two scalar ends at each time midpoint. It bounds the time derivative along the moving center on the entire time box, and the scalar derivative on slices of width at most .0045. The resulting 47 closed intervals all have strict opposite endpoint signs and strictly negative scalar derivative. The recorded margins already deduct the product of time half-width and the time derivative bound. The old and new intervals partition the entire path.

At each of the seven interfaces between the two brackets we checked the derivative on the **convex hull** of the two scalar intervals at that time. The seven upper bounds, in order, are below −3.1282, −3.4708, −4.6081, −4.8578, −5.6171, −3.8528 and −3.9428. Both roots at the interface therefore agree. On contiguous new boxes the endpoints of the center line agree by construction. Continuity and strict scalar monotonicity give a unique continuous selected root on this union. This establishes the all-time root of the positive-mass integral used in the construction. The all-time scale and parallel-offset bounds, focal tests, marked displacements and common metric of this particular corrected field are separate conditions.

The complete 47 new records, 65 center values and seven interface hulls are in `joined-positive-mass-root-enclosures.json`, run 48767933366, artifact 16513851839, ZIP SHA-256 `ec8fdfa4680ac028eda76f4e8351e99319fb505b2cf5ebd0db9b51786460cd55`. The 83 reused records are in the preceding certificate for this same 17-knot input.

## A physical correction at all 31 intermediate sections restores part of the two signed focal budgets

The saved 33-section sphere with changed initial and terminal shapes was corrected at each of its 31 interior nodes. At every accepted step the full reciprocal radial field varies on the positive-Gauss-mass level. Physical directions act on the ordered spectrum of the sphere and on both signed principal curvatures. Material directions act on the complete two-dimensional metric. The 217 accepted physical and registration steps were followed by a separate evaluation at 65 times, on 10,242 directions for the curvature and 2,562 for the material metric.

The corrected path gave a sampled minimum radius of .7063473859, against .8245090604 required by its own initial diameter. The positive-focus, negative-focus and center-support bounds separately had minima .8111294459, .7063473859 and 1.0245711214. The negative-focus minimum occurs at time 15/64, midway between two successive correction nodes. The preceding interpolation had given .63156875.

The initial and final diameters were 8.245090604 and 7.938870723. Both terminal marked displacements remained above .3 times the initial diameter, at 2.48045697 and 3.33345907. The full sampled metric spectrum, relative to the actual initial metric, extended from .21253896 to 4.76586232. The largest absolute log discrepancy among the first eight ordered eigenvalues at nine test times was .13064869. At one half the second eigenvalue increased from .26205810 to .32601820, against .34813352 initially. The greatest residual in the numerical positive-mass equation was below 2.28e−11.

The 33 accepted physical fields and their material corrections are in `complete-sampled-physical-bridge-and-new-material-layers.npz`. The independent true-time evaluations are in `independent-sixty-five-times-of-the-restored-spectral-spheres.npz`, run 48769256707, artifact 16517520274, ZIP SHA-256 `212c1fd230a28dd8ee4d3bca015977258f750267744d8db3561199455c9f9243`. The exact mass-curve theorem above concerns the earlier 17-node coefficient path.

## Both Steiner moments admit a single real inverse on the entire proved Gauss-mass curve

On the preceding 17-node physical path, use the seven joined scalar corridors and their 130 time intervals. In each original time segment the actual certificate gives the two real scalar ends. Recenter a rectangle on their midpoint, extend each end by .001, and retain all material directions. The reciprocal field on every one of these rectangles satisfies $U>.10493120$. The vector $(U,\nabla U)$ has length below .81345702 and the Frobenius norm of $\nabla^2U+UI$ is below 2.02322402. In particular the continuous positive-mass root already constructed gives an embedded radial sphere at every time. Its negative Gauss mass is the fixed positive mass minus $4\pi$, approximately 1.417973926, at every time.

Integrate area $A$ and total mean curvature $M$ over the sphere. The angular rule is positive Fejér integration in the latitude and periodic trapezoidal integration in the longitude. The physical fields have separate trigonometric degrees at most six. The real lower bound on $U$ and upper bounds on the gradient and Hessian give a complex angular strip, with $\operatorname{Re}[(U,\nabla U)\cdot(U,\nabla U)]>0$. One-at-a-time complex ellipses in the segment coordinate and scalar donor coordinate likewise bound both analytic densities. Each segment saves a two-variable Chebyshev polynomial for each integral and an absolute uniform defect. The discrete cosine coefficients use directed cosines and bound the *sum* of the individual rounding errors. The positive real root does not require analytic dependence on time for this enclosure.

On 90,372 parameter boxes covering the selected root, $E=M^2-4\pi A>77.15391983$. Take the uncorrected first raw sphere as the physical reference for the two Steiner moments. Its $E_*$ is in $[164.70281697,165.30577376]$. The real scale $s=\sqrt{E_*/E}$ lies between .46363117 and 1.46374363. With the stored common offset .1362766572648573, $d=(M_*-sM)/(4\pi)+.1362766572648573$ is between −.69935468 and .33608962. These formulas now specify actual continuous scale and offset controls on the entire root. Regularity of the resulting parallel must also be established before using its geometric area and total mean curvature. The sufficient test using a single Frobenius curvature bound and the radial support clears 88,832 boxes. It leaves 1,540 boxes and has minimum −.15618778.

The independent polygonal Gauss-map calculation used 272 true stations, including duplicated shared endpoints, and 256 intervening time intervals. A continuous linear approximation to $\det(\nabla^2U+UI)$ on each triangle determines an oriented negative domain. The maximum error from replacing the true sign region was below .000003513. With the one-form itself linearly interpolated on each cut edge, its error reached .061096. The resulting worst scalar interval width was .032000002. This calculation locates the error at the cut edges and does not sharpen every previous bracket.

The moment polynomials and inverse boxes are in run 48776634177, artifact 16518887094, ZIP SHA-256 `c2f9e211c2aceda809e0b6fa6b42718d473f3742950e2fb8856538d6cb49b307`. The polygonal cut output is in run 48776627807, artifact 16519027141, ZIP SHA-256 `a1c504f7b89d1844bce135d9318a742ae69cdfe913076079b13ed4298fd52920`.

## Boundary integration at the actual implicit endpoints and a new connected-path test

For the 192 physical steps of the exact positive Gauss mass construction above, retain each original spherical polygon selected by the sign of the rounded piecewise affine determinant. On each of its cut edges integrate the actual transgression one-form, including its $-\cos\theta\,d\phi$ term, by 16-point Gauss quadrature. The real interpolation uses eight nodes in each angular coordinate. Each of the six input fields is a trigonometric polynomial of degree at most six. For spacing $h=\pi/512$, the single-coordinate interpolation remainder is bounded by $4(6h)^8\cdot576/8!$. The transverse interpolation operator has norm below 2.5 and the computation budgets $2\times10^{-9}$ for each of the six inputs. On the segment parametrized over $[-1,1]$, complex displacement with Bernstein parameter 1.2 gives $s=6h\sinh(1.2)$. The certified global bounds $U>.10493, W<.81346, |A|_F<2.02323$ keep both the reciprocal denominator and its square root away from zero in this ellipse. For the actual one-form the resulting integration tail per unit coordinate length is less than $10^{-9}$. After subtracting the earlier interpolated boundary value, add the earlier determinant sign misclassification error on that same polygon. This uses a consistent orientation across every shared triangle edge. The 272 individual curvature mass windows have width at most (7.02346\times10^{-5}), including an edge contribution of at most (3.37118\times10^{-5}). They give the following ordered windows for the unique physical correction through the signed derivative bound already proved:

| station | lower bound for β | upper bound for β |
|---|---:|---:|
| initial | −.000016730284 | .000059744411 |
| final | .000082280734 | .000115599239 |

The largest of the 272 individual β widths is .011122898. The already proved time derivative bounds leave some interstation widths as large as .032. The scientific input is `20261211-direct-sixteen-point-gauss-boundaries-of-the-physical-implicit-curvature-roots.json`. Its boundary output is `high-order-gauss-boundary-integrals-and-enclosed-physical-roots.npz`, native artifact 16519627822, external ZIP SHA-256 `7b49709effcd9638baedc3c568c5e25374b79e6d64a95816b02eed3e8a0a31a3`.

On the separate later physical family, twenty accepted terminal physical and material steps were followed by a time-varying scalar coefficient mixing the two previous shape inputs. At every time this interpolant acts on the physical coefficients before re-solving all three scalar conditions. The calibration used 65 stations, then 12 and seven new contact stations. The complete stored 84-station piecewise motion was independently evaluated at 167 times. It gives finite initial and final diameters 8.245090604 and 7.946132372. The two signed terminal marked bounds on the test sets are 2.47653016 and 3.31783380 against the threshold 2.47352719. The whole-metric generalized eigenvalues range from .20071863 to 4.74044429. Both extreme ratios occur at 61/64. The lowest three geometric budgets at those times, over all tested directions, are .68626961, .74843080 and 1.02491192, against the required .82450906. Thus observing admissibility at isolated shape amplitudes at each time does not supply a continuous selection of admissible amplitudes. This last numerical family and its marked amplitudes have separate input data from the rigorous endpoint windows above. The independently evaluated candidate is `complete-new-physical-curvature-stations-and-metric-validation.npz`, external artifact 16519038957, ZIP SHA-256 `5b91c27c4a7682e7eaf8caea710ca8b9922d381d1cb2393e94bff3c056607d5e`.

The next construction solves for one connected curve in the two-dimensional physical set $(t,\alpha)$. The complete grid of 193 by 49 points has a physical root at every point. Edges include a separately evaluated midpoint and an explicit bound on the change of the scalar root. A first graph search maximizes the least vertex or midpoint normal budget. A second chooses a short path that maintains a working budget of .83450906. The search found 120 successive knots. Independent higher angular quadrature and 40,962 physical directions at each of 596 actual times give lower sampled budgets .8330199820, .8337257910 and 1.0681013727 for the two focal signs and the supporting distance. The same material and shape endpoints give $D_0=8.245090604$, $D_1=7.946132372$ and signed mark bounds 2.476530165 and 3.317833801 against 2.473527181. The three Gram components measured against the initial tensor at 43 times yield generalized eigenvalues between .19392910 and 5.07688839. Thus the physical repair clears all sampled marked and geometric thresholds together. A continuum normal certificate for these 119 edges and the common metric estimate are still required. The endpoint-root theorem in the preceding paragraphs concerns the earlier 192-step path. The connected motion is stored in `whole-sphere-motion-along-the-geometrically-connected-physical-level-set.npz`, artifact 16520991207, external ZIP SHA-256 `64abaefaa389e09ca04231f8de3715d04bfecae85944e963c8dea761d196da78`.

## One embedded sphere motion preserves all three curvature and area integrals throughout its entire time interval

Use the continuous scalar root, real scale \(s>0\), and signed offset \(d\) already proved above for the 192 physical changes. Write \(U>0\), \(g=\nabla U\), \(w=(U^2+|g|^2)^{1/2}\), \(A=\nabla^2 U+UI\), and \(B=I+gg^\top/U^2\) in an orthonormal spherical frame. The outward shape operator of \(X=n/U\) is similar to the real symmetric matrix \((U/w)B^{-1/2}AB^{-1/2}\). Its trace equals \(U[U^2\operatorname{tr}A+(Jg)^\top A(Jg)]/w^3\). Its determinant equals \((U/w)^4\det A\), and \(X\cdot N=1/w\). Use \(\kappa_+\) and \(\kappa_-\) to denote upper bounds on the positive eigenvalue and the magnitude of the negative eigenvalue, each clipped to zero if necessary. Positive lower bounds for
\[
      s/\kappa_++d,\qquad s/\kappa_- -d,\qquad s/w+d
\]
give a two-sided star-shaped normal tube. Indeed, at every offset strictly inside the smallest bound the normal stays regular and its dot product with the position stays positive. Radial projection is a local diffeomorphism of the sphere. Its degree is one by continuation from the original positive radial graph, equivalently by the covering property. Along each fixed ray the radial coordinate has strictly positive derivative with respect to the offset. This gives a single nested family and proves injectivity of the normal map, including between distinct offset surfaces.

The earlier global bound left 1,540 of 90,372 parameter boxes. On these boxes evaluate all six angular trigonometric fields for \(U,g,A\). For each scalar angular cell of spacing \(h\), the four nodal values enlarged by \(9h^2\|f\|_\infty+10^{-9}\) enclose the complete field by degree-six Bernstein bounds and two successive linear interpolations. Combine the three complete fields for the knot value, true time slope, and scalar donor with their parameter ranges. Bound each signed principal curvature both by the extreme Euclidean eigenvalues of \(A\) times \(U/w\) and by the two roots of the trace–determinant equation. Retaining the better bound for each sign clears all the remaining boxes at polar subdivisions 32 and 64. The smallest two-sided tubular radius from the entire certificate is greater than \(0.0000187775\). This small geometric bound establishes a genuine regular parallel for all parameters. The required radius \(D_0/10\) is much larger and remains open for this family.

For the resulting embedding \(Y=sX+dN\), the shape operators of \(X\) and \(Y\) have the same signs and the Gauss maps agree, so \(\int K_+\,dA\) is exactly preserved and has the prescribed value represented by 13.984344539928305 in the input. With \(M=\int(\kappa_1+\kappa_2)dA/2\) and reference moments \(A_*,M_*\), the other two identities are
\[
 M_Y=sM+4\pi d=M_*+4\pi\delta,\qquad
 M_Y^2-4\pi A_Y=s^2(M^2-4\pi A)=M_*^2-4\pi A_* .
\]
These yield constant geometric area and constant geometric total mean curvature on the same physical sphere throughout the motion.

At the two implicit endpoint roots, separate one-parameter integral enclosures, a support-diameter net with its second-order remainder at the maximizing feet, and the signed parallel width identity give \(0.3D_0<2.445855267\) and \((D_0-D_1)/2>0.13399986\). Rigid motions preserve diameter, and diameter is twice Lipschitz with respect to Hausdorff distance. Thus the two unmarked images have distance greater than 0.13399986 after every rigid motion. The independent membership audit of all 272 measured scalar arguments used only the derivative bounds of tubes that actually contain the relevant argument and gave the same two endpoint windows and same largest station width.

The signed-curvature certificate is from artifact 16522782488, external ZIP SHA-256 `8821cca824e549df3e5ed5f83d369018f136299ebe4c7bf989800f39c09c0753`, with member `signed-curvature-and-star-radii-on-the-complete-mass-root.npz`. The diameter and endpoint material directions are from artifact 16523398670, external ZIP SHA-256 `be0670170770f3264a7e80875ddc7101c9b800f85fc8f7931d50997386d0e91b`. Its first bound on the registered displacement printed zero for four coordinate-error budgets. The ten individually saved direction boxes make an independent bound possible. The largest terminal error in their spherical positions is less than $4.877\times10^{-9}$. Apply the two enclosed scalar roots to the actual Legendre field, its first derivative, and each endpoint scale and signed offset. For each of the two normalized positive weight vectors, first bound each XYZ displacement from its chosen exact binary midpoint by the directed upper absolute coordinate error. Squaring these **positive upper endpoints** and summing gives a weighted root-mean-square uncertainty. The two error pairs are below .002201684 and .001055623 for proper motions, and .001420767 and .001767601 for improper motions. After translation centering, a verified positive LDL factorization of $\lambda I-K$ bounds the quaternion quadratic form of the covariance. Reflect one world coordinate for improper motions. The resulting strict lower bounds for the two rigid signs exceed 2.46642398442 and 3.40181814747. Both exceed $0.3D_0<2.445855267$. The same physical motion consequently has actual macroscopic registered displacement and unmarked image change, with all three scalar integrals frozen. The independent world coordinate intervals are in `ten-true-endpoint-world-coordinate-boxes-and-verified-marked-bounds.json`, artifact 16523912921, external ZIP SHA-256 `f066b884d271f36551918f08a504c1c328df7962d7b4a595065e39bfaa195095`.

## A quadratic bound for a moving curvature sign region enforces a tighter continuous physical root corridor

Write \(F=-U\det A/w^3\) at a fixed angular point. The positive Gauss mass of a raw radial sphere is \(P=4\pi+\int F_+\,d\omega\). Join two time stations by interpolating their lower scalar bounds affinely, and use a second affine line through their upper bounds. Along either line the six fields \(U,\nabla U,A\) are affine in the local parameter \(\lambda\in[0,1]\). For \(B=U\det A,\ v=(U,\nabla U),\ w=|v|,\ Q=v\cdot v'\),
\[
 F''=-B''/w^3+6B'Q/w^5+3B|v'|^2/w^5-15BQ^2/w^7.
\]
Let \(F_0,F_1\) be the real endpoint values for the same angular point. Linear interpolation of \(F\) has a one-sided remainder bounded by \(\max(0,\sup F'')/8\) below and \(\max(0,-\inf F'')/8\) above. Convexity of the positive-part function transfers the upper bound directly to \(F_+\). For the lower bound when \(F_0F_1<0\), the maximum difference between the chord of the two positive parts and the positive part of the chord is
\[
 \frac{|F_0 F_1|}{|F_0|+|F_1|}\le\frac14\sup|F'|.
\]
For endpoint values of the same sign this additional cost vanishes. Integrate these bounds only on angular cells on which \(F\) can be nonnegative. Both endpoint values of \(P\) are then on the known side of their target on each of the two chords. Where the chord remains in the old tube, division by its established lower magnitude for \(-P_\beta\) gives a correction in the scalar coordinate. On the other side of an old tube face, its already proved endpoint bound applies directly.

On the actual 256 time intervals, the largest three terms in the integrated bound are .007850 for lower smooth curvature, .024886 for the lower sign-change cost and .004327 for upper smooth curvature. Across 4096 subintervals, the largest new certified scalar root width is .01592154, reduced from .032. If one applies the earlier global Markov bound on both Steiner polynomials directly to these wider scalar rectangles the computed excess can drop below zero. The prior subdivision into 90,372 boxes with strict \(E>77.1539\) continues to supply the positive excess. The new scalar width alone does not imply an improved tube radius. The numerical certificate is in `quadratic-time-controls-on-the-cut-gauss-mass-root-and-physical-steiner-parameters.npz`, artifact 16523189834, external ZIP SHA-256 `34829fb668a12e3e1b8d7fab0fec62825869e1eadf0a9f73ac4f2f42495f78f7`.

For the separate graph-connected physical path of 119 edges, 88 subsequent physical and material updates used four spherical Green charts. Eight Dirichlet dipole right-hand sides and their physical derivatives were solved on the actual complete triangular meshes. The three normalized area-center equations for the Hersch boost were differentiated together. A centered directional difference of the complete 48-column world derivative differed by less than \(4.502\,10^{-6}\). The sampled first-form ratios on 139 true reconstructed times changed from the preceding range \([.19392910,5.07688839]\) to \([.21170365,4.84472147]\). The smallest sampled positive and negative focal radii fell to .73005841 and .67675309, below the target .82450906. The signed final displacement under the existing material correspondence was 2.47653016 and 3.31783380.

The same physical shapes also admit an entirely different tested registration obtained by composing two centered mesh charts and a fitted rotation. The orientation and coverage checks at the tested times gave degree one and zero inverted triangles. For nine sampled times, the explicit homogeneous inverse on every located spherical triangle gives the material differential from the current true shape derivative. Its full generalized ratios were .08466540 and 12.03345883. At every tested direction choose a freely varying common positive scalar density and minimize the joint relative spectral error over those nine matrices. The largest resulting pointwise error was .85323203. The signed terminal marked bounds of this particular chart were 2.42869128 and 3.30412730. The first falls below the required 2.47352718. This computation compares two actual registrations of one physical path and does not bound all possible material correspondences. The new movie and registered points are stored in `whole-time-spherical-shapes-with-physical-area-moment-directions.npz` and `registered-physical-points-and-common-conformal-density-spectrum.npz`, artifact 16524933713, external ZIP SHA-256 `d00e9926e0d75f5ba624e3d8ae89da7050db9d245316bebc903d69755c392a69`.

## One smooth equiareal material correspondence preserves both proved endpoint witnesses

Take the 192-step physical sphere defined above, with its true continuous implicit mass root and its true scale and parallel offset. The same physical movie admits one continuous material correspondence with a pointwise time-independent area form that retains the two strict displacement witnesses. Its initial diameter, unmarked endpoint separation, normal injectivity radius and the three integral equalities are those of the previously proved physical images.

At a spherical direction \(n\), put \(U=U_t(n)>0\), \(v=\nabla U\), \(w=\sqrt{U^2+|v|^2}\), \(A=\nabla^2U+U I\) in an orthonormal frame. The raw map \(X=n/U\) has area density \(w/U^3\) against the unit sphere, signed curvature sum
\[
T={U\over w}\left[\mathop{\rm tr} A-{A(v,v)\over w^2}\right],\qquad
K={U^4\det A\over w^4}.
\]
These follow by taking the trace and determinant of \(U(I-v\otimes v/w^2)A/w\). The positive density of \(Y=sX+dN\) is \(m=(s^2+sdT+d^2K)w/U^3\). The preceding two-sided regularity proof gives positivity everywhere, including when \(K\) is negative. Denote the common total area by \(\mathcal A\).

Use axial coordinate \(z=n_3\) and longitude \(\theta\). Let \(b(z)\) be the rotational average of \(m\), \(c=4\pi/\mathcal A\), and let \(h\) be the zero-mean longitude primitive of \(m/b-1\). Define
\[
Z=-1+c\int_{-1}^z b(v)\,dv,\qquad \Theta=\theta+h.
\]
The map \(\Gamma_t:(z,\theta)\mapsto(Z,\Theta)\) obeys \(\Gamma_t^*d\sigma=c\,m\,d\sigma\). Indeed \(Z'=cb\) and \(\Theta_\theta=m/b\) are positive. Its axial map is onto, and each longitude map has winding one. Both poles are regular. Rotational averaging preserves smoothness on the whole sphere, and integration of \((\alpha-\pi)(m/b-1)(R_\alpha n)\) against \(d\alpha/(2\pi)\) defines \(h\) smoothly there. Its longitude derivative is \(m/b-1\). The axisymmetric average \(b\) is smooth as a function of \(z\) through each endpoint, as follows from smoothness and rotational invariance in plane coordinates at the pole. The scale \(\sqrt{(1-Z^2)/(1-z^2)}\) extends smoothly and positively at both ends, with limit \(\sqrt{c b(\pm1)}\). Thus horizontal output is the smooth horizontal vector \(n_{\rm hor}\) rotated through \(h\) and multiplied by this scale. Each \(\Gamma_t\) is a global smooth diffeomorphism, continuous in physical time in the spatial differentiability norms.

For the ten distinct protected directions \(p_i\), write \(q_i\) for the actual final raw directions in the earlier directed endpoint evaluation. Construct a finite product \(B\) of area-preserving twists that sends \(\Gamma_0(p_i)\) to \(\Gamma_1(q_i)\) simultaneously. About a unit axis \(a\), the twist rotates \(p\) through \(\lambda b_a(a\cdot p)\). Its action preserves axial height and adds an angle depending only on height, so it preserves the sphere area exactly, for every real factor multiplying \(\lambda\). To match a new point along a great circle choose its axis perpendicular to both endpoints and \(b_a(0)=1\). For already matched targets with heights \(h_i\ne0\), a real analytic choice, for fixed \(g>0\), is
\[
 b_a(x)=\prod_i{(x-h_i)^2\over (x-h_i)^2+h_i^2 x^2/g^2}.
\]
Every matched target is fixed by this turn. An antipode of a previously matched target lies on every great circle through that target's antipode. If such an incidence prevents using the great-circle construction, use a small circle instead. Axes satisfying \(a\cdot(p-q)=0\) rotate \(p\) to \(q\) on latitude \(x_0=a\cdot p\). A previously matched point \(v\) has the same latitude only if \(a\cdot(v-p)=0\). Distinct points of the sphere are never three points on one straight line, so each such forbidden condition removes at most two choices from the circle of axes. Choose any remaining axis, replace \(x\) by \(x-x_0\) and \(h_i\) by \(a\cdot v_i-x_0\) in the displayed profile, and choose the signed angle of the two projections to \(a^\perp\). When \(p=q\), skip the turn. This gives a finite construction for all distinct point sets. Let \(B_t\) be the same product with each turn angle multiplied by \(t\). It connects the identity to \(B\) through smooth area-preserving sphere diffeomorphisms. The material movie
\[
\widetilde Y_t=Y_t\circ \Gamma_t^{-1}\circ B_t\circ\Gamma_0
\]
starts at exactly \(Y_0\), has \(\widetilde Y_t^*dA=Y_0^*dA\) for every time, and has the same ten final positions \(Y_1(q_i)\). The bounds \(2.46642398442,3.40181814747\) of the earlier signed endpoint test therefore still exceed \(.3D_0\). The strict diameter-difference bound for the unmarked endpoint images also carries over.

For \(H=g_0^{-1/2}\widetilde g_t g_0^{-1/2}\), this construction enforces \(\det H=1\). Writing \(w=((H_{11}-H_{22})/2,H_{12})\), the larger eigenvalue is exactly \(\sqrt{1+|w|^2}+|w|\), and the smaller is its reciprocal. For this particular fixed initial metric the full relative spectral tolerance \(\varepsilon\) is equivalent to \(|w|\le((1+\varepsilon)-(1+\varepsilon)^{-1})/2\). The construction gives no small bound on \(|w|\). It preserves the previously proved small tube, while the larger required tube continues to be a separate test.

An independent refinement of the physical positive mass uses the complete polygonal parabolic cut with its signed Gauss boundary form on all 16 actual temporal segments. Each cell uses both directed triangle edges, the signs of both polar caps, and the previous real Gauss quadrature remainder for the six analytic input fields. The mismatch from replacing the true zero contour by the cut is charged only on the strip where the two signs can differ. Its upper price was below \(.000016717\) at all stations. Recenter each trial mass level by a coarse numerical solve, then enclose its actual mass by the signed contour integral and convert that interval to a root enclosure using the already strictly negative donor derivative on the same proved tube. An independent older cut on each segment overlaps the corresponding new mass interval. Across 1040 output stations, the largest mass width is below \(.000082458\) and the largest root width below \(.000067675\). These are station bounds. Between-station extension uses the temporal sign-change price in the previous section. The inputs and output stations are reproduced by `r940_bound_the_true_gauss_mass_curve_on_recentered_physical_sections_by_only_its_actual_stokes_contours.py`; the external result is `recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz`, artifact 16527158372, ZIP SHA-256 `6cfe9b35e9dcba565c1d2748c86c6e5f43aaa59146359ddf4f3dd5def2091766`.
