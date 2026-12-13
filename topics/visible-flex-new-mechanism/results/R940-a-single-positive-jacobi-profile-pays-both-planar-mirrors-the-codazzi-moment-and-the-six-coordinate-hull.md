# A single positive Jacobi profile pays both planar mirrors, the Codazzi moment and the six-coordinate hull

**Proved.** In the [constant negative waist](R940-a-constant-negative-waist-with-four-long-geodesic-mirrors-and-a-supported-curve-of-inward-centers.md) construction one can now take a single smooth radial metric, of positive curvature from the upper join to the north pole, with the following properties.

* The two different planar geodesics have the same length $L=1.824$, turn the prescribed angles and reach their prescribed positions at both ends. The positive transverse and meridional curvatures are all strictly below $1/.292$, with zero mixed entry on the mirrors. The inward centers have norm below $1.162$.
* The Jacobi function of the metric has the correct two values at each end. The extra integral of **angular Codazzi** from the waist to the pole holds between the two mirrors.
* At every point of each mirror the infinitesimal angular rotation and translation belong **together**, with strict room, to the six-coordinate convex hull of the actual positive rim. This uses just eight sites on a quarter rim and their reflections. The changed negative waist, flat passage and positive join giving these sites are exact.
* There are smooth local strips on which the metric agrees to every order along the mirrors. One can require exact agreement on open neighborhoods of all but arbitrarily short pieces of these mirrors, including exact agreement near both ends.

These are four local meridian constructions attached to the same waist and pole. Reflection gives the southern data too. The result still requires an actual common metric between the meridians and across the short pieces. No inference of global integrability from the convex hull condition is made here.

## Nine equations

Use the conventions of [the planar projection calculation](R940-a-planar-meridian-forces-pole-degrees-at-least-seven-and-six-and-the-same-waist-can-reach-seven-and-ten.md). Let $s$ increase outward from the pole $P=(0,0,H)$, $H=1.3162$. On the two kinds of mirror, indexed $i=1,2$ for strong, weak, put
$$
 X_i-P=x_i e_\rho-z_i e_3,\qquad
 (x_i',z_i')=(\cos\alpha_i,\sin\alpha_i),\qquad
 \alpha_i'=n_i,\qquad k_i=K/n_i .
$$
Positions and angles start at zero. Use the waist angular coordinate $u$ of period $4\mathcal L$ and metric $ds^2+J^2du^2$. Set $\sigma=\pi/(2\mathcal L)$, $\eta=J/\sigma$ and
$$
 J(0)=0,\qquad J'(0)=\sigma,\qquad J''=-KJ .
$$
Thus $\eta$ is the length of the Killing field of period $2\pi$.

First use limiting data, before small changes at the join. Put $d=.93$, $l_0=.332$, $b_*=1/(d\tan(b/2))$, $f=d/\tan(.273)$, with $b,b_x,b_y,\mathcal L$ from the waist construction. Write $J_0(l)=\cosh(dl)$, $j=J_0(l_0)$, $v=J_0'(l_0)$, $c(l)=\sqrt{1-(b_*J_0'(l))^2}$. The targets at $L$ are
$$
 \begin{array}{c|cc}
  &1&2\\ \hline
 \alpha&\pi/2+\arcsin(b_*v)&\pi/2+fl_0\\
 x& b_x+b_*(j-1)&b_y+(1-\cos(fl_0))/f\\
 z&H-\int_0^{l_0}c(l)\,dl&H-\sin(fl_0)/f
 \end{array}
 \qquad J=j,\quad J'=-v .
$$
The ninth target is
$$
 \int_0^L J(n_2-n_1)\,ds
 =\int_0^{l_0}J_0(l)\left(f-\frac{b_*d^2J_0(l)}{c(l)}\right)\,dl .       \tag{1}
$$
Indeed with distance $l$ increasing toward the pole, mixed shape $m$ satisfies $(J^2m)_l=J n_u$. Both end values of $J^2m$ vanish, at the middle by reflection and at the pole by bounded curvature. Hence the full integral of $Jn$ must agree for any two angles. On the negative part the two meridian curvatures are $-b_*d^2J_0/c$ and $-f$ by differentiation of the plane tangents. This proves (1). With small changes of the actual band one takes the **actual** two integrals through the new positive join. All nine targets and $\sigma$ converge to those above, by uniform convergence of the angular lengths and frames and boundedness of the curvatures. Concretely the weak ray sees $|x\pm y|\le .332/\sin(.273)$ in the old model, and a short input can cross it. In that case the altered angle and normal curvature can change by order one over an interval of vanishing length. Bounded convergence of the one-dimensional integrals is sufficient. Equivalently use uniform convergence of the positions and normals, integrate $Jn$ by parts in the planar turning angle and use the exact common $J$.

