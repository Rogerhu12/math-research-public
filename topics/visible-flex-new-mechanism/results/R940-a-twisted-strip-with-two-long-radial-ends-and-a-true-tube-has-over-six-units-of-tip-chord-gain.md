# A twisted strip with two long radial ends and a true tube has over six units of tip chord gain

**Proved.** There is a continuous family of embedded $C^{1,1}$ spheres with a full $1.005$ tube. It has an axial contact interval of length $4.8$ where the tangent frame turns with speed below $.347$. At either end a rigid radial arm reaches a marked point at distance $8.31$ from the axis. At the initial and final poses,
$$
 D_0<9.931,\qquad \delta_{\rm mat}>3.350,\qquad \delta_{\rm E}>.784.
$$
These are simultaneous estimates. The marked bound uses a single pair. At **every** pose the intrinsic distance of that pair exceeds $13.483$, while every chord of the pair is below $11.501$. The estimates have room for smoothing. We give the normal and geometric data for an isometric connection through the axis. We do not impose a common metric on the shell here.

A feature of the construction is that the shape of the inside edge in material coordinates is just a semicircle and two straight continuations. The material of the central set can have zero width and is pinched to a point in the middle slice. We check reach also at the pinch. This is different geometry from a tube built on a single space curve.

## 1. The central set

Let $E$ be the unit vector of the axial coordinate $y$. Let $n_\theta$ and $e_\theta=dn_\theta/d\theta$ be an oriented rotating unit frame in the transverse plane. Set
$$
       b=1.005,\quad H=2.4,\quad L=6.30,\qquad
       0\le q\le .68,\quad k=\frac{q}{H(1-.55/3)}\le\frac{17}{49}.
$$
Use the map
$$
 F(x,y)=x n_{\theta(y)}+yE,\qquad
 \theta(y)=k\left(y-\frac{.55y^3}{3H^2}\right).
$$
Thus $\theta(\pm H)=\pm q$. The compact set $K$ is the image of the domain
$$
\begin{array}{ll}
 b\le x\le b+H-\sqrt{H^2-y^2} & (|y|<H),\\
 b\le x\le b+L & (|y|=H).
\end{array}                                                            \tag{1}
$$
Write $P=F(x,y)$. Call a unit vector $N$ admissible at $P$ if it has nonpositive scalar product with every one-sided tangent at $P$, including limits of normalized secants from $P$. These include all directions to points with nearest foot $P$.

We will show
$$
       2(2b)N\cdot(Q-P)\le |Q-P|^2\qquad(Q\in K) .                     \tag{2}
$$
The same holds with $2b$ replaced by any number less than $1/.49$ and $H$. We first give the local differential estimates, then prove that no separated pair lowers the radius.

## 2. Curvature estimates

On the part with two-dimensional interior write $w=\theta'$, $D=1+x^2w^2$. The orthonormal second form, up to choice of sign, is
$$
     \begin{pmatrix}0&w/D\\w/D&x\theta''/D^{3/2}\end{pmatrix}.
$$
Its norm is below $.49$, including limits at the joins. The curvature of the boundary $x=b$ is at most $b\sqrt{w^4+(\theta'')^2}<.21$, by taking two derivatives in $y$ and using speed at least one. For the semicircle on the right use
$$
     x=b+H(1-u),\qquad y=Hv,\qquad
                  u=\cos t,\quad v=\sin t,\quad |t|\le\pi/2 .
$$
On its upper half put $r=-\theta''=1.1kv/H$. In the original arclength parameter $Ht$ the velocity has squared norm $1+(xuw)^2$ and the acceleration in the moving frame has components
$$
     u/H-xu^2w^2,\quad 2vuw-xu^2r-xwv/H,\quad -v/H .
$$
Its norm divided by the squared speed is below $.49$, so the same holds for curvature. The lower half is congruent. The two continuations are straight.

For reproducibility here is a small rational verification of the two estimates involving $.49$. On the upper half divide $\tan(t/2)$ and $49k/17$ each into 64 equal intervals on $[0,1]$. Use lowercase for lower bounds, uppercase for upper bounds except for the fixed $H$ and $b$. For $\tan(t/2)$ endpoints $s,S$ take
$$
 u=(1-S^2)/(1+S^2),\quad U=(1-s^2)/(1+s^2),\quad
 v=2s/(1+s^2),\quad V=2S/(1+S^2).
