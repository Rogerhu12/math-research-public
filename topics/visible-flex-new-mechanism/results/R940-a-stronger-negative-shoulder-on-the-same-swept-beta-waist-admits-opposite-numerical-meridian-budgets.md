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

## Spatial ray geometry and smooth interior variations

For the finite terminal position on this mouth, take \(e=.012,\gamma=.002\) in the recessed-ball construction and smooth the two opposite interior support functions. Directly integrating the two full axis supports gives length differences \(-.0457789010\) and \(+.7715634628\). Their convex combination at \(0.05600945584\) gives both lengths \(1.7420626893\). On 60 radial by 192 angular material points, 136 by 544 supporting directions bound the spatial ray radii from above. The convex hull of the actual supporting points and inward rolling-ball points bounds the same radii from below. The largest computed interior difference is .004605, with median .000297. The midpoint mesh has no flipped harmonic triangle, has least outward face cosine .37998, and has twelve boundary energy eigenvalues between .82835 and 1.20714. Its largest three-entry metric error against the fitted radial density is 1.38022. These are finite prices for the explicitly sampled terminal field. The full true-belt construction and its two signed length margins are the independently proved statements above. In particular, the spatial ray estimates do not assume that a sampled owner proves uniqueness on the continuous true collar. The numerical seed is the member `convex-recessed-ball-equal-meridian-beta-cap-and-spatial-ray-sandwich.npz`, SHA-256 `776def30cc2bf72b639feb49a0e1d389acce4095f072ba003bfb13bb509ecb46`, in the archived construction data.

An interior rolling radius gives a first-derivative version of a radial bracket. Suppose the true contact \(Rv\) of a unit spatial ray has outer unit normal \(n\), \(L\le R\le U\), and some supporting halfspace of normal \(n_i\) gives \(U=h_i/(v\cdot n_i)\) with positive denominator. Supporting the interior ball centered at \(Rv-rn\) by the same plane gives
\[
  1-n\cdot n_i \le (U-L)(v\cdot n_i)/r.
\]
Every known interior point \(P\) also implies
\[
  s\cdot(P-(v\cdot P)v)\le U-v\cdot P,\qquad
  s=\frac{n-(n\cdot v)v}{n\cdot v}.
\]
Where \(n\cdot v>0\), the exact spatial ray metric is \(R^2(\sigma+s^\flat\otimes s^\flat)\) in unit angular directions. Thus true position and normal enclosures on a continuum of rays suffice for its three components even if the Gauss-coordinate speeds have narrow peaks. A discrete set of brackets alone only tests the sampled rays.

To vary the physical surface, each additional interior point cloud can be placed strictly behind every rim contact plane using the continuous terminal boxes. The four sign copies of each horizontal point preserve both mirrors. Convex combinations of the resulting whole supports preserve the common rolling radius and the boundary data. For each choice of the other cloud coefficients, solve the two linear equations for the original positive/negative cloud coefficients to impose total weight one and equality of the two meridians. Strictly positive reserves on both anchors persist under small errors in the length integrals. Each physical variation then changes the harmonic Dirichlet solution on its own disk.