In the notation of the [six-coordinate hull theorem](R940-the-six-simultaneous-angular-and-translational-coordinates-of-an-infinitesimal-bending-share-one-boundary-convex-combination.md), take translation relative to $P$. The triple to test on each mirror is
$$
 W=\eta k\sin\alpha+\eta'\cos\alpha,\quad
 U=-\eta k\cos\alpha+\eta'\sin\alpha,\quad
 G=\eta-Wx-Uz .
 \tag{2}
$$
These are $\omega_z,\omega_\rho,t^P_\theta$. On the quarter rim write $(C,A,B,X,Y)=(\omega_z,\omega_x,\omega_y,t^P_x,t^P_y)$. The two ordinary three-dimensional hulls to use are
$$
 (C,\pm A,\pm Y),\qquad (C,\mp B,\pm X),
 \tag{3}
$$
with signs linked in each triple. For each point first average over the reflection in the plane of the chosen mirror. It fixes the corresponding three components and kills all others because the rotation transforms as a vector and the translation with the extra orientation sign. The other reflection gives the simultaneous sign change. Conversely projection of the full six-coordinate hull gives precisely (3).

## Eight sites from four further short input changes

The [flat transport calculation](R940-two-thin-waves-and-a-flat-strip-enlarge-the-rotation-hull-of-the-four-mirror-motion.md) and its notation $p=1/k,\ q=m/k,\ \phi=a-\nu,\ \chi=a+\nu$ apply. An input change $V$ at a visit by $\xi$ changes $\phi$ by $V/2$, at a visit by $\zeta$ it changes $\chi$ by $V/2$. Before the flat strip
$$
 p=(\cot\phi+\cot\chi)/(2d),\qquad q=(\cot\phi-\cot\chi)/2.
$$
In the limit of strip width $\epsilon$ and input width a fixed multiple of $\epsilon$, the added term in $p$ is $V'/(4d\sin^3\phi)$ or $-V'/(4d\sin^3\chi)$, respectively. The derivative is taken in the rescaled initial coordinate. Positive $p$ throughout the strip, the strict curvature and two-point support inequalities below, and separation of the visits suffice for this calculation. The new inputs can be taken at the same scale as the last two changes in that proof.

Use $x_i=2.6i/8192$ and choose the input centers by the **exact** characteristic values at the indicated $x_i$ on the old level $l=.332$. Each angular crossing is transverse. The formulas for $W_\xi,W_\zeta$ of the [collision construction](R940-two-characteristics-change-the-pole-degrees-of-the-same-thick-four-mirror-waist-to-three-and-six.md) give the strict monotonicity of both $\xi,\zeta$ along that level since $k>0$, $0<a<\pi/2$, $\cos\nu>0$. Write $a_*$ for the strong rotation angle on this level.

| Change | Main visit | Input at that visit | End of flat transport there |
| --- | --- | --- | --- |
| A | $\zeta$ at $x_{3830}$ | set $q=-.0745$ | $p=.302$ |
| B | $\xi$ at $x_{5018}$ | $V=0$ | $p=.56$ |
| C | $\xi$ at $x_{6500}$ | set $q=.908$ | $p=.56$ |
| D | $\zeta$ at $x_{5750}$ | $V=0$ | $p=.298$ |

Use a very short steep part through each specified value, increasing for A and D and decreasing for B and C. At the specified value choose the derivative for the target $p$. All other parts can be taken arbitrarily slow, allowing a very small overshoot of the designated value. For example, prescribe a smooth speed bump in the input argument with the required derivative at its center. Set the value there, reduce the bump width and connect the two resulting levels to zero by smooth slow steps. This works also when the specified value is zero. Reflection supplies the other visits. In the quarter there is exactly one more visit for each input, by $\xi$ for A and D, by $\zeta$ for C and by **reflected** $\xi$ for B. The last assertion uses
$$
 1.231294<\xi(x_{5018})<1.231339<.332/\sin(.273)<1.23136.
