# Two positive turns swap through a thick marked sphere with both whole ends

**Proved.** Split the changing part of each arm into two arcs of equal length. Transfer most of the turn from one arc to the other while keeping both curvatures strictly positive. On smooth embedded spheres this gives
$$
       D_0<9.982,\qquad \inf\operatorname{reach}>1,\qquad
       \delta_{\rm mat}>3.022,\qquad \delta_{\rm E}>1.509 .
$$
The displacement bounds occur at the same endpoint. Keep one common material metric on both whole terminal caps, a full middle cylinder and the equatorial band of width $.10$. Every initial path between these marks, on the entire body, pays the spatial two-end test (1) below at every phase. The two arms can be varied independently.

In another version keep the entire band of width $.02$ and eight long strips in both signs of height, attached to this band. In the tested common region there are subsets of area greater than $.40$ **each** with $K>.05$ and $K<-.05$. The two principal curvature magnitudes change there in reciprocal ratios, exceeding $3.40$ and below $1/3.40$, and exceeding $8.20$ and below $1/8.20$ on the inner strips. The resulting materials have the same displacement and reach bounds. Both versions allow the area form, volume and integrated mean curvature to be fixed.

The change of initial body addresses the [conformal frame obstruction](R940-a-conformal-frame-excludes-the-terminal-product-in-the-delayed-turn-at-one-ppm.md). The terminal straight has length $.78$. The next $3.25$ units of the axis are already curved at the initial time. In particular the initial product rectangle of length $3.34$ used there is absent. The common metric still has to be extended over four disks.

## 1. Geometry and labels

Follow the conventions of the [delayed turn](R940-delaying-a-fixed-turn-with-both-whole-terminal-caps-and-all-spatial-tests.md). Use coordinates $(x,z,y)$ with height $y$. The planar axis of the right arm starts at the origin with tangent along the first axis. Its successive pieces are a straight of length $P$, two turns of arclength $D$ each, and a straight of length $L$. The turn angles are $t$ and $F-t$ in the positive direction. The constants are
$$
  D=3.25,\quad F=1.95,\quad A=1.605,\quad J=F-A=.345,\quad
   J\le t\le A,\quad P=.97,\quad L=.78,\quad
   b=1.004,\ H=1.91,\ h=.05,\ a=.10.
$$
The initial value is $A$ and the final one $J$. Reflect the other arm in $x=0$. Add the vertical segment of half length $H$ and the ball of radius $b$. Write
$$
  B=D/A,\quad C=D/J,\quad R=B+b,\quad r=B-b,\quad
  T=P+2D+bF+L,\quad M_i=P+2D-bF+L,\quad
  H_0=H-h,\quad U=2H_0+\pi b .
$$
These give $B>2.0249$, $C>9.4202$, $T=10.2078$ and $M_i=6.2922$.

For $T_\alpha=(\cos\alpha,\sin\alpha)$, $J_\alpha=(-\sin\alpha,\cos\alpha)$, the axis endpoint is
$$
       E(t)=(P,0)+(D/t)(J_0-J_t)+(D/(F-t))(J_t-J_F)+LT_F .
$$
The axis angle is increasing in $t$ at each interior point of either arc. Thus $E_1$ increases during the motion since $F<\pi$. Its initial and final values are $2.0412864\ldots$ and $5.0634188\ldots$ and $E_2(A)=5.9838220\ldots$. The reach proof for the delayed turn applies with margin through $1.003$ since $b+1.003<B$. In particular after angle $\pi/2$ on the axis, the first coordinate is at least $E_1(A)>b+1.003$. Normal parallels up to that angle are increasing in first coordinate.

The greatest initial axis distance is at most
$$
       \max\{2(P+B),\,2E_1(A),\,B+|E(A)-(-P,B)|\}.
$$
Indeed by reflection we can take the points on opposite arms. The first arcs lie in the disks of radius $B$ centered at $(\pm P,B)$, which also contain the corresponding straight leads. With one point fixed the squared distance on the other second arc and last straight is convex along that part of the axis. Its second derivative is at least twice one minus twice the distance divided by $C$, and the derivative is continuous at their join. The crude distance bound $\sqrt{4(P+B)^2+E_2(A)^2}<C$ suffices here, since $A>\pi/2$. Comparing the two ends of that part gives the claim. Adding the height and ball gives
$$
         D_0\le 2b+\sqrt{4H^2+(B+|E(A)-(-P,B)|)^2}<9.98155.
$$
Two reflected marks on the rigid caps increase their separation by $2(E_1(J)-E_1(A))>6.04426$, which proves the marked estimate even for improper alignments. The final first coordinate on the outer turn at angle $\pi/2$ is $P+(C-B)\sin J+B+b>6.5000$. Its reflection and the initial diameter give $\delta_{\rm E}>1.509$.

