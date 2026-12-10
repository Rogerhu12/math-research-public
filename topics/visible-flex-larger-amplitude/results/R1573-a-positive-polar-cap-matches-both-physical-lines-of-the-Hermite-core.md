# A strictly positive finite polar cap matches both lines of the actual Hermite core

Consider the [physical R1567 reference](R1567-a-finite-common-metric-strip-on-the-25-core.md), with $a=\sqrt{10/21}$, $A=13/21$, $T=3/4$,
$$
r_{XX}=2a r_X+(X^2-A)r,\quad r(0)=r_X(0)=1,\quad
w=C e^{-2aX}r_X,\quad f_2=e^{aX-X^2},\quad f_5=Xe^{aX-5X^2/2}.
$$
As in R1567 rescale radius so that $r_{\rm phys}(T)=1$, and normalize $w(-T)=1/\sqrt{15}$. The angular heights are $f_2\cos2q$ and $f_5\sin5q$. Continue this very reference a distance $1/20$ to the left, to $X_b=-4/5$, and write $b=r_{\rm phys}(X_b)$. There is a smooth strictly convex surface of revolution from its genuine pole to $b$ which coincides with this analytic continuation on an open collar of $b$. Its two regular height fields agree with the actual unscaled $f_2,f_5$ there, including their amplitudes and all derivatives. The complete cap has positive elliptic first-order Dirichlet-to-Neumann bounds for every angular frequency and a tame local nonlinear Dirichlet map. The added cap requires no other interval of negative curvature. The original negative pocket of the prescribed middle is retained.

This concerns the radial reference, its two infinitesimal heights and a local elliptic boundary operator. A global finite-amplitude solution would have to match the actual nonlinear normal derivative through the middle and the right end, and establish the size and reach of the complete closed body. The thin-transition existence proof does not supply a quantitatively thick cap.

## Which two slopes can a positive cap accept?

Use $y=\log r_{\rm phys}$, $\kappa=(\log w)_y$ and $k_j=f_{j,y}/f_j$. The radial height equation and its Riccati equation are
$$
 (w f_{j,r})'=(j^2/r)w'f_j,\qquad
 k_{j,y}=k_j-k_j^2+\kappa(j^2-k_j).
$$
An exact pole $w=cr$ has regular $f_j=C_j r^j$. A positive cap has $\kappa>0$ away from its pole. The Riccati interval $1<k_j<j^2$ is forward invariant for $j\ge2$; a nonzero regular mode consequently has no further zero up to the cut.

There is a useful obstruction even for just two given directions. Put $J_j=1-1/k_j$. Then
$$
 (J_j)_y=-J_j+\kappa(1-J_j)[j^2(1-J_j)-1].
$$
At $J_5=(32/25)J_2$, the derivative of $J_5-(32/25)J_2$ is $\kappa(896/25)(J_2-3/4)^2$. The cone $J_5\ge(32/25)J_2$ is forward invariant by comparison, and the regular pole starts strictly inside. Thus two positive real end slopes cannot be chosen independently. This sign restriction does not apply across a region with $\kappa<0$.

For a finite constructive chart, first use a positive jump of $w$ at radius $b\rho$ with ratio $\theta=w_-/w_+\in(0,1)$ and then a constant-$w$ interval to $b$, $0<\rho<1$. These are limit controls. Across the jump the outgoing slope is $u_j=\theta j+(1-\theta)j^2$; integration of $d k/d\log w=j^2-k$ gives the formula. Across the constant-slope stretch $f$ is affine in radius. Hence at the cut
$$
 J_j=\rho(1-1/u_j),\qquad
 \frac{J_5}{J_2}=\frac{1-1/(25-20\theta)}{1-1/(4-2\theta)} .
$$
The ratio increases strictly from $32/25$ to $8/5$ in the open interval. Indeed $u_5=10u_2-15$ and $u_5(u_5-1)-10u_2(u_2-1)=30(3u_2-4)(u_2-2)>0$. Once $\theta$ is fixed, $\rho=J_2/(1-1/u_2)$. The derivative of the two-output map is invertible wherever both parameters are interior.

