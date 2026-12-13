# Changing the tilted belt into a round one and back with four complete transverse circles

**Proved.** There is a continuous movie of smooth embedded tori with
$$
 D_0<2.625,\qquad \operatorname{reach}>.263,\qquad
 \delta_{\rm mat}>.89,\qquad \delta_{\rm E}>0
$$
with both displacements at the same last pose. A single time-independent metric is realized exactly on the union of

* a full open negative-curvature annulus carrying the moving material circle,
* **four complete disjoint transverse annuli** centered a quarter-period apart. Each one, including the full intersection with the first annulus, has a rigid realization carried by its own moving frame.

Their union can have just **four open disks** left to fill, cyclically related by a quarter material turn with reversal of time (up to rigid placement), and related by a half turn at each time. The assertion about reversal refers to the symmetric version before an optional final perturbation described below. No estimate of common metric error is asserted inside these disks. In particular the open sets have fixed positive widths and the result does not use a limit of vanishing widths to estimate the global error.

The idea is to avoid sliding a material crossing across the changing inclination of the old spine. Pass through a circle, where the two material registrations are identical up to a rigid motion. Throughout the trip each crossing stays at a reflection axis. Its transverse circle then actually lies in the required plane. A local adjustment before thickening makes each **neighborhood** of this circle rigid too.

## The quadrant family

Use the conventions and equations (2) of the [tilted belt](./R940-a-moving-noncharacteristic-belt-forces-both-displacements-under-any-isometric-return.md). Thus $P=\pi/2$, $\alpha=.95$, $R=.267$, and $G,T,N$ are the three orthonormal columns satisfying
$$
 G'=T,\quad T'=-G+\kappa N,\quad N'=-\kappa T,\qquad
 \kappa=(\alpha-\cos p)/\sin p .
$$
Here $p$ is the inclination. Put $U_0=\arccos\alpha$, $C_0=U_0-.015$. Use exactly the piecewise quadratic increasing switch $F$ in that proof ($w=1.25,r=.26,z=(s-P+.27+w)/w$). For $0\le t\le1$ set
$$
 d(s)=B-(B+C_0)F(s),\qquad p=U_0+t d,\qquad
 K=\kappa/t=d\,\operatorname{sinc}(td/2)\frac{\sin(U_0+td/2)}{\sin p}.
$$
The last formula also defines $K$ at zero. In this section $t$ measures distance in parameter from the round member. It is used in decreasing order on the first trip. Define
$$
 U=\cos p\,G-\sin p\,N,\qquad n=\sin p\,G+\cos p\,N,\qquad
 k=(1-\alpha\cos p)/\sin p,\qquad h=-p'.
$$
The raw spine is $Y=G+Rn$. Its speed $V$ and inclination $\gamma$ satisfy
$$
 V(\cos\gamma,\sin\gamma)=(1+Rk,-Rh).
$$

There is a smooth function $B(t)$ in $(.15,.62)$ giving $T(0)\cdot T(P)=0$. At $t=1$ this gives the shot of the tilted belt with $U_0+B(1)\in(.91872,.91878)$. At $t=0$ we obtain the unit circle. Reflect each quadrant at both endpoints just as in the earlier result. The entire family has
$$
 \operatorname{curv}Y<1.85,\quad V<1.92,\quad
 |Y(s)-Y(q)|>1.08\quad\text{if the shorter spine arc has length at least } .54\pi . \tag{1}
$$
These assertions precede smoothing and use the two one-sided values at joins. We prove them below. We may then smooth the switch by even periodic convolution with an arbitrarily short smooth kernel of compact support and nonnegative mass one. In particular **both constant plateaus remain**. Smooth dependence and the strict positive derivative for the normalized shot shown below preserve the whole branch by compactness. The curvature depends convexly on the second derivative at fixed first jet, as in the tilted belt, so the strict curvature bound persists. The strict chord estimate persists with an arbitrarily small relaxation, as follows also by compactness with the closed arc condition. Reflection gives smooth periodic data. The oriented frames can be put continuously in space by $T(0)=e_x,T(P)=-e_y$.

## Curvature estimate independent of the shot

For the whole parameter rectangle
$$
 .015\le p<.938,\quad .312< k<3.341,\quad 0\le h<1,\quad |h'|\le 3.08 .
$$
Here $k^2=\kappa^2+1-\alpha^2$, and $\kappa$ is increasing in $p$. It follows that $1.083<V<1.92$. The shape matrix with entries $k,-h,(h^2-.94)/k$ has norm below $3.7$. Indeed $(3.7-k)(k+.94/3.7)>1$ at both ends of the allowed range, hence throughout, and $3.7k>.94$.

