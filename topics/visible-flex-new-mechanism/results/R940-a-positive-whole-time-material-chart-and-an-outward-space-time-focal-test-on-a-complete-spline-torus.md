# A positive material chart at every time of the complete periodic spline torus

At each of the 65 equally spaced times take the fixed \(81\times73\) world coordinates of the five-step normal-graph family. Fit the unique periodic cardinal quintic spline that interpolates those floating-point values, then freeze the resulting binary64 coefficients. Apply the same construction to the displacement of its anchored harmonic material chart, including the actual time-dependent material translation. Between consecutive times linearly interpolate the complete coefficient arrays. Write these two explicit maps as \(Y_t(x)\) and \(U_t(x)=x+d_t(x)\). The material map is \(F_t(y)=Y_t(U_t^{-1}(y))\). Both splines are \(C^4\) in space and vary continuously in this topology. This specifies a new family at the intermediate times. Its proof uses its own world and chart data.

The raw little-endian world coefficients have SHA256 **31055e5b445c872dc8d88a5406c769f3d82e4dd9e2060543b35ea64547bf2e21**, and the chart coefficients have SHA256 **b2b6be436372b0fcd43c64976fc333f0bab8ea4d03b529fed30c6f1864137281**. Each file is 9,224,280 bytes in \((65,81,73,3)\) order, with the third chart displacement component zero.

## Whole-time material identification

On each periodic cell the six consecutive control values in either direction are converted to Bernstein degree five by rational coefficients. For the basis centered at index \(l=-2,\ldots,3\), the coefficient numbered \(k\) in the positive unit cell is
\[
 {1\over120}\sum_{j=0}^{3-l}(-1)^j{6\choose j}
              (3-l-j)^{5-k}(4-l-j)^k .
\]
Time has Bernstein degree one. Bounds on the first derivatives follow directly from the control differences. The interval proof adds the two derivatives of the identity map to the derivatives of the periodic displacement. Every time and material cell passed with \(\det DU_t>0.473\) and \(\|DU_t\|_F<4.256\). Since the displacement is periodic, \(U_t\) has degree one. A positive local diffeomorphism of the compact torus with that degree is a global diffeomorphism. Its inverse has differential norm below 10 everywhere. The inverse varies continuously in \(C^2\), giving a single registered material torus for the full time interval.

Every Bernstein control of the entire initial world surface was enclosed on all \(81\cdot73\) cells. Bounding the diameter of the resulting 212,868 control vectors and using the convex hull property compares the upper squared diameter with the lower endpoint of the squared rational \(2658/1000\). Thus \(D_0\le2658/1000\) exactly. The outward decimal printout is 2.658000000000019.

## Focal and double-contact criteria

The first spatial proof uses the six genuine Bézier jets at a common space-time cell. In a locally conditioned parameter basis, positivity of both \(G+r\,II\) and \(G-r\,II\) gives regularity and a focal radius at least \(r\). The first pass at \(r=2658/10000\) made 7,715,746 tests and certified 3,691,901 leaves. It saved the full addresses of 355,188 surviving cells. The world and material arrays are retained for independent verification.

For a regular compact surface, once every signed focal inequality is strict, the nonlocal obstruction at a smaller radius is a chord perpendicular to both tangent planes. Here is the argument for this particular test. First rule out distinct parameters with zero chord. Compactness then makes the immersion an embedding. For a choice of signed unit normal \(N_p\), minimize
\[
 \rho(p,q)={|q-p|^2\over2\langle q-p,N_p\rangle}
\]
over strictly positive denominators. Uniform second-order expansion at the diagonal bounds its diagonal lower limit by the focal radius. At a positive minimum below that radius let \(d_T\) be the component of \(q-p\) tangent at \(p\). Differentiation at \(p\) gives \((I-\rho S_p)d_T=0\). Invertibility forces \(q-p=2\rho N_p\). Differentiating at \(q\) then gives \(q-p\perp T_q\). Conversely, the global two signed rolling-ball inequalities bound \(\rho\) below. Distinct nearest points at distance less than \(r\) would violate one of those inequalities, by expanding their two equal distances to the normal center.

A material rectangle near the diagonal admits a separate test. Enclose the entire straight segment between the two lifted material coordinates in that rectangle. If the symmetric product of the differential at any two points of the rectangle is positive definite, integrating the differential along the segment gives a nonzero chord with positive dot product against the initial tangential direction. This single condition treats distinct arbitrarily close points. The remote pair test uses the actual distance and the four dot products of the chord with the two tangent bases.

[Original whole-time run 48047672293](https://github.com/Rogerhu12/math-research-public/actions/runs/48047672293), job 147412937073, source ced5f3924306022dcd123cc297a4fe2f67ba9083, trigger e90734d5a9fd92759252750a4ce3fcf8a2e25e6b, artifact 16161484349, 15,838,259 bytes, SHA256 **8f459ccdcbcc7ba780a71bc835086dc74b40e08d085f6d6f98e1902818f75a58**. Full thickness and one-ppm common metric have not yet been certified.