Keep the middle cylinder $|x|\le a$, the entire terminal pieces after the last straight and the full low band $|y|\le h$. On the two walls use the separate outer and inner arclength labels from the middle and the height coordinate. On either free upper side subtract $h$ from the height. Use the meridian labels $M(d),V(d)$ at the central and terminal cuts, and the outer and inner labels $O(m),I(n)$ at height zero in this shifted convention. Thus $a\le m\le T$, $a\le n\le M_i$ and $0\le d\le U$. At an axis angle $\alpha$ the transverse coordinate determines position relative to the axis and normal by
$$
  \theta=\min(\pi,(d-H_0)_+/b),\qquad
  z=-b\cos\theta,\quad Y=\min(d,H_0,U-d)+b\sin\theta,\qquad
  zJ_\alpha+Ye_y,\quad -\cos\theta\,J_\alpha+\sin\theta\,e_y .
$$
The side metric on a turn of radius $B_*$ is $dd^2+(B_*+b\cos\theta)^2d\alpha^2$. Both straights are products.

For any initial path of length $l$ between hard labels write $X_i,N_i$ for the assigned positions and normal lines at any target time. For every spatial unit vector $e$, with $\phi_i=\arcsin|e\cdot N_i|$, the test is
$$
 |e\cdot(X_2-X_1)|\le
       \int_0^l \cos\big(\max(0,\phi_1-s,\phi_2-l+s)\big)\,ds .        \tag{1}
$$
As in Section 1 of the [middle-cylinder proof](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md), handle excursions in one free side. We use either a target curve of length at most $l$ with perpendicular normal line of angular speed strictly below one or, at lengths at least $\pi/2$, the strict price
$$
       \sup_e\{e\cdot(X_2-X_1)+\lambda(\phi_1)+\lambda(\phi_2)\}<l,
                            \qquad\lambda(u)=u-\sin u .             \tag{2}
$$
The concatenation there applies to all initial paths.

## 2. Two comparisons through both moving joins

For an excursion one may clamp the longitudinal coordinate to the endpoint range and take its running maximum in the travel direction. Wherever the new longitudinal speed is nonzero, the longitudinal coordinate is unchanged. Thus this operation shortens weakly, keeping $d$ unaltered. For two points on either cut use the cut meridian. For two points on $I$ project to the inner arclength, which has the smallest longitudinal coefficient. The outer pair and the mixed rim pair will be treated below.

The direction of the two-turn tangent at a parallel point can be written explicitly. Measure $m$ from the **start of the first turn** in the direction of travel, with first angle $t$ and sign $\sigma=1$ for outer or $-1$ for inner. In reverse travel the first angle is $F-t$ in the original clock. Use a plane frame with first vector along the initial direction of travel and second vector towards the turning center. With $s_1=D+\sigma bt$, $s_2=D+\sigma b(F-t)$ the tangent angle in that frame is successively
$$
    \alpha(m,t)=\frac{mt}{s_1},\qquad
    F-\frac{(s_1+s_2-m)(F-t)}{s_2},\qquad F                         \tag{3}
$$
on the first arc, second arc and following straight. The preceding straight has angle zero. This function is nondecreasing in both variables, including across the moving joins.

For $M$ to $I$ use inner arclength $x$ and $f=b(1+\cos\theta)$. The longitudinal line element is $dx+f\,d\alpha$. Take $d$ increasing in the weak sense by its running maximum, which only decreases $f$. For $V$ to $O$ use outer arclength in reverse and $f=b(1-\cos\theta)$. The line element is $dx-f\,d\alpha$. Now take the **future** running maximum of $d$, decreasing to zero. It increases $f$ at each point of the parameter interval and thus still shortens. In both cases the new $f$ is nonincreasing. Write $\alpha_i,\alpha_*$ for initial and target functions, including the appropriate lead. In the first case $\alpha_i\ge\alpha_*$, in the second $\alpha_i\le\alpha_*$, by (3).

For a common proof write the sign in $dx+\epsilon f\,d\alpha$ as $\epsilon=\pm1$. Keep $d$ and equate the longitudinal line elements in the two poses, starting at the cut. Solve on consecutive target pieces for $x_*$ with the final straight extended if needed. The coefficients are positive, since in the outer case $2b/R<1$. Put
$$
 q=x_*-x_i,\quad B_*=\epsilon(\alpha_i(x_i)-\alpha_*(x_i))\ge0,
 \quad \gamma=(\alpha_*(x_*)-\alpha_*(x_i))/q,\qquad
 I_*=-\int\epsilon(\alpha_i(x_i)-\alpha_*(x_*))\,df
$$
with $\gamma=0$ for $q=0$. Integrating by parts gives
$$
 q=\frac{f B_*+I_*}{1+\epsilon f\gamma},\qquad
 dI_*=\frac{B_*-\epsilon\gamma I_*}{1+\epsilon f\gamma}(-df) .
