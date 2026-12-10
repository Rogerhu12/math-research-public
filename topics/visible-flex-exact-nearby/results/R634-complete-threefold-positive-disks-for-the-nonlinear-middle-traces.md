# Matching the two regular positive disks on the locked meridian

## I. Complete regular disks receiving the actual nonlinear middle traces

**Proved.** Fix the original locked R607 metric. For any of the physical middle solutions that extend across both turning circles, including the original data and the open middle-data set, choose a material latitude just beyond each turn inside its strictly positive collar. The cut locations may depend on the input. On the two pole-to-latitude disks of this *same* metric there are unique positive threefold reflection-symmetric Gauss--Codazzi tensors with the following exact boundary data. The disks include the entire positive wings past the original small polar cuts and their regular poles.

* At the southern latitude the disk attains the entire mean-free angular normal curvature of the incoming body.
* At the northern latitude measure normal curvature along an unoriented direction that rotates by an additional $3\theta/2$ in the polar frame. The disk attains **every** coefficient $\cos(3j\theta)$ of that measured body curvature for $j\ge2$.

This works for arbitrary smooth sizes of these projected data. For each *fixed* pair of latitudes the two disk maps are locally smooth in the appropriate Hölder spaces at every smooth input. In particular they are nonlinear receivers for variable incoming data. The unprescribed outputs, including their constant terms, are part of the matching equation below.

### The rotational threefold disk problem

Use $g=dr^2+a(r)^2d\theta^2$ on a smooth positive rotational disk with regular pole, $a'(R)>-1$ at its rim, and $K>0$ up to the rim. The reference surface of revolution exists since $a'$ decreases from one. Write $(A,B,C)$ for radial, mixed and angular entries of the definite second form in its positive-normal convention, $h=(A+C)/2$, $w=(A-C)/2-iB$. In the sector invariant under $\theta\mapsto\theta+2\pi/3$ and $\theta\mapsto-\theta$, set
$$
 w_\gamma=e^{2i\gamma}w,\qquad C_\gamma=h-\Re w_\gamma,\qquad B_\gamma=-\Im w_\gamma .
$$
Take $\gamma=0$ for a short disk $a'(R)>0$; otherwise take $\gamma=3\theta/2$. In the latter case the direction changes by $\pi$ in one material sector, so $C_\gamma$ is a well-defined even threefold function and $B_\gamma$ is odd. In a pole-regular conformal frame the complex coefficient $q$ obeys $w=e^{2i\theta}e^{-2\omega}q$ on the rim. Thus the boundary functional uses $e^{id\theta}q$, with $d=2,5$ respectively. Project $C_\gamma$ onto the real threefold modes of frequency at least $d$. This removes only its mean for $d=2$ and exactly its mean and third harmonic for $d=5$.

Here are the alterations needed in the complete proof of [R371](R371-global-full-curvature-charts-on-positive-rotational-disks.md), whose stated period was $\pi$. For two positive tensors, and also for a linearized variation, the physical curvature difference has the real boundary representation $\Re(Ue^{id\theta}e^{-2\omega}\delta q)$, with $U$ strictly in the left half-plane. Their interior difference solves the homogeneous generalized-analytic inequality in R371. Its nonzero boundary curvature difference must have at least $2d$ alternating sign intervals. Indeed in the disk similarity factorization and boundary reparametrization from R371, the remaining boundary phase has winding $d$. After removal of its zero-winding part by a nonvanishing analytic multiplier, the real part is that of a holomorphic function divisible by $z^d$, times a positive weight. A nonzero such real part is orthogonal to all frequencies below $d$. With fewer than $2d$ sign changes a real trigonometric polynomial of degree at most $d-1$ formed from the separating half-sine factors contradicts orthogonality. The zero case forces the holomorphic function to vanish identically. A nonzero constant has no sign change, and $\ell_0+\ell_3\cos3\theta$ has at most six. This proves nonlinear uniqueness and excludes the kernel of the projected linearized problem in the two cases.

For the index count, homotope to the Cauchy--Riemann system with boundary functional $\Re(e^{id\theta}q)$ as in R371. This homotopy commutes with the dihedral symmetries: $q$ transforms by $e^{-2i(2\pi/3)}$ under the sector rotation, and $d-2$ is divisible by three. Average a particular bulk solution equivariantly. For the remaining projected boundary residual $f$, take the holomorphic function $G$ whose real boundary value is $f$ and whose imaginary constant at zero vanishes. Its Taylor powers are positive multiples of three at least $d$, with real coefficients. Then $q=G/z^d$ is regular, has the required character and reflection, and solves the remaining rim row. Conversely its homogeneous projected row has zero kernel by the same expansion. Hence the elliptic Fredholm boundary operator has index zero; its trivial kernel gives an inverse at each solution. The inverse and the implicit function theorem give local smooth dependence.

