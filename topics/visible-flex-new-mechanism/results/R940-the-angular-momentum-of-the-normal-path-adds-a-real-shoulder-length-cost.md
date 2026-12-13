# The angular momentum of the normal path adds a real shoulder length cost

**Proved.** There is an endpoint test using the two **oriented** normals. We give a formula for the full auxiliary distance appearing in the test in terms of two latitude extrema and a scalar angular momentum. There is also a short version with no optimization over the extrema.

On the [sphere with the extended common wings](R940-switching-smoothly-to-ruled-wings-on-over-76-units-of-the-two-turn-sphere.md) take two assigned labels at height $2.48$ over the same initial station, on opposite walls of one bend. The usual end-normal projection price for this pair, maximized over **all** clocks and directions, is at most $\pi+.008$ in the ideal geometry. The initial shoulder has a route of length less than $3.19416$ joining the labels. That route therefore has more than $.044$ to spare for the old projection test. But the new test forces every route between their last positions to have length greater than **3.2330**, even at radius $.994$.

Consequently keeping the current initial shoulder lengths and these extended labels requires common relative squared-length error greater than **.012**. This persists for sufficiently close smooth preparations. Even the entire rest of the last cap and its registration can be left free. If changing the initial cap, at radius $.994$ and one ppm the initial distance must be greater than $3.2329$ for these same last labels. The test does not rule out modified initial caps, or smaller common regions such as the [lower labels](R940-the-entire-raised-middle-to-outer-rim-test-across-the-tapered-shoulder.md).

## 1. A normal distance using both directions of turning

Suppose that a rectifiable route of length $L$ on an oriented surface joins $X_0$ to $X_1$, with consistent unit normals $N_0,N_1$. Write $D=X_1-X_0$. It suffices that the normal along the arclength route be absolutely continuous with speed at most $1/R$ and perpendicular to the velocity almost everywhere. A $C^2$ embedding of reach at least $R$ has this property by its principal curvature bound. For a unit vector $e$, use latitude $z=\arcsin(e\cdot N)$ and longitude $\phi$ about $e$ on the normal sphere. Put
$$
 r=\cos z,\qquad w=1+\lambda-r,\qquad \lambda>0 .
$$
Denote by $d_w$ the distance on the sphere with length element $w\sqrt{dz^2+r^2d\phi^2}$. Then
$$
                 (1+\lambda)L\ \ge\ e\cdot D+R d_w(N_0,N_1).       \tag{1}
$$
Indeed $e\cdot X'\le\sqrt{1-(e\cdot N)^2}=r$, while $ds\ge R|dN|$, so $(1+\lambda)ds-e\cdot dX\ge Rw|dN|$. This uses the actual oriented normal path, even on a route that is far from shortest. A simultaneous reversal of the two normals makes no difference.

For a short test take $0<\lambda<1$ and let $\delta=\arccos\lambda$. Suppose the two endpoint latitudes $z_0\le z_1$ lie in $(-\delta,\delta)$, and write $\chi\in[0,\pi]$ for the angle between the projections of the normals onto $e^\perp$. Then $d_w$ is bounded below by the minimum of
$$
 \begin{split}
   B_{\rm in} &= \lambda\chi+
           \int_{z_0}^{z_1}\sqrt{w^2-\lambda^2/r^2}\,dz,\\
   B_{\rm out} &= \min_{c=\pm\delta}
             \sum_{j=0,1}\left|\int_{z_j}^{c} w\,dz\right| .
 \end{split}                                                       \tag{2}
$$
For a path staying in the closed band, $r w-\lambda=(1-r)(r-\lambda)\ge0$ and the length element dominates $\sqrt{w^2-\lambda^2/r^2}\,|dz|+\lambda|d\phi|$ by Cauchy–Schwarz. For one leaving the band use the latitude cost to a visit to its boundary and back to the endpoint. The estimate in (2) is continuous for the endpoints in this open range, including when $\chi=\pi$.

## 2. The full scalar formula

For the same $\lambda>0$ as in (1) and arbitrary nonpolar endpoints, the following gives the exact weighted distance, if a more precise test is needed. Order the latitudes as above. Vary
$$
        -\pi/2\le A\le z_0,\qquad z_1\le B\le\pi/2,
$$
and put
$$
 \begin{split}
 d\nu &=\big(2\,{\bf1}_{[A,z_0]}+{\bf1}_{[z_0,z_1]}
                          +2\,{\bf1}_{[z_1,B]}\big)\,dz,\\
 p_*&=\min_{[A,B]}r w .
 \end{split}
$$
Then
$$
 d_w(N_0,N_1)=
 \inf_{A,B}\ \max_{0\le p\le p_*}
       \left[p\chi+\int\sqrt{w^2-p^2/r^2}\,d\nu\right].             \tag{3}
$$
At $p=0$ use $w$ for the integrand, also at poles. The same formula allows polar endpoints with any choice of their longitudes, since $p_*=0$ in that case.

In fact $A,B$ can first be taken as the extrema along any given path. For $p\le p_*$ the length element dominates
$$
       \sqrt{w^2-p^2/r^2}\,|dz|+p|d\phi| .