$$
Thus $I_*,q\ge0$. Stop longitudinal motion on reaching the desired label and finish the transverse motion. This proves both comparisons with the actual target normals.

## 3. The other two meridian to rim comparisons

The [certificate](../scripts/r940_check_two_interchanging_turns_on_the_sphere_with_both_caps_fixed_in_material.js) uses row 0 for $M$ to $O$ and row 1 for $V$ to $I$. In both cases $m$ is as in (3), measured from the first turn in the chosen direction, and $d$ measures transverse distance **from the indicated rim**. Thus row 1 reverses the transverse coordinate. Put $s=P-a=.87$ or $s=L=.78$ respectively. For an endpoint in the lead use the product segment in both poses. Write $Z(x,y)=\sqrt{x^2+y^2}$.

For each pair $(u,d_*)$ in this table we claim length at least $Z(s+m,d)$ and a target comparison of this length throughout $0\le m\le u,\ 0\le d\le d_*$.

| Row | Pairs $(u,d_*)$ |
|---|---|
| 0 | $(.52,4.15),(.90,3.25),(1.70,2.74),(2.50,2.50),(3.30,2.32)$ |
| 1 | $(.52,4.15),(.90,3.25),(1.70,2.63),(2.80,2.35),(5.4122,2.12)$ |

Indeed $du/(s+u)\le H_0$ in each case, so the unrolled segment already lies on the vertical part by the target turn and can continue as a true wall product. For row 1 inner projection gives the initial lower bound. Row 0 uses only the first initial turn here.

Use Section 3 of the delayed-turn proof with angle $m/R$ and radius function $\rho(v)=B+b\cos\theta(v)$. Put $Z_*=u(s+u)/(bR)$. A path with maximum transverse value $q$ on the turn has length at least
$$
              Z(s+m\rho(q)/R,\max(d,2q-d)).
$$
For $q\le H_0$ this suffices, and for $q>H_0$ it suffices strictly whenever $4q(q-d)>Z_*(q-H_0)^2$, by the bound on squared longitudinal loss there. For $d\le H_0$ this last comparison holds throughout $H_0<q\le U$ since $Z_*<4.526$ and $4U/(U-H_0)>5.48$.

For $H_0\le d\le d_*$ the values of $q\ge H_0$ still needing a test form one interval starting at $H_0$. Indeed the difference is quadratic, nonpositive at $H_0$ and strictly positive at $U$ in every table entry, by more than 11. On this interval we have
$$
    \frac{\rho(q)}{\sqrt{1+((d-q)_+/s)^2}}
            \ge \frac{R(s+u)}{Z(s+u,d)} .                           \tag{4}
$$
The function $\mathtt{analyticCheck}$ verifies it on cells of width $.002$ in $d,q$. It skips only cells where the strict quadratic comparison holds throughout, using the smallest $q$, largest $d$ on the left and largest $q$ on the right. Otherwise it uses the largest $q$ for the radius in (4), the largest $d$ and smallest $q$ for the denominator, and the smallest $d$ on the right.

Set $p=R(s+m)/Z(s+m,d)$, bounded by the right side of (4). As in the delayed-turn calculation, for entry transverse coordinate $j$ the covector lower bound is
$$
        Z(s,d-j)+pm/R+\int_0^j\sqrt{1-p^2/\rho(v)^2}\,dv .
$$
The minimum through $j=H_0$ is $Z(s+m,d)$ at $j=dm/(s+m)$. The derivative above $H_0$ is nonnegative by (4), which applies all the way to the turn maximum still under consideration. This proves the claim.

## 4. Length bounds at the shared transverse section

The new numerical issue is that radial weights on the two arcs differ greatly and neither arc can be removed in the initial distances. Use their shared meridian as a free intermediate coordinate $v$. Row 3 compares $M(d)$ to $V(e)$ through that meridian. The two other rows use the lower bounds below outside the rectangles of Section 3.

### An arc with one lead

For a straight of length $s$ and a circular turn of angle $\omega$ at radius $B_*$ put $\rho_*(v)=B_*+b\cos\theta(v)$. Start at transverse coordinate $d$ and end on the arc at coordinate $e$. For turn maximum $q\ge e$ we use both lower bounds
$$
 \begin{split}
 & Z\big(s+\omega\rho_*(q),\max(|d-e|,2q-d-e)\big),\\
 & \tau\omega+\min_{0\le j\le q}\{Z(s,j-d)+G(j)\}+G(e)-2G(q),\\
 & G(j)=\int_j^{q_\tau}\sqrt{1-\tau^2/\rho_*(v)^2}\,dv,\qquad
                q_\tau\ge q,\quad 0\le\tau\le\rho_*(q_\tau).
 \end{split}                                                        \tag{5}