For the continuation to arbitrary smooth input follow $\lambda f$, $0\le\lambda\le1$. At the rotational reference the entire rotated directional curvature is $h_0-\Re(e^{2i\gamma}w_0)$, with $w_0$ real and constant at the rim. The change from the reference is $\lambda f+\ell_0$ or $\lambda f+\ell_0+\ell_3\cos3\theta$. In the first case $|\ell_0|\le\|f\|_\infty$ by the sign comparison. In the second case reflection at both $0$ and $\pi/3$ gives $|f'|\le\|f''\|_\infty\min(\theta,\pi/3-\theta)$ on that sector. Since $\sin3\theta\ge(6/\pi)\min(\theta,\pi/3-\theta)$,
$$
 |\ell_3|\le(\pi/18)\|f''\|_\infty,\qquad
 |\ell_0|\le\|f\|_\infty+|\ell_3|.
$$
Exceeding the first bound would make the difference strictly monotone on each of six successive sectors, inconsistent with ten sign changes. This bounds the full boundary profile and its derivatives along the path. The rim curvature estimate in R371 uses the coefficient $(a'(R)+\gamma')/a(R)$ and the positive *unrotated* $C$ on the left of its radial maximum identity. The coefficient is positive in both cases, including the overhanging case where $\gamma'=3/2$. All the remaining maximum, ellipticity, boundary Hölder, and higher estimates of R371 use this positivity and the bounded first two derivatives of the recovered full directional profile. The interior estimates on the closed disk use strict positivity of $K$. They give compactness along the path and hence existence at $\lambda=1$. On the simply connected disk these tensors develop to genuine isometric immersions with a regular pole. No assertion of global injectivity for arbitrary large inputs is needed for the chart.

### Application at the nonlinear physical traces

On the original negative band $u=(\log w_{\rm met})_\tau$ lies in $[0,.391)$, including the roots; in the strictly positive intervals $u'=-w_{\rm met}^2K<0$. Southward of the southern root the outward-from-pole slope is $a'(R)=u>0$. At the northern cut the outward slope is $-u>-1$ by continuity. Choose both latitudes strictly in the positive side of their two-sided genuine solution collars, and if needed shrink them so the body's angular normal curvature retains a nonzero sign. The determinant $K>0$ there permits the same positive normal convention on the candidate and each receiving disk. The caps, metric and symmetry axes are the original ones. [Original smooth rotational metric](R487-an-exact-smooth-threefold-metric-with-exactly-two-simple-turning-circles.md) · [Physical clock bounds](../notes/2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md) · [Actual physical middle and its open set at both turns](../notes/2026-12-10-e68bc6c3-R634-one-physical-zero-gauss-graph-between-the-two-actual-turns.md)

In each local outward frame take the disk input from the actual incoming body. There is no linearization, residual forcing or truncation in these two solves. Let $\Delta$ denote body minus the resulting disk. All second-form matching on the two selected latitudes is equivalent to
$$
 \langle\Delta C_S\rangle=0,\quad \Delta B_S=0,\qquad
 \langle\Delta C_{\gamma,N}\rangle=0,\quad
 [\Delta C_{\gamma,N}]_{\cos3\theta}=0,\quad \Delta B_{\gamma,N}=0 .
$$
There are two complete odd functions and three real coefficients. Indeed the projected even rows already vanish; after these remaining rows vanish all other entries follow from $A_\gamma=(K+B_\gamma^2)/C_\gamma$. Rotating back gives the full geometric tensor. In a common material coordinate choose the corresponding consistent normal and meridional signs. The pieces then have the same metric and second form on their common rim. The combined tensor is continuous and satisfies Codazzi weakly without an interface measure (alternatively align one position and frame and use uniqueness of the angular development ODE). Development of this global flat frame system over the simply connected sphere gives a $C^2$ isometric immersion. Conversely a matched definite disk with these symmetries must be the stated receiver by uniqueness.

The unsolved rows are nonlinear equations on the *same* middle data; their values have not been bounded away or set to zero here. This construction supplies full physical positive disks receiving the genuine data all the way to each pole. Their immersion bounds, agreement with the original supported scalar charts, gauge and irrational phase, and the closed embedded family's geometric requirements are additional questions. The cutoff is strictly on the elliptic side; no estimate uniform as it approaches the parabolic latitude is used.

### Complementary all-amplitude prescription of the mixed curvature

