# Two moving entrance harmonics and a variable spatial turn above one fixed eccentric shell

Use case 24 of the [three certified eccentric shells](R940-three-closed-rolling-spheres-with-a-clamped-oscillatory-opening-pass-the-whole-diameter-reach-and-both-motion-tests.md). The reference is its actual initial induced metric. Its diameter is below 9.853837 and its reach is at least 1. Keep the bottom disk, entire outer roll and top eccentric planar annulus pointwise fixed in the world. The [flat-disk and short-collar obstruction](R940-the-equal-area-rolling-spheres-have-a-detectable-intrinsic-curvature-change-and-two-broad-physical-shape-parameters-can-be-tested-against-it.md) therefore has the same data on both sides. In the present construction the entrance tail, flare, upright cylinder, elbow, horizontal sleeve and nose can all move. The target has 16 numerical parameters. The formulas below give a continuous family of exactly embedded images and positive material maps for its allowed parameter box. Thickness on the moved part and the relative metric are separate requirements.

### Fields continuing into the actual tail

On the initial entrance write the surface as \(p(r,u)=(r e(u),f(r))\), \(q=-f'(r)>0\), \(e(u)=(\cos u,\sin u)\), \(e_\perp=e'\). For harmonic \(m\) use a velocity
\[
 U(r)\{\cos(mu)e-m^{-1}\sin(mu)e_\perp\}+H(r)\cos(mu)e_z .
\]
The two nontrivial equations for a first-order isometry there are
\[
   rU'=-(m^2-1)U+m^2qH,\qquad U'=qH'.
\]
The azimuthal diagonal equation is identically satisfied. The initial body has infinitely many dyadic slope layers. For the new spatial field, integrate these two equations on six of the previously defined layers and use the saved regular flare data at its actual material inlet. In the subsequent part of the flare, take the stored \(A,C\) traces while the real radial derivative remains nonzero. The conversion is
\[
 U=\frac{mr}{m^2-1}(A\sin\alpha+C\cos\alpha),
 \qquad H=\frac r m(A\cos\alpha-C\sin\alpha).
\]
The true positive-slope angles \(\alpha\) and radii are from the original flare. Each radius supplies one common value, slope and second derivative. Use their unique quintic Hermite interpolation to define each new radial field. The last subinterval reaching \(r=r_0\) joins to zero with both derivatives zero there; it meets every one of the remaining infinitely many physical tail layers. At small radius a clamped continuation vanishes identically before the axis. The chosen continuation through the first flare section and the innermost part are finite physical design fields. They do not assert the two infinitesimal isometry equations throughout the closed sphere. In the third harmonic replace cosine by sine and sine by minus cosine in the displayed field.

