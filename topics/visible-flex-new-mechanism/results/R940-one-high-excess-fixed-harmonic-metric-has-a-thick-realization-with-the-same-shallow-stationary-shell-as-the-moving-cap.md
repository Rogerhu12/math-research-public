# A high-excess fixed metric on the moving lid's actual shallow stationary shell

Use the upper graph of the [directed high-excess reference](R940-a-short-high-q-two-mode-core-has-a-complete-outward-reference-with-meridian-excess-above-one-point-seven.md), given by configuration SHA256 55faac162067cdad5dfc5dbf8414d1ba3c9b2465f2e44ac9f6e66b1656c6c8ad and source c6d048d634038f0ee6d3f8881309b76d9f445862. This section uses the mathematically defined profile and its directed bounds. Let $r$ be horizontal radius, $y(r)$ height, $\nu=-y'/\sqrt{1+(y')^2}$, and $b=(1-\nu^2)^{-1/2}$. The angular variable is the unit rim's arclength angle. The radial coordinate in the unit harmonic disk is
$$
 u(r)=r\exp\left[-\int_r^1(b(t)-1)\,dt/t\right].
$$
Indeed $du/u=b\,dr/r$, so the complete metric of this cap is $e^{h(u^2)}(du^2+u^2d\theta^2)$ with $e^{h(u^2)}=(r/u)^2$. Near the center the original height is constant and $r/u$ is constant. On the outer planar collar $u=r$. This gives a smooth radial metric on the closed cap and a literal Euclidean collar for attaching the stationary part.

## The same stationary shell has a thick closed realization

Take the rounding radius $s=17/50$, top rim radius one, planar gap $1/100$, rounding connector length $.0004$ and radial offset $.00025$ from the [single-lid installation](R940-the-132nd-double-lid-has-a-large-harmonic-pole-witness-and-a-single-moving-lid-changes-the-full-diameter-and-rolling-defects.md). In the exact continuous meridian, the upper convex generator starts at $(1+.00025,-s)$. Its tangent is $(\cos\theta,-\sin\theta)$ with $\theta=(\pi/2)S_5(t)$, $S_5(t)=10t^3-15t^4+6t^5$, over an arclength interval of length $.0004$. A vertical segment and the reflection in the plane of height $-s-.005$ complete the core, with flat disks across its ends. The stationary shell is the radius-$s$ outer parallel surface on these stationary portions. The core lies in horizontal radius $1.001$ and heights $[-.35,-.34]$.

The cap has $|\nu'|,|\nu/r|<2.5$. At signed normal displacement $t$ with $|t|<s$, its radius is $r+t\nu$, strictly increasing and covering $[0,1]$. The horizontal radius derivative is positive by $|t\nu'|<1$. The derivative of its height with respect to $t$ at fixed horizontal position is $b>0$. Its height exceeds $-s$. Stationary offset levels outside radius one are disjoint by convex parallel-body projection, and the lower part over radius at most one lies below $-s$. The two literal planar collars agree on their seam. Thus all ordered offsets for $|t|<s$ are disjoint and immersed, giving full reach at least $.34$ for this complete reference.

The upper height is below $2.250624$. By radius $.45$ the graph has passed the straight middle of the full initial rise, on which $\nu'=2.4$ and the endpoint values of $\nu$ are $.0012$ and $.9938$. This part alone consumes height
$$
 \frac{\sqrt{1-.0012^2}-\sqrt{1-.9938^2}}{2.4}>.36.
$$
Thus above every radius $.45$ the remaining height is below $1.891$. For an upper–stationary pair bound the distance to the convex core first, then add its offset radius $.34$. The two radial ranges give respectively $.34+\sqrt{1.451^2+2.601^2}$ and $.34+\sqrt{2.001^2+2.241^2}$, both below $3.35$. Two upper points have distance at most $\sqrt{4+2.251^2}<3.02$. Two stationary points have distance at most $.68+\sqrt{2.002^2+.01^2}<2.69$. This single closed reference has $D<3.35$ and reach at least $.34$. The assembled reference realizes exactly the full stationary metric and the high-excess upper $g$. It supplies the metric for the nonround search and has zero motion by itself.

## The radial profile's physical derivative

If a later search varies $\nu$ in an annulus while retaining $|\nu|<1$, differentiate the coordinate equation at fixed harmonic radius $u$. For any such variation $v$,
$$
 D_\nu h(u^2)[v]=\frac{2}{b(r)}\int_r^1\nu(t)b(t)^3v(t)\,\frac{dt}{t}.
$$
At fixed profile $s h'(s)=b(r)^{-1}-1$ for $s=u^2$. These formulas retain the full center density and the stiffness of near-vertical regions. They apply on the central planar portion by continuity. A future changed profile requires its own diameter and curvature bounds.

## Actual full-tensor prices on the same saved harmonic field

Run 48341215989, job 148435886987, artifact 16302647835, 3242 bytes, ZIP SHA256 72d1b4224d8b246a4de272367677ab49d42b0017ecbfb7f71ecc23e21186b0cc, fit the [convex quintic radial family](R940-a-convex-family-of-radial-harmonic-metrics-each-has-an-explicit-whole-thick-reference-with-two-outward-lids.md) to physical file 6709c5db7c0e16751ac994c89805e5e1fee794c513410eaa37668a8b4667c471 and the saved 68 by 112 harmonic disk from artifact 16303034347. The exact rational checks passed all 27 nonflat spans after mixing $10^{-6}$ of the strict baseline. Its actual world-to-target maximum eigenvalue was 911.1450 and the area-weighted full log RMS was 4.03023 on 68992 sites. The maximal upper foot had $|u|=.0029961$ and area density 1125.8861. At $|u|<.001$ the physical area densities ranged from 703.44 to 747.83.

Run 48342574586, job 148440794818, trigger 43252932295b006b90d7a94ec6239ddd85f008fd, then used the high-excess profile above on those same sites and the same stored harmonic solution. Its center density was 1109.49277. The full numerical spectrum was $[.37071162,2.42963422]$, with full log RMS $.44124560$. The upper spectral foot was at physical radius $.43374133$, harmonic radius $.02493223$; the lower was at physical radius $.19598674$, harmonic radius $.00402497$. These prices are numerical. The subsequent coarse working-grid material inverse failed before any physical step. The recovery retains the returned price and uses independently resolved material feet. The moving upper has its own focal, self-distance, and motion constraints; the complete reference proof above applies to the rotational reference.
