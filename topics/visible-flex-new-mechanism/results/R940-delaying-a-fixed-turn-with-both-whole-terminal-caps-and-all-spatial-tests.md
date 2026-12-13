# Delaying a fixed turn with both whole terminal caps and all spatial tests

**Proved.** One can retain a common metric on a full central cylinder, on the low band and on **both complete terminal caps** of a moving closed sphere. Every path between any of these labels, measured on the whole initial sphere, pays the two spatial normal penalties below at every pose. The two arms can move independently. The smooth carriers have
$$
   D_0<9.953,\qquad \inf\operatorname{reach}>1,\qquad
   \delta_{\rm mat}>3.014,\qquad \delta_{\rm E}>1.643 .
$$
Both displacements occur in the same pose. The area form, enclosed volume and integrated mean curvature can be fixed. The common metric can include additional regions on the walls, covering over $43.93$ units of strictly negative area in all. The path tests use the three original marked regions. Extending the common metric over the four remaining side disks is still open.

Here the bend travels along an axis of fixed length. The total turn stays fixed, so a material meridian at the end of the straight remains the **same** terminal meridian through all poses. This removes the crossing of tall marks into a spherical cap that caused the [transport obstruction](R940-tangent-transport-rules-out-the-sloping-cylinder-to-sphere-data-at-one-ppm.md).

## 1. Body and data

Use the planar tube and height convention $(x,z,y)$ of the [middle-cylinder construction](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md), with
$$
 B=2.015,\ b=1.005,\ F=1.95,\ P=1.40,\ L=3.35,\
 H=1.70,\ h=.05,\ a=.24,\quad 0\le t\le 2.20.
$$
Starting at the origin, go straight to the right for $P+t$, turn through $F$ at radius $B$ and continue for $L-t$. Reflect the other arm in $x=0$ with its own delay. Take the sum with a vertical segment of half length $H$ and a ball of radius $b$, and use its boundary. Set
$$
 R=B+b,\quad r=B-b,\quad S=P+BF+L,\quad T=S+bF,\quad M_i=S-bF,
 \qquad H_0=H-h,\quad U=2H_0+\pi b .
$$
The right axis endpoint is
$$
 E(t)=(P+t+B\sin F+(L-t)\cos F,\ B(1-\cos F)+(L-t)\sin F).
$$
Its initial first coordinate exceeds $2.0317$. The reach proof in Section 1 of the [changing-turn construction](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md) applies through spatial radius $1.004$. Indeed $b+1.004<B$, $b>1.004$, and after angle $\pi/2$ the first coordinate is bounded below by the endpoint first coordinate. Through angle $\pi/2$ the signed parallels are increasing in first coordinate. The two arms, including their end cones, thus stay separate away from the middle section. The convex hull of the two initial bend disks and endpoints gives
$$
 D_0\le 2b+\sqrt{4H^2+\max\{2(P+B),\,2E_1(0),\,
                            B+|E(0)-(-P,B)|\}^2}<9.95287 .
$$
The pair of reflected cap points with world radial angle $\pi$ in the convention $(\sin\alpha,-\cos\alpha)$ increases its separation by $2(2.20)(1-\cos F)>6.0287$. The outer parallels at turn angle $\pi/2$ reach $|x|=P+2.20+R=6.62$. The pair and diameter comparisons give both displacement bounds, even with reflections allowed.

Retain the whole central cylinder $|x|\le a$, the entire two ends beyond the final straight sections, and the height band $|y|\le h$. Use product coordinates in the center, rigid translations on both ends, and true outer and inner arclengths from the middle on the low walls. Their lengths are $T=10.639$ and $M_i=6.7195$. These prescriptions agree on all overlaps.

An upper right free side has four edges. Subtract $h$ from the height. On the two meridians $M(d)$ at $x=a$ and $V(d)$ at the axis end, use transverse arclength $d\in[0,U]$ starting at the outer wall. Write
$$
 \theta=\min(\pi,(d-H_0)_+/b),\quad
 z(d)=-b\cos\theta,\quad Y(d)=\min(d,H_0,U-d)+b\sin\theta .
