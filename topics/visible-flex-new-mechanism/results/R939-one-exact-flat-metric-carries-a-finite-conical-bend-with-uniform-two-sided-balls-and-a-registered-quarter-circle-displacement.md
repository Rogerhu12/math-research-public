# One exact flat metric carries a finite conical bend with uniform two-sided balls and a registered quarter-circle displacement

## Proven result

On the closed annulus $49/50\leq\rho\leq61/50$, $u\in\mathbb R/(2\pi\mathbb Z)$, there is a smooth family of embedded conical bands with the fixed first fundamental form
$$
 d\rho^2+\frac{81}{100}\rho^2\,du^2 .
$$
At every time each surface point supports both ordered normal balls of radius $.4170$ against every other point of the band. Any rigid alignment of the initial and final bands leaves at least one of four prescribed outer marks farther than $.29204$ from its initial position. The shape changes across the entire band. The initial and final open cones have no congruent open patches. This component result leaves the cross-pairs with the caps and the metric on the two curved joining annuli to be paid on a closed sphere.

## Construction

Let $0\le e\le3/10$, $\theta(t)=c+e\cos2t$, $\gamma(t)=(\sin\theta(t)\cos t,\sin\theta(t)\sin t,-\cos\theta(t))$ and $V=(\sin^2\theta+(\theta')^2)^{1/2}$. Choose $c=c(e)$ to make the mean of $V$ equal to $9/10$. The mean is strictly increasing in $c$ wherever $0<c-e\le c+e<\pi/2$, because $V_c=\sin\theta\cos\theta/V>0$. The interval calculation below supplies opposite strict signs for each of forty closed subintervals of $e$. Thus the unique roots join smoothly on the whole interval. Put $u=(10/9)\int_0^t V$. This lift increases by $2\pi$ in one turn. The map $X_e=\rho\gamma(t_e(u))$ has the asserted metric since $\gamma\perp\gamma_t$. Arbitrary time-dependent spatial translations and rotations preserve the component conclusions.

The symmetries across the two coordinate meridians make all four quarter-period lengths equal. For $u=0,\pi/2,\pi,3\pi/2$ the original $t$ has those exact same values. The alternating average of their positions vanishes when $e=0$. At positive $e$ its norm is $\rho\sin c\sin e$. Rigid translation cancels and an orthogonal transformation preserves this norm, so the maximum of the four displacements is at least that value. At the outer radius the endpoint value exceeds $.29204$. At each interior $\rho$ its lower bound scales by $\rho/(61/50)$.

The only straight generators of a circular cone on a regular open patch are its null-curvature rulings. The same statement holds on any physically congruent patch. On the terminal cone the radial direction is in the kernel of the second fundamental form everywhere. On a congruent patch the kernel has dimension one, so the common generators identify the two apices as intersections of their extended lines. A congruent spherical generating arc would then lie in a plane. Analytic continuation forces the terminal generating curve to lie in that plane everywhere. Its diametrically opposite point pairs on the two horizontal axes have independent horizontal difference vectors and distinct vertical midpoints. No plane contains all four. This also rules out zero Hausdorff distance of the two complete compact bands after minimization over rigid motions, since translations in a minimizing sequence are bounded.

## Signed ball calculation including the angular diagonal

Let $s$ be the source bearing, let $\delta=t-s$, and write $S_s=\sin\theta(s)$, $C_s=\cos\theta(s)$ and $S_t=\sin\theta(t)$. In the horizontal polar frame put $E_\theta=(C_s e_r,S_s)$ and $N=(S_sE_\theta-Pe_\phi)/V_s$, $P=-2e\sin2s$. Define
$$
 L=-2e\sin(2s+\delta),\quad y=L\sin\delta,\quad
 B=-2e\big[(1+\cos\delta)\cos2s-\sin\delta\sin2s\big].
$$
Here $y=\theta(t)-\theta(s)$ and $B(1-\cos\delta)=y-P\sin\delta$. Put $f=\operatorname{sinc}(y/2)$, $h=(\sin y-y)/y^3$ with value $-1/6$ at zero. The signed quotient, extended continuously to the diagonal, equals
$$
\frac{N(s)\cdot\gamma(t)}{1-\gamma(s)\cdot\gamma(t)}
=
\frac{S_s\{B+L^3\sin\delta(1+\cos\delta)h-C_sS_t\}
-P L(1+\cos\delta)\cos(\theta(s)+y/2) f}
{V_s\{S_s S_t+L^2(1+\cos\delta)f^2/2\}} .
$$
Indeed $E_\theta\cdot\gamma(t)=\sin y-C_sS_t(1-\cos\delta)$, $e_\phi\cdot\gamma(t)=S_t\sin\delta$, and $S_t-S_s=y\cos(\theta(s)+y/2)f$. The corresponding denominator before cancellation is $1-\cos y+S_sS_t(1-\cos\delta)$. The displayed expression removes $1-\cos\delta$ algebraically from both numerator and denominator. Reflection and half-period rotation reduce $s$ to $[0,\pi/2]$ while retaining all $\delta\in[-\pi,\pi]$.

For two physical radii $\rho,\rho'$ the squared chord is $(\rho-\rho')^2+2\rho\rho'(1-\gamma_s\cdot\gamma_t)$ and the normal projection has absolute value $\rho'|N_s\cdot\gamma_t|$. The bound on the absolute quotient implies $2r|N_s\cdot(X_t-X_s)|<|X_t-X_s|^2$ for distinct points when $r<\rho_{\min}/\sup|\text{quotient}|$. Radial pairs have zero normal projection. The tangential limit also bounds both true principal curvatures.

## Reproducible interval certificate

The [standalone interval computation](../scripts/r939_enclose_every_time_and_both_normal_ball_orders_of_a_finitely_bending_cone_with_one_exact_spherical_length.mjs) accepts no stored geometry or old solver output. Run its exported function with the default arguments, for example from the scripts directory using `node --input-type=module -e "import {certificate} from './r939_enclose_every_time_and_both_normal_ball_orders_of_a_finitely_bending_cone_with_one_exact_spherical_length.mjs'; console.log(JSON.stringify(certificate()))"`. Its source has blob `c092493c659b2fc76d093d3ff4a6b32d8d996769`.

The forty implicit-root enclosures use a 128-point periodic midpoint rule with its global second-derivative remainder. On the checked chart $V>\sin(.5)$ and, with $w=(\sin\theta,\theta')$, $|V''|\le |w''|+|w'|^2/\min V<13$. Floating circle-length roots only propose a bracket. Both signs use interval operations. The trigonometric enclosure reduces its central argument to $|z|<.8$, applies Taylor bounds and extends to the entire input interval by the unit Lipschitz bound. The rational bound $3.14159265358978<\pi<3.14159265358981$ follows, for example, from Machin's formula and twelve terms of the two alternating arctangent series. Positive square roots have their returned endpoints checked by outward squaring.

The full run returned 17444 accepted angular rectangles over the forty time strips, maximum additional subdivision depth eight, and an absolute quotient upper value 2.34991487268556. It returned the uniform radius lower value .4170363834838016 and outer four-mark lower value .2920493913381567. The last amplitude's interval for $c$ lies within $[.94780,.95782]$. None of these conclusions uses interpolation in time between independently checked poses.
