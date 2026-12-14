# An inverse geodesic gives two moving metric bridges on the complete thick two-turn sphere

**Proved.** There is a continuous family of closed $C^2$ embedded spheres with
$$
 D_0<9.562,\qquad {\rm reach}>.99,\qquad
 \delta_{\rm mat}>3.156>.33D_0,\qquad \delta_{\rm E}>1.55.
$$
The two changes are at the last pose. One exact metric holds on an entire waist annulus and two full positive-width bridges. Each bridge runs from one side of the waist over a changing double bend to the opposite side. The middle geodesic has length $5\pi/4+.0625$. The chord between its feet changes from more than $3.11$ to less than $2.99$. This part of the arm changes from a straight line to a pair of reverse turns of more than $.646$ radians each. The global reach bound applies to the bridges **and the four filling disks**, at every pose.

The new bridges are on the right arm. At the earlier [moving junction](./R940-two-exact-bridges-at-the-changing-junction-of-the-concave-height-sphere.md) every initial route between the old paired labels still has length above $7.4$. We retain that price without prescribing the old pair of bridges there. The present four complementary disks still need a common metric. **Section 6 shows the initial disks must change** near a wall-to-bridge segment to obtain one.

## 1. A height criterion including upward curvature

Use the planar notation of the [concave-height sphere](./R940-a-concave-height-profile-gives-a-thick-two-turn-sphere-and-removes-the-shortcut-at-the-changing-junction.md). The spine $D(\sigma)$ has unit tangent $T$, left normal $n$ and signed curvature $\kappa$. Take a finite piecewise smooth $C^{1,1}$ arc with tangent angle range of length at most $\pi$ and $|\kappa|\le1/2$. Consider
$$
             K=\{(D(\sigma),z):0\le\sigma\le S,\ |z|\le W(\sigma)\}.
