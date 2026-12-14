# A parallel-frame price for a one-ppm image of a shortest route with only a transverse anchor

**Proved.** We extend the [finite length projection loss](./R940-a-finite-length-projection-loss-with-a-closed-endpoint-cost-for-turning-a-material-wall.md) to a path known to be geodesic only in the source pose, with common metric error $10^{-6}$. The new bound requires no derivative estimate for the metric error and no positive height of vertical hard wall in the second pose. A short horizontal material arc through the endpoint suffices under the conditions below.

Let $F_0,F_1$ be $C^2$ embeddings of the same closed surface with reach at least $R$ and both Gram spectra relative to one metric in $[1-\epsilon,1+\epsilon]$, $\epsilon=10^{-6}$. Thus the induced lengths and distances in the two poses compare within the factor
$$
             b=\sqrt{(1+\epsilon)/(1-\epsilon)} .
$$
All lengths in the proof are divided by $R$ unless otherwise indicated. Take a regular material route. Require every subarc of it of length at most $1.68$ in pose zero to minimize intrinsic distance there. In particular this works for geodesics of a smooth source with the stated curvature bound.

An **anchor** at one end means that there is a transverse material arc through that end. Take points at distances $h=.05$ along it on either side in pose zero. We require the following two properties.

* In pose zero those two points are at intrinsic distance $h$ from the endpoint. Each has distance $\sqrt{h^2+d^2}$ from the route point at initial arclength $d$ from that end, for $h/b\le d\le bh$. A product rectangle of flat metric with the route and arc at right angles gives these distances when its indicated straight segments are minimizing.
* In pose one this transverse arc between the two test points is a horizontal plane curve of absolute curvature at most one. Its surface normal is horizontal at the endpoint. Equivalently the tangent plane there contains the vertical direction and the tangent of the arc.

Parallel transport a **vertical** unit vector from the anchor along the route in pose one, choosing its sign to approximate the direction of travel. For a leg of length $2.5$ the integral of the norm of the difference from the unit tangent is less than $.0348$. For a leg of length $4$ it is less than $.0767$. With such an anchor at each end the total cost of the two legs is less than $.112$, when they are disjoint. They may be compared in the forward direction by reversing the transported vector coming from the final end. In particular the endpoint projection formula with vertical tangents still applies after charging $.112R$ to the left side of the length inequality for these two legs.

## Local variance of the transported directions

Use a parallel orthonormal tangent frame along the unit speed path in pose one. Let $u$ be the two-component unit vector giving its tangent in this frame. For each subinterval $I$ of length $l\le5/3$, we will show
$$
  \frac1l\int_I |u-\bar u_I|^2\le E(l)^2,\qquad
 E(l)^2=4\cdot10^{-6}
        \left[1+.36\,b^2 (1-l\cot l)\,l\coth l\right].                        \tag{1}
$$
Here $\bar u_I$ denotes the average vector. Numerically $E(5/6)<.00211$, $E(5/3)<.00265$. The same bounds apply to every shorter subinterval. For example these values follow by Taylor bounds on $\sin,\cos,\sinh,\cosh$ through degree 18 with absolute remainder no more than $6(5/3)^{19}/19!$.

First take smooth embeddings. On such a closed surface the intrinsic injectivity radius is at least $\pi$. To recall the argument, the absolute principal curvature bound one gives $|K|\le1$. The normal Jacobi equation along geodesics has no conjugate point before $\pi$, by comparison with $\sin$. If a first cut distance on the surface were smaller, two distinct minimizing branches at such a pair must have opposite terminal directions. Otherwise moving the terminal point in a common direction of strict decrease gives two distinct preimages under the exponential map below the first cut distance. Nonconjugacy gives the local branches, and a unique nonconjugate minimizer cannot be a cut by compactness of initial directions and local invertibility. The same argument at the opposite end gives a closed geodesic of length $l_0<2\pi$. Its unit tangent $T(s)$ then has
$T(s)\cdot T(0)\ge\cos(\min(s,l_0-s))$
by the curvature bound. Its integral would be at least $2\sin(l_0/2)>0$, impossible for a closed curve.