$$
In each case the steep part increases $p$ at the other visit by the decrease at the main one times the cube of the ratio of the two respective sines. The other visits and the earlier changes in the construction are separated on the rim. In particular C visits the mixed region at $\zeta\simeq 1.71756$ and A visits the strong region at $\xi\simeq1.74746$.

Here are the regularity checks, using the level enclosures detailed below. For A, writing $u=\phi$, $v_1$ for the changed $\chi$, one has
$$
 v_1=\operatorname{arccot}(\cot u+.149),\quad -.001< V+1.87003<.001,\qquad V=2(v_1-\chi).
$$
For C the change is within $.002$ of $-1.68$. At any single visit by $\zeta$ for A or C before the level we have $y<.534$ or $y<.568$, respectively, by uniqueness of each level crossing. For C one may bracket $x$ using $x_{3630}$ and $d\zeta/dx=\sin\phi/(\sin a\cos\nu)>.4$ in its neighborhood. The unchanged wave angle there is bounded below by
$$
 \frac{2.59116+.546+.224(\zeta-2y)^2}{2}-\frac{d^2 y^2}{2}.
$$
This follows from the wave integral and $f_*''\ge .93^2\sin(.546)$ on the relevant weak input interval, continuing the bound through the blend and constant portion. The resulting changed angles exceed $.55$ for A and $.61$ for C. At $\xi$ visits by A or C both arguments are in the strong region. For any double visit by two substantial negative changes the two initial values are on the constant plateau and $y<.352$ there. Indeed, if both inputs are in that region, the vertical path up to the point stays in the strong model and crosses the old level by $y<.347$. The changed angle is above $2.59116-d^2(.352)^2/2-1.872>.66$, using here the earlier collisions of height $1.65$. B and D can have arbitrarily small amplitude. The changes of $\nu$ have magnitude less than $.47$ plus a vanishing error, since two simultaneous decreases contribute with opposite signs. The previous $W_y>0$ and curvature checks persist. All these comparisons have room on a slight enlargement.

On each new visit the slow part follows the old $p,q$ line up to an arbitrarily small error. At A on the mixed part $-.076<q<1.46$, with $p>1.9$ on that line. At its strong partner $0\le q<1.24$ before overshoots and $p=\cot(a_*)/d+q/d$. At C use this same line with $q\le .908$ at the strong visit. At the other visit $\phi\in(.279,.284)$ and $\chi$ decreases from near $1.214$ to above $.37$, giving $0<q<1.61$ and $p>1.9$. At B the main $q$ is in $(.895,.898)$ and the partner has $|q|<.002$, $p>3.8$. D has $q=0$ to leading order on both visits. For the slow parts and the segments in $p$ at the specified $q$ values one checks on **each** visit
$$
 p_2>.292(1+q_1q_2)
$$
for any two values there. In particular at C on the steep part use $.56>.292(1+.908^2)$. The same inequality and the determinant check for continuation to $K=.001$ follow with strict room, using $p<8$ on these visits. The normal azimuth still increases since $D_z-qE_z>0$. On the strong parts $E_z=0$ and on the two mixed parts around A and C one has $D_z>.85$, $|E_z|<.12$. At B on the main part $D_z>.9$, $|E_z|<.1$, and its partner is near the weak ray with $D_z>.44$. Therefore the coalescing-feet support argument, true flat passage, short curvature transitions, analytic approximation and positive continuation of the flat transport construction all apply.

These additional inputs can leave both winding numbers unchanged. For clarity use the limit with a spike of vanishing amplitude about the specified value, preserving its derivative at the center. The projected paths then consist of line segments, traversed out and back. Each slow change at fixed $\cot\phi$ or fixed $\cot\chi$ is a line segment in $(k,m)$, and the steep change at fixed $q$ is also a line segment. Here are the three successive vertices for $G=(t^P_x,t^P_y)$ and $F=(\omega_z-1,t^P_z)$ on the nonconstant changes. The entries allow errors $.015$ in each component, from the same level estimates below and direct substitution. The order of the segments can be reversed.

