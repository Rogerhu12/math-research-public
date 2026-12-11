# R1710. An oblique weld cannot change the screw axis of a moving circular window

This concerns the large physical input of [R1709](R1709-three-moving-arms-of-a-polar-disk-with-a-common-metric-and-a-full-signed-tube.md), including the three curved continuations of [R1708](R1708-two-controllable-exit-functions-on-the-moving-polar-windows.md). It also applies to any circular cylindrical patch of fixed positive curvature whose ruling direction rotates in the material through an open interval.

Consider a family of spatial $C^2$ immersions with one common metric, continuous in spatial $C^2$. Use connected pieces on which one **fixed material field** $U$ is carried to an ambient infinitesimal Euclidean motion at each time:
$$
       dF_t(U)=\omega_t\times F_t+v_t.                                 \tag{1}
$$
The vectors on the right are constant in space, separately on each piece. They may vary freely with time. Thus a surface of revolution, a screw surface with varying pitch and a piece extruded by translation are all allowed. We require $U$ to be $C^1$ and nonzero in the interior and regular up to the open edges used to pass between pieces. Different pieces may have entirely different fields. Seams are regular smooth arcs, with **no requirement that either orbit foliation follow the cut**. The one-sided first and second spatial jets are the jets of the same material immersion. Use the actual induced connection.

Start from the circular window just described. Use its straight development and a constant unit material direction as the first generator. Parametrize a smaller interval by the true angle of its turning ruling, chosen strictly monotone. Then the following assertions hold.

1. After any finite chain of such pieces joined along open edges, the screw axis on the last piece is precisely the incoming cylinder axis on an open phase interval, and its axial speed is not identically zero on any smaller interval there. In fact one can retain an open subinterval of **any** initial open phase interval. A whole active patch of a different axis cannot be reached in this way.
2. At every point of the last regular piece, including its regular boundary, the principal frame cannot stay fixed in the material throughout the motion. In particular no such chain ends on a rigidly carried backing, even by a single $C^2$ contact at a fixed common material point. This also excludes a terminal pure translation patch with prescribed material translation field.
3. No closed surface containing the window can be assembled entirely from a finite connected network of these pieces. Here the open-edge adjacency graph is connected and the fields are bounded up to the remaining vertices. In particular regular finite subdivisions with smooth fields extending up to their corners are covered.

No assumption of spatial analyticity, symmetry between the two sides of a seam, differentiability in time or small amplitude is used. The special rotating circular input is important. The result concerns registered symmetries as in (1), leaving general two-dimensional continuations open.

## A directional derivative available at a spatial $C^2$ weld

Suppress $t$ for now. Put $r=|U|$, $\tau=U/r$, $J$ positive rotation by $\pi/2$ in the material plane and $E=-J\tau$. Take the ambient normal $N$ from the same orientation and let $S$ be the shape operator with $dN=-dF\,S$. Use the frame $(E,\tau)$ and entries $(l,m,n)$ of $S$. By (1), $U$ is Killing and
$$
      \nabla_X U=pJX,\qquad p=dr(E),\qquad dr(\tau)=0,\qquad c=p/r.
$$
Differentiating (1) in spatial directions gives
$$
       \omega/r=-dF(J S\tau)+cN.                                       \tag{2}
$$
In particular $S\tau$ is $C^1$ along any regular edge, as seen by projecting the **constant** vector $\omega$ tangentially and dividing by $r$. The vector $\omega$ is uniquely determined and continuous in time by (2). The same is true of $v$ by (1).

Let $W$ be the unit tangent of the edge. Even if the whole $S$ is only continuous, there is an ordinary identity on that curve:
$$
      \nabla_W(S\tau)-S\nabla_W\tau=c(JS-SJ)W .                          \tag{3}
$$
Indeed differentiate the tangential projection of (2). The tangential derivative of $-dF(JS\tau)$ is obtained from that of $\omega/r$ and the term $c\,dF(SW)$. Only continuity of $c$ is needed since a normal coefficient difference disappears under tangential projection. This gives $\nabla_W(S\tau)=cJSW-(Wr/r)S\tau$. Subtract $S(cJW-(Wr/r)\tau)$.