Start an interval at arclength zero. Let $r(s)$ be the intrinsic distance to its first point and $n(s)$ the components of its radial unit vector in the parallel frame. We have
$$
   s/b^2\le r(s)\le s,\qquad r'=u\cdot n,\qquad
   n'=a(u-r'n),\qquad \cot r\le a\le\coth r .
$$
The first bound uses the source subarc hypothesis since $b(5/3)<1.68$. The other formulas use the polar metric and the scalar Jacobi equation. In fact if the polar Jacobi factor is $j$, initially $j=0,j'=1$, then $a=j'/j$. The derivatives of $j'\sin r-j\cos r$ and $j'\sinh r-j\cosh r$ have opposite weak signs by $|K|\le1$, giving the bounds.

Put $f=|u-r'n|$. Then
$$
   \int_0^l f^2\,ds\le 2(l-r(l))\le 2\eta l,\qquad
                       \eta=1-b^{-2}<2\cdot10^{-6}.
$$
For $0<s\le l\le5/3$,
$$
       |a|\le b^2 l\coth l/s,\qquad
       |1-ra|\le (1-l\cot l)s^2/l^2 .
$$
For the second, $(1-r\cot r)/r^2$ increases from $1/3$, and $r\coth r-1\le r^2/3$. For monotonicity the numerator controlling the derivative is $r^2+r\sin r\cos r-2\sin^2 r$, whose second derivative is $4\sin r(\sin r-r\cos r)\ge0$. The hyperbolic inequality follows by comparing coefficients of the power series after multiplying by $\sinh r$. The first bound uses $-\cot r<\coth r$ on this range.

Now
$$
                    u=(rn)'+(1-ra)(u-r'n).
$$
Integrate and project onto $n(l)$. In the last term replace $n(l)$ by $n(l)-n(s)$ since $u-r'n$ is perpendicular to $n(s)$. This gives
$$
 \tfrac12\int_0^l |u-n(l)|^2 ds
 \le \eta l+\frac{(1-l\cot l)b^2 l\coth l}{l^2}
           \int_0^l s^2 f(s)\int_s^l\frac{f(t)}t\,dt\,ds .
$$
Use $2f(s)f(t)\le f(s)^2+f(t)^2$ in the double integral. The maximum resulting multiplier is
$$
      \tfrac12 l^2\max_{0\le x\le1}x^2(\log(1/x)+1/3)
          =\tfrac14 e^{-1/3}l^2<.18 l^2.
$$
The mean vector minimizes squared error among constants, proving (1).

For $C^2$ embeddings the same estimate holds by approximating the second embedding in $C^2$ by smooth embeddings. Their absolute principal curvature bounds are $1+o(1)$ and the length comparisons to the first embedding have factor $b+o(1)$. The same cut and Jacobi proof with rescaled curvature gives (1) on passage to the limit. Parallel frames converge by their linear ODE, since the immersion and its first two derivatives converge uniformly. Only the source distance hypothesis is needed in the first pose, so it need not be preserved by a smoothing operation there.

## A mean direction fixed by a transverse arc

Use $p$ for the endpoint, $x$ for the point at length $h=.05$ on the route in pose one, and $q_\pm$ for the transverse marks, all as points in space in that pose. Let $E$ be the oriented horizontal tangent to the transverse arc at $p$, oriented toward $q_+$. We claim
$$
                   |(x-p)\cdot E|/h<.00090 .                                \tag{2}
$$
For both pairs $x,q_\pm$ the reference distance is the same $d_*=\sqrt{d^2+h^2}$, with $d\in[h/b,bh]$. Thus their squared chords are between $d_*^2/b^2-b^4d_*^4/12$ and $b^2 d_*^2$. Use that for intrinsic length $l\le .1$ a minimizing geodesic has chord at least $2\sin(l/2)$ by projecting its tangent onto the midpoint tangent. The squared bound follows from the cosine series. The same estimates apply to the pair $p,q_\pm$ with $h$ in place of $d_*$. Subtract the two squared-chord identities to get
$$
    2|(x-p)\cdot(q_+-q_-)|
                  \le 13\cdot10^{-6} h^2+5.0001h^4/11.999 .