| Visit | $G$ | $F$ |
| --- | --- | --- |
| A | $(.403,.669),(.933,.193),(-1.190,-3.442)$ | $(-.428,-.563),(-.626,.181),(2.402,-.452)$ |
| other A | $(0,-3.555),(-.227,.592),(.205,.900)$ | $(2.305,0),(-.338,-.902),(-.677,-.347)$ |
| B | $(.291,.297),(.291,.297),(-.674,-.363)$ | $(-.163,-.565),(-.163,-.565),(.888,-1.619)$ |
| C | $(0,-3.555),(-.180,.327),(-1.225,-.757)$ | $(2.305,0),(-.166,-.828),(.897,-2.107)$ |

For the other B use $G_x>.6$, $F_x<-.5$, for the other C use $G_x>.38$, $F_x<-.44$, and for D and its partner $G_y<-3$, $F_x>2$. These line segments avoid zero by the signs or the endpoint determinants. This proves stability of the old degrees $7,10$ with the original two collisions. Larger finite counts of the earlier separated collisions can also be used.


## Enclosures for the eight sites and the endpoint data

Run the [level and endpoint script](../scripts/r940_enclose_eight_paired_pressure_samples_on_one_exact_waist.js) without arguments. It imports the verified constant negative waist integrator. All calculations here used V8. The output's five-component samples, stored to seven decimals also in the next script, are in the order
$$
 \text{unchanged }x_{1800},\quad
 \text{earlier mixed }(p,q)=(1.54,1.9),\quad
 A,\ \text{other }A,\ B,\ \text{other }B,\ C,\ D.
$$
We will use a **Euclidean error of .0032 per projected triple**. In each case take the actual designated visit, with the first unchanged sample evaluated on the same level graph. The small limiting errors in changing the waist can be taken arbitrarily small.

Here are details to reproduce the error allowances, including the dependence of the other sites on the main site parameters. The script interpolates vertically between the old retained nodes bracketing $\sinh(.93\cdot.332)$. Let $T$ be the interpolated $y$ plus $.001$. In the original node estimates the homogeneous frame error up to $T$ is bounded by
$$
 E_0=.0000041+.0000243T,\qquad
 E_1=.0000001+.0000243T\exp(.93T)
$$
for the Euclidean and the intrinsic frame respectively. This uses $130h^2+.000011<.0000243$ with mesh $h=2.6/8192$. The position estimate is $.000015+T(.0000243+E_0)$, up to rounding below $10^{-7}$. For linear interpolation allow another $.0000009$ in the intrinsic variables, $.0000006$ in position, $.0000005$ in $N$ and $.000002$ in $E,D$. Indeed the second derivatives in $y$ of position and Euclidean frame in the rotated gauge have norm below 25, those of the intrinsic triple below 60 and those of $E,D$ below 130, by the generator bounds in the waist proof and differentiation of the normalized gradient. The computed vertical derivative is $d\sin a\cos\nu\cosh(dl)$. A lower bound on it from the interpolated value less $.002$ suffices for locating the true root. For example first take a radius $.00015$, on which the characteristic arguments at all listed nodes stay outside the blend. There $|(a\pm\eta)_y|<1.2$ from the half-cone equation. Thus the variation of the derivative and its interpolation error fit inside $.002$. The level error in $y$ is bounded by $(E_1+.0000009)$ divided by that lower bound.

For $E,D$ add $1.23$ times the level error to $E_0+E_1+.000002$, since $(A,B)$ in the rotated gauge have derivative of norm at most $.93|W|$. For $\phi,\chi$ add $1.5$ times the level error to $E_1+.000013$. This last estimate uses the node error $.000011$ in $a\pm\eta$ and the local second derivative bound 25 from differentiating its half-cone once more, using $|f''|\le .865$ at the characteristic arguments and $|\alpha_x|\le39$ in the integral. The following bounds are in units of $10^{-6}$. Vector errors are in Euclidean norm.

| Index | $y$ | $X$ | each $E,D$ | $N$ | each $\phi,\chi$ |
| --- | ---:| ---:| ---:| ---:| ---:|
| 1800 | 102 | 165 | 207 | 123 | 218 |
| 2600 | 72 | 124 | 151 | 91 | 158 |
| 3830 | 39 | 78 | 90 | 55 | 93 |
| 5018 | 21 | 52 | 55 | 35 | 58 |
| 5750, 6500, 6594 | 15 | 45 | 46 | 29 | 48 |

