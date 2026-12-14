# The original B metric prices the 64-period space waist by inverting the Gauss map

The 64-period terminal waist from the [original B space-waist experiment](R940-a-compressed-space-waist-on-the-original-fixed-large-amplitude-metric-B.md) cannot be carried by any closed $C^2$ isometric embedding of B with reach $\ge .06957$. This is well below the required radius $>.33$. The same argument excludes every integer $n\ge14$ in that construction at radius $.33$. Both conclusions are independent of the end-frame adjustments supported in the distant turning portion. In particular they concern the exact Frenet prescription even if the floating-point terminal correction is replaced by another exact correction supported there. The single-frequency proof uses an actual two-sided material disk around the first-axis mirror, and is separate from the [one-sided characteristic obstruction](R940-oppositely-traveling-characteristics-obstruct-a-thick-cap-on-the-compressed-B-space-waist.md).

## A necessary inequality on every filled material disk

Suppose $|K|\ge k_0>0$ throughout the intrinsic open ball of radius $b$ centered at $o$, in a $C^2$ isometric realization with $\|S\|\le1/r$. The Gauss map $N$ is a local diffeomorphism there and its smallest singular value is at least $r k_0$, since its two singular values have product $|K|$. The spherical ball centered at $N(o)$ of radius $\min(\pi,rbk_0)$ has a single inverse branch through $o$. Lift each short radial spherical geodesic: a lift of length $t$ in the sphere travels at most $t/(rk_0)$ in the material and cannot reach the boundary of the material ball. Local inverses give continuation and continuous dependence by compactness along each short radial lift. The resulting inverse branch is $C^1$. If the Gauss image of an entire observed arc through $o$ stays in this ball, it lifts in that branch by local uniqueness. If the spherical ball has radius at most $\pi/2$, the minimizing spherical arc between its two endpoint values stays in the ball too. Thus any such endpoints satisfy
$$
 d_{\rm material}(p,q)\le d_{\mathbb S^2}(N(p),N(q))/(rk_0).
$$
It suffices to use any smaller open spherical ball with these properties. Local invertibility is enough; other parts of the closed Gauss map may have many sheets.

For B use original signed radial coordinate $x$ and angular coordinate $\theta$ about the first-axis mirror station $o$. On the full rectangle $|x|\le.064,\ |\theta|\le.024$ the [directed native run](https://github.com/Rogerhu12/math-research-public/actions/runs/49210469856) certifies $-K>.74097$, $\sqrt{\det g/g_{\theta\theta}}>.27830$, and $\sqrt{\det g/g_{xx}}>.76923$ (the unrounded first radial lower bound is $.2783027765$). Before exiting this rectangle a path travels at least the smaller of its two coordinate widths divided by the corresponding maximum dual-coordinate norm. The material ball $b=.0178113$ around $o$ is therefore inside. These statements use the reflections of the **original metric** and hold on both sides regardless of the shape of the trial extension. The [source](../scripts/r940_certify_the_original_B_gauss_inverse_disk_at_the_64_period_mirror_station.py) restores all physical layers, combines their coordinate Taylor coefficients with the native and spectral jets, and evaluates the first and second fundamental forms on 11,304 closed radial-angular boxes. It includes every intervening native and physical spline knot, not just a continuation of the first radial polynomial. A coarser predecessor did not settle the curvature sign.

## Two mirrored feet

Take the waist stations a material arclength $a$ to either side of $o$ in the terminal low-curvature segment. The material distance of these points is at least their original B chord, which is $2a(1-(2.529a)^2/6)$ or larger. Indeed on the initial waist, projection of the tangent on the central tangent is at least $\cos(2.529s)$ by the certified waist curvature bound.

On the terminal curve $T(0)=e_y$ and $U$ denotes the Frenet normal, which is also the surface normal up to a common sign. For $0<a\le\ell/(4n)$, using $\sin(2\pi ns/\ell)\ge4ns/\ell$ gives
$$
 \angle(T(a),e_y)\le\int_0^a\kappa(s)\,ds
 \le .001a+\frac{.4\ell}{4n^2}.
$$
This uses the exact $\operatorname{sech}^2$ spike and its elementary integral. The mirror reverses the $y$ component of $U(a)$ while preserving the other two components. Since $U(a)\perp T(a)$, the spherical distance of the endpoint normals is $2\arcsin|U(a)\cdot e_y|$, at most twice the displayed angle. Each half arc stays within spherical radius $1.079a$ of $N(o)$, since $|U'|\le\sqrt{.401^2+.995}<1.079$. No numerical integration of the trial curve enters.

For $n=64$, choose $a=.00085$, $r=.06957$, $k_0=.74097$ and $b=.0178113$. The required spherical ball contains both arcs since $1.079a<rk_0 b$. But
$$
 \frac{.001a+.4(1.75968)/(4\cdot64^2)}
 {k_0 a(1-(2.529a)^2/6)}<.069561<r .
$$
This contradicts the inverse-branch inequality. Thus the complete fixed-B terminal embedding would have reach $<.06957$.

For the uniform exclusion take $r=.33$ and $a=\min(.0039,\ell/(4n))$. The spherical inclusion holds already at $a=.0039$. If that value is used, the normal-return inequality fails for all $n\ge14$, using $n=14$ as worst case and $\ell<1.75968$. If $a=\ell/(4n)$ is the smaller value, the curvature-spike contribution per arclength is simply $.4/n$, decreasing in $n$, and $.001+.4/14<.33\cdot .74097(1-(2.529\cdot.0039)^2/6)$. This proves the claim.

The disk test is a constraint on cross-waist filling. It leaves open slowly turning tilted normals and other material registrations. It also explains why a closed geometric carrier with a very narrow exact B ring can have much better reach: the intrinsic $K$ of the changed caps need not have B's negative lower bound on the whole fixed disk.