$$
At horizontal axis angle $\alpha$ the offsets from the axis and the normal are
$$
   z(d)J_\alpha+Y(d)e_y,\qquad
   -\cos\theta\,J_\alpha+\sin\theta\, e_y,
   \qquad J_\alpha=(-\sin\alpha,\cos\alpha,0).
$$
Use $\alpha=0,F$ on $M,V$. The other edges are $O(m)$ and $I(n)$, the outer and inner parallels at height zero, $a\le m\le T$, $a\le n\le M_i$. On the turn the side metric is
$$
       dd^2+\rho(d)^2d\alpha^2,\qquad \rho(d)=B+b\cos\theta,
$$
and on the two straight portions it is a product.

For the target positions and normal lines $(X_j,N_j)$ of any two marked points, any unit vector $e$ and any initial path of length $l$ between them, put $\phi_j=\arcsin |e\cdot N_j|$. The assertion is
$$
 |e\cdot(X_2-X_1)|
    \le\int_0^l \cos\big(\max(0,\phi_1-s,\phi_2-l+s)\big)\,ds .       \tag{1}
$$
By Section 1 of the middle-cylinder construction it suffices to handle excursions in one side. We either give a target curve no longer than the excursion, with perpendicular normal line of angular speed strictly below one in arclength, or give the strict price
$$
  \sup_e\{e\cdot(X_2-X_1)+\lambda(\phi_1)+\lambda(\phi_2)\}<l,
                    \qquad \lambda(u)=u-\sin u ,                    \tag{2}
$$
on an excursion of length at least $\pi/2$. The proof there applies also to countably many excursions. The four sides are related by reflection.

## 2. Projections and a comparison with the moving turn

We can clamp the longitudinal coordinate of any side path between its endpoints and take the running maximum in the direction of travel. This preserves the transverse coordinate and costs no length. Indeed wherever the new longitudinal speed is nonzero, the longitudinal coordinate is unchanged. For a pair on $M$ or a pair on $V$ use the transverse projection. For two inner marks use their inner segment, since longitudinal projection to inner arclength shortens. For two outer marks it suffices to prove the lower bound $T-a$ from $O(a)$ to $O(T)$ by appending the two omitted outer pieces. If the maximum $q$ of $d$ on the turn is at most $H_0$ this follows by product projection. For $q\ge H_0$ the strict computation in Section 4 applies. For any outer to inner pair use Section 4 as well.

The whole $M$ to $I$ comparison works without a mesh. Write $x_0$ for inner arclength, so the longitudinal line element in pose $t$ is
$$
 dx_0+f(d)d\alpha_t(x_0),\quad
 f(d)=b(1+\cos\theta),\qquad
 \alpha_t(x_0)=\min(F,(x_0-P-t)_+/r).
$$
From $M$ to $I(n)$ we can take both $x_0$ and $d$ increasing in the weak sense. After the longitudinal replacement take the running maximum of $d$, which can only decrease $f$. In the target preserve $d$ and solve for $x_*$ starting at $a$ by equating
$$
             dx_*+f\,d\alpha_t(x_*)=dx_0+f\,d\alpha_0(x_0).
$$
Solve on successive pieces, extending the last straight if needed. Define
$$
 u=x_*-x_0,\quad B_*=\alpha_0(x_0)-\alpha_t(x_0)\ge0,\quad
 \sigma=\frac{\alpha_t(x_*)-\alpha_t(x_0)}{u}\ge0,
 \quad J_*=-\int(\alpha_0(x_0)-\alpha_t(x_*))\,df ,
$$
with $\sigma=0$ at $u=0$. Integration by parts gives
$$
 u=\frac{fB_*+J_*}{1+f\sigma},\qquad
 dJ_*=\frac{B_*-\sigma J_*}{1+f\sigma}(-df).
$$
Since $-df\ge0$, the scalar equation gives $J_*\ge0$ and $u\ge0$. Stop longitudinal travel at $n$ and complete the transverse change. This gives the desired curve with the actual target normals.

## 3. Short paths from a meridian

