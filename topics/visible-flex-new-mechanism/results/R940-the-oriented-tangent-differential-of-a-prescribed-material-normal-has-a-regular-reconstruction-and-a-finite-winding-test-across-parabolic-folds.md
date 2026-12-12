# Recovering the oriented tangent differential through a Gauss fold

Let \(g\) be a comparison metric on an oriented material disk, and prescribe the oriented world normal \(N\). Choose a positive isometry \(Q_0:(TM,g)\to N^\perp\) continuous on the **whole disk**. For instance, when a previous oriented immersion with this normal is available, use the oriented polar factor of its own differential relative to \(g\). Set \(L=Q_0^{-1}dN\). Use any local oriented \(g\)-orthonormal frame to write \(Lz=a z+b\bar z\), where
\[
 2a=L_{11}+L_{22}+i(L_{21}-L_{12}),\qquad
 2b=L_{11}-L_{22}+i(L_{21}+L_{12}).
\]
The complex number \(a\) and the scalar \(|b|\) do not change when this material frame rotates. Multiplication by a unit complex number denotes rotation in the oriented material plane.

### The exact differential and position

Where \(a\ne0\), the only possible differentials of an exact oriented immersion inducing \(g\) and having normal \(N\) are
\[
                        dX=\pm Q_0\,a/|a|.
\]
Indeed, write \(dX=Q_0 U\), where \(U\) is a rotation. The second form is symmetric, hence \(U^*L\) is self-adjoint. A real-linear map of a complex plane is self-adjoint exactly when its complex-linear coefficient is real. Thus \(U=\pm a/|a|\), with sign locally constant. At a rank-one differential \(dN\), \(|a|=|b|>0\). The reconstruction passes through that fold without inverting \(dN\). Degeneracy arises when \(a=0\), including an orientation-reversing conformal derivative and a vanishing derivative.

Conversely, if a selection of these tangent one-forms extends continuously over the disk, is closed in the sense of distributions, and is \(C^1\), integration gives a \(C^2\) immersion with the prescribed metric and oriented normal. On a general material region its periods must vanish as well. This constructs positions and does not guarantee injectivity or a prescribed reach. It differs from the pole-to-waist transport of a freely prescribed shape matrix in [the frame construction](R940-polar-orthogonal-frame-transport-with-exact-waist-jet-repair-and-a-global-metric-bound.md).

### Two finite necessary tests without a derivative of the metric error

Suppose the actual first form belongs to \([\ell g,u g]\), where \(0<\ell\le u\). Set
\[
 k=\frac{\sqrt u-\sqrt\ell}{\sqrt u+\sqrt\ell},\qquad
 m=\frac{\sqrt u+\sqrt\ell}{2}.
\]
Write \(dX=Q_0 U H\), where \(U\) is a rotation and \(H\) is positive self-adjoint with eigenvalues in \([\sqrt\ell,\sqrt u]\). Symmetry of the second form gives that \(U^*L H^{-1}\) is self-adjoint. The complex-linear coefficient of \(L H^{-1}\) is \(a c+b\bar d\), where \(H^{-1}z=c z+d\bar z\), \(c>0\) and \(|d|/c\le k\). At a point where \(|a|>k|b|\), the direction of this coefficient differs from that of \(a\) by at most
\[
 \delta=\arcsin(k|b|/|a|).
\]
The possible \(U\)'s lie in the two disjoint arcs of this radius centered at \(\pm a/|a|\). The choice of arc is constant along any connected path satisfying the strict inequality.

* **Degree.** If \(|a|>k|b|\) on a closed path bounding a disk to which \(Q_0\) extends, then \(a\) has winding number zero on that path. Indeed \(U\) extends, while on its boundary it is homotopic to one continuous choice of \(\pm a/|a|\). In particular a nonzero winding forces \(k\ge\min_\gamma |a|/|b|\), with ratio \(+\infty\) if \(b=0\ne a\). This does not assume either sign of Gaussian curvature inside or on the curve. Changing the reference by a rotation that extends on the same disk leaves the boundary winding unchanged.
* **Position.** Put \(\alpha=Q_0(a/|a|)\), a world-valued one-form evaluated on material tangent vectors. Along any such closed path and for each fixed world unit vector \(e\),
\[
 \left|e\cdot\oint_\gamma\alpha\right|
 \le \int_\gamma |e-(e\cdot N)N|\,[k+2\sin(\delta/2)]\,ds_g .
\]
Indeed \(\|H/m-I\|\le k\). The norm of the difference of two planar rotations at angle at most \(\delta\) is at most \(2\sin(\delta/2)\). Hence \(dX/m\) is within this summed operator error of one signed choice of \(\alpha\). Both forms take values in \(N^\perp\), and the period of \(dX/m\) is zero. In particular the error multiplier stays finite at an ordinary parabolic fold where \(|a|=|b|\).

