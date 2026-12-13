# A fifth face carries a rigid transverse corner and true distances across the old gap

**Proved by construction and finite enclosures.** Replace the physical transverse end of the [raised-belt torus](R940-a-complete-wider-circumferential-crossing-on-the-closed-torus-with-fixed-material-area.md), including its height profile and the adjacent disk interiors. On the resulting smooth closed torus,
$$
 D_0<9.996,\qquad \operatorname{reach}\ge1.0005,\qquad
 \delta_{\rm mat}>3.003,\qquad \delta_{\rm E}>1.046 .
$$
There is one material area form on the entire surface. The connected part with one **full** metric has area above $96.87$. It includes the orthogonal switch, the moving positive and negative curvatures on more than $3.7$ units each, the complete belt of height $.238$, and now the moving transverse end through the new rounded corner. In the remaining eight disks we still need to bound the ratio of the two metric eigenvalues.

The [previous transverse obstruction](R940-a-projected-length-deficit-across-the-transverse-corner-of-the-wide-belt-torus.md) used a material point at station $.54$ on the transverse arm and distance $1.08$ from its center, and a waist point at station $2.18$, height $.118$. We keep both central and waist stations and the true distance $1.08$, changing the direction from the center to the first point. The new points have exactly the same **full intrinsic distance** to each other for every time, as do nearby pairs. Both the extra physical support and the change in the material metric at the corner are used.

## Core data

Use the [earlier solid, rolling estimates](R940-a-full-curved-face-parameter-on-a-closed-rolling-torus-with-the-wide-material-crossings.md) and [switched support](R940-switching-between-perpendicular-bending-directions-on-the-same-material-rectangle-of-the-closed-torus.md). Keep absolute coordinates and $s=1.001,\ C=2.012,\ H=2.12,\ A=2.0142$. Keep the fixed hole and the stationary inner shoulders. Use the two axial rows
$$
\begin{array}{c|ccc}
 &a_i&h_i&L_i\\\hline
 x&2.04+3.004t&\max(.12,.015+.62t)&4.04\\
 y&3.8225-1.8065t&.545&2.945 .
\end{array}
$$
Write $a=a_x,\ b=a_y$, use the same angle equations for $\beta_i$, and the same $X_i,Z_i,g_i,k_i,\phi_i$ as before. Set
$$
 P=5.52,\quad v=.75,\quad n=.29,\quad J=1.865,\quad
 R=.22,\quad F=\sqrt{1+n^2},\quad l=(z-.12)_+ .
$$
In addition to $z\le H,\ x\le g_x(z),\ y\le g_y(z)$ use three more side constraints $O,D,L$ in horizontal angular order. Their inequalities are
$$
 x+k_*y\le U_*,\qquad
 m x+y\le c+d l^2,\qquad
 n x+y\le b+n v+R l^2 . \tag{1}
$$
The last constraint creates the new translated physical corner. Choose
$$
 q=\frac{a+b-P-(J-v)(1+n-F)}{a-J},
 \qquad m=\frac{q(2-q)}{2(1-q)},\qquad
 c=b-n(J-v)+m J,\qquad u=c-ma.
$$
Put $k=(X_x+.005-a)/(u+.016)$ and take $(k_*,U_*)$ by linear interpolation between $(k,X_x+.005)$ and $(.60,a+.60u)$ at fraction $\min(1,\max(0,(t-.82)/.03))$. The endpoint plane supports the waist since $.60m<1$.

For the waist before the offset the two oblique faces $D,L$ meet at horizontal coordinate $J$, with straight axial tips $u,v$. Here $a>J>v$, $.47<m<.54$ and $u>.014$. The $D$ cut removes the perimeter amount $(a-J)(1+m-\sqrt{1+m^2})$, and $L$ removes $(J-v)(1+n-F)$. Solving $1+m-\sqrt{1+m^2}=q$ gives exactly the chosen constant quarter perimeter $P$. The whole profile stays vertical up to height $.12$. Both $q$ and $m$ increase with $t$, the former by differentiation of its linear fractional expression with positive denominator and the latter by the displayed increasing inverse.

