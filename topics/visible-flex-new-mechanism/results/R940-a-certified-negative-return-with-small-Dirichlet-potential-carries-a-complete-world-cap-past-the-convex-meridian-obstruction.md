# A certified negative return and a complete mixed-curvature world disk

The [meridian obstruction](R940-a-short-true-saddle-shoulder-cannot-close-by-any-everywhere-locally-convex-radial-cap-with-the-three-physical-mirrors.md) excludes every locally convex cap after the prescribed short shoulder in the exactly mirrored class. This construction retains the 4096-angle Cartesian world field from iteration 55 of the [physical Cauchy disk](R940-all-harmonic-loads-and-one-normal-Hessian-determinant-test-the-complete-positive-cap-with-its-physical-Cauchy-rim.md) and changes the target on the entire outer return. The central and boundary density jets are fixed. Both signs of physical principal curvature are allowed. The four complete material-axis lengths, their shared target and the integrated disk equations all enter the objective.

## The fixed target

Write $x=\xi^2$, $g=e^{h_0(x)+b(x)}|dz|^2$, and let $b$ be the clamped cubic spline on sixteen equally spaced cells of $[0,1]$ with its first two and last three coefficients zero. The other fourteen coefficients, in their exact binary representation, belong to the artifact for the specified fixed target. The initial selection allowing signed curvature alone had sampled $T_-=.675457$; its first actual optimizer call stopped at a length mismatch between the working and full radial quadratures, before any physical update. A new selection bounded the negative Dirichlet potential directly and kept the two quadratures separate. It uses the exact convex expression for $T_-$ in the [mixed determinant criterion](R940-all-harmonic-loads-and-one-normal-Hessian-determinant-test-the-complete-positive-cap-with-its-physical-Cauchy-rim.md). The new target stays fixed through all reported physical steps.

For this binary target, 192-bit directed evaluation on 32768 radial cells intersecting 32786 true knot pieces gives
$$
 -.120774<K_g<1.039231,\qquad T_-<.135109,\qquad
 2(e-1)T_-<.464310 .
$$
On the complete annulus $1/2\le |z|^2<1$ the target curvature is strictly negative. It reaches zero at the actual rim. The intrinsic length of every radial meridian is in $[5.60846618,5.60852682]$. Thus the negative Green-potential criterion is available for $|v|\le1/2$ if the actual tangential Poisson and normal determinant equations and orthonormal boundary data are obtained. Physical regularity and the true rim trace remain independent requirements.

For reproducibility, put $q(s)=1-As+Bs^2$, $A=2c/3$, $B=c/5$, $s=t^2$. The explicit conformal radius is $\xi=t e^{-I(t)}$, with
$$
 I(t)=\tfrac14\log\frac{q(t^2)}{q(1)}
       +\tfrac A4 [J(1)-J(t^2)],\qquad
 J(s)=\frac{2}{\sqrt{4B-A^2}}\arctan\frac{2Bs-A}{\sqrt{4B-A^2}} .