For a given initial metric \(g=G_0\) and any unknown common metric at relative tolerance \(\varepsilon<1\), take \(u=(1+\varepsilon)/(1-\varepsilon)\), \(\ell=1/u\). Then \(k=\varepsilon\) exactly. In the tests the terminal **material** normal field is prescribed. Allowing the terminal material registration or its normal field to change also changes the measured data.

### An actual terminal field and a physical integration on its sphere

On the two further joint degree-six physical updates, evaluate the preceding phase relative to the oriented polar factor of the actual terminal immersion at each material point. The comparison tensor is the unchanged true initial form. At times 1/4, 1/2 and 1 the triangular mesh and local zero solver found respectively 2, 10 and 10 phase zeros. At time one a material circle of angular radius .18 had winding −1, minimum `|a|/|b|` .17038853 and maximum adjacent phase increment .245 radians on an independent 263-angle grid. These diagnostics require interval control along the circle for a finite-error exclusion.

To use the same differential constructively, take its signed branch closest to the supplied physical tangent rotation and downweight small or ambiguous complex-linear parts. Project the difference from the actual position differential onto the gradients of all three Cartesian coordinates through degree six on the material sphere. Each trial changes an actual whole position, with a newly evaluated sphere normal, rather than only changing an angle or choosing independent tangent vectors. Its global area and total mean curvature determine its scale and parallel. The mathematical construction uses the true integral values; the numbers below use spherical quadrature and directional second differences rechecked with another step.

On all seven interior time knots the complete sampled initial-tensor log strain decreased, for example .30485255 to .28033916 at one eighth and .50509580 to .49305810 at one half. No tested terminal step met the joint gates. The terminal state thus remains that of the two joint updates. The complete C² interpolated path on 21 independent clocks has maximum absolute log strain .51634340 before and after, with sampled radius times curvature .99321612 and .99844094, respectively. The independent signed end witnesses are 2.13283089 and 2.61430452. The procedure changed the interior positions without removing the terminal maximum. Run 48916207338, artifact 16591646632, ZIP SHA-256 `7820535aecd4490ffd0f1efac24e9cc431f425bbc6351b7636441cfe2fd87bc3`.

### An odd boundary winding survives an arbitrary replacement of the disk's interior normal field

Keep the same disk comparison metric \(g\), reference \(Q_0\) and prescribed reference normal \(N\). Allow a new immersion with any outward normal \(\widetilde N\) on the disk. Assume only that \(\widetilde N\ne-N\) along its boundary \(\gamma\). There the unique shortest rotation \(R\) carrying \(\widetilde N\) to \(N\) identifies the two normal tangent planes. Define
\[
 \eta=\sup_{\gamma}\|\,Q_0^{-1}(R\,d\widetilde N-dN)\,\|_{g\to g}.
\]
This uses the two material derivatives restricted to the boundary points, including the derivative transverse to the boundary; it involves no derivative of \(R\). If the reference \(a\) winds an odd number of times, then every actual candidate in the metric window above satisfies
\[
                  \eta\ \ge\ \min_\gamma(|a|-k|b|).
\]
In particular, holding just those boundary normal jets fixed already forces \(k\ge\min_\gamma |a|/|b|\), with no condition on the interior normal field. For a prescribed initial form and an unknown common metric at relative error \(\varepsilon\), again put \(k=\varepsilon\).

To prove this, choose an oriented material orthonormal frame on the disk. The old isometry \(Q_0\), supplied with its normal, and the oriented polar factor of the new immersion, supplied with its new normal, define two maps of the disk to \(SO(3)\). Both boundary loops are null-homotopic there. The loop \(R\) is likewise null-homotopic in \(SO(3)\) since its rotation angle is strictly below \(\pi\), so that its principal rotation vector can be continuously scaled to zero. Their relative rotation on \(\gamma\) now belongs to \(SO(2)\) and is null-homotopic as an \(SO(3)\) loop. Its planar winding is therefore even: a rotation through \(2\pi j\) lifts under the unit-quaternion double cover from \(1\) to \((-1)^j\).