$$
The second follows by splitting the angular traversal at its maximum transverse coordinate and integrating the covectors with angular coefficient $\tau$ and both choices of transverse sign. Use a fine grid of 1024 intervals of step $\Delta=U/1024$. The end coordinate $e$ here is on the grid. In a range $q\in[i\Delta,j\Delta]$ use the right endpoint for the radius and the domain of minimization, the left for the total transverse variation bound and subtracted primitive. Test dual heights starting at $\lfloor H_0/\Delta\rfloor$ every fourth index up to the second vertical part with coefficient equal to their radius, and the final height with coefficient $(B_*-b)(1-k/24)$ for $0\le k\le24$. The program uses a subset at each $j$ with $q_\tau\ge j\Delta$. A recursive interval may stop at any of these bounds. Updating its stopping threshold after seeing a single fine interval affects efficiency only.

As in the delayed-turn calculation take right endpoint sums of the transverse slope with monotonicity enforced by a running maximum from the high end. The frozen piecewise linear primitive is convex and underestimates the **variation** from either leg to the high point. The minimizing index of the leg can be searched on the whole primitive and clamped to the upper index $j$. On each fine cell the remaining norm term has second derivative bounded by $1/s$, so subtract $\Delta^2/(8s)$ for off-grid minimization. All leads in (5) have $s\ge.78$.

Use (5) with $B_*=B$, $s=P-a$ and $\omega=A$ for the first table. The second table uses $B_*=C$, $s=L$ and $\omega=J$ going backwards. In both cases the starting and ending transverse coordinates in the tables are on a grid of 64 intervals of step $h_*=U/64$. The first part of row 0, stopping before the shared section, also uses (5) directly with $B_*=B$, $\omega=m/R$ and $e=0$.

### Interpolation of distances

We detail a useful upper second derivative estimate. In this calculation the transverse meridians and the two rim segments are geodesics in their respective sides. For a distance of at least $l_0>0$ varying one endpoint along such a unit geodesic, an upper second derivative bound is $\coth l_0$. This holds in the upper-support sense, so the loss for a lower estimate by linear interpolation on a segment of length $\delta$ is at most $\coth(l_0)\delta^2/8$.

Indeed one may double a side across its edges. Fold a comparison path back into the side without changing length. The two opposite cuts can be reflected using the straight germ or a continuation with the turn curvature reflected about the cut. At either rim the surface metric is a product. The reflected rectangular grid thus gives an ambient metric with curvature at least $-1$. For an interior circular join or straight to turn join use smooth approximations of the axial curvature between its two bounds. All approximants have
$$
                 |K|\le 1/(b(B-b))<1.
$$
The metrics converge in the sense of distances here. In station and transverse coordinates all longitudinal factors stay between $1-b/B$ and $1+b/B$, and smoothings affect arbitrarily short station intervals. One can take longitudinal travel monotone by clamping and the running maximum, so its total change in those intervals is at most their total width. This proves convergence, also for arclength coordinates on a rim. At a cut use a constant germ on its side of the approach, with a product germ if the cut is taken on a straight. In particular this works separately for the two table domains and for the full side.

For the smooth estimate take a shortest path of length $l$. Use the parallel translate of the moving endpoint vector multiplied by $\sinh(s)/\sinh(l)$ along the path from the fixed endpoint. The second length variation is bounded by the integral of the squared multiplier derivative plus squared multiplier, using $K\ge-1$ and the vanishing endpoint accelerations. This is at most $\coth(l)$. Such paths give smooth upper supports, also at multiple shortest paths. The one-dimensional interpolation statement follows by subtracting the bounding quadratic. For instance a strict interior minimum below the chord after subtraction of a slightly larger quadratic contradicts the upper support there. Passage to the approximants above preserves the inequality.

The two table distances are at least $P-a+Ar$ and $L+J(C-b)$, respectively, so one can use 1.1 in either transverse variable. Interpolate each starting label in its table, minimize over the 65 shared labels, and subtract an additional $2.2h_*^2/8$ for the shared-coordinate interpolation. This proves the lower bound for row 3. For the subsequent interpolation of the full side distance on the tested cells, 1.1 again suffices. Indeed for row 0 outside its short rectangles either $d\ge2.32$ or $m\ge3.30$, which gives inner longitudinal distance at least $P-a+3.30r/R$. In row 1 use the product lower bound $Z(L+m,d)$ everywhere and $d\ge2.12$ outside the rectangles.

### From the shared section to the outer rim

For the remaining part of row 0 write $x=m-AR\ge0$ and $t_*=\min(J,x/(C+b))$, $f=(x-J(C+b))_+$. A lower bound from shared coordinate $v$ to the outer label is
$$
                  Z(f+t_*(C+b\cos\theta(v)),v).                     \tag{6}
