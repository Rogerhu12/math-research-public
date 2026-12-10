# R1670. A four-ray obstruction independent of the floor, topology and radial continuation

Use length units in which both closed embedded surfaces have reach at least one. Assume their intrinsic lengths of material paths compare either way within factor $B=1.000003$. Four labels $P_i$ indexed cyclically by $i=0,1,2,3$ initially occupy the positions
$$
               a e_i,\qquad 2.20\le a\le 2.255 ,
$$
where the $e_i$ are unit horizontal vectors at consecutive right angles. At each label an incoming unit-speed geodesic ends in direction $-e_i$. We require only its final quarter-unit. The same four incoming paths are unit-speed geodesics in the other configuration. There the labels occupy, after one rigid motion,
$$
                  A e_i+(-1)^i Z e_z,\qquad A\ge2.74,\quad Z\ge1 .
$$
The terminal tangents there point in the respective signed vertical directions up to a horizontal component of norm at most $.16$.

**These conditions are incompatible.** No hypotheses are made on the extension of the meridians, the symmetry of the enclosed region, any signs of curvature, or the topology connecting the points. The ability to advance in arbitrary directions at the ends of the four extensions is important. We need the whole closed surface.

## Geodesic endpoints and two robustly separated sets

For a unit-speed spatial curve with curvature at most one and initial unit tangent $V$, its displacement in time $t\in[0,\pi/2]$ lies in the closed ball with center $\sin(t)V$ and radius $1-\cos t$. Indeed in any unit direction making angle $\theta$ with $V$, bound the projected velocity at time $s$ by $\cos((\theta-s)_+)$. If $\theta\ge t$ the support excess over the center is at most $\sin\theta(1-\cos t)$. Otherwise it is bounded by $t-\theta+\sin\theta-\sin t\cos\theta$, increasing for $\theta\le t$ since $\tan(\theta/2)\le\sin t$. Its final value also satisfies the bound.

In the first configuration continue the incoming geodesics by one unit to $X_i$. The corresponding endpoints in the other surface are reached from its marks by minimizing geodesics of lengths $s\in[1/B,B]$. Their initial directions differ by less than $.08$ from the respective incoming directions. Here is the calculation allowing a metric error with no bound on the connection difference. The first-phase geodesic segment of length $1.25$ is minimizing by the injectivity bound in [R1664](R1664-two-short-straight-rays-exclude-a-single-moving-throat.md). The broken path in the second phase therefore has excess at most $.25+B-1.25/B<.000007$. Use length $\delta=.025$ on both sides of the corner. Their intrinsic endpoint distance is at least $2\delta-.000007$. Their Euclidean chord is at least $2\sin((2\delta-.000007)/2)$ by the normal-ball gradient estimate of [R1659](R1659-the-two-facing-geodesics-and-the-depth-of-a-double-backing.md). The mean velocities $v,w$ on the two short pieces have norm at most one and thus
$$
 |v-w|\le\sqrt{4-(2\sin((2\delta-.000007)/2)/\delta)^2}<.046.
$$
The end tangents cost at most $\delta$ more together. This proves the claim.

In the second phase each link therefore starts with horizontal component of norm below $.24$ and signed vertical component above $.96$. Integrating the tangent angle bound, the signed vertical gain is at least $.96\sin s-.24(1-\cos s)$. The horizontal travel is at most $.24\sin s+1-\cos s$ by the displacement ball. Use $.841<\sin s<.842$, $1-\cos s<.461$. For adjacent endpoints their vertical separation exceeds $3.39$, and their horizontal separation exceeds
$$
                \sqrt2(2.74)-2(.24\cdot.842+.461)>2.54.
$$
The Euclidean chord exceeds $4.23$ and their intrinsic distance back in the first phase exceeds $4\pi/3$. Consequently any two points reached from adjacent $X_i,X_{i+1}$ in lengths at most $\pi/6$ each have intrinsic separation greater than $\pi$. Their Euclidean distance must be at least two by R1659. This applies to **every pair of choices** in the two surface disks.

## A tangent-plane cost for each edge

Take $D=X_j-X_i$ for $j=i+1$ cyclically, $d=|D|\ge2$ and $v=D/d$. Write $\Pi_k$ for orthogonal projection to the tangent plane at $X_k$, $u=\Pi_i v$, $w=\Pi_j v$ and $q=|u|^2+|w|^2$. Advance from the two points with tangent displacements $u/2$ and $-w/2$, meaning geodesics of lengths $\arcsin(|u|/2),\arcsin(|w|/2)$ in the indicated directions. Zero means no step. The two displacement balls have radii with sum at most
$$
 b=\frac{q}{4(1+\sqrt3/2)}.
