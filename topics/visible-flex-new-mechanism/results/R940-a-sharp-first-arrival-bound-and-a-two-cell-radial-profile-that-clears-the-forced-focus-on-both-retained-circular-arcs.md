# The earliest admissible wave and a replacement using two actual quintic cells

Use waist arclength $u$ and meridional distance $s$ with $ds^2+j(s)^2du^2$, $j(0)=1$, $j'(0)=0$. Let $k>0$ be the absolute curvature of a circular portion of the waist, with material half length $a$. We use the [actual circular development theorem](R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md) on a first saddle where its domain of dependence is valid, including the indicated continuation away from the flat seam. The earlier [diameter and travel argument](R940-the-first-saddle-shoulder-of-a-thick-circular-seat-has-a-quantitative-characteristic-range-and-the-full-changed-arc-develops-through-the-weak-wavefront.md) bounds the angular clock by height and turning. Here one can optimize it exactly at a given **depth and focal radius**.

## A sharp profile-independent upper clock

Let $r$ be the required focal radius and $kr\le1$. Write $j'=k\sin\alpha$ on the circular solution. Before an end arrives, $0\le\alpha'\le 1/r$; the dimensionless focal demand is $r\alpha'$. For $s<\pi r/2$ this forces $\alpha\le s/r$ and
$$
 j\ge1+kr(1-\cos\alpha).
