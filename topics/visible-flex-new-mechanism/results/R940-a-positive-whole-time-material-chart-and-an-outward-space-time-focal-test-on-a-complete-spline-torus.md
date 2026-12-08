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

## Completion of both focal inequalities on every space-time cell

Only the 355,188 unresolved addresses of the first pass were restored. On each subcell the two first derivatives and three second derivatives were expressed in the same degree-five Bernstein basis, at both endpoints of its time interval. In one variable the elevated derivative coefficients are \(i(c_i-c_{i-1})+(5-i)(c_{i+1}-c_i)\), with the endpoint terms interpreted by their zero factors. This preserves the correlations between all five jets.

Use an orthonormal material frame of the actual midpoint jet. Write \(T'=T+E\), \(E=AT+bN\), \(B\) for the midpoint second form and \(D=\delta X_{ij}-\Gamma_{ij}E\) for the covariant second increment. If \(\|A\|_F<1\), put \(v=\|b\|/(1-\|A\|_F)\). The exact new unit normal has normal component at least \(1-v^2/2\) and differs from \(N\) by at most \(v\). For either sign the new curvature pencil is bounded below by
\[
 I+A+A^\top\ \pm r(B+D\cdot N)
 -r\bigl(\tfrac12\|B\|_Fv^2+\|D\|_Fv\bigr)I.
\]
Here the Frobenius norm on \(D\) counts its mixed slot twice. The Gram remainder \(EE^\top\) is positive semidefinite. Finite reserves and interval orthonormalization use the same actual midpoint. The linear matrix is tested on every one of its 72 space-time Bernstein coefficients after paying the conservative scalar remainder. Convexity of positive semidefinite matrices passes the certificate to the entire cell, simultaneously in material and time. This specializes the finite six-jet reserve to a spatial and temporal enclosure.

The new pass certified **358,268 positive leaves, zero outstanding**. Together with the preceding leaves it proves that \(Y_t\) is an immersion and \(|\kappa_i|<1/r\) everywhere for every time, at \(r=2658/10000\). The material diffeomorphisms preserve this statement. [Run 48050940401](https://github.com/Rogerhu12/math-research-public/actions/runs/48050940401), job 147424168492, source 977af805c2be8d1c3074d03b98957b632bbe883a, artifact 16162663365, 1,501 bytes, SHA256 **d922519da17f675b45580901aab415c3aad30dd1ceb9515b284476aed6ef9e48**.

The independent pair-cover pass on these same maps visited 39,710,858 hierarchy pairs and 133,969,294 fine cases. It discarded 10,997,953 remote cases by squared distance and 63,982,962 by a signed tangent derivative, and certified 921,945 near-diagonal blocks by integration of the material differential. Its 8,534,489 remaining addresses require additional treatment. [Run 48048866188](https://github.com/Rogerhu12/math-research-public/actions/runs/48048866188), job 147417066888, source 63f6d830e65bbea7990f670d89768c81fb431277, artifact 16162963315, 35,968,014 bytes, SHA256 **4c93dd64e95005b04e4f5db63a31146938954be119336619b438b8b16341135a**.
