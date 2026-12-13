# At most three dihedral mirrors on a thick torus with orthogonal unit longitudes

**Proved.** Suppose a $C^2$ embedded torus $S$ has reach at least a tenth of its diameter. Let
$$
 x\in\mathbb R/(2nL\mathbb Z),\qquad
 \phi\in\mathbb R/(2\pi\mathbb Z),\qquad
 g=dx^2+J(x,\phi)^2d\phi^2,\qquad J>0 ,
$$
be global product coordinates with the displayed induced metric. Let $P_j$ be planes through the vertical axis at angles $j\delta$, where $\delta=\pi/n$ and $n\ge2$. Suppose reflection in $P_j$ acts by
$$
                          (x,\phi)\longmapsto(2jL-x,\phi).
$$
Then $n\le3$.

This restricts closing a moving annulus by exact mirror copies, already at its first pose. It applies in particular to $J=J(x)$ with intrinsic angular translations, independently of the angular spectrum of its second form. It leaves open fewer mirrors, oblique registration and nonunit longitude speed varying across a meridian. In the last case the two competing distance estimates below can differ.

## 1. Finding low points with an interior center directly outside them

Scale so the reach is at least $1$ and the diameter at most $10$. Write $\rho$ for cylindrical radius, $N$ for the outward unit normal, and $\rho_{\max}=A+2$. The entire axis misses the surface since the rotation through $2\delta$ acts freely by $x\mapsto x+2L$. Thus the axis misses the compact solid bounded by $S$. Each fixed-$\phi$ longitude has nonzero winding about the axis. Its angular lift increases by $2\delta+2\pi k$ over each period $2L$ with the same integer $k$, giving winding $1+nk$. By contrast every meridian $M_x$ at constant $x$ has winding zero by homotopy to $M_0$ in the first plane.

Both open unit balls tangent at each surface point are available by reach. At a point of largest radius the inward unit center has radius $A+1$. Rotate this ball through $2\lfloor n/2\rfloor\delta$ and take the diameter of the union. The solid has the diameter of its boundary, so
$$
                 A\le \frac4{\sin(\lfloor n/2\rfloor\delta)}-1.       \tag{1}
$$

For every $x$ there is a point $p\in M_x$ with an interior unit ball centered at
$$
          c=p+t e_\rho(p),\qquad 1\le t\le A+1-\rho(p).
                                                                    \tag{2}
$$
In particular $0<\rho(p)\le A$. To see this, take a longitude and move each of its points inward by one along the normal, forming a loop of centers $c(s)$ with the same winding. Sweep to the axis by
$$
               H(s,l)=((1-l)c_{xy}(s),c_z(s)),\qquad 0\le l\le1 .
$$
The signed distance of this image to $S$ has opposite strict signs on the ends of the parameter cylinder. Approximate it uniformly by piecewise linear functions on triangulations, keeping the end signs and avoiding zeros at vertices. The oriented polygonal zero loops together represent the generator up to sign, since together with the initial end they bound the negative region. At least one loop has nonzero parameter degree in $s$. Its image under $H$ winds nontrivially about the axis and stays arbitrarily close to $S$. For sufficiently accurate approximation its nearest projection onto $S$ is continuous and preserves that winding, since $S$ is compact and disjoint from the axis. The projected loop must meet $M_x$, for every loop avoiding $M_x$ is homotopic on $S$ to a multiple of a meridian. Pass to a convergent subsequence of the meeting parameters. The limit has $H(s,l)=p\in M_x$ and the center lies directly radially outside. The center has radius at most $\rho_{\max}-1$ and distance at least one from $p$, proving (2).

For this $p$ put $s=A-\rho(p)$. Comparing $c$ with the exterior unit center $p+N$ gives
$$
             -N\cdot e_\rho\ \ge\ \frac{3-t^2}{2t}
                            \ \ge\ 1-2s .                         \tag{3}
$$
The second bound uses $t\le1+s$ and convexity in $t$.

## 2. Competing sector lengths

The $x$ coordinate is circle-valued and $1$-Lipschitz. The intrinsic distance between two points with equal $\phi$ is exactly the circle distance between the two $x$ coordinates. Their shorter longitude segment is a unit speed geodesic with ambient curvature at most one.

At a point of radius $A+2$ and its rotation by $2\delta$, the chord has length $2(A+2)\sin\delta$. Its direction makes angle at least $\delta$ with every tangent at either end since both normals are radial. Along the joining longitude of length $2L$, its first and last pieces of length $\delta$ are disjoint by $L\ge(A+2)\sin\delta\ge\delta$. On each such piece the integrated loss of projection onto the chord direction is at least $\delta-\sin\delta$ by the tangent turning bound. Hence
$$
                        L\ge L_0=(A+1)\sin\delta+\delta .           \tag{4}