For the other C, the same calculation at 3630 gives $y=.565676$ within $.00005$, $\phi=.281503$, $\chi=1.213702$ within $.00011$. The small change to the actual $\zeta$ uses $|dx|<.0008$ and the half-cone derivative bounds as above. The arctangents in the script use the degree-35 series at modulus below $.31$. Its tail, the printed constant errors and rounding in this small evaluation together are below $10^{-9}$ before rounding the five entries.

For the angular pair $k,m$ one can use the following further absolute bounds in the same units, relative to the sampled calculation. The first two entries in each row are scalar errors. The last three columns include any additional change of site, giving **total** frame and position errors in these columns.

| Site | $k$ | $m$ | $E,D$ | $N$ | $X$ |
| --- | ---:| ---:| ---:| ---:| ---:|
| 1800 | 400 | 260 | 207 | 123 | 165 |
| earlier mixed | 0 | 0 | 440 | 410 | 440 |
| A | 0 | 0 | 90 | 55 | 78 |
| other A | 380 | 780 | 185 | 165 | 100 |
| B | 0 | 350 | 55 | 35 | 52 |
| other B | 220 | 240 | 120 | 95 | 145 |
| C, D | 0 | 0 | 46 | 29 | 45 |

Here and below a zero denotes the exact limiting control. For 1800 differentiate $k=2d/(\cot\phi+\cot\chi)$, $m=d(\cot\phi-\cot\chi)/(\cot\phi+\cot\chi)$ at $\phi=.2006294$, $\chi=1.1395097$ with the first table's errors. For the earlier mixed site use $\xi=.068$ instead of $.06775875$ at 2600. Along this short interval $d\xi/dx>1$, $ds_{\rm rim}/dx=\cos a/\cos\nu<.91$, $k<.39$, $|m|<.79$ and $J'/J<.28$. These bounds follow already from the angular enclosures at the two mixed visits of the flat transport proof, or from the half-cone derivatives. They bound the changes of $E,D,N$ by the frame equations.

For A the sampled $u,v_1$ are $.29984326,.28736912$ to eight decimals. In the other A row put $o=a_*+v_1-\chi$ and
$$
 Q_A=(\cot o-\cot a_*)/2,\quad
 P_A=\frac{\cot o+\cot a_*}{1.86}
 +\left(\frac{\sin v_1}{\sin o}\right)^3
 \left(\frac{\cot u+\cot v_1}{1.86}-.302\right).
$$
The sampled values are $1.23418,3.53192$ within $.000004$. The error of $v_1$ is at most $.000087$ by its derivative, that of $o$ below $.000229$. These give errors $.00105,.0046$ for $Q_A,P_A$. In differentiating the sine quotient use $(\cot v_1-\cot o)\,dv_1-\cot o\,(da_*-d\chi)$ for the differential of its logarithm. The partner has $|x-x_{6594}|<.000126$, in the explicit strong rotation model.

For B use $\phi=.44488725$, $\chi=1.27505150$ to eight decimals and the displayed angle bounds. Its partner is very close to the weak axis, with $x<.000063$. Indeed in this small cone the solution is $\alpha=f_*(x)$ since the characteristics end below $1.241$, and $\eta=yf_*'(x)/2$ in the old rotated frame notation. Here $|f_*'|\le .46x$, $|\psi|\le .2x$ by integration of the intrinsic frame equation, and $|dy/dx|<.0002$ on the level. Thus $|\phi-.273|,|\chi-.273|<.00004$ there. The other B value of $p$ is given by adding to its old value
$$
 (p_B-.56)(\sin\phi_B/\sin\phi_{\rm other})^3
$$
with $p_B$ the untransported value. Its error from the nominal $6.81493$ is below $.008$. In using the zero-column sample one can check the frame at $x=0$ directly with the weak ray data $x_2,z_2,\alpha_2$ above. This gives the last adjustments in the table.

Finally apply
$$
 \omega=(j(kD-mE)-vN)/\sigma,\qquad t^P=(j/\sigma)E-\omega\times(X-P).