$$
In fact the norm bound using the maximum $q\ge v$ has entries $f+t_*(C+b\cos\theta(q))$ and $2q-v$. Its square is increasing in $q$. Up to $H_0$ the longitudinal term is constant. Above $H_0$ half the derivative is bounded below by $2H_0-J(L+J(C+b))>0$.

Minimize the sum of the interpolated first table distance and (6) over the 65 shared points. For off-grid variation in $v$ use the actual second distance, bounded below by $x(C-b)/(C+b)=l_0$. The sum of actual distances is 2-Lipschitz, allowing a loss $h_*$. Also $1.1+\coth l_0\le 3+1.2/l_0$ for positive $l_0$. The program uses the smaller of $1.1h_*$ and $(3+1.2/l_0)h_*^2/8$, with the former for very small $l_0$.

For the outer to outer comparison append the missing two outer rim segments. In a full crossing with maximum on the first arc at most $H_0$, the first leg has product lower bound and the shared coordinate $v$ is at most $H_0$. Then (6) also gives the product bound. Otherwise use (5) restricted to first maxima at least $H_0$, starting its mesh one node at or below that height. Minimize over the shared coordinate with (6) as before. A first path required to attain the threshold still has a 1-Lipschitz length infimum in the end coordinate, since we may append meridian travel. The program subtracts $1.1h_*$ and obtains a strict excess over $T-a$.

## 5. Spatial prices and reproduction

Use the one-end maximization in Section 4 of the middle-cylinder proof, with the same nine displacement splits. Each split bounds the two-end supremum in (2) from above. For either of the first two rows, integrate the tangent (3) to get the rim position. In local coordinates from the cut the displacement components are
$$
  \left(s+\int_0^m\cos\alpha\,dl,\quad
          \int_0^m\sin\alpha\,dl-\sigma(z(d)+b),\quad -Y(d)\right).
$$
Use the normal lines represented by $(\sin\alpha,-\cos\alpha,0)$ at the rim and $(0,-\sigma\cos\theta,\sin\theta)$ at the other end. In row 3 use the two actual cuts from Section 1. For each retained cell the **same split** works at all vertices. For clarity we verify the interpolation losses.

