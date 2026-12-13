# Seven lateral disks balance the entire area and total mean curvature during a large exact endpoint reversal

**Proved by construction.** There is a smooth embedded sphere moving continuously in spatial $C^2$ with
$$
 D_0<9.976,\qquad \operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.005,\qquad \delta_{\rm E}>.63 .
$$
Both displacements are certified at the last time. The initial and final induced metrics agree **exactly at every material point**. Throughout the motion both surface area and the integral of signed mean curvature are constant. One can also keep the area element fixed at every material point. The full metric at intermediate times remains to be controlled.

This changes the physical shell of the [two reversing polar profiles](R940-two-reversing-polar-profiles-on-a-closed-thick-sphere-with-exactly-isometric-endpoints.md). Those two polar reversals alone change the total mean curvature between the endpoints. Merely changing the intervening material correspondence would leave that change intact. We give each of seven new disks an independent physical shape, rotating the assignment of the area among the disks during the motion. The number of disks, the peak of the total mean curvature during the reversal and the actual width available for each disk enter the construction.

## Stationary body and its nine planar seats

Use Cartesian coordinates $(x,y,z)$ with transverse vector $v=(y,z)$. Let $e_j$ be seven unit transverse directions equally spaced around the circle. Use the constants
$$
 X=2.48,\quad b=3.12,\quad Y=2.816,\quad L=1.34,\quad
 d=.2475,\quad R=1.002,\quad A=X+R,\quad k=.998 .
$$
Take the solid core
$$
 |x|\le X,\qquad |v|\le b,\qquad
 e_j\cdot v\le Y+d(|x|-L)_+^2 \quad(0\le j<7). \tag{1}
