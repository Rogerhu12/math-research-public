# Closed spherical directrices on the complete affine band and both ordered normal balls

Keep the complete [half-disk material](R938-the-half-radius-disk-a-wider-wall-and-both-interior-ball-budgets.md). Its middle component extends from $s_L=a+1.25$ to $s_R=a+2.75$. Write $u=d'<0$ there, $.35<|u|<.40$, and $r(s)=d(s)/|u|=r_L-(s-s_L)$. The source estimates give $d(s_L)>1.545$ and hence $r_R=r_L-1.5>2.36$. We use the full spherical cone principle of [R897](R897-an-exact-oblique-cone-annulus-and-a-movable-common-metric-bridge.md) and the whole-annulus computations in [R884](R884-a-full-marked-cone-transfer-and-two-complete-shoulders.md). Here the apex is free, the source radius and angle of the macroscopic marker are free, and both ending material circles have their own specified hard completion lengths.

## Closed noncircular inputs and actual two-jets

For $|\epsilon|\le1/1024$ set $\alpha(t)=A+\epsilon\cos(2t)$ and
$$
 \gamma(t)=(\sin\alpha(t)\cos t,\sin\alpha(t)\sin t,\cos\alpha(t)).
$$
The spherical speed is $v=(\alpha'^2+\sin^2\alpha)^{1/2}$. There is a unique $A\in(.20,.55)$ for which the mean speed is $|u|$. At the lower endpoint $v<.203$, at the upper endpoint $v>\sin(.548)>.50$, and $\partial_A v=\sin\alpha\cos\alpha/v>0$ in this interval. The polar graph is smooth, regular and simple. The exact positive material map $p(t)=|u|^{-1}\int_0^t v$ is a degree-one circle diffeomorphism. Its inverse gives a unit spherical field $\Gamma(p)$ with $|\Gamma_p|=|u|$. Beyond this example one may use any smooth finite Fourier perturbation of $A$ staying in $(0,\pi/2)$ on a bracket with opposite signs of the length residual. Then the same monotonicity proves the unique length multiplier on that bracket.

Given the marker $W$ in its true source pose, a chosen $s_*\in[s_L,s_R]$, angle $p_*$, and unit orthogonal pair $T,n$, set $V=n\times T$. Orient the initial spherical frame by a rigid rotation so that $\Gamma(0)=T$, $\Gamma_p(0)=uV$. Put $C=W+r(s_*)T$ and set
$$
 X(s,p)=C-r(s)\Gamma(p-p_*).
$$
The same map gives the complete six traces $X,\Gamma,-r\Gamma_p,0,\Gamma_p,-r\Gamma_{pp}$. In particular its normal at the marker is $T\times V=n$ and its three Gram coefficients are exactly $1,0,d^2$ on the entire annulus. It is embedded: distinct $s$ give distinct distances to $C$ and the simple spherical directrix separates distinct angular labels at each $s$. For a general raw angle, its only nonzero principal curvature in absolute value is $|\det(\gamma,\gamma',\gamma'')|/(r|\gamma'|^3)$.

## All pairs within the full cone for the specified small perturbation

For the displayed two-harmonic examples both ordered open tangent balls of radius $.405$ at every point avoid every other point of the cone annulus. This concerns the actual position, includes both boundary circles and permits every angular and radial separation. In proving the claim one may use the unnormalized angle $t$ since the final material registration is a diffeomorphism.

Let $n(t)$ denote either unit conical normal perpendicular to $\gamma(t)$ and $\gamma'(t)$. For $\gamma_2=\gamma(t_2)$ and $\gamma_1=\gamma(t_1)$,
$$
 |r_2\gamma_2-r_1\gamma_1|^2=(r_2-r_1)^2+r_1r_2|\gamma_2-\gamma_1|^2 .
$$
The source normal projection in absolute value is $r_2|n_1\cdot(\gamma_2-\gamma_1)|$. It suffices to show $2(.405)|n_1\cdot(\gamma_2-\gamma_1)|\le2.36|\gamma_2-\gamma_1|^2$. This criterion applies in either order. If $t_1=t_2$ the normal projection is zero.

Write $e=|\epsilon|$. The length equation implies $|\sin A-|u||\le3e$, by $|\alpha'|\le2e$, $|\sin\alpha-\sin A|\le e$, and $\sin\alpha\le v\le\sin\alpha+|\alpha'|$. Hence $\sin\alpha>.345$. Differentiating the spherical formula using the radial and tangential horizontal frame yields
$$
 |\gamma''|\le|\alpha''|+|\alpha'|^2+2|\alpha'|+\sin\alpha<.42 .
$$
For principal angular difference $0<|\Delta|\le1$, integration twice gives $|n_1\cdot(\gamma_2-\gamma_1)|\le.42\Delta^2/2$. The horizontal difference contributes at least $4(.345)^2\sin^2(\Delta/2)>.91(.345)^2\Delta^2$. Since $.405(.42)<2.36(.91)(.345)^2$, the assertion holds.

For $1\le|\Delta|\le\pi$ use the unperturbed circle $\gamma_0$ at the same $A$, with its consistent unit normal $n_0$. Its chord length $c=2\sin A|\sin(\Delta/2)|$ exceeds $.32$, and $2|n_0\cdot\Delta\gamma_0|=\cot A\,c^2$. Point and raw velocity perturbations are bounded by $e$ and $3e$, respectively. Normalizing the tangents changes them by at most $6e/\sin A$; the source normal from the cross product therefore changes by at most $20e$. Thus
$$
 \frac{2(.405)|n_1\cdot\Delta\gamma|}{c^2}
 \le .405\cot A+.81(20e/.32+2e/.32^2)<1.28 ,
 \qquad
 \frac{2.36|\Delta\gamma|^2}{c^2}\ge2.36(1-2e/.32)^2>2.32 .
$$
The two ranges cover the full angular period. The estimate supplies only within-annulus balls. The joins to each physical wing and to the entire hard body still require separate comparisons.

## Two real wings and a finite whole-surface input

The repeated exact marker radius in an earlier small plane patch was a search choice; the exterior hard-region search did not fix its source radius. For each new placement there are immediate tests at $p_*$:
$$
 |W-(s_*-s_L)T-A(p_*)|\le1.25\sqrt{1+\eta_s},\quad
 |W+(s_R-s_*)T-B(p_*)|\le\sqrt{1+\eta_s}.
$$
Here $A(p)$ is the true Enneper opening and $B(p)$ the true outer planar opening. Moreover **every** $B(p)$ must have distance to $C$ in $[r_R-\sqrt{1+\eta_s},r_R+\sqrt{1+\eta_s}]$. The test for this complete circle uses its actual radius, the horizontal norm of $C$, and the height of $C$. Once the direction curve has been selected, measure every sampled end angle, both full rim loops, the minimum distance from the opposing witness to every sampled radial cone generator (exactly minimizing in $r$), curvature, and the hard sphere offsets. A failed sampled input or unsuccessful search over finitely many shapes does not exhaust all spherical directrices.

The computational family also includes larger Fourier perturbations. For its actual finite material clock, periodic cubic Hermite interpolation $h$ of the raw speed uses the value and derivative at its nodes. Positivity is checked at all endpoints and the real polynomial critical points, and $A$ solves the mean of this finite clock. Its own polynomial primitive is inverted to roundoff. Thus $t_p=\langle h\rangle/h(t)$ and $t_{pp}=-h'(t)t_p^2/h(t)$ are derivatives of the same finite field. Its angular metric ratio is $(|\gamma'|\langle h\rangle/(|u|h))^2$ and is measured directly. The elementary same-cone ball result above applies to the stated small two-harmonic family in its ideal arclength coordinates; the finite monotone change of angular coordinates preserves the physical image of each particular directrix. Larger numerical shapes are assessed at their own parameters.

For the new complete spatial field both open hard pieces remain their true physical two-jets. On each free wing a smooth cutoff joins the conical extension to the prior physical field, equals one through the entire affine component, and vanishes before the hard opening. The new spatial increments are multiplied by the complementary cutoff, preserving the complete conical band while all three Cartesian components may change in both wings. The spatial inputs come from the [actual matched-collar run](https://github.com/Rogerhu12/math-research-public/actions/runs/46427213018). Every candidate is assessed with the two full working grids, an independent grid for selected steps, ordered whole-shell contact, all-time sampled moving/stationary pairs and the current phase-zero diameter. Previously measured hard boxes and the prior mesh diameters do not set the new body's diameter.