The cut is deliberately to the left of the turning point $-\sqrt A$. The [rational enclosure](../scripts/r1511-explicit-outer/finite_core_positive_pole.py) gives the following intervals; multiply endpoints by $10^{-12}$.
 
| Quantity at $X_b$ | Integer endpoints |
|---|---|
| $r_X/r$ | 1058599988439, 1058599988440 |
| $k_2=(a+8/5)/(r_X/r)$ | 2163296414464, 2163296414465 |
| $k_5=(a+4-5/4)/(r_X/r)$ | 3249636875978, 3249636875979 |
| $J_5/J_2$ | 1287369539207, 1287369539208 |
| $\theta$ | 42106372863, 42106372864 |
| $\rho$ | 722166958708, 722166958709 |
| $\kappa=(X_b^2-A)/(r_X/r)^2$ | 18696900288, 18696900289 |

The proof of the enclosure sets $t=-X$ and expands $v(t)=r(-t)$ with $v(0)=1,v'(0)=-1$. The coefficients satisfy $(k+1)(k+2)v_{k+2}=v_{k-2}-A v_k-2a(k+1)v_{k+1}$ with missing negative terms zero. On $|t|\le2$ the max-norm first-order system is bounded by $7$ and $|v|\le e^{14}<2^{21}$. Cauchy's coefficient estimate therefore bounds both value and derivative tails by explicit geometric series at $t=4/5$. Positive-radius interval evaluation on eight subintervals verifies $r,r_X>0$ throughout the new continuation. Rational bisection of the strictly increasing ratio gives the remaining intervals. Three original budgets at degrees 48, 64 and 80 and square-root precisions 96, 128 and 160 bits completed; the displayed intervals are shared by the latter two. Native 48508408992/job 149020116175 read all three unchanged rules after its actual 2026-12-10T08:50:18.054086314Z pull of 399cae3b995dbc91b60a03034f514fdf14f8833c. Original artifact 16384272825, 462 B, SHA256 42d88fdf5e444be4e142c672c5b11264cac5f4b13b16164eb31eb97550121aae, holds all three interval returns.

## Smooth matching on real open collars

Shift $y$ so the target cut is $0$. Set $\kappa=1$ through the polar portion. On an interval of width $\delta$ near $\log\rho$ blend this to a small strictly positive constant $\gamma$, adding a nonnegative smooth bump of mass $-\log\theta$ in $dy$. The bump is a fixed unit-mass profile rescaled onto that interval. Retain $\gamma$ on the plateau. Over the last $2\delta$ blend to the actual positive $\kappa_{\rm core}(y)$ and use it exactly on the final collar. All blends have constant germs and positive values. For sufficiently small $\delta$ the latter collar and its blend are within the true positive continuation. The earlier pole segment is exactly parabolic.

In the rescaled jump coordinate the Riccati ODE is $k_s=(-\log\theta)\chi(s)(j^2-k)+O(\delta)$, where $\int\chi=1$. The coefficients, and their first parameter derivatives in coordinates attached to each interval, converge uniformly on compact neighborhoods of the indicated $(\theta,\rho)$. The regular solution and its two parameter derivatives therefore converge to the jump maps. On the remaining segment they converge to the affine-radius propagation as $(\delta,\gamma)\to0$, including its length derivative. This proves local $C^1$ convergence of the full two-output map. Invertibility at the enclosed interior point gives an exact smooth root for all sufficiently small positive $\delta,\gamma$, by stability of a regular zero. Rescale $w$ by one positive constant to match $w_{\rm core}(0)$. This preserves $\kappa$ and the two mode equations. Translate the cap vertically to match its integrated height. Independently normalize each nonzero regular solution, including its sign, to give the exact value of the corresponding core mode at $0$. Its derivative then agrees by the two solved slopes, and uniqueness on the common open collar gives the entire physical germs and all jets. For these data the limiting rise factor $1/\theta>23$ has a genuine extrinsic cost. Put $V(u)=u/\sqrt{1+u^2}$ and let $w_b$ be the actual core slope at the cut. The two ends of the rising layer have slopes tending to $\theta_0w_b$ and $w_b$, since the remaining plateau and terminal blend have vanishing integrated log-slope. Their radial separation is $b\rho_0\delta(1+o(1))$. The meridional principal curvature of the radial graph is $(V(w))_r$. The mean value theorem therefore gives
$
 \liminf_{\delta,\gamma\downarrow0} b\delta\,\|S\|_\infty\ \ge\ [V(w_b)-V(\theta_0w_b)]/\rho_0>0 .