$$
Start with the outer parallel surface at distance $R$. At most one of the seven cuts is active anywhere, since $Y>b\cos(\pi/7)$. No cut is active on an axial end since $Y+d(X-L)^2=3.137651>b$. All core points $p,p'$ and active unit outward normals $N$ at $p$ satisfy
$$
 4R N\cdot(p'-p)\le |p'-p|^2 . \tag{2}
$$
The cylindrical and end normals are supporting. For a cut this follows by the quadratic upper Taylor estimate and $4Rd<1$. The other possible active normal at a cut is cylindrical, with nonnegative dot product against the cut normal, so normalization of any positive combination preserves (2). Every exterior nearest-foot normal is in the active cone. Indeed the inward radial direction strictly decreases every active constraint, for the cuts by $Y>d(X^2-L^2)$. Thus the cone of linearized feasible velocities is the closure of the strictly feasible ones, and taking its polar gives the assertion. The same strict radial condition gives a star-shaped solid with zero in its interior.

Expansion of squared distances in (2) gives strict uniqueness of the foot along each active normal at distances in $(0,2R)$. Thus projection to the core is unique throughout that exterior range. On compact subranges it is Lipschitz by adding the two normal inequalities for a pair of feet. The parallel surface is $C^{1,1}$ there by the distance gradient formula. It bounds a ball topologically, since the parallel solid is strictly star-shaped about zero. For instance contracting any point of the parallel solid by a factor strictly between zero and one puts it in the open parallel solid by star-shapedness of the core and contraction of the added ball. All signed normal levels at depths $|\tau|<R$ of the starting surface are exactly the parallels of (1) at distance $R+\tau$.

The axial end planes $x=\pm A$ contain full disks of radius $b$. On each transverse side use coordinates $y=e_j\cdot v$ and $z$ orthogonal to that direction in the transverse plane. The plane $y=Y+R$ contains the full disk $x^2+z^2\le L^2$ of the surface, since
$$
 \sqrt{Y^2+L^2}<3.119<b,\qquad L<Y\tan(\pi/7).
$$
The other cuts have slack on the corresponding core disk. The nine new disks will be slightly smaller than these planar seats.

## Accounting on a disk

Measure radial arclength $s$ outward from the center of a rotational disk. In coordinates consisting of the outward axial height $x$ and radius $r$, take
$$
 x'=\sin\Theta,\qquad r'=\cos\Theta>0,
$$
with $\Theta=0$ near the outer boundary and at the center. The unit normal has components $(\cos\Theta,-\sin\Theta)$ in this meridian plane. In the convention of the derivative of the outward normal the two principal curvatures are $-\Theta'$ and $-\sin\Theta/r$. Integrating by parts gives
$$
 \int 2H\,dA=-2\pi\int G(\Theta)\,ds,\qquad
 G(t)=\sin t-t\cos t . \tag{3}
$$
The stationary plane disk contributes zero. This is why reversing two identical positive polar angles with no other change would fail to preserve the integral. Use
$$
 J(t)=\int_0^t G(v)\,dv=2(1-\cos t)-t\sin t.
$$

## Two main disks

Set $U_0=3.5$ and $a=.528$. For a pulse $p_{l,c}(s)=\min(ks,k(l-s),c)$ on $[0,l]$, zero outside, write $D(l,c)$ for its integral of $1-\cos p$, $W(l,c)$ for its integral of $G(p)$. With $q=\min(c,kl/2)$,
$$
 D(l,c)=2(q-\sin q)/k+(l-2q/k)(1-\cos q),\qquad
 W(l,c)=2J(q)/k+(l-2q/k)G(q).
$$
The main seat radius is
$$
 B=U_0-D(U_0,a)\in(3.1189719,3.1189721).
$$
Use a variable meridian length $U\in[3.47,3.5]$. First consider a positive pulse of length $U-l$ followed by a negative one of length $l$, $0\le l\le U/2$. Solve for their common truncation $c$ by
$$
 D(U-l,c)+D(l,c)=U-B,\qquad
 T(U,l)=W(U-l,c)-W(l,c). \tag{4}
$$
There is a unique solution $.45<c<.688$. The deficit is increasing with $c$ because the longer pulse has an open plateau even at $.688$. For fixed $c$ the deficit of a single pulse is convex in length. At $.45$ even $D(U,.45)<.289$ is too small. At $.688$ the minimum sum $2D(U/2,.688)$ exceeds $U-B$, since the difference decreases with $U$ and exceeds $.00032$ at $U_0$.

Use this angle $\Theta$ on one axial disk, and its reverse $\Theta(U-s)$ on the other. In the second half of the motion use the negatives in reversed order. The positive axial coordinate in absolute value starts at $A-\int_0^U\sin\Theta$ and ends at $A$. Both radial functions start at zero and end at $B$. Their values at corresponding reverse stations sum to $B$, so the pair of disk areas is
$$
 2\pi BU .
$$
Their contribution to (3) together is $-4\pi T(U,l)$ in the first half, and its negative in the second.

The following estimates and monotonicities will select actual paths in the parameter space.

1. At $U=U_0$, $T(U_0,0)\in(.1292462,.1292464)$ and $T(U_0,.35)\in(.1375,.1378)$. For the latter test $.5708<c<.5710$ by substitution. On $0\le l\le.35$ one has $c\in[.528,.571]$, by convexity in length and (4). The short pulse has no plateau. With $q=kl/2$, implicit differentiation gives
$$
 \partial_l T=(q+c)\cos q-\sin q-\sin c> .01 .
$$
Indeed $c-\sin c\ge .528-\sin(.528)$ and $(q+c)(1-\cos q)<.012$.

2. With $U_0$ fixed, $0\le T(U_0,l)<.150$ everywhere. Nonnegativity follows from monotonicity of $W$ in length. For the upper bound use the longer pulse alone. At given deficit $D_1$ its contribution is
$$
 V(c,D_1)=2J(c)/k+\big[D_1-2(c-\sin c)/k\big]\frac{G(c)}{1-\cos c}.
$$
It increases with $D_1$ and with $c$ on the feasible range. In the $c$ derivative the first two terms cancel and $G(c)/(1-\cos c)$ is increasing as the average of $t$ with weight $\sin t$ on $[0,c]$. The following table gives bounds using the upper endpoints of both arguments.

| Range of $c$ | Upper bound for $D_1$ | Upper bound for $V$ |
|---|---:|---:|
| $c\le.62$ | $.381029$ | $.14846$ |
| $.62<c\le.64$ | $.381029-.0141$ | $.14640$ |
| $.64<c<.688$ | $.381029-.0252$ | $.14983$ |

The deductions for the last two rows hold because at $(l,c)=(.7,.62),(.85,.64)$ the sums in (4) exceed $.38212,.38165$ respectively. Hence the short pulse has length above $.7,.85$ respectively, giving at least the indicated deficit. If $l\ge1.5$ both pulses have plateaus and $T=(U_0-2l)G(c)<.053$.

3. For $l\le1.5$ and fixed $l$, $T(U,l)$ is increasing with $U$. At fixed $c$ the derivative of the left side of (4) in $U$ is $1-\cos c<1$, so $c$ must increase. The direct length derivative of $T$ is $G(c)>0$. Its $c$ derivative at fixed lengths is $c\sin c$ times the difference of plateau lengths, nonnegative. This also gives a positive uniform lower bound for the increase.

All the numerical bounds above and below can be checked with the alternating series for sine and cosine through degrees 19 and 18, with the next term as error. The arguments in the pulse tests have magnitude below one.

## Smoothing without losing the scalar controls

For clarity, implement the following common smoothing in (4). Use length $U-2\epsilon-l$ for the longer pulse and $l$ for the shorter one, put padding $\epsilon$ on the two exterior ends and convolve with a smooth even nonnegative kernel of total mass one supported on $[-\epsilon/2,\epsilon/2]$. Use any sufficiently small fixed $\epsilon>0$. Solve the cosine equation using the smoothed angle on $[0,U]$ and use the actual integral of $G$ for $T$. The half-time length for the short pulse at $U_0$ is now $(U_0-2\epsilon)/2$. The equal-pulse angle at that time is odd about the midpoint. Throughout, the smoothed derivative in $s$ is bounded by $k$.

The smoothed integrals converge uniformly to the displayed ones on the indicated parameter ranges. Their first derivatives in $c,U,l$ also converge uniformly where used in the strict monotonicities. Here are details of that last assertion. Before convolution, the parameter derivatives of the padded piecewise affine angle are bounded step functions with a bounded number of jumps, away from their knots. All knot locations are piecewise affine, with uniform Lipschitz bounds. Differentiation gives no point mass at a knot by continuity. When a plateau appears or a pulse vanishes its interval has zero length and the step formulas converge in $L^1$. Padding shifts the knots by $O(\epsilon)$, changing each derivative by $O(\epsilon)$ in $L^1$ even across these transitions. Convolution of a bounded step function with a bounded number of jumps has the same $L^1$ error bound. The moving outer integration limit contributes zero for the deficit and $G$ because the exterior angle is zero. This proves the derivative assertion by the chain rule with bounded smooth factors, using one-sided derivatives at endpoints. The derivative of the deficit in $c$ has a positive uniform lower bound from the longer plateau. Thus the roots and the needed derivatives of $T$ converge by implicit differentiation. The strict bounds above persist, allowing arbitrary small slack. The smoothed $T$ is continuous through the equal-pulse point. In particular $|T(U_0,l)|<.1501$ and it stays above $-.001$ throughout the first half.

## Seven lateral disks and a convex relation between the two integrals

All seven use the same footprint radius $r_*\in(1.331,1.334)$ to be fixed below. On $0\le r\le r_*$ set $q(r)=k\min(r,r_*-r)$, with zero extension. Smooth it symmetrically by shortening its support to $[\epsilon,r_*-\epsilon]$ with the same slopes and convolving as above. For each disk independently choose $p\in[-1,1]$ and use
$$
 \sin\Theta=-p q(r),\qquad
 y(r)=Y+R+\int_r^{r_*}\frac{p q(v)}{\sqrt{1-p^2q(v)^2}}\,dv . \tag{5}
$$
This gives a smooth center and outer planar collar. Its contribution to (3) is $2\pi F(p)$ and its area in excess of the flat disk is $\pi r_*^2 E(p)$, where
$$
 F(p)=\int_0^{r_*}\left(\frac{p q}{\sqrt{1-p^2q^2}}-\arcsin(p q)\right)dr,\qquad
 E(p)=\frac{1}{r_*}\int_0^{r_*}\left(\frac{1}{\sqrt{1-p^2q^2}}-1\right)dr .
$$
The last formula uses symmetry about $r_*/2$. The two functions are odd and even respectively, strictly increasing on $[0,1]$. Write $F_1=F(1)$ and $E_1=E(1)$.

As a function of the nonnegative area variable $e=E(p)$ with $p\ge0$, $F$ is strictly convex. Indeed for $0<p<1$,
$$
 \frac{F'(p)}{E'(p)}
 =r_* p\,
 \frac{\int q^3(1-p^2q^2)^{-3/2}\,dr}{\int q^2(1-p^2q^2)^{-3/2}\,dr}.
$$
The ratio on the right is a weighted average of $q$. When $p$ increases the relative weights increase with $q$, so the average is nondecreasing. This follows by integrating the product of differences of the two increasing functions against two copies of the old probability measure. The prefactor gives strict increase.

Let $p_h>0$ be chosen by $E(p_h)=E_1/2$. Select the common radius by
$$
 5F_1+2F(p_h)=2T(U_0,0). \tag{6}
$$
Before smoothing, with $q_0=kr_*/2$ and $x=\arcsin(pq_0)$ for $p>0$, the formulas reduce to
$$
 F(p)=2J(x)/(kp),\qquad E(p)=x/(pq_0)-1 .
$$
At $r_*=1.331,1.334$ the left side of (6) lies respectively in $(.2567,.2569)$ and $(.2594,.2598)$. These brackets follow by bisection of $E(p_h)=E_1/2$ using the increasing sine on $[0,.8]$ to enclose $x$. On the full radius interval $F_1$ is between $.04487$ and $.04538$, and $E_1<.095$, by monotonicity before smoothing. The maximum height change in (5) is less than $.510$, using $2(1-\sqrt{1-q_0^2})/k$ at the largest radius. Strict bracketing and all these bounds persist by uniform convergence, including for $p_h$ by strict increase. The intermediate value theorem fixes $r_*$ once for the entire movie.

## Continuous assignment of all nine profiles

Use the auxiliary variable $h=2T(U_0,l)$ on the first half and its negative on the second half. On the first half increase $l$ from zero to $(U_0-2\epsilon)/2$, then decrease it symmetrically on the second. At each time we impose the two exact equations
$$
 \sum_{j=0}^6 F(p_j)=\pm 2T(U,l),\qquad
 2 B U+r_*^2\sum_{j=0}^6 E(p_j)=2 B U_0+6r_*^2 E_1 . \tag{7}
$$
The signs follow the two halves. By (3)–(5) these fix the total signed mean curvature and total area. The auxiliary variable $h$ uses $U_0$ only to decide which case applies.

**First and last portions, $l\le.35$, $|h|\le6F_1$.** Keep $U=U_0$. At the start use $p_0=p_1=p_h$ and five full positive disks, and at the end their negatives. Between $5F_1+2F(p_h)$ and $6F_1$ vary just the first two disks at total excess $E_1$, with both positive. Their sum of $F$ increases strictly and continuously as their area values move from equal halves to $0,E_1$, by strict convexity. At the terminal end use the negative signs and the reversed order of the two areas, so the zero disk at $-6F_1$ is disk 1. This covers all requested values by (6) and the initial monotonicity. At $l=.35$ the magnitude of $h$ is strictly greater than $6F_1$.

**Central portion, $l\ge.35$, $|h|\le6F_1$.** Keep $U=U_0$. At $6F_1$ use disk 0 at zero and all others full positive. Follow the successive indices
$$
 0,\ 2,\ 3,\ 4,\ 5,\ 6,\ 1 .
$$
For a step from index $i$ to $j$, $i$ starts at zero and $j$ at full positive. Vary them to full negative and zero, keeping the sum of their area values equal to $E_1$. The signed sum of $F$ of this pair decreases strictly and continuously from $F_1$ to $-F_1$. This gives a continuous assignment as a function of $h$ all the way down to $-6F_1$ with disk 1 zero and the others full negative. Traversing this assignment in either direction is allowed. At the midpoint the two choices of main profiles agree by antisymmetry and the assignment has $h=0$.

**Peak correction, $|h|>6F_1$.** Here $l<1.5$ and the sign is positive on the first half and negative on the second. Keep the six nonzero disks of the corresponding junction at their full signs. Activate the remaining disk with the same sign and magnitude $p\in[0,1]$. Set
$$
 U(p)=U_0-\frac{r_*^2 E(p)}{2B},\qquad
 6F_1+F(p)=2T(U(p),l).
$$
The length stays above $3.47$. The left side increases strictly, the right side does not increase, and at $p=0$ the left side is smaller by the case condition. At $p=1$ the left side exceeds $.314$ whereas the right side is at most $.3002$. This gives one continuous root returning to zero at the junction. It solves both equations of (7) exactly. It also explains the need for a seventh disk even though only six full area values are assigned at most times.

These assignments are continuous and use the same seven material disks from beginning to end. At the two ends $U=U_0$. On the main disks the angles change to their negatives with the same arclength parameter, so $ds^2+r(s)^2d\varphi^2$ returns exactly. Use normalized meridian length during the variable-length phase with a smooth longitudinal adjustment fixed on both small end collars. For example map $s$ on $[0,U_0]$ to $s+(U-U_0)\chi(s)$ with $\chi=0$ near zero and $\chi=1$ near $U_0$, increasing with derivative at most one. On each lateral disk (5) changes $p$ to $-p$ with $r$ fixed, preserving the metric exactly at the endpoints. In particular the first two disks have the same magnitude at the endpoints individually. The stationary part never changes.

## Whole-time normal levels after all substitutions

We first keep the stationary part of the $R$-parallel of (1) unsmoothed. The nine substitutions are supported strictly inside their respective planar seats. We verify injectivity on each complete signed level $|\tau|<R$.

For a graph meridian in the above notation its normal translate has coordinates
$$
 x_\tau=x+\tau\cos\Theta,\qquad r_\tau=r-\tau\sin\Theta,\qquad
 r_\tau'=(1-\tau\Theta')\cos\Theta .
