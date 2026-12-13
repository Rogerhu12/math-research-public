# Crossing paths in different poses force a positive detour on a thick cap of the balanced fold

**Proved.** Keep the complete straight band of the [balanced folding sphere](R940-a-balanced-folding-sphere-with-fixed-section-areas-fixed-volume-and-a-common-material-area-form.md), with its material arclengths and its initial and final poses. Let the two complementary disks be filled by arbitrary $C^2$ surface pieces giving closed $C^2$ embeddings. Assume reach at least $.1D_0$ and relative metric error at most $10^{-6}$ against one metric. On at least one of the two caps there must be a detour of size greater than $.621$ in the test below.

In particular one cannot use a monotone meridian over the $x$ axis in the initial pose and a monotone meridian over the $y$ axis in the final pose on both caps. This excludes all the monotone high roofs even when the surface area can be increased to pass the [mixed projection area test](R940-mixed-projections-of-the-marked-boundary-add-a-full-collar-cost-even-at-one-ppm.md). The paths can run on unrelated material labels, and the two filled surfaces need no reflection symmetry. This obstruction uses no area upper bound.

## The paths and the cost

Write $H=.30$. At each edge of the band use coordinates $(x,y,z)$ centered at the center of the edge plane, with $z$ pointing up on the top cap and down on the bottom cap. Use the same horizontal axes as for the folding sphere. There are four marked labels around each edge. The two centers of the return arcs have coordinates $(\pm a_i,0,0)$, and the middle points of the long sides have coordinates $(0,\pm b_i,0)$, with $i=0,1$ denoting initial and last pose. By center of a return arc we mean its arclength midpoint on the curve. The labels alternate. In the notation of that construction,
$$
             a_i=X_i/2+b,\qquad b_i=Y_i+b .
$$
The following bounds suffice:
$$
 a_0<3.022,\qquad a_1>6.024,\qquad b_0>4.907,\qquad b_1<1.217 .           \tag{1}
$$
Indeed $X_0=4b,\ Y_0=2b+(10.10-2\pi R)/2,\ R=1.007$ and $|b-R|<6\cdot10^{-8}$. Also $X_1>10.035$ and $Y_1=2S(.46)$ where $|S(.46)-(R-.001(\pi/2-.46))(1-\cos(.46))|<6\cdot10^{-8}$.

Independently on each disk choose two simple piecewise regular paths running in the disk interior except at their ends.

* In pose zero take a path $A$ joining the two $x$ labels, staying on the side $z\ge0$ of its edge plane. For $p\in A$ let $l_0(p)$ be the shorter of the lengths on $A$ to its two ends. Set
$$
 E_0(A)=\sup_{p\in A}\big\{[l_0(p)-a_0-z_0(p)]_+ + .50|y_0(p)|\big\}.
$$
* In pose one take a path $B$ joining the two $y$ labels. Let $l_1(p)$ be the corresponding shorter length measured in pose one. Set
$$
 E_1(B)=\sup_{p\in B}\big\{.66[l_1(p)-b_1-|z_1(p)|]_+ + .76|x_1(p)|\big\}.
$$

Here $[u]_+=\max(u,0)$. The assertion is that for at least one disk **every** such choice satisfies
$$
                     E_0(A)+E_1(B)>.621 .                                \tag{2}
$$
A disk without an admissible path already precludes the proposed pair. Taking $A$ to lie in $y=0$ with $x$ monotone and $z$ first increasing and then decreasing gives zero cost if the maximum occurs at $x=0$. Indeed on each half the length from the end is bounded by horizontal travel plus height, which is at most $a_0+z$. The analogous meridian on the other axis in pose one also costs zero. Thus (2) applies to convex and nonconvex profiles with those monotonicities. It also allows losses of shape and small failures of monotonicity. For example simultaneous bounds
$$
     |y_0|\le .30,\quad |x_1|\le .20,\quad
        l_0\le a_0+z_0+.19,\qquad l_1\le b_1+|z_1|+.19
$$
on both disks are impossible.

## Changing the pose of an entire crossing