$$
With $k_-,k_+$ the original $k$ endpoints, put
$$
\begin{aligned}
 x&=b+H(1-U),& X&=b+H(1-u),\\
 w&=k_-(1-.55 V^2),&W&=k_+(1-.55 v^2),\\
 r&=1.1 k_-v/H,&R&=1.1 k_+V/H .
\end{aligned}
$$
Use
$$
 M=\max(U/H-xu^2w^2,XU^2W^2-u/H),\qquad
 N=\max(2VUW-xu^2r-xwv/H,XU^2R+XWV/H-2vuw).
$$
Then $M^2+N^2+(V/H)^2<.473^2(1+(xuw)^2)^2$ on all 4096 boxes. For the surface part one must include **all** smaller radii down to $b$. Split these at $H$. In a radius range $[a,c]$ write $d=1+(aw)^2$. The two tests $z^2d^2-W^2>0$ and $(z^2d^2-W^2)^2>z^2c^2R^2d$ with $z=.487$ suffice for the norm bound. The following complete replay uses rational arithmetic.

 ```python
from fractions import Fraction as F

b, H = F(201,200), F(12,5)
for i in range(64):
    s, S = F(i,64), F(i+1,64)
    u, U = (1-S**2)/(1+S**2), (1-s**2)/(1+s**2)
    v, V = 2*s/(1+s**2), 2*S/(1+S**2)
    x, X = b+H*(1-U), b+H*(1-u)
    for j in range(64):
        k0, k1 = F(17*j,49*64), F(17*(j+1),49*64)
        w, W = k0*(1-F(11,20)*V**2), k1*(1-F(11,20)*v**2)
        r, R = F(11,10)*k0*v/H, F(11,10)*k1*V/H
        M = max(U/H-x*u**2*w**2, X*U**2*W**2-u/H)
        N = max(2*V*U*W-x*u**2*r-x*w*v/H, X*U**2*R+X*W*V/H-2*v*u*w)
        assert M**2+N**2+(V/H)**2 < F(473,1000)**2*(1+(x*u*w)**2)**2
        for a,c in [(b,min(X,H)), (H,X)]:
            if c < a:
                continue
            z, d = F(487,1000), 1+(a*w)**2
            g = z**2*d**2-W**2
            assert g > 0 and g**2 > z**2*c**2*R**2*d
```

## 3. Local normal inequality, including the degenerate sections

For all admissible normals the upper limit of
$$
                 \frac{2N\cdot(Q-P)}{|Q-P|^2}                           \tag{3}
$$
as the two points coalesce is at most $.49$. We give details because the boundary in (1) includes a cusp and a transition to a line.

Take convergent subsequences of points, normals and normalized directions in the parameter plane. The differential of $F$ has least singular value one. At interior source points the normal kills both derivatives, so the bound on the second form gives the assertion by Taylor expansion. At the side $x=b$ away from the corners, $N\cdot F_y=0$, $N\cdot F_x\le0$ and $\Delta x\ge0$. Here and below take $Q=F(x+\Delta x,y+\Delta y)$. If the limiting tangent functional $N\cdot dF$ vanishes, the linear term is nonpositive and the same second form bound suffices. Otherwise any limit direction with a nonnegative first order contribution must be tangent to that side, so use the curvature bound of the side itself. At either fixed corner $(b,\pm H)$ both inward coordinate directions are available, and the same argument applies on the resulting quadrant. On the horizontal coordinate line the image is straight.

