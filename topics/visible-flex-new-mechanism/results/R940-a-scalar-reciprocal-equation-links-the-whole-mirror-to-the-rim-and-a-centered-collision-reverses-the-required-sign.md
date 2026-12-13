# A scalar reciprocal equation links the whole mirror to the rim and a centered collision reverses the required sign

**Proved.** Even the [all-order mirror construction](R940-the-common-jacobi-strips-fit-on-a-moving-thick-sphere-and-the-metric-agrees-to-all-orders-on-every-mirror.md) has a further restriction on filling the positive sectors. For its original rim there is **no supported positive radial completion with the two planar mirror types and the specified pole**, regardless of the chosen interior Jacobi profile. The failure persists after arbitrarily many of the earlier separated winding corrections at sufficiently small widths. The obstruction uses only the rim, not a fit to candidate interior controls.

A new collision centered on the strong axis changes the required rim sign on the actual closed motion. The strong terminal transverse curvature drops from about $3.13$ to about $.347$, and the two rim degrees change from $7,10$ to $9,12$. It retains the prior full tube, material and unmarked bounds, the nine mirror equations and the simultaneous six-coordinate hull comparisons. But the reciprocal equation also gives a quantitative test at the **other** mirror. This detects an interior part of the earlier profile that must be changed even with this sign reversal.

## A scalar equation using only two surface derivatives

Let $X$ be a $C^2$ immersed positive disk, $S=dN>0$, with a $C^1$ infinitesimal bending $B$ and continuous infinitesimal rotation $\omega$, $dB=\omega\times dX$. Fix $O$ and write
$$
 V=X-O,\quad h=N\cdot V,\quad t=B-\omega\times V .
$$
In a positively oriented orthonormal frame suppose $h>0$ and $z=-V_3>0$ on an open patch. The coordinates and functions
$$
 q=V_H/z,\qquad Z=1/z,\qquad R=N/h,\qquad f=(V\cdot B)/z
$$
use the first two components for the subscript $H$. Then
$$
 \nabla Z=R_H,\qquad D^2Z=\frac{1}{zh}\mathrm{II}>0,\qquad
 \nabla f=t_H,\qquad
 \operatorname{div}\big((\operatorname{cof}D^2Z)\nabla f\big)=0 .        \tag{1}
$$
All derivatives in (1) are in $q$ and the equation is weak. In particular both $f$ and $f$ minus any affine function satisfy the maximum and minimum principles in this chart.

Here is a proof at that regularity. The coordinate differential is invertible since the radial direction $V$ is transverse. One has $R\cdot V=1$, $R\cdot dX=0$, hence $V\cdot dR=0$ and $Z=R\cdot(q,-1)$. Differentiation gives the first identity. A second derivative uses
$$
 dR_i\cdot d(q,-1)_j=Z\,dR_i\cdot dX_j
 = (Z/h)\, dN_i\cdot dX_j,
$$
where the subscripts on the differentials denote coordinate directions. Also $d(V\cdot B)=t\cdot dX$ and $V\cdot B=V\cdot t$, giving $\nabla f=t_H$ without differentiating $\omega$.

For the last identity it suffices to prove that the continuous one-form
$$
 t_1\,dR_2-t_2\,dR_1=(B\times dR)_3+z\,\omega\cdot dR
$$
is closed. In distributions $d\omega\cdot N=0$. Indeed $d(dB)=0$ gives $\partial_1\omega\times X_2=\partial_2\omega\times X_1$ and dotting with each tangent gives the assertion. These order-one distributions are derivatives of continuous functions and can be tested against compactly supported $C^1$ functions, which justifies the multipliers. Thus $\omega\cdot dR=d(\omega\cdot R)$. The exterior derivative of the first term is
$$
 \big(dB\times dR\big)_3
 =-dz\wedge(\omega\cdot dR)-\omega_3\sum_i dX_i\wedge dR_i
 =-dz\wedge(\omega\cdot dR).
$$
Here the sum over components vanishes by symmetry of the second form. The derivative of the second term cancels this exactly. The exterior product rules for $C^1$ functions used here follow also by smooth local approximation. Expanding the one-form using $R_H=\nabla Z$ proves (1).

For a continuous function on a sector covered by such charts the weak minimum principle follows by testing against a negative part supported away from the sector boundary, using a slightly lower constant than the boundary minimum. The coefficient is continuous positive definite on compact subsets. The $q$ map need only be locally invertible, since these are restrictions of the same coordinate functions and the weak test can be partitioned among the charts. One can use the same argument with only a lower limit at exceptional boundary points.

## Two inequalities for each mirror, for each eligible axial point