Assume paths on both disks have total cost at most $.621$ per disk. Pull them back to the material disks. On each disk the paths intersect by the alternating order of their ends, using separation by the simple arc $A$. Select a point $p$ in the intersection on each disk. In the initial pose, the vertical separation of the selected pair is
$$
                        2H+z_0(p_{\rm top})+z_0(p_{\rm bottom}) .
$$
Every permissible initial diameter satisfies $D_0\le10.07$. In fact the band contains a circular portion of a return with curvature $1/(R(1-10^{-8}))$. Its tangent direction is principal, so the tangent ball bound implies $.1D_0\le R(1-10^{-8})$. Conversely $D_0\ge2b_0$ by (1), hence both surfaces have reach at least $r=.98$. On at least one disk the selected point therefore has
$$
                    v=z_0(p)\le D_0/2-H \le 4.735=:V .                  \tag{3}
$$
Fix this disk and point, and put
$$
 h=|z_1(p)|,\qquad d_0=|y_0(p)|,\qquad d_1=|x_1(p)|,\qquad
 e_0=[l_0(p)-a_0-v]_+,\qquad e_1=[l_1(p)-b_1-h]_+ .
$$
The supposed budget gives $d_0\le1.242,\ d_1<.818$. All path lengths in one pose are at most
$$
        k=1.00000101>\sqrt{(1+10^{-6})/(1-10^{-6})}
$$
times their lengths in the other.

## Projection loss from the known starting normal

Consider a path on a surface of reach at least $r$ with length $L$ and starting normal $n$. Let $w$ be a unit vector with $|w\cdot n|=\sin\theta$, $0\le\theta\le\pi/2$. For $L\ge r\theta$ and path displacement $U$,
$$
                   L\ge w\cdot U+r(\theta-\sin\theta).                    \tag{4}
$$
In fact the operator norm of the shape operator is at most $1/r$ from the tangent balls, so along the path the unit normal turns at speed at most $1/r$ with respect to arclength. The projection of the tangent on $w$ is at most $\cos(\theta-s/r)$ until $s=r\theta$, and at most one afterward. Integration gives (4). The path need not be a geodesic.

Set
$$
          \theta=.85,\qquad S=\sin\theta,\quad C=\cos\theta,\quad
                                   J=r(\theta-S).
$$
Take the shorter piece of $A$ from an $x$ end to $p$ in pose zero, and measure that **same material path** in pose one. Its displacement in the horizontal direction from that end towards the other end is at least $a_1-d_1$. Its vertical displacement in absolute value is $h$. The initial normal is horizontal along the $x$ axis. Use (4) with horizontal component $S$ along the specified horizontal direction and vertical component $\pm C$ in the direction of the vertical displacement. In the reverse time order use the shorter piece of $B$ from a $y$ end, now measured in pose zero. The horizontal displacements alone are at least $a_1-d_1$ and $b_0-d_0$, respectively, both greater than $r\theta$. This proves
$$
 \begin{aligned}
       k(a_0+v+e_0)&\ge S(a_1-d_1)+Ch+J,\\
       k(b_1+h+e_1)&\ge S(b_0-d_0)+Cv+J .
 \end{aligned}                                                           \tag{5}
$$
The inequalities do not assume the shorter path remains the shorter after changing pose.

Eliminate $h$ and use (3). Since $C^2<k^2$,
$$
\begin{aligned}
 e_0+\frac{CS}{k^2}d_0+\frac Ck e_1+\frac Sk d_1
   &\ge \frac{k(Sa_1+J)+C(Sb_0+J-k b_1)}{k^2}
                      -a_0-(1-C^2/k^2)V\\
   &>.6215 .
\end{aligned}
$$
For example $.75128040<S<.75128041$ and $.65998314<C<.65998315$ by the alternating series, and (1) gives the last bound by substitution. The three coefficients are below $.50,.66,.76$, respectively. This contradicts the total budget and proves (2).

The same calculation works for other marked disks using any known reach lower bound, height bound at a material crossing, and starting normal directions as in (5). The two angles in (4) can also be chosen independently. The test leaves open fillings where the paths on one cap must go substantially sideways or make a long detour.
