# A single free meridian speed selects the metric and the full position from registered Gauss directions

**Construction for choosing a new carrier.** Fix an upper annulus with angular material label $u$ of period $2\pi$ and radial design parameter $x$. Set its meridian speed to an unknown positive function $\lambda(x)$; $ds=\lambda\,dx$. Prescribe $t(x)$, intended as $-P_s$, with the two actual hard collars expressed in this parameter. Use a registered sphere direction $N(x,u)$ and tangent frame $e,T=N\times e$ on the annulus satisfying
$$
 N\cdot(N_u\times N_x)=t_x .
$$
For example these data follow from the [two transported angular functions](R938-two-transported-angular-functions-carry-a-registered-gauss-rim-through-every-curvature-turn.md), the increasing longitude chart and the chosen end phase. In that chart the tangential connection is $d\phi=t\,du-Z\,d\Theta$. Require the full left and right frames to agree with the true hard data. Assume the two vertical material symmetries giving $\langle e\rangle=0$ and a vertical $\langle T\rangle$ at every ring. Angular means are in the material label. Without the latter symmetry the displacement condition below is a vector equation. All formulas for smooth data also apply with the clamped regularity specified in the [angular-primitive construction](R938-registered-sphere-rotations-close-every-latitude-period-and-adjust-the-mean-polar-height.md).

Unlike an independently prescribed metric for each pose or mesh, each successful choice of $\lambda$ defines **one entire metric**. The purpose of this step is to search for a carrier; refinement of a material family must subsequently use one frozen choice. In particular it is legitimate to retain an archived normal field as a new candidate while replacing its metric. The actual hard pieces and their material labels must be the same on the collars.

## Two linear moments select the circumference and receiving height

For the left radius $P_L$, let
$$
 P(x)=P_L-\int_{x_L}^x t(z)\lambda(z)\,dz,\qquad
 g=P^2du^2+\lambda^2dx^2,\qquad K={t_x\over P\lambda}.             \tag{1}
$$
Require $P>0$. On both prescribed open collars keep the prescribed $t,\lambda$. The end-radius constraint is $\int t\lambda=P_L-P_R$, so both the physical warp and its derivatives agree there. The sphere area equation corresponds to $K\,dA_g=t_x\,du\,dx$. The connection on the ordered orthonormal material frame is $t\,du$, independently of $\lambda$. Thus $N,e,T$ and both angular registrations stay fixed under this change.

Put $J=\mathcal I_u e$, the zero-mean angular primitive. The entire position is
$$
 X=\langle X_L\rangle+\int_{x_L}^x\lambda(z)\langle T(z,\cdot)\rangle\,dz+P(x)J(x,u).       \tag{2}
$$
It agrees as a position on the full actual left collar. It agrees on the right collar, including all six jets, if its angular mean reaches the registered receiver. For the vertical receiver translation this means $H=H_{\rm off}+\int\lambda \langle T_z\rangle\,dx$; $H_{\rm off}$ is the difference of the true left mean and the receiver's mean relative to its pole. Both (1) and (2) are affine in the same positive $\lambda$. A required meridian length $L$ gives a third linear moment $\int\lambda=L$. If only edge jets have been supplied, agreement through second order requires the complete edge tests on the curl and its first radial derivative from the cited angular-primitive construction; equality of the means alone gives no second-jet conclusion.

For one fixed length there is an immediate test prior to a spatial solve. Remove the fixed endpoint contributions and any continuous compulsory lower speed $\lambda_0$ on the rest. Let $M$ be the still-unassigned total length and $m$ the still-unassigned pair of radius and height integrals. If $M=0$ both residual moments must vanish. For $M>0$ one needs
$$
 {m\over M}\in\overline{\operatorname{conv}}\{(t(x),\langle T_z\rangle(x)):\ x
       \text{ lies in the free speed region}\}.                       \tag{3}
