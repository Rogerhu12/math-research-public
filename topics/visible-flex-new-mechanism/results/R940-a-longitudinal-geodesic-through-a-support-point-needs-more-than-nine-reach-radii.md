# A longitudinal geodesic through a support point needs more than nine reach radii

**Proved.** Let $M\subset\mathbb R^3$ be a connected closed $C^2$ embedded surface of reach at least $r>0$. Suppose a simple closed curve $B$ on $M$ bounds a compact smooth disk on the bounded side, transverse at its boundary with interior disjoint from $M$. Let $G$ be a simple closed geodesic on $M$ crossing $B$ transversely an odd number of times. If $G$ contains a point $p$ of a supporting plane of $M$, then
$$
                                  |G|>9.01r .                               \tag{1}
$$
The same conclusion holds if a family of such geodesics of common length covers $M$. There is no mirror assumption and no requirement that $G$ be planar.

For example, let a torus with the given reach have
$$
 g=ds^2+R(s)^2d\theta^2,\qquad
 X(s+L,\theta)=X(s,\theta+\gamma),\qquad X(s,\theta+2\pi)=X(s,\theta)
$$
with $R>0$ of class $C^2$, and let $B$ be an angular orbit as above. Write $d_\gamma=\min_{j\in\mathbb Z}|\gamma-2\pi j|$. Then
$$
             L^2+\frac{L d_\gamma^2}{\int_0^L R^{-2}\,ds}>(9.01r)^2.         \tag{2}
$$
In particular for an orthogonal untwisted search at $r=D/10$ the common length of the longitudes must exceed $.901D$. This is independent of the [nested-perimeter test](R940-a-mirror-across-the-compressing-circles-of-a-thick-torus-forces-a-twenty-percent-perimeter-gap.md).

## Linking and the inner ball

Normalize $r=1$ and write $N$ for the outward unit normal of $M$. For $0<t<1$ the offset $B_t=B+tN$ lies at distance $t$ on the exterior side and $N$ has derivative of norm at most one. These follow from the two-sided normal tube as in the [angular test](R940-a-quantitative-all-frequency-closure-test-for-meridian-orbits-of-a-Killing-torus.md).

Every continuous spanning disk of $G$ meets $B_t$. Indeed the disk of $B$ prolonged by its exterior normal cylinder to $B_t$ meets $G$ in odd parity. At the seam this can be read after smoothing the collar, keeping its trace $B$ on $M$ and transversality, since the original inward derivative into the disk has a strictly inward normal component. The two disk boundaries therefore link modulo two. Equivalently, if a spanning disk of $G$ avoided $B_t$, put its map in general position with the prolonged disk, fixing $G$ and keeping the avoidance by compactness. The inverse image would be a compact one-manifold with an odd number of boundary points. For this argument one may approximate a continuous disk in Euclidean space by smooth maps relative to the $C^2$ boundary, using a collar first, and perturb in the interior. The same parity argument works with any simple closed curve on $M$ crossing $B$ as stipulated above.

Set $c=p-N(p)$. The open unit ball at $c$ lies on the bounded side, by taking the limit of the interior tangent balls. Span $G$ by segments from $c$. For each $t<1$ a point of $B_t$ on one of these segments is at least $1+t$ from $c$ by separation and at least $t$ from its endpoint on $G$. Thus one can take $q\in G$ with $|q-c|\ge3$ by compactness. Write
$$
                d=|q-p|,\qquad w=(q-p)/d,\qquad a=-N(p)\cdot w .
$$
The supporting plane gives $0\le a\le1$. From $d^2+1-2da\ge9$ we obtain
$$
                              d\ge a+\sqrt{8+a^2}.                          \tag{3}
$$

## Projection costs at the two ends

Run the two arcs of $G$ from $p$ to $q$ in arclength. On each put $T=G'$, $E=N\times T$ and
$$
                 x=T\cdot w,\quad y=E\cdot w,\quad z=N\cdot w,\qquad
                 N'=kT+mE .
$$
Geodesicity gives
$$
                 x'=-kz,\quad y'=-mz,\quad z'=kx+my,\quad k^2+m^2\le1.      \tag{4}
$$
The length of either arc is its projection $d$ plus $\int (1-x)\,ds$.

At $q$ the two terminal tangents make angles $\eta,\pi-\eta$ with $w$. Take the last $\eta$ units on the first arc, and the last $\pi-\eta$ units on the second arc. The turning bound $|T'|\le1$ gives a loss of at least $\eta-\sin\eta$ and $\pi-\eta-\sin\eta$ respectively, in total at least $\pi-2$. These portions leave the first $b=1.81$ units free on each arc. In fact, on an arc of length $\ell$ and terminal angle $\eta$, the projection of the final $\min(\ell,\eta)$ units is at most the integral of $\cos(\eta-v)$ backwards from $v=0$, hence at most one. If $\ell\le b+\eta$, the full projection is at most $1+b<\sqrt8$, impossible by (3).

