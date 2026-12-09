# A two-contour Hardy estimate and complete material-time propagation in curvature angle

The two-boundary Hardy norm on a circle is
\[
 \|u\|_a^2=\frac12\sum_{\pm}\int_0^{2\pi}|u(x\pm ia)|^2\,\frac{dx}{2\pi}.
\]
The convention at $a=0$ is the real $L^2$ norm. All coordinates in this note are normalized angular variables of period $2\pi$ unless a physical angle or optical time is explicitly written. The curvature equations below are first written in the physical angle $\theta$ of period $2\pi/3$ and its equally scaled curvature angle $\phi$. Passing to $X=3\theta,\Phi=3\phi$ multiplies angular derivatives by three. Precise constants for both conventions are given below.

**Two contours.** Suppose $F$ is a holomorphic, degree-one lift from $|\Im z|<b$ to $|\Im w|<a$, real on the real axis with $F'(x)\ge m>0$. For any periodic Hardy function on the latter strip,
\[
                         \|u\circ F\|_b\le m^{-1/2}\|u\|_a.            \tag{1}
\]
Both complete Fourier signs and the mean are included. For trigonometric polynomials let $U$ be the periodic harmonic function with boundary values $|u|^2$ on both lines. Periodicity, subharmonicity and the maximum principle give $0\le|u|^2\le U$. On the two contours at $b'<b$, the sum of the two angular averages of $U\circ F$ equals twice its real average: the average of any periodic harmonic function is affine in the ordinate. Changing variables on the real circle bounds the latter by $m^{-1}$ times the real average of $U$, since $U$ is nonnegative. The same affine identity at $\pm a$ gives (1). Fourier truncation, completion and $b'\uparrow b$ prove the general statement, allowing a boundary of the image to meet a boundary of the input strip. Combining arbitrary signs in the output causes no additional factor. For example the two-contour Fourier multiplier estimate at radii $a_1>a_2$ is
\[
 \|\partial_x u\|_{a_2}\le\frac{\sqrt2}{e(a_1-a_2)}\|u\|_{a_1};
\]
the $\sqrt2$ follows from $\cosh(2a_2n)/\cosh(2a_1n)\le2e^{-2(a_1-a_2)|n|}$.

**A fixed material clock.** Use positive-$\tau$ pressure and write the actual R607 negative-band Hamiltonian
\[
 y_\tau=c y_\theta+a p,\qquad p_\tau=\partial_\theta(c p+\kappa D y_\theta)+V_f y .
\]
Here $\kappa=-w^2K>0$ in the open band, $a=W^{3/2}/(-C)$, $D=1/(w^2(-C)\sqrt W)$, $c=-M/C$, $Q=w(-C)/\sqrt W$. In particular $aD=1/Q^2$. The force coefficient is the negative of the true signed weak value,
$V_f=2\kappa W^{-3/2}-3w^2F W^{-5/2}$. These are the true R614/R617 type-fixed coefficients. The physical Gauss residual in the value has not been set to zero.