In rows 0–2 measure $m$ along the indicated rim from the first meridian and $d$ along that meridian from the indicated rim. Thus row 2 reverses the transverse coordinate. Use first straight lengths $s,s_t$ initially and in the target, turn radius $w$ at the rim, and initial last straight length $E_*$. In row 3 use $m,d$ as the two ordinary transverse coordinates.

| Row | Pair | $s$ | $s_t$ | $w$ | $E_*$ |
|---|---|---|---|---|---|
| 0 | $M,O$ | $P-a$ | $s+t$ | $R$ | $L$ |
| 1 | $V,O$ | $L$ | $s-t$ | $R$ | $P-a$ |
| 2 | $V,I$ | $L$ | $s-t$ | $r$ | $P-a$ |
| 3 | $M,V$ | | | | |

Set $Z(x,y)=\sqrt{x^2+y^2}$. For $m\le\min_t s_t$ in rows 0–2 use the product segment of length $Z(m,d)$ in both surfaces. For these additional rectangles the initial length is still at least $Z(m,d)$ and a target curve of that length exists.
$$
 \begin{array}{c|cc}
  &m\le &d\le\\ \hline
  0 & s+3.05 &2.15\\
  1,2 &s+2 &2.10
 \end{array}
$$
Indeed $d(m-s_t)_+/m\le H_0$ in these ranges. The unrolled segment thus reaches the vertical wall by the target turn and follows the true product there and beyond. The initial bound is immediate for row 2 by inner projection and for $m\le s$ by clamping.

In the remaining cases write $u=m-s>0$ and let $q$ be the maximum transverse coordinate during the partial turn of angle $u/R$. It suffices to consider $q>H_0$. The norm of the vector of longitudinal and absolute transverse integrals gives the lower bound
$$
 Z\big(s+u\rho(q)/R,\max(d,2q-d)\big).
$$
The squared longitudinal loss is at most $K_*(q-H_0)^2$ with $K_*=u(s+u)/(bR)$. For $d\le H_0$ it is strictly less than $4q(q-d)$ using $q\le U$ and $K_*<4.231$. For larger $d$ the same comparison applies from $q=H_0+z_0$ to $U$ with this table.

| Row | Range of $d$ | $z_0$ |
|---|---|---|
| 0 | $[1.65,1.95]$ | $.60$ |
| 0 | $[1.95,2.15]$ | $.75$ |
| 1 | $[1.65,1.95]$ | $.49$ |
| 1 | $[1.95,2.10]$ | $.60$ |

Use the maximal $u,d$ in each table entry. The difference at the left endpoint exceeds $.0202$, and at $U$ it exceeds 13. The quadratic is concave in row 0 and increasing in row 1.

For $H_0<q\le H_0+z_0$ set $p=R(s+u)/Z(s+u,d)$. The table gives $\rho(H_0+z_0)-p>.0087$ at the worst endpoints, maximal $u$ and minimal $d$. For turn entry coordinate $j$ the angular covector with coefficient $p$ gives a length lower bound
$$
       Z(s,d-j)+pu/R+\int_0^j\sqrt{1-p^2/\rho(v)^2}\,dv .
$$
Use either sign for the transverse part of the covector. Up to $j=H_0$ the minimum occurs at $j_0=du/(s+u)\le H_0$, with value $Z(s+u,d)$. For $H_0\le j\le d$ the derivative stays nonnegative because
$$
         \rho(j)/\sqrt{1+(d-j)^2/s^2}\ge p .
$$
The left side is log concave there since $d-H_0<s$ and $z_0<\pi b/2$. At $H_0$ the inequality follows from $j_0\le H_0$, and at $d$ from $d\le H_0+z_0$. For $j>d$ the derivative is positive. If $q>H_0$ the comparison is strict, either from the entry value or from extra transverse variation.

## 4. Verification on the remaining domains

Run [the certificate](../scripts/r940_certify_all_four_edges_on_the_sides_of_the_sphere_with_a_delayed_turn.js) without arguments. The bounds on continuous variables are as follows.

### Initial distances

