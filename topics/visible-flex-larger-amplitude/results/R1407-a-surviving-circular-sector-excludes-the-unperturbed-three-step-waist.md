# A surviving circular sector excludes the unperturbed B=5.5 waist on the three-step polar metric

Status: proved. December 8, 2026.

Take $R=22/25=.88$, $\sigma=R/(19/8)$ and $\phi_*=3\pi/8$. In each reflected quadrant let $\rho=\sigma[1+(11/2)\eta((\phi-\phi_*)/.09)]$ be the turning radius of the waist, with the symmetric smooth step $\eta$ of [R1405](R1405-three-fixed-waist-moments-and-protected-moving-sectors.md). Take $dq=\rho\,d\phi/R$. The unperturbed choice here has no added three-moment control. Prescribe the actual closed strictly convex planar curve as a registered geodesic waist, with the transverse tangent vertical (either orientation can be chosen). Its mixed curvature vanishes. The negative-side Cauchy data consequently include the complete circular position, frame and second form on each constant sector.

Use conformal time $\tau$ from that waist toward the pole, $ds=r\,d\tau$, and $p=r_s$. Put $S_{a,b}(\tau)=\beta(x)/[\beta(x)+\beta(1-x)]$, $x=(\tau-a)/(b-a)$, where $\beta(x)=e^{-1/x}$ for $x>0$ and is zero otherwise. The fixed intrinsic metric $ds^2+r^2dq^2$ uses
$$
 E=1.7744-.36S_{.06,.19}-1.95S_{.32,.68}+.5356S_{.85664,1.12664},
 \qquad u_{\tau\tau}=(1-E)u,\quad u(0)=1/R,\ u_\tau(0)=0,\ r=1/u.
$$
All terminating decimals in this definition specify exact rationals. Reflection through the waist defines the other half of the metric.

**Regular poles.** $y=u_\tau/u=-p$ satisfies $y'=1-E-y^2$. Up to $.68$, $E\le1.7744$ gives $y\ge-.88\tan(.88\tau)>-.65$ by scalar comparison. After $.68$ one has $E\le0$, so $y>-1$ persists. Up to $.32$, $E\ge1.4144$ implies $y\le0$. From $.32$ to $T=1.12664$,
$$
 y\le\sqrt{1.5356}\tanh(\sqrt{1.5356}\,(\tau-.32))<1.
$$
For example the square root is below $1.24$, the argument is below $1.001$, and $e^{2.002}<8$. These estimates prevent a first zero of $u$ and give $|p|<1$. For $\tau\ge T$, $E=0$ exactly, $u=Ae^\tau+Be^{-\tau}$, where $A=(u+u_\tau)(T)e^{-T}/2>0$, $B=(u-u_\tau)(T)e^T/2>0$. Thus the pole is smooth and the tail has curvature $4AB>0$. Indeed in $x=\tanh\tau=\cos\theta$ the conformal factor of the unit sphere is $r\cosh\tau=1/[A+B+(A-B)x]$ there.

One has $K=(1-E)u^2-u_\tau^2$ and $K_\tau=-E_\tau u^2$. Thus $K<0$ until $.32$; at $.5$ the second step is half complete and $E=.4394$. As long as $K<0$ through $.5$ one has $0<p\le.88\tan(.44)<.42$, which would give $K(.5)>0$. It follows that the first root $\tau_*$ belongs to $(.32,.5)$ and is simple, with $p(\tau_*)>0$ and $K_s(\tau_*)>0$. Curvature subsequently increases through the rest of the second step, stays constant to the last step, and decreases there to $4AB>0$. The whole open remainder is strictly positive.

**Domain of dependence and angular closure.** On the long-axis circle $\rho=\sigma$, so the ambient angular speed is $\omega=R/\sigma=19/8$ per unit material angle. Its initial material halfwidth is $h=(3\pi/8-.09)/(19/8)>.45$. The circular comparison has space radius $r/\omega$, vertical derivative $\sqrt{1-p^2/\omega^2}$ and angular normal curvature magnitude $\sqrt{\omega^2-p^2}/r$. Its angular loss up to the root is precisely
$$
 D=\int_0^{\tau_*}\frac{\sqrt{E+p^2-1}}{\sqrt{\omega^2-p^2}}\,d\tau
 \ \le\ \frac12\frac{\sqrt{.7744+.42^2}}{\sqrt{(19/8)^2-.42^2}}
 \ <\ .21 .
$$
Hence a nonempty open whole-form circular arc reaches the root. The strict-negative Cauchy comparison, including $C^2$ solutions, and the simple-root continuation theorem of [exact-nearby R382](../../visible-flex-exact-nearby/results/R382-surviving-circular-sectors-and-uniqueness-through-a-simple-positive-root.md) apply. In its physical coordinates $r(\tau_*)>0$, $p(\tau_*)>0$, the boundary angular normal curvature is nonzero, the vertical normal component has magnitude $p/\omega>0$, the metric is smooth, and $K$ has a simple zero with a connected strict-positive collar. R382 first gives rotationality on a positive open patch, then equality with every small material angle shift throughout the positive collar. By continuity the whole root circle has the circular comparison form. Angular frame development gives ambient turn $2\pi\omega$ around this circle. Since $19/8$ is not an integer, its position and frame cannot be periodic. There is no $C^2$ periodic continuation with this prescribed unperturbed waist through the positive collar.

The intrinsic metric itself has the regular rotational realization, with the regular poles just proved. The conclusion singles out the specific physical waist. Nonzero three-moment changes preserve its registered axes and protected opposite grip arcs and can remove this unintended constant sector. They still require their own nonlinear development and positive-cap return.