Write the coefficients of \(Q_0^{-1}R\,d\widetilde N\) as \(a+\delta a,b+\delta b\). The operator norm of the real-linear difference \(z\mapsto\delta a z+\delta b\bar z\) equals \(|\delta a|+|\delta b|\). If the displayed lower bound for \(\eta\) were violated, \(a+\delta a\) would be homotopic to \(a\) through nonzero coefficients on the boundary, and \(|a+\delta a|>k|b+\delta b|\) since \(k<1\). The symmetry and polar-factor argument applies pointwise after applying \(R\) to both the new normal derivative and the new position differential. Its two disjoint arcs force the planar relative rotation to have the same winding as \(a+\delta a\), up to multiplication by the constant \(-1\), which does not change winding. This contradicts evenness. If the normals are antipodal at a boundary point, the short-rotation identification in the statement is unavailable.

### Arbitrary material registration gives a quantitative alternative on the preimage circle

Let the preceding odd reference circle be \(\gamma\), with comparison metric \(g_0\). A new physical map \(Y\) may have any integrable positions and any interior normals. A global orientation-preserving material diffeomorphism \(\Phi\) may move the entire circle. Assume the registered map \(Y\circ\Phi\) and the original initial metric \(g_0\) fall in the same relative \(\varepsilon\) window around some metric. On the actual preimage \(\Phi^{-1}\gamma\), let \(k\) denote the supremum of \((s_1-s_2)/(s_1+s_2)\) for \(d\Phi:(T_pM,g_0(p))\to(T_{\Phi p}M,g_0(\Phi p))\). Here \(s_1\ge s_2>0\) are its two singular values. Set
\[
 k_*=\frac{k+\varepsilon}{1+k\varepsilon}.
\]
If the physical normal \(N_Y\) is never opposite the reference normal on \(\gamma\), the shortest-rotation comparison on the original circle satisfies
\[
 \sup_\gamma\|R\,dN_Y-dN\|_{g_0\to{\mathbb R}^3}
       \ \ge\ \min_\gamma(|a|-k_*|b|).
\]
Indeed, at \(y=\Phi(p)\) the ratio of the largest to smallest singular value of \(dY_y=d(Y\circ\Phi)_p(d\Phi_p)^{-1}\) is at most \((1+\varepsilon)(1+k)/((1-\varepsilon)(1-k))\). Consequently the symmetric positive polar factor of \(dY_y\) in the original \(g_0(y)\) frame has anticomplex/complex coefficient ratio at most \(k_*\). The odd-winding proof uses just this pointwise ratio on \(\gamma\), with arbitrary positive isotropic scale. Its proof on the disk then gives the stated conclusion.

For unchanged normal jets on \(\gamma\), write \(0<r=\min_\gamma|a|/|b|<1\) with an infinite pointwise ratio when \(b=0\). If \(\varepsilon<r\), every such material registration has \(k\ge(r-\varepsilon)/(1-r\varepsilon)\). Thus a nearly conformal material map cannot eliminate the required change in the boundary normal jets even when it moves every boundary label. The statement allows changes of the physical first fundamental form on the entire disk and needs no previously measured terminal metric.

If the reference \(a\) has no zero on a closed material annulus inside the disk and has odd winding around its core, the required correction crosses the annulus. Fix upper bounds on the material distortion and the transported normal-jet difference for which \(|a|-k_*|b|\) is strictly larger everywhere on that annulus than the allowed difference. Make a point bad when its candidate normal is antipodal to the reference or either allowed bound is reached. The bounds can be positive strict cutoffs so that the good set is open. For a varying registration, evaluate its distortion at the preimage of the tested point. Every simple essential curve in the good set would have the odd reference winding and would contradict the disk argument. The bad closed set therefore has a connected component meeting both boundary circles.

Here is the separation argument. In a compact Hausdorff space each component is the intersection of the clopen sets that contain it. If no component of the bad set met both circles, compactness would give a partition of that set into two disjoint compact sets, the first avoiding the outer circle and the second avoiding the inner circle. Adjoin the closed hole to the first and the exterior of the annulus to the second in a planar disk chart. A smooth function equal to zero near the first and one near the second has a regular intermediate level. At least one of its finitely many closed level components separates the hole from the exterior. It is a simple essential curve of good points, a contradiction. Thus the corrected points include a continuum whose diameter is at least the distance between the two boundary circles. This conclusion requires neither positive two-dimensional area of the corrected set nor an assumption of analyticity.


### A directed circulation on the complete material circle of the six-step sphere