$$
For instance the error in $\omega$ is bounded by $1.053$ times the sum of the Euclidean error of $(k,m)$ and $(|k|+|m|)$ times the frame error, plus $.294$ times the $N$ error, allowing another $10^{-6}$ for constants and rounding. For translation use $1.053$ times the $E$ error, $|X-P|$ times the rotation error and $|\omega|$ times the position error. In the other A row $|X-P|<1.69$, giving rotation error below $.00110$ and translation error below $.0022$. For the earlier mixed row $|X-P|<1.36$. The displayed bounds in every row give the claimed $.0032$ for the Euclidean norm of either triple error.

For the nine targets the same script reruns the initial calculation at $M=65536$ with mesh $h_0=2.6/(4M)$. The values of $b,b_x,b_y,\mathcal L$ obtained are $2.5911627080469,1.3790922133602,.4956812378516,1.5764402143052$. Here are the smaller error bounds used with this finer calculation. Up to $1.352$ the step rounding errors in the fourth-order Taylor updates for $f_*,f_*'$ are bounded by $1.4\cdot10^{-16}$ each, including the final addition at modulus below $1.2$ and the trigonometric evaluation errors in the increments. Taylor propagation as in the waist proof gives total error below $9\cdot10^{-11}$. Simpson's Taylor bound $2.6(200000)h_0^3/3$ is below $1.7\cdot10^{-10}$, the accumulation errors at most $5\cdot10^{-11}$ per integral. The computed turn at the displayed $b$ differs from $\pi/2$ by less than $10^{-11}$, so the true error is below $3.6\cdot10^{-10}$. The derivative in $b$ exceeds $.157$ already on the constant plateau. Hence the error in $b$ is below $2.4\cdot10^{-9}$. Its effect on $\theta$ is bounded by $.465(2.6-1.241)$ times this error, confined to the same final interval. Integration in the other initial formulas gives errors below $6\cdot10^{-9}$ for each coordinate and the quarter length, and below $4\cdot10^{-9}$ for $\sigma$. On the negative mirrors the remaining Simpson integrands in the script have fourth derivatives below 1000 on $[0,.332]$ by differentiation, with $c(l)>.996$. At 2048 subintervals the truncation and summation errors together are below $10^{-10}$. This gives errors below $7\cdot10^{-9}$ for all nine targets in the second script.


## A nine-variable box for the common profile

The [second script](../scripts/r940_certify_a_common_jacobi_solution_for_the_two_mirror_arcs.js) is self-contained. Run it without arguments. Use 32 consecutive intervals of length $.057$, with piecewise constant controls $(n_1,n_2,K)$ in the order of the script. Vary only the nine entries selected by its zero-based list. On the cube of radius $\delta=.00004$ about these entries the interval test gives $0<n_i,k_i<1/.292$ on every interval. Each transverse curvature varies by less than $1.65\delta$.

Write $F$ for the nine endpoint residuals, with the two turns first, then the two horizontal and two vertical distances, the Jacobi value and derivative and finally (1). Stable exact propagation uses the three functions
$$
 C_l(q)=\sum_{m\ge0}\frac{(-q)^m}{(2m+l)!},\quad l=0,1,2,
 \qquad q=K h^2\ \text{or}\ n_i^2h^2 .
$$
For example the Jacobi propagation over length $h$ sends $(J,p)$ to $(C_0J+h C_1p,C_0p-Kh C_1J)$, adding $h C_1J+h^2 C_2p$ to the integral of $J$. The script's degree-eight polynomials have negligible remainders at $|q|<.04$. The $10^{-24}$ allowance at the highest coefficient also has the general outward rounding allowance there, more than enough for the first omitted term after multiplication by $q^8$. The interval endpoints are expanded after each elementary operation by $4\cdot10^{-16}(1+|\mathrm{value}|)$, sufficient under nearest binary64 rounding, including the additional operations for the expansion.

At the center, the nominal residuals have modulus less than $3\cdot10^{-12}$. Including all endpoint and initial slope errors gives $\|F(0)\|_\infty<1.5\cdot10^{-8}$, with the origin denoting the chosen control center. Here the last three calculated values scale linearly with $\sigma$. For the base controls $\int K<1.265$ and $0<J<1.081$ off the pole. In fact the mesh in the script gives minimum $>.0001$ outside the initial point and maximum below $1.08$ at its nodes. On each constant interval $J$ is a sinusoid with phase length below $.2$, giving positivity between positive endpoints. Concavity gives the upper bound between the nodes since $J'\le \sigma$.

