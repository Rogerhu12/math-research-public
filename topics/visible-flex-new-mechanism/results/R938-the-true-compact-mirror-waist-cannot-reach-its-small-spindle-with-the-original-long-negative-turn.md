# The two-mirror compact waist cannot reach its prescribed small spindle at the target thickness

Let $g=dt^2+p(t)^2du^2$ be the [compact radial material with bridge length 1.83](R938-a-small-round-polar-metric-with-a-physical-two-axis-bridge-of-common-length.md), with the real near-stadium waist of minimum curvature $0.30$, maximum curvature $25/8$, height $h=0.01$, and centered long-axis half-width $A>1.36$. The coordinate $t$ starts at its upper waist seam. The spindle interface is at $t=1.93$. Fix the physical spindle orientation and label registration of the compact design, allowing its full extrinsic box $0.19\le\sigma\le0.23$, $1.14\le H\le1.17$.

**A closed $C^2$ two-mirror isometric realization with this physical waist and single disk cannot have reach at least one tenth its own diameter.** One reflection fixing the labelled long-axis meridian suffices. The realization may freely choose its entire intervening surface, including its first 0.10 after the waist. The proof needs neither uniqueness of a mixed-type Cauchy problem nor the numerical fits.

## A signed length bound for any space geodesic

Let a unit-speed space curve $Y$ have curvature norm at most $k$. For a unit vector $w$, write $\alpha=\angle(Y'(0),w)$. Its tangent travels at speed at most $k$ on the unit sphere. Consequently $Y'(s)\cdot w\le\cos(\max\{\alpha-ks,0\})$. Given a lower bound $a\le\alpha$ and length $L\ge a/k$, integration gives
$
 (Y(L)-Y(0))\cdot w\le L-\frac{a-\sin a}{k}.                 \tag{1}
$
The bound is genuinely three-dimensional. For a unit-speed geodesic on a $C^2$ surface of reach $\rho$, the acceleration norm is its absolute normal curvature, bounded by $1/\rho$. The curvature bound follows also by taking the tangent limit of the normal-ball inequality. Here $D\ge2A>2.72$, so the target reach would imply the uniform upper bound $k=3.677>10/2.72$.

## Applying the mirror and the sign of Gauss curvature

On $u=0$ the reflection in the long vertical mirror plane fixes the material meridian. It negates its circumferential unit vector $e=X_u/p$ and preserves $T=X_t$ and the chosen inward normal $N=T\times e$. Hence $m=\mathrm{II}(e,T)=0$. Orient the initial circumferential vector as $(0,1,0)$ at the positive long-axis tip; continuity fixes this vector there along the mirror meridian. Write
$
 T=(\sin\theta,0,\cos\theta),\qquad N=(-\cos\theta,0,\sin\theta),\qquad \theta(0)=0.
$
Radial parameter lines are intrinsic unit geodesics, so $T_t=nN$ gives $\theta'=-n$. The material has $p''>0$ on $0<t<0.48$, including across the original $t=0.10$ seam. Thus $K=-p''/p<0$. At the waist $\ell=25/8>0$. The identity $\ell n=K$ and continuity imply $\ell>0$, $n<0$ on this entire open interval. It follows that $0\le\theta(t)\le kt\le3.677(0.48)<\pi$. This uses only continuous second forms. In particular $T_x\ge0$, so at $t=0.48$ we have
$
 X_x>1.36,\qquad X_z\le0.01+0.48=0.49,\qquad T_x\ge0 .
$
No positive lower bound on $\ell$ at the outgoing zero-curvature transition is needed.

At the prescribed spindle rim, put $r=0.10$, $s=(1+\sigma)^{-1/2}<1$. The very same long-axis label has
$
 X_x=\int_0^r\sqrt{1-s^2\sin^2 q}\,dq\le0.10,\qquad
 X_z=H-s(1-\cos r)>1.14-r^2/2=1.135.
$
Choose $w=(-\sqrt3/2,0,1/2)$. At $t=0.48$, $w\cdot T\le1/2$, so $a=\pi/3$ is a lower bound on its angular distance from $w$. The required remaining displacement has
$
 w\cdot\Delta X>(\sqrt3/2)(1.26)+(1.135-0.49)/2>1.413 .
$
The remaining length is exactly $1.93-0.48=1.45$. Equation (1) bounds its projected displacement by
$
 1.45-(\pi/3-\sqrt3/2)/3.677<1.402.
$
For these strict bounds one may use $1.732<\sqrt3<1.733$ and $3.1415<\pi<3.142$. This contradiction establishes the claim. The proof also works whenever the same two signed coordinate and initial-tangent bounds hold, regardless of subsequent mirror properties.

## A horizontal bound for candidates retaining the explicit high-curvature fan

There is a second direct test if the actual developed high-axis fan is prescribed through the first negative and flat portions. On the negative portion the half-width of the input high constant-curvature arc is greater than 0.348. Its inward characteristic loss up to $t=0.48$ is bounded by
$
 \int_0^{.48}\frac{\sqrt{p''/p}}{\sqrt{(25/8)^2-p'^2}}\,dt
 \le \frac{\sqrt{.48\cdot.15}}{\sqrt{(25/8)^2-.15^2}}<.087 .
$
Here $p\ge1$, $0\le p'\le.15$ and Cauchy–Schwarz uses $\int p''=.15$. On the retained circular sector the position formula has horizontal coordinate $A+(p-1)/(25/8)$ and high-axis tangent component $T_x=p'/(25/8)$. The first flat portion has width $x_->.05$ in the fixed compact material. Its circular sector's straight meridional rulings continue at fixed material angles. At $t=.53$, $X_x>1.36$ and $T_x=.048$. Taking $w=(-1,0,0)$, $a=\pi/2$ in (1) for the remaining length 1.40 yields a horizontal displacement at most $1.40-(\pi/2-1)/3.677<1.246$, whereas the disk requires more than 1.26. This version binds any further three-dimensional completion of that prescribed physical patch.

The earlier two-axis construction solved the clamped planar position, tangent, length and curvature interpolation problem. Its high-axis interpolant began to turn inward on an interval where the actual mirror metric requires the geodesic to turn outward. It therefore survives as a construction of individual connecting curves. The fixed positive polar end and its [outer-rim determination](R938-the-single-positioned-spindle-forces-the-full-rim-of-the-shortened-middle.md) also survive. The obstruction acts on their simultaneous completion through this particular long negative prefix. It supplies a quantitative signed-direction test for altered prefixes, pole placements, and waist choices.


## Corollary for the subsequently budgeted physical waist

The same exclusion applies to the replacement $R=299/1000$, $b=11/40$ on this unchanged meridian and the same spindle box, whenever the labelled long meridian remains in its vertical reflection plane. Indeed its true initial circumferential curvature is $1/R>0$, and the [one-kink estimate](R938-the-constant-low-sector-selects-a-macro-waist-for-the-actual-compact-meridian.md) gives

$$
A\ge \frac{299}{1000}+\left(\frac{40}{11}-\frac{299}{1000}\right)\left(.3299-\frac{.3299^3}{6}\right)-\left(\frac{1000}{299}-\frac{11}{40}\right)\frac{.04^2}{2}>1.37>1.36.
$$

All the inequalities in the signed mirror proof therefore still hold, using the same conservative $k=3.677$. In particular this excludes the exact target of the full Cartesian correction which preserves both coordinate reflection symmetries, even though it frees the old first $0.10$ of the shoulder. Passing the constant-sector curvature budget alone does not evade this complete negative-prefix obstruction. Its initial finite nonisometric maps can still be retained as numerical starting positions for a genuinely altered material or polar placement; they are not a sequence establishing this excluded exact target.