Use continuous piecewise affine bounds for $d$ interpolated from
$$
\begin{array}{c|rr}
t&d_-&d_+\\\hline
0&-.312&-.267\\
.06&-.308&-.258\\
.10&-.302&-.245\\
.20&-.258&-.21\\
.40&-.16&-.11\\
.60&-.06&-.016\\
.70&-.01&.035\\
.80&.045&.09\\
.85&.08&.12\\
.90&.117&.155\\
.95&.16&.19\\
1&.212&.241 .
\end{array}
$$

## Full normal cones with two varying slanted faces

Recall the signed estimate for an active unit normal $N$ at a core point $p$,
$$
 4s\,N\cdot(q'-p)\le \mu_N |q'-p|^2\qquad(q'\text{ anywhere in the core}). \tag{2}
$$
At $\mu_N\le1$ for every normal direction this yields uniqueness of exterior projection below $2s$ and both radius-$s$ tangent balls on the level at distance $s$. It suffices for two directions contributing to the same cone to have dot product at least the product of their assigned bounds, by expanding the squared norm. We apply that rule where there is a rise. We give a separate projection estimate where the other contributors are supporting.

For $D,L$ write
$$
 Q_D=\sqrt{1+m^2+(2dl)^2},\quad Q_L=\sqrt{1+n^2+(2Rl)^2}.
$$
As in the raised belt proof their bounds are $\mu_D=4s\max(d,0)/Q_D$ and $\mu_L=4sR/Q_L$, by Taylor's inequality and convexity for the nonpositive coefficient. Without a rise the horizontal components alone suffice even if the two meet. Their unnormalized second components are one, and $4s\max(d,0),4s R<1$. Other active supporting directions have nonnegative horizontal components in the octant. This proves the estimate on any such sum.

Both rises together are excluded by $ma+b>c+4\max(0,d)$. The $x$ rise against the $y$ slope is excluded as before whenever $Z_x\ge Z_y$, which only occurs before the switch. For the $y$ rise against the $x$ slope when $Z_y\ge Z_x$ use
$$
 m(A+k_x(H-z))+g_y(z)
 \ge mA+b+w(H-h_y)+C(1-\sqrt{1+w^2})>c+4\max(0,d),\quad w=mk_x .
$$
The first inequality follows by minimizing $-\cos\alpha-w\sin\alpha$ times $C$ along the rise and by monotonicity along its straight part. One can use lower $m,k_x$ in the original positive expression before minimizing.

A point of an $x$ rise has $x\ge a$. If $L$ were active there, $D$ would require
$$
 (m-n)(x-J)\le(d-R) l^2.
$$
The checker verifies $(m-n)(a-J)>4\max(0,d-R)$, excluding that contact. For $D$ against the $x$ and $y$ rises use the same sign and exclusion tests as in the raised belt proof. In particular on a curved rise of angle $\alpha$ use
$$
 a_*\cos\alpha+2dl\sin\alpha\ge 4s\max(0,d),
 \qquad a_*=m\text{ on }x,\quad a_*=1\text{ on }y. \tag{3}
$$
The alternative exclusion on $x$ uses $(1-km)C(1-\cos\alpha)+kd l^2-.016k>0$, with the same convex combination argument during the switch. At the end of the straight $x$ rise with $d>0$ the new plane's contribution is strictly positive when used. For the straight $x$ rise before $.85$ and positive $d$ one has $m>.52$ and $4sd\le4s(.12)<.481$. From $.85$ on, contact with $D$ requires $l=0$. As $h_x-z\ge.422$ and $\beta_x<.41$, the earlier reduced bound
$$
 \mu_*=\big(1+((h_x-z)/C)\cot(\beta_x/2)\big)^{-1}<.51
$$
gives $\mu_*4sd<m$. The straight $y$ rise has the sufficient inequality $4sd<1$.

For $L$ against a $y$ rise use (3) with $a_*=1$ and $R$ replacing $d$. To handle the three-way meeting also compare $D,L$. For $d>0$ we have
$$
 1+mn+4dR l^2>(4s)^2 dR .
$$
For $d\le0$ their simultaneous contact requires $(R-d)l^2=(m-n)(J-x)\le (m-n)J$, giving
$$
 1+mn+4dR l^2\ge1+mn-4R(m-n)J>0 .
$$
Thus the required product comparison holds for all three pairs at a rise. The horizontal plane normal of $O$ has nonnegative dot product with every one of them.

At an axial crest the combined unit normal of the two axial pieces on the supporting side is handled by the horizontal projection argument. On the side between the horizontal and the final rise normal use the decomposition of the earlier proof. At angle $-\alpha$ relative to the axial horizontal its rise coefficient is $\sin\alpha/\sin\beta_i$, with the remainder a nonnegative multiple of a horizontal supporting normal. Each of (3) and the corresponding $L$ inequality then gives the required comparison with that reduced axial bound. This covers the whole cone. No outer condition interferes with the fixed hole. The verified widths below retain the same shoulder polygon and a neighborhood of the hole in each section. For the second slanted face at zero this also follows directly from $b+n v>2.23>2.017F$. For $D$ the smallest right side is tested either on the upper shoulder or on the waist. Thus the previous inward variation at outer constraints, separate hole test, and annular section proof give a closed embedded parallel torus with (2) for all relevant normals.

## Through arms and the new rigid corner

Keep exactly the $x$ half-width from the raised belt, the shoulder polygon, the compensated bending zones and the $1$ by $.8$ rectangle at each $x$ tip. The switch-plane comparisons at the flared ends and the tips of the $y$ arms apply unchanged. On the new early $x$ rectangle $y\le.401$, so $n x+y\le .29(5.15)+.401<b+n v$. The old switch checks are repeated with the new $u,c,m$. In particular at the late switch $D,L$ have the required ordering along the $x$ tip since $x\ge a>J$ there.

For $y$ let $\sigma$ be absolute meridian station from the waist, $j=2.945+s\pi/2-\sigma$. Take half-width
$$
 W_y=\max\!\left\{\min(1.184,1.234-1.93j),
 \begin{cases}
 .74&0\le\sigma\le.541,\\
 .58&.541<\sigma\le.78,\\
 .37&.78<\sigma\le.92,\\
 .22&\sigma>.92 .
 \end{cases}\right\}.
$$
The jumps may be rounded within the open buffers of the prescribed charts. All through arms are extruded with the same metric in longitudinal arclength and transverse distance.

For the new width estimates write $r,z$ for radius and height of an axial core foot. Use the previous upper bounds on both. Before the end of the $y$ rounded rise the new upper height bound $h_y+C\sin((\sigma-h_y)_+/(C-s))$ follows by station. For either arm at stations past $h_i+C\beta_i$ one may also use the lower height
$$
 \max(0,H-(L_i+s\phi_i-\sigma)_+).
$$
On the slope this uses unit arclength. Earlier, on the crest arc, $L_i+s\phi_i-\sigma$ is at least the slope length, and after the slope the core is on the top. Use the upper height for negative $d$ and the lower for positive $d$.

For a sharper bound on $y$, on its circular rise the function
$$
 h(\alpha)=\gamma(h_y-.12+C\sin\alpha)^2-C(1-\cos\alpha)
$$
is concave for $0\le\gamma\le.241$. Indeed its second derivative is at most $2\gamma C^2\cos(2\alpha)-C\cos\alpha<0$, since $2\gamma C<1$. Together with the vertical portion and the return after the crest this gives
$$
 \gamma l^2-r\ge\min(-b,\gamma(Z_y-.12)^2-Y_y),
 \qquad Y_y=X_y .
$$
Use this when the simple bound is insufficient on $D$ or $L$. For $D$ take $\gamma=\max(0,d)$ and deduct $4\max(0,-d)$. For $L$ after station $2.945$ the foot is at height at least $Z_y$ by $h_y+C\beta_y<2.945$.

There is now a large part of the outer corner that translates **rigidly** with the transverse tip. Denote core height by $r$ locally, independent of the radius variable above. For $0\le r\le.541$ take the $y$ plane, the whole normal arc where it meets $L$, and $L$ through the core coordinate
$$
 x_{\max}(r)=1.860-2.8(r-.12)_+^2 . \tag{4}
$$
The common edge has $x=e(r)=v+(R/n)(r-.12)_+^2$, which is below $.886$. The constraint $D$ does not cut this region since
$$
 (m-n)(J-x)>(R-d)(r-.12)_+^2
$$
by the tested bound $2.8(m-n)>R-d$. The old plane $O$ has $X_x+.005>1.860+kb$ and its switched endpoint has $a+.60u>1.860+.60b$ at the switching times. The $x$ constraint has $x<2.04$, and $h_y=.545$. The sector is external to the hole. In fact on $L$ at the smallest $b$ the horizontal position has norm at least $(b+n v)/F>2.14$, and on the $y$ face the only concern is the flat axial tip. There $b\ge2.016>2.014$ and the convex hole lies in $|y|\le2.014$. These inequalities have strict margins. The same descriptions hold in all reflections.

Consequently the rigid model for this surface sector is the radius-$s$ parallel surface of the two constraints
$$
 y\le b,\qquad n x+y\le b+n v+R(|z|-.12)_+^2 . \tag{5}
$$
They are used here with signed $x,y$ on the entire ambient space. In the $x<0$ part near the $y$ axis this just continues the vertical plane. The model will be useful for bounding full geodesic distances. Its upper boundary is a graph over $(x,z)$. For the core this follows from (5), and after offset one can maximize the core height in the $y$ direction plus the corresponding ball height over the compact disk of projected displacements of radius $s$. All exterior normals have positive $y$ component. Projection is unique in the exterior below $2s$ by (2), now with only these two faces. Hence the parallel graph is $C^{1,1}$ locally with principal curvatures bounded by $1/s$ almost everywhere.

The local model can be smoothed once in translated coordinates, keeping all the necessary overlaps. First use the standard symmetric tangent-angle smoothing of the waist. Its profile throughout the sector is a translation of one fixed profile, since the original arclength from the tip to the end of the $L$ segment is
$$
 v+s\arctan n+F(J-v)>2.193.
$$
The sector stops before that end. The straight part about the $y$ tip remains straight. Use the new axial intercept from the smoothed waist for the translation and for the starting vertical piece of the $y$ arm. On $|z|\le.119$ use that waist extrusion. In the part abutting the narrower $y$ arm for $r\le.541$ use the same vertical plane. The arm is vertical there and has width at most $.74<v$. Blend the rest of the corner by the signed-distance smoothing of the [original closure](R940-a-smooth-closed-rolling-torus-keeps-the-inner-shoulders-both-waists-and-four-complete-through-arms-exactly-isometric.md) using cutoffs fixed in the translated model and taking the indicated exact prescriptions on a neighborhood of the overlaps. The overlapping waist prescription is the same all the way through the round. A slightly larger corner chart is available by the strict margins. On the outer side one can thus blend to the rest of the closed surface away from the prescribed charts as before.

For use with (5), this same local smooth graph extends to a smooth entire graph approximating (5) on any fixed compact set, with principal curvatures bounded by $1/s+o(1)$ there. Indeed the gradients of the smoothed defining functions tend to the original normals, with positive vertical graph component on compact sets. Use the corresponding graph functions and outside the required sector continue by convolution of the graph, with a smooth cutoff in a larger fixed compact set. Graph convolution has the same local curvature bound in the limit since the graph metric, normalized normal and slope vary uniformly continuously, and the second fundamental form is linear in the graph Hessian at fixed gradient. Cutoff derivatives contribute $o(1)$ by $C^1$ convergence. Such an extension is used only for comparison of geodesics. These modifications give the common closed material charts by the local identification argument of the earlier construction.

## True closed-surface distances on the replacement

Use the translated coordinates of (5), subtracting $b$ from $y$ and using the corresponding smoothed translation after smoothing. In this paragraph $r$ is signed height of the model core foot and $\lambda=(|r|-.12)_+$. Let $C_0=(0,s,.54)$ be the arm center at the selected station and $Q$ the point at arclength $2.18$ from the transverse tip on the waist at height $.118$. Before smoothing, $Q$ lies on $L$ with core and surface first coordinates
$$
 x_{Q,c}=v+\frac{2.18-v-s\arctan n}{F}<1.853,\qquad
 x_Q=x_{Q,c}+sn/F>2.130 .
$$

For a point $P_\theta$ on the corner take $r=.17$, $p=2R(.17-.12)/n$, and
$$
 P_\theta=(e(.17),0,.17)+s\left(
 \frac{\sin\theta}{\sqrt{1+p^2}},\cos\theta,
 \frac{-p\sin\theta}{\sqrt{1+p^2}}\right),\qquad
 .20\le\theta\le.28 .
$$
The full arc extends to $\arctan\sqrt{n^2+(2R(.17-.12))^2}>.2830$. On this subarc $.950<x_P<1.028$ and $.149<z_P<.156$. One can check these and the following strict trigonometric bounds by the alternating series through degree 16 for cosine and 17 for sine and arctangent.

Use the smooth complete comparison graph described above, taking $P_\theta$ by the same graph coordinates $x,z$ and $Q$ by actual waist arclength. The points tend to the displayed points as the smoothing width goes to zero. On the limiting surface one can reach $P_{.20}$ from $C_0$ by a straight segment on the plane to $(e(.17),0,.17)$ and a normal arc of length $.20s$. Their sum is below $1.039$. At $\theta=.28$ the Euclidean chord exceeds $1.10$. By convergence on compact charts the same bracketing of $1.08$ holds on each sufficiently small smoothing. Choose one fixed $\theta$ for the smoothed model so its intrinsic distance from $C_0$ to $P_\theta$ is exactly $1.08$ by continuity. Denote the chosen point by $P_*$.

Every shortest model path of that length from $C_0$ to $P_*$ lies in the common sector. Here and below it suffices to check limiting paths with strict margins. Otherwise take a sequence of smoothings and choose convergent angles and a convergent subsequence of the paths, all in one compact set by the length bound. The limits have no greater length. In the present test the horizontal $x$ range is contained in $[-.066,1.08]$ by variation between the endpoints. Negative $x$ here is in the planar extension about the axis. On that plane the straight segment from $C_0$ toward the positive side is available. More explicitly a shortest model path cannot enter $x<0$, since the portion between its first and last zero would be shortened by setting $x=0$ on the plane. The comparison graph may be kept planar in the negative strip in this height range. The limiting subarcs are locally minimizing as well, since any local strict shortening transfers to the smooth graphs by local $C^1$ convergence.

For any limit point on the plane with $|r|\ge.541$ away from the edge we also need control of height, since the plane itself continues beyond the common part. A shortest path starts by a straight segment on this plane as long as $x<e(r)$. If it reaches a plane-edge seam at $|r|\ge.54$, the estimates in the next paragraph give a contradiction. Any intervening connected subsegment on the open plane has affine height, so cannot have a larger absolute height than its endpoint heights. The same argument applies in the limit, since on compact subsets of the planar interior the geodesic equation passes to the flat one, or directly by local shortening in the plane.

Indeed at any point of the rounded edge or $L$ with $|r|\ge.54$,
$$
 x\ge e(.54)>.883,\qquad
 |z|\ge |r|-(2sR/F)\lambda>.362 .
$$
The vertical estimate follows by the normal formula on $L$ and by taking the extreme angle on the round. Thus any path through this point from $C_0$ to $P_\theta$ has length at least $.883+(.362-.156)>1.08$. Hence on the entire path $|r|\le.54$. At these heights $x_{\max}>1.36$, well beyond all visited core coordinates. This proves the inclusion in the rigid model sector with strict buffer to its free boundaries.

Now consider a minimizing model geodesic from $P_*$ to $Q$. Its limiting length is less than $1.24$. To see this, continue along the same arc at $r=.17$ to $L$, a distance less than $.084$. On $L$ the rulings have direction $(1,-n,0)/F$. The meridian and ruling directions give orthogonal developed coordinates. The remaining difference along the ruling is at most $2.18-v-s\arctan n<1.148$, since the edge has moved toward greater $x$ at $.17$. The other difference is below $.053$, by integrating the parallel profile speed, at most $\sqrt{1+(2R\lambda/F)^2}$ over $[.118,.17]$. The straight developed segment is on $L$ since as $r$ decreases the ruling coordinate of the seam decreases weakly. These lengths give the claimed strict upper bound. Again the trial paths transfer to the smooth graphs by local $C^1$ convergence.

In the limit the unit-speed geodesic has normal acceleration of magnitude at most $1/s$ almost everywhere. Indeed the smooth approximating geodesics have this bound up to $o(1)$ on a common compact set. Take a subsequence converging with first derivatives after constant-speed rescaling to a fixed interval. The acceleration bound passes to the limit by Lipschitz control, and normality follows by testing the weak derivative against the limiting tangent projections using uniform convergence of the normals. Rescale to unit speed. Put $\ell$ for the limiting length. Then $1.10<\ell<1.24$.

Since $|N_x|\le n$ throughout the graph of (5), we have
$$
 x'\ge 1.10/1.24-(n/s)1.24/2>.70 .
$$
Here the derivative differs from its average by at most half the interval length times its Lipschitz constant. Also $|z|\le.156+1.24^2/(8s)<.349$, by linear interpolation with bounded second derivative. Hence
$$
 \lambda\le\frac{(|z|-.12)_+}{1-2sR/F}<.398,\qquad
 |z''|\le \frac{2R\lambda}{sF}<.17 .
$$
Apply the same interpolation bound once more to get $|z|<.189$ and $\lambda<.120$. The derivative bound gives
$$
 |z'|\le (.156-.118)/1.10+.17(1.24)/2<.15 .
$$
In particular, at arclength $a'$ measured back from $Q$, $\lambda<.26a'$ for $a'>0$.

On the $L$ portion of the graph the core coordinate is $x_c=x-sn/\sqrt{F^2+(2R\lambda)^2}$. Consequently
$$
 x_c\le x_{Q,c}-.70a'+.03\lambda^2
 <1.860-2.8\lambda^2 ,
$$
using $\lambda^2\le .120(.26)a'$ and the derivative of the reciprocal square root. The plane and rounded edge have still smaller core $x$ in the range in question. All points are strictly inside the extended sector, including $Q$. This proves inclusion for all sufficiently small fixed smoothings as well.

These minimizing graph geodesics are genuine geodesics on each of the final closed surfaces, since their open neighborhoods are congruent throughout. Both lengths are below $\pi(1.0005)$, so the [energy comparison](R940-a-whole-short-distance-chart-replaces-the-obstructed-transverse-shoulder-and-the-exact-metric-exceeds-89-square-units.md#exact-intrinsic-distances-across-the-former-gap) proves actual uniqueness and minimality against every full-surface competitor. The margin and compactness argument extends the second conclusion to a neighborhood of the chosen pair. This proves the transverse distance assertion with a different physical corner and a new point at the same specified distance from the center.

## Area on the common part

The $y$ width integral exceeds $1.64790$. Sum the constant pieces and add the shoulder excess over $.22$, equal to $((1.234-.22)^2-(1.234-1.184)^2)/(2\cdot1.93)$. The fixed wall and rounds, stationary planar parts, arms, belt outside the arm widths, and extra parts of the switching rectangles therefore contribute more than
$$
 54.2488+5.43298+8(1.80314+1.64790)
 +8(.119)(5.52+s\pi/2-.009-.74)
 +8(.50-.119)(.40-.009)>94.5207 .
$$

For the new rigid sector count just the rounded edge and $L$ face between core heights $.12$ and $.54$. These are beyond the belt since $|z|\ge |r|-(2sR/F)\lambda$, beyond the transverse strip since their surface $x\ge v$, and away from the other arms. In one octant the face contributes at least
$$
 (F-2sR)\int_0^{.42}
 (1.110-(2.8+R/n)\lambda^2)\,d\lambda>.2272 .
$$
Indeed its projected width is $x_{\max}(r)-e(r)$ and its parallel area factor is $Q_L-2sR F^2/Q_L^2$. On the edge put $p=e'(r)$, $\kappa=e''(r)/(1+p^2)^{3/2}$. Its parallel area element in the coordinates used at $P_\theta$ is
$$
 s\sqrt{1+p^2}(1-s\kappa\sin\theta)\,dr\,d\theta,\qquad
 0\le\theta\le\arctan(n\sqrt{1+p^2}).
$$
This follows by differentiating the unit normal arc about the planar edge. The product $\kappa\sin\theta$ is at most $2R/F$ throughout. Thus this additional contribution is at least
$$
 .42s(1-2sR/F)\arctan n>.0684 .
$$
The eight octants add more than $2.3648$. The same compensated motion on the $x$ arms costs less than $.00253$ from the transition strips and preserves the two sign and factor estimates. Thus $96.87$ is retained for sufficiently small fixed smoothings and large fixed frequencies, including room for arbitrary small insets within the open chart extensions. These sectors enlarge a corner of each prescribed region, leaving eight open disks.

## Finite checks

Run the [five-face rolling checker](../scripts/r940_roll_a_rigid_transverse_corner_across_the_new_five_face_waist.js) at `348558db3a88270533c3b9e81e9dfa4b9b018685` and the [area checker](../scripts/r940_enclose_the_fixed_area_on_the_five_face_torus_with_a_translated_transverse_round.js) at `2fbaadca4a17375fbbde94b177882c80dd79a599`, under Node without arguments. The V8 output SHA-256 values for one JSON line each with LF were `cd3f5d17e575473c4b8da52fbc42fb80e88e120446f2d054946ca999238ec69e` and `0015ea51220f09d50b5f8df5057fb97cc31d76fc94d6f189f2bab22cf5b48dc5` respectively.

The first checker uses the 5692 rolling time intervals, 32768 initial height intervals, 32 angular cells with four positive coefficient subintervals, station step $1/1024$ and 8192 switch intervals of the preceding raised-belt proof. The two new arm lengths give $59\,048\,808$ joint width cells. The seventh planar constraint in the initial enclosure uses the upper height in the new positive term. The checker tests the following strict margins.

| Test | Lower bound |
|---|---:|
| Initial radius below $3.996$ | $.01135$ |
| Rigid sector against original plane | $.02217$ |
| $2.8(m-n)-R+d$ | $.00579$ |
| Both rises | $.4077$ |
| Rise against other slope in either order | $.15145,\ .19288$ |
| $x$ rise against $L$ | $.03361$ |
| Two diagonal normal tests | $.30310,\ .76251$ |
| $L$ against $y$ rise | $.11876$ |
| (3) or exclusion, nonpositive and positive $d$ | $.06842,\ .000460$ |
| Full through widths | $.001255,\ .002899$ |
| Switched plane with extra crest buffer | $.001763$ |
| Early switch rectangle against $D$, old plane and switched endpoint | $.12294,\ .02837,\ .07376$ |

The root and station enclosures, height monotonicity and arithmetic bounds of the raised-belt calculation apply here. The extra rational function $m$ has $a-J\ge.175$, $1-q>.59$ and is evaluated at interval endpoints. Fewer than 40 operations including one square root on magnitudes below ten before division give errors below $10^{-11}$ with these denominators, covered by the $10^{-8}$ pads. The new determinant $m-n$ is above $.18$. All additional tests use the padded bounds in the indicated direction. The concavity estimate for $y$ in the checker uses lower $\gamma,Z_y$, upper crest radius and the indicated nonpositive correction. The upper height at early stations is used only when the whole interval precedes the lower circular end station. The old error allowances still cover the additional bounded products and trigonometric recurrence. Each comparison has at least the original $10^{-8}$ guard.

For the second checker use the [area integral and its signed spherical term](R940-a-fixed-area-form-at-every-material-point-of-the-closed-large-motion-torus.md) with one additional side. In the notation $X=g_x(z),Y=g_y(z),U=U_*,V=c+d l^2,B=b+n v+R l^2$, define
$$
 o_x=(U-X)/k_*,\quad d_y=(V-Y)/m,\quad b_y=(B-Y)/n,\quad
 h=\frac{V-B}{m-n},
$$
$$
 y_D=\frac{V-mU}{1-m k_*},\quad y_L=\frac{B-nU}{1-n k_*},
 \quad x_D=U-k_* y_D,\quad x_L=U-k_* y_L .
$$
Then the three intermediate projected widths in angular order are
$$
 [\min(y_D,y_L,Y)-o_x]_+,\quad
 [\min(X,x_D)-\max(d_y,h)]_+,\quad
 [\min(X,x_L,h)-b_y]_+ .
$$
The axial widths take the extra minimum with $B-nX$ on $x$ and $b_y$ on $y$. Each of the eight lists of intermediate faces is retained if its signs of the three untruncated widths are possible. The same angle formula on every consecutive pair uses the cross product of the two normal representatives. For $D,L$ the horizontal determinant is $m-n$, and the other two cross product components have absolute values $|2dl-2Rl|$ and $|2mRl-2ndl|$. The face, horizontal rim and crest terms for $L$ follow the same formulas as for $D$, with $n,R$ replacing $m,d$.

Use the same second derivative bounds on unique-list panels. For widths, multiply the sum of the four absolute slope bounds by $\max(1/k_*,10)$, likewise for their derivatives. This follows from the displayed expressions, with $1/(m-n)+1/n<10$ and the two oblique intersection determinants above $.58$. In the face product rule there are now five width terms instead of four. The bounds $2.5$ on the first two derivatives of the face factors in the slope variable and $5.15$ on each projected width remain valid. The edge derivative estimates are unchanged, summed over at most four consecutive pairs. All interval expansions, arctangent and midpoint allowances are those of the referenced enclosure. Each new elementary interval result uses its own expansion.

There are 8147 accepted time intervals with 2051119 height panels, 445893 using the hull of multiple possible lists and at most 598 panels per time interval. The returned bounds are
$$
 I(t,d_-(t))<31.199889<31.20<31.200251<I(t,d_+(t)).
$$
Use the earlier parameter crossing and small area bumps on the free $x$ crest charts, with this new target. These charts have the same buffer and are disjoint from the rigid sector. For the resulting symmetric motion the same compactly supported area transport on the eight free disks fixes each material area element. The prescribed neighborhoods in the geodesic comparisons are untouched. The initial core radius, fixed $s$ and unchanged opposite $x$ tips give the stated two displacement bounds and the strict rolling margin survives the smoothing and small changes as in the preceding motion.
