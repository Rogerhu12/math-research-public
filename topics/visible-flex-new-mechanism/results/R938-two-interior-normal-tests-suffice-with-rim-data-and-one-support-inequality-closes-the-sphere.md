# R938: Global normal injectivity from two interior inequalities and two rim tests

Fix a vertical axis through the center of the wide waist. For a regular \(C^2\) annulus \(X:[s_-,s_+]\times S^1\to\mathbb R^3\) use the unit normal \(N=X_u\times X_t/|X_u\times X_t|\), write \(Y=X+dN\) and \(\rho=|Y_h|\). Horizontal projection is indicated by \(h\), and \([\ ,\ ]\) is the horizontal determinant. Define
\[
 A=[Y_h,Y_{u,h}],\qquad B=N_h\cdot Y_h,\qquad
 C=[N_h,Y_{u,h}],\qquad D=(Y_u\times Y_t)\cdot N .
\]
Choose \(r>0\). For each \(|d|<r\) assume \(B,D>0\) throughout the compact material annulus, and \(A,C>0\) only on its two boundary rims. Assume that each rim has degree one about the axis at \(d=0\). Then the full normal map \((u,t,d)\mapsto Y\) is injective, including unequal signed offsets, the two rims, and all connecting material points. For a strip containing upper and lower reflected pieces and its central generalized cylindrical belt these assumptions apply once to the combined strip, with \(t\) increasing from bottom to top. The conclusion concerns the perpendicular normal strip of a surface with boundary.

## Meridians of the offset image

Fix \(d\). The inequality \(B>0\) excludes the axis. The map \(\Phi_d=(\Theta,Z)=(\arg Y_h,Y_z)\) is locally \(C^1\), with \(\Theta\) read as a circle coordinate. Its signed Jacobian with input order \((u,t)\) is
\[
 \Theta_u Z_t-\Theta_t Z_u
   =\frac{(Y_u\times Y_t)\cdot Y_h}{\rho^2}
   =\frac{DB}{\rho^2}>0.
\]
Both offset derivatives are perpendicular to \(N\), which gives the second equality. In particular \(d\Theta\) never vanishes. At either boundary \(\Theta_u=A/\rho^2>0\), and the winding number stays one by homotopy in \(d\). Thus each boundary has exactly one point at any given azimuth.

The inverse image of one azimuth is a compact one-dimensional \(C^1\) manifold, transverse to the two boundary rims. It has precisely two boundary points. On each of its components \(Z\) has nonzero derivative because \(d\Theta,dZ\) are independent. A circle component would force a maximum of \(Z\). Consequently there is exactly one interval component, joining the two material rims. At the bottom rim one can initially increase \(t\) along that interval; the derivative of \(Z\) there is \(\det D\Phi_d/\Theta_u>0\). Thus \(Z\) strictly increases along the whole interval from its bottom value \(L(d)\) to its top value \(H(d)>L(d)\). This proves unique reconstruction of \(u,t\) from \((\Theta,Z,d)\) wherever \(L(d)\le Z\le H(d)\).

Fix the azimuth. Write \(R(d,Z)\) for the resulting radius. Within this height strip the derivatives at fixed height and at fixed end rim are
\[
 \left.\partial_d R\right|_{\Theta,Z}=\frac{\rho}{B},
 \qquad \frac{dR_\pm}{dd}=\frac{\rho C}{A}.
\]
For the first identity, maintaining \(\Theta,Z\) makes \(Y_d\) a horizontal radial vector plus an adjustment tangent to the same offset. Taking its scalar product with \(N\) gives \(1=(B/\rho)\partial_dR\). For the second, eliminate \(du/dd=-\Theta_d/\Theta_u\) on the boundary \(t=s_\pm\), and take the horizontal radial component. The result is \(C/(e_\Theta\cdot Y_u)=\rho C/A\).

At a fixed \(Z_0\) its admissible \(d\)-set need not be an interval. On any compact signed-distance interval \(I\subset(-r,r)\) define
\[
 \bar R(d)=R(d,\min(H(d),\max(L(d),Z_0))).
\]
The implicit function theorem on interior points and the one-sided inverse at each rim give local \(C^1\) data up to the boundary. The latter may equivalently be obtained using a local \(C^1\) extension followed by restriction. The functions \(L,H,R_\pm\) are \(C^1\) on \(I\), since \(\Theta_u>0\) on the rims. Hence \(\bar R\) is locally Lipschitz, thus absolutely continuous on \(I\). At almost every point its derivative is either the positive interior derivative or one of the positive rim derivatives above. On a level set where \(H=Z_0\) or \(L=Z_0\), two locally Lipschitz descriptions that coincide there have the same derivative almost everywhere on that set. All the applicable expressions have a common strictly positive lower bound on this compact part, by the stated inequalities and nonvanishing denominators. Therefore \(\bar R\) strictly increases. Two equal physical positions have the same azimuth, height and radius, hence the same \(d\) and then the same material point. This completes the annulus proof.