$$
Allow positive continuous piecewise $C^2$ heights with bounded one-sided derivatives through order two and only downward jumps of $W'$. The following pointwise inequalities on the smooth portions suffice for $\operatorname{reach}(K)\ge2$:
$$
           \frac{\kappa^2}{(1+W'^2)^2}
          +\frac{(W''_+)^2}{(1+W'^2)^3}\le\frac14 .                        \tag{1}
$$

Here are details including the global test. At a point $P$ of $K$ take a unit supporting direction $\nu$ in the polar of the tangent cone. For $P'$ at a nearby core station write $\Delta=P'-P$. We first show
$$
             \limsup_{\Delta\to0}\frac{2\nu\cdot\Delta}{|\Delta|^2}
                          \le\frac12                                       \tag{2}
$$
uniformly over those choices on the given core. For equal stations the dot product is nonpositive. Orient the arc from the first station toward the second, separated in arclength by $h>0$. At stations below the top and above the bottom the planar normal bound suffices, with any terminal component along the tangent pointing away from the second station. At a top point, including the reflected bottom case, write the vertical component as $\beta\ge0$ and the $n$ component as $\alpha$. The component along $T$ is $-\beta p$ for a supergradient $p$ of $W$ at an interior station. At a terminal station it is at most $-\beta p$ using the inward derivative $p$. This follows from the two one-sided tangent inequalities. If $\beta=0$ the tangent component is zero or points out past the endpoint.

Suppose the quotient is positive along a sequence with $h\to0$. The planar chord has tangent projection $h+O(h^3)$ and normal projection
$$
            \int_0^h(h-u)\kappa(u)\,du+O(h^3)
$$
using coordinates along the oriented short arc. Write $\Delta z$ for the height difference. We have
$$
            \Delta z-ph\le\int_0^h(h-u) W''_+(u)\,du .
$$
If $\beta\to0$, (2) follows directly from these estimates. Otherwise pass to limits with $\beta$ bounded below. Positivity forces $\Delta z/h-p\to0$, since the other terms have order at most $h^2$. Also the average of $|W'-p|$ on this interval tends to zero. Indeed the mean signed difference tends to zero by the same bounds and $\Delta z\le W(h)-W(0)$ in the local coordinates. Its positive part is at most $O(h)$ because all slope jumps are downward. Write the limiting slope as $p_*$ and take limiting components $\alpha_*,\beta_*$. Then $\alpha_*^2+(1+p_*^2)\beta_*^2\le1$. Using (1) and Cauchy–Schwarz gives
$$
 \alpha_*\kappa+\beta_* W''_+\le(1+p_*^2)/2+O(|W'-p_*|).
$$
The error vanishes in the normalized weighted average with weight $2(h-u)/h^2$. The denominator divided by $h^2$ tends to $1+p_*^2$. This proves (2).

If the infimum of $|\Delta|^2/(2\nu\cdot\Delta)$ over positive denominators were $b<2$, (2) would give an attaining pair of distinct points. The unit supporting cones have closed graph by the displayed one-sided descriptions at seams and endpoints. At $c=P+b\nu$ both points would be nearest, and the open $b$-ball there would miss $K$. All its contacting feet form a finite set by (2). At distances less than $b$ from $K$ the nearest point is unique by the infimum definition and varies continuously.

Take two contacting feet with unit directions $\nu_1,\nu_2$ from the feet to $c$. Unless antipodal, the segment from $c-\epsilon\nu_1$ to $c-\epsilon\nu_2$ has distance strictly less than $b$ from $K$ for every sufficiently small $\epsilon>0$. In fact each convex combination of the directions has uniformly positive dot product with at least one of them. Projection on the segment would join the two distinct feet continuously while remaining arbitrarily near the finite contact set. Thus they must be antipodal. A nonzero vertical component in their joining chord is impossible, since the lower foot would have to be on the top of the core and the higher on the bottom. A horizontal chord between them has length $2b<4$. The planar projection estimate in the concave-height proof implies arclength separation $h<2\pi$, with chord projection on the first forward tangent at least $2\sin(h/2)>0$. This contradicts support in a horizontal direction there. We obtain reach at least two and, as in that proof, the distance-one level is a $C^{1,1}$ embedded sphere with reach at least one. For topology one can continuously lower the profile to a small positive constant through profiles satisfying the same local test if available. More directly, each polar direction used above persists to distance one by the proved inequality. This describes the level as two normal copies of the core, circular sectors along the edges and spherical sectors at the corners. Equivalently one can use any linear interpolation with a constant positive height for the topology alone: these finitely many piecewise profiles have a uniform positive local radius by the bounded slopes, upper second derivative and downward jumps. The same global contact argument gives a uniform small positive reach. Use a common smaller level during that interpolation, then change its radius along the normal rays at each of the two ends.

## 2. Choosing the motion from a geodesic on the upper face

Start with the same neutral wall as in the concave-height proof. Its five lengths and turns, before changing the final arm, are
$$
 \begin{aligned}
 &.06,\quad .1071,\quad 1.961,\quad 3.025\pi,\quad 4.3,\\
 &0,\qquad .035,\qquad -1.85+h,\qquad \pi-h,\qquad 0,
                        \qquad h=(\pi-1.45)t,\quad 0\le t\le1 .
 \end{aligned}
$$
The horizontal initial tangent is $(1,0)$. The neutral wall is $D-n$, the opposite one is $D+n$. Their arclengths from the left are $s=\sigma+\theta$ and $\ell=\sigma-\theta$ where $\theta$ is the lifted angle of $T$. The total spine length is $S=14.60482512\ldots$ and the original last arm starts at angle $\Theta=\pi-1.815$.

On a constant-height portion of the arm use the upper semicircle
$$
       X=D-\cos v\,n+(W+\sin v)e_z,\qquad 0\le v\le\pi ,
       \qquad g=dv^2+(1+\kappa\cos v)^2d\sigma^2 .
$$
A geodesic traversing it with positive tangent component $y=\sin\gamma$ along $T$ and increasing $v$ satisfies
$$
       \frac{d\log y}{dv}=\frac{\kappa\sin v}{1+\kappa\cos v},
       \qquad \frac{d\sigma}{dv}=\frac{y}{(1+\kappa\cos v)\sqrt{1-y^2}} .
$$
These equations follow by resolving the unit tangent as $yT+\sqrt{1-y^2}X_v$ and setting its tangential acceleration to zero. One can prescribe $\kappa$ **along the geodesic** and then recover the spine. Here take
$$
  k=.48\max(0,2t-1),\quad
  \kappa=\begin{cases}-k&0<v<\pi/2,\\ k&\pi/2<v<\pi,\end{cases}
  \qquad y(v)=\frac{.6(1-k)}{1-k|\cos v|}.
$$
Both wall bearings have $y=.6$. Write
$$
    I=\int_0^\pi \frac{dv}{\sqrt{1-y^2}},\qquad
    J=\int_0^\pi\frac{y\,dv}{(1-k|\cos v|)\sqrt{1-y^2}} .
$$
The crossing uses arclength $I$ on the top and $J/2$ on the spine for each half. In the rest of this construction use
$$
 \begin{aligned}
  Z&=.05,\qquad I_0=5\pi/4,\qquad H=.025+.4(I_0-I),\qquad l=.75 H,\\
  X_*&=(4.3-J)/2,\qquad R=(J-.6 I)/2,\qquad A=kJ/2 .
 \end{aligned}                                                             \tag{3}
$$
On the last $4.3$ of the **spine** put five constant-curvature pieces of lengths and turns
$$
 \begin{aligned}
    &X_*-l,\quad l,\quad J/2,\quad J/2,\quad X_*,\\
    &R,\qquad 0,\qquad -A,\qquad A,\qquad -R .
 \end{aligned}
$$
Split the last piece into length $l$ straight first and length $X_*-l$ carrying the whole final turn. This makes the angle profile symmetric and restores the original total length and turn of each clock. In the transverse calculation the roof has constant height $W=Z+H$. Continue the geodesic to height $Z$ at either end on the straight pieces of length $l$. Its tangent there has axial component $.6$ and vertical component $\pm .8$. Thus the total length $I+2H/.8=I_0+.0625$ is fixed. Relative to their respective origins at the start of this arm the two foot clocks are
$$
                 s_A=X_*+R-l,\qquad \ell_C=4.3-X_*-R+l.
$$
These are constant by (3), at all poses. In particular the two arms of the geodesic are attached to fixed material labels, and the bearings are constant in their wall frames.

We use the following bounds checked in Section 5:
$$
   3.595<I\le I_0,\quad J<2.698,\quad 0\le R<.271,\quad
   X_*-l>.682,\quad 0\le R/(X_*-l)<.398 .
$$
The nonnegativity of $R$ also follows directly by subtracting the integrands. On the first half their difference has the sign factor $2\cos v-1-k\cos^2v$ times the positive factor $.6 k/[(1-k\cos v)\sqrt{(1-k\cos v)^2-.36(1-k)^2}]$ for $k>0$. Both increase with $\cos v$ and the average of the first is $4/\pi-1-k/2>0$. The spine has $|\kappa|<.494$ everywhere off the joins. The smallest angle is still $-1.815+h$, since $A<.648$. The new maximum is $\Theta+R$. In particular the angle range is at most $\pi$, since $k$ vanishes until $h>.84$.


## 3. Carrying this inverse design on a closed sphere

The low height $Z+H$ needed on the final arm alone would reinstate a very short route across the earlier changing junction. Keep the tall initial profile there. More precisely put
$$
 W_0=.55+3.18\min\left(1,\frac{\sigma}{3.4931},
                                   \frac{S-\sigma}{S-4.3931}\right).
$$
The new height is the minimum of $W_0$ and the following decreasing function $W_1$. Starting from the right, use $W_1=Z+H$ beyond $\sigma=10.90$ and
$$
          W_1=Z+H+.1(10.90-\sigma)^2\qquad(10.31\le\sigma\le10.90).
$$
To continue further left put $p=.2(10.90-10.31)$, $a=\sqrt{.06^2+.74^2p^2}$ and $x=.74(10.31-\sigma)$. Set
$$
        W_1=W_1(10.31)
              +\frac{a(\cosh x-1)+.74p\sinh x}{.74^2}.
$$
The slope is continuous at these two joins. Taking the minimum only introduces downward jumps in the slope. On the last nonpolynomial piece,
$$
                     (W_1'')^2=.06^2+.74^2(W_1')^2 .
$$
For $u\ge0$ one has
$$
     .25(1+u)^3-.494^2(1+u)-.06^2-.74^2u
                 =.002364-.041636u+.75u^2+.25u^3>0 .
$$
Thus (1) holds there. The short quadratic piece lies on the first part of the final arm where $|\kappa|<.398$ and $.398^2+.2^2<.25$. All other pieces have nonpositive second derivative. The top and the two oblique leads in Section 2 are indeed on the constant part because the first seat is at spine arclength $S-4.3+X_*-l>10.98$. This proves reach at least one for the whole reference sphere throughout the motion. These reference spheres vary continuously in $C^1$ graphs. The core feet of converging points near the distance-one level converge by compactness, uniqueness and Hausdorff continuity of the cores, which also gives convergence of the level normals.

At the first pose the planar spine is unchanged from the concave-height proof. The calculation in Section 5 gives
$$
   {\rm diam}(K)<7.561,\qquad
   \inf_{\text{routes on the initial level}}{\rm length}>7.400
$$
for the old junction labels $s=2.1281,\ell=5.7581$ at height $Z$. For the route computation the planar projection still crosses the extended spine. On the spine use the same two distances with height differences $W+1-Z$, and beyond the tips the same ray arguments. At the left tip the height is still $.55$ and on the right ray the planar sum alone suffices.

For the material lower bound take the neutral mark $s=1$ and the right tip mark with vector $n\cos(\pi/4)+T\sin(\pi/4)$ from the tip, at height zero. Initially the chord is below $6.36764$ as in the height proof. At the last pose the only change from that computation is the displacement of the right tip. In the frame of $\Theta$ it is the following complex number, using $\operatorname{sinc}u=\sin u/u$:
$$
  2(X_*-l)e^{iR/2}\operatorname{sinc}(R/2)
       +2l e^{iR}+J e^{i(R-A/2)}\operatorname{sinc}(A/2)-4.3 .
$$
The old chord has components $(7.84479,10.10312)$ to within $.00002$ in the starting axes. The displacement components in the $\Theta$ frame are in $(-.076,-.075)$ and $(.100,.102)$. Thus the final chord exceeds $12.680$. In the frame of the first new seat, the chord between the bridge feet is
$$
                 2l+J e^{-i A/2}\operatorname{sinc}(A/2)+2i .
$$
Its length is above $3.119$ and below $3.120$ at first and between $2.980$ and $2.983$ at last. These estimates follow by substituting the endpoint intervals in Section 5, with the elementary sine and cosine series through degree 16 and remainder below $10^{-9}$ on arguments of magnitude at most $1.33$.

## 4. Converting the two geodesics to exact metric bridges

The key feature of this design is that the entire framed crossing at **each** pose is already on the thick reference sphere. We use the [two-offset extension](./R940-preserving-exact-surface-patches-in-a-closed-tube-by-adding-two-reference-offsets.md) after perturbing only the prescribed data. Here are details addressing the curvature jumps, the oblique footprints and the four disks.

Let $E$ be the tangent along the crossing from the neutral side to the opposite side, $N$ the inward normal and $Q=E\times N$. In arclength the frame satisfies
$$
             E'=bN,\qquad Q'=mN,\qquad N'=-bE-mQ .
$$
On the leads both controls vanish. On the semicircle the two normal curvatures in the meridian and spine directions are $1$ and $\kappa\cos v/(1+\kappa\cos v)$. Therefore
$$
           b=1-\frac{y^2}{1+\kappa\cos v}\ge 1-.36/.52>.30,
                      \qquad b^2+m^2\le1.
$$
The controls on the cap have continuous one-sided values at the two ends, and are continuous across $v=\pi/2$ because the spine term is zero there from both sides. The cap controls are uniformly continuous in the moving arclength interval, including their one-sided endpoints. The complete middle paths are embedded by the increasing cap coordinate and their distinct vertical leads. All opposite centers at radius $\lambda=.995$ of distinct points on this sphere have distance strictly above $2\lambda$, by reduction from one.

Detach $.01$ of geodesic length from each flat lead. That is less than the shortest lead $.025/.8$. Approximate the remaining controls by convolution in arclength, keeping the control disk of radius one and $b\ge0$. Restore both endpoint poses with arbitrarily small variations supported in the positive cap interior using the six-column Gram inverse in the [geodesic strip proof](./R940-turning-and-twisting-a-whole-geodesic-strip-with-prescribed-end-frames-at-unit-curvature-cost.md). The endpoint map is smooth in the six coefficients and continuous together with its coefficient derivatives under $L^1$ convergence of bounded controls. An interval about the arclength midpoint suffices for a uniformly invertible Gram matrix since the normal curvature is positive there at every pose. Hence one may include arbitrarily small seat errors in this correction. All perturbed controls have norm strictly below $1/\lambda$.

Here it matters that the smoothed middle still has strict opposite-center separation. On pairs bounded apart use compactness and uniform convergence. On shrinking intervals of length $d$ use a local coordinate $w\in[0,1]$, mean denoted by a bar. Direct integration of the frame equations gives the squared distance of the opposite centers minus $4\lambda^2$, divided by $d^2$, as
$$
       1-\lambda^2|(\bar b,\bar m)|^2
              \ \pm 2\lambda\int_0^1 (1-2w)b(w)\,dw+O(d).
$$
The remainder only uses a uniform control bound. For instance the cross term follows by integrating the linear expansion of $E$ about the initial frame and the expansion of $N$ at the final station. As the smoothing and perturbations tend to zero the controls on any shrinking interval, after taking a subsequence, approach either a constant vector or a fixed vector of norm at most one multiplied by some function $f$ between zero and one, up to a uniform $o(1)$. In the latter case use the convolution of the cap indicator for $f$. These are all cases because the only jumps adjoin a flat lead. For $z=\bar f$, rearranging $f$ to the left and right ends gives $|\int(1-2w)f|\le z(1-z)$. The lower bound
$$
            1-\lambda^2 z^2-2\lambda z(1-z)
                         \ge 2(1-\lambda)/(2-\lambda)>0
$$
handles both cases. Thus the strict test persists, uniformly for sufficiently small choices.

Apply the [logarithmic switching construction](./R940-logarithmic-switches-preserve-both-rolling-ball-signs-on-a-twisting-geodesic-strip.md) with bound $1/\lambda$. It gives one exact metric on a positive width through all the poses, flat end seats, uniform approximation of positions and the full frame, and the opposite-center test throughout the strip. As there, keep room for small endpoint corrections. Approximate the entire waist product $|z|\le Z$ in its own fixed arclength by a smooth plane outline times the height interval, leaving small flat neighborhoods of the two fixed foot labels. In particular the flat pieces can include the entire detached segments. They lie on the straight lengths $l$, going toward the cap from the foot by planar length $.006$ of at least $.01875$. At the foot on the other side of that straight interval the curvature can be cut off in an arbitrarily short additional open interval. As in the junction proof, convolve the signed curvature, cut it to zero at the seats and restore the three plane closing equations by three small bumps in a fixed terminal arc. Curvature stays strictly below $1/\lambda$ and the plane product satisfies the opposite-center inequalities by short graphical comparisons and compactness away from the diagonal.

Match the end data of the strips to the corrected plane seats. In these planes, the developed tangent is $.6T\pm.8e_z$ and $Q$ is $-.8T\pm.6e_z$ with the same sign. The transverse segment in the flat end seat of the strip thus has a fixed material direction relative to its own wall. Extend each flat end down the detached $.01$ portion and across the line $z=Z$ inside the seat. Reducing the width after the seat choices allows the oblique strip to overlap the wall in an open flat region. This gives identical plane data and a fixed metric on each overlap.

For completeness the entire controlled strip after the two cuts is separated in the reference from the old annulus by at least the positive height gap $.008$. Thus its opposite-center comparisons with that annulus persist under approximation by compactness. Detached pieces and the annulus lie on the extended planar product. At the cut line the center comparisons of the detached rectangle with the controlled strip persist right up to the join. For a small distance into the strip the derivative of **both** signed centers along the middle has positive projection on the unit tangent going into the strip at the cut. Indeed the tangent can be approximated arbitrarily closely there and the normal speed bound in the switching proof is a fixed $\rho<1/\lambda$. The projection remains positive on a smaller width. Moving the comparison point backward along the flat extension then increases the squared opposite distance, starting from a comparison at the cut line itself. All pairs away from these joins use compactness or the common plane product. The upper and lower bridges have disjoint middle images, hence strict mutual comparisons persist by the reference margin. These arguments work on slightly enlarged working pieces, with the corners of the annulus attachments rounded in the flat seats.

All donor centers at radius $\lambda$ are arbitrarily close to their respective signed offsets of the reference spheres, uniformly over all poses. This uses the frame approximation, followed by width reduction. Choose center tolerance at most $10^{-6}$. The two-offset theorem, with its relative smoothing and material registration, now gives actual closed embedded spheres continuous in $C^2$, preserving the donors and with reach arbitrarily near or above
$$
             \lambda+10^{-6}-\sqrt{4\lambda\,10^{-6}+2\cdot10^{-12}}>.993.
$$
The positional errors can be taken arbitrarily small by decreasing the tolerance and the smoothing scale. All stated strict size and motion bounds persist by the chord and diameter comparisons. The lower bound on initial route lengths persists as well. For example the new sphere is arbitrarily close to the initial reference and its two marks remain on opposite sides of the planar extended spine. The old exclusion of the interior of the distance-one neighborhood for all points of the sphere applies with radius reduced by the Hausdorff error. The path lower bounds using the spine and the tips then converge to the old bounds. Each band splits one boundary of the waist into two, so the prescribed part has four boundary curves on the resulting sphere. The complementary disks have the same guaranteed thickness as the rest of the sphere. No estimate of their metric error follows from the offset interpolation.

## 5. Bounds and reproduction

Run the [integer script](../scripts/r940_bound_the_inverse_geodesic_on_a_turning_arm_and_the_height_of_the_two_turn_sphere.js) without arguments. The V8 calculation gave, with single spaces and a final newline, SHA-256 20fb2df7e7a7a871b9352b53f5b818aa6b19977f4daba4614c3fbe45124a7513 and the line

    7539201375210 7422391959584 2697866278774 3595015602297 3595034533478 2694204073738 2694310869003

The units are $10^{-12}$. The first two entries are the sampled initial core diameter and the sampled minimum of the lower bound on route length for the old junction marks. The third is an upper sum for $J$ over all $k$. The last four are lower and upper sums for $I,J$ at $k=.48$.

For the first two entries the spine and distance calculations are the same as in the height proof. On $0\le \sigma<5$ one may omit the new roof since $W_1(5)>3.73$ by direct substitution. For the rest use the smaller of the two heights. The new roof has absolute slope below $2.84$ wherever active. Indeed on the hyperbolic part $W_1''=a+.74^2(W_1-W_1(10.31))$ and $|W_1'|\le W_1''/.74$. With $2048$ equal arclength intervals the two-point errors are bounded by
$$
                      \sqrt{1+2.84^2}\ S/2048<.0215 .
$$
Here the diameter is attained using the top and bottom endpoints of the sampled vertical intervals, and the route price is the sum of two distances to one top point. Allowing $10^{-6}$ of additional arithmetic error proves the bounds of Section 3.

The last five entries follow from monotone sums on $0\le v\le\pi/2$. Set $D_v=1-k\cos v$, $P=.6(1-k)$. Then $y=P/D_v$ decreases in both $v$ and $k$. For an upper bound on the second integrand use $y/\sqrt{1-y^2}$ at the smaller $k,v$ divided by $D_v$ at the larger $k$ and smaller $v$. There are $512$ equal steps in $k$ and $1024$ in $v$. For the endpoint use $32768$ equal steps in $v$ and the two endpoint rules. The resulting bounds with arithmetic error give
$$
          I(.48)\in(3.595014,3.595036),\qquad
          J(.48)\in(2.694202,2.694312).
$$
The global bounds use monotonicity of $I$ and the upper sum for $J$.

The arithmetic allowance can be checked as follows. Products and quotients in the indicated scale truncate toward zero and the square root is the integer floor. The initial spine coordinates have errors below $2\cdot10^{-7}$ each as in the finite calculation for the concave-height profile. In the extra height calculation $0\le x<4$ and the Taylor remainder after degree 36 is below $10^{-15}$ using $e^4 4^{37}/37!$. For fixed argument the propagated truncations in the degree recurrence contribute below $36e^4\cdot10^{-12}$ to either series, since each error propagates with successive factors bounded by $4/j$ starting with $j=1$. The argument error is below $3\cdot10^{-10}$. Even with a factor 55 for differentiation of either series, the resulting height error is below $10^{-7}$. Thus $10^{-6}$ covers either distance computation. For the monotone sums the arguments use $|\pi-3.141592653590|<10^{-12}$ and truncation at scale $10^{-12}$. The cosine recurrence through degree 24 gives error below $10^{-10}$ for these arguments. The factors $D_v$ and $\sqrt{D_v^2-P^2}$ are above $.51$ and $.41$. With errors below $2\cdot10^{-10}$ in the inputs $D_v,P$, the square root error is below $10^{-9}$ and the errors after division below $10^{-7}$. The sums use exact integer addition before multiplication by $\pi$ and averaging, giving the same $10^{-6}$ allowance.

## 6. A wall-to-bridge shortcut requires a different initial filling

**Proved.** Although the old wall-to-wall test at the turning junction passes, the four disks chosen close to these reference levels cannot be retained as the initial object of a solution with the same marked waist and bridges. There is a shortcut from a wall to the interior of the upper bridge. In fact the following two labels already require a relative Gram error above $.058$ for sufficiently close choices in Section 4.

Take the neutral mark $B$ at relative arclength $s=2.42$ on the final arm, at height $Z$. To specify the second label use the last pose of the reference geometry and $k=.48$. Write $I_*,J_*$ for the integrals $I,J$ of Section 2 restricted to $0\le v\le .94$. Mark the middle of the bridge at arclength $u=H/.8+I_*$ from its first foot. Use this **same** length at the initial pose and after the exact strip construction. One has
$$
       1.118083<I_*<1.118091,\qquad 1.046994<J_*<1.047021.
$$
For reproduction the two endpoint rules of Section 5, replacing the angle step by $.94/32768$ and the multiplier $\pi$ on the means by $.94$, give the four scaled integers

    1118084740179 1118088736132 1046996356052 1047018388412

The same $10^{-6}$ error bound works.

The initial arm on the relevant interval is a straight spine with constant roof height. In its flat development the wall point is $(2.42,0)$ and the bridge point is $(s_A+.6u,.8u)$. The whole segment lies over relative spine stations between $1.74$ and $2.42$ on the constant-height part and uses only the first wall and the top semicircle. Its length is less than $1.252$.

At the last pose use the frame of the tangent at the beginning of the central negative turn with origin horizontally on the spine and vertically at $Z$. With $t_*=kJ_*$ the reference bridge point has coordinates
$$
 \left((1/k-\cos .94)\sin t_*,\
       (\cos t_*-1)/k-\cos .94\cos t_*,\ H+\sin .94\right).
$$
The neutral mark lies on the next turn. For $\phi=-A+k(2.42-X_*-R-(1-k)J/2)/(1+k)$ its coordinates are
$$
 \left((2\sin A+\sin\phi)/k+\sin\phi,\
       (2\cos A-1-\cos\phi)/k-\cos\phi,\ 0\right).
$$
Substituting the integral intervals gives the first triple within $.0003$ in each coordinate of $(.71940,-.77446,.96534)$ and the second within $.0005$ of $(1.20696,-1.55210,0)$. Hence their distance exceeds $1.3305$.

The final chord stays above $1.330$ and the initial path stays shorter than $1.254$ on sufficiently close actual carriers. Indeed extend the reference path at either end by the short segments to the actual prescribed points and project the path onto the actual initial carrier. In the layer of depth $\eta$ about a surface of reach above $.99$, projection has Lipschitz constant at most $.99/(.99-\eta)$ by the two tangent-ball inequalities. The required depth and both added lengths tend to zero with the positional errors. This argument needs no metric estimate on the four disks. The ratio of the final chord to the initial route forces error at least
$$
                    (1.330^2-1.254^2)/(1.330^2+1.254^2)>.058 .
$$
It applies as well to a changed final filling retaining the marked points and that initial shortcut. A viable change keeping the same hard pieces must also change the initial disk near this developed segment.