$$
Here $b^2-b^{-2}<4.1\cdot10^{-6}$ and $d_*^2/h^2\le1+b^2$. The vector $q_+-q_-$ is horizontal. Its component along $E$ is at least $2\sin(h/b)>1.999h$ by the planar curvature bound and its perpendicular component has magnitude at most $b^2h^2$. This perpendicular component is normal to the surface at $p$. The normal projection of $x-p$ has magnitude at most $h^2/2$ by reach. Substitution gives (2).

Let $E(s)$ be the parallel translate of $E$. Its derivative is normal of length at most one. The normal of the surface turns at speed at most one along the path, so
$$
 |\gamma'(s)\cdot(E(s)-E)|\le\int_0^s(s-t)\,dt=s^2/2 .
$$
The average $\bar u_{[0,h]}$ thus has absolute horizontal component at most $.00090+h^2/6$. Also $|\bar u_{[0,h]}|^2\ge1-.00211^2$ by (1). Consequently its distance from one of the two unit vertical directions $u_0$ in the initial frame is less than $.0015$. No derivative of the map between the two surfaces was used.

## Propagating this choice to the length used in the endpoint price

For $h\le s\le l\le5/6$ write $\mu(s)=\bar u_{[0,s]}$ and $Q(s)=\int_0^s |u-\mu(s)|^2$. Differentiating gives $Q'=s^2|\mu'|^2$. Thus by Cauchy-Schwarz and integration by parts,
$$
 \begin{aligned}
 |\mu(l)-\mu(h)|^2
   &\le \log(l/h)\int_h^l Q'(s)\,\frac{ds}{s}\\
   &\le (.00211)^2\log(l/h)(1+\log(l/h)).
 \end{aligned}
$$
The square root of the logarithmic factor is less than $3.28$. Split length $2.5$ into three equal blocks, or length $4$ into five equal blocks. Consecutive block means differ by at most $2(.00265)$ by applying the variance identity on their union. Each individual variance has square root at most $.00211$. Thus for $n$ equal blocks of length $l$ the integral of $|u-u_0|$ is at most
$$
          l\sum_{j=0}^{n-1}
    \sqrt{.00211^2+(.0015+3.28\cdot.00211+2j\cdot.00265)^2}.
$$
At $(n,l)=(3,5/6)$ this is below $.0348$, and at $(5,.8)$ below $.0767$. This proves the asserted charge.

## Numerical consequence for the taller two-turn wall

Take the second row of the [two-turn test](./R940-a-finite-length-projection-loss-with-a-closed-endpoint-cost-for-turning-a-material-wall.md), with the neutral forward arc length $3.025\pi$, forward angle $\pi$ changing to $1.45$, and the preceding reverse turn changing by the opposite angle. Take $R=.99$ in physical units and assume the stated anchor and source distance hypotheses. A path of initial length $\pi+3.30$ would have final length $L$ with
$$
                  6.5R<L\le b(\pi+3.30)<6.442 .
$$
Use the horizontal projection along the tangent at the opposite final mark. The two parallel frames now start vertically up to sign, and the two endpoint costs depend only on absolute transverse components. Formula (1) of the cited test on legs $2.5R,4R$ gives
$$
    L\ \ge\ 4.4333+.99\left(
         \pi-2+.8020\cdot .2272+.9621\cdot(4-\pi)-.112\right)>6.450 .
$$
Hence even at one ppm this transverse length cannot suffice. The result is stable under sufficiently small changes of the marked positions and wall tangents preserving the anchor conditions. It also applies as a limiting test if the true bends use smooth endpoints and approach the stated data.

This calculation uses the short source distances near the two ends and on the route, with the marks and horizontal arcs retained in pose one. It does not assume that the route stays geodesic there. Releasing the transverse metric, changing the initial route or moving the anchoring arc to a different section changes the test.