On an interval of width $\delta$, a lower second derivative bound $-c$ on a price costs $c\delta^2/8$ for upper interpolation. This is stable under suprema. Rotate a maximizing direction of each one-end scalar product with its own normal to keep its angular cost fixed. For displacement $Z_*$ and rotation angle $\alpha$ the corresponding bound before split weights is
$$
 |Z_*''|+2|\alpha'||Z_*'|+(|\alpha''|+|\alpha'|^2)|Z_*|.             \tag{7}
$$
This is the rotating-direction argument of the middle-cylinder proof. Always $|Z_*|<14$, by the rim length plus the profile chord bounded by $\sqrt{4b^2+(H_0+b)^2}$, or in row 3 by the axis length plus the two horizontal offsets and the height difference. In a transverse coordinate use $3/b+14/b^2$, so 19 includes the initial distance cost. At fixed clock the varying rim angle has derivative at most $.331$ for outer and $.980$ for inner on each piece, and zero second derivative. With the initial distance term, 4 and 19 suffice, respectively.

Split the $m$ grid at every formula change, including $D+\sigma bJ,D+\sigma bA$. At each $m$ split the clock interval at $(m-D)/(\sigma b)$ clamped to $[J,A]$. On either part interpolate the clock by a normalized parameter $\xi\in[0,1]$. If that part has positive length in the interior, the same formula in (3) holds through the entire cell up to its boundary. The interval length is affine in $m$.

Here are bounds on each of the two turn formulas. Write $c=D+\sigma bJ$ for outer, $c=D-bA$ for inner, and $p=D/c$. Then
$$
 |\alpha_t|\le p,\qquad |\alpha_{tt}|\le 2bD/c^2,\qquad
 |\alpha_{mt}|\le D/c^2 .
$$
The displacement first derivative in the clock is at most $D$, since on each full arc the integral of $|\alpha_t|$ is $D/2$. Its second derivative is bounded by
$$
        (2D^2/3+2bD)/c+bp .
$$
Indeed integrate $\alpha_t^2+|\alpha_{tt}|$ on each arc, then account for a possible jump in the first derivative integrand at a join moving at rate $b$. The one-sided values of $\alpha_t$ are both in $[0,p]$. In (7) these estimates allow 40 and 124 for the two rows, multiplied by the square of the largest clock span on the cell for interpolation in $\xi$. In the initial branch $m\le c$, with upper endpoint $m_1$, one may instead use $p_*=m_1D/c^2$ and $q_*=2b/c$. Then the corresponding first and second displacement bounds are $m_1p_*/2$ and $m_1(p_*^2/3+q_*p_*/2)$, and the angular bounds are $p_*,q_*p_*$. Row 3 has fixed normals and the axis integral has second derivative bounded by $2D/3<2.2$.

When the clock endpoints depend on $m$, holding $\xi$ fixed allows an extra affine clock derivative of magnitude at most $1/b<1$. In this case the first and second displacement derivatives in $m$ are bounded by $1+D$ and $1+2p+(2D^2/3+2bD)/c+bp$. The angular bounds are $1+p$ and $(2b+2)D/c^2$. Hence 255 in (7) includes the initial cost. These separate interpolation errors add under tensor interpolation. The test only uses (2) on paths longer than $\pi/2$, by the lower bounds in Section 4.

Finally, in the mixed rim test use the original arclengths $m,n$ measured from the middle. Use the initial length lower bound $Z(m-2b\alpha-n,U)$ where $\alpha$ here is the initial outer angle at $m$. This is inner projection of the longitudinal coordinate. Use an $80$ by $48$ by $80$ grid in $m,n,t$. The combined length and price variation is at most three per unit of either label. The clock price derivative bound is $2D+D/(D+bJ)+D/(D-bA)<9.7$, using the two displacement and angular speed estimates.

### Run

The V8 output with no arguments is

~~~text
{"tests":[[0,56602,28309,4886,36046,2600],[1,164214,82122,4424,96214,2600],[3,3830,1915,1133,3354,2727]],"extra":[544294,773255,4549],"scans":4747090}
~~~

SHA-256 with one LF is `2a353b29cdd86c8e725a4a9b8c8247584e44ba8eb4386b1d814b6732212dc1d2`. The three rows give row index, visits including zero-width clock branches, successful cells, pairs of spatial coordinates evaluated, clock evaluations and minimum retained gap times $10^6$ rounded down. The extra lower gaps, on the same scale, are the full outer traversal above threshold, the mixed test and (4). The final count is the number of transverse intervals visited for (5).

Use the binary64 allowances of Section 5 of the middle-cylinder proof. The same trigonometric polynomials through degrees 36 and 37 with argument below $5.17$ have absolute errors below $10^{-10}$ including argument formation. Here the divisors $t,F-t$ exceed $.34$ and the circular radii are below 11. With the checked square root residual the pair of input components to a one-end price has errors below $10^{-6}$. The same guarded critical-point formula and half-angle expansion allow $.0001$ for price and cell arithmetic. The knots are accurate to $10^{-12}$ and the repeated knots discarded at the thresholds correspond to exact equalities. The discarded clock widths also have zero exact span. Both (3) and the positions are continuous across the changes of formula. In (4) the grid accumulation error is below $10^{-11}$, so the $.00002$ skip allowance and the verified positive gaps suffice.

In (5) the squared slope error is below $10^{-9}$, hence the slope error is below $3.3\cdot10^{-5}$ before and after taking the monotone maximum. The four primitive terms together over lengths at most $U$ cost below $.00091$. For the frozen convex surrogate the summation and searched norms each have errors below $10^{-11}$ since the lead lengths exceed $.77$. Immediate neighbor checks then bound missed improvement by $2\cdot10^{-10}$ per grid step by convexity, including in a truncated search. Thus $.0011$ suffices for each use of (5), including norms and endpoint rounding. At most two such losses add in a min over the common coordinate. Interpolation of table values uses positive weights adding to one. These estimates leave a strict gap inside $.0026$.

## 6. Smooth common regions

Smooth the axial curvatures by a short fixed even probability kernel in station. Each arm retains its length and total angle. Use the symmetric section and terminal smoothing, keeping middle and end germs rigid, as in Section 5 of the delayed-turn proof. These changes can approach the ideal first jets with principal curvature magnitudes strictly below $.999$. The short-chord and compact off-diagonal comparisons there retain reach above one. Use actual parallel arclength starting at the center and preserve a slightly larger vertical product about the low band.

For each of the four low walls use the same small preparation as in that proof. Give its parallel small strictly positive signed curvature $p$ in the straight intervals away from the collars of the two cuts. The initial and final poses of the parallel arc can be retained at every clock by three small curvature adjustments supported near the two joins with the straight portions and the join of the two turns. Indeed choose the three adjustment centers just inside the turns, at small fixed distance from the indicated joins. At distances tending to zero their three planar positions are noncollinear at every clock, by strict convex turning of both arcs and their total angle below $\pi$. For sufficiently small fixed distances and widths they retain a uniform moment determinant. Normalized angle-rate bumps at these centers give the three independent pose derivatives as in Section 5 there. One can keep the perturbations inside $.015$ of the joins in parallel arclength, with $p$ bounded away from zero there. Prepare constant small end collars, for example at distances $.13$ to $.15$ from the middle and from the terminal cut. On approach to the rigid zones taper to zero by distance $.12$. The prescribed first and last frames imply that the germs in these collars are the same in their own rigid frames through all clocks.

Use the [balanced negative metric](R940-more-than-22-units-of-one-negative-metric-including-the-moving-change-of-seam.md), Section 2, between the constant collars with one sufficiently small fixed $\mu>0$. This gives
$$
         dv^2+J_0(v)^2dx^2,\qquad J_0(v)=\cosh(\mu v),
$$
where $x$ is arclength on the prepared planar trace and $v$ is signed height parameter. Keep the full chart through at least $|v|=.06$, tapering farther out in the height variable. Join to the prepared vertical product inside the two constant collars, where finite propagation gives clock-independent germs up to rigid placement. This interpolation therefore has common metric as well.

The substitutions are arbitrarily small through two derivatives. As in the delayed-turn construction the three integral properties can be enforced by three further normal variations per free disk, in the outer plane on the last straight above the low region and at two opposite tilted profile points in the first bend. The plane patch can use distance $.36$ from the terminal cut and absolute height $1$. The first location has both principal curvatures zero. The others have the same nonzero transverse curvature and opposite longitudinal signs. The three derivative columns, proportional up to row factors to $(1,2H_{\rm mean},K)$, have uniform rank. Choose these controls away from the prescribed collars. Correct area in each disk and the allocated total volume and mean curvature changes by the implicit function theorem. Relative area registration is possible separately on the four connected complements.

To justify the simultaneous exact inequality on smooth carriers, first consider equality in the ideal proof. Strict prices exclude equality. In any curve comparison equality forces straight target travel and no excess length, by the strict angular-speed bound as in the delayed-turn proof. For the two new comparisons, the actual target curve cannot be straight over a positive part of **either** bend. On the vertical part over a bend any straight line must be vertical. On the round part the torus quartic excludes a line segment. On the straight axial products a straight segment to a vertical rim lies in the corresponding vertical wall unless it is in the cut. Both straight lengths are now fixed. Thus the original initial path at equality between a cut and its rim must be the corresponding product segment over the fixed straight. This follows by the clamping reduction and the product distance there. For projection to a rim with both ends on that rim, equality forces zero transverse variation. This includes the appended outer comparison, since travel into the first turn above threshold has strict excess, and below threshold the two product bounds force shared coordinate zero. In (6) with $v=0$ any actual transverse maximum above zero is strict by its monotonicity. For two marks on a cut, equality forces constant longitudinal coordinate.

Hence every ideal equality path lies in the interior of a larger common region. In particular for this argument on the fixed straights one can and does retain the balanced charts and their joins up to $|v|=H-.0001$ **where the equality segments run**, with an open buffer. More precisely the only additional heights needed, with either sign, are
$$
      |v|\le h+H_0\max\left(0,\frac{P-x}{P-a},
                              \frac{x-(M-L)}L\right),
                     \qquad M=T\ \text{or}\ M_i .                  \tag{8}
$$
The formula uses the ideal lengths, replaced by true fixed parallel lengths in the smooth material. It lies below $H-.0001$ away from the rigid end distances through $.12$. Retain the full chart on these wedges and on the low band with fixed extra widths. The existence proof cited above allows height through 2. The plane correction point at distance $.36$ and absolute height $1.40$ clears (8), since $.05+1.86(.78-.36)/.78<1.06$. The tilted corrections are also clear.

If violations occurred for arbitrarily small smoothings and substitutions, limiting bounded-length paths, clocks, marks and directions would give equality in the initial comparison by compactness and lower semicontinuity. Such paths would eventually be contained in the larger common region, where the actual map preserves their lengths and the target normals have angular speed below one. This contradiction gives the first smooth version. The comparison may be made before relative area registration since all assigned labels are fixed by it.

## 7. Large reciprocal changes on both curvature signs in the tested material

Fix a sufficiently close smooth version above. Along each of the two walls on each arm there are two intervals lying on circular portions for the **entire** clock. Using distance after the lead from the middle, and distance after the last straight in reverse from the end, take the closed intervals given by
$$
     [.045,D+bJ-.045]\quad\text{on the outer wall},\qquad
     [.045,D-bA-.045]\quad\text{on the inner wall}.                 \tag{9}
$$
Use the corresponding parallel arclengths, measured after $P$ or $L$ from the appropriate fixed origin. There is uniform room inside the arcs after smoothing and preparation. The two choices on each wall are disjoint, with strict room between. On a fixed larger interval about each, the signed curvature $p$ is constant in space for each clock. In particular it is $1/(D/t\pm b)$ or $1/(D/(F-t)\pm b)$. The adjustments in Section 6 are away from these intervals. Choose $\mu$ sufficiently small at the preceding step for finite propagation through $|v|\le .06$ inside the larger intervals.

On these regions the actual balanced solution, by its constant-data formula, is
$$
 X(x,v)=C_*(x)-\frac{J_0(v)-1}{p}N_*(x)
       +e_y\int_0^v \sqrt{1-(J_0'(w)/p)^2}\,dw,
$$
where $C_*$ is the planar circular trace and $N_*$ is its inward plane normal, in increasing arclength from the center. The same formula works for any smooth positive $J_1$ in place of $J_0$ with $|J_1'|<p$. It gives common metric $dv^2+J_1(v)^2dx^2$ and
$$
  K=-J_1''/J_1,\qquad
  |k_x|=\frac{p\sqrt{1-(J_1'/p)^2}}{J_1},\qquad
  |k_v|=\frac{|J_1''|}{p\sqrt{1-(J_1'/p)^2}}.                    \tag{10}
$$
This follows by differentiating in the two coordinates, whose tangent directions remain principal.

Choose a smooth even cutoff $\chi$ equal to one on $.012\le |v|\le .048$ and zero outside $.011<|v|<.049$. Substitute
$$
       J_1=J_0-.084\,n^{-2}\chi(v)\cos(nv) .
$$
Keep the substitution on (9) with a small longitudinal buffer and through $|v|=.05$ with a small vertical buffer. Interpolate the **position** changes back to zero inside the larger circular intervals and by $|v|=.058$. Use ordinary smooth cutoffs between zero and one fixed before choosing the integer $n$. Retain as the tested common set both ends, the middle cylinder, the entire band $|v|\le .010$, and (9) through $|v|\le .05$. Keep the larger common neighborhoods of the equality wedges (8) as well. The changes are separated from those wedges since the intervals (9) and their slightly larger supports lie strictly past the corresponding straight portions.

For sufficiently small fixed $\mu$ and large $n$ the positions and first jets converge to those before this last substitution. The first new curvature magnitude in (10) stays below $.983$ and the second below $.89$ since $1/p\le C+b<10.425$. In the transition the second form is the convex combination of the two second forms in the limiting common tangent frame up to $o(1)$. The cutoff derivatives multiply only differences in positions and first jets. This proves a uniform strict local curvature margin. Together with compact separation off short chords it preserves full reach above one. In the short-chord argument the uniform first-jet closeness gives graph neighborhoods with small slope, where integration of the bounded Hessian gives the strict two-sided normal-chord test. The three integral corrections are again possible with the same unused patches. In particular integrated mean curvature changes by $o(1)$, by freezing its coefficients at the unperturbed first jet and integrating the bounded second derivative difference by parts once. Registration relative to the retained collars works as before. Each complementary region remains a disk since the new strips extend from a single edge and are mutually separated.

We verify (1) for these marked pieces, since arbitrary changes of the high boundary could invalidate the earlier tests. Before the last substitution the full $.10$ band passes (1). At sufficiently close fixed choices all equality paths for those tests lie in its larger common region by the same compactness proof as in Section 6, applied also to equality. There they must be straight in the target. No nonconstant straight segment can have an interior point in the support of the position changes above. In the original balanced region such a segment would lie locally on a surface of revolution with constant negative curvature. Rotating it through small angles would yield a ruled open patch. Indeed the rotation direction cannot everywhere be parallel to the segment since the circular orbits have positive radii. This contradicts the ruled curvature formula in Section 2 of the balanced negative-metric construction. The argument also excludes a nonconstant segment with an endpoint inside that open region.

If a sequence $n\to\infty$ gave violations, first-jet convergence and compactness would now give an equality path in the fixed unperturbed problem. A nonconstant one avoids the closed support of the changes, including the remote corrections, and is contained in the retained common material neighborhoods along the path. Here one may keep all unchanged portions of the original common region outside the cutoffs, irrespective of the smaller set of tested labels. A constant one lies at a marked point with a fixed larger common neighborhood. Thus in either case the alleged violating paths eventually use a true common metric through their entire lengths, a contradiction. As before this argument precedes the final relative area registration.

On the indicated height intervals with $\cos(nv)>.62$ or $\cos(nv)<-.62$, (10) gives the two asserted signs with $|K|>.05$. The limiting area available on **each** sign is at least
$$
       8(2D+b(J-A)-.18)(.036)\arccos(.62)/\pi>.418 .
$$
The factor counts the two arms, the two intervals per wall and the two signs of height. The density tends to $J_0\ge1$. On the first of the paired circular intervals the longitudinal curvature magnitude decreases, and on the second it increases. The limiting large ratios approach $(C+b)/(B+b)>3.44$ outside and $(C-b)/(B-b)>8.24$ inside as $\mu$ decreases and $n$ increases. Their reciprocal transverse ratios follow from the fixed nonzero $K$. This proves the assertions for fixed choices of the parameters. The oscillation is used to prescribe real curvature on the common part. It gives no error limit on the unassigned interiors. Those four disks are the remaining metric problem.