In row 2 and for a remaining $m\le s$ use $Z(m,d)$. For an outer leg with $m>s$ set
$$
 \omega=\min(F,(m-s)/R),\quad f_*=(m-s-RF)_+,\quad e_*=0.
$$
The two straight legs have axial lengths $s,f_*$ and transverse endpoint coordinates $d,e_*$. For row 3 use instead $s=P-a$, $f_*=L$, $\omega=F$ and the two transverse labels $m,d$ in place of $d,e_*$. For the outer to outer full traversal take the same lengths with both transverse labels zero. For turn maximum $q$ two lower bounds are
$$
 \begin{split}
 &Z(s+f_*+\omega\rho(q),\max(|d-e_*|,2q-d-e_*)),\\
 &\tau\omega+{\cal L}(s,d)+{\cal L}(f_*,e_*)-2G(q),\\
 &G(v)=\int_v^{q_\tau}\sqrt{1-\tau^2/\rho(x)^2}\,dx,\qquad
 {\cal L}(s,d)=\min_{0\le v\le q}\{Z(s,v-d)+G(v)\},
 \end{split}                                                       \tag{3}
$$
where $q\le q_\tau$ and $0\le\tau\le\rho(q_\tau)$. For the second bound split the angular traversal at its maximum transverse coordinate and integrate the covector as in Section 3, allowing the turn entry and exit to vary separately.

Divide $[0,U]$ into 4096 equal intervals of step $\Delta$. For $q\in[i\Delta,j\Delta]$ use $j\Delta$ for the radius and the leg domains, $i\Delta$ for the transverse lower bound and subtracted primitive. The 526 dual choices use heights at every fourth grid node starting at $\lfloor H_0/\Delta\rfloor$ up to the second vertical part, with $\tau$ equal to their radius, and the last node with $\tau=r(1-k/24)$ for $0\le k\le24$. The program uses a subset at each $j$ with $q_\tau\ge j\Delta$. Each valid bound can stop a subdivision once it exceeds the local threshold. Even a low threshold only weakens the returned lower estimate. Unresolved intervals are bisected down to one step.

For $G$ use piecewise constant slopes in absolute value taken at right endpoints, monotone by a running maximum from the high end. These underestimate the absolute variation integrals on both sides of $q$. The polygonal primitive is convex. Each leg minimum on the grid can therefore be searched on the whole primitive domain by bisection and truncated at $j$ using its minimizing index. Subtract $\Delta$ for the possible off-grid improvement, since the sum has Lipschitz constant at most two. When a final axial length below $10^{-5}$ occurs with terminal coordinate zero we may use zero length in the dual test. Then the minimum occurs at transverse coordinate zero.

### Prices and interpolation

The function $\mathtt{one}$ uses the one-end maximization of Section 4 of the middle-cylinder construction. For a displacement $D_*$ and normal $N$ its inputs are $|D_*\times N|,|D_*\cdot N|$. For each split $\gamma$ in
$$
         \{.5,.2,.8,.1,.9,.35,.65,.05,.95\}
$$
sum the one-end values on $\gamma D_*$ at one end and $(1-\gamma)D_*$ at the other. Each sum bounds the left side of (2) from above. In rows 0–2 the first end is the rim and in row 3 it is $V$.

For rows 0–2, in coordinates with initial tangent along the first axis and rim origin at the cut, the rim point is
$$
 (m-w(\alpha-\sin\alpha)-f(1-\cos\alpha),\
                       w(1-\cos\alpha)+f\sin\alpha,\ 0),
 \qquad \alpha=\min(F,(m-s_t)_+/w),\quad f=(m-s_t-Fw)_+ .
$$
The meridian point is $(0,\pm(z(d)+b),Y(d))$, using the minus sign for row 2. Their normal lines have representatives $(-\sin\alpha,\cos\alpha,0)$ and $(0,\mp\cos\theta,\sin\theta)$. In row 3 the entire displacement is affine in $t$ with fixed end normals, so convexity of the exact price allows separate tests at both clocks. For the same reason with $\alpha=F$ only the two extrema of $f$ are needed. The range with $f=0$ uses a parameter $\xi\in[0,1]$ interpolating between the two clamped angular extrema at a given $m$.