We include the nonlinear estimate used for validating the small box. If a perturbation has maximum entry $\rho\le\delta$, then $\int|\Delta K|\le.171\rho$ and $\int|\Delta n_i|\le.171\rho$ for each $i$. For the unperturbed Jacobi equation its kernel $D(s,t)$, starting at $t$ with zero value and derivative one, has
$$
 0<D(s,t)\le s-t,\qquad |D_s(s,t)|<1.31\quad(t<s\le L).
$$
Indeed for $t>0$ use $J(s)J(t)\int_t^s J^{-2}$ for positivity, then concavity and $1-\int_t^s K D$ for the derivative. At $t=0$ use $J/\sigma$. In the integral of $-D\Delta K J_{\rm new}$ one first obtains $|J_{\rm new}|<1.09$ by absorption, then
$$
 |\Delta J|<.35\rho,\qquad |\Delta J'|<.25\rho .
$$
These bounds apply for nonzero perturbations. The first-order remainders use $\Delta J$ in place of $J_{\rm new}$, hence have bounds $.11\rho^2$ and $.079\rho^2$. Positivity persists by the derivative estimate near the pole and the node bounds away from it. For (1) use $\int|n_2-n_1|\le\alpha_1(L)+\alpha_2(L)<4.34$ at the center. Its remainder is at most $(4.34\cdot.11+.342\cdot.35)\rho^2$. For the positions use the tangent angle error $.171\rho$ and the unit circle's second derivative of norm one. The full first-order remainder is therefore bounded by $\rho^2$ in maximum norm.

Take centered differences of the nominal endpoint calculation at $\pm10^{-5}$ in each of the nine directions. The script encloses this matrix $B$ and produces a numerical matrix $Y$ with verified
$$
 \|Y\|_\infty<1140,\qquad \|I-YB\|_\infty<.001 .
$$
Here the matrix norm is the absolute row-sum norm. The remainder just proved bounds each derivative error by $10^{-5}$ for the nominal targets. Allow $10^{-7}$ more for the initial slope error using the same linear variation estimates. Thus $\|I-YF'(0)\|_\infty<.105$. The map $v\mapsto v-YF(v)$ sends the whole cube into its interior since
$$
 1140(1.5\cdot10^{-8}+\delta^2)+.105\delta<.000024 .
$$
The matrix $Y$ is invertible by the product test. Brouwer gives a true zero with strict room for small continuous changes of the endpoint map.

## Whole-arc hull and center checks

Each projected nominal hull has 16 listed points including signs. For every triple of these the code tests the plane sides with exact integer arithmetic after scaling by $10^7$. All noncollinear supporting triples are used. The two hulls are full-dimensional, and the numbers of supporting triples are 20 and 24. Distances to the normalized planes include a $10^{-11}$ allowance. This suffices since the nonzero integer normals and their squared lengths are converted with relative error below $2\cdot10^{-16}$ each, the printed samples have modulus below four, and the normalized dot products have bounded absolute term sums below 30. The script takes 512 equal subintervals within **each** constant piece, testing both one-sided controls at every break. The least signed inward plane distance exceeds $.00425$ at every tested point, including the two actual limiting rim curvatures tested separately. The maximum inward center norm at these nodes is below $1.16146$.

On a constant piece differentiation in (2) gives
$$
 (W,U,G)'=\eta'(k-n)\,(\sin\alpha,-\cos\alpha,-x\sin\alpha+z\cos\alpha).
$$
The speed is below $7.2$ by concavity, the endpoint slopes and $\sqrt{x^2+z^2}\le L$. Thus the maximum additional distance to a tested point is below $.000401$. The change of the pair $(W,U)$ through the control box has norm at most $4\delta$ by the Jacobi variation bounds, $|\Delta k|\le1.65\delta$, $|\Delta\alpha|\le .171\delta$ and $\eta\le1.09$. The plane position vector changes by at most $.312\delta$. Using $|(W,U)|<3.9$ in the Euclidean norm, the full triple changes by less than $10\delta$, with another $10^{-6}$ ample for the endpoint constants. These estimates also hold for the final rim check where the terminal transverse curvatures are fixed in the intervals used by the script.

A point at least $a$ inside every supporting plane has its radius-$a$ ball contained in the nominal hull. Moving each vertex by at most $b$ changes each unit-direction support by at most $b$. Consequently
$$
 .00425-.000401-.0004-.000001-.0032>0