On the same southern disk one can instead prescribe the **entire** odd physical shear $B$. On the northern disk prescribe every $\sin(3j\theta)$ coefficient of $B_\gamma$ for $j\ge2$. These two free-data problems again have unique actual positive disks for all smooth inputs, with locally smooth input dependence. They offer alternative receivers on the same metric.

For this boundary measurement the difference is simply $-\Im(e^{id\theta}e^{-2\omega}\delta q)$, with $d=2,5$ as above. The zero count and Fredholm proof apply with a constant phase multiplying the boundary functional. In the model, take the holomorphic extension with the prescribed *imaginary* boundary part, using its odd sine coefficients and a zero real constant. Frequencies below $d$ are removed, so division by $z^d$ is regular and gives the same character and real reflection symmetry. South has no missing odd frequency. North has at most a missing $\ell_3\sin3\theta$ relative to its rotational reference. Along $\lambda f$, a coefficient with $|\ell_3|>(\pi/6)\|f'\|_\infty$ would force the difference to have the sign of $\ell_3\sin3\theta$ between successive zeros, since $f$ vanishes at $0,\pi/3$ and their translates. This would have only six sign changes. Thus the *whole* shear and its derivatives are controlled.

The global curvature maximum now needs a different estimate. Let $H=A+C$ attain its maximum $H_*$ on the rim. There $H_\theta=0$. In the rotated frame differentiate $(H-C_\gamma)C_\gamma-B_\gamma^2=K$ in $\theta$:
$$
 (A_\gamma-C_\gamma)(C_\gamma)_\theta=2B_\gamma(B_\gamma)_\theta .
$$
If $H_*^2<8(K+\|B_\gamma\|_\infty^2)$ the trace is already bounded. Otherwise $|A_\gamma-C_\gamma|\ge H_*/\sqrt2$ at the maximum. The last term in the rotated maximum identity is therefore bounded in absolute value by
$$
 |(A_\gamma-C_\gamma)(B_\gamma)_\theta+2B_\gamma(C_\gamma)_\theta|
 \le 2H_*\|(B_\gamma)_\theta\|_\infty .
$$
Using the same positive effective boundary coefficient gives
$$
 \frac{a'(R)+\gamma'}{a(R)}(H_*^2-4K)
 \le (K_r)_+ + \frac{2H_*}{a(R)}\|(B_\gamma)_\theta\|_\infty .
$$
This bounds $H_*$ at the rim. The ordinary interior estimate and $\det S=K>0$ give uniform ellipticity. In the boundary regularity argument the prescribed component is now directly the imaginary part of the rotated coefficient: subtract its controlled boundary extension and use real reflection after a fixed quarter-turn of the target variable if needed. The R371 elliptic and compactness proof goes through, giving the claimed complete nonlinear disks.

For these particular receivers the unresolved rows are the full even $C_S$, the full even $C_{\gamma,N}$ and one northern mixed value at $\theta=\pi/6$: the northern mixed difference is a multiple of $\sin3\theta$. This statement applies to the shear-prescribing receivers themselves. The earlier directional-curvature receivers generally develop to different disks for as-yet-unmatched body data.

### The actual regular branches at smaller polar cuts

Each of the positive receivers constructed in this section agrees on a sufficiently small true pole neighborhood with the regular curvature graph of R478 for its own cut data. This holds for large rim measurements as well. The smaller cut can depend on the receiver.

Indeed the developed smooth positive tensor at the pole commutes with the tangent rotation through $2\pi/3$. It is therefore $\sqrt{K(0)}\,I$, the same umbilic as the reference tensor. In smooth Cartesian polar coordinates its difference from the rotational reference is $O(w_{\rm met})$ with the same bound after any fixed number of angular differentiations: the differential operator is the generator of Cartesian rotations, and the bounded rotating polar frame multiplying this vanishing difference has bounded angular derivatives. The normalized polar factors $a=(Q-\rho)/\rho$, $b=P/\rho$ thus have this same estimate, since $\rho/w_{\rm met}$ tends to the positive constant $\sqrt{K(0)}$. Use two angular derivatives for summable coefficient decay $O(w_{\rm met}/(1+j^2))$. On a cut with radius $w_c$ sufficiently small, the outward polar clock normalized to be zero there has $u>.9997$, so $w_{\rm met}(\tau)\le w_c e^{.9997\tau}$ for $\tau\le0$. Summing the coefficient estimates after multiplication by $e^{-\tau/2}$ places the actual histories $(a_0,p,m)$ of R478 in its unweighted contraction ball, with norm $O(w_c)$. The original southern spherical and northern quartic clock inequalities of that result still hold at these smaller cuts. Its half-line uniqueness identifies these very tensors, including their mixed row and mean, with the genuine polar branch; the actual pole neighborhoods are embedded by its disk argument. This is a local identification on each large-data disk. Its radius does not certify the original small-cut numerical budgets.