At the right curved edge away from its horizontal ends use local coordinates in which the parameter edge is a graph and the domain lies on one side. The following argument also treats sequences of source points on that edge tending to the pinch or either end. Near the pinch take $x$ as a graph over $y$. Near the positive end take $y$ as a graph over $x$, extended constantly at $H$ for $x\ge b+H$. The domain near this graph lies **above** it, including the zero width extension. Reflect the coordinates for the other end. Each graph is $C^{1,1}$. At source points on the curved part the normal kills the edge tangent and has nonpositive pairing with the inward coordinate direction. Write the parameter difference as a change along the graph plus a displacement in this inward coordinate. The linear contribution of the latter is nonpositive, while the graph departure from its tangent is quadratic. When the limiting functional $N\cdot dF$ vanishes this graph departure contributes $o(|Q-P|^2)$ and one uses the second form. Otherwise the only limit directions needing a quadratic estimate are tangent to the edge. In those directions the inward displacement is $o(|Q-P|)$, so replacing $Q$ by the corresponding edge point costs at most $o(|Q-P|^2)$ in the numerator, apart from the nonpositive linear contribution. The second-order estimate follows from the curvature of the edge, including its tangent straight continuation. Indeed in edge arclength the velocity is Lipschitz with constant $.49$, and chord and arclength have ratio tending to one.

There are two exceptional source positions.

* At $(b,0)$ both signs of the axial tangent are available. The admissible normal kills $F_y$, with unrestricted horizontal-coordinate pairing. For $Q$ tending to the pinch,
$$
       0\le\Delta x\le (\Delta y)^2/(2H)+O((\Delta y)^4).
$$
Thus the quadratic contribution is bounded by the larger of those from the two sides $x=b$ and $x=b+H-\sqrt{H^2-y^2}$, which have the same speed and tangent there.
* At the join to a straight continuation and on that continuation the normal kills the radial tangent but need not have a sign on $F_y$. For sources there and targets on the two-dimensional part near the join,
$$
            |\Delta y|\le (\Delta x)^2/(2H)+O((\Delta x)^4).
$$
Indeed the curve starts with that quadratic departure, and the source can be farther out along the straight ray. Since $F_{xx}=0$, the upper limit in (3) is bounded by $|F_y(b+H,\pm H)|/H$ at the join. This equals the bound by acceleration at the end of the semicircle in Section 2. For points on the same straight continuation the numerator vanishes.

These cases also show that each admissible normal is a genuine local nearest-point direction. At fixed $P,N$ sufficiently small normal distances make $P$ the unique global foot by compactness away from $P$.

## 4. Excluding a global obstruction

We recall the elementary radius argument. Suppose (3) exceeded the reciprocal of some $R<1/.49$ with $R<H$. Take the infimum $a<R$ of the positive quotients $|Q-P|^2/[2N\cdot(Q-P)]$. By the local bound the minimizing points stay separated, so $a>0$. In a limiting triple the ball at $P+aN$ of radius $a$ is empty of $K$ in its interior by the inequalities along the sequence. Thus the limiting normal is admissible and there are at least two nearest points. No smaller distance allows multiple nearest points.

At this first distance any two distinct nearest points must be antipodal on the ball. Here are details. The local bound makes the nearest set finite, since any two such feet realize the same radius quotient. If a nonantipodal pair exists take two unit directions $u,v$ from the center to the feet with largest mutual scalar product among distinct directions. The vector $u+v$ has strictly larger projection on both of these than on any other foot direction. Move the center by
$$
                       \epsilon(u+v+t(u-v))
$$
for $t$ in a sufficiently small fixed symmetric interval. The two selected feet have positive directional projections throughout and dominate all others. In small disjoint compact neighborhoods of the finitely many feet, the squared distance minima have first variations given by the feet themselves, uniformly for this interval of directions. This follows by compactness since each minimizing point in its neighborhood tends to the original foot. Away from the neighborhoods there is a strict distance gap. For small $\epsilon>0$ the two selected local minima exchange order across the interval, both below the old squared distance. At equality we have a closer multiple projection, impossible. This proves the assertion.

Consequently one needs distinct points whose chord in **both** directions is admissible, of length $2a<2H$. Write them as $P=F(x,y),Q=F(X,Y)$ and suppose $y<Y$. For the chord from $P$ one has
$$
 (Q-P)\cdot F_y(x,y)=Y-y+xX\theta'(y)\sin(\theta(Y)-\theta(y))>0.