$
Consequently pushing these two specific smoothings to the impulse limit sacrifices reference reach; distributing the required change over a finite physical width is a separate geometric problem.

## A curvature obstruction for every monotone positive cap at this cut

The finite jump is not the only issue. Suppose *any* smooth radial positive cap with a regular parabolic pole, $w'>0$, accepts the prescribed two regular Cauchy lines at this same scaled cut. Then its actual surface-of-revolution reference has maximum meridional curvature greater than $4$. Also $\sup K_g>4$ on the cap; this latter intrinsic conclusion forces a principal curvature of absolute value greater than $2$ in **every** isometric realization of its metric.

Here the physical scale matters. The independent [normalization enclosure](../scripts/r1511-explicit-outer/finite_core_positive_pole_scale.py) uses $b=r(-4/5)/r(3/4)$ and $w_b=15^{-1/2}e^{a/10}r_X(-4/5)/r_X(-3/4)$. The proved intervals have endpoints $(208017231718,208017231719)$ and $(258418235787,258418235788)$ respectively, each divided by $10^{12}$. In particular $b<.21$ and $.25<w_b<.26$. Native 48510571995/job 149027461166, actual pull 09:03:18.353480932Z at f99758a6c55ac200de1ae9a339a5c16c78bbb930, three unchanged rules, artifact 16386271127 (261 B, SHA256 b412c4041def88023066f7ffbda75c0bcfad9c080dd2e88e9df443c05cba097e).

Use $t=\log(w/w_b)\in(-\infty,0]$, $x=J_2$, $u=3/4-x$, and $P=J_5/J_2-32/25$. The invariant intervals above give $0<x\le3/4$, $u,P\ge0$. Division of the two equations for $J_j$ by $\kappa$ gives the exact system
$
 \begin{split}
 u_t&=x/\kappa-u(1+4u),\\
 P_t&=\{35.84u^2-[.75+48u-60u^2]P+25x^2P^2\}/x .
 \end{split}
$
At a genuine pole $u$ tends to $1/4$. Write $\nu=w/\sqrt{1+w^2}$. If the meridional curvature $\nu_r$ is at most $4$, then
$
 \kappa^{-1}=\nu(1-\nu^2)/(r\nu_r)>(.225/.84)e^t .
$
Alternatively, if $K_g\le4$ on the cap, then $K_g=\kappa\nu^2(1-\nu^2)/r^2$ gives
$
 \kappa^{-1}\ge
 \frac{w_b^2}{4b^2(1+w_b^2)^2}\,e^{2t}>.310 e^{2t}.
$
Whenever $\kappa^{-1}\ge B e^{pt}$ and $u\le.04$, the first equation gives $u_t\ge .71B e^{pt}-1.16u$. Thus the lower barrier $\min(.04,.71B e^{pt}/(p+1.16))$ holds up to the cut. It starts below the pole value; on the exponential branch its derivative is bounded above by the right side of the differential inequality, and at the constant branch the same right side is nonnegative. For both $(p,B)=(1,.225/.84)$ and $(2,.310)$ this proves $u\ge.04$ on $[-.25,0]$ (use $e^{-.5}>.6$).

On this interval, while $0\le P\le.0074$, the second equation has numerator greater than $.037$: the lower polynomial $35.84u^2-.0074(.75+48u-60u^2)$ is increasing for $u\ge.04$ and exceeds $.037$ there; the coefficient in parentheses is positive for $0\le u\le.75$. Hence $P_t>.049$. The interval lasts $1/4$, so $P(0)>.0074$ whether it began above this level or first crosses it inside the interval. The actual cut has $P(0)<.007370$ by the table. Both proposed curvature bounds are impossible.