$$
A strict interior point in a triangle of three free values is sufficient for the three moments themselves. Choose three nonnegative unit-integral smooth bumps on small neighborhoods of those stations. Their two-component moment vectors tend to the three chosen values; strict barycentric weights persist and give the exact required positive masses. More generally every point in the relative interior of the convex hull can be represented and corrected using finitely many such bumps spanning its affine hull, with redundant points if necessary. Preserve a strictly positive, correctly joined background speed before this correction. Bounds restricting the speed from above, other curvature or tube inequalities, and different possible templates still have to be imposed on the same result.

## Exact all-direction normal derivatives in three convex cones

At a station with fixed world $N_u,N_x$ put $a=|N_u|$, $b=|N_x|$, $k=|N_u\cdot N_x|$. For any curvature budget $B>0$ the condition $\|dN\|_{g\to\rm round}\le B$ is equivalent to the existence of two nonnegative scalars $w,z$ such that
$$
 \|(a,w)\|_2\le BP,\qquad
 \|(b,z)\|_2\le B\lambda,\qquad wz\ge k .                            \tag{4}
$$
The last inequality is a rotated second-order cone since $k$ is fixed. Indeed (4) says that the two diagonal surpluses $B^2P^2-a^2$ and $B^2\lambda^2-b^2$ are nonnegative and their product is at least $k^2$. This is precisely the determinant condition on the full two-by-two squared differential. The same statement includes rank-one and saturated cases. Equivalently, for $BP>a$ the minimum possible meridian speed at this station is
$$
 \lambda_{\min}(x,u;P)={1\over B}\sqrt{b^2+{k^2\over B^2P^2-a^2}} .
$$
A physical angular derivative already exceeding $BP$ cannot be repaired by slowing that station alone; a slower upstream interval may still change $P$ in (1). Maximum over all angles gives a usable speed floor for (3) after an angular and radial enclosure. Condition (4) itself does not require a prior choice of such a floor. It also gives the pointwise intrinsic bound $|t_x|\le B^2P\lambda$ by the sphere area identity.

One can enforce the existing signed Codazzi mean conditions at the same stage. In the positive $dN$ convention let $J_m=P\langle\ell\rangle$, where $\ell$ is the circumferential second form of a sought exact isometry. The mean equation in this parameter gives $|J_m'|\le B|t|\lambda$ and $|J_m|\le BP$. On each connected positive-curvature interval choose its required common sign $\sigma$. There one needs $\sigma J_m\ge0$ and
$$
 \lambda\,\sigma J_m\ \ge\ t_x/B.                                    \tag{5}
$$
Together with the two true hard-end intervals for $J_m$ these are convex constraints on $\lambda,J_m$ for each sign choice. In particular $\mathrm{TV}\,P=\int|t|\lambda$ exactly. The simpler one-sided mean budget is $\lambda(C_i+B\int_{i}^{x}|t|\lambda)\ge t_x/B$ on $t_x>0$, integrating over the unoriented intervening interval and using an upper bound $C_i$ on $|J_m(i)|$. These tests enforce necessary conditions for an exact shape. The spatial output (2) still needs its actual geometry checked.

## The spatial curl and the whole carrier in the same variables

Write $A=N_u\cdot T$, $C=N_x\cdot e$. Parallelism gives the exact vector identity
$$
 F=(Pe)_x-(\lambda T)_u=(\lambda A-PC)N .
$$
All factors except the two linear radial unknowns are known functions in the original material labels. Consequently
$$
 X_u=Pe,\qquad X_x=\lambda T+\mathcal I F,\qquad
 {X_x\over\lambda}=T+\mathcal I(AN)-{P\over\lambda}\mathcal I(CN). \tag{6}
$$
Thus $\|\mathcal I F\|\le\delta\lambda$ is a convex sufficient metric constraint giving relative Gram error at most $2\delta+\delta^2$, with angular Gram exactly $P^2$. The plane and radial components of (6) give the actual two-by-two Gram if this bound is conservative. At any fixed latitude the possible normalized radial columns lie on a known line of vector fields, parameterized by the single real ratio $P/\lambda$. A complete optimization cannot correct directions transverse to that line simply by altering the meridian clock.