$$

Any two surface points at chord distance $d<2$ have intrinsic distance at most $2\arcsin(d/2)$. Indeed the distance to the first point restricted to the surface has gradient norm at least $\sqrt{1-d^2/4}$ at the second by the unit tangent balls there. Follow its descending normalized gradient and integrate to the first point. Compactness and the nonzero gradient away from that point in this distance range justify continuation.

Take (2) at $x=L/2$. The intrinsic distance of $p$ to its reflection in **each** $P_j$ is at least $L$. One reflection has chord distance at most $2A\sin(\delta/2)$. Consequently whenever $A\sin(\delta/2)<1$ we need
$$
                 (A+1)\sin\delta+\delta\le2\arcsin(A\sin(\delta/2)).
                                                                    \tag{5}
$$
For $n\ge5$ use $A_*=4/\cos(\pi/10)-1$, so $A\le A_*$ by (1), and $A_*\sin(\pi/10)<.991$. The left side minus right side of (5) decreases in $A$. After substitution of $A_*$ and division by $\delta$ it decreases in $\delta$, since sinc decreases and $\arcsin(A_*\sin u)$ is convex from zero on $[0,\pi/10]$. At $\delta=\pi/5$ before division the left side exceeds $3.099$ and the right side is less than $2.88$. This excludes all these $n$.

## 3. The fourth mirror

Now $\delta=\pi/4$ and $A\le3$. If $A<A_0=1/\sin(\pi/8)$ apply the same monotonicity to (5) up to $A_0$. There the left side exceeds $3.33$ and the right side equals $\pi$. Thus $A\ge A_0$ and $L_0>\pi$.

Use $p$ from the same midpoint meridian. All its mirror distances are at least one by short-chord comparison. In its angular wedge write $\theta\in[0,\delta]$ for the angle from the first wall and $h_0,h_1$ for the two signed linear distances to the adjacent planes, positive inside. Then
$$
  h_0(p)=\rho\sin\theta,\quad h_1(p)=\rho\sin(\delta-\theta),
  \qquad A_0\le\rho\le A,\quad 0\le s=A-\rho<.387,
$$
$$
               |\theta-\pi/8|\le\pi/8-\arcsin(1/3)<.053.
$$
Write $\nu_i$ for the two inward plane normals and $G_i=|\nabla_S h_i(p)|$. The unit horizontal tangent
$$
           w=\frac{-N_\theta e_\rho+N_\rho e_\theta}
                    {\sqrt{N_\rho^2+N_\theta^2}}
$$
is defined by (3). The vector $\nu_0-\nu_1$ is perpendicular to the horizontal angular bisector and has length $2\cos(\pi/8)$. Thus
$$
 G_0+G_1\ge |(\nu_0-\nu_1)\cdot w|
 \ge 2\cos(\pi/8)\big((1-2s)\cos(.053)-\sin(.053)\big)
 \ge1.74-3.696s.                                                    \tag{6}
$$

Put $\epsilon=(L_0-\pi)/2$, so $.09<\epsilon<.237$. Every point within intrinsic distance $\epsilon$ of $p$ is at distance at least one from every mirror plane. Indeed its reflected partner has intrinsic distance at least $L-2\epsilon\ge\pi$. Starting at $p$ follow a unit speed geodesic for length $\epsilon$ in the direction of steepest decrease of $h_i$, choosing any direction if $G_i=0$. Continuous Christoffel symbols suffice for existence and unit speed permits continuation by compactness. Along the segment $h_i$ stays positive with $|h_i''|\le1$. Hence
$$
                         h_i(p)\ge1+\epsilon G_i-\epsilon^2/2 .
$$
Adding these inequalities and using $h_0+h_1\le 2(A-s)\sin(\pi/8)$ yields
$$
   0\ge 2+1.74\epsilon-\epsilon^2-2A\sin(\pi/8)
              +s\big(2\sin(\pi/8)-3.696\epsilon\big).
$$
The part independent of $s$ decreases with $A$ since its derivative is at most $.87\sin(\pi/4)-2\sin(\pi/8)<0$. At $A=3$ it exceeds $.056$, and the coefficient of $s$ is at least $-.111$. The right side is strictly positive. This contradiction finishes the proof.

All numerical inequalities here follow for example by $3.14159<\pi<3.14160$ and alternating Taylor bounds through degrees $11,12$ for sine and cosine on $[0,1.5]$, testing inverse sines by monotonicity.