The meridional conclusion concerns the reference and its sufficiently close $C^2$ realizations. For example, if its closed initial body also has an actual horizontal flat circle of radius at least $1$ and aims at reach $\ge D_0/10$, the interior-ball diameter bound of R1569 would force $D_0\ge2.5$ and all principal curvatures $\le4$, so that reference cannot qualify. A distant isometric embedding retains the $K_g$ conclusion; its extrinsic curvature need not agree with that of the rotational graph. Neither argument applies automatically to a new radial core, a signed additional pocket, or a cap with different Cauchy lines.

## The actual finite polar boundary operator

The radial reference is a smooth graph $z_0$ with $z_{0,r}=w$, $w/r>0$ and $w'>0$ on the cap, including the common positive limits at its regular pole. For $z$ close to $z_0$ set $h=g-dz^2$ on the fixed disk and require its Gaussian curvature density to vanish. In the Euclidean $xy$ coordinates of the reference projection $h_0=I$. The derivative of the negative curvature density in direction $v$ is $\operatorname{cof}(D^2z_0):D^2v$, by the linearized curvature formula applied to $-dz_0\otimes dv-dv\otimes dz_0$. It is elliptic uniformly on this compact disk. The full equation is second order in $z$, by the Darboux identity, and has no zeroth-order dependence. Its nearby linearizations remain uniformly elliptic. The linear Dirichlet problem with zero trace is invertible by the maximum principle and elliptic Dirichlet regularity. The implicit function theorem gives the unique nearby smooth solution for small smooth Dirichlet perturbations (small in a fixed low Hölder norm). Near the reference, the projection is a positive metric; this Dirichlet response addresses its local flatness equation.

More explicitly, the radial energy for the $j$th mode, with trace one at $y=0$, is
$$
 {\cal E}_j(v)=\int_{-\infty}^0 W(y)(|v_y|^2+j^2\kappa(y)|v|^2)\,dy,\qquad W=w/r.
$$
Its minimum equals $(w(b)/b) k_j(0)$ by integration by parts. Both weights $W,\kappa$ are uniformly bounded above and away from zero, since $w=cr$ near the pole. Completing the square in the unweighted energy gives a lower bound $j\min W\min(1,\min\kappa)$; the trial $e^{jy}$ gives an upper bound $j\max W\max(1,\max\kappa)$. The harmonic $j=0$ trace has zero flux. For the exact parabolic core the ordinary outward derivative has multiplier $j/r$; a further open parabolic buffer therefore exactly continues the regular power rather than introducing a free Robin slope. On any finite physical cut use the same value and conormal convention on both sides, with opposite outgoing normals for transmission.

For the nonlinear Dirichlet response the trace map $z|_{\partial}\mapsto\partial_n z|_{\partial}$ has differential given by the Dirichlet solution of that actual linearization followed by one normal derivative. In fixed disk norms it is an order-one tame map. For clarity, solve first in $C^{2,\alpha}$, $0<\alpha<1$. Higher linear estimates follow by differentiating the second-order equation with the elliptic Dirichlet estimate, after lifting boundary values on a fixed smooth collar. The coefficients are smooth functions of the fixed metric, $Dz$ and $D^2z$ while $h$ stays positive and ellipticity has its fixed lower bound. Hölder product estimates give, for any integer $s\ge2$, a bound by $C_s(\|\phi\|_{C^{s+2,\alpha}}+(1+\|z\|_{C^{s+2,\alpha}})\|\phi\|_{C^{2,\alpha}})$ for the boundary derivative in $C^{s+1,\alpha}$; constants depend on the fixed cap and a bounded low norm. The difference equation for two Dirichlet operators uses the coefficient difference times the already controlled solution, giving continuous dependence in base norm and the same tame estimate at higher orders. This supplies the genuine positive-side boundary response. It does not control a characteristic return on the remaining negative-curvature regions, the inverse at the outer flat end, or solvability of the full nonlinear transmission equation.

Earlier [R1555](R1555-regular-polar-caps-with-prescribed-finite-angular-data.md) concerns flexible finite-mode pole transfers. The exact positive-sign constraint, this fixed finite Hermite cut, the two explicit controls and its physical elliptic boundary operator are what permit the present conclusion without any new negative component.
