# Two-sided finite-strain chord bounds on the return circles

On either curved outer chart pick material radii $a<b$ and put $L=\int_a^b\sqrt{E(v)}\,dv$. The complete marked b11c torus has distance at least $L$ between any two material points on the two circles. Equal-azimuth points attain $L$. To see the global lower bound, choose a scalar function which increases from 0 to $L$ with slope $\sqrt E$ on that band, decreases by $L$ on its reflected band, and is constant on the complementary components. This is a globally continuous Lipschitz function. Its differential has norm at most one since the outer-chart metric is $E(v)dv^2+G(v)du^2$. The scalar is constant on all four marked disks. The constant-azimuth curve has length $L$.

Let $X$ be a closed embedded $C^2$ representative with reach at least $r$ and relative metric error at most $\epsilon$. Fix $p$ on the image. The two empty tangent balls at another point $q$ yield $|(p-q)\cdot n(q)|\le |p-q|^2/(2r)$. Hence with $D=|q-p|$, for $0<D<2r$ one has $|\nabla_M D|\ge\sqrt{1-D^2/(4r^2)}$. Starting at $q$, follow the unit negative gradient. The distance decreases at this rate or faster. Compactness and absence of boundary give continuation on every closed subinterval of $0<D<2r$. The curve reaches $p$ as a limit and its length is at most $2r\arcsin(D/(2r))$.

Comparison of intrinsic distances under $(1-\epsilon)g\le X^*I\le(1+\epsilon)g$ gives, for any azimuths $u,w$,
$$
 |X(a,u)-X(b,w)|\ge 2r\sin\!\left(\min\!\left\{\pi/2,\frac{\sqrt{1-\epsilon}\,L}{2r}\right\}\right).
$$
The case $D\ge2r$ satisfies this bound directly. For equal azimuths $|X(a,u)-X(b,u)|\le\sqrt{1+\epsilon}\,L$. This comparison applies to finite first-form error without treating the original meridian as a geodesic of the deformed surface.

For the test radius $r=.367$ and error $\epsilon=10^{-6}$ the following decimal thresholds are rounded outward.

| Material interval | Lower bound for every cross-circle chord | Upper bound for every equal-azimuth chord |
|---|---:|---:|
| [.902,.973] | .1632107681777122 | .1645954397150472 |
| [.902,1] | .2259838145185522 | .2297261299270562 |
| [.640,.973] | .5811130517524962 | .6706233184763853 |
| [.550,.973] | .6510934797266457 | .8007771215249195 |

Run `node scripts/3f95_strong_waist_meridian_reach_chords.cjs 65536` at source `fbd6266f3b64b873407db3ba30675c358e5d5589`. It uses the directed Volterra metric length and alternating sine bounds through orders 13 and 15, on $[0,1.5]$. The radius and error are hypotheses on the prospective field. Applying this test to particular physical positions requires bounds on those positions. A violation by $\eta$ implies that the sum of the necessary endpoint displacements is at least $\eta$.
