# Full two-sided reach of the exact R327 constant-$\mu$ extension and its original two arms

For the exact bordered family of [the constant-$\mu$ continuation](2026-11-29-3f95-strong-exact-monotone-mu-coast.md), the reach of the entire actual surface, both real outer rims included and with the two original complete R327 arms inserted, is at least $.115$ at every phase. Its own tight initial diameter is at most $3.759$. Thus on this bordered family the normalized reach exceeds $.03059$, the held Hausdorff amplitude exceeds $.20573$, and the reflected-Euclidean-quotient amplitude exceeds $.06079$. The unchanged material hold has diameter $>1.45957$. The free rims still require physical end caps before this can provide the closed object of the topic.

## Short chords within either actual outer collar

Work at a fixed phase after removing its common rigid motion. For the exact upper collar write $X=(\gamma(u),c+x)+(D_{xy},-\epsilon_z)$, $0\le x\le.42$. The preceding proof gives $|D_{xy}|<.14416$. At each radius $p=f'(x)$ the axial tilt gives $X_{x,z}\ge\sqrt{1-(p/k_0)^2}$, $k_0=.61699$. Consequently
$$
 0\le\epsilon_z(x)\le\frac{\int_0^x f'(t)^2dt}
 {k_0^2[1+\sqrt{1-(f'(x)/k_0)^2}]} .
$$
On $[0,a]$ the integral equals $a p_a^2/7$ at $a=.11$. On the additional length $y$ the convex positive $p=f'$ lies below its secant, so the remaining integral is at most $y(p_a^2+p_a p+p^2)/3$. Thus $\epsilon_z<.05253$ throughout; at $x=.235$, $\epsilon_z<.00411$, $|D_{xy}|<.032$, $f<1.020$. The latter two estimates apply on the whole interval up to that radius.

Fix any spatial chord $\delta<.230$ of the actual upper collar; use magnitudes $\delta_h,\delta_z$ of its horizontal and vertical components. Its bare-curve chord has length $d\le\delta_h+.28832<.51832$. For $d>0$ take the smaller-normal-angle bare arc, of length $s$, turning angle $\theta\le\pi$. First, because $|\gamma|\ge h>.854$, the smaller angle between endpoint radius vectors is less than $.620$ by $2(.854)\sin(.310)>.51832$. The angle between radius and outward normal at either endpoint is at most $\arctan(|h'|/h)<.477$. Hence $\theta/2<.787$. Project onto the tangent direction at the middle of this normal-angle interval; this gives $s\cos(\theta/2)\le d$ and hence $s<.75$. The zero chord uses the zero arc.

A sharper length estimate uses the actual nonconstant material curvature of R327. Its period in arclength is $P=2\pi/3$ with total turn $P$ per period. Since $\kappa_\gamma-k_0\ge0$ throughout and $s<P$, any interval of length $s$ has excess curvature integral at most $P(1-k_0)<.804$. Therefore $\theta<.617s+.804$. Put $K_0=4.592$ and $\alpha=\theta/2$. A second projection onto the same tangent gives
$$
 d\ \ge\ s\cos\alpha +\frac{2(\sin\alpha-\alpha\cos\alpha)}{K_0}
 =:J(s,\alpha).
$$
Indeed the projected tangent is $\cos v\ge\cos\alpha$ at normal-angle offset $v\in[-\alpha,\alpha]$ and $ds/dv=1/\kappa_\gamma\ge1/K_0$. Integrate the excess $\cos v-\cos\alpha$ against this lower bound. If $s\ge.60$ then $\alpha<.636$ from $s<.75$, while $J(.60,\alpha)$ decreases out to $.636$ because its derivative is $\sin\alpha(2\alpha/K_0-.60)$. Thus $d\ge J(.60,.636)>.518546716264$, a contradiction. Now $s<.60$ implies $\alpha<.590$, and $J(s,\alpha)/s\ge J(.60,\alpha)/.60\ge J(.60,.590)/.60>.878927048324>1/1.14$. We have shown $s\le1.14d$ on the entire distance range.

The straight material path in $(x,u)$ with this angular lift has length at most
$\sqrt{|\Delta x|^2+(1.089s)^2}$ because $f<1.089$. Using $|\Delta x|\le\delta_z+.05253$, $s\le1.14(\delta_h+.28832)$ and $L=1.089(1.14)$ gives a bound
$$
 L(.230)+\sqrt{.05253^2+(L\,.28832)^2}<.648<\pi/4.703 .
$$
Extend the purely intrinsic upper collar below $x=0$ by $f=1$ and above the outer edge by a positive increasing $C^1$ continuation of $f$ to infinity. It is complete. A minimum-length connecting geodesic cannot leave it through either original boundary and return: where $x>.42$, $x''=ff'u'^2\ge0$; where $x<0$, $x''=0$. This supplies a curve of the indicated length with spatial curvature at most $4.703$ on the true upper collar. Reflection does the same for the lower one. R331 §1's short-geodesic projection criterion with radius $1/4.703$ gives the ordered normal-cone ball inequality for either endpoint and hence also with the smaller radius $.115$. An artificial inlet boundary here can only enlarge the cone relative to a smooth central joint.

## Chords between the central belt and either collar

Retain the two original flat disks provisionally. For an upper-collar endpoint within $.230$ of the central belt, one has $x<.235$: at $.235$ the height lower bound is $c+.235-.00411>c+.230$, and $X_{x,z}>.54$ everywhere. Write $h=z$ on the central part and $h=c+x$ on the upper collar. The bare chord then obeys $d\le\delta_h+.05175$ by R327's central horizontal displacement $<.01975$ and the just-proved $.032$ collar bound. Also $|\Delta h|\le\delta_z+.00411$.

Here $d<.28175$. For the minor-normal-angle arc the same projection gives $2\sin\alpha/K_0\le d$. Hence $s\le d/\sqrt{1-(K_0d/2)^2}<\pi/K_0$. Projecting instead on the arclength-midpoint tangent gives $d\ge 2\sin(K_0 s/2)/K_0$. On this smaller interval $\arcsin t\le1.10t$ for $t=K_0d/2$; one may use $\sin(1.10t)\ge1.10t-(1.10t)^3/6\ge t$. Thus $s\le1.10 d$. On the central charts the true metric is dominated by $1.095^2(dh^2+du^2)$ by R331 §3; the collar segment in this trial has $f<1.020$. Interpolating material $h,u$ linearly gives a true trial path of length at most
$$
 1.095\,[1.10(.230)+\sqrt{.00411^2+(1.10\cdot.05175)^2}]
 <.340<\pi/8.65 .
$$
As in R331, extend both outer intrinsic ends of the whole unperforated mother with $f'>0$. A shortest connecting geodesic on the complete extension stays in the actual mother by the radial maximum principle. The whole mother's curvature is bounded by $\max(8.65,4.703)=8.65$. Thus R331 §1 with $1/8.65>.115$ gives the ordered ball inequality including the possible outer conormal. Chords of two central points have their original R327/R331 ordered inequalities. Opposite collar points have vertical separation at least $.700$. Any chord of length at least $.230$ satisfies the radius-$.115$ ball inequality by Cauchy–Schwarz. This exhausts all pairs on the actual unperforated mother, ruling out two nearest points at smaller distance.

## Restoring the genuine arms

For the two unchanged R327 shoulders and arms, both open radius-$.115$ tangent balls at an arm point lie in $|z|<.348$ whereas all new exterior points have $|z|\ge c=.350$. For a hypothetical double nearest pair at distance less than $.115$, the arm–central and arm–arm cases are already paid by R327. A new collar point and an arm point cannot share such a center since the closed smaller arm ball, apart from the tangency point, lies inside its open tangent ball. If both points are retained mother points, their normal-cone directions toward the center are valid on the unperforated mother, including a genuine rim or a glued common tangent plane. Its ordered balls just proved exclude this last case. All estimates are invariant under the prescribed angular phase with its actual rigid motion.

The executable integer-interval check uses scale $2^{-90}$ with rational Taylor remainders for its few sine, cosine and hyperbolic evaluations. Reproduce with `node scripts/3f95_strong_monotone_mu_tube.cjs /tmp/r327-monotone-tube.json`. The code hashes to `96cc21bd5dc7dd688d53ff93007e797ffbbd5baa645429537039c41016cc6795` and the newline-terminated compact receipt rendered with two-space indentation hashes to `6f84c03474fee67ea85a62465fdb336257c3225fdba1d6b2d13f900c18d11e2c`.