$$
Each nonnegative radial cost must be paid at least with the multiplicities in $\nu$. This follows by taking subpaths between visits to the extrema and the endpoints in their actual order. Visiting the greater extreme first only adds possible crossings of $[z_0,z_1]$. This proves the lower bound including paths through a pole.

Conversely fix $A,B$, and take the latitude itinerary $z_0,A,B,z_1$ with constant pieces omitted. If it visits a pole, meridians with a change of longitude at a pole attain the required length. Otherwise for $0\le p<p_*$ let
$$
              C(p)=\int\frac{p}{r^2\sqrt{w^2-p^2/r^2}}\,d\nu .
$$
This is continuous and nondecreasing, and at zero it vanishes. The derivative in $p$ of the expression in brackets in (3) is $\chi-C(p)$. If $C(p)=\chi$, increase longitude along the shorter angular direction at the displayed integrand per unit of absolute latitude travel. This realizes equality with the maximum by the equality case of Cauchy–Schwarz. If the limiting value at $p_*$ is at most $\chi$, use the limiting angular rate and do the remaining longitude travel on a parallel attaining $p_*$. Monotone convergence gives integrability of that rate when the limiting value is finite. The formula for the cost at the endpoint follows also by dominated convergence in the bracket. A constant latitude itinerary simply uses the parallel. This proves (3), with no claim that the exact weighted distance solves the separate surface realization problem.

## 3. A pair on the first bend

Use the upper right side of the [concave taper](R940-a-concave-end-taper-and-65-units-of-one-hyperbolic-metric-on-the-two-turn-sphere.md). The same test works by reflection on the other three sides. Use the ideal limit with
$$
 b=1.004,\quad B_0=3.25/1.605,\quad C=3.25/.345,\quad
 s=2.40,\quad v=2.48.
$$
Here $s$ is measured from the beginning of the first bend, omitting the $.97$ straight. Use the outer and inner wall labels whose arclengths measured in the same way are
$$
        m=s(1+b/B_0),\qquad n=s(1-b/B_0).
$$
Both labels are in the extended common region. Indeed $m<3.58998<3.25+.345b$ and $n<1.21004<3.25-1.605b$. Therefore throughout the motion both feet lie on the **first** circular bend, on which the core height is $2.50$ even at its end. These labels are at the height specified in (8) of the extended wing construction and have common neighborhoods there.

The turn radius $P$ ranges from $B_0$ to $C$. Write $2u$ for the difference in angular positions of these two labels, so that
$$
            u=\frac12\left(\frac m{P+b}-\frac n{P-b}\right)
              =\frac{bs(P/B_0-1)}{P^2-b^2}.
$$
We have $u\ge0$ and $Pu\le.945$. For the latter, $P(P/B_0-1)/(P^2-b^2)$ is increasing by $P^2+b^2-2Pb^2/B_0>0$, and the bound holds at $C$. Also $u<.467$. Use horizontal unit vectors $e_r,e_t$ in the radial outward and tangential directions at the mean angle. With indices $0$ inside and $1$ outside,
$$
 \begin{split}
  N_0&=-\cos u\,e_r+\sin u\,e_t,&
  N_1&=\cos u\,e_r+\sin u\,e_t,\\
  D&=2b\cos u\,e_r+2P\sin u\,e_t .
 \end{split}                                                       \tag{4}
$$

The no-longitude projection price, used in the comparison with the lower labels, is
$$
 \sup_{|e|=1}\left(e\cdot D+
            R\sum_{i=0,1}(\arcsin|e\cdot N_i|-|e\cdot N_i|)\right).
                                                                    \tag{5}
$$
Take even $R=1$ for this upper estimate. One may restrict to $e=\cos\xi\,e_r+\sin\xi\,e_t$ with $0\le\xi\le\pi/2$. Taking absolute values of the horizontal components can interchange the two absolute dot products but can only increase the displacement term. Removing the vertical component and normalizing then only increases the expression. For $0\le\xi\le u$ the expression is
$$
       \pi-2u+2(b-1)\cos u\cos\xi+2P\sin u\sin\xi .
$$
It is nondecreasing there, by $P>b-1$. For $u\le\xi\le\pi/2-u$ replace $\pi-2u$ by $\pi-2\xi$, giving negative derivative since $P\sin u<1$. On the remaining interval it equals
$$
       2u+2b\cos u\cos\xi+2(P-1)\sin u\sin\xi .
$$
The derivative is again negative, since $(P-1)\sin^2 u<b\cos^2 u$ using $Pu\le.945$ and $u<.467$. Thus the maximum occurs at $\xi=u$, and it is at most $\pi+2(b-1)$ by $P\sin^2 u\le u$.

Initially one can go straight up $.02$, follow the semicircle on the upper edge at that station and return down $.02$. This route is on the actual offset level by the planar normal radius and the constant local core height. Its length is
$$
                         L_0=\pi b+.04<3.19416 .