Use the quarter $X_1>0,X_2<0$ between the weak and strong rays in the radial problem, with $B=X_\theta$ the period-$2\pi$ angular field, increasing from the weak to the strong ray. For a supported disk take $O=P$ its north pole, $e_3=N(P)$. Off the pole $h,z$ are strictly positive by strict support. At the pole $f\to0$. Indeed $z$ has a positive quadratic part and the linearization of $B$ in the tangent plane is skew, giving $(X-P)\cdot B=o(|X-P|^2)$. The following bounds use $g_i=t\cdot e_\theta$ on the strong ($i=1$) and weak ($i=2$) mirrors, with $e_\theta=e_3\times e_\rho$ as in the [planar formula](R940-a-planar-meridian-forces-pole-degrees-at-least-seven-and-six-and-the-same-waist-can-reach-seven-and-ten.md). On both mirrors $V\cdot B=0$.

For nonnegative $a,b$, the two rim conditions and their consequences are
$$
 \begin{aligned}
 V\cdot B &\ge -a X_1  &&\Longrightarrow& g_2&\ge -a,\\
 V\cdot B &\ge b X_2   &&\Longrightarrow& g_1&\le b .
 \end{aligned}                                                     \tag{2}
$$
Reversing all inequalities with the corresponding barriers of opposite sign gives $g_2\le a$ from $V\cdot B\le a X_1$ and $g_1\ge-b$ from $V\cdot B\le-bX_2$. For instance $f-bq_2$ is nonnegative on the boundary including both rays. Therefore it is nonnegative in the sector, and its angular derivative at the strong ray is nonpositive. That derivative is $(g_1-b)|B|/z$. At the weak ray one takes the derivative into the sector. This proves (2).

In fact (2) also holds at any $O$ on the axis with $h>0$ in the open quarter. Use the rotated chart of (1) with denominator $(X_1-X_2)/\sqrt2$. It is positive in the sector, and both barriers divided by the denominator are affine in the new coordinates. The quotient of $V\cdot B$ by this denominator still tends to zero at the pole by the linearization of $B$ (the denominator dominates a constant times the tangent distance). Along the relevant ray the differentiations of the unnormalized expressions are unchanged. If $H=P_3$ and the height of $O$ is $H_0$, the scalar to be tested on that mirror is now
$$
 g_i(O)=g_i(P)+(H-H_0)\omega_\rho .
$$

## The old quarter fails for every profile

At $O=P$, if $(X-P)\cdot E\ge0$ on the rim with $E=B/|B|$, we must have $g_1\le0$ on the entire strong ray by (2). But the endpoint values in the [planar calculation](R940-a-planar-meridian-forces-pole-degrees-at-least-seven-and-six-and-the-same-waist-can-reach-seven-and-ten.md) give
$$
 (\eta-x)\sin\beta+(\cos\beta-\eta')z<-.13.
$$
That calculation gives $g_1>0$ somewhere,. More explicitly the second derivative of $\eta/x$ in $z/x$ has the sign of $g_1$, so nonpositivity forces its terminal tangent to intercept at height at least one. The displayed inequality says the opposite.

For the actual rim sign put $A=(X-P)\cdot E$. Its derivative along the rim in increasing arclength is
$$
 A'=1-(J'/J)(X-P)\cdot D-k(X-P)\cdot N ,
$$
where $J'$ is taken toward the pole. The [sign verifier](../scripts/r940_verify_the_sign_of_the_pole_distance_derivative_on_the_full_quarter_waist.js) uses the same between-node intervals as the constant negative waist proof, $H=1.3162$ and $.2783<J'/J<.2784$. On the old mesh columns 200 through 7799 it gives $A>.03349$. On the initial columns $A'>.5279$, and from column 7800 to the end $A'<-3.266$. These were obtained with the same V8 verification and no arguments. Both endpoint values of $A$ are zero by symmetry. This proves the sign on the unchanged waist. For each fixed set of the earlier pulses including those of the six-coordinate construction, the altered visits all have positive limiting distance from both endpoints. On small fixed end neighborhoods $A'$ converges uniformly, by the derivative argument of the all-order mirror proof. Off those neighborhoods $A$ converges uniformly. The sign therefore holds on the true positive rim after the changes, for sufficiently small parameters. This proves the stated obstruction. It applies even if the rest of the proposed interior is altered, provided the radial, support and mirror hypotheses and these boundary data are retained.

## A self-reflected collision gives the opposite sign and degrees nine and twelve

Use the same two earlier separated collisions. Add one more input decrease of height $1.85$ near $c=Q-y_*$ in the strong rotation region of the sine wave model, together with its mandatory reflection at $Q=2.6$. Here $y_*$ is the strong level coordinate near $.34543$. At the strong axis the two characteristics then see the same change.

