# R1587. The initial R1583 triple has no closed completion with reach one tenth of its whole diameter

**Status: proved within the stated scope.**

Fix the three physical pieces at $h_0=3/16$ in R1583, including its actual initial saddle yaw $\pi/3$, upper height $.92$, and improper quarter mate. Every connected compact embedded boundaryless $C^2$ surface containing these pieces has reach strictly below $.0957$ times its own diameter. The conclusion permits any connecting surfaces, arbitrary global choice of exterior normal on each as yet disconnected piece, and any resulting genus. In particular the obstruction is already present before comparing two material metrics. R1583's signed-center-to-surface inequalities remain true on the three prescribed pieces.

## Two properties of a complete embedded boundary

A connected compact $C^2$ surface embedded without boundary in $\mathbb R^3$ separates a bounded interior from the unbounded exterior. Give it its exterior unit normal $\nu$, diameter $D$, and suppose its reach is at least $R=D/10$. For any $0<r\le R$, the open ball centered at $p-r\nu_p$ of radius $r$ is inside, and the open ball centered at $q+r\nu_q$ is outside. Indeed on each normal segment of length strictly less than the reach, the nearest surface point is its base. The two open tangent balls are disjoint from the surface. Each meets its assigned component arbitrarily close to its base, hence is contained in that component. Pass to the endpoint radius by nested tangent balls. In particular every such inner and outer center have distance at least $2r$.

The closure of the bounded interior has the same diameter as the surface. A maximizing pair exists by compactness, and a member of such a pair cannot be an interior point, since a small movement away from the other member increases the separation. Thus if two inside balls have centers $c,d$ and radius $R$, the surface diameter is at least $|c-d|+2R$. We also use the elementary focal consequence $R\sup|k_i|\le1$: the tangent-ball surface inequality at each point, applied to an arclength direction and divided by the squared arclength while the second point converges to the first, bounds the absolute normal curvature by $1/R$.

## A true pair of colliding opposite-side centers

Use the centered, axis-aligned coordinates from R1537. The R1583 polar material centers are $(0,0,.92)$ and $(0,0,-.92)$. Therefore $D\ge1.84$ and $r=.184\le R$ for every candidate surface. The reference normals are the outward hard normal $\nu_H=-N_{\rm Frenet}$ of R1537, the upward graph normal $\nu_+$ of the northern disk and $\nu_-=J\nu_+$ on the southern disk.

Let $p$ be the upper hard-rim point $q=9\pi/5,\ s=\ell(q)+.08$ and $v$ the northern saddle point $(x,y)=(-.24,0)$ on its material ellipse. Direct interval evaluation gives
$$
 \big|(p+r\nu_H(p))-(v-r\nu_+(v))\big|<.324004462<.368=2r .
$$
Here the horizontal position of $v$ is $-.24(\cos(\pi/3),\sin(\pi/3))$, its height is $.92+.17(.24)^2$, and its normal is the normalized vector $(.0816\cos(\pi/3),.0816\sin(\pi/3),1)$. The true quarter computational details appear below. Applying $J$ gives the same inequality between the hard band and the southern disk. This use of $J$ requires symmetry only of the three prescribed sets.

The exterior normal on each connected piece equals its reference normal times a constant sign. If the sign on either disk equals the sign on the hard piece, the displayed two balls, or their $J$-images, belong to opposite components. Simultaneous sign reversal only interchanges which of the two is inside. This is impossible since the open balls overlap. Both disk signs must therefore be opposite to the hard sign.

## Neither remaining orientation meets the diameter and focal bounds

If the hard sign is positive, both disk signs are negative. The two true inside balls of radius $R$ at the poles have center heights $.92+R$ and $-.92-R$. The preceding diameter inequality implies
$$
 D\ge1.84+4R=1.84+.4D,\qquad D\ge 3.06666666 .
$$