$$
It has the asserted slack for (5). In particular it also passes the endpoint integral projection tests there, since $L_0>\pi/2$ and the sum of the two separate projection losses bounds the actual loss from above.

## 4. The last pose

Take $P=C$ and use the horizontal direction of Section 3 with
$$
              \xi=.346,\qquad \lambda=.119 .
$$
Here the angle between the projected normals in (2) is $\pi$, since the two projections onto the horizontal line perpendicular to $e$ have opposite signs. The latitudes are $-d,a$ with
$$
   a=\pi/2-\xi+u,\qquad d=\pi/2-\xi-u .
$$
In particular
$$
 \begin{split}
 .10030653&<u<.10030655,\qquad e\cdot D>2.51934,\\
 1.32510&<a<1.32511,\qquad 1.12448<d<1.12450,\qquad
 1.45151<\delta<1.45152.
 \end{split}
$$
The smaller excursion in (2) goes to the positive boundary since $a>d$, and
$$
 B_{\rm out}=(1+\lambda)(2\delta-a+d)-2\sin\delta+\sin a-\sin d
                       >1.1060.
$$
For $B_{\rm in}$ the two radial integrals from zero to $a,d$ exceed $.43485,.29635$ respectively. Hence even $R=.994$ gives
$$
       L>\frac{2.51934+.994(.119\pi+.43485+.29635)}{1.119}
          >3.2330 .                                                 \tag{6}
$$

Here are reproducible arithmetic details for these small bounds. Use $3.14159265358<\pi<3.14159265360$ and Taylor sums through degree 22 with remainder at most $1.6^{23}/23!$ for the trigonometric inequalities in this section, checking the two bounds for $\delta$ by cosine. For the radial integrals stop at $x=1.32510,1.12448$. On each of 4096 equal cells take an upper bound $c_+$ for cosine at the left end and a lower bound $c_-$ at the right. The lower integrand is
$$
       \sqrt{\max(0,(1+\lambda-c_+)^2-(\lambda/c_-)^2)} .
$$
For example the following integer arithmetic uses floor division on nonnegative inputs and truncation toward zero for the signed Taylor terms. The integer square root is rounded down.

~~~text
S = 10^18
N = 4096
t = 119*S/1000
cosine(z)
    total = S
    term = S
    for j = 2,4,...,18
        term = trunc((-term*z*z)/(S*S*j*(j-1)))
        total += term
    return total
lower(x)
    total = 0
    hi = S
    for i = 1,...,N
        c = cosine(floor(i*x/N))
        lo = c-100000
        q = floor(t*S/lo)+1
        total += isqrt(max(0,(S+t-hi)^2-q^2))
        hi = c+100000
    return floor(total*x/(N*S))
~~~

For $x$ entered as $132510S/100000,112448S/100000$ the returned integers are $434858430456532384$ and $296354691004134514$. Each cosine allowance divided by $S$ is $10^{-13}$. The Taylor remainder is at most $1.326^{20}/20!$, the argument error at most $1/S$, and each intermediate term rounding is below $1/S$ with errors propagated to the next term by a factor less than one. These fit in the allowance.

## 5. The initial radius and the required change of cap

The initial diameter in the ideal model exceeds $9.948$. Indeed the right terminal axis point has horizontal coordinates $(x,z)$ with $x>2.04128$, $z>5.98382$ as in the two-turn calculation. Use the farthest point of the circle of the left first turn from this point. It lies on the first turn since its angle is $\arctan((x+.97)/(z-B_0))\in(0,\pi/2)$. Take opposite height extremes $1.25$ and $-2.50$ at these two stations. In the distance level the diameter is at least
$$
       2b+\sqrt{\big(B_0+\sqrt{(x+.97)^2+(z-B_0)^2}\big)^2+3.75^2}
                   >9.948 ,
$$
by adding the offset ball in the two opposite directions of that chord. The diameter of a compact solid is attained on its boundary. Thus the radius in (6) is below the required $D_0/10$ for all sufficiently close preparations.

The high labels and normals converge uniformly in the clocks, and the initial route can be followed with length tending to $L_0$ by first-jet convergence. Equivalently project a compact neighborhood of the reference route to the smoothed local surface in charts transverse to it and use vanishingly short connections to the actual labels. The area registration fixes the assigned neighborhoods and does not affect intrinsic distance. The old price and the lower bounds of (2) are continuous at the data used. The strict gap in (6) therefore persists, as does the old projection slack.

For a common relative Gram error at most $e_*<1$ the ratio of lengths of the same material route in the two poses is at most $\sqrt{(1+e_*)/(1-e_*)}$. But
$$
                3.19416\sqrt{1.012/.988}<3.23273 .
$$
This rules out even $e_*=.012$ if keeping the available initial route, including for the stated smooth preparations. Conversely, if changing the initial filling, (6) requires initial distance at least $3.2330\sqrt{(1-e_*)/(1+e_*)}$ at the same last marks and radius. The argument only uses a single station pair and holds with any global topology making the normal choices in (4) consistent. In the marked sphere these choices are fixed up to simultaneous reversal by the connected assigned region.