Use
$$
 k'=-\kappa h/\sin p,\quad
 \gamma'=R(Rhk'-(1+Rk)h')/V^2,\quad
 L_Y=\frac1V\sqrt{(\gamma'-\alpha)^2+(k\cos\gamma-h\sin\gamma)^2}.
$$
For $p\ge .25$ we have $k<.55,|\kappa|<.45$. Thus
$$
 |\gamma'-\alpha|\le .95+.267(3.08)/1.083+
 \frac{.267^2\cdot .45}{.247\cdot 1.083^2}<1.822,\qquad
 L_Y\le\frac{\sqrt{1.822^2+(.55+.267/1.083)^2}}{1.083}<1.84.
$$
For $p<.25$ we have $h'\le0$ because on the first ramp $F\le .26/(2\cdot.74)$. Also $\kappa<0$, and $h^2\le 6.16(p-.015)$ by the slope bound, integrating up to where $h$ vanishes. We obtain
$$
 0\le\gamma'\le R\cdot3.08+R^2\cdot6.16\cdot.05\frac{p-.015}{(.98p)^2}<1.3 .
$$
Hence $L_Y\le\sqrt{.95^2+k^2+h^2}/(1+.267k)$. On $p\le .018$ bound $h^2$ by $.019$ and use the full range of $k$. On $.018\le p\le .25$ bound it by $1$ and use $k\le2.787$. The maximum in either test occurs at an endpoint of the $k$ range, as one sees by differentiation. Both bounds are below $1.84$.

## The shot and its uniform verification

In the initial basis put $y=T\cdot T(0)$, $q=N\cdot T(0)/t$ and
$$
 \Psi(t,B)=y(P)/t^2=\int_0^P\sin s\, K(s)q(s)\,ds,\qquad
 q'=-K y .
$$
These equations follow by solving $G_{T(0)}''+G_{T(0)}=t^2 K q$. They extend smoothly to zero. The first variation of the final tangent under a change of $\kappa$ at $s$ is rotation about $G(s)$, giving
$$
 \Psi_B=\int_0^P W(s)(1-F)\kappa_p\,ds,\quad
 W(s)=G(s)\cdot(T(P)\times T(0))/t,\quad
 \kappa_p=\frac{.05}{\sin^2 p}+\frac{\alpha}{1+\cos p}.                         \tag{2}
$$
In particular $W=A(s)T_1(P)-G_1(s)A'(P)$ where $A=G_3/t$ solves $A''+A=K N_3$ with zero initial data. Thus (2) too is regular at zero.

Use [the verification script](../scripts/r940_round_trip_of_the_tilted_belt_with_four_constant_crossings.js) with Node, no arguments, binary64. The following details justify its enclosures. The parameter boxes use $t_i=1-(1-i/9216)^3$, center $\tau=(t_i+t_{i+1})/2$, half-width $e$ enlarged by $10^{-13}$ and a trial center $B_0$ with radius $\rho=.0025$. The search for $B_0$ needs no error bound. Every subsequent test applies directly to the returned number.

For a box write $J_A,J_B,J_T$ for upper bounds on the $s$ integrals of uniform absolute bounds for $\kappa_t,K_B,K_t$ respectively. Use 256 equal blocks and the endpoint range of $d$ and its product with $t$. If $p_-,p_+$ are the inclination limits on a block, $m=\max|d|$, $t_+$ its upper parameter, take
$$
 C_+=.05/\sin^2p_-+\alpha/(1+\cos p_+).
$$
For the first two use $m C_+$ and $(1-F_{\min})C_+$. For the last, differentiating the formula for $K$ gives the bound
$$
 m^2\left(
 .06\frac{\sin((U_0+p_+)/2)}{\sin p_-}
 +\frac{t_+m/4+\sin((U_0+p_+)/2)/2}{\sin^2 p_-}\right).
$$
Indeed $|\operatorname{sinc}'(x)|\le |x|/3$, and the numerator from differentiating $\sin((U_0+p)/2)/\sin p$ in $p$ is $(\sin((p-U_0)/2)-\sin((U_0+p)/2)\cos p)/2$.

### The frozen trajectory

Compute the reference at $(\tau,B_0)$ with $K_*$ constant at each midpoint of 4096 equal cells of length $h_0=P/4096$. Write $X=\int |K_*|$. Throughout the rectangle
$$
 |K|\le3.34,\quad \operatorname{Var}K<4,\quad |K'|\le230,\quad \int|K''|<700 .
$$
For these estimates $K'=\kappa_p d'$ and $|d'|<1$. The function $\kappa_p$ decreases then increases, by differentiation, with maximum below $224$, total variation below $226$. Thus the last bound follows by the product rule and $\operatorname{Var}d'<2$. Bound $K$ on the negative side by its value in magnitude at $d=-C_0,t=1$, using the decrease of $\kappa_p$ up to $U_0$. On the positive side use $\kappa_p\le1$. Also $X>.10$: on the final $.27$ and the preceding $.11$ one has $|d|>.28$ on the plateau and $|d|>.28$ on that preceding piece by the switch formula, with $\kappa_p\ge1$ for negative $d$.

For a differentiable test $u$ of scalar, vector or matrix values, the midpoint replacement at the center on any initial interval costs
$$
 \left\|\int (K-K_*)u\right\|
 \le h_0^2(145\|u\|_\infty+\|u'\|_\infty).                          \tag{3}
$$
On complete cells subtract the constant and linear Taylor terms of $K$ at the midpoint against the constant midpoint test. The linear term integrates to zero. The integral remainder costs at most $h_0^2\int|K''|/8$. On a last incomplete cell use $230 h_0^2/4$. Against the test difference from its midpoint value use $\int_{\rm cell}|K-K_*|\le (h_0/2)\operatorname{Var}_{\rm cell}K$, also for the last cell. These give (3) for piecewise smooth tests with the same Lipschitz bound.

Use $H=185h_0^2+3\cdot10^{-7}$ and
$$
 E_A=eJ_A+H,\qquad E_T=eJ_T+H,\qquad
 G_e=E_A+t_+\rho J_B,\qquad H_1=E_T+\rho J_B.
$$
In the following $X$ can be increased by $10^{-7}$ for numerical error. The ordinary frame differs in operator norm from the computed reference by at most $G_e$ on the entire box and by at most $E_A$ if $B=B_0$. For the parameter difference between exact frames this is just orthogonal variation of constants. For midpoint replacement the same identity uses the error of $\kappa$ multiplied by left and right orthogonal transfers and a fixed skew unit generator. This test has norm at most one and derivative norm less than $8$, so (3) applies.

For $A,A'$ the differences are at most $H_1+XG_e$. For example in the integral for $A$ use $(K-K_*)N_3$ and $K_*(N_3-N_{3*})$ with the appropriate sine kernel. The parameter difference in $K$ costs $eJ_T+\rho J_B$ and the midpoint replacement costs (3), with test norm at most one, derivative norm below $5$. The same argument with $y$ gives the bound $E_T+XE_A$ for $q$ at $B_0$. Consequently the error in the normalized shot there is at most
$$
 E_R=(E_T+XE_A)(X+E_T+.001)+XE_T+10^{-7}.
$$
Indeed $\int|K|\le X+E_T+.001$ since $h_0\operatorname{Var}K/2<.001$. Apply (3) to the remaining midpoint error with test $\sin s\, q_*$ of norm at most $X$, derivative norm at most $X+3.34$. Here $145X+X+3.34<185 X$.

The error in $W$ on the whole box is at most
$$
 W_e=2H_1+4XG_e+10^{-6}.
$$
Use the formula below (2) with $|A_*|,|A_*'|\le X$. The reference $W_*$ is Lipschitz with constant $2X$. On each block its minimum is bounded below by the smaller endpoint value minus the block length times $X+.001$. Denote this bound by $w_j$. The script tests positivity after subtracting $W_e$. Use the sum of the block lengths times
$$
 w_j(1-F_{\max})(.05/\sin^2 p_++\alpha/(1+\cos p_-))
$$
as a lower bound $J_D$ for the integral using $W_*$ instead of $W$, with a rounding allowance. Thus $\Psi_B\ge J_D-W_eJ_B=:D_*$ throughout the box. The two signs follow if
$$
            \rho D_*-|\Psi_*|-E_R>0 .                              \tag{4}
$$
Consecutive $B$ ranges overlap. On every common parameter edge the positive derivative on their union gives the very same zero. At $t=1$ the last range contains the earlier two strict shooting signs at $.91872,.91878$ for the height, so the terminal member agrees with the earlier root. This is sufficient to use the sharp initial diameter and displacement bounds there.

### Arithmetic and separation

For clarity, the frozen integration uses the first ambient coordinate row of the frame and the scaled third row $(A,A',N_3)$. For the second row it uses
$$
 G_2=\sin s+\tau^2 g,\qquad T_2=\cos s+\tau^2 v,\qquad N_2=\tau q .
$$
Here $g'=v$, $v'=-g+K_*q$, $q'=-K_*(\cos s+\tau^2 v)$. The program updates $g,v$ by fourth order Taylor on each constant cell, then integrates the last equation by the increment of $G_2$. Thus no near-zero quantity is divided by $\tau$.

The following bounds detail the rounding margins. In the check, quantities defining $s,t,p,d,F$ have absolute errors below $5\cdot10^{-14}$ by the displayed operations, including at the clamped joins since the switch slopes in $z$ are below $1.36$. The series for sinc on the arguments used has remainder bounded by $1.571^{20}/21!$ and arithmetic error less than $2\cdot10^{-14}$ (sum of absolute terms below $2$, under 50 operations along any product). The sine and cosine errors at fixed arguments are below $7\cdot10^{-14}$. With $\sin p>.01499$ these give errors in $K_*$ below $4\cdot10^{-10}$, by the quotient formula. For the block estimates the error of $.05/\sin^2p$ is below $5\cdot10^{-9}$ and that of $1/\sin^2p$ below $9\cdot10^{-8}$ by differentiation. In the latter case its multiplier in $J_T$ is below $.25$. These and absolute summation errors below $10^{-10}$ are covered by the $10^{-7}$ changes to the integral bounds.

Here is a further way to track errors for the trajectory itself. First regard the computed midpoint coefficients as exact. A fourth order cell update for the ordinary frame row and the scaled third row uses $u=h_0(1-(1+\kappa_*^2)h_0^2/6)$ and $e_2=h_0^2(1-(1+\kappa_*^2)h_0^2/12)/2$. The fifth-order tail for either row and for the augmented second-row system (adjoining sine and cosine) costs less than $10^{-14}$ per component: all three constant generators have maximum absolute row sum below $4.35$, and one can use component bounds $4$ and the exponential series. The exact solutions obey these bounds since $X<1.56$, $|v|,|g|\le X^2$, and $|q|,|A|,|A'|\le X$. The last $q$ update costs at most $3.34$ times the corresponding error in $g$ in addition to the trigonometric increment error. For the trigonometric recurrence at the small step the series error in sine is below $2\cdot10^{-18}$, and the rounded cosine costs below $3\cdot10^{-16}$ including the subtraction in the increment. For each row the scalar arithmetic errors in the updates, at fixed midpoint coefficient, are below $10^{-13}$ per component. For instance all unscaled right sides entering a final addition are multiplied by $h_0$ or a higher power, the first derivatives have magnitudes below $18$, and fewer than 100 operations act on terms bounded in absolute sum by $4(1+4.35h_0+\cdots+(4.35h_0)^4)$ before that final rounding. One may use $3\cdot 10^{-13}$ for the combined local error.

On any interval propagation in each of these three systems has Euclidean operator norm at most $\exp(\int |K_*|)<4.8$. Indeed the constant terms in each generator are skew and the symmetric part of the remaining generator has norm at most $|K_*|$, also for the two added coordinates. Equivalently differentiate the squared norm. For the error in the coefficient use variation of constants, with the coefficient multiplying a matrix of norm at most $2$ and with exact state norms below $6$. These estimates give global row errors below $5\cdot10^{-8}$, including the midpoint evaluations and confirming the intermediate size bounds inductively. For the first and third rows the coefficient matrices have norm at most one per unit error and state norms below $3$, giving errors below $1.7\cdot10^{-8}$. In the test for $J_D$ the resulting error of the weight at a node is less than $9\cdot10^{-8}$ and is covered also by the extra $.001$ in the Lipschitz factor. The displayed paddings, or a relaxation by $10^{-6}$ of the final lower and upper bounds, suffice.

The script gives, with slack,
$$
 \min(w_j-W_e)>.0157,\quad D_*>.0982,\quad
 \min(\text{left side of (4)})>.000213,\qquad
 X<1.554,\quad G_e<.00188 .
$$
The largest change of trial center is below $.000095$. The first and last trial centers are $.1659855,.6011933$. These tests prove the shooting assertions, including the nonzero derivative through the round member.

At a root the orientation sends a vector $(a,b,c)$ in the initial frame to
$$
             (b,\ T_1(P)a+T_3(P)c,\ -T_3(P)a+T_1(P)c).
$$
Using the reference instead costs at most $G_e$ in the operator norm of this placement, since the change of the two-dimensional block is the norm of the change of a projection of the final unit tangent. The placement itself has norm one. The error of each placed spine node is at most
$$
             2(1+R)G_e+R(.62e+\rho)+10^{-6}<.0056,
$$
including its angular argument change. For arclength the total variation of $V$ on the quadrant is less than $R(4+2)$ using the single minimum of $k$ and the one bump of $h$. Left sums on the 256 blocks thus err on every partial sum by less than $.00984$. Parameter change adds at most $R(G_e+.923e+\rho)$, since $|dk/dp|\le\kappa_p$ and $\int |\Delta h|\le .923e+\rho$. Thus the partial length errors are below $.0112$, including calculation to $10^{-6}$ (the script checks each square-root residual). For quadrant length $l$ and ordered partial lengths $a\le b$, the four shorter separations under reflection are
$$
               b-a,\quad a+b,\quad 2l-a-b,\quad 2l-b+a .
$$
Any pair at shorter arc distance at least $.54\pi$ has nearest sample separation above $1.62$, allowing $4(.0112)+1.92P/256$ for all errors. The least tested squared chord is above $1.2507$. Deduct $2(.0056)+1.92P/256$ in length, giving more than $1.08$. This proves (1). All the computations above involve one-dimensional data, without sampling the two-dimensional surface to infer curvature or injectivity.

## Four rigid crossings

At the four marked axes the two entries $a=k,b=-h$ of the seam normal differential are constant in angle on neighborhoods, with $b=0$. Keep each center position and frame. Replace $a$ there by
$$
                       a_* = .94 R
$$
on a smaller fixed open interval, preserving $b=0$. More precisely interpolate by a smooth cutoff at distance scale $\delta$ from each axis, and integrate
$$
 G'=T,\quad T'=-\alpha U-a n,\quad U'=\alpha T-b n,\quad n'=aT+bU
$$
from the center in each direction. Restore the original position and frame before the end of the plateau on a fixed disjoint correction interval by the [six gap columns](./R940-exact-full-time-attachment-on-arbitrarily-many-open-arcs-of-one-negative-annulus.md). The mismatch is $O(\delta)$ because the change of the coefficients has bounded height and length $O(\delta)$. Hence smooth corrections of size $O(\delta)$ in every fixed finite norm suffice by the implicit function theorem, uniformly on the compact movie. Choose the same local construction in the respective starting frames for equal profiles and use reflections. Now $G$ denotes this adjusted curve and $Y=G+Rn$ its adjusted spine.

A reason for using actual plateaus is the curvature bound for $Y$. Throughout the possibly rapid interpolation it is
$$
                 \sqrt{\alpha^2+a^2}/(1+Ra)<1.84 .
$$
There is no derivative of $a$ here since $Y'=(1+Ra)T$. Outside it the corrections in the data and their derivatives are small. The spine positions converge uniformly to the old ones and every partial length converges uniformly as $\delta\to0$, even though the supremum speed difference need not vanish. Thus we retain the chord test with lower bound strictly above $1.08$ by its slack, and curvature below $1.85$. As in the original proof, the short-chord projection and the stationary normal-chord quotient imply reach at least $.54$ for the spine. The round tube of radius $R$ has reach at least $R$.

Use the following new common metric around the angular seam:
$$
 dv^2+f(v)^2 ds^2,\qquad
 f(v)=1+R\big(a_*(1-\cos(v/R))+\alpha\sin(v/R)\big).                 \tag{5}
$$
At zero $f=1,f'=\alpha$ and the Gaussian curvature $-f''/f$ is $-.94$. The prescribed normal differential has last entry $(b^2-.94)/a$ at zero. In the interpolation regions the principal norm is at most $1/R$ because $a\ge a_*$ there and $b=0$. Everywhere else it is below $3.71$ for small enough corrections. The first entry is uniformly positive. Solve Gauss and Codazzi on a uniform small width just as in the smooth negative-strip continuation in the gap result. Equivalently in (4) of the tilted belt replace $-.94-v$ by $-f''/f$. The two characteristic roots are distinct and real near this seam. The smooth solutions on overlapping angular neighborhoods agree and vary continuously in the spatial smooth topology in our compact parameter family.

On every constant $a_*$ core the round tube itself has the parametrization
$$
     G(s)+R\{(1-\cos(v/R))n(s)+\sin(v/R)U(s)\}.                      \tag{6}
$$
Its $s$ derivative is $f(v)T(s)$ and its $v$ derivative is a perpendicular unit vector. Thus it is the **exact** solution of the same problem near the seam by uniqueness. After reducing the angular cores and the common width there is agreement on the entire intersections. Moreover the **full** circles in (6), $v\bmod 2\pi R$, move by a single rigid motion on each core since the frame system there is constant. The formula is regular for all $v$ since $1+Ra_*-R\sqrt{a_*^2+\alpha^2}>0$.

Use the coordinate adjustment and logarithmic cutoff of the original tilted tube to insert the common solution at the waist. At the constant cores the adjustment is the identity, since $\gamma=0$ there, and the cutoff makes no change by (6). On the rest of the seam there is first-jet agreement after the coordinate adjustment. As the transition width tends to zero the resulting immersions converge uniformly in $C^1$ to the tube in those coordinates. The second derivatives are convex combinations up to a term tending to zero using $|v\chi'|+|v^2\chi''|=o(1)$. Thus the principal norms are at most $1/R+o(1)$. Compactness for separated pairs and the tangent graph estimate for coalescing pairs from the tilted belt give reach strictly above $.263$ uniformly, as well as embedding. All choices can now be fixed at positive sizes. The initial diameter bound survives from the tilted result since the spine diameter there is strictly below $2.089$ before the small changes.

## Registration and displacement

Use movie parameter $u\in[0,1]$. For $0\le u\le1/2$ run the just constructed maps $X_{1-2u}(s,v)$. At $t=0$ the quarter turn $s\mapsto s+P$ agrees with a fixed ambient rotation $O$ about the vertical. The identical local insertions preserve this symmetry of the round member, including after insertion of the exact solution by uniqueness. For $1/2\le u\le1$ use
$$
                       O^{-1}X_{2u-1}(s+P,v).
$$
Consequently the resulting path is continuous in $C^2$. The domain where (5) is imposed is invariant under this material turn. It consists of a full waist and the four meridional annuli, of uniform small widths. Its complementary regions, after retaining closed subbands, are the four open rectangles obtained by cutting the other side of the torus along the four cores. They are disks. Formula (5) even gives a smooth positive definite comparison on the rest of the abstract torus if desired. There is no claim it is a good approximation there.

The centers of the four marked circles retain their original positions and frames at every parameter. In particular the two opposite marks $s=P,3P$ at $v=R$ in (6) undergo the very same loss in half-chord as in the tilted result, exceeding
$$
 .642+.267\left(1.521\sin 1-.741(1-\cos 1)\right)>.89 .
$$
Thus **any** extension with the same initial diameter bound inherits the material inequality, using only the exact portion. This is stronger than using the short outgoing geodesic estimate in that result.

For completeness, the image discrepancy can be forced even without changing the symmetric pattern of the prescribed pieces. In the symmetric carrier take an arbitrarily small smooth bump with nonzero normal integral supported inside one complementary disk and its half-turn partner, multiplied by a continuous function of movie time vanishing initially and one at the last time. The unperturbed end images are congruent. By the volume first variation, the final enclosed volume changes strictly for small positive bump parameter. The reach and diameter bounds persist, as do the exact metric and both marked circles. The two compact end images cannot be congruent and have positive rigid Hausdorff distance by compactness of relevant placements. This optional choice affects only the unconstrained pieces. It can be omitted if using the symmetric disk problems.

There is also a test for image motion using only the prescribed pieces, applicable to any isometric completion. On a small waist interval the intrinsic curvature $-f''/f$ has nonzero derivative at zero and distinguishes $v$. The maximum of the normal curvature $a$ along the waist varies across the movie. Indeed at the initial shape it is above $3.3$ on untouched parts of a low-inclination plateau, while at the round member it is below $.4$ after the arbitrarily small gap corrections. This already forces more than one congruence class. If all the images were congruent, place the belts into the same compact embedded surface. For any one placement, a sufficiently close placement on a smaller compact waist puts its center circle in the first open waist, by the positive distance to its complement. Curvature identifies the center circles, hence their maxima of absolute normal curvature must agree. Curvature here agrees under metric identification also for $C^2$ realizations, by the Gauss equation (or its distributional form for $C^2$ maps). Selecting one placement for every distinct maximum would give an uncountable discrete subset of the separable space of continuous maps of the compact subbelt. This proves nonconstant image geometry somewhere in every such completion. The optional bump gives the stronger simultaneous last-pose statement for the stated carrier.