Label the arcs so that $x_\pm(0)=\pm u$ with $0\le u\le1$. Both have $z(0)=-a$. We next show
$$
             \int_0^b (2-x_+-x_-)\,ds>2.230-2.120a.                         \tag{5}
$$

### First part of the initial turn

Let $h=1.45$. For $0\le s\le h$ put $K(s)=\int_0^s k(v)\,dv$ separately on each arc. Variation of constants in (4) gives
$$
 x(s)=x(0)\cos K(s)+a\sin K(s)
       -\int_0^s\sin\big(K(s)-K(v)\big)m(v)y(v)\,dv.
$$
Set $A^2=\int_0^s k^2$ and $H^2=\int_0^s m^2$, so $A^2+H^2\le s$. The last term in absolute value is at most
$$
          \int_0^s |m(v)|\int_v^s |k(t)|\,dt\,dv
                            \le \frac{2s}{\pi}AH .
$$
For the last inequality reflect the inner integral evenly across $v=0$ and apply the Dirichlet Wirtinger inequality on $[-s,s]$. On the plus arc this is at most $s^2/\pi$. On the minus arc add $u(1-\cos K(s))\le usA^2/2$. Their sum on that arc is at most
$$
     s^2\left(\frac u4+\sqrt{\frac{u^2}{16}+\frac1{\pi^2}}\right)
$$
by the larger eigenvalue of the two by two quadratic form in $A,H$. Thus
$$
       x_+(s)+x_-(s)
       \le 2a\sin s+s^2\left(\frac1\pi+\frac u4+
                                \sqrt{\frac{u^2}{16}+\frac1{\pi^2}}\right).
                                                                            \tag{6}
$$

### Rest of the initial turn

Since $|N'|\le1$, for $s\le\pi/2$ we have $|z(s)|\le a\cos s+\sin s$. Up to $s=\arccos a$ this follows by bounding $|z|$ by $\sin(\arcsin a+s)$. From there to $\pi/2$ the proposed bound is at least one by concavity and the endpoint values. Integrating $|x'|\le |z|$ gives
$$
 x_-(s)\le -u+a+
 \begin{cases}
       1-\cos s & h\le s\le \pi/2,\\
       1+s-\pi/2 & \pi/2\le s\le b .
 \end{cases}
$$
Use $x_+\le1$ here. Together with (6) this bounds the left side of (5) from below by
$$
 \begin{aligned}
 &2h+1-\sin h-\tfrac12(b-\pi/2)^2
           -\frac{2h^3}{3\pi}-a[2(1-\cos h)+b-h]\\
 &\quad +u(b-h-h^3/12)
          -\frac{h^3}{3}\left(\sqrt{\frac{u^2}{16}+\frac1{\pi^2}}-\frac1\pi\right).
 \end{aligned}
$$
The second line is concave on $[0,1]$ and at the endpoints equals zero and a number greater than $.017$. The first line exceeds $2.230-2.120a$. For example these inequalities follow using $3.14159<\pi<3.14160$, $\sin h<.9928$ and $\cos h>.1204$ from the alternating series. This proves (5).

Adding the two endpoint estimates to $2d$ and using (3) gives
$$
 \begin{aligned}
       |G|&>2\sqrt8+\pi-2+2.230+
                            \frac{2a^2}{3+\sqrt8}-.120a\\
           &\ge 2\sqrt8+\pi-2+2.230-\frac{.120^2(3+\sqrt8)}8>9.01 .
 \end{aligned}
$$

## The sheared period

Choose $\Delta$ congruent to $-\gamma$ modulo $2\pi$ with $|\Delta|=d_\gamma$. The length functional of a graph over one transverse period is $\int_0^L\sqrt{1+R^2\theta'^2}\,ds$. Its Euler equation with momentum $v$ gives
$$
                      \theta'=\frac{v}{R\sqrt{R^2-v^2}} .
$$
The integral of the right side increases strictly from $-\infty$ to $\infty$ as $v$ ranges from $-\min R$ to $\min R$. Divergence follows from the quadratic upper bound for $R-\min R$ near any minimum. Thus some such graph has increment $\Delta$, and it closes smoothly. The graph is a geodesic since variations in the angular direction span the normal direction within the surface modulo tangential variations. Its angular translates cover the torus by simple geodesics of the same length, each crossing $B$ once.

Convexity in $\theta'$ makes it a minimizer among graphs of the same increment. Compare to the graph with $\theta'=\Delta R^{-2}/\int_0^L R^{-2}\,ds$ and apply Cauchy–Schwarz to its length. This gives the square root of the left side of (2) as an upper bound. Applying (1) to the translated geodesic through any support point proves (2).