$$
The latter follows by integrating $j'=k\sin\alpha\ge kr\sin\alpha\,\alpha'$. Since $x(1+kr-kr x)$ is increasing for $0\le x\le1$, the actual travel in waist arclength obeys
$$
 \int_0^s \sqrt{\frac{\alpha'}{k j\cos\alpha}}\,dt
 \le \sqrt{\frac r k}\int_0^{s/r}
 [\cos v\,(1+kr(1-\cos v))]^{-1/2}\,dv.                 \tag{1}
$$
The argument also rules out reaching $j'=k$ before this time while the arc is forced. Equality for the relaxed clock holds at $\alpha'=1/r$. For a $C^2$ join to a cylinder the same supremum follows by taking $\alpha'=(1-\epsilon)(1-\exp(-s/\epsilon))/r$, with $j$ defined by integration. These profiles start with zero meridional curvature; dominated convergence on every compact interval below $\pi r/2$ gives the stated limit. This optimizes only the initial rotational sector, not a whole physical sphere.

For the retained [positive](R940-the-actual-tied-positive-waist-forces-a-focal-failure-inside-its-first-spline-cell-before-either-end-wave-arrives.md) and [unrestricted](../notes/2026-12-10-the-signed-shoulder-escapes-the-tiny-saddle-but-its-actual-center-also-forces-focal-failure.md) inputs respectively, take $r=.295$ and $a=C(\pi/2-.758)$. For $.22794<k<.22796$ the right side at .200 is below .8023, less than $a>.8028$. For $.17988<k<.17990$ its value at .177 is below .7925, less than $a>.7934$. At .201 and .178 the respective upper clocks exceed .8047 and .7957. To check, use 64 equal panels, the smaller $k$ and right endpoints for an upper sum; the larger $k$ and left endpoints for a lower sum. Enclose cosine by the alternating truncations through degrees 10 and 12, and the square roots by rounding out to multiples of $10^{-8}$ (squaring suffices). Thus both previously failing depths .12 are earlier than *any* allowed arrival on the corresponding arc while this first saddle lasts.

## A different metric on both shoulders

Keep the actual $L,C,k$ of either input, so $e=L/17$ lies between .1322 and .1327. Set $m=2.6$, with arclength units as above. On $0\le s\le2e$ take
$$
 h(s)=m[1-(1-s/e)_+^3],\quad H(s)=\int_0^s h,\qquad
 j''=k h,\quad j'=k H,\quad j(0)=1 .
$$
In the physical material chart the radius is $J(y)=Cj(L(1-y))$. It is exactly a pair of $C^4$-joined quintic pieces. Specifically
$$
 j(s)=1+km\{s^2/2-se/4+e^2[1-(1-s/e)_+^5]/20\}.
$$
The replacement changes the old waist cubic: the new one is $C k m L^3/(2e)$. The actual meridian on the weak arc has radius $R=j/k$, height derivative $\sqrt{1-H^2}$ and turning angle $\alpha=\arcsin H$. For the entire pair of cells
$$
 r^2h^2+H^2\le m^2[r^2+(7e/4)^2]<.977^2 .
$$
Thus $r h/\sqrt{1-H^2}<.977$, and the other focal ratio is at most $rk<.068$. At the cylinder the meridian second derivative vanishes.

In the other direction the travel by $2e$ satisfies
$$
 \int_0^{2e}\sqrt{\frac{h}{k j(1-H^2)}}\,ds
 \ \ge\ \frac{\sqrt m\,e}{\sqrt{k(1+2kme^2)}}
 \left(2-\frac18-\frac1{56}-\frac3{80}\right)>.8039 .
$$
Indeed $j\le1+2kme^2$ and $\sqrt{1-x}\ge1-x/2-x^2/8-3x^3/8$ on $[0,1]$ by summing the remaining negative binomial tail at one. Apply it to $x=(1-s/e)^3$ on the first cell. The lower bound uses $k<.228$ and the above interval for $e$. Both arc half lengths are less than .803. This construction therefore clears the two simultaneous tests, with an interior arrival. Here $d^2=kh/j$ is increasing near zero and bounded away from zero on compact subintervals of $(0,2e]$, so the initial and later characteristic comparison arguments apply up to loss of the central cone. The formula past that cone is a comparison sector, not a forced continuation of the other angular data.

## Every ordered pair on the comparison sector

Continue the meridian through the original cylindrical segment and by reflection to the other side. Its tangent in radial-height coordinates is $(\sin\alpha,\cos\alpha)$ with nondecreasing angle of range less than $2\arcsin(.605)<\pi/2$ and rate at most $1/r$. For two ordered arclengths $v<t$ let $D$ be the meridian chord from $v$ to $t$. Then
$$
 D\cdot T(t)=\int_v^t\cos(\alpha(t)-\alpha(w))\,dw
 \ge r\sin(\alpha(t)-\alpha(v)).
$$
This is at least $r|N(v)\cdot T(t)|$. Integrating the derivatives of $|D\pm rN(v)|^2$ proves the two ordered ball inequalities. Reversal of traversal gives the other ordering by the same absolute angle estimate. At two different revolution angles spaced by $\delta$ the squared chord gains $2R(v)R(t)(1-\cos\delta)$; the absolute normal term multiplied by $2r$ increases by at most $2rR(t)(1-\cos\delta)$. Since $R(v)\ge1/k>r$, the same inequalities hold for all points of this reflected rotational sector. The height is strictly monotone, and the angular width is less than one radian, so the sector is embedded.

Neither the rest of the initial curve nor the post-arrival physical shoulder has been replaced by this sector. They still need their own common metric and all cross-pair checks.

## A larger margin using the two individual inputs

One may lower $m$ to **2.26** on both inputs, giving $rh/\sqrt{1-H^2}<.784$. To certify the travel in this sharper case, on the normalized cell pair $u=s/e\in[0,2]$ split into 512 intervals, $u_i=i/256$. Use $h$ and $H$ at the left endpoint with the lower $e$, $j$ at the right endpoint with the upper $e$, and an upper $k$ throughout. These are ordered bounds since the three functions increase. The following exact integer computation gives travel greater than .8045 and .9033 respectively.

```python
from fractions import Fraction as Q
from math import isqrt
m=Q(226,100)
for low,high,upper in [(13262,13263,22796),(13226,13228,17990)]:
    a,b,k=(Q(t,100000) for t in (low,high,upper))
    total=0
    for i in range(512):
        u,v=Q(i,256),Q(i+1,256)
        x,y=max(1-u,0),max(1-v,0)
        h=m*(1-x**3)
        H=m*a*(u-Q(1,4)+x**4/4)
        j=1+k*m*b*b*(v*v/2-v/4+(1-y**5)/20)
        z=h*10**14/(k*j*(1-H*H))
        total+=isqrt(z.numerator//z.denominator)
    print(total, float(a*total/(256*10**7)))
```

Here the final conversion to floating point is for display only. The lower bounds follow already from integer sums greater than 15529600000 and 17485000000. The same ordered pair proof applies since the angle range and turn-rate upper bounds decrease.