On the terminal six-step sphere, take the material circle of spherical radius .23 centered at the normalization of \((.6145708527177002,-.6803404395033891,.3992988271535165)\). Both position derivatives of the fixed initial sphere and both normal derivatives of the saved terminal material Gauss map enter the test. Before normalization each material Cartesian component and its unit-direction derivatives have trigonometric degree at most the degree of the stored spherical polynomial along this circle. Directed Fourier interpolation first encloses these entries, including the true polar scale and offset of the initial sphere. An adaptive cover with 24,438 leaves bounds \(\max|b/a|\) above by .6085126930 and the world-projected weighted length above by 4.750195813. The absolute lower endpoint of the signed circulation in the original interval arithmetic gives
\[
                      \varepsilon\ \ge\ .01514134204091.
\]
For this last computation, \(h=|e\cdot\oint Q_0(a/|a|)|/\int |e_T|\,ds_{g_0}\) and \(c=\max |b/a|\); the tested lower bound is \(\min(h/(1+\sqrt2\,c),1/(2\max(1,c)))\). When \(\varepsilon c\le1/2\), the arc contribution is at most \(\sqrt 2\,\varepsilon c\). The stored compact decimal display of the wide signed circulation does not preserve all endpoint digits; the calculation takes its directed absolute lower endpoint before formatting. This excludes every integrable replacement position with those terminal material normals and the given initial metric from a common one-ppm window. It requires neither a positive Gauss determinant nor inversion of its differential. The winding test on the separately changed joint terminal sphere uses its own data. Run 48916886576, artifact 16591054324, ZIP SHA-256 `98cf916dd932b06d5e16c5a58ccbd05a107695c9c1756667471c75fbc4169a7e`.

### A strict winding of minus one across a whole annulus of the joint physical world

Use the physically changed joint terminal sphere from the two mass-and-normal steps. The material center is the normalization of \((-.35341070290509663,-.9220568250847906,-.15783563091609443)\). For every material angular radius in \([.18-2^{-16},.18+2^{-16}]\), the conformal coefficient has winding \(-1\), and throughout the annulus
\[
       |a|/|b|>.08009727823,\qquad
       |a|-10^{-6}|b|>.02657418887 .
\]
The world normal and both of its material derivatives are evaluated on the actual saved profile and registration. The initial metric uses its own saved scale and parallel offset. On a circle the numerical frame takes its second normal-plane axis along the projection of the angular-ray tangent. The projection of the complete ray-map derivative into the terminal normal plane is orientation-preserving on the disk since the ray map is positive and the raw radial normal has positive ray component. Its polar isometry gives a smooth disk gauge. The angle between its image of the unit circle tangent and the normalized projected circle tangent is strictly less than \(\pi/2\), as follows from positive definiteness of its polar stretch. Therefore the computational frame gives the same winding.

All unnormalized Cartesian harmonic components and their two tangent derivatives are trigonometric polynomials in the radius and azimuth of degree at most \(L\). The directed discrete Fourier sums in azimuth enclose the central radius data and their radial symmetric difference at separation \(q=2^{-14}\). For each component with global bound \(M\), Bernstein's trigonometric derivative inequalities bound the radial Taylor remainder on half-width \(d\) by \(M(L^2d^2/2+L^3dq^2/6)\). The code obtains \(M\) by absolute summation of the stored polynomials and their first material derivatives. On all 9,495 accepted angular intervals, the entire radius band lies in a certified open half-plane in the conformal coefficient plane. Exact integer crossing counts on a dyadic polygon give the degree. Its endpoints are checked in both adjoining half-planes, so the computed degree equals the degree of every represented circle.

At one ppm, a candidate with the original registration and no antipodal boundary normal must therefore change its transported two-direction normal derivative by more than .02657418887 somewhere on each essential good-normal curve. The set of points where this threshold is reached or the normals are opposite contains a connected component joining the two circles. Alternatively, to retain the normal jets throughout the annulus while allowing arbitrary global position changes and a moving material registration requires \(k>.0800962846\), hence a material singular-value ratio above 1.17414058 on the preimage of any essential curve. The wider interval targets attempted in this run did not provide certificates. Run 48920782337, artifact 16592679495, ZIP SHA-256 `26bd5b4b0a31df0e9001f8a12e1e31ae64a3df922a60e4d10ee849f293e54cab`.

### An explicit compact material correction can open a transverse passage