$$
proves strict containment on the entire mirror arcs for the **actual** eight sites. This argument applies to both triples (3). The planar center curves have speed $1-.292n_i$ between zero and one, and the change of each center is at most $(.312+.292\cdot.171)\delta$. The asserted center bound follows.

## Smooth data and genuine strips

Use the actual narrow positive collar at the join and a nonumbilic constant-curvature disk at the pole by the graph construction in the collision proof. In that graph equation take the curvature radius $.300$ and $R=.300+\tau$ with $\tau>0$ sufficiently small, keeping height $H$. This gives room below $1/.292$ for both principal curvatures. First work at fixed small parameters there and shrink the lengths of prescribed end pieces as necessary. Replace the jumps in $k_1,k_2,K$ by short smooth transitions with common convex weights, setting $n_i=K/k_i$. The inequalities
$$
 0<k_i<1/.292,\qquad 0<K<k_i/.292
$$
are preserved. Use the same procedure to match the exact end data, keeping their actual smooth germs. At fixed Jacobi, position and angle data, (2) is affine in $k_i$. Hence the entire hull test persists on the connecting intervals by its strict margins at the two limits. At the pole use $(1,0,0)$, independent of curvature. All profile integrals and endpoint values change uniformly little on the compact cube by continuous dependence and boundedness. The self-map argument therefore supplies a zero again. By uniqueness of the scalar Jacobi and planar initial value problems integrated from either end, the end pieces coincide exactly with the prescribed ones. The full metric $ds^2+J^2du^2$ is smooth also at the pole by its agreement with the prescribed polar metric.

For completeness, the local strips asserted above can be obtained as follows. Near a meridian segment take Fermi coordinates $(s,v)$ for this **intrinsic** metric, $dv^2+A(s,v)^2ds^2$, with $A=1$, $A_v=0$ at $v=0$. Set the meridional and mixed shape components there to $n_i,0$. In the orthonormal frame with first direction parallel to $\partial_s$ the Gauss equation gives the remaining component $k=(K+m^2)/n$. The two Codazzi equations determine the $v$ derivatives of $n,m$ by the $s$ derivatives and the metric connection, as in the waist equations with $A$ in place of $J$. Thus all transverse derivatives are determined recursively, with $n,k$ even and $m$ odd. The frame equations now determine the complete position jet. To see compatibility, differentiate the tangential frame and position equations in $v$. Their residuals solve homogeneous linear equations in the formal series by Gauss and Codazzi and vanish at $v=0$, where the planar tangent, constant transverse direction and normal meet those equations exactly. Hence all three Gram entries of this jet agree with the metric to every order.

These jets can be realized smoothly on a narrow strip. For example, multiply each term of degree $j$ in $v$ by a smooth even cutoff equal to one near zero, supported in such a small interval that its norm through order $j-1$ is below $2^{-j}$ on the compact segment. The sum has the prescribed jets. Local pieces can be blended along $s$ on overlaps because those jets agree. Use the exact end strips near the pole and the positive join. Away from those ends all four arcs are embedded and disjoint by the turn bounds, monotone vertical coordinate and strictly positive horizontal coordinates. The construction of strips here is local and does not require global separation against the old waist.

In the interior of each remaining constant piece there is an exact strip with the same jets, without solving an elliptic Cauchy problem. Take a surface of revolution with radius $\cos(\sqrt K v)/n_i$ in its own meridional arclength $v$ about its circular geodesic, and angle $n_i s$ up to a constant. The axial derivative is chosen with magnitude $\sqrt{1-(\partial_v(\cos(\sqrt K v)/n_i))^2}$, positive on a sufficiently small strip. Place this circle on the selected meridian arc. Its normal curvature is $n_i$, its mixed entry is zero and its Fermi metric is $dv^2+\cos^2(\sqrt K v)\,ds^2$, also the intrinsic Fermi metric by the Jacobi equation. The jet uniqueness just shown permits exact use of this strip on any compact subinterval, with smooth cutoffs near the two ends. The total omitted meridional length can be made arbitrarily short.

The remaining geometric problem is to realize the local strips together with a complete supported disk of the same intrinsic metric. Neither the integral constraints nor the local strips settle the metric in the open sectors.