If the hard sign is negative, the center of the inside ball of radius $R$ at any hard point $x$ is $x+R\nu_H(x)$. The hard point at $q=59\pi/640$ and upper offset $.08$ has horizontal length $\rho>.77343775$. The horizontal radial component $b=\nu_H\cdot x_{\!xy}/|x_{\!xy}|$ exceeds $.93043768$, where the horizontal unit vector is viewed as a vector in space. Its mate at angular offset $\pi$ has the opposite horizontal position and normal components and the same height. The line through the two horizontal positions gives
$$
 D\ge 2\rho+2R(1+b),\qquad D\ge\frac{2\rho}{1-(1+b)/5}>2.5197004 .
$$
The strict final value uses the directed endpoints before display rounding. Both lower bounds contradict a focal bound on the same initial physical hard band. At $q=199\pi/640$ and the upper offset $.08$, its actual absolute principal curvature exceeds $4.2642224484$. Consequently
$$
 D\le10/\sup|k_i|<2.34509342 .
$$
The same certified point values give a bound for the ratio on any such completion, even when the target inequality is dropped. Denote its actual reach by $r_*$. If either disk sign equals the hard sign, use ball radius $.1731$. Changing both centers from radius $.184$ to $.1731$ changes their distance by at most $2(.184-.1731)$. Hence it is below $.345804462<2(.1731)$. This forces $r_*<.1731$ and $r_*/D<.1731/1.84<.0941$. If both disk signs are negative and the hard sign is positive, the pole balls give $D\ge1.84+4r_*$, hence
$
 r_*/D\le 1/(1.84\sup|k_i|+4)<.0845.
$
If the hard sign is negative, the two hard balls give $D\ge2\rho+2r_*(1+b)$. Since $r_*\le1/\sup|k_i|$,
$
 r_*/D\le 1/\big[2\rho\sup|k_i|+2(1+b)\big]<.0957 .
$
This exhausts all sign assignments. If a prescribed rim itself is specified via the open part of its patch, the same estimates apply by continuity of the embedding, tangent plane, and second form up to that rim.

## Directed point evaluation

The original producer fixes $h=3/16$, 128-bit Arb, 40960 true quarter propagation steps and 320 angular subdivisions. The dyadic quarter-root proposal lies within $1/500$ of R1524's reference. Its error including the validated propagation is less than $8.087\cdot10^{-7}$. The R1534 enclosure supplies the position, orthonormal Frenet components, screw center and signed vertical axis. The horizontal axes are formed from the normalized projection of the first coordinate axis and its cross product with the true vertical. To compute the stated $9\pi/5$ pair it uses $q_0=3\pi/10$, index $192$, with lower offset $-.08$. It applies the true matrix $J^3$ to both the centered point and reference normal before changing to the axis frame. The transverse ruling sign reverses in each quarter. This gives precisely the registered upper offset at $q=3\pi/2+q_0$.

In the base quarter, $T,H,B,P$ denote the actual frame and position, $s=\ell(q)+v/100$, $f=\sqrt{1+s^2\tau^2}$. The centered point is $P-O+sB$ and $\nu_H=-(H+s\tau T)/f$. With the R1524 prescribed curvature $\kappa(q,h)$, the principal absolute bound at a single true point follows from R1524's matrix entries $m=-\tau/f^2$ and $n=\kappa/f-s\tau'/f^3$:
$$
 |S|_{\rm op}=|n|/2+\sqrt{n^2/4+m^2}.
$$
The finite point search evaluates these exact formulas at $q=j\pi/640$ and five offsets $v=-8,-4,0,4,8$. The proof uses the reported individual witnesses $j=59,199$ at $v=8$. Every squared modulus upper endpoint squares a nonnegative absolute upper endpoint, and the estimates used in the proof were finite. The inside-ball diameter and focal tests use one physical initial body and permit all Euclidean coordinates on a candidate completion.

Original directed producer `398c0b31d5af3b77aedf7fcea2d8ca19154b9cd0` (3872 bytes), run `48537865937`, job `149121894426`, artifact `16403370558`. The script is stored with the R1587 source closure. Its proof concerns only the fixed R1583 three-piece placement. Changing the short-axis profile, polar height or relative pose changes the tested signed centers. The intervening complete common-metric problem continues on changed physical inputs.