$$
The directed calculation expands each clamped spline piece in exact rational arithmetic before pricing its value and first two derivatives. With $\lambda_0=L^2q(t^2)^2e^{2I(t)}$, the curvature numerator is $K_0-2(b'+xb'')/\lambda_0$. In the last cell $b=C(1-x)^3$ exactly. Dividing its numerator by $1-t$ and bounding $(1-x)/(1-t)$ by the interval for the derivative of $x$ up to the rim removes the endpoint cancellation. Integrating the positive part of the negative numerator times $[-\log t+I(t)]L^2tq(t^2)$ bounds $T_-$. The reported decimal upper bound includes more than $5\cdot10^{-7}$ outward margin on the printed total. If two outward machine conversions of candidate cell upper endpoints tie, replacing the chosen endpoint by its next outward binary endpoint changes the integrated total by less than $10^{-12}$: all integrands are below $200$ ($t|\log t|\le1/e$, $q\le1$, $I<1$, $L<6$ and the curvature and $b$ bounds on these cells suffice). The analytically zero polar contribution avoids the logarithm at zero.

## Actual world prices

| New physical iterations | Whole weighted objective | Min and max Gram eigenvalues | Largest absolute curvature | Twice the largest radius |
| --- | --- | --- | --- | --- |
| 0 | .10551773 | .622062, 1.272329 | 1.545326 | 9.654841 |
| 35 | .03480723 | .827519, 1.334375 | 1.272755 | 9.585486 |
| 100 | .02998086 | .856686, 1.339178 | 1.247096 | 9.560256 |

Every checkpoint uses the same mixed metric and full physical world lattice of 4096 angular sites and 385 meridional rows. The final tangential Poisson peak is .985383, the normal determinant defect is 1.063355, and the least actual Gauss curvature is $-.700181$. All physical boundary coefficients of the input trial remain fixed. These numbers leave substantial metric and focal errors.

Independent evaluation of the four actual piecewise-polynomial axial curves on the final world field gives lengths $5.754588,5.527592,5.754575,5.528103$. The two weak projected tangents make reverse turns of $1.15605$ and $1.15778$ radians. The reconstructed curves depart from their nominal mirror planes by at most $.000265$. These axial quadratures are numerical; the target length and the global radial inequalities above are directed. The real weak geometry can now turn outward, whereas the four lengths still differ. The independent source-side angular and mixed jet discrepancies at the shoulder remain those recorded for the underlying physical Cauchy disk.

The first target-selection run was 48126767078, job 147691772133. Source `9833a246224dead9e69032480ba42fe48862f577`, trigger `bb646d8927f0d152d1e6d98cac21750c9e16e699`, run 48127255286, job 147693513624, artifact 16197142903 (902585 bytes, SHA256 `477ccb7c9856e150ab3bb3ee2f5c663e853cb0940290553b2312176f5804a81d`) supply the new target and first hundred complete physical iterations. Directed source `5e34c11889e0c789f4b47cdfb447389de3ea3bdc`, trigger `e53f16a145ff9b7530597b74ab5daf52c3c4eebf`, run 48128409561, job 147697628408, artifact 16198563026 (1130 bytes, SHA256 `1ddaf578f8b3fb23d8573e5b7d560009f9889cd641542265c6a4b774f82769e2`) give the separate target proof and axial prices.

## Four independent meridian controls

From the saved hundredth field, four additional world displacements are $[\cos(u-u_j)]_+^4 B_j(\xi)$, with $u_j=j\pi/2$ and clamped cubic radial splines. They are $C^2$ at the center since their value and first two jets there vanish, with $B_j=O(\xi^3)$. Their first two boundary jets also vanish. The length of each complete axial curve depends on only one scalar amplitude. On the radial quadrature the four roots are $.213290528,.047898754,.213271373,.048391934$, with a shared length $5.60849660796812$. The smallest endpoint residual in the eight sampled brackets is $.00268762$ in absolute value.

| Fraction of the four controls | Gram eigenvalue range | Peak absolute log | Twice maximum radius | Maximum absolute principal curvature |
|---:|---:|---:|---:|---:|
| 0 | .856687 to 1.339178 | .292056 | 9.560255 | 1.247096 |
| .5 | .811682 to 1.270607 | .239495 | 9.481076 | 1.281873 |
| 1 | .733023 to 1.261160 | .310579 | 9.517334 | 1.413278 |

The complete four-length correction reduces the tangential Poisson peak from $.985383$ to $.858450$. It exceeds the focal limit at the tested radius $.955$. The lengths in this table are quadratures on the explicit world field. The independently directed target-length interval above encloses their common numerical target. Source commit **215aef7f049a58ec18969df48d63488cdfb876cd**, blob **b5159868af62774f07db90d5b21bf2acb2bf9fbc**, trigger **d45c9989b8e983d98fb384c10cceb5598bc1a3c1**, run **48129302193**, job **147700831255**, artifact **16199332028** (302648 bytes, SHA256 **02843bd1661fef26d198145bcdda073e49eb8afa1cc2654cf2ab6f45c59dc426**).

## Simultaneous existence for the four exact axis lengths

Take the four coefficient directions saved in artifact 16199332028 and vary each independently between $9/10$ and $11/10$ times its saved amplitude. The four complete lengths depend on disjoint scalar parameters. At a tested endpoint the true curve $X(\xi)$ is a vector polynomial on each of the finitely many true spline spans. The Fourier factors on all four axes are Gaussian integers. Every stored coefficient and every knot from the original floating-point vectors is read as its exact dyadic value.

For a uniform subdivision with width $h$, write $P$ for the inscribed polygonal length and $m=\min_i|\overline{X'_i}|$ for its minimum chord speed. If $m>0$, then
$$
 P\le \operatorname{Length}(X)\le
 P+\frac{h^2}{2\pi^2m}\int_0^1 |X''|^2\,d\xi .
$$
For any vector $v$ and nonzero mean $b$, the inequality $|v|\le (|v|^2+|b|^2)/(2|b|)$ bounds the integrated excess over the chord by $\int|v-b|^2/(2|b|)$. Apply interval Poincaré to $v=X'$. The acceleration energy is integrated by the polynomial antiderivative separately on every span, including all square-root knot endpoints. This proof allows the chord intervals to cross knots.

| Axis | Complete length at $9/10$ | Complete length at $11/10$ |
|---:|---:|---:|
| 0 | [5.62140750, 5.62143120] | [5.59595921, 5.59598305] |
| 1 | [5.60035803, 5.60040625] | [5.61660296, 5.61665156] |
| 2 | [5.62140651, 5.62143020] | [5.59596013, 5.59598396] |
| 3 | [5.60039562, 5.60044397] | [5.61656827, 5.61661705] |

The independent continuous target interval lies inside $(5.60846617,5.60852683)$. Each complete length depends continuously on its amplitude, so the four sign changes yield a single $C^2$ world map with all four exact lengths. The proof concerns the explicitly retained polynomial disk and its four designated material curves. It does not impose the geodesic equations on the curves or certify a tube on that map. The values above use 512 chords at each of the eight endpoints and 224-bit ball arithmetic. Source commit **65ea7aeb83bdf6c4e813a891dead14a831a05e31**, blob **5cc2a4ce3481df48556d18b49b6d253b3f103342**, trigger **ac5bd8406007c4f8a35910e8eb5e7ef04bf1d13c**, run **48130974089**, job **147706735793**, artifact **16198583080** (1908 bytes, SHA256 **6d143b29dbaa201b884c3f3e406821a0a31cf09498454bf0d1dd87b913ed5d5c**).

[Four complete oblique paths](R940-the-complete-pole-geodesics-and-four-directed-oblique-paths-test-the-mixed-cap-beyond-its-four-exact-axis-lengths.md) now force more than 5.56% lower tensor distortion on this entire four-control box. A physical change beyond those four controls is needed for the fixed target.