In the harmonic disk write the trial radial comparison as \(e^{f(t)}(dr^2+r^2d\theta^2)\), \(t=r^2\), increasing from pole to mouth. Let \(C_*\) be the mouth radius and \(p_*\) its intrinsic derivative towards the pole from the incoming belt. Then the matching conditions are
\[
 f(1)=2\log C_*,\quad f'(1)=-1-p_*,\quad
 f''(1)=-f'(1),\quad f'''(1)=K'_* C_*^3/4-2f''(1).
\]
Indeed \(C=e^{f/2}r\), \(\partial_\ell=-e^{-f/2}\partial_r\), and \(K=-2e^{-f}(f'+t f'')\). An outer cubic bubble equal to \((t-1)^3/6\) near the mouth imposes the last derivative without constraining the inner radial knots. Matching these radial quantities alone leaves the full spatial metric to be solved.

The spatial donor solver also encloses both whole axial support integrals for every cloud using the actual terminal boxes. The finite satellite spacing contributes at most half one rim mesh step times the bound on the derivative of the recessed centers. The compact maxima and donor temperatures contribute explicit one-sided support errors. These bounds price the support formula even before the chosen numerical transition has a whole-cap regularity certificate. If the true residual has either sign, convex interpolation with the certified anchor of opposite sign restores the equal-length condition. This last correction can change the metric and must be repriced on the corrected surface.

## A continuous smoothing on all normal directions

There is also a construction on the true rim that does not require a numerical choice of the width where a single sampled owner remains active. Let \(Y\) be its rolling-center curve, in a period-one parameter with Lipschitz constant \(A\), and write \(H(n)=\max_\xi Y(\xi)\cdot n\). Choose a nonnegative smooth function \(\eta\) on the sphere. It is positive off the rim normal curve and equals the eighth power of signed spherical distance on a collar. For \(\tau=\epsilon\eta>0\) put
\[
 H_\epsilon(n)=\tau\log\int_0^1 e^{Y(\xi)\cdot n/\tau}\,d\xi .
\]
Set \(H_\epsilon=H\) on the normal curve. The normalized period measure matters for the following sign. Denote the tilted probability density by \(p\) and its relative entropy by \(D=\int p\log p\). For \(Q_f=\nabla^2 f+f\sigma\),
\[
 Q_{H_\epsilon}\succeq-D Q_\tau,\qquad
 \nabla H_\epsilon+H_\epsilon n=\int Yp\,d\xi-D(\nabla\tau+\tau n).
\]
Indeed the perspective \(B(x,v)=v\log\int \exp(Y\cdot x/v)\) is convex and positively one-homogeneous. Its partial derivatives are \(\int Yp\) and \(-D\). Composing its Hessian with \((dn,d\tau)\) leaves a nonnegative quadratic form. The remaining covariant terms give exactly \(-D Q_\tau\) by Euler's identity.

The Lipschitz bound gives an interval of measure at least \(\min(1,\tau/A)\) on which \(Y\cdot n\ge H-\tau\), with \(A=0\) interpreted separately. Hence \(0\le D\le1+\log^+(A/\tau)\) and \(0\le H-H_\epsilon\le\tau[1+\log^+(A/\tau)]\). Both \((1+|\log\eta|)\|Q_\eta\|\) and \((1+|\log\eta|)(|\nabla\eta|+\eta)\) are bounded. The possible loss of rolling radius, and the displacement of the new center from the convex hull of the old centers, are therefore bounded by \(C\epsilon(1+|\log\epsilon|)\) uniformly on the sphere. Any strict prior radius, diameter and donor-separation margins absorb this explicit type of perturbation for sufficiently small \(\epsilon\).

The exposed rim has a unique nondegenerate maximizer on some collar, by the strict contact and \(Y'\cdot N'>0\) proved above. With the differentiability needed for three support derivatives there, the parameter-dependent Morse change of variable \(q^2=H-Y\cdot n\) gives \(\int e^{(Y\cdot n-H)/\tau}=\sqrt{\tau}\,J(n,\sqrt{\tau})\). Here \(J\) and its first three derivatives extend continuously and \(J(n,0)>0\). This follows by applying the change on a cutoff neighborhood of the maximum, scaling \(q=\sqrt{\tau}\,u\) and differentiating the smooth bounded amplitude under \(e^{-u^2}\). The complementary integral and its derivatives are exponentially small. Consequently \(H_\epsilon-H=\tau[\tfrac12\log\tau+\log J]\) has zero derivatives through order three on the rim. The contact position and the two derivatives of its regularized physical parametrization are preserved, including the prescribed common \(3/2\) support term when it is added. This supplies a smooth alternative over the whole sphere. The finite spatial-ray figures above use their separately specified recessed-ball support.

## The three-dimensional donor update

Twenty-four additional symmetric point clouds were constructed behind the true terminal contact planes. The least computed separation exceeds .00200009. Starting from the preceding two-cloud body, one accepted physical step among fifteen candidates moved the common finite mirror length from 1.74206269 to 1.77894999. The updated shape has positive weights about .759845 and .001 on the previous anchors and .239155 on the three-dimensional cloud with top 1.04 and both horizontal scale factors one. The full 12-trace physical energy and three Gram components were varied together, with the boundary-matched radial density and a newly solved harmonic map for each trial. The centered physical directional derivative differs from its two-sided check by less than \(1.93\,10^{-9}\) in each residual component.

On the independent 120 by 448 normal grid and 53 by 172 spatial-ray grid, the midpoint mesh changed from three-channel RMS .254385 and peak 1.380820 to .222469 and 1.177365. The twelve boundary energies changed from [.82833,1.20716] to [.85485,1.16978]. This mesh has no harmonic fold, minimum outward face cosine .37665 and largest interior radial bracket width .002316. Its corresponding conditional rolling-ball normal angle is at most .12432 radians. For the same physical coefficients the true terminal boxes give the two support-integral difference in [−.005815,.004521], with opposite true-anchor intervals [−.051930,−.041267] and [.766478,.779000]. The finite equal-length value is inside this interval. If correcting towards the positive anchor the correction fraction is at most .005815/(.766478+.005815). In the other direction it is at most .004521/(.041267+.004521). Neither correction inherits the finite Gram price. The resulting physical mixture, independent mesh and radial coefficients are reproducible from `stronger-beta-convex-donor-mixture-and-metric.npz`, SHA-256 `d25723ae5d7e8cd61b968bcf98044bf09418ce1eb3a88ee72f93d7fc937f13ef`.

## The long-axis rotation test on this true transverse mouth

For a positive radial cap the spatial rotation field is \(\omega=C(kV-mT)-C'N\), with \(C'\) towards the pole. The [long-axis height test](R940-a-horizontal-sign-on-the-rim-alone-forces-a-diameter-violating-polar-height-on-the-424-positive-disk.md) applies if \(\omega_y\ge0\) throughout the positive-\(y\) half-mouth. On this stronger fixed mouth, directly enclosing all 1,024 true terminal boxes gives long-axis intercept \(1.36545093<a<1.36653165\), long height \(.35924854<z_0<.36073423\), normal latitude \(-.04132287<\beta_0<-.04095916\), and
\[
 .33678952<(a-C)\cos\beta_0,\qquad
 .08609951<C'+\sin\beta_0<.09029755.
\]
Under that sign condition any positive radial filling would require \(H-z_0>3.7297751\). This exceeds the complete diameter allowed by the existing material witness. Thus an exact positive radial completion within that budget must have a strictly negative value of \(\omega_y\) on the open half-mouth.

The same true boxes give \(\omega_y>-.074813\) across the entire half-mouth and a strict positive witness \(\omega_y>.1160523\) on one full interval. They leave the required small negative value undecided. The 8,192-angle finite frame near the long axis has minimum about \(3.2\,10^{-11}\) over points with positive \(y>10^{-8}\). That sign has no whole-mouth error certificate. A variable negative curvature law changes both the developed Cauchy field and the radial slope in the height inequality.

## Changing the negative curvature along the retained waist

Forty new radial laws use independently specified initial, mid-shoulder and terminal strengths, with two smooth joins and a final short transverse ramp. For the actual profile \((.80,.65,.36)\) on a shoulder of length .33, the 8,192-point physical development has \(\max|X_u-JT|<3.92\,10^{-11}\), maximum scaled focal value .93969 over the computed shoulder and .91435 on the physical rim jets. The sampled exposure ratio is .114449 and the two donor length differences reach −.07998 and +.78049. The horizontal rotation component has finite half-mouth minimum about \(6\,10^{-15}\), whereas the conditional pole rise is 3.92571. This screen therefore supplies no robust negative rotation or viable same-sign pole height for that candidate. The refined shape is stored as `nonconstant-negative-profile-new-beta-waist-and-terminal-rotation.npz`, SHA-256 `ce9c29ad1edf45abe67361a49cd093eabb2bd65c817e706c5bd1ab8112cde9ad`. The other laws were screened at lower resolutions.

## The stronger unchanged mouth also excludes a positive radial filling in the reflected diameter window

A correlated estimate retains the cancellation in the horizontal angular rotation. Use the unit characteristic fields \(A,B,P,Q\) of the constant shoulder and \(C_w=P_{\rm waist}/(2\pi)\), where \(P_{\rm waist}\) denotes the material perimeter. At the level \(a=9/25\) the component is exactly
\[
 \omega_{a,y}=C_w\,\frac{-d(PB_y+QA_y)+J'_a(A_zB_x-A_xB_z)}
 {|A\times B|}.
\]
This follows by resolving the principal frame in \(A+B,A-B,A\times B\). We enclose this numerator before dividing. The numerical propagation uses 65,536 periodic characteristic abscissae. On each rectangular space-time cell meeting the actual level, bilinear interpolation of the numerator uses its four vertices and an error at most \((M_{xx}\Delta x^2+M_{tt}\Delta t^2)/8<.000093535\), from the first- and second-derivative budgets for all four fields. The propagated errors of those fields are included in each vertex enclosure. The norm of the cross product has a positive cell lower bound, and unit lengths supply the upper bound 1. The mirror indices are exact nodes. Taking the union over the entire physical half-mouth gives \(\omega_{a,y}>-.000723538\).

In the transverse strip write \(c=m/k,\ b=1/k\). Along the common characteristic the weight of \(\omega_a\) in \(\omega_*\) is \(J_* b_a/(J_a b_*)\). Subtract this multiple of the constant-level expression. What remains is
\[
 \frac{C_*}{b_*}\,[V_*-V_a-(c_*-c_a)T_a-c_*(T_*-T_a)]
 +\left[\frac{J_*b_a}{J_ab_*}q_a-q_*\right]N_a-q_*(N_*-N_a).
\]
The bracket is exact. The implementation bounds the change in each component by the saved true cell, the transverse frame speeds and the characteristic shear and reciprocal-curvature estimates. The original lip \(\delta=1/131072\) gives \(\omega_{*,y}>-.002588\) everywhere on the positive half. The same constant segment followed by the two genuinely shorter lips \(2^{-20}\) and \(2^{-24}\) gives bounds \(-.000951021\) and \(-.000738216\) respectively. Their Cauchy traces differ. The half-mouth enclosure on the constant segment is available in `correlated-stronger-beta-material-half-mouth-rotation-and-strip-bounds.npz`, SHA-256 `e3ccf885826bf01404542f439c6aa8fed9b94c822aa4a5a8473ef334f30aecec`.

For the original lip apply the [spherical strip contact inequality](R940-a-spherical-strip-contact-estimate-forces-a-strictly-negative-horizontal-rotation-of-quantified-size-on-a-positive-radial-mouth.md). Suppose the positive radial cap and its reflected partner belong to the diameter window \(D\le2.948334\) and have reach at least \(r=D/10\). The normal is a single azimuth graph below the equator. The [Gauss image and reflection argument](R940-the-true-beta-rim-forces-global-support-and-uniqueness-of-a-common-positive-filling-and-both-material-mirrors.md) supplies global support and both vertical mirrors. The imposed lower partner is the horizontal reflection. Hence \(H,x_{\rm eq}\le D/2\). The entire upper rim has positive height: along the meridian \(V\) starts vertical and turns by at most \(3.184(.36+2^{-17})<\pi/2\), using the full negative-belt curvature bound. Further \(X\cdot N>.296\), \(N_z<0\), so the projection onto the horizontal normal direction at the lower end of each strip ray is positive. The projected convex arc increases horizontally up to the equator and then decreases to zero. Its horizontal variation is at most \(D\), and its vertical variation at most \(D/2\). Its length is therefore at most \(1.5D\).

The strip half-width \(l=1/2\) gives \(\sqrt{1+l^2}<1.119\) and average \((1+u^2)^{3/2}<1.14\). At the transverse mouth \(q=(J'/J)C<.132\) by \(C<1.028374,\ J\ge\cosh(.216),\ J'<.130613\). With \(\eta=.002588\) the contact coefficient is \(\Lambda\le \eta(1.14)(1.5D)/(rl)<.088510\). Thus the right side of the necessary inequality for \(a-C\) is strictly less than
\[
 (.132\cdot1.119+.002588/8)(2.948334/2-.359248)+.088510(2.948334/2)<.295523 .
\]
The true long intercept and radial circumference give \(a-C>1.36545093-1.028374>.33707\). This contradiction excludes every such exact positive radial filling within the stipulated diameter window, including the equal-meridian convex mixtures above. Their closed-surface reach and landmark conclusions stand. The inequality uses exact radial symmetry and the reflected placement. A physical change of the incoming Cauchy data or of the cap curvature sign pattern is needed to resume that exact construction. No one-ppm lower bound is inferred from the angular rotation obstruction.