Let \(C(x_h)\) and \(H(x_h)\) be the summed horizontal and vertical fields with amplitudes bounded in absolute value by 1. Normalize each pair of radial fields on its support \(r\ge r_*>0\) by
\[
  8\{10^{-4}+\sup|H|+(1+1/m)\sup|U'|+(m+2)\sup|U|/r_*\}.
\]
Bernstein controls of the quintic radial fields and their radial derivatives give upper bounds for these suprema. In an exact realization the unique Hermite polynomial is defined from the common endpoint data, and upper bounds can equivalently be taken as exact maxima of absolute Bernstein controls. The angular derivative of the horizontal vector has norm at most \((m+2)|U|\). Thus \(\|D C\|<1/4,\ |H|<1/4\) for the two-field sum. Take \(\xi(z)\) equal to zero for \(z\le-1.48\), to one for \(z\ge-.16\), and the normalized quintic smoothstep in between. The actual two successive maps are
\[
        z'=z+\xi(z)H(x_h),\qquad x_h'=x_h+\xi(z')C(x_h).
\]
The first map has positive vertical derivative since \(\|\xi'\|_\infty\le1.875/1.32\). At each new height the second map is identity plus a contraction, hence one-to-one and onto the whole horizontal plane. The maps have continuous second spatial derivatives, with positive Jacobian. They fix the bottom plate by its height, and the other stationary pieces by their radius \(r\ge b-|c_{\rm shell}|>r_0\). Both the \(m=2\) and rotated \(m=3\) contributions can enter the nonanalytic part of the original material immediately inside the plate opening.

### Spatial turn, true material coordinates and full observations

Apply a further map to this new spatial point. Above the original elbow inlet height \(z_0\), take compact smoothstep clocks \(w=w(z)\in[0,1]\) and \(f=f(|x_h|^2,z)\in[0,1]\). Here \(w\) starts .022 above the original inlet and has full rise width at least .67. The actual spatial coordinates are
\[
 z''=z+d w,\qquad
 x_h''=(1+k w+4p w(1-w))R_{-\theta f}x_h+w v .
\]
The box \(d\ge-.22,\ |k|\le.22,\ |p|\le.24\) guarantees a vertical derivative at least \(1-.22(1.875)/.67>0\) and a horizontal scale at least .54. At fixed initial height, subtract the horizontal translation and divide by the positive scale; this recovers \(|x_h|\) exactly. The inverse yaw is then known. This proves that the map of all three spatial coordinates is a diffeomorphism even for large turns. The construction does not assume that the first elbow slice stays pointwise fixed after the preceding two shears.

There are also two genuine material-coordinate changes on the upper part. In a radial material interval of length \(L\), with normalized coordinate \(v\), let \(\psi(v)=64v^3(1-v)^3\), extended by zero. Apply
\[
 x'=x+L\psi(v)(c_0+c_1\cos u+c_2\sin u),\quad
 u'=u+\psi((x'-x_l)/L)(c_3+c_4\cos u+c_5\sin u).
\]
The first three coefficients have absolute value at most .044. Since \(\max|\psi'|=192/(25\sqrt5)<3.435\), \(x'_x>0\). In the second map take \(|c_4|,|c_5|\le.28\). Its angular derivative at fixed \(x'\) is at least .44. Both changes are identity around the complete true pole and at the five material labels used for the rigid-invariant displacement certificates. All physical images and their material maps are therefore continuously joined in the spatial \(C^2\) topology by scaling the actual amplitudes to zero. The radius, marked and unmarked displacements, and the full material Gram matrices require actual estimates on this composed family.

The upper material boundary of the energy comparison is the labeled original elbow inlet. Its spatial image can move. The material maps above are identity there, so its Fourier test traces have the same labels at every time. Solve for the full disk up to the true collapsed pole, which is represented by a single finite-element node. With piecewise-linear periodic boundary traces \(f_i\), positive trial energies \(U\), and \(B_{ij}=\int f_i\,df_j\), trial harmonic conjugate streams give the test matrix \(B U^{-1}B^T\). Indeed \(\int dF\wedge d\psi=\int_{\partial}f\,d\psi\); completing a square in the continuous Dirichlet integral yields this lower bound when the trial energies are evaluated exactly. The reported quadratures and finite eigenvalue calculations are numerical comparisons. Two radial/angular disk discretizations are independent of the full physical curvature, material spectrum and two signed rolling-ball observations.


## Actual spatial and material readings

Run 47618318836, job 145983422752, restored both initial entrance ratios with errors below \(10^{-17}\). Each new radial field has 200 support stations, and its bounds for height and horizontal derivative are respectively .014827 and .110173 for harmonic two, .017867 and .107132 for harmonic three. The directly restored original Cartesian jets differed from the native surface evaluator by less than \(4.45\,10^{-16}\). A centered difference of position and both tangents in the two independent material coordinates compared all six composed derivatives, including both orders of the mixed derivative, to within \(3.86\,10^{-10}\) on the specified check points.

Three terminal shapes were fitted using all 16 spatial and material parameters. Their initial and optimized held full-spectrum errors were \(25.8412\to10.6457,\ 34.8027\to9.4058,\ 43.8822\to8.8292\). On the other spatial layout the optimized errors were 10.7018, 9.5474 and 8.8161. The largest observed unsigned principal curvatures there were 5.0723, 5.2731 and 7.7425. The five spatial points still certified numerical unmarked-displacement margins greater than .905 in all three, and the marked squared-distance test converted to a distance margin between −.02529 and −.02455. The tested terminal values fail the material, thickness and marked-displacement requirements.

The first optimized endpoint gave the selected seven-state spatial family under the stated joint score. Its first positive observation at time .075 already had independent metric error .31532, peak curvature 1.16078 and positive squared ball penetration .03078. At the terminal state the latter penetration reached .87798. On the full capped-disk stiffness grid with 53 radial subdivisions and 71 angular nodes, the strongest of the two energy ratios was 1.003376 at time .55, corresponding to a numerical two-metric tolerance test of .001685. The coarser 34-by-48 grid did not separate the two energies there. Neither of these finite quadrature readings was used as a directed obstruction. Artifact 15974627434, 13869837 bytes, SHA-256 `7fb261daad91399b47a823297fa42ffa63052b86354c7fecaa08ba2702345b41`, contains both complete layouts, the unchanged native fields, 14 upper and handle six-jet arrays, all 7 coefficient vectors and both orders of the energy matrices. The comparisons at the true pole in Cartesian coordinates and the independent areas of the two material regions use these retained fields.

## Two independently adjustable material areas and the genuine polar chart

Let \(M_L\) be the part of the moving handle below the material inlet of the elbow, and \(M_U\) the remainder through the pole. The stationary exterior retains its original area. For a surface in this actual family, change world height by \(z\mapsto F(z)\), where \(F'=s=\exp(\lambda_L\chi_L+\lambda_U\chi_U)\). Choose the nonnegative smooth cutoffs to be positive on disjoint open height intervals which meet only their respective material regions. The new area on either region is
\[
 A_i(\lambda_i)=\int_{M_i}\sqrt{N_z^2+(1-N_z^2)\exp(2\lambda_i\chi_i)}\,dA .
\]
It is continuous and strictly increasing whenever a positive area of nonhorizontal tangent planes meets the positive cutoff. Its range is the open interval from \(A_i(0)-\int_{\chi_i>0}(1-|N_z|)\,dA\) to infinity. The reference area therefore determines a unique true physical velocity parameter precisely when it lies in that interval. One can choose the upper cutoff to vanish in a whole height neighborhood of the pole, or extend it above the maximum of the upper handle. The actual polar graph is quartically flat at its pole with horizontal-axis normal. Cartesian transverse parameters there give the two coordinate tangent vectors and zero second derivatives before applying the physical map. The pole lies outside the horizontal wave supports.

Run 47619156312, job 145986055144, evaluated these quantities on both independent saved quadratures, with separate roots for the two regions. On the finer grid at the final time the lower area changed from 31.33318108 to 31.33329829 before correction, while the upper area changed from 33.55757281 to 40.00837305. The lower root was \(-.000011620\) for both choices of the upper window. For the upper window ending below the pole, the infimum estimate was 32.15098 and the root was \(-1.828664\). For the longer upper window the values were 25.90270 and \(-.4488771\). At the uncorrected polar point the two relative eigenvalue errors were 0 and .30790014. Both pairs of scalar roots were found on both numerical layouts at all seven times. The height primitive in the postprocessor uses 4097-node numerical quadrature. The reported roots and spatial readings are numerical and have no directed integration certificate.

On the final finer layout both corrected geometries still had full relative metric error 10.70180. Their peak unsigned curvatures were 118.5751 and 8.54444 respectively. Both had positive ordered-ball penetration. The time-.075 longer-window correction already had metric error .31532 and curvature 1.16078. Thus matching both areas on the numerical layouts leaves substantial tensor and thickness errors on these physical shapes. Artifact 15974608307, 24180099 bytes, SHA-256 `8d88de3cc53e2b7f999b2d52ebfd36a2344f9300db8545a8a21cf3a81a3394fa`, includes both complete corrected six-jet layouts and the true Cartesian pole at each positive time for each choice of window. The source is `e423cf3e70f0d5773ab8612868c592caa10fb1e3`.