## II. Shooting from one regular pole through the whole meridian

**Proved.** On the R607 fixed metric every sufficiently small curvature input on one R478 polar cut, measured in one sufficiently wide angular Wiener norm, gives an actual nonlinear isometric disk extending over the whole material meridian to the *other* original polar cut. The input is an entire variable threefold even function and the solution includes all its generated orders. Its reference is the surface of revolution. Closing with the opposite R478 disk is equivalent to vanishing of **one odd function**. Quantitative smallness of the R607 nonrotational input in this shooting neighborhood is not asserted.

There is also a matching estimate at either genuine polar cut, independent of the shooting construction. Write $Q,P$ for the angular and mixed coefficients of the angular frame system, in the outward polar convention, and $\rho=\sqrt{1-u^2}>0$ at that particular cut. For any two genuinely closed frames with threefold-periodic coefficients and
$$
 \max(\|Q-\rho\|_\infty,\|P\|_\infty)\le .02\rho
$$
on both inputs,
$$
 |\Delta\langle Q\rangle|\le .115\,\sup_\theta
       \sqrt{|\Delta Q^\circ|^2+|\Delta P|^2}.
$$
Thus for these actual frames the common oscillatory angular row and the common mixed row imply the common mean exactly.

### Whole-meridian propagation

Take material conformal time from the emitting polar cut to the opposite cut, reversing signs at the ends to use the outward polar convention when evaluating a disk. Let $u=w'/w$, $k=-u'$, $q_0=\sqrt{1-u^2}$, $c=k/q_0^2$. The two small cut slopes have modulus below one, the two roots have $0\le u<.391$ in the south-to-north convention, and $u$ is monotone on each of the three pieces. Thus $q_*=\min q_0>0$ on the *compact cut-to-cut* interval $[0,T]$. Its sign-changing $k$ and $c$ are bounded; nothing below divides by their values at a turning time. The reference angular coefficients are $Q_0=q_0,\ P_0=0,\ S_0=k/q_0$. Write $Q=q_0+q$, $P=p$, $S=(k+p^2)/Q$, and
$$
 H=S-S_0=-c q+(p^2+cq^2)/(q_0+q).
$$
In the moving material frame the complete Codazzi equations are
$$
 q'=p_\theta+uH,\qquad p'=H_\theta-up.
$$
They follow directly from $Q'=P_\theta+uS,\ P'=S_\theta-uP$ and $q_0'=uk/q_0$. These are the unscaled equations behind the [R478 polar chart](R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md).

For completeness let $|f|_r=\sum_n e^{r|n|}|f_n|$ with the complex exponential coefficients; for even cosine and odd sine series with real or complex amplitudes this agrees with the corresponding absolute coefficient sum. Let $E=|q|_r+|p|_r$, $D=|\partial_\theta q|_r+|\partial_\theta p|_r$, $C=\sup|c|$, $U=\sup|u|$, $L=4(1+C)$. While $E\le q_*/4$, the reciprocal of $q_0+q$ costs at most $4/(3q_*)$. The power-series product estimates above yield $|H|_r\le LE$ and $|H_\theta|_r\le LD$. Indeed differentiating the quotient costs at most $(2/3)(1+C)D+(1+C)D/9$ in addition to $CD$. For $r(t)=r_0-(L+2)t$, Fourier projection onto $|n|\le m$ in the two right sides gives
$$
 E'\le (r'+1+L)D+U(1+L)E .
$$
This is an upper Dini inequality at zero coefficients. Take, for example, $r_0=(L+2)T+2$, $E(0)<q_*e^{-U(1+L)T}/8$. Then $E(t)<q_*/8$ and the remaining width is at least 2. The polar chart uses $e^{\mu j}$ for frequency $3j$. It works at $\mu=3r_0$ with the same contraction constant, has zero perturbation at zero input, and its cutoff values $q,p$ tend to zero in that norm with the input. Thus an open ball of genuine polar data obeys the displayed launch inequality.

The projected solutions are uniformly bounded in the shrinking norms; their time derivatives are uniformly bounded on every strictly smaller strip by the equations. Fourier tail control and compactness give a solution on the full interval with the same bound. Uniqueness and dependence follow directly on strips smaller by a fixed margin: differentiate the difference of the two quotients in $H$; the derivative on the unknown difference has the same $L$ bound, and the other terms are bounded by a constant times the difference norm using angular Cauchy on the spare margin for the known solutions. The same decreasing radius absorbs the derivative and Gronwall bounds the difference. Uniform convergence in smaller positive strip norms supplies angular derivatives, and the radial equations supply the required radial regularity. The same estimates allow arbitrarily smaller data to bring all the coefficients uniformly close to the rotational reference.