Cut the grid at all changes of formula, as well as the rectangle thresholds of Section 3. On each retained cell the **same split** works at all vertices after paying interpolation errors. An upper bound $C$ on a length's second derivative costs $C\delta^2/8$ for lower interpolation on an interval of width $\delta$. This also holds for an infimum over a fixed set of paths with the same upper bound. For upper interpolation of a price use the negative of a lower second derivative bound in the same way, now stable under suprema. Tensor interpolation adds the separate losses.

* On meridian coordinates each initial straight leg contributes at most the reciprocal of its axial length to the second derivative. This applies to the actual shortest side length with the turn held fixed. For $Z(m,d)$ use $1/\min s_t$ in either variable.
* For a varying partial turn $u=m-s>0$, normalize angular progress on the turn to a nondecreasing coordinate $\eta$ of total change one. The length integrand is $\sqrt{(d')^2+(\rho u\eta'/R)^2}$. Its second derivative in $u$ is at most $(2/(3\sqrt3))\eta'/u$. The same estimate with total weight one applies to varying final axial length $u=m-s-RF>0$ by the straight leg norm. Use $.39/u$ with $u$ taken at the lower interval end. A second bound $\delta/2$ follows from unit Lipschitz dependence on the rim endpoint and applies also at zero. These interpolations use the actual initial length infimum underlying (3), with the numerical lower estimates used only at vertices.
* For the price, rotate a maximizing direction with its own end normal in each summand to freeze the penalty. An absolute second derivative bound for the variable scalar product, before split weights, is
$$
      |D_*''|+2|\alpha'||D_*'|+
                         (|\alpha''|+|\alpha'|^2)|D_*| ,
$$
where the angle here is that of the varying normal. The displacement norm is below 14. In rows 0–2 the rim length is at most $T-a$ and the meridian chord is at most $\sqrt{4b^2+(H_0+b)^2}$. In row 3 use horizontal length at most $S-a+2b$ and height difference at most $H_0+b$. A transverse variation thus costs at most $3/b+14/b^2$, and 19 includes the initial length loss above.
* Along $m$ in the angular branch, $\alpha$ is affine at fixed $\xi$ with slope between 0 and $1/w$. The position derivative is a convex combination of two unit tangents and the second derivative has norm at most $1/w$. On the $\alpha=F$ branches the affine derivative of $f$ is zero or one. Hence 3 for outer and 18 for inner suffice for the price, before adding the initial length cost. Along $\alpha$ at fixed $m$ the first two displacement derivative norms are at most $2w,w$. Thus 30 times the square of the angular span suffices in $\xi$, using the larger span at the two $m$ ends.

Every remaining row has length at least $\pi/2$ by the transverse or longitudinal lower bound. The mixed $O,I$ test uses the initial lower bound $Z(\ell(m)-n,U)$ where $\ell(m)$ is the initial inner longitudinal projection of the outer point, equal successively to $m,P+r(m-P)/R,m-2bF$. Use the midpoint on an $80$ by $48$ by $24$ grid in $m,n,t$. The lower bound changes by at most one per unit of either label and the price by at most two. In the clock each moving parallel has velocity equal to the horizontal initial unit tangent minus its current tangent, so relative speed is at most two. The sum of the angular speeds is at most $1/r+1/R$. The clock cost is therefore below $3.34$ per unit.

### Reproduction

The V8 result is

~~~text
{"tests":[[0,24018,12023,3111,17426,1700],[1,22448,11238,2341,15751,1700],[2,79132,39579,2734,49074,1700],[3,3822,1923,1515,2219,1825]],"extra":[188169,153227],"scans":2155516,"duals":526}
~~~

The SHA-256 of the line with one LF is `c46ed223e7229ba643aa0a9b2d64ad410000e25d189fa39af4e3eaeee914b6e7`. Rows give type, visits, retained cells, pairs at which the lower length was computed, clock evaluations in the interpolation, and minimum retained gap times $10^6$ rounded down. The two extra gaps use the same scaling for the full outer bound above $T-a$ with $q\ge H_0$ and for the mixed test. The last counts are transverse intervals visited and dual choices prepared.

Use the binary64 estimates of Section 5 of the middle-cylinder construction. The same checked square root residual, polynomial degrees 36 and 37 through angle $5.17$, one-end formula and series, with geometric divisors at least one, allow $.0001$ on price arithmetic. In particular the radicand error in the one-end formula with the rounded components fixed is below $10^{-12}$. The guarded branch cannot discard an admissible maximum, and even near a double root the square root and the resulting angle each cost less than $3\cdot10^{-6}$ at a true candidate. The coordinate knots computed from the displayed constants have errors below $10^{-12}$. Seams are continuous, and repeated knots discarded in the program correspond to identical exact values.

For (3), squared slope uncertainty below $10^{-9}$ gives uncertainty below $3.3\cdot10^{-5}$ before and after the monotone maximum. The four primitive terms together cost less than $.00086$. For convex minimization with these frozen slopes, sum error is below $10^{-11}$. Each searched norm has axial length at least $10^{-5}$, so its error is below $2.2\cdot10^{-9}$ by the checked residual. With the immediate neighbor checks, an improvement is at most $5\cdot10^{-9}$ per grid step by convexity, even for truncation at a smaller index. Both legs together thus cost below $.000042$. These estimates allow $.0012$ in all on the lower bounds. The threshold $.0017$ retains strict room.

## 5. Actual smooth carriers and equality paths

Use Section 7 of the changing-turn construction for smoothing. The axial curvature is the translate of a single smoothed bend with unchanged turn $F$, constant lengths of the two entire parallels, and rigid central and terminal germs. The initial bounds on absolute principal curvatures are at most $1/b<.996$. One can retain strict reach above one by local graph convolution, the local curvature bound and compact separation off short chords as there. Smooth the cross section with both mirrors and keep the vertical parts through $|y|=H-.000005$. Smooth the terminal joins in their rigid frame, preserving the product near the low band. Use the same terminal cut in that frame including the smoothed join, and use true arclengths on the two low parallels up to the cut. These lengths $M$ are fixed through the clocks and tend to $T,M_i$. The middle and terminal regions have exact larger rigid collars. Each free disk area, total volume and integrated mean curvature are constant before the following substitutions, by the symmetry and parallel formulas there.

On each wall measure $x$ by its own parallel arclength from the middle. Prepare the planar trace to have strictly positive curvature $p$ between $.248$ and $M-.248$ with a small constant $\delta>0$ on the two end intervals of length $.010$. Here curvature uses the turning convention of that parallel going from the center to the end. The change from zero to $\delta$ lies in the end distances $.245$ to $.248$. Keep the end poses by three independent curvature corrections in the moving turn. Indeed, use three narrow normalized bumps near angular fractions $.15,.50,.85$ of the turn. The derivative of the final frame angle is one per bump. The position derivatives are the quarter turns of the differences from the three mean bump positions to the final point, by differentiating the tangent integral. Those three mean positions are noncollinear uniformly over the clocks at sufficiently small widths. The implicit function theorem gives arbitrarily small smooth corrections, with positive curvature retained. This also allows an extra independent small curvature control on each of the four walls in its common lead, after fixing $\delta$. Choose the perturbations inside intervals of strict positive curvature. The beginning and end germs in their own frames are then fixed for all clocks.

Apply Section 2 of the [balanced negative-curvature construction](R940-more-than-22-units-of-one-negative-metric-including-the-moving-change-of-seam.md) separately to these four positive arcs. For fixed prepared curves a sufficiently small $\mu>0$ gives a smooth solution through $|v|\le2$ for the common metric
$$
                  dv^2+\cosh^2(\mu v)\,dx^2 .
$$
Here $v$ is the original signed height coordinate. The solution is arbitrarily close in two derivatives to the prepared vertical product. On distances $.249$ to $.257$ from either end it is fixed in the local frame by finite propagation in the constant collars. Interpolate there between the vertical product at the end side and the solution on the long arc. This is the same interpolation in the same local frame for all clocks, so the resulting metric is common. The preparation and insertion may be tapered back to the carrier in the height variable above the region used below and before $H-.000005$, with all changes small in two derivatives.

In addition to the entire low band keep common material neighborhoods through the following heights for $.26\le x\le M-.26$ and on the approach through the rigid collars.
$$
 |v|\le h+H_0\max\left(0,\frac{3.60-x}{3.36},
                                    \frac{x-(M-L)}{L}\right).       \tag{4}
$$
At either end distance $.244$ this is below $H-.0019$, and one may use fixed open buffers and smooth cutoffs outside (4). At distances through $.245$ the original rigid neighborhoods apply. On $.26\le x\le M-.26$ the inserted metric has curvature $-\mu^2$ and area density at least one. Integrating the central slope up to $\min(3.60,M-L)$ and the terminal slope from $M-L$ gives the limiting lower bound on negative area
$$
 4\sum_{M\in\{T,M_i\}}\left[
 h(M-.52)+\frac{H_0((3.60-.26)^2-(3.60-\min(3.60,M-L))^2)}{2(3.36)}
                   +\frac{H_0(L-.26)^2}{2L}\right]>43.9354.
$$
Thus the claimed area with a strict margin is available.

For the three integral corrections on each free disk use an outer plane patch at distance $.80$ from the end and $|v|=1.56$, and the opposite tilted profile offsets at the middle of the moving bend. These are clear of the retained regions. The first patch lies on the original terminal straight in every pose. At the two bend sites the transverse curvatures agree and are nonzero and the longitudinal curvatures have opposite signs. The three variation columns with entries proportional to $(1,2H_{\rm mean},K)$ therefore have uniform rank. As in Section 6 of the middle-cylinder construction one can restore each area and the allocated changes of volume and integrated mean curvature by small corrections and register the area form on each connected remaining disk relative to the common collars. All geometric inequalities remain strict. This registration fixes the tested labels.

Finally we justify (1) **without additive loss**. For curve comparisons equality forces straight target travel and no unused length. Indeed on any interval with a positive prescribed angle loss the strict angular speed bound gives strict improvement on the inside from the active endpoint. With no such interval the entire projected length must be realized. Strict prices in (2) also preclude equality. Use the same concatenation as in Section 1.

On a meridian or on a single rim all equality paths in the preceding projections are in the marked set. For the outer projection this follows also by appending the two outer segments, since equality on the full crossing forces zero transverse variation. In Sections 2 and 3 a straight comparison from a meridian to a rim, except for travel on a single meridian, must stay in a vertical product over a straight target interval. A straight cylinder with rounded cross section permits straight longitudinal lines at fixed profile coordinate but a change from a curved part to the rim cannot be straight. The vertical walls over a circular bend admit only vertical lines. The round part over the bend contains no line segment by the torus quartic, whose leading term on a line of nonzero velocity is positive.

In the inner comparison of Section 2 this confines the starting mark to the inner vertical part and requires $n\le P+t$. The target length is then the product distance in inner arclength and height. Equality forces the original path to realize the same product distance by inner projection. It is the straight segment in those coordinates. For Section 3 the product lower bound has the same equality consequence, using the strict comparison for $q>H_0$ on the outer partial turn. All such segments run from the central or terminal cut down to a rim mark within a straight target distance of at most $3.36$ or $L$ respectively. Thus (4) and the rigid collars cover their entire initial paths, including the cases when the relevant initial interval already contains part of a bend.

Every possible ideal equality path is therefore contained in an open common region with fixed buffers. If violations occurred for arbitrarily small smoothings and insertions tending to the ideal first jets, a subsequence of clocks, directions, labels and initial paths at bounded speed would give an equality path by lower semicontinuity and (1). Lengths are bounded because (1) charges at most two bounded end losses. The paths would eventually lie inside the retained common region, where length preservation and the true normal speed bound imply (1) directly. This argument is made before the last relative area registration, which does not affect the path tests. It proves the simultaneous assertion for sufficiently small fixed choices. The four free interiors still require the full common-metric construction and refinement.