For details take a smooth nonnegative function $p$ of the rescaled argument $(x-c)/\epsilon$, rising on $[-2,-1]$, equal to $1.85$ on $[-1,10]$ and falling to zero on $[10,12]$. Subtract it from the initial angle, with reflection. Choose $c$ near the indicated value so that
$$
 W_{\rm level}(Q,Q-c)=\sinh(.93\cdot.332),
$$
where $W_{\rm level}$ denotes the intrinsic height function in the [collision proof](R940-two-characteristics-change-the-pole-degrees-of-the-same-thick-four-mirror-waist-to-three-and-six.md). The two endpoint signs persist on a small parameter interval by uniform convergence of that function. Solve jointly with the old two collision equations using the same box argument and keep the exact turn by the small adjustment of the initial plateau. The new main visit is at the axis and the other visit by $\zeta$ is near $x=Q-2y_*$. These are separated from all old rim visits. Use the later flat transfer and additional narrow changes at a much smaller width as before.

Up to the level, these new inputs can only occur in the old strong domain, by the earlier $x+y>2.12$ localization. There the changed angle exceeds $2.59116-.93^2(.352)^2/2-1.85>.68$ and the tilt change is at most $.4625$ up to vanishing errors. The uniform regularity bounds persist. On the level write $a_*$ for the strong angle near $1.28199$. At the new visits
$$
 \phi=a_*-p_1/2,\qquad \chi=a_*-p_2/2
$$
in the limit, where $p_1,p_2$ are the changes from $\xi,\zeta$ respectively. We have $.34<d\zeta/d\xi<3$ by the sine ratio. On the main visit with $x<Q$ the reflected $\zeta$ change is thus complete before the $\xi$ change begins. The path in the input rectangle is
$$
 (0,0)\longrightarrow(0,1.85)\longrightarrow(1.85,1.85).
$$
In particular the limiting $m$ is nonpositive on that half. At the other visit the single $\zeta$ change is retraced.

In the limiting control formulas write $p_s=1/k$, $q_s=m/k$. Throughout the rectangle
$$
 k>.3466,\quad |q_s|<1.21,\quad |m|<.75,\quad
 p_s>.319+1.075|q_s|.
$$
Indeed $p_s=(\cot\phi+\cot\chi)/1.86$, $q_s=(\cot\phi-\cot\chi)/2$, and $m=.93(\cot\phi-\cot\chi)/(\cot\phi+\cot\chi)$. Here one can use $1.28193<a_*<1.28204$ from the level estimates of the [Jacobi profile proof](R940-a-single-positive-jacobi-profile-pays-both-planar-mirrors-the-codazzi-moment-and-the-six-coordinate-hull.md). Thus for any pair of limiting shapes from the visit in the same frame
$$
 N_1'\cdot Y_2'
 =k_1\left(1-.292\frac{1+q_{s,1}q_{s,2}}{p_{s,2}}\right)>.029 .
$$
This verifies rim support by the old triangular argument, the strict shape bound through the short flat passage and room for the $.001$ continuation. The eight designated sites of the profile proof are unchanged in the limit.

At the strong endpoint $m=0$ and now
$$
 .3466< k=.93\tan(a_*-.925)<.3471 .
$$
In the notation of the profile proof this gives $.389<\omega_z<.390$, $.764<g_1(P)<.766$ at the limit. In particular $A'=g_1(P)/\eta>0$ there. Since $A=0$ on the strong ray the real rim has $A<0$ just before it. The strip pressure test persists. In the interval verifier for the previous profile replace just the final strong rim interval $[3.13005,3.13013]$ by $[.3466,.3471]$. The least nominal inward plane distance is still greater than $.00425$. Connecting to the final collar is allowed by the same affine interpolation in $k$.

To check winding, use $G=(t^P_1,t^P_2)$ and $F=(\omega_z-1,t^P_3)$. At the main visit the limiting frame is the axis frame, so
$$
 G_x=-(H-X_z)\eta m,\qquad F_y=-X_x\eta m .
$$
The old endpoint is vertically downward for $G$, horizontally positive for $F$. The new directions are vertically upward and horizontally negative. On the open intervening path $m<0$, so both argument increments are $+\pi$. At the other visit the old strong model has horizontal radial direction $e=(\cos\delta,-\sin\delta)$ with $0<\delta<\pi/2$, and $m\le0$. For $b_x-b_*>0$ the same formula as in the flat transport proof gives
$$
 G\cdot e=-\eta m(H-X_z)+\omega_z(b_x-b_*)\sin\delta>0 .