$$
Use $y$ in place of $x$ for a lateral graph. The prime here is arclength derivative. On the mains $|\Theta'|\le k$ by construction. On the laterals $\Theta'=d(\sin\Theta)/dr=-p q'(r)$ has the same bound. Because $Rk<1$ each translated disk is again a graph over **exactly the same planar footprint**, with the same angle expressed at corresponding arclength points. The bounding heights translate by $\tau$. Interior heights at fixed transverse point increase with $\tau$, with derivative $1/\cos\Theta$. On the mains the slope in the translated radial variable is at most $\tan(.688)<.823$ in absolute value. In particular
$$
 x_\tau\ge X+R+\tau-.823(B-r_\tau)
$$
on the positive main. To separate the two signs throughout the entire disk, also use
$$
 x_\tau\ge A-\sqrt{U^2-B^2}-R> .89 ,
$$
by the same integrated unit-vector inequality as in the two-profile construction. This is the absolute axial coordinate bound on the opposite main as well.

No remaining old point on the level meets either of these main graphs. Indeed, if the absolute axial coordinate is above $X$ and radius at most $B$, the distance to (1) is exactly the difference of the axial coordinate from $X$, by projection onto the planar end disk of the core. Equality to $R+\tau$ would give a point already replaced. At axial coordinate $x_*\le X$ on the new graph and transverse radius $r_\tau$, one has
$$
 X-x_*\le .823(B-r_\tau),\qquad
 Y+d(x_*-L)_+^2\ge b-2d(X-L)(X-x_*)\ge r_\tau .