## What an arbitrary change of orbit direction requires

At a seam suppose the incoming principal axes at each point are not fixed throughout the phase interval. This means there is no single orthonormal material pair diagonalizing all its $S_t$ there. Write $B=JS-SJ$.

If the two unit directions agree along an arc after reversing the second generator as necessary, (3) gives $(c_1-c_2)BW=0$. At any point some phase is nonumbilic and $B$ then has no kernel in dimension two. Thus $c_1=c_2$. By (1) and (2), the two ambient generators divided by the respective $r$ at any one point coincide, since both their angular vectors and their values there agree. Their axes are identical whenever the angular vector is nonzero.

Otherwise restrict to an open subarc of linearly independent directions. Since both $S\tau_i$ are $C^1$ there, so is the whole $S$ along the arc. The two equations (3) give, at a fixed point,
$$
          \nabla_W S=(BW)\otimes\eta,\qquad
                         \eta(\tau_i)=c_i .
$$
If the fixed covector $\eta$ were nonzero, symmetry of the left side would force $B_tW$ into the same fixed line for every phase. The linear map from trace-free symmetric matrices $D$ to $(JD-DJ)W$ is an isomorphism of real planes. Thus the trace-free parts of all $S_t$ would lie on a single line, contradicting the varying principal axes. Consequently $c_1=c_2=0$ on this whole subarc.

Also $K=0$ there. To see this, choose one of the fields transverse to the arc near a given point. Its length is constant along the arc there since $p=0$, and constant on its flow lines by the Killing equation. Hence the length is constant on an interior open strip meeting the arc. A constant-length nonzero Killing field is parallel in dimension two. The strip is flat and Gaussian curvature is continuous up to the weld by the Gauss equation. This argument uses only the local flow on the interior side of the transverse arc.

At a nonflat-in-space phase of this flat metric point the shape operator now has rank one. By (2) both nonzero angular vectors are parallel to its kernel in the tangent plane. In fact they determine exactly the same affine axis. If $S=\kappa_* D\otimes D$ for a unit material direction $D$ and signed nonzero $\kappa_*$, the angular vector for either generator is $-r\kappa_*\langle D,\tau\rangle dF(JD)$. The line through
$$
                       F+N/\kappa_*
$$
parallel to $dF(JD)$ is the screw axis. The value of the infinitesimal motion there has lost precisely its $dF(D)$ component. In particular an oblique change of generators has only the freedom available in the tangent data of a single circular cylinder.

## The phase dependence survives all these changes

Orient the common axis along a unit vector $A_t$. Use signed angular rate $\lambda$ and axial speed $h$ for the actual generator, so $\omega=\lambda A_t$ and $h=\langle A_t,dF(U)\rangle$. On one piece these quantities are independent of position. At a point write $w=\lambda/r,\ b=h/r$. Equations (1), (2) and Gauss give
$$
         m=-wb,\qquad n^2=w^2(1-b^2)-c^2,\qquad ln-m^2=K.             \tag{4}
$$
All of $r,c,K$ are independent of phase.

Use for the first variable $x$ the projection of the rotating unit ruling on the initial unit generator. On a smaller open interval this is a valid coordinate with $|x|<1$. The cylinder has $h=x$ and $\lambda=\pm\kappa\sqrt{1-x^2}$. In particular these are algebraic functions admitting continuation to a branch at $x=\infty$ on which both grow linearly with nonzero leading coefficients, and both have convergent Laurent expansions there. We propagate just this elementary property of two functions. Complex values are used only to test identities of real data.

At every regular point in a piece having this property the principal axes vary on **every** open subinterval. Indeed $m$ is not identically zero. Fixed principal axes would imply either $m=0$ identically or $l-n=d m$ with a real constant $d$ at that point. The latter would imply
$$
                  (K-n^2+m^2)^2=d^2 m^2 n^2 .
$$
But at infinity $m^2$ has order four and $n^2/m^2\to-1$ by (4). Dividing by $m^4$ gives $4=-d^2$. This contradiction does not require any time derivatives of the actual surface or analytic choices for $l,n$.