Let $q(\tau)=\langle Q\rangle$, and take the real, degree-one curvature lift $\phi$ with $\phi_\theta=t=Q/q$ and $\phi(\tau,0)=0$. Under this time-dependent change, write $\pi=p/t$ for the density, $\bar c=ct-\phi_\tau$, $h=wW$, $b=(\partial_\tau-\bar c\partial_\phi)\log h/2$. The original signed drift identity is $H=[Q_\tau-\partial_\theta(cQ)]/Q$. Thus
\[
 q'/q=\langle QH\rangle/\langle Q\rangle,\qquad
 \bar c_\phi=q'/q-H,\qquad \bar c_{\phi\phi}=-H_\phi.
\]
This includes the derivative of the moving angular coordinate. The principal coefficients at fixed $\phi$ are $a t=h/q$ and $D t=1/(q h)$. Now put $u=y/\sqrt h$, $P=\sqrt h\,\pi$. Direct differentiation gives the exact system
\[
 (\partial_\tau-\bar c\partial_\phi)u=P/q-bu,\qquad
 P_\tau=\partial_\phi(\bar c P)+(\kappa/q)u_{\phi\phi}+bP+Bu,
\]
where
\[
 v=(\log h)_{\phi\phi}/2-((\log h)_\phi)^2/4,\qquad
 B=q(2\kappa-3w^2F/W)/(-C)+\kappa v/q .
\]
The quantity $b$ equals $(w'/w+D_0\log W)/2$, using the original R607 signed formula $D_0\log W=-2v_{\rm orig,\tau}(-\kappa/w^2+F/W)/C$. With these signs the canonical pressure on a reversed time leg must also be reversed. Equivalently apply the displayed system with the original orientation throughout and reverse its signed generator whenever advancing backwards. There is no time differentiation of the full weak potential in these identities.

At R607 the basic physical strip is available from the original true coefficient comparison on $|\Im X|\le.015$, $X=3\theta$, including the narrow radial sleeves. At the actual negative-band field $-\Re C>.242,\Re W>.56$, and on $|\Im\theta|\le.0037$ the physical $Q,1/Q$ enclosures are below $5.225(1.00023),1.976(1.00023)$ respectively. In $|\Im X|\le.005$, the real-positive analytic factors $-C,W$ give $|\arg Q|\le(3\pi/4)|\Im X|/.015\le\pi/4$. This follows by applying the maximum principle separately to the imaginary parts of their analytic logarithms; each vanishes on the real axis and has modulus below $\pi/2$ at the outer boundary. Since $q\le5.225(1.00023)$, the normalized map $\Phi_X=Q/q$ has positive real part above $.0683$ throughout this strip. The interval integral of its derivative gives univalence on the lifted convex strip. Integrating its real derivative up each vertical line bounds its upper and lower image ordinates by $\pm .005(.0683)$. Periodicity and degree one then place the whole normalized curvature strip $|\Im\Phi|<.0003415$ in its image. A fixed-angle finite trigonometric representation and the original $C^2$ temporal joins make the required angular derivatives of the first two temporal slots continuous across these joins. The radial metric pieces and positive $\kappa$ are absolutely continuous on compact interior subintervals. The simple endpoint roots and their signed monotone collars are supplied by the original R607/R630 physical clock. The strip inclusion asserts holomorphy. It does not give numerical time integrals of $B,b,\bar c_\phi$ in a given propagated strip. [Original true coefficient comparison](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md) · [Endpoint coordinate map](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md).

**Every switching history.** Let $z=\sqrt\kappa$. In physical curvature angle define $U_\pm=P\pm z u_\phi$ and choose a positive constant $M$. On an interior interval the three real characteristic velocities are $\bar c+z/q$, $\bar c-z/q$ and $\bar c$, with the transport operators $\partial_\tau-(\bar c\pm z/q)\partial_\phi$, $\partial_\tau-\bar c\partial_\phi$. Along the respective characteristics
\[
 D_\pm U_\pm=\bar c_\phi U_\pm+bU_\mp+
    \frac{z'}{2z}(U_\pm-U_\mp)+(B\mp z b_\phi)u,\qquad
 D_0(Mu)=\frac{M}{2q}(U_++U_-)-b(Mu).                         \tag{2}
\]
In normalized curvature angle the characteristic velocities all acquire the same factor three and their normalized angular derivatives are unchanged; $z b_\phi=3z b_\Phi$. All switched legs use the same physical $\tau$. In particular their velocity derivatives consist of the same $\bar c_\phi$ at possibly different points, with no derivative of the purely radial $z/q$.

For a decreasing normalized strip $a(t)=a(0)\xi(t)$, take $\xi(t)=\exp(-\int_0^t L)$ with $L$ bounding $|\Re\bar c_\phi|$ on the containing strip. The imaginary velocity is the vertical integral of the real derivative and vanishes at real angle. Therefore every backward characteristic from radius $a(t)$ stays in the earlier radius $a(s)$. This is true for each switching word by the scalar differential inequality, including a smaller initial radius used as an analytic reserve. The corresponding real composition has derivative at least $\exp[-\int_s^t L_r]$ if $L_r\ge|\bar c_\phi|$ on the real circle. One may take $L_r=\sup H-\inf H$ pointwise in time from the true signed data. The integral of this oscillation must be bounded on the entire time range. A signed integral on a single material trajectory does not suffice.

Use the maximum of the three component Hardy norms. For quantities suprema below are taken on the chosen containing strip at each time; scalar radial factors are exact. On an interior subinterval the propagator for (2) has bound
\[
 \exp\!\int \left\{
 L_r/2+
 \max\left(\sup\Re\bar c_\phi+\sup|b|+(z'/z)_+
       +\max_\pm\sup|B\mp z b_\phi|/M,\quad
              \sup(-\Re b)+M/q\right)\right\}\,dt .               \tag{3}
\]
To verify the row estimate, put the complex diagonal multipliers on their own characteristics; their moduli cost the exponentials of their real parts. Apply (1) to each intervening composition and price the off-diagonal multipliers by their suprema. Each free time interval costs $\exp(\int L_r/2)$ on precisely that interval, so for an arbitrary word the total derivative cost is taken only once on the full time interval. Equivalently the positive comparison for the vector of component norms has diagonal contribution $\sup\Re\bar c_\phi+z'/(2z)$ in each wave row and off-diagonal cost $\sup|b-z'/(2z)|$. Their sum is at most $\sup\Re\bar c_\phi+\sup|b|+(z'/z)_+$. This signed diagonal is essential at an outgoing root where $z'\le0$. On the characteristic of $Mu$ the two off-diagonal pressure coefficients sum to $M/q$. The positive variation of $\log z$ is finite on the interval from a fixed positive switch point to the terminal root, because it has a monotone terminal collar and $z>0$ away from it. Prove (3) first short of the endpoint. Its uniform estimate passes to every smaller strip via Fourier compactness and the unique true Cauchy trace. Thus $u,P=(U_++U_-)/2$ retain genuine bounds at the endpoint. Its conormal and both Frobenius coefficients are then obtained by the original canonical trace and the actual cap graph.

**Regular initial collar.** To start from a nonzero true pressure at a root, fix a collar length $\ell$, choose $r\ge\sup_{[0,\ell]}\sqrt{\kappa}>0$, and use $(r u_\phi,P,Mu)$ instead. All three quantities now follow the same drift $\bar c$. In this order the only derivative off-diagonal entries are $(r/q)\partial_\phi$ in row one, column two, and $(\kappa/(rq))\partial_\phi$ in row two, column one. The multiplication entries are $\bar c_\phi-b,-r b_\phi/M$ in row one; $\bar c_\phi+b,B/M$ in row two; and $M/q,-b$ in row three. Let $B_0$ bound $\max_i\{\sup\Re B_{ii}+\sum_{j\ne i}\sup|B_{ij}|\}$ for the multiplication matrix $B$ on the containing strip. The row uses the real part of its complex diagonal. Only the off-diagonal entries are priced in modulus. Relative to the transported normalized radius assume a spare $\delta>0$ and
\[
 \gamma=\frac{3\sqrt2}{\delta}
       \int_0^\ell \max(r,\kappa/r)\,\frac{dt}{q(t)\xi(t)}<1 .
\]
Then the operator from the starting radius to the terminal one with normalized reserve $\delta\xi(\ell)$ spent is bounded by
\[
 \frac{\exp\{\int_0^\ell (B_0+L_r/2)\,dt\}}{1-\gamma}.            \tag{4}
\]
To prove this, first propagate the full multiplication matrix along the common drift, without the two derivative entries. On every subinterval and every transported substrip, exponentiate each diagonal along its own characteristic. Its multiplication norm is bounded by the exponential of the time integral of its supremum real part. Variation of constants in the off-diagonals, or the positive row comparison in (3), then bounds this whole propagator by $\exp\int(B_0+L_r/2)$. This also holds for negative diagonal prices. Fix $k\ge1$ derivative insertions in Duhamel's formula relative to this whole propagator. Spend a normalized radius $\delta/k$ at each insertion. Apply Cauchy to the entire state produced by all the earlier multipliers and transports: no derivative is commuted through them. The cost of one derivative stage is $3\sqrt2\, k\max(r,\kappa/r)/(e\,q\,\xi(t)\delta)$. The multiplying rates in that stage are radial. All $k+1$ derivative-free propagation segments partition the original time interval, hence their exponential product is bounded by the single factor in (4). The ordered integral of the $k$ identical unsigned scalar rates supplies $1/k!$. Using $k!\ge(k/e)^k$ gives $\gamma^k$, and summation includes the $k=0$ term. The resulting series converges on each strict inner scaled strip, solves the original evolution by variation of constants there, and gives (4) by completion at the indicated radius. This regularization uses a constant angular derivative scale, never $1/z$ at the initial root. At its exit $\|(U_\pm,Mu)\|_{\max}\le2\|(r u_\phi,P,Mu)\|_{\max}$ since $z(\ell)\le r$. These arguments apply with actual boundary source and actual conormal, with their transformed input norms; those norms must be paid independently. A distributed source is inserted at its own time by the inhomogeneous integral.

Equations (1)–(4) retain arbitrarily many transitions, both spatial Fourier signs, and the mean. To use their result for the remaining 61970-dimensional Schur equation requires the actual time integrals of the complex row prices, the available radius on every leg, the normalization of both real endpoint traces, and both exterior arms. The existing ten physical trials and their signed material pairings do not by themselves supply those whole-arm norms.

## A measured full passage at R607 in gradient and pressure variables

Set \(k=\partial_\phi\log h/2,\ Y=y_\phi/\sqrt h,\ R_\pm=P\pm zY\), and
\(B_*=q(2\kappa-3w^2 F/W)/(-C)\). For \(D=\partial_\tau-\bar c\partial_\phi\),
\[
 DY=P_\phi/q+(\bar c_\phi-b)Y+kP/q,\qquad
 DP=(\bar c_\phi+b)P+(\kappa/q)(Y_\phi-kY)+B_*u .
\]
In particular the two wave rows of (2) have the exact replacements
\[
 D_\pm R_\pm=\bar c_\phi R_\pm+(b\pm zk/q)R_\mp+
 (z'/2z)(R_\pm-R_\mp)+B_*u .
\]
The scalar row uses the same half sum of the two pressures. At the initial root use \((rY,P,Mu)\), with the same derivative entries and norm as in (4). Its additional angular multipliers are \(rk/q,-\kappa k/(rq)\), one per wave row. Thus \(z|k|/q\) is required in the interior and \(r|k|/q\) suffices on the initial collar. The two derivatives previously required in \(v,b_\phi\) have canceled. Under reversal one uses the new inward time and momentum, with the signed drift and \(b\) reversed. The growing logarithmic variation must be evaluated in the direction of the passage.

**Actual radii.** The 2952-row positive quantity called negativeH in R592 is precisely the sum of each cell's width times the positive part of minus the *infimum* of \(\Re H\) over its whole angular complex tube. The positiveH uses the positive part of the supremum. The observer first encloses all angular cells on the boundary, with interpolation remainder, then forms the two radial sums in opposite orders. Their sum bounds the integral of the angular oscillation over the whole tube, including the real weighted average which gives \(q'/q\). The comparison at R607 enlarges each adverse part by at most \(1.561(.0017)\) on physical \(|\Im\theta|\le .00235\), including the common-clock displacement. Consequently the common integrated \(L,L_r\) in (1)–(4) are both bounded by
\[
 h_* = .255926759+.006101509+2(1.561)(.0017)=.267335668 .
\]
Every subinterval is dominated by this same positive integral. At either true root \(.919<q_e<1.008\). Integrating forward from the south for the upper bound and backwards from the north for the lower gives
\(.9109<q<1.017\), using the one-sided positive bound \(.006101509+1.561(.0017)\). On \(|\Im X|\le.0054\), the vertical image of \(\Phi_X=Q/q\) on either side has height at least
\[
 { .0054\over 1.977(1.017)}\,{\sin(.27\pi)\over .27\pi}>.0023749 .
\]
Here \(|1/Q|<1.977\) and the logarithm argument estimate on the full .015 strip gives \(|\arg Q|\le 50\pi|\Im X|\). The preimage of the claimed strip stays inside the physical \(\theta\) tube used for the rate comparison. Shrinking the radius by the true scalar transport costs at most the fraction \(1-e^{-h_*}\). [Original full-domain signed sums](../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md) · [Cell extrema and their integration order](2026-12-07-e68bc6c3-R592-forty-seven-complex-domain.py) · [True field transfer](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md).

**Clock and tilt.** Write \(u_g=(\log w)'\) for the metric slope. In the negative band \(u_g'=\kappa>0\). The true-root point rows, including the additive metric disks, have \(u_{g,S}>.04466829,\ u_{g,N}<.38955067\), \(w_S>1.0019,w_N<1.593\). The points before the small outward enlargements are \(u_{g,S}\in(.0446682938077,.0446682938085)\), \(u_{g,N}\in(.3895506599539,.3895506599552)\). The extra displacement of either root is below \(2\,10^{-12}\) with slope derivative vanishing at the turn and bounded by .001 on this short collar. Monotonicity gives globally \(1.0019<w<1.593\), \(\int|u_g|=\log(w_N/w_S)<.464,\ \int\kappa<.344883,\ \int z<.734\), the last by Cauchy–Schwarz with the true time length below 1.561. Input is original run 48202502790, artifact 16237197415, ZIP SHA256 c12b247ee93e6e59ed758408bba9dc12d53283a681308a06e0da8a8457b719e5, member full-body/extended-roots.json under old-body/true-complete-body-transfer-48184080967, SHA256 b7c5ba50464eb636d2ac7b4831722b911c23dc63a4883726c3b0243488a34469. Both exact root neighborhoods, including the shell-free actual metric corrections, are used.

The true material tilt \(k/q=W_\theta/(2QW)\) equals minus the \(\ell\) of the two-primitive estimate since \(W_\theta=-2(v_\tau M_{\rm Hess}+v_\theta C)\). Its genuine real bound at R607 is .775490. On \(|\Im X|=.015\) the original analytic gradient bounds and the actual small gradient increments give \(|v_\tau|/w<1.6,\ |v_\theta|/w<.75\), while \(|M_{\rm Hess}|<1.476,\ -\Re C>.242,\ \Re W>.612\). The outer bound for \(|k/q|\) is \((1.6(1.476)/.242+.75)/\sqrt{.612}<13.434\). Three lines in physical \(X\), at each fixed time, give \(|k/q|<(.775490)^{16/25}(13.434)^{9/25}<2.166\) on the .0054 strip. This step is performed before the inverse time-dependent angular coordinate. The true integral of the whole-circle supremum of \(|F|\) on the same physical strip is \(f_*<4.014875\,10^{-8}\). [R607 tilt with all perturbations](2026-12-08-e68bc6c3-R617-effective-matching.md) · [Original expression for the tilt](2026-12-07-e68bc6c3-R580-two-material-primitives.md) · [Full physical comparison](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) · [Integrated true determinant including the two ends](2026-12-08-e68bc6c3-R607-time-integrated-negative-gauss-residual.md).

The true signed \(D_0\log W\) above and the formula for \(B_*\) now give, on the whole contour,
\[
 I_b={.464\over 2}+{1.6(.344883)\over 1.0019(.242)}
       +{1.6(1.593)f_*\over .242(.612)}<2.51,\quad
 I_B={1.017\over .242}\left(2(.344883)+{3(1.593)^2 f_*\over .612}\right)<2.900 .
\]
These upper-bound the integrals of the respective absolute suprema. Choose \(\ell=.00002,\ r=.024495,\ \delta=.00002,\ M=1.3\). Both true core slopes satisfy \(2.19t\le\kappa(t)\le30t\) up to \(\ell\) in the inward time of that core. Thus (4) has \(\gamma<.150\). After the initial collar, the positive variation of \(\log z\) in either full passage has exponential at most
\[
 {.396\over .006617}(6.092)(1.926)<703 .
\]
Indeed \(z(\ell)>.006617\) and \(z_m<.396\). On the first half express the positive log variation as the net endpoint log change plus the negative variation. From the middle to the opposite end, the positive variation is the negative variation in that end's inward time. In each half the existing actual Perron gain dominates the exponential of the inward negative log variation alone. Its computation explicitly adds half the positive variation of \(-\log\kappa\) per cell, with other nonnegative contributions and the protected moving metric perturbation budget; on the monotone initial germ that negative variation vanishes. The two inequalities use its actual strong gains independently in their original inward orientations. [Cellwise log integrals](r508_physical_material_integral/projected_critical_momentum.py) · [Nonnegative sum in one_weight](r508_physical_material_integral/matched_critical_impulses.py) · [Transferred full R607 bounds](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md).

**Complete material estimate.** For a wave launched at either exact turning latitude, take the maximum of the three Hardy norms of \((rY,P,Mu)\) at radius .0023749. At the opposite true turn the maximum of the Hardy norms of \(P,Mu\) at radius .0018024 is bounded by **13000000** times that input maximum. The same bound applies to the wave components \(R_\pm\) on the terminal approach, with the radius varied as above. Indeed the terminal radius exceeds \((.0023749-.00002)e^{-h_*}\). Use the core comparison with the new multiplication rows, then the exact \(R_\pm\) rows. Every component has a common upper integrated log rate, exclusive of the explicit positive variation of \(\log z\), bounded by
\[
 3 h_*/2+I_b+I_B/M+1.561 M/.9109+
          2.166(.734+r\ell) < 8.956332.
\]
The additional \(r\ell\) covers the entire initial collar's tilt; overlap with the full \(\int z\) is harmless. Multiply by the core factor \(1/(1-\gamma)\), the change of wave variables of norm at most two, and the displayed full positive variation. The [independent rational arithmetic](r508_physical_material_integral/r634_hardy_physical_clock.py) checks the combined price before decimal rounding. The input normalizations \(P=\sqrt{wW}\,p\,q/Q,\ rY=r\,y_\phi/\sqrt{wW}\) and \(Mu=M y/\sqrt{wW}\) are part of the estimate. In particular a right hand side known only at a narrower input strip must use its own width, or a new free-pressure tail bound. No bound for the remaining 61970-dimensional inverse or either complete exterior arm is assumed here.