$$
For the reverse chord the pairing with $-F_y(X,Y)$ is also positive. We used monotone angles with total range below $\pi$. Hence neither point can admit an axial variation toward the other at fixed radius. By (1) this puts the lower point on the lower curved edge or its straight continuation and the upper on its upper counterpart, both with radius strictly above $b$. At both points decreasing the radial coordinate is allowed. With $\Delta=\theta(Y)-\theta(y)$, admissibility now gives
$$
                    X\cos\Delta\ge x,\qquad x\cos\Delta\ge X .
$$
It follows that $x=X$ and $\Delta=0$. The chord is axial. On the curved edges away from their horizontal ends the boundary tangent has nonzero axial component, so both points must lie at $|y|=H$, contradicting the length bound. With $y=Y$ the radial segment between the points is in the set, also excluding the pair.

This proves (2) with the claimed margin. In particular any point with distance below $2b$ has a unique projection on $K$ and every admissible normal segment up to that length has its stated foot.

## 5. The actual shell and the two arms

Take the boundary of $K+\overline B_b$. The preceding normal coordinates give a $C^{1,1}$ surface of reach at least $b$. For clarity, at distances strictly between zero and $2b$ the distance to $K$ has gradient the unit displacement from the unique projection. On compact subannuli the projection is Lipschitz by adding the two normal inequalities (2) at its feet. The sphere of level $b$ has distance $|d_K-b|$ from any point in this range, by the Lipschitz bound and the normal segment. A second minimizing point on the level would also use a normal line, contradicting uniqueness of the coordinates. The level varies continuously in $C^1$ charts by compactness and uniqueness of the projection for the moving sets. It is a topological sphere. At $q=0$ the planar $b$-neighborhood of (1) retracts to that set by the same nearest projection, hence is contractible by radial contraction to $x=b$ and contraction of the interval. It is a compact planar region with regular boundary, thus a disk. The spatial level is its double, by taking the two heights $\pm\sqrt{b^2-d_K^2}$ over the plane. For the other parameters the topology persists in the local $C^1$ charts by small transverse graph identifications.

At $x=b$ the direction $-n_{\theta(y)}$ is admissible. The true shell therefore contains the entire line $yE$, $|y|\le H$, with that normal. Its tangent plane contains $E,e_{\theta(y)}$ and $|\theta'|\le17/49$. At either end the arm $b\le x\le b+L$ rotates rigidly through angle $\pm q$. The actual tip labels on the offset are
$$
                    (L+2b)n_{\pm q}\pm H E .
$$
Indeed the radial outward direction is admissible at the free end of each arm. A neighborhood of each tip rotates rigidly, containing a fixed part of a sphere of radius $b$. More generally every full radius-$b$ cylindrical piece over $b+H<x<b+L$ rotates rigidly. The nearest normal is perpendicular to that line and all such directions are admissible there.

At $q=0$ two opposite corners of the rectangle enclosing (1) give the core diameter. Addition of the ball adds $2b$ to the diameter. Thus
$$
             9.9302<D_0=2b+\sqrt{L^2+4H^2}<9.9303.
$$
The tip chord increases from $2H=4.8$ to
$$
             11.5001<2\sqrt{H^2+(L+2b)^2\sin^2(.68)}<11.5002 .
$$
These bounds follow by the alternating sine series through degree 11 with the next term and squaring. Half of its increase bounds from below the maximum marked displacement against any rigid motion. Half the increase of the tip chord over the initial **diameter** bounds the unmarked Hausdorff displacement from below.

For the intrinsic check every point of the solid at world height zero is of transverse radius at most $2b$. Indeed a center contributing there must have $|y|\le b$ and the largest possible radius is bounded by
$$
        b+H-\sqrt{H^2-y^2}+\sqrt{b^2-y^2}\le 2b .
$$
A path between tips must cross that plane. Each part has length at least $\sqrt{L^2+H^2}$, giving the stated $13.483$ lower bound, uniformly over the motion. This leaves a large distance margin at the two marks causing the displacement. It does not assert the same margin for the full cylindrical parts. In particular these contain inward-facing points next to the ends of the semicircle, where a separate test is necessary before fixing their labels in a metric construction.