The Gauss equation holds by the formula for $S$. Integrate the real orthogonal Gauss--Weingarten frame equations and position starting with the exact frame and position of the emitting cap. Flatness propagates the angular equations along the meridian. The initial angular period is closed, so radial uniqueness gives a single-valued frame and position everywhere. At the polar cut, all three second-form entries agree with the regular cap. The derivatives through order two consequently match. This gives an isometric $C^2$ disk including its pole and the far small rim. After decreasing the ball it is embedded: on the compact annulus the frame and position approach their rotational reference by their ODEs, and the R478 pole construction gives the same $C^1$ convergence on the true cap. The reference is embedded, since its meridian height is strictly monotone off the pole by $q_0>0$; use $C^1$ openness of embeddings of a compact disk with boundary.

### One real mean from the exact sector holonomy

At one small cut let $b=2\pi/3$. The triple $(u,P,Q)$ gives the real skew angular frame generator $\Omega$ in the convention $U_\theta=uV+PN,\ V_\theta=-uU+QN$. Let $M$ be its propagator over one sector and $J=\operatorname{tr}M$. A full closed frame gives $M^3=I$ by sector periodicity. Under the indicated $.02\rho$ hypothesis $M$ is uniformly close to the constant-generator rotational sector $M_0$: orthogonality and Duhamel give $\|M-M_0\|_{\rm op}\le b\sqrt2(.02)\rho$. The reference has rotation angle $b$ and trace zero. Hence $M\ne I$, so $J=0$ exactly.

At $P=0,\ Q=\rho$, a variation contributes
$$
 DJ_0[\dot Q,\dot P]=-2\sin b\,b\rho\langle\dot Q\rangle.
$$
Indeed the axial vector of $\Omega_0$ is $(\rho,0,u)$ of length one and the changing components are $(\dot Q,-\dot P,0)$. Cyclicity of trace puts the same $\exp(b\Omega_0)$ at every insertion in the Duhamel integral. Throughout the convex tube the derivative differs from this reference functional by at most
$$
 3b^2\sqrt2(.02)\rho\,\sup_\theta\sqrt{|\dot Q|^2+|\dot P|^2}
 <.373\rho\,\sup_\theta\sqrt{|\dot Q|^2+|\dot P|^2}.
$$
To check the bound, compare the two factors on either side of each skew insertion separately. Their operator differences cost their respective time lengths times $\sqrt2(.02)\rho$, and all other real propagators have norm one. Bound the trace by three times operator norm and integrate over length $b$. In particular $\partial_{\langle Q\rangle}J<-3.25\rho$ throughout the tube. Integrate on the straight segment joining two closed inputs; only the endpoints need have $J=0$. Since $2b\sin b>3.627$, moving the $.373\rho|\Delta\langle Q\rangle|$ term to the left proves the stated .115 estimate. This argument needs genuine periodic frame monodromy: periodic scalar coefficients alone do not impose it.

At the far cut of the shooting construction return to its outward polar clock (the mixed entry changes sign upon radial reversal), and launch the opposite R478 cap with $A=Q^\circ/\rho$. The terminal analytic estimates ensure the true $A$ belongs to the chart in a fixed smaller Wiener norm after a further reduction of the emitting ball. Both tensors satisfy the $.02\rho$ bounds, both have true closed frames, and their oscillatory $Q$ is identical. Thus
$$
 \mathcal D(A_{\rm emit})=
 P_{\rm shot}-P_{\rm regular\,cap}(Q^\circ_{\rm shot}/\rho)
$$
is an actual untruncated odd-function residual. Its zero implies equality of $P$ and the full $Q$, including its mean. Gauss then gives the full $S$ match, and rigid alignment of one position and frame identifies the whole interface and gives a closed $C^2$ immersion. For small inputs this is embedded by closeness to the closed reference. Conversely a continuation using this regular cap in the stated chart forces this residual to vanish by its uniqueness. The zero input is the rotational solution. Establishing a nonrotational zero with the required grips, phase, geometry and motion is a further problem. [Local nonlinear curvature and output chart](R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md) · [Original metric and two roots](R487-an-exact-smooth-threefold-metric-with-exactly-two-simple-turning-circles.md) · [Original R607 clock bounds](../notes/2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md)