$$
By the two-disk separation, $|D-(u+w)/2|\ge2-b$. Squaring and using $|u+w|^2\le2q$ yields
$$
                     d^2-4\ge (d-1.036)q.                           \tag{1}
$$
Indeed the loss coefficient is at most $1/2+1/(1+\sqrt3/2)<1.036$.

The first-phase displacement balls give $|X_i-(a-\sin 1)e_i|<.46$, so $d<4$. From $d-2=(d^2-4)/(d+2)$ we obtain
$$
                  d^2-4\ge .964 q + .160 q^2 .                     \tag{2}
$$
For this, first apply (1) using $d\ge2$ and then substitute the resulting lower bound on $d-2$ once more. The near equality $d\approx2$ therefore requires the chord to be almost normal to **both** tangent planes.

## Simultaneous cost at all four corners

Write $\langle\cdot\rangle$ for the average over the four cyclic indices. Set $d_i=|X_{i+1}-X_i|$, $L_i=|X_{i+1}-X_{i-1}|$, and let $\theta_i$ be the angle between the two outgoing chords at $X_i$. For any unit normal, the sum of the squared tangent projections of those two unit directions is at least $1-|\cos\theta_i|$. Indeed the largest eigenvalue of the sum of the two unit rank-one projectors is $1+|\cos\theta_i|$. Thus
$$
 \langle q\rangle\ge1-\langle|\cos\theta|\rangle,\qquad
 8|\cos\theta_i|\le d_i^2+d_{i-1}^2-L_i^2+2(L_i^2-8)_+ .          \tag{3}
$$
The latter uses the cosine law, $d_i,d_{i-1}\ge2$ and the two possible signs.

Set $R=1.414$, $b=.46$ and write $X_i=r_i e_i+t_i e_{i+1}+z_i e_z$. The displacement ball and the unit length imply
$$
    1.2\le r_i\le a-\sin 1<R,\qquad t_i^2+z_i^2\le b^2 .
$$
Put $f_i=R-r_i\ge0$ and $h_i=z_i+z_{i+1}$. Expanding the four chord squares gives
$$
\begin{split}
 d_i^2&=(r_i+t_{i+1})^2+(r_{i+1}-t_i)^2+(z_i-z_{i+1})^2,\\
 \Delta&=2R^2+4b^2-\langle d^2\rangle\\
 &\ge [2(R+1.2)-4b]\langle f\rangle
                 +2\langle t^2\rangle+\langle h^2\rangle\ge0 .
\end{split}                                                        \tag{4}
$$
In the mixed part replace $r_i$ by $R-f_i$. The constant contributions cancel in the cyclic sum and the others cost at most $4b\langle f\rangle$. The vertical differences use $(z_i-z_{i+1})^2=2z_i^2+2z_{i+1}^2-h_i^2$.

Also $\langle L^2\rangle\ge4R^2-8R\langle f\rangle$ by retaining just the two opposite radial components. As $4R^2<8$,
$$
 (L_i^2-8)_+\le2(t_{i-1}^2+t_{i+1}^2)+2(h_{i-1}^2+h_i^2)
$$
by $z_{i-1}-z_{i+1}=h_{i-1}-h_i$. Substitute in (3). Since $R<2(R+1.2)-4b$, equation (4) gives
$$
 8\langle|\cos\theta|\rangle
   \le 8b^2-2\Delta+8R\langle f\rangle+8\langle t^2+h^2\rangle
   \le 8b^2+6\Delta .
$$
In particular $\langle q\rangle\ge .7884-.75\Delta$. Now $0\le\Delta\le2R^2+4b^2-4<.846$ so this lower bound is positive. By averaging (2) and using convexity we require
$$
 .846>\Delta+\langle d^2\rangle-4\ge
 \Delta+.964(.7884-.75\Delta)+.160(.7884-.75\Delta)^2 .
$$
The right side increases on this interval and exceeds $.859$ at zero. This contradiction proves the obstruction.

## Application to a single fourfold aperture

For example consider the four central straight rays ending at axial radius $1-V$, with $.421<V<.422$, and a quarter-sector shift to alternating high and low points at horizontal radius $>.710$, absolute height $>.259$ and terminal horizontal speed at most $.16$. The entrance meridians are unit-speed geodesics at both poses. For any completed reach at least $.2576$ use $.2576$ as the length unit. We have $2.20<(1-V)/.2576<2.255$ and both far bounds hold. Thus even changing the lower face arbitrarily cannot close such a motion at this reach. This applies whenever the whole initial diameter is at least $2.576$ under the stated target. The argument is conditional on the entrance traces, with no reliance on a numerical integration of a fan.