$$
This point is in the core, and cannot be on the positive-distance stationary level.

For one lateral graph at any signed level use $u=\sqrt{x^2+z^2}\le r_*$. Its slope with respect to $u$ is bounded by $.90$ in absolute value since $|p q|\le .998(1.334)/2$. Its signed height above its translated boundary plane has magnitude at most $.510$. Indeed at any depth the radial graph is monotone, with the central and bounding heights both shifted by $\tau$. Therefore
$$
 y>Y-.510,\qquad y\ge Y-.90(r_*-u).
$$
Since $r_*<Y\tan(\pi/7)$ and $\cot(\pi/7)>.90$, this gives $|z|<y\tan(\pi/7)$. Thus all lateral graphs lie in disjoint open angular sectors. None meets a main graph, since $|x|\le1.334$ whereas on a main at transverse radius above $Y-.510$ we have
$$
 |x|\ge X-.823(B-Y+.510)>1.80 .
$$

For completeness, at $x^2+z^2\le r_*^2$ and $Y-.510<y\le Y$ we are in the core by the cylinder bound and the remaining cuts. For the other cuts one can use $Y\cos(2\pi/7)+r_*\sin(2\pi/7)<Y$ for the neighbors and the angular sector of the $y$ axis. The core includes the planar foot with $y=Y$. At $Y<y\le Y+2R$ this foot is nearest. The normal estimate (2) proves this up to $2R$, or use the specific cut estimate
$$
 y'-Y\le d(|x'|-L)_+^2\le d(x'-x)^2
$$
for any core point $(x',y',z')$. Beyond $Y+2R$ the distance is at least $2R$ by monotonicity in $y$ since $b<Y+2R$. Thus the only old point of the positive-distance level over the footprint on this side was its replaced planar point. This proves all mixed comparisons.

Each whole level is consequently embedded, including the base level. A point with two nearest feet at distance below $R$ would be reached along normals of the same sign, since the open segments to the two nearest feet lie on the same side of this closed sphere. This contradicts injectivity at that level. Hence the entire substituted $C^{1,1}$ sphere has reach at least $R$.

## Fixed smoothing, the witnesses and material area

Only the fixed portion inherited from (1) still needs smoothing. The substituted regions have positive planar collars. On the rest use signed distance to the stationary parallel, convolved with a smooth nonnegative kernel supported in a small ball. Near the unchanged planar collars the signed distance is affine on smaller neighborhoods and an even convolution fixes it there. Keep all nine disk regions exactly as constructed. The regular zero level converges in local $C^1$ graphs. It has principal curvature magnitudes bounded by $1/R+o(1)$ uniformly. Indeed in a tube of thickness $\eta$ about the stationary surface the signed distance has Hessian operator norm at most $1/(R-\eta)$ almost everywhere by the two tangent balls and their signed distance barriers. The bounds pass through convolution, and the gradients tend uniformly to the original unit normals. The stationary change is exactly the same for all phases.

Here is the passage to a strict common reach above one. On sufficiently small tangent graphs the uniform principal curvature bound gives the two-sided chord inequality with any fixed radius strictly between $1$ and $R$ for sufficiently small smoothing. This follows from Taylor's formula with the Hessian bound of the graph, whose metric tends to the identity with the chart slope. For pairs bounded away from coincidence the same inequality follows by compactness and $C^1$ convergence from reach at least $R$ before smoothing. The nearby graph sizes and the latter compactness argument are uniform in the family, by continuity and the common stationary smoothing. The two-sided chord inequality implies uniqueness of nearest feet below the chosen radius by expanding the squared distances. This proves the full-time reach and embedding claims for a spatially smooth motion. The two integrals remain constant because the smoothing changes only the stationary part.

Initially the main disks satisfy $|x|\le A$, $|v|\le B$, and $\sqrt{A^2+B^2}<4.68$. The lateral disks have radial bound $\sqrt{(Y+R+.510)^2+1.334^2}<4.54$. The stationary part lies in the radius $\sqrt{X^2+b^2}+R<4.988$ ball about zero. The initial diameter bound follows with slack. At the two main centers the initial and final absolute axial coordinates tend, as the fixed pulse smoothing shrinks, to $A-h_0$ and $A+h_0$ where
$$
 h_0=2(1-\cos a)/k+(U_0-2a/k)\sin a>1.5031.
$$
The distance between the two centers thus proves $\delta_{\rm mat}>3.005$ for any rigid registration. Before stationary smoothing the initial axial width is $2A$. At the last time use the absolute axial component $c$ of any unit direction and put $v_*=\sqrt{1-c^2}$. Before stationary smoothing the half-width is at least
$$
 X c+(b+R)v_* \quad(0\le c\le .5),\qquad
 A c+Bv_* \quad(.5\le c\le .85)
$$
by the stationary circles at $|x|=X$ and the rims of the main disks, respectively. In the first bound the cuts are strictly inactive on the core end circles. The two displayed expressions exceed $A+.63$ on their intervals by concavity and endpoint evaluation. For $c\ge.85$ the final polar centers alone give this strict inequality. The slack survives both smoothings. This proves the unmarked claim by directional widths.

Finally the common total area in (7) permits a fixed pointwise material area form as well, without losing the exact endpoint metric. For a direct construction let the induced area forms be $\omega_t$, with $\omega_0=\omega_1$. With respect to a fixed smooth background metric solve for a zero-mean scalar potential with Laplacian equal to the density of $\omega_0-\omega_t$, which has zero integral. The contraction of its gradient with the background area form gives a primitive $\alpha_t$ of $\omega_0-\omega_t$. Along the auxiliary parameter $s\in[0,1]$ use the vector field whose contraction with $(1-s)\omega_0+s\omega_t$ equals $\alpha_t$. Differentiating the pullback along its flow gives constant area form. The flow depends continuously in spatial $C^2$ on $t$ by the smooth spatial dependence of the constructed profiles, elliptic regularity and compactness. It is the identity at $t=0,1$ by the zero choice of potential there. This does not change any physical image or either displacement witness.

The construction preserves two global scalar constraints throughout and returns to one full metric at the endpoints. Its intermediate metrics still vary. The calculation does not assert that the intermediate surfaces admit a common small-error metric.
