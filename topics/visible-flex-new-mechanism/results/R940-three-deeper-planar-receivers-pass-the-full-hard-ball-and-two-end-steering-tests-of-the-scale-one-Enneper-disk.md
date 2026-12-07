# Three deeper planar receivers for the scale-one Enneper disk

The scale-one Enneper disk through $q=23/20$ admits three new hard placements at working radius $r=.49$. On the full continuous domains, the upper disk and each lower disk clear both signed rolling balls and both orders of opposite centers. The diameter of the convex hull of their inward balls stays below $4.8400$. Each pair of hard sites also permits two separate curvature-bounded paths that stay more than $2r$ apart, for any prescribed starting tangents. A complete isometric shoulder would have to realize all those paths on one surface.

## Three actual placements

The upper hard surface and its outward normal are
$$
F(z)=(z-\bar z^3/3,\Re z^2),\qquad
N=( -2p\cos u,2p\sin u,1-p^2)/(1+p^2),\qquad z=p e^{iu}.
$$
The receiving disk has radius $.12$, center $L$, axis $e$ and outward normal $-e$. The figures below give a lower bound on the signed-ball clearance, a lower bound on the steering expression beyond $4r$, a lower bound on ordinary point separation, and an upper bound on the diameter of all hard inward balls. All bounds cover both entire disks.

| $L$ | $e$ | Boxes / leaves | Signed clearance | Steering excess | Bare distance | Hard diameter |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| $(0,0,-2.70)$ | $(0,0,1)$ | 1024 / 514 | $>.2023815$ | $>.0603818$ | $>1.4419156$ | $<4.8388692$ |
| $(.12,0,-2.70)$ | $(-20/101,0,99/101)$ | 1590 / 797 | $>.2040426$ | $>.0601786$ | $>1.4413798$ | $<4.8398454$ |
| $(.90,0,-2.44)$ | $(-8/17,0,15/17)$ | 2896 / 1450 | $>.2023597$ | $>.0600412$ | $>1.3893274$ | $<4.8399945$ |

For each upper parameter box write $P=F(z)$ and $V=P-L+i rN+j r e$ with $i,j\in\{-1,0,1\}$. The nearest and farthest distances to the translated receiving disk are exactly
$$
\sqrt{(V\cdot e)^2+(|V\times e|-.12)_+^2},
\qquad
\sqrt{(V\cdot e)^2+(|V\times e|+.12)^2}.
$$
The certificate uses all four rational quarter-circle charts, outward-rounded 70-bit dyadic arithmetic, and all necessary choices of signs. The within-upper and within-receiver inward-ball diameters are respectively below $4.617$ and equal to $1.22$. The diameter of a convex hull agrees with the diameter of its generating set. Rotating the upper image about $L+\mathbb R e$ while applying $z\mapsto e^{i\tau}z$ to its material preserves these hard geometric inequalities for every phase. The previous nine marked upper sites still give the independent all-$O(3)$ displacement lower bound $1.666443295447$ at $\tau=\pi/4$. [Integer certificate](../scripts/r940_enclose_two_genuinely_deeper_enneper_receivers_against_all_hard_rolling_balls_and_every_two_tangent_pursuit.js) at commit `df607130b03ace598ed173d7f025e1c26cdc48e1`, blob `472e526a06d28cc3e77151c41b3fa64509c281a6`. [Upper disk and marked sites](R940-the-scale-one-radius-twenty-three-twentieths-Enneper-disk-passes-full-phase-movement-two-focal-balls-and-two-flat-receiver-windows.md).

For the steering bound, fix two sites $P,Q$, their surface normals $N,M$, and any unit initial tangents. For each unit $w$, one can turn one path toward $w$ and the other toward $-w$ along radius-$r$ arcs, then continue along straight lines. The largest adverse displacement along $w$ for the first path is at most $r(1-|N\cdot w|)$, with the analogous bound for the second. Maximizing the lower bound on their projected separation gives
$$
\max_{i,j\in\{-1,1\}}|P-Q+r(iN+jM)|-2r .
$$
The table evaluates a lower bound after subtracting another $2r$. It takes the maximum of the four lower bounds valid for every $Q$ on the receiving disk. Consequently each hard pair can evade a forced distance less than $2r$ at any two stopping times. This addresses the earlier obstruction from the original disk at height $-2.50$. [Original placement and universal obstruction](R940-two-short-initial-geodesics-rule-out-every-completion-of-the-large-enneper-and-original-lower-disk-at-the-required-diameter-scaled-radius.md).

## A full rotation of any two upper material labels

For $z,w$ on the hard disk set $d=z-w$, $m=(z+w)/2$, $a=|d|$. Write $b$ and $B$ for the smallest and largest physical chord over the full material rotation. Expanding the horizontal and vertical chord components yields
$$
 b^2=a^2\left(1-a^2/6+2|m|^2+|m^2+d^2/12|^2\right),
 \qquad B^2-b^2=a^4/3.
$$
Because $a\le2.3$ and $a^2/12<1$, the triangle inequality in the last square gives $b\ge b_0=a(1-a^2/12)$. If $b<1$, then $a<1.2$ by taking the minimum of $b_0$ on $[1.2,2.3]$. The image of the straight real material interval $[-a/2,a/2]$ has arclength $A=a+a^3/12<\pi/2$, endpoint chord $b_0$, and spatial curvature at most $2$. The curvature comparison for curves gives $b_0\ge\sin A$. Now $(\arcsin b)^2-b^2$ is increasing, and $A^2-b_0^2=a^4/3$. It follows that $B\le\arcsin b$ whenever $b<1$. This proves the entire radius-$.5$ short-chord necessary inequality for upper sites at any two phases, and therefore also the radius-$.49$ version.

## Both strong crests include their actual highest points

At each of the two strong rim labels use the physical planar frame $T,N$ and let $X'=T$, $T'=kN$, $N'=-kT$. Initially $k_0=2/(1+q^2)^2$. Over $\delta=.018$ change $k$ from $k_0$ to $-1/R$ with $S(t)=10t^3-15t^4+6t^5$ on the rescaled interval, and then keep it constant. The initial position and two radial traces match the true donor. For either $R=.501$ or $R=.510$ the tangent begins at angle $2\arctan q$ and has passed horizontal by arclength $.90$. Indeed $2\arctan q=\pi/2+2\arctan(3/43)<1.712$, and its later angle is $2\arctan q+k_0\delta/2-(s-\delta/2)/R$.

The actual inward centers follow $C'= (1+rk)T$. Their displacement through the first highest point is bounded by
$$
 \delta[1+r(k_0-1/R)/2]+(.90-\delta)(1-r/R).
$$
This is less than $.031$ at $R=.501$ and less than $.046$ at $R=.510$. The two old strong inward centers are less than $2.27$ apart. Adding both complete strong curves and all their inward balls therefore costs a total convex-hull diameter below $4.871$ at $R=.501$, or $4.886$ at $R=.510$, for each of the three receivers. These bounds include the centers at the new highest points. The regions between strong and weak material meridians have their own geometric constraints.
