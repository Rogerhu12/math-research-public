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