For a chosen smooth speed basis the world positions, all their Cartesian derivatives through order two, and both true translated hard pieces in (2) are affine in its coefficients. Therefore the [full two-ordered-point inner cone and angular-primitive diameter constraints](R938-one-centered-primitive-of-the-latitude-tangent-builds-the-whole-two-ended-spindle-bridge.md) can be imposed on exactly this same variable together with (1), (3)–(6). In particular for an embedded reference and $D_0=X_0(q)-X_0(p)\ne0$, fix $\xi=(DX_0(p))^\dagger D_0$ and test $2r\|D-DX(p)\xi\|\le2D_0\cdot D-|D_0|^2$ on every ordered pair of distinct material points, including across hard pieces. The mean displacement of the reflected lower half and the pole positions change with the same physical parameter. No normal-ball estimate for a previous position can be transferred on the basis of (4) alone. Where regularity is only piecewise, a true complete $C^2$ position with the prescribed hard collars, or the clamped smoothing and limiting estimates cited above, is required.

The old smaller-core target contains a very short first return of $t$ near the shoulder and later repeated visits. Its physical northern shoulder has $t_L\simeq-.038$ and $t_x<0$ there; its positive core has $t_R>.775$ and $t_x>0$ at reception. These endpoint signs require at least one transition from negative to positive curvature. They do not prescribe its width or the extra reversals of that particular radius. One suitable input search is to design $t$ with one initial minimum and then increasing to the actual hard-core value, construct the full registered $N,e,T$ with the two-end propagation, and apply (1)–(6) at once. This allows positive length near a difficult turn and weight on latitudes with a lower mean $T_z$ while respecting the two genuine hard radii and the single polar height. The tests distinguish costly directions on a frozen surface from restrictions shared by all choices of speed for that angular template. Neither conclusion rules out other templates or supplies a completed thick static carrier in the absence of a successful complete position.

## A high angular normal speed can exclude all meridian speeds

There is a useful intrinsic upper limit on the apparent option of increasing $P$ in (4). Suppose the completed sphere has spatial diameter $D$ and reach at least $D/10$; allow a single relative metric error $0\le\varepsilon<1$ in both Loewner directions. The [complete two-sided tube area estimate](R935-two-concentric-material-annuli-at-finite-metric-error-and-positive-reach.md) gives $A_X\le(107\pi/75)D^2$ for its true area. The metric inequality gives $(1-\varepsilon)A_g\le A_X$. For two equal intrinsic hemispheres this implies
$$
 \int_{\rm upper} P\,ds\le {107D^2\over300(1-\varepsilon)} .        \tag{7}
$$
Only the symmetry of the reference area is required in (7).

Fix a latitude $x$ on the upper free annulus. From the left hard rim to $x$ let $m_L$ bound $(-t)_+$, and from $x$ through the right donor to its regular pole let $m_R$ bound $t_+$. Since $(P^2)_s=-2tP$, positivity of $P$ and $P=0$ at the pole give
$$
 { (P(x)^2-P_L^2)_+\over 2m_L}+{P(x)^2\over 2m_R}
    \le \int_{\rm upper} P\,ds                                      \tag{8}
$$
for positive $m_L,m_R$. If $m_L=0$, simply require $P(x)\le P_L$ and keep the second term. The right side can be reduced by the known area before the left hard rim. The equality used to derive (8) holds for every positive new speed, however large its total meridian length might be.

For the smaller-core family $P_L<.823$, $D>2$ from the retained waist chord, and $|t|<.988$ on the free annulus. The fixed positive core has $0<t\le1$ to its regular pole. Hence one can take $m_L=m_R=1$. Together (7) and (8) imply, for $P(x)\ge P_L$,
$$
 {100P(x)^2\over D^2}
 \le 100\left({107\over300(1-\varepsilon)}
               +{P_L^2\over 2D^2}\right).
$$
If $P(x)<P_L$ the simpler $P_L/D<.823/2$ suffices. Consequently for any $\varepsilon\le10^{-6}$ the true normal of such a closed position must satisfy the material angular bound
$$
 |\partial_uN_X|\le {10\sqrt{1+\varepsilon}\,P(x)\over D}<6.65 .    \tag{9}