## Complete spheres with two axial poles

There is no rim test for a closed \(C^2\) immersed sphere under the following conditions. Its north and south poles lie on the axis at heights \(h_+>h_-\) with outward normals \(+e_z,-e_z\). Assume
\[
 h_+-h_-\ge2r,\qquad
 \max_i|\kappa_i|\le 1/r,\qquad
 N_h\ne0,\quad X_h\cdot N_h\ge r|N_h|^2
 \quad\text{at every nonpolar point}.
\]
The principal-curvature bound includes the poles. Then the whole sphere is embedded and has reach at least \(r\).

For each \(|d|<r\), \(Y=X+dN\) is a \(C^1\) immersion; in principal directions its tangent multipliers are \(1\pm d\kappa_i\), according to the sign convention. All are positive. Its oriented normal is \(N\), and \(B=X_h\cdot N_h+d|N_h|^2>0\) away from both poles. Thus no other offset point lies on the axis, and \(Z\) has no nonpolar critical point. The pole heights on this offset are \(h_++d,h_--d\) in strictly decreasing order from top to bottom, so they are the respective unique maximum and minimum on the compact sphere.

The map \(\Phi_d\) from the punctured sphere to the azimuth-height cylinder with \(h_--d<Z<h_++d\) is a local diffeomorphism by \(B,D>0\). It is proper into this open cylinder: a sequence leaving compact sets approaches a pole and its height approaches the corresponding excluded endpoint. A proper local diffeomorphism has locally constant finite fiber cardinality (take disjoint local inverses of a finite fiber and use properness to exclude any further preimages). Its image is open and closed, hence the whole connected cylinder. This cardinality equals one. Indeed horizontal projection gives a \(C^1\) disk chart around the north pole since the pole tangent is horizontal and \(Y\) is regular. In it \(N_z>0\) and for \(Y_z=f(Y_h)\) one has
\(\partial_\rho f=-B/(\rho N_z)<0\) on every punctured radial segment. Choose a small closed horizontal disk in that chart. Away from its interior all sphere heights are strictly below the unique maximum. At levels sufficiently close to the maximum, exactly one point of every azimuth is present, by the strict radial derivative on this disk. This proves the claimed cardinality.

For fixed physical height and azimuth the admissible \(d\)-set is the intersection of \((-r,r)\) with \(h_--d<Z<h_++d\), an interval. There \(\partial_dR=\rho/B>0\), giving injectivity across \(d\). The two pole normals occupy disjoint open axial segments; all nonpolar normals avoid the axis. Hence the open normal map is injective on the full sphere. In particular the original immersion is embedded, and compactness and the nearest-point normal condition yield reach at least \(r\). The argument allows nonconvex horizontal sections. Its support condition is a sufficient test on this actual surface.

## What the directed wide-waist data already supply

Apply the annulus theorem to the fixed [signed physical position](R938-a-moving-frame-certificate-for-the-entire-signed-normal-strip-of-the-fixed-wide-waist.md). The original rim quadrature in [the four-polynomial criterion](R938-a-pointwise-Cartesian-two-jet-test-for-the-global-normal-tube-of-the-wide-carrier.md) establishes the waist orientation. Any positive \(B\) throughout the offset strip preserves that winding number, including on its far rims. The full directed verifier on the actual input `6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3` proved the four tests on the complete first 60 source intervals at \(r=.30\). This already gives a globally injective signed normal strip on the two complete reflected pieces through source ring 60 and the intervening physical cylinder.

Through ring 68 at \(t=.30131541102249393\), its directed bounds give, conservatively, \(B>.1450,\ C>.0318,\ D>.0037\) everywhere for all signed offsets \(|d|\le.30\). The present theorem requires only \(A>0\) on the *single far ring* of the upper piece to conclude a radius-.30 tube on the entire reflected region through ring 68. Upper and lower boundary tests agree by reflection. A lower interval bound for \(A\) on some earlier material cells was nonpositive; those cells do not enter this reduced criterion. To pass the present test one must still establish the far ring's required strict sign. At ring 74 the reported interior \(D\) bounds in two angular bins were also inconclusive.

These are verified analytic implications of official run 47073687234/job 144139271594, summary 33344 bytes SHA-256 `160ddb2d8df87f934cfc9c0f663b57cab01152ce86cf3f9918ca8989da18a041`, artifact 15702841591, ZIP SHA-256 `f668658b0a94a0731239f4750794846941f51501d563cef590756175b6ae0609`. The closed-pole statement applies to a complete candidate satisfying its own support and curvature assumptions. The earlier-strip calculation does not certify a chosen far cap.
