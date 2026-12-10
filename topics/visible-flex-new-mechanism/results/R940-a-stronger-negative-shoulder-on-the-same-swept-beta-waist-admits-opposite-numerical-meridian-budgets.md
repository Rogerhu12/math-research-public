# A stronger negative shoulder on the same swept Beta waist admits opposite numerical meridian budgets

The protected waist is the same curve as in [the complete proof for the previous mouth](R940-the-true-transverse-beta-rim-has-complete-rolling-center-exposure-and-a-closed-thick-reflected-sphere-with-a-moving-circular-seat.md). The swept arc, the opposite material landmarks, the planar curvature and the initial frame have the same mathematical definitions. We change the intrinsic and physical negative shoulder. Material meridional arclength is \(z\), material waist arclength is \(u\), and \(g=dz^2+J(z)^2du^2\), with \(J(0)=1,J'(0)=0,J''=-KJ\). The selected new prescription is
\[
d=3/5,\quad a=9/25,\quad\delta=1/131072,\qquad
K(z)=-d^2\ (0\le z\le a),\qquad
K(z)=-d^2[1-((z-a)/\delta)^4]\ (a\le z\le a+\delta).
\]
The end has \(K'=4718592/25\). The constant negative segment clears the forced weak circular sector because \(da=.216>.205\). The old \(d=1/2,a=.42\) mouth violated the equal-length condition for any positive radial pair in the [full diameter range supported by the quarter witness](R940-two-complete-meridian-lengths-are-linear-in-the-physical-support-of-a-positive-cap-on-the-true-transverse-beta-rim.md). Its length gap is greater than .00103593 on the first part of that range and greater than .01194882 on its last part.

## Actual constant-segment return

Run 48542018315, job 149136286755, artifact 16402669795, ZIP SHA-256 `6a37e52e5a1e5be13f02ce7c354670566b7c77e2564cca50f315af3f55a2edef`. The source and parameters are pinned at `44b373da1d50e5a49f9fce8f85122b2df224ad63`. The new unit-asymptotic calculation used seven physical curvatures and six physical exit levels on 4096 angles. It developed the selected \(d=.6,a=.36\) on 12288 independent angles. The retained `true-unit-asymptotic-numerical-exit-on-the-new-stronger-beta-shoulder.npz` has SHA-256 `cabe89ac2e687a38438903c96b40c8e04683bcef7d05a59aa39b52208a3f205c`. Its coordinate is the waist's unit asymptotic parameter. It includes the sampled position, normal, and the fixed-frame shape entries \(k,m\) on the constant negative surface. This return ends at \(z=a\).

At the chosen rolling radius .296, the sampled focal ratio is .917403, the largest norm of an inward rolling center is 1.133077, and its smallest normal support exceeds .0132104. The two axis normal latitudes are approximately \(-.041154,-.540268\). A bank of point donors under all sampled tangent planes with ball radius 1.166 produced \(L_x-L_y=-.04341643\) for a weak-axis donor of height 1 and \(+.77549926\) for a strong-axis donor of height .65. The integral is over each full normal meridian. For the first donor the two lengths are about 1.717987 and 1.761403. The changed negative profile therefore supplies candidates on both sides of the necessary equal-length relation left open by the old mouth's exclusion. These are discrete measurements at the constant-segment exit. Ordered exposure, both length signs and the radius budget at the parabolic exit require their own full-interval computation.

## Directed input for the complete new exit

Uniform dilation by \(s=6/5\) of this new physical surface yields normalized constant curvature \(-1/4\). In the scaled problem the waist radius is \(s\rho\), the terminal level has scaled depth \(sa=.432\), and the normalized unit-characteristic period and physical initial positions are recomputed from that scaled waist. Dividing the resulting positions by \(s\) and multiplying shape eigenvalues by \(s\) recovers the original surface. The true radial and angular derivatives use the same homothety. This use of the characteristic inequalities is independent of the numerical arrays of the earlier \(d=1/2\) mouth.

The terminal strip uses its own common characteristics and genuine \(K'_*\). The normalized and physical gauges are related before allocating the material error terms. For a normalized periodic abscissa \(x\) of length \(L\), the speed in the final material curve, relative to \(x/L\), is
\[
J_b\,\frac{du_b}{d(x/L)}
  =\frac{J_b}{J_a}\exp\!\left(-\int_a^b C_u/J\,dz\right)
       \frac{2L\cos f}{s\cos\psi}.
\]
Here \(C=m/k,\ \cos\psi=v>0\), \(A+B=2\cos f\,T_{\rm principal}\) in the normalized system, and the derivative inside the exponent is evaluated along the same common characteristic. This speed lets a whole-cell test integrate ordered pairs in either order. Write \(Y=X-.296N\). Along the rim the relevant derivatives, divided by this positive material speed, are \((1-.296k)T-.296kC V\) and \(k(T+C V)\) for \(Y\) and \(N\) respectively. A direct separated-pair test uses \((Y_i-Y_j)\cdot N_i\). For nearby points an exact integration over the intervening material triangle uses \(Y'(\xi)\cdot N'(\eta)\) with the two possible orderings. Multipliers on the first and last partial cells range independently in \([0,1]\); complete interior cells retain their entire signed contributions. A positive diagonal derivative gives strict exposure for distinct points of a common cell.

For smooth convex supports agreeing on the two common boundary jets, each mirror length is affine in support. Two true opposite signs would allow their convex interpolation to satisfy both lengths with one cap while preserving common boundary data and a common inward rolling ball. Radial equality of the full interior metric remains a separate global equation.

The new directed donor calculation includes a centered ball of radius .001 in each center hull and explicitly checks separation from every contact plane. Whenever these checks close, support above .001, up to the stated smoothing tolerance, gives an isotropic positive-flow margin over the full positive cap. Convex interpolation preserves that margin.

## A full angular moment on arbitrary positive rotational disks

Parameterize the intrinsic metric from pole to mouth by \(dl^2+C(l)^2d\theta^2\), with the angular period \(2\pi\). Write the outward positive shape operator in the orthonormal angular and meridian directions as \((k,m;m,n)\). Let \(a=\langle k\rangle_\theta,\ b=\langle n\rangle_\theta\). In this orientation averaged Codazzi gives \((Ca)'=C'b\). The same formula holds on reversing the meridian arclength. With \(K=-C''/C\) it gives the exact identity
\[
W=(Ca)^2+(C')^2,\qquad W'=2CC'(ab-K).
\]
The identity applies to a \(C^2\) immersion and \(C^2\) radial metric on the open disk with continuous second form. Distributional Codazzi suffices: angular derivatives integrate to zero and the averaged equation gives \(Ca\) continuously differentiable. The limit at a regular pole is \(W=1\). No physical reflection assumption enters this argument.

At every positive circle, \(k>0\) and \(n=(K+m^2)/k\). Consequently
\[
ab-K=a\langle m^2/k\rangle+
  \frac K2\left\langle\frac{(k(\theta)-k(\phi))^2}{k(\theta)k(\phi)}
    \right\rangle_{\theta,\phi}\ \ge0 .
\]
If the principal radii are at least \(r\), this gives \(ab-K\ge ar\langle m^2\rangle+Kr^2\operatorname{Var}(k)\). The opposite inequality is \(ab-K\le(1/r-a)(a-rK)\le(1-r^2K)^2/(4r^2)\): each positive shape matrix has trace at most \(1/r+rK\), and the trace estimate survives averaging. Thus on each subinterval with \(C'\) of one sign, the actual variation of \(W\) bounds the weighted angular variance in both shape entries. Equality throughout an open interval where \(C'\ne0\) forces \(m=0\) and \(k,n\) constant on each circle there. In particular \(W\ge1\) between the pole and the first maximum of \(C\). If \(C'<0\) between that maximum and a mouth with moment \(W_*\), then \(C_{\max}^2-C_*^2\ge4r^2(1-W_*)_+\).

The new terminal computation evaluates \(Ca=(2\pi)^{-1}\int kJ\,du\) with its own directed spatial speed and \(C'=(J'/J)C\) with the exact strip bound. Thus neither angular bin width nor the asymptotic parameter itself is used as a substitute for the true material weight. These inequalities are necessary for the specified positive radial realization. The two meridian lengths and this moment leave further interior shape conditions open.

## A positive cap with two exactly equal meridians on the new parabolic rim

The selected prescription now has a continuous directed certificate on the entire negative belt and its parabolic boundary. The source and parameters above produced the unarchived data in workflow run 48547602602, artifact 16407172200, ZIP SHA-256 `54b6bf8eba45efcee13158e6de345b2e9e3b2858428439df8e6bf81fee6b9c3d`. The complete boundary enclosure is `certified-true-terminal-normal-center-cauchy-boxes-65536.npz`, SHA-256 `063cf7762e783af592c0e89014385fb186cb714d0975418a03cf19c39faedab5`. A distinct finite trace, `finite-fixed-material-terminal-position-frame-and-curvatures-on-the-new-stronger-beta-rim.npz`, SHA-256 `25200fe11f33a90b494721e4864a54b837fd42ca0204e48b4d106a430e13cbab`, provides the actual numerical fixed-material frame for subsequent disk calculations. Its numerical maximum \(|X_u-JT|\) is .000131777. Use the interval enclosure for continuous assertions.

The true seam and belt bounds are
\[
.296\,\|S\|<.942200,\qquad
|X-.296N|<1.133579,\qquad N\cdot(X-.296N)>.0123811 .
\]
The original weak circular seat extends over the complete protected quarter motion, with a residual positive half-width exceeding .0168593 in the seat test. The angular normal turns by less than .639808 from its waist normal on any fixed meridian. At the new terminal circle \(V_3-CT_3>.8243418\), \(N_3<-.0408154\). The degree-one normal azimuth is consequently a positive graph on the entire final circle. Among all 1024 cyclic cells the diagonal \(Y'\cdot N'>1.1829182\). Direct support separates 987412 ordered cases, with margin above \(3.81\times10^{-7}\). The two triangular integrals dispose of the remaining 61164, with margin above \(5.63\times10^{-7}\) beyond adjacent cells. Opposite cells can occur twice in this counting; the coverage includes every ordered pair. Adjacent and common cell arguments are strict off the diagonal by the positive derivative test. This gives strict full rolling-center exposure on the true rim. The genuine angular moments give \( .2393904 < \langle k\rangle\langle n\rangle < .3681303\) at \(K=0\).

The two finite sets of 194 center donors, both within radius 1.172, have strictly positive margins above .002 behind **all** true contact planes. Both include the radius-.001 origin ball as an additional center body. Let \(h_+\) and \(h_-\) be the supports obtained by the convex smoothing, common collar cutback, and positive \(t^{3/2}\) addition in [the actual exposed-rim construction](R940-the-true-transverse-beta-rim-has-complete-rolling-center-exposure-and-a-closed-thick-reflected-sphere-with-a-moving-circular-seat.md). The construction there uses only strict exposure, the transverse one-sheeted normal boundary, a positive curvature-margin reserve, and the genuine two shape derivatives. These conditions have been supplied anew. Use the new \(K'_*=4718592/25\) in the coefficient \(c=(2\sqrt2/3)\sqrt{k/K'_*}(1+C^2)^{3/4}\). The physical two-jet chart through the boundary is the same general reparametrization from that proof. Select common smoothing and cutoff scales with support error below \(10^{-5}\), ensuring \(Q(h_\pm)\ge .295\,\sigma\) and \(h_\pm-.296>.0009\). The strictly separated donors and origin ball never change the near-boundary unsmoothed support; both resulting caps have the same prescribed boundary position and full second form. All operations respect the two mirror planes.

The complete directed support integrals allow the following intervals, including that tolerance:
\[
.7729580<L_x(h_+)-L_y(h_+)<.7812914,\qquad
-.0513122<L_x(h_-)-L_y(h_-)<-.0443579 .
\]
Take \(h_\lambda=(1-\lambda)h_-+\lambda h_+\), with the unique zero of the affine length difference, \(\lambda\in(0,1)\). Both boundary jets, support and radius bounds survive convex interpolation. This produces a single actual positive cap with **exactly equal** pole-to-rim lengths on the two reflection planes. Its reflected partner closes the same belt. Its full support is less than \(1.172+.296+.00002\), so both corresponding caps lie in that centered sphere. The full negative belt has a smaller position bound. The signed parallels of the closed bare sphere have positive radial projection for offsets through .294 by the preceding focal and support bounds. The degree-one covering and strict ordering on rays prove the entire two-sided normal tube, including pairs meeting different parts of the sphere.

Choose a sufficiently small positive inward bump on the protected circular seat, with the material quarter displacement and the off-center location from the exposed-rim construction. Strict support and focal bounds persist for all phases. The resulting movie has \(D_0<2.9361\), reach at least .294, both signed material discrepancies at least .8845 at the terminal quarter, and strictly different centered inertia at that same phase. The complete belt and dent have the same material metric at every phase. Its positive caps have passed the two exact meridian equations. Making their **full** angular metric independent of phase is still required. Neither the equal meridians nor the variance identity establishes the one-ppm comparison on those disks.

## An explicit finite cap and a convex replacement for its failing transition

On the actual numerical terminal frame, smoothing the two center-donor caps and solving their affine length equation gave a mixing fraction .0581632674 and both lengths 1.740170312. In the harmonic disk with boundary \((\cos u,\sin u)\), all three metric entries were differentiated with respect to 30 physical support directions and a positive radial conformal factor. Every direction vanished with its first derivative on the two meridians. The derivative of the harmonic chart was obtained by solving its two differentiated Dirichlet equations. Four physical steps reduced the working weighted metric residual from .431883 to .425146. On the independent 72 by 240 mesh the harmonic triangles folded on a fraction .001224 and the minimum sampled signed radius was −10.1931. This finite cutoff construction therefore cannot inherit the strict normal tube of the existence construction. The reproducing external data are in run 48549435499, artifact 16406217412, ZIP SHA-256 `e920f508c772760a6b986bb20d2488d9b28d4057892c1537cf0d5d7ac5b332fa`.

Here is a replacement using only convex maxima in the change from the true rolling-center envelope to the interior. Write \(H(n)=\max_s Y(s)\cdot n\), where the smooth ridge has strict full exposure at \(n=N(s)\). Suppose that \(Y_e=Y-eN\) also exposes its corresponding foot at every \(N(s)\), for some \(e>0\). Such an \(e\) exists for the new rim: near the diagonal the signed second order coefficient of the supporting excess is \(Y'\cdot N'>0\), uniformly on the compact parameter circle, while \(1-N(u)\cdot N(s)=O(|u-s|^2)\). Away from the diagonal the old excess has a strictly positive minimum.

Place balls of radius \(e(1-\gamma)\) at the centers \(Y_e(s)\). Their support \(G\) satisfies the two useful opposite inequalities
\[
G(N(u))\le H(N(u))-e\gamma,\qquad
G(n)\ge H(n)+e[1-\gamma-\cos\delta]
\quad\text{if }\operatorname{dist}_{\mathbb S^2}(n,N(S^1))\ge\delta .
\]
The first uses the extra-offset exposure. For the second, evaluate the ball belonging to any maximizing foot of \(H(n)\). Choose \(\delta\) inside a tubular neighborhood where the original envelope is smooth. That local smoothness follows from strict exposure, \(Y''\cdot N=-Y'\cdot N'<0\), and the implicit function theorem with the global separated-foot margin. Choose \(0<\gamma<1-\cos\delta\).

A finite constant-temperature log sum of the ball supports approximates \(G\) uniformly with conserved positive convexity on homogeneous extension: first choose a dense finite bank of centers for a uniform lower estimate, then bound the upper error by \(\tau\log M\). Taking both errors smaller than a quarter of each of the two margins permits a smooth compact convex maximum with \(H\). This equals the exact \(H\) in an open neighborhood of every physical rim normal and equals the smooth convex branch outside its uniqueness collar. Thus its restriction to the entire upper domain is smooth away from the prescribed rim regularity, with nonnegative support-radius tensor throughout. No derivatives of a varying cutoff have been subtracted from a curvature budget. The strictly separated interior point donors and the ball at the origin may then be added by the same compact convex maximum. The support can still approximate the original hull arbitrarily closely by first taking a sufficiently small \(e\), since \(\|G-H\|_\infty\le 2e\). For the full cap one adds the common .296 ball and the matched parabolic correction already proved above. The limit is only used to select one admissible set of parameters.

Additional axis motion is also possible without changing the equal-length equation. For a smooth \(\psi(z)\) supported above all rim normals, \(z=n_3\), set
\[
w=(n_1^2-n_2^2)\big[(1-z^2)\psi'(z)-3z\psi(z)\big].
\]
The difference of its restrictions to the two normal meridians is \(2\frac{d}{d\beta}[\cos^3\beta\,\psi(\sin\beta)]\). The endpoint terms vanish, so adding any multiple of \(w\) leaves the two meridian-length difference unchanged. The individual plane curves can change. This identity does not impose the remaining complete-disk metric equations.

The additional exposure is now quantitative on this same rim. The complete ordered-pair integral test, applied directly to the saved interval cover with \(Y\) replaced by \(Y-eN\), closes for each \(e=.002,.004,\ldots,.018\). At .018 the smallest same-cell derivative bound is still greater than .15877019; the number of unresolved ordered pairs is zero. At .012 the same bound is greater than .5001629. The actual boundary also satisfies \((X\times T)_3>.5533210\), so its spatial azimuth goes monotonically once around the vertical axis. These calculations use the external true rim cover specified above, with the parameters in `20261210-additional-inward-offset-on-the-true-stronger-beta-rim.json`.

For a smooth strictly convex realization, spatial rays permit a finite bracket without differentiating a very stiff Gauss chart. Samples \(X_i\) and their outward normals \(n_i\) give the outer bound \(\min_{v\cdot n_i>0}(X_i\cdot n_i)/(v\cdot n_i)\) on the radial distance along a unit ray \(v\). The radial extent of the convex hull of the sampled positions and known interior rolling-ball points gives the lower bound. The actual harmonic-disk stiffness and its full three-entry metric can thus be evaluated on successive spatial meshes with independently refined normal samples. The positive-diameter result above still concerns the exact support, and estimates on a finite spatial mesh are reported separately.
