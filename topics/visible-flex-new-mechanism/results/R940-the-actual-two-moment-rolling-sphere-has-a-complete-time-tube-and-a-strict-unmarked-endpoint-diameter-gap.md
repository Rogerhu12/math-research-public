# A complete rolling sphere with a uniform tube, equal area and total mean curvature, and different endpoint diameters

Use the anisotropic entropy kernels \(K_t\) of the [connected-saddle construction](R940-a-saddle-on-the-axial-support-of-the-rolling-core-joins-two-pi-of-positive-curvature-and-admits-a-two-moment-closure.md). The eroded front has radius \(r_c=.955\), fixed ends \((-5.92,5.18)\) and corner rounding of width .00008. The sphere constraint has center \((.67,0,.91)\) and radius \(3.77+5.4(.86)t\). The mandatory cloud rotates in the developed plane by \(.86(1-t)\). The two distinct ellipsoid semiaxes \(h,y\), with \(h\) used in both horizontal directions, interpolate their logarithms at equally spaced knots:
\[
 (2.6,2.6),(2,.5),(2,.5),(2,.5),(1.5,.12),(.3,.3),(1.5,.12),(1.5,.12),(1.5,.12).
\]
Here \(A_t,M_t\) denote the actual boundary area and integral of outward mean curvature of the *inner kernel*. Put \(E_t=M_t^2-4\pi A_t\) and
\[
 s_t=\sqrt{E_0/E_t},\qquad R_t=1.195+(M_0-s_tM_t)/(4\pi),\qquad L_t=s_t K_t+R_t\mathbb B.
\]

The new movie of the boundaries of \(L_t\) has exactly one area and one signed integral of mean curvature. Every physical phase satisfies
\[
 .74592597<s_t<1.16073125,\qquad 1.00362481<R_t<1.56104722.
\]
The initial diameter is at most **9.93**, so the complete tube has more than **.01062481** of reserve above \(D_0/10\). The final diameter is greater than **9.98190389**. Consequently the Hausdorff separation of the two boundary images after any rigid motion is greater than **.02595194**.

### Whole-body inclusions

Use the 176-bit [anisotropic phase enclosure](../scripts/r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals.py). In a slab \([a,b]\), every site moves by at most \(5.25(.86)(b-a)/2\) from its midphase position. Each site is evaluated on the true directrix, with lattice error \(<1/3000\). Let \(e\) be the sum of these two errors. On each slab the minimum and maximum of each axis are attained among its endpoints and enclosed control knots. For the inner polytope take midphase lattice cloud sites and points displaced from chosen support winners in the ellipsoid directions \((h^2n_x,y^2n_y,h^2n_z)/|\operatorname{diag}(h,y,h)n|\), using the lower axes. For every new vertex the norm of the lattice displacement in these axes plus \(e/\min(h,y)\) is explicitly tested. Its half square plus \(\sigma\log N\) is below \(1/2-2\nu\). Here \(\sigma=5\,10^{-7}, N<3000,\nu=10^{-6}\). Convexity gives inclusion of the complete inner cloud polytope in the entropy constraint. Outer support requires only midphase rounded cloud support, \(e|n|\), and the support of the maximal ellipsoid. The original core uses the two smooth maxima of the cylinder gauge, sphere quadratic and entropy potential.

The inner sphere vertices lie strictly inside the smallest sphere by .0005. The transverse front has 9,801 sites on the exact smooth part. Its contracted polygon pays more than .0008 in support by an integer facewise inradius test. This covers lattice error and the two smooth-max costs of the gauge. The upper transverse support adds the actual arclength half-gap, lattice error and the corner allowance .0004. For each physical side we intersect the rational planes by the existing [directed polar method](R940-the-true-reverse-roll-area-parameters-separate-total-mean-curvature-and-a-strict-curvature-maximum-rules-out-frozen-refinement.md). The new dual lattice scale is 262144 and the relative support allowance .0001, larger than the dot-product rounding on radius 20. Integer supporting faces, complete edge incidences, and directed face areas and edge angles enclose the actual convex intrinsic volumes. Monotonicity holds independently for area and mean width.

The [continuous cover](../scripts/r940_cover_every_phase_of_the_anisotropic_steiner_movie_by_true_convex_intrinsic_volumes.py) started with 96 equal slabs and bisected seven. Every accepted slab has \(E_t>0\). To retain correlation in the tube bound, write \(s_t M_t=\sqrt{E_0}/\sqrt{1-4\pi A_t/M_t^2}\). The resulting expression for \(R_t\) decreases with \(M_0\), increases with \(A_0\) and decreases with \(A_t/M_t^2\). Its correctly paired endpoints and the direct interval expression give the displayed 103-slab enclosure. For any convex \(K_t\) the boundary of \(s_tK_t+R_t\mathbb B\) has reach at least \(R_t\) by unique projection to the core. Initially \(s_0=1\) and \(R_0=1.195\), so the enclosing initial ball has radius at most \(3.77+1.195=4.965\).

### Unmarked separation

At \(t=1\), the top site of the disk about \((-2,3.125)\) and bottom site of the disk about \((2.05,-3.20)\), each of radius 1.34, have axial difference 9.005. They are actual sites on the front with \(s=-2,2.05\). The transverse curve starts at \(V(-3.88)=(0,.955)\), whose distance from the transverse sphere center is below .672, and its transverse speed is at most one. For these two sites the transverse distance is thus below 2.552 and 6.602 respectively. Adding the axial components in quadrature gives spatial radius below 8.02, inside the true final sphere of radius 8.414. Both sites satisfy the entropy margin since their normalized distance to the cloud vanishes. Hence the unchanged cylindrical gauge is the active side and the two sites belong to \(K_1\).

Independently enclosed endpoint bounds give \(M_0>33.16803941\), \(M_1<38.14647318\), \(s_1>.78841308\). The width of a Minkowski sum is additive, so
\[
 D_1\ge 9.005s_1+2R_1
 =2.39+M_0/(2\pi)+s_1\bigl(9.005-M_1/(2\pi)\bigr)>9.98190389.
\]
For compact sets, the diameter difference is at most twice the Hausdorff distance. This gives the unmarked separation for both rigid-motion components.

The optional new local saddle must be reinstalled on this actual sphere. A small such installation, with the two actual global parameters retuned and strict reserves respected, can preserve the geometry and diameter gap by continuity. The signed material fits 3.379039 and 3.351746 at the clock \((-.30,-.58)\) come from the independent finite 17-phase comparison at this same .24 additional outer offset. The whole hard-foot domains and one full fixed intrinsic metric remain to be certified.

[Endpoint and narrow-slab parameters](../computations/20261211-directed-inner-and-outer-anisotropic-steiner-cores.json), [directed endpoint intervals](https://github.com/Rogerhu12/math-research-public/actions/runs/48727214427/artifacts/16493005816), archive SHA-256 4240f0112b5b16dc713f3bb3141f44704f65ab559d2fd5fe0eb0bb5bf387a17b. [Full-cover parameters](../computations/20261211-a-complete-phase-cover-of-the-true-two-moment-rolling-core.json), [complete phase cover](https://github.com/Rogerhu12/math-research-public/actions/runs/48727689053/artifacts/16492179731), archive SHA-256 0678f056cbcc6bfcf0e55d133e11b34e74de38e54152531d82b7c20962cdb63c. [Finite signed material fits for the larger parallels](https://github.com/Rogerhu12/math-research-public/actions/runs/48726843936/artifacts/16491884813), archive SHA-256 a9b250ea7123dee17a1f40af2248946c955862f08414be9596918ccab3f27e50.
