# R1702. A positive-width saddle extension closes the remaining hard-mark range for two reflected Enneper caps

Use the two actual Enneper caps of [R1495](R1495-two-enneper-caps-on-one-embedded-macroscopic-movie.md), allowing arbitrary $0<a\le1$ and $Z>a^2$ as in [R1496](R1496-reach-and-equal-mirror-meridians-for-enneper-caps.md). The top disk in complex material polar coordinates $\zeta=\lambda e^{iu}$ is
$$
       F_h=\bar\zeta-\zeta^3/3,\qquad F_z=Z+\Re(\zeta^2),\qquad \lambda\le a .
$$
Reflect in the waist plane for the other one. Assume a closed embedded spatial $C^2$ sphere with these caps, reflected hemispheres, the two mirror meridians in their vertical planes and the two opposing copies under a half turn, as in R1496. The initial reach is at least $\tau=D_0/10$ for the actual whole diameter. On the upper shoulder suppose there is a radial metric $ds^2+r(s)^2du^2$ from the cap rim to the waist, with genuine meridian arclength, the same material mirrors and the prescribed disk registration. Thus the mirror rays are geodesics of equal length and the two mirror tangents at the waist point vertically down. Write $w=a^2/\tau$.

**Result.** Either $w<.97$, or before any positive-curvature latitude, within $.2\tau$ of the rim on at least one of the two mirror meridians, the whole second form vanishes at a point. This second alternative requires an intermediate zero-curvature latitude, with no positive-curvature latitudes even arbitrarily close to it in the shoulder segment covered by the strict exclusion below. In particular, if the first zero of $K$ is approached by positive $K$ just beyond it, then $w<.97$. The proof needs radiality only on the initial short part, together with the full equal mirror lengths and stated geometric conditions.

In the latter case the two entire caps cannot pay the twenty-percent material test, even selecting arbitrary labels, arbitrary phases and any number of labels on them. This refers to the compensated cap motions of R1495. It does not bound a label on a freely changing shoulder.

## A length constraint at a later starting point

Scale all physical lengths by $\tau$. Put
$$
 \beta=2\arctan a,\quad c=\cos\beta,\quad j=\sin\beta,\qquad
 b=(Z-a^2)/\tau,\quad x=w(1/a-a/3).
$$
The high and low points in their respective radial planes start at $(x,b+2w)$ and $(x,b)$ with tangent angles $\beta$ and $-\beta$. The comparison to the reflected low point gives $b\ge c$. By R1496 we need consider only $.97\le w<15/14$, since its exclusion at the upper endpoint uses just the two true mirror lengths and support conditions.

Let $d\in[0,.2]$. For $d>0$ assume $c>d$ and that on $[0,d]$ the high meridian continues turning upward (nondecreasing tangent angle) and the low one downward (nonincreasing angle). The speed of the angle is at most one by reach and the geodesic condition. In particular both tangent angle magnitudes stay between $\beta$ and $\beta+d<\pi/2$, since $\pi/2-\beta\ge c$. For $d=0$ no restriction beyond the starting data is needed.

The full common length $L$ is at least $b+2w+2(1-c)$ by the obligatory high rise to its first horizontal tangent and the subsequent total drop. In particular $L\ge 2+2w-c$, so the segment under consideration exists. At $d$ let the low point have height $b_d$ and tangent angle $-\beta_d$. We claim
$$
                b_d\ge2-\cos\beta_d,\qquad b\ge 2-c+d j .               \tag{1}
$$
Otherwise the R1496 low-meridian bound applied from there gives $L-d\le\beta_d+\pi/2$. Its hypotheses are the height above the equatorial plane until the waist, the reflected chord bound $z\ge|\cos\theta|$, and the final vertical tangent. They still hold for this shortened low arc. In detail, a horizontal tangent would already cost a drop at least $1-\cos\beta_d$ followed by a required remaining height at least one. Without a horizontal tangent the two minimum-angle traversals of R1496 bound the length by $\beta_d+\pi/2$, including a turn on the far side of the downward vertical. But
$$
   L-d-(\beta_d+\pi/2)\ge2+2w-c-\beta-\pi/2-2d
                          \ge2+2w-\pi-2d>0
$$
by $c+\beta\le\pi/2$. This proves (1) since the low drop to $d$ is at least $dj$.

At the high point at $d$ the interior unit ball and its antipodal mate have centers of norm at most four. In the meridian plane, if the tangent angle is $\theta$, the center offset is $(\sin\theta,-\cos\theta)$. Along the high arc $\cos\theta(s)\ge c-s$ and $\sin\theta(s)\ge j$. The center therefore requires
$$
        [x+j+d(c-d/2)]^2+[2w+2-2c+2dj]^2\le16.                      \tag{2}
$$
Both displayed components are lower bounds by (1) and are nonnegative. The case $d=0$ also covers $\beta=\pi/2$.

## Forcing the initial turns by integrated Codazzi

Use the continuous orthonormal form entries $l,m,n$ on the shoulder, bounded in absolute value by one. The Enneper metric and direct normal projection at its rim give
$$
       r(0)=w(1/a+a),\qquad p(0)=r'(0)=2-c,\qquad
                 r(0)n(0,u)=\pm j\cos(2u)