On the closed annulus fix a smooth comparison metric \(g_0\), smooth material data and the physical normal field. Write \(r=|a|/|b|\) with value \(+\infty\) if \(b=0\). Suppose a smooth transverse arc joining the boundary components stays in \(r\le r_1<1\) and extends slightly beyond both endpoints in this region. It can be displaced within any verified open strip to avoid a prescribed finite set of material marks. Fix \(0<\varepsilon'<\varepsilon<1\). There is a smooth, compactly supported material registration, fixing all those marks, for which the positive complex coefficient divided by the negative one is at most \(\varepsilon'\) all along the transverse arc. Consequently each essential circle in this annulus meets a point where the previous strict phase-separation test at \(\varepsilon\) is unavailable. The material Beltrami norm can be made arbitrarily close from above to
\[
                  \max\{0,(r_1-\varepsilon')/(1-r_1\varepsilon')\}.
\]
The construction keeps the physical image, its reach and all distances between the protected material marks.

Indeed, write the derivative of the inverse registration \(\psi=\Phi^{-1}\) as \(\gamma z+\delta\bar z\) and \(\mu=\delta/\gamma\) in positively oriented \(g_0\)-orthonormal frames. The two coefficients for \(d(N\circ\Phi)\), up to the choice of a smooth output gauge, are proportional to \(\bar\gamma(a-b\bar\mu)\) and \(\gamma(b-a\mu)\). For \(r>\varepsilon'\), choose \(\mu=(s/r)\overline{a/b}\), with \(s=(r-\varepsilon')/(1-r\varepsilon')\). Their modulus ratio is exactly \((r-s)/(1-rs)=\varepsilon'\). For \(r\le\varepsilon'\) a zero correction already suffices. A smooth selection follows by using a slightly smaller positive threshold and smoothing the positive part from above, keeping \(0\le s\le r\); on this annulus \(a\ne0\) and \(b\ne0\) on the strip. This changes the supremum by arbitrarily little.

To integrate the prescribed first derivative exactly along the arc, take \(g_0\)-arclength Fermi coordinates \((x,y)\) about an extension of the arc. The two coordinate vectors are orthonormal on \(y=0\). Put \(B-iA=(1-\mu)/(1+\mu)\), hence \(B>0\), and extend \(A,B-1\) smoothly with compact support on the slightly longer arc. Let \(h(0)=0,\ h'(0)=1\). In the tube use the map
\[
          \psi(x,y)=(x+A(x)h(y),\ y+(B(x)-1)h(y)).
\]
The arc is fixed pointwise. The derivative there has columns \((1,0),(A,B)\), whose Beltrami coefficient is exactly \(\mu\). The support can lie in any prescribed sufficiently thin tube: take \(h'\) even, equal to one near zero, between zero and one on the inner part, and between \(-\tau\) and zero farther out. Choose the two integrals on the positive half-line to cancel and integrate \(h'\); scaling the whole profile makes \(\|h\|_\infty\) arbitrarily small. The derivative differs from the matrix with columns \((1,0),(h'A,1+h'(B-1))\) by \(O(\|h\|_\infty)\). For \(0\le h'\le1\) the complex number \(1+h'(B-iA-1)\) stays in the convex disk \(|1-z|\le k|1+z|\) whenever \(|\mu|\le k<1\). For \(-\tau\le h'\le0\) it is uniformly close to one. The domain and image metric coefficients approach their on-arc values uniformly as the tube shrinks. This proves the claimed distortion bound and gives positive Jacobian. Scaling \(A,B-1\) by a parameter in \([0,1]\) gives a smooth isotopy through local diffeomorphisms. Each map is the identity outside the tube and has degree one, hence is a diffeomorphism. The cutoff on the extended arc can use this same convex segment. This local construction requires no global conformal normalization.

There is also a sharp minimax characterization for this finite test. Let \(r_*=\inf_C\max_C\min(r,1)\) over all transverse arcs \(C\). It equals \(\sup_\gamma\min_\gamma\min(r,1)\) over all simple essential circles. One inequality follows from intersection. For \(\lambda<r_*\), a connected component of the compact set \(\{\min(r,1)\le\lambda\}\) joining both boundary circles would lie in a component of the open sublevel at some intermediate threshold below \(r_*\); that open component contains a transverse path. This contradicts the definition. The planar separation argument above supplies an essential circle with \(r>\lambda\). For \(0<\varepsilon<r_*<1\), the infimum of the required material Beltrami norm to destroy the strict odd-loop test throughout this annulus while keeping the physical normal fixed is
\[
                               (r_*-\varepsilon)/(1-r_*\varepsilon).
\]
The lower estimate is the odd-winding inequality on each essential circle; the transverse construction gives the upper estimate by taking \(\varepsilon'\uparrow\varepsilon\). It removes this specific obstruction. Constructing a position with a common metric still requires solving the full physical equations.

### A certified material passage on the joint terminal sphere

The circle and the admissible transverse interval belong to the same returned physical terminal normal. Use the azimuth of the directed winding calculation about its previously specified center. On
\[
 .18-2^{-16}\le r_{\rm mat}\le .18+2^{-16},\qquad
 \left|\phi-2\pi\,156/512\right|\le 2^{-13},
\]
four radial bands and eight angular intervals per band give \(|a|/|b|<.198599025665\) everywhere, with \(b\ne0\). The sampled central value .17041075 was used only to choose the direction. The bound on the rectangle comes from evaluating the actual tensor and normal differential with 160-bit ball arithmetic. A small change of the transverse arc within this open passage avoids every member of a prescribed finite marked set.

Take \(\varepsilon'=1/(2\,000\,000)\) in the compact chart above. The pointwise shear required along the transverse arc is below .198598545386. The strict margin permits a smooth global inverse chart with \(\|\mu\|_\infty<.198598546\) whose shear defeats the strict one-ppm winding test on every essential circle of the entire annulus. The directed lower bound >.08009628465 for at least one material distortion on each essential circle still applies. Both bounds concern the cost of opening this single normal test. The chart preserves the old spatial image and the chosen marks. No full metric residual was used in deriving either bound.

The runnable input and source are listed under `20261212-certify-a-crossing-band-for-the-integrable-registering-shear-of-the-joint-sphere.json`. Run 48922814178, artifact 16594701540, ZIP SHA-256 `1c8b4e3e4c5fb832add4c9bc72fa40d9e53a9ddcfa511510580f0e0c2ed7efc1`.

### Disjoint spherical caps can prescribe true material differentials while keeping their centers fixed

Take disjoint spherical caps of angular radii \(0<R_j<\pi\) with centers \(c_j\), and orthonormal tangent frames \(E_j:\mathbb R^2\to c_j^\perp\). Put \(T_j=E_jA_jE_j^T\) for any real \(2\times2\) matrices \(A_j\), \(h_j=1-\cos R_j\), \(s_j=(1-n\cdot c_j)/h_j\) and \(\chi_j=(1-s_j)_+^4\). For \(x\ne0\) define the positively homogeneous map
\[
 L(x)=x+\sum_j\chi_j(x/|x|)\,T_jx,\qquad \Phi(n)=L(n)/|L(n)|.
\]
The material map fixes every center and each label outside the open caps. Its tangent differential at the \(j\)-th center is exactly \(I+A_j\) in the specified frame. It agrees to third derivative order with the identity on each cap boundary. If
\[
                      b=\frac{432}{343}\max_j\|A_j\|_{\rm op}<1 ,
\]
it is an orientation-preserving global \(C^3\) spherical diffeomorphism and its round-metric Beltrami norm is at most \(b\). The same statements hold throughout continuous time under the uniform inequality. The bound is independent of cap radius.

Indeed only one summand has nonzero derivative at any direction. With \(s=s_j\in[0,1]\), \(\|T_jn\|\le\|A_j\|\sin\angle(n,c_j)\) and \(|\nabla_{S^2}s|=\sin\angle(n,c_j)/h_j\). As \(\sin^2\angle(n,c_j)\le2h_js\),
\[
 \|DL-I\|\le\|A_j\|\left[(1-s)^4+8s(1-s)^3\right]
 =\|A_j\|(1-s)^3(1+7s)\le(432/343)\|A_j\|.
\]
The bound extends across all cap boundaries. Extending \(L(0)=0\) yields a Lipschitz perturbation of the identity of norm at most \(b\), by integration along straight segments. For each \(y\) the contraction \(x\mapsto y-(L(x)-x)\) gives a unique preimage. Positive homogeneity identifies the induced spherical map with \(\Phi\). On the quotient spaces by the input and output rays, the induced derivative and its inverse have norms at most \(1+b\) and \(1/(1-b)\). Passing to unit directions divides both singular values by \(|L(n)|\). This gives the Beltrami estimate. At a fixed center \(T_jc_j=0\) and \(\chi_j=1\), yielding the asserted differential.

Applied before another physical material map, this construction changes the full registered first form by its true pullback. If a signed displacement certificate uses a finite family of labels, placing each label outside all open caps or at a cap center preserves its material position throughout this change. A simultaneous physical change still requires its own marked and unmarked estimates.