$$
Writing $X_H=(b_x-b_*,0)+\rho e$ and $D_z=\cos\gamma$ there gives
$$
 F_y=-L_0(b_x-b_*)\sin\delta-\eta m\big(\rho+(b_x-b_*)\cos\delta\big),\quad
 L_0=\eta k\sin\gamma+\eta'\cos\gamma\le0.
$$
In this formula $\eta'$ is outward from the pole. The last inequality follows since $L_0=0$ at the old rotation value and $k$ only decreases. Thus $F_y>0$ whenever the other visit is changed, and the unaltered endpoint has $F_x>0$. No zero is met. Symmetry and stability under small changes therefore give global rim degrees $9,12$.

## Support at the changed intersection

The old proof for the crossing of two center curves needs a modification at this axis because angular derivatives can now become large there. We give details for the strong ray on the quarter under discussion. Other copies are reflected.

First keep the last strong meridional control piece constant right up to the prescribed position and angle, before inserting a smooth terminal interpolation. These equations still have solutions in the same box because all nine targets converge to the previous values. At the endpoint write $Y_0,N_0,D_0$ for center, normal and unit direction toward the pole. Write $u>0$ for arclength backward along the rim, with rim values $Y_b,N_b$ there. The strict comparisons away from the endpoint persist as before. For possible coalescing points, take a sequence with all the small parameters tending to their limits and $u\to0$. On the intervening rim interval $m\le o(1)$, $|m|\le .75+o(1)$. The frames are uniformly close to the terminal frame. In both directions the rim support gains exceed $.014 u^2$ by the pair bound $.029$ above. Moreover
$$
 N_b\cdot D_0\le .76u,\qquad
 (Y_b-Y_0)\cdot D_0\le o(u).
$$
Indeed in the forward rim orientation $N'=kE+mD$, $Y'=(1-rk)E-rmD$, while $E_0\cdot D_0=0$. The second estimate uses precisely the order of the two input changes.

A center on the final plane arc has normal $N_m=N_0\cos\theta+D_0\sin\theta$ and
$$
 Y_m-Y_0=R\big((\cos\theta-1)N_0+\sin\theta\,D_0\big),\qquad
 .034<R=1/n_1-.292<.036
$$
by the last interval of the validated box. Thus $N_m\cdot(Y_m-Y_b)$ is at least
$$
 .034(1-\cos\theta)+.014u^2\cos\theta-o(u)\sin\theta,
$$
strictly positive near the intersection for distinct points. In the other direction,
$$
 N_b\cdot(Y_m-Y_0)\le .036\left(\sqrt{c^2+(.76u)^2}-c\right)<.011u^2,
 \qquad c=N_b\cdot N_0>.99 .
$$
This is smaller than the rim support gain. At $u=0$ use strict plane support. These inequalities prove the required support for all sufficiently small parameters, uniformly for every solution of the endpoint equations in the box.

Now fix the true narrow changes and collar data. The terminal smoothing and exact end germ can be taken arbitrarily short. For these fixed rim data the projections of the rim center and normal onto the mirror plane differ from their endpoint values by $O(u^2)$ by smooth reflection. Thus the local argument in the all-order mirror proof applies to this final smoothing with constants allowed to depend on the chosen rim. Away from intersections use compactness and the just-proved inequalities for the limiting constant terminal piece. All subsequent steps, including the seven-variable variation keeping $K,J$ fixed, support assembly, reach and diameter checks, area and total mean curvature restoration and material shift apply as there. The new closed motion therefore has the opposite rim sign genuinely present, with the same previously attained metric jets and open strips.

## What still has to change

The quantitative version (2) is stricter than having the two signs somewhere. For this centered change, with widths tending to zero, define on the quarter rim
$$
 a_*^{\rm rim}=\sup_{X_1>0}\frac{\max(0,-(X-P)\cdot B)}{X_1}.
$$
It tends to zero. The derivative is still positive for $A$ in a fixed neighborhood of the weak end, and $A$ converges uniformly to a strictly positive function on compact subintervals away from the ends. Where it may become negative near the strong axis the denominator stays bounded below and the limiting value of $A$ is zero.

By contrast the nineteenth constant interval of the previously selected weak meridian has $g_2(P)<-.62$ just after its start. To reproduce, in the same interval calculation use the state after 18 steps and the following weak transverse curvature in the formula named **pressure**. Its third coordinate is between $-.628$ and $-.626$, and the box variation is below $.00041$. Hence a short interior subinterval still fails (2) after the sufficiently small smoothings and variations. In particular the narrow centered change supplies the missing sign and a large positive strong terminal value, but cannot by itself repair that weak arc. One must change the weak profile or obtain appreciable negative pole-distance derivative on the rim in the ratio just displayed, or leave these hypotheses.