The change-of-direction result therefore applies. In the aligned case the new $\lambda,h$ are the old ones multiplied by the same fixed nonzero real factor at the selected point. In the independent case select a point on the transverse subarc. We have $K=c_1=c_2=0$ there. On a smaller interval both angular vectors are nonzero and $S$ has rank one. Indeed if $S\tau_i$ vanished on an interval, that direction would be a fixed principal direction. Choose the common signed axis using the old orientation. Its material unit vector is in the common kernel. Denote its components along the old unit direction and a perpendicular by $b$ and $y$, so $y=\pm\sqrt{1-b^2}$. Shrink the interval to keep $y\ne0$. If the new unit direction makes fixed angle $\alpha$ in this basis, (2) gives
$$
       b_2=b\cos\alpha+y\sin\alpha,\qquad
       w_2=w\left(\cos\alpha-\frac{b}{y}\sin\alpha\right).            \tag{5}
$$
The second factor is the ratio of the two components along the nonzero principal direction. The true rates of the second piece are obtained by multiplying both expressions by $r_2$ at the selected point.

Continue the square root along a path to the chosen old branch at infinity, avoiding its finitely many exceptional values. Either choice after continuation has $y/b\to i$ or $-i$, with a Laurent expansion there. Thus neither multiplier of the leading terms in (5) vanishes, since $\alpha$ is real. The algebraic property holds on the new piece. This induction proves both the axis assertion and the principal-direction assertion and handles any finite number of turns at flat welds. It also justifies every restriction of the phase interval: the nonzero algebraic functions cannot vanish on an open interval. A purely translational next piece would already have $S\tau_2=0$ by (2), which is impossible.

## An exact rate and a quantitative check

Parametrize by the turning angle $\theta$ of the incoming ruling in the material plane, with orientation and signs chosen so $dh/d\theta=\lambda/\kappa$ there. This identity propagates everywhere. In the aligned case the same factor multiplies $h$ and $\lambda$. In (5), differentiating $y^2=1-b^2$ multiplies $db/d\theta$ by exactly the factor multiplying $w$. In particular, on a returning cylindrical region of radius $\rho$, the absolute angular speed of the material ruling with respect to $\theta$ equals $1/(\kappa\rho)$. It cannot be reset to zero at a finite radius. Only the two rates as functions of $\theta$ were differentiated.

At any fixed regular point and away from $n=0$, the entries are differentiable in this coordinate by (4). Put a dot for that derivative. Then
$
   -w^2/\kappa=\dot m+b\dot w
     =(1-m^2/w^2)\dot m-(mn/w^2)\dot n .
$
The squared length of the two coefficients on the right is at most $1-b^2$, using $m^2+n^2\le w^2$ from (4). Therefore
$
                 \|\dot S\tau\|\ge {w^2\over \kappa\sqrt{1-b^2}} .
$
A related spatial constraint follows without dividing by $n$. Over a retained interval of $\theta$ of length $\Theta$ with nonzero signed $\lambda$, we have $|\dot b|=|w|/\kappa\ge|c|/\kappa$ and $|b|\le1$. Consequently $|\nabla\log r|=|c|\le 2\kappa/\Theta$ on that whole piece. Along a finite material path there the orbit length scale cannot collapse to zero.

## No compact closing network

Follow a finite spanning tree, restricting to smaller open intervals as necessary. All the pieces have the same affine axis at each of the retained times. Choose a time with $h\ne0$ on every piece. The height along this axis has directional derivative $h$ along that piece's field, so it has no critical point on its interior. The same holds on the edges and at vertices by continuity, since $|\nabla\langle A,F\rangle|\ge |h|/\sup |U|$ on each piece. This contradicts attainment of the maximum on a closed surface.

For the three arms there is a more immediate restriction. Their circular windows have different physical axes, tending in the planar limit to three distinct directions spaced by $2\pi/3$. The actual fixed polar cap sufficiently close to that limit retains nonparallel axes. No finite chain as above can join open circular pieces of two such windows. The three R1708 continuations transmit these separate axes and do not merge them. A successful sidewall must break this class somewhere, even if it retains all three local passages.