$$
up to the choice of normal. The Codazzi identity $(rn)_s=m_u+p l$ holds weakly. On either lobe of width $\pi/2$ centered at $0$ or $\pi/2$ the integral of $rn$ starts at $\pm j$ with opposite signs. On $[0,d]$ its change in absolute value is at most
$$
         2d+\frac{\pi}{2}\int_0^d |p(s)|\,ds
         \le 2d+\frac{11}7
              \left(1.007(2-c)d+.51\,w(1/a+a)d^2\right).             \tag{3}
$$
For the first inequality integrate on a rectangle by approximation, using continuity at all edges. For the second, $|r''|\le r$ by reach. The integral inequalities for $r,|p|$ give $r(s)\le r(0)\cosh s+p(0)\sinh s$ and $|p(s)|\le p(0)\cosh s+r(0)\sinh s$, for instance by iterating the positive integral kernel. On $[0,.2]$ the positive Taylor series give $\sinh d\le1.007d$ and $\cosh d-1\le.51d^2$ by bounding each tail by a geometric series.

Whenever the last bound in (3) is strictly below $j$, every latitude through $d$ has $n$ of both signs. This statement persists on a short further interval by continuity. Hence $K\le0$ there, as $K$ is independent of angle and a definite form would have $n$ of just one sign.

On each mirror, $m=0$ by reflection and $ln=K\le0$. Unless $l=n=0$ simultaneously, the pair $(l,n)$ stays in one of the two opposite closed quadrants of this inequality, which meet only at the origin. Thus each mirror has a weakly fixed sign of its turning curvature, determined by the initial Enneper turn. This is exactly what was used for (1) and (2). In particular a parabolic latitude where the second form merely drops to rank one on the mirror does not enable a sign reversal. If (2) fails under the strict bound (3), the full second form must vanish at a mirror point in the initial interval. It must occur before $d$ since the proof of (2) only uses the two weak signs through $d$.

## All cap sizes and all choices of marks on the two disks

Here is a finite rational certificate covering the entire range. Use all $4096$ intervals $[A,B]=[i,i+1]/4096$. Put
$$
 j_-=2A/(1+A^2),\quad c_+=(1-A^2)/(1+A^2),\quad
 c_-=(1-B^2)/(1+B^2),\quad x_-=w_0(1/B-B/3),\qquad w_0=.97.
$$
Test the lower bound in (2) at $d=0$, using $x_-,j_-,w_0,c_+$ there. Keep $d=0$ if it exceeds $81/5$ or if $A=0$. Otherwise take the largest $d$ in $\{0,.001,\ldots,.2\}$ with $d<c_-$ and
$$
        2d+\frac{11}7\left(1.007(2-c_-)d+
             .51\cdot\frac{15}{14}(1/A+A)d^2\right)<j_- .
$$
Zero is available on these remaining intervals. This bound suffices for (3) by monotonicity on $0<a\le1$. For each interval use
$$
         [x_-+j_-+d(c_--d/2)]^2+[2w_0+2-2c_++2dj_-]^2 .
$$
The smallest of these lower bounds is
$$
           \frac{72801886536849064973686499327329}
                {4493892990079499566841856000000}>16.2
$$
at $i=1459$, with $d=0$ for that interval. Thus each interval violates (2), which proves the alternative. In particular the $a=.54,\ Z=.704,\ D=2.79$ possible dimensions after the two scalar tests of R1496 have $w=.2916/.279>.97$ and cannot work with an ordinary first sign change of $K$.

For a compensated slide by $\sigma$, the horizontal first harmonic is unchanged. The absolute change of the cubic horizontal term at radius $\lambda$ is $(2\lambda^3/3)|\sin 2\sigma|$, and the height change is at most $2\lambda^2|\sin\sigma|$. Their squared sum is bounded by
$$
       4\lambda^4\sin^2\sigma\,(1+4\lambda^2\cos^2\sigma/9)\le4\lambda^4
$$
since $\lambda\le1$. Thus when $w<.97$ even the identity registration bounds the full two-cap material motion by $2a^2<1.94\tau=.194D_0$. The two angles can be chosen independently. Thus no set of labels confined to the hard caps, including the former pair and midpoint witnesses, suffices.

## Exact check and scope

The [standalone source](../scripts/r1702-later-saddle-ball.py) uses only integer arithmetic and rational fractions for decisions, with $N=4096$. The seven values of $1000w_0$ were $1000,990,980,975,970,960,950$. The numbers of intervals where this lower bound failed to exceed $16$ were respectively $0,0,0,0,0,48,527$. For $.96$ and $.95$ the worst interval in each case was $i=2010$ with $d=.172$. An interval surviving the estimate is not a feasible surface. These runs establish the stated $.97$ test without optimizing its endpoint.

Run [48683136308](https://github.com/Rogerhu12/math-research-public/actions/runs/48683136308), job 149638918597, used Python 3.12 and the single selector 0. The original source has SHA-256 `c6b0969bbf76ac96d2db0ef9cd3d1842354c41c5ddf299f2adee711e7a93447d`. Running it with no arguments writes the 620-byte summary `enclosures.json` with SHA-256 `4a71be23c72bf2696f167f3d9ea1799b3a554e36c32a4d601a134d8df139dc58`. Its fields are the threshold in thousandths, minimizing interval, chosen length in thousandths, number of unresolved intervals, and numerator and denominator of the minimum.

This argument uses a radial shoulder with the actual reflecting meridians. It leaves room for a change of registration, different geometry on the two hemispheres, a loss of the mirror planes, or a zero of the full second form before the change of type. Nor does it give a metric-error floor for a nonradial near-isometry.