$$
This uses only the actual principal-curvature bound implied by reach and $|\partial_u X|\le\sqrt{1+\varepsilon}\,P$; there is no passage from $C^0$ metric error to convergence of curvatures. It also applies if the numerical value of $B$ initially used in the search happened to be too restrictive. Higher spatial diameter increases the available reference area and tightens the actual curvature budget in the same inequality.

For the selected periodic $90a51da8$ angular field, one finite reconstruction measured the sphere-frame angular column about $(.7853,-9.7243)$ near its concentration. If the retained definition has this norm above $6.65$ at even one label, no replacement of $\lambda$ alone, keeping that field as the actual normal, can meet the metric and reach specifications at that tolerance. The quoted record is a numerical diagnostic. A certificate can also use two frozen normal values: at one fixed $x$ the spherical distance between $N_X(u_0)$ and $N_X(u_1)$ is at most $6.65\,|u_1-u_0|$ on the shorter material arc. For a template within spherical distance $\eta$ at each endpoint, allow $2\eta$ in this bound. A strict directed violation rules out that entire angular assignment, without differentiating the stored interpolation. The position (2) generally has a normal different from the chosen template while its curl remains nonzero; that case is not excluded by the template's angular derivative. The test identifies where changing the angular directions or the prescribed $t$ is needed before exact normal recovery could succeed.

The exact angular tangent has an additional consequence. If an isometry of any of these metrics realizes the given unit tangent $X_u/P=e$, its covariant derivative in the $x$ direction is zero: $\nabla_x(P^{-1}\partial_u)=0$. Hence $e_x$ is normal to the actual position. The registered sphere frame satisfies $e_x=-(N_x\cdot e)N$. Wherever $N_x\cdot e\ne0$, continuity gives an open neighborhood with $N_X=N$ or $N_X=-N$, after choosing orientations. A strict angular violation of (9) there rules out **every exact isometry having this angular tangent**, even if it is reconstructed with a different center curve. Also $|e_u|^2=t^2+P^2\kappa_{\rm normal}^2$ holds for any such exact isometry. This connection argument requires exact isometry. For a single finite Gram tolerance (9) still concerns the actual normal. For a centered angular primitive on a symmetric ring, both the true normal and its angular changes can instead be tested directly: for ratios $k=P/\lambda>0$, $d=c_x/\lambda$, it is the unit vector along $e\times[-tJ+kJ_x+d e_z]$ with one common $k,d$ over the entire ring. This last computation uses only the actual first two angular data and permits a finite-tolerance test when their errors are enclosed.

There is a concrete source choice which avoids the previously observed angular derivative of the trial field at the first return. On the true left shoulder $|Z_u|\le.823(3.48\cdot .065+.46)<.566$ by $N_u=P(\ell e+mT)$, and $\Theta_u\le3.48(.823)/\sqrt{1-.5832^2}<3.54$. The other longitude inequality on this circle gives $\Theta_u>.04P$ and $P>.814$, hence $j_0<30.8$. In the homogeneous two-characteristic propagation with $a=1/2$, both transported source derivatives $j_0(1\pm a Z_u)$ are therefore greater than $.2025$ and less than $39.6$. Consequently $\Theta_u<4.94$, $|Z_u|<2$, and the fixed-longitude height change is at most $39.6|t-t_L|$ along the homogeneous branch, since $Z_t=j$. Whenever $|t-t_L|\le .004$, $|Z|<.742$ and
$$
 |N_u|\le\sqrt{4.94^2+4/(1-.742^2)}<5.80 .
$$
At the true right core $|N_u|\le1.33P_R<.71$ also gives positive source derivatives for $a=1/2$. The $5.80$ left estimate measures the homogeneous wave from the hard angular traces. A collar forcing used to match $N_y$ has to include its own error allowance. This removes a specific spike in an angular template, while the tighter physical bound $10P/D$, all meridian derivatives, signed curl, exact end position and complete normal tube still require simultaneous verification.
