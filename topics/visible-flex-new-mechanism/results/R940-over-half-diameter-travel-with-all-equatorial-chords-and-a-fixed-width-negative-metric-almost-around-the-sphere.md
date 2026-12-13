# A changing total turn with more than half a diameter of marked travel

**Proved.** There are smooth closed moving spheres with two independent arm angles, constant area form, enclosed volume and integrated mean curvature, and
$$
  D_0<9.96,\qquad \inf\operatorname{reach}>1,\qquad
  \delta_{\rm mat}>5.16,\qquad\delta_{\rm E}>3.26.
$$
The two displacements occur at the same last pose. They exceed $.518D_0$ and $.327D_0$, respectively. There is a common metric on the entire equatorial band of width $.10$. For any $\epsilon>0$ one can arrange
$$
            |X_t(i)-X_t(j)|\le(1+\epsilon)d_{G_0}(i,j)               \tag{1}
$$
for **every pair on this band**, through the full angle square, using the initial distance on the complete closed body. This includes labels crossing a terminal seam. There is zero loss in the limiting chord calculation. A comparison cut through the middle of the body uses a free map of the unmarked meridian. The corresponding high points are left out of the hard data.

Furthermore, outside an arbitrarily short interval of equatorial arclength the fixed-width band may have a single strictly negative ruled metric. On those longitudes one can independently prescribe at any finite number of points the longitudinal signed curvature over any compact subinterval of its full strict local range, still with (1) and the geometric bounds above. This uses the [fixed-width ruled control](R940-full-signed-longitudinal-curvature-control-on-unshrinking-ruled-walls-of-the-rounded-sphere.md) with just one short closing segment for the entire loop.

The two complementary disks of this sphere still lack the common metric. In particular the stronger amplitude threshold is obtained here for the geometry and the hard band. The full-surface isometry and refinement conditions remain open.

## 1. A variable total angle and its material labels

Use the planar axis tube of the [inward long-bar arm](R940-all-hard-labels-of-the-long-bar-U-with-inward-turn-1-95-pass-the-initial-closed-distance-test.md), with
$$
  B=2.045,\quad b=1.02,\quad F=2.02,\quad G=.77,\quad
  L=2.84,\quad P=1.46,\quad H=1.84,\quad h=.05 .
$$
Set $D=BF$, $S=P+D+L=8.4309$. From the origin the right axis follows the first coordinate for length $P$, turns through $t$ at radius $D/t$ for the fixed length $D$, and proceeds straight for length $L$. Use $G\le t\le F$. Reflect the left arm in the vertical axis in this plane, allowing a separate $t$. The initial pair of angles is $(F,F)$, the last $(G,G)$. Thicken the planar curve by the perpendicular segment of half length $H$ and then the ball of radius $b$. The third coordinate is height. The horizontal axis endpoint is
$$
        E(t)=(P+D\sin t/t+L\cos t,\ D(1-\cos t)/t+L\sin t).
$$
The first coordinate increases from $2.06885\ldots$ to $7.23349\ldots$ as $t$ decreases. The ideal initial axis lies in the hull of two disks of radius $B$ centered at $(\pm P,B)$ and its two endpoints. Its diameter is at most
$$
 \max\{2(P+B),\,2E_1(F),\,B+|E(F)-(-P,B)|\}=7.01 .
$$
Therefore the ideal initial diameter is at most $\sqrt{7.01^2+4H^2}+2b<9.95723$. The same normal argument as in the linked construction applies through planar radius $2.027$. On either half the angle span is below $\pi$ and the curvature radius at least $B$. The signed parallels move to the right on the right arm up through angle $\pi/2$, then the first coordinate of the axis is at least $E_1(F)>2.06885$. Thus the opposite halves, including the terminal cones, stay separate except at their common central section. The meridian normal margins apply through spatial radius $1.004$, since $b+1.004<2.027$ and $b>1.004$.

The band $|y|\le h$ in height $y$ is a product with the planar perimeter. Use arclength $m$ on the right arm from the outer middle mark, going toward the end, around the cap and back to the inner middle mark. Its range is
$$
     0\le m\le 2S+Q,\qquad Q=\pi b .
$$
Indeed the outer and inner parallel lengths are $S+bt$ and $S-bt$. The total angle changes, so the individual lengths change by opposite amounts. Denote the plane point by $X(m,t)$. For $S+bt\le m\le S+bt+Q$,
$$
       X(m,t)=E(t)+b(\sin\alpha,-\cos\alpha),\qquad \alpha=(m-S)/b. \tag{2}
$$
On the remaining two parts put $e=1$ on the outward journey and $e=-1$ on the return, and $l=m$ or $2S+Q-m$ respectively. Put $R_t=D/t+eb$, $\gamma=\min(t,(l-P)_+/R_t)$, $f=(l-P-R_t t)_+$. Then
$$
 X(m,t)=\big(\min(P,l)+R_t\sin\gamma+f\cos t,\
                    D/t-R_t\cos\gamma+f\sin t\big).                 \tag{3}
$$
In (2) the angle is a fixed **world** angle of the radial normal. The labels with $\alpha\in[F,G+\pi]$ remain on the cap and undergo pure translation. The two reflected marks $\alpha=\pi$ at height zero increase their separation by more than $10.3292$. This gives the material bound including all improper registrations. The last diameter is at least $2(E_1(G)+b)>16.5069$ by the outermost points of the terminal caps. Comparing diameters gives the unmarked bound.

## 2. The comparison cut and reduction to one upper arm

Use the initial body. Put
$$
 R=B+b,\quad r=B-b,\quad M_o=S+bF,\quad M_i=S-bF,\quad
 W=2H+Q,\quad A=W/2,\quad U=W-2h.
$$
The upper side of one arm, from height $h$ on the outside to height $h$ on the inside, has transverse arclength $v\in[h,W-h]$ measured from the outer plane point. It consists of a product straight of length $P$, a turn of angle $F$ with metric
$$
            dv^2+\rho(v)^2 d\theta^2,\qquad
  \rho(v)=B+b\cos\left(\min(\pi,\max(0,(v-H)/b))\right),
$$
and a product straight of length $L$. Call the middle and far transverse cuts $M$ and $V$. A half cylinder and a half of the upper hemisphere close the side at $V$, with angular coordinate through $\pi$. More precisely these are the parts of the vertical cylinder and round top over the forward half of the terminal perimeter.

Within the equatorial band lengths already pay the target chords by the product metric. Each excursion above it has both endpoints at height $h$. Use the reflection for excursions below. On $M$ in the upper free disk assign the **comparison point**
$$
                      (0,z(v)),\qquad
        z(v)=\min(-b+v-h,\ b+W-h-v,\ 2.7) .                        \tag{4}
$$
The common height $h$ is suppressed in these target coordinates. This assignment is 1-Lipschitz, has the correct two ends, and is shared by the two arms at all times. It need not coincide with the actual position of a high label. We will prove that within one upper arm every path joining points on $M$ or the height-$h$ perimeter pays the chord of the assigned targets. Hence arbitrary excursions through the other arm are allowed by cutting at $M$. The reductions work also for infinitely many visits. For example, the starting and ending portions can be cut at the first and last visits to $M$. Between such visits the transverse coordinate distance along $M$ is controlled by summing over the complementary excursions and the portion of the path on $M$. Equivalently apply the triangle inequality to finite collections of excursions and use rectifiability for the tail. For the band reduction use the same argument with the prescribed perimeter and height coordinates on the band.

The four kinds of test labels are listed below. The letter also denotes the initial point.
$$
 \begin{array}{c|c|c}
       &\text{range}&\text{target}\\ \hline
 M(v)&h\le v\le W-h &(0,z(v))\\
 O(m)&0\le m\le M_o &X(m,t)\\
 I(n)&0\le n\le M_i &X(2S+Q-n,t)\\
 C(u)&0\le u\le Q &X(M_o+u,t).
 \end{array}
$$
Call $M,O,I$ side labels. Each has side coordinates $(f,v)$ where $f$ measures arclength on the initial **inner** parallel at its station. They are
$$
        (0,v),\quad (f_o(m),h),\quad(n,W-h),\qquad
 f_o(m)=m-2b\min(F,(m-P)_+/R).
$$
On the initial side the product of these two coordinates is distance nonincreasing. In the turn its horizontal coefficient is $r\le\rho(v)$.

## 3. The hemisphere and the cost of changing sides at the end

The two edges of the terminal cap at $V$ are $V_o(j)$ and $V_i(j)$ with $0\le j\le U/2$, at transverse coordinates $h+j$ and $W-h-j$. The angular separation of these edges is $\pi$. The following two bounds hold in the upper cap.
$$
 \begin{aligned}
 d(V_o(j),V_i(k))&\ge\min(Q,U-j-k),\\
 d(C(u),V_o(j))&\ge\max(u,j),\qquad
 d(C(u),V_i(j))\ge\max(Q-u,j).                                      \tag{5}
 \end{aligned}
$$
For the first, on the cylinder use the unrolled angular length. On the round top the radial distance to the equator is measured along a meridian. Excursions from the top into the cylinder can always be projected to its boundary with the hemisphere. Thus if both endpoints are on the top the full spherical distance through the pole gives $U-j-k$. If they are both on the cylinder and a path visits the top, the part on the top between equator points pays their shorter circular distance by the spherical metric. Summing all angular costs pays $Q$. A path wholly on the cylinder also pays $Q$.

For the mixed case use dimensionless lengths divided by $b$. Let $d$ be the height deficit of the cylindrical point below the equator of the hemisphere, and $a$ the latitude of the top point. If the path first reaches the equator after an angular advance $s\in[0,\pi]$ from the cylinder endpoint, it costs at least
$$
 \sqrt{d^2+s^2}+\pi-\arccos(\cos a\cos s)
          \ \ge\ \pi+\min(0,d-a).
$$
Indeed $\arccos(\cos a\cos s)\le\sqrt{a^2+s^2}$ by the straight line in latitude and longitude coordinates. This proves the first estimate. For the second line, the radial cost $j$ follows from unit meridian speed. The angular cost with both points on the cylinder follows as before. For a top point the cylinder starting height deficit is $(H-h)/b>\pi/2\ge a$. To bound the angular cost extend the desired longitude difference $u/b$ to $\pi$. Attach at the height-$h$ start an extra cylindrical arc of length $\pi-u/b$ on the complete cylinder. The mixed opposite-meridian calculation gives at least $\pi$ for the extended path. Subtract the extra length. This argument on the complete cap also gives the desired lower bound on its forward half. The inner version follows by reversing longitude.

An excursion from $V$ onto the side between two cap contacts can always be replaced by travel on the meridian $V$ at cost no larger, because $v$ is a unit transverse coordinate on the side. Thus for a path between cap labels the whole intervening cost is bounded below by the cap estimate on two cylindrical points, which gives $|u-u'|$. This pays their target chord by perimeter arclength. For a path between a side label and a cap label we need only one final cap leg. For a path between side labels we can replace all travel between the first and last cap contacts by a cap path. Contacts on the same edge pay their $v$ difference and can be treated wholly on the side. On opposite edges, the second option $U-j-k$ of (5) likewise pays the meridian route on the side.

It remains to handle the first option $Q$ of (5) between side labels. Write
$$
      L_o(f,v)=\sqrt{(M_i-f)^2+(v-A)_+^2},\qquad
      L_i(f,v)=\sqrt{(M_i-f)^2+(A-v)_+^2}.
$$
They bound below the costs to the respective half meridians by the product comparison. The compact grid check 1 below gives
$$
                 L_o(X)+Q+L_i(Y)\ \ge\ |\widehat X-\widehat Y|
$$
for every **ordered** pair of side labels and every clock, using hats for targets. This pays all transfers through the end.

## 4. Paths staying on the side

Between two $I$ labels, the inner distance already suffices. Between two $M$ marks use $v$. From $M(v)$ to $I(n)$ use the product of $n$ and $d=W-h-v$. Relative to $(0,b)$ the plane displacement of $I(n)$ has length at most $n$ and nonnegative second coordinate. For $z(v)\ge b$, changing the starting point therefore adds at most $(z(v)-b)^2\le d^2$ to its squared length. Otherwise let $\sigma=b-z(v)$, so $d=U-2b+\sigma$. The increase is at most $2n\sigma+\sigma^2\le d^2$, since $n\le M_i$ and $\sigma\le2b$. Between $O(m)$ and $I(n)$ use grid check 3 for
$$
                    \sqrt{(f_o(m)-n)^2+U^2}.
$$

For two $O$ labels let $a$ be their arclength difference, $\varphi$ the angle between their initial stations, and $q$ the maximum transverse coordinate visited. Put $\sigma=R-\rho(q)$. The length is at least the norm of
$$
                        (a-\sigma\varphi,\ 2(q-h)).
$$
Indeed the first term uses the minimum horizontal coefficient on the traversed turn and the two straight contributions. If $q\le H$ the first term is $a$. Otherwise the squared norm minus $a^2$ is bounded below by
$$
                    4(q-h)^2+F\sigma(F\sigma-2M_o)
$$
since $\varphi\le F$, $a\le M_o$ and $F\sigma\le M_o$. This is positive by check 7. Thus all $O$-to-$O$ comparisons hold just by the target perimeter lengths.

### From $M$ to the outer wall

For each fixed $m\in[0,M_o]$ and $z\in[-b,2.7]$ the maximum of $|X(m,t)-(0,z)|$ occurs at $t=G$. First consider labels preceding the moving cap. Relative to $(0,-b)$ the displacement $C$ is the integral of unit tangents over $[0,m]$ on the outer parallel. Its squared length is nonincreasing in $t$. Indeed the tangent angle is zero on the first straight, $t(x-P)/(D+bt)$ in the bend, and $t$ thereafter. Its derivative in $t$ is nondecreasing in arclength, with a possible upward jump to one. Hence every tangent-angle difference increases weakly while remaining below $\pi$. Also $C_1$ is positive and nonincreasing, by the individual angles and positivity of the first coordinate of the outer parallel.

Write $\sigma=z+b\in[0,3.72]$. If $C_2'\ge0$ the squared distance $|C|^2+\sigma^2-2\sigma C_2$ is nonincreasing. For a label ending during the bend,
$$
        C_2'=\frac{D}{t^2}(\gamma\sin\gamma-1+\cos\gamma)\ge0
$$
since the bracket increases up to $\pi/2$ and decreases to a positive value at $F$. On the last straight the expression has $\gamma=t$ and one adds $f\cos t$ with $0\le f\le L$. This stays nonnegative through $t=1.8$, using the lower bound at $1.8$ on $[\pi/2,1.8]$. For $t\ge1.8$ we have $C_2\ge R(1-\cos1.8)>3.72$, so $C_2'<0$ also gives the desired sign. Finally, if the moving seam has passed the label, (2) has fixed $\alpha\in[G,F]$. Grid check 0 gives
$$
            (E(t)+b(\sin\alpha,-\cos\alpha)-(0,z))\cdot E'(t)<0.        \tag{6}
$$
The formulas agree at the seams, proving the comparison.

We will also need the stronger bound at the outer end of the initial arm, with target cost
$$
               B(v)=|E(G)-(0,z(v))|+b .
$$
Every target $C(u)$ is within this distance of the comparison point on $M$. Indeed grid check 0 also gives (6) with radial term zero. The labels that now lie on the cap are covered. The others have moved onto the last inner straight and are of the form
$$
          E(t)-b(\sin t,-\cos t)-\lambda(\cos t,\sin t),
                   \qquad 0\le\lambda\le b(F-t)<L .
$$
The tangent projection of $E(t)-(0,z)$ is at least
$$
      P\cos F+D\sin F/F+L-2.7>1.34>b(F-G)/2 .
$$
Hence the backwards displacement can only decrease the squared distance compared to the preceding point with $\lambda=0$.

For completeness, here is the full lower estimate used to check both costs. If $m\le P$, the product bound and $|z(v)+b|\le v-h$ suffice. Otherwise start at $O(m)$. Clamp longitudinally between the endpoints. The remaining initial motion runs through a possible straight length $f=(m-P-RF)_+$, a turn $\varphi=\min(F,(m-P)/R)$ and the first straight $P$. Take the turn portion between last entry and first exit toward the middle, choosing the exit first. Earlier and later excursions can be projected onto the respective straight legs by clamping. Let $q$ be the greatest transverse coordinate on that turn portion. If $q\le H$, the projected length is at least $\sqrt{m^2+(v-h)^2}$. This pays the target by the nonnegative second component of $C$ and $0\le z(v)+b\le v-h$. For the stronger end estimate $B(v)<9.55<M_o$ suffices.

For $q\ge H$ use the two straight-leg estimates of the [long-bar computation](R940-all-hard-labels-of-the-long-bar-U-with-inward-turn-1-95-pass-the-initial-closed-distance-test.md). For $0\le p\le\rho(q)$ put
$$
     G_q(w)=\int_w^q\sqrt{1-p^2/\rho(s)^2}\,ds .
$$
The metric along the turn gives the length lower bound $p|d\theta|+|dG_q|$. Split at a visit to $q$ and add the straight legs to get
$$
 \varphi p+
 \min_{h\le w\le q}\{\sqrt{f^2+(w-h)^2}+G_q(w)\}
 +\min_{h\le w\le q}\{\sqrt{P^2+(w-v)^2}+G_q(w)\}.                    \tag{7}
$$
For a path starting in the turn the first minimum is replaced by $G_q(h)$. Two cheaper bounds use $a=f+\varphi\rho(q)$, $j=q-h$, $j'=(q-v)_+$, $d=v-h$. They are
$$
         \sqrt{(a+P)^2+\max(d,2j-d)^2},\qquad
        \min_{0\le s\le a}\{\sqrt{s^2+j^2}+\sqrt{(a+P-s)^2+j'^2}\}.
$$
Project the turn at radius $\rho(q)$ for the first, and split at a visit to $q$ for the second. Both are monotone in the longitudinal cost. In the second use the endpoint $s=a$ when $jP\ge aj'$.

The script verifies these inequalities on the entire parameter sets against the target at $t=G$, also separately at $m=M_o$ against $B(v)$. It uses 4096 equal intervals in $v,q$ on $[h,W-h]$ and in $m$ on each of $[P,P+RF]$ and $[P+RF,M_o]$. The stronger check uses no $m$ variable. The program bisects the active dimensions together. The target uses the midpoint plus the sum of half widths in $m,v$ by unit speeds and (4). Use the lower ends for $f,\varphi,j,d$, upper $q$ in $\rho(q)$, and upper $v$ in the subtractions for $j',2j-d$. For (7) try 32 fractions of $\rho(q_{\max})$. The primitive uses the right Riemann sum up to $q_{\max}$ at step $\Delta=U/4096$, subtracting its value at $q_{\min}$. This gives a piecewise linear 1-Lipschitz minorant up to $q$, nonpositive beyond $q_{\min}$. The leg minima use the distance to the entire endpoint interval and subtract $\Delta$ on rounding the intermediate argument to a grid value. Convexity of the grid costs follows from increasing differences of the primitive. Every retained box exceeds target by more than $.002$ before arithmetic allowances.

## 5. One endpoint on the terminal cap

Use the radial bound in (5) for the last leg from $V_o(j)$ or $V_i(j)$, and also its angular bound, denoted by $\delta=u$ or $Q-u$. For a side label $(f,v)$ let $w=v-h$ for the outer approach and $w=W-h-v$ for the inner. The projected distance followed by the last leg gives
$$
  \sqrt{(M_i-f)^2+(w-j)^2}+\max(j,\delta)
              \ \ge\ \sqrt{(M_i-f)^2+(w-\delta)_+^2}+\delta .
$$
For $j\le\delta$ use transverse projection, and for $j\ge\delta$ use the unit Lipschitz bound of the first term in $j$. This pays $O$ via $V_i$, $I$ via $V_o$, and $M$ via $V_i$ by grid checks 4, 5 and 6 respectively. For $I$ via $V_i$ it gives $M_i-n+Q-u$, the perimeter path length. For $M$ via $V_o$, the radial cost $j$ permits continuation from $V_o(j)$ to $O(M_o)$ on the side for the same amount. Apply the stronger estimate $B(v)$ of Section 4.

For $O(m)$ via $V_o$, first take $m\le3.2$. Continue to $O(M_o)$ as for $M$. By the outer-to-outer comparison we have at least $M_o-m$ available. Check 2 verifies that this is enough for all $C(u)$ at $m=3.2$, hence also earlier by unit speed.

Finally let $m\ge3.2$. The side path alone to **any** $V_o(j)$ costs at least $M_o-m$. This follows from clamping if the initial point lies on the final straight. Otherwise there remains a turn of angle $\gamma\le(P+RF-3.2)/R$ followed by the straight length $L$. On the portion up to first arrival at the last straight, use the maximum transverse coordinate $q$ and pay
$$
                       \sqrt{\rho(q)^2\gamma^2+(q-h)^2}\ge R\gamma .
$$
For $q\le H$ this is immediate. For $H\le q\le H+Q$ use check 7, and beyond $H+Q$ the radius is constant. Thus the side pays $M_o-m$, followed by at least $u$ from the cap. This proves the comparison for every possible placement of the two endpoints, completing the limiting proof of (1).

## 6. Finite verification and error bounds

Run the [single JavaScript program](../scripts/r940_check_all_equatorial_chords_on_the_variable_angle_arm_with_a_virtual_middle_cut.js) without arguments. Its V8 output was

```
{"grid1e5":[434904,59083,10987,30420,74799,64931,30334,26603],"n":4096,"boxes":41275,"leaves":35769,"packets":1226,"minimum1e6":2003}
```

The SHA-256 including LF is `3a96eced8d288f8638a36a70fd77249e27cf2f890ccfd781157740b356905646`.

The compact checks 0 through 6 use 128 intervals in each variable on the full indicated ranges, including endpoints. In check 0 the shift $z$ takes the two values $-b,2.7$ since the scalar product is affine in $z$. Check 7 uses 2048 intervals for $\theta\in[0,\pi]$. In its two expressions $j=H-h+b\theta$, $\sigma=b(1-\cos\theta)$, $\gamma=(P+RF-3.2)/R$. All gaps below are given before rounding allowances.

| Check | Quantity tested against the target chord, or sign expression | Lower gap | Rounding loss below |
|---|---|---:|---:|
| 0 | Negative scalar product in (6), both radial cases | 4.34 | .42 |
| 1 | $L_o(X)+Q+L_i(Y)$ | .590 | .213 |
| 2 | $M_o-3.2$ from $O(3.2)$ to each $C(u)$ | .109 | .074 |
| 3 | Product bound from $O$ to $I$ | .304 | .181 |
| 4 | $O$ via $V_i$ to $C(u)$ | .747 | .156 |
| 5 | $I$ via $V_o$ to $C(u)$ | .649 | .156 |
| 6 | $M$ via $V_i$ to $C(u)$ | .303 | .156 |
| 7 | $4j^2+F\sigma(F\sigma-2M_o)$ and $j^2-\gamma^2\sigma(2R-\sigma)$ | .266 | .07 |

Here are details of the rounding. Every target point has speed at most $D/2+L<4.906$ in $t$. For (3) integrate the angle derivative of the parallel at fixed arclength. Over its whole turn the integral is
$$
  \int_0^{D+ebt}\frac{D x}{(D+ebt)^2}\,dx=D/2 ,
$$
and the straight tail costs at most $L$. Formula (2) gives the same bound directly. Across seams the formulas are continuous. In the target label each speed is at most one, including (4). All the distance lower bounds have the same unit Lipschitz bound per label, by the product projections and the derivative between zero and one of $\sqrt{a^2+(w-\delta)_+^2}+\delta$ in $\delta$. Thus in each of checks 1–6 the loss is bounded by the sum of the two label ranges and $4.906(F-G)$ divided by 128. In check 2 the starting label range is zero. For (6) use $|E|\le S$, $|E'|\le4.906$, $|E''|\le D/3+L<4.218$, by integrating along the axis. The Lipschitz bounds per angular variable are below $76$ and $5.01$ respectively. For check 7 the derivatives are bounded in absolute value by $8bj+2FbM_o<85$ and $2bj+2R b\gamma^2<25$, respectively.

For binary64 the trigonometric polynomials through degrees 36 and 37 on $[0,5.17]$ have error below $10^{-16}$ from truncation and absolute term sum below 176. Fewer than 140 successive rounded operations on that series give error below $4\cdot10^{-12}$ for exact input. Including input operations on the compact grids, the trigonometric values cost below $10^{-10}$, using $t\ge .77$ and $D/t-b\ge1.025$. The clipped position and derivative formulas cost below $10^{-7}$ in their components. The branches match at the clipping seams, so a possible branch ambiguity in the last bits does not affect this allowance. The square roots satisfy the checked squared residual bound $2.1\cdot10^{-14}(1+x)$ including rounding for radicand $x$. Root error below $3\cdot10^{-7}$ suffices even at zero. These bounds allow $10^{-4}$ on each compact sign or gap, well within the margins.

In the auxiliary bound using $jP\ge a j'$, allow uncertainty $10^{-8}$ in that comparison. When $j>0$ it is at least $\Delta$ on the grid, and the unconstrained minimizer is $(a+P)j/(j+j')$. Thus an erroneous endpoint choice costs below $2\cdot10^{-8}/\Delta$. At $j=0$ one also has $j'=0$. For (7) the radii use arguments through $\pi$, divisors at least $1.025$. Even $10^{-9}$ in the squared slope permits slope error below $3.3\cdot10^{-5}$ at contacts. The reverse running maximum preserves this bound because the true slopes are monotone. Freeze the resulting slopes to define a convex surrogate. Summing 4096 positive terms of total size below 7 costs under $10^{-11}$ for the surrogate. A leg norm is zero exactly or has some component at least $L/4096>.00069$. The root residual and input errors allow $4\cdot10^{-10}$ for the grid cost. The neighbor checks of the minimizing index give a true neighbor improvement under $3\cdot10^{-9}$ for the surrogate, hence a missed minimum under $4096\cdot3\cdot10^{-9}$ by convexity. Including the four primitive values with slope error and the two searches gives total uncertainty less than $.0012$, against the $.002$ threshold.

## 7. Smooth carriers and one ruled band almost around the whole body

Smooth the axial curvature in station by a short even probability kernel, retaining each arm length and turn and leaving the middle and terminal straight germs intact. Smooth the symmetric section curvature as in the [rounded section construction](R940-a-rounded-elliptical-U-with-no-active-straight-tail-and-actual-framed-geodesics-at-every-station.md), preserving the mirrors and vertical portions through height $.10$ or more. The profile here is the parallel of a segment with radius $b$. Equivalently the vertical parts can be rounded near their high ends by the same curvature averaging, with normal margin from the monotone tangent angle and curvature bound. All strict axis and section margins persist. Near the terminal joins of the straight side to the revolved half cap the local surfaces are identical up to rigid placement through all clocks. Smooth these joins in their rigid frames by local graph convolution and cutoffs, retaining vertical translation invariance near the equator. This last property is obtained by smoothing the planar curve only there and using the product in height, with overlap inside a longer vertical neighborhood. The planar and spatial smoothings can be joined in the vertical overlap with first jets arbitrarily close and strict curvature margin by convex interpolation of the two second forms up to small errors. Use identical choices for the reflected halves. The old curvature bounds on each piece are at most $\max(1/b,1/r)<.981$ in magnitude. The chart sizes, convolutions and cutoffs can thus be chosen to keep all absolute principal curvatures below $.99$. The local chord and normal argument in the rounded section construction then gives the strict full reach bound, including the smoothing regions.

The equatorial perimeter is constant through the clocks. The signed parallel length changes cancel and the common terminal changes add the same amount in every pose. Use true perimeter arclength for the low product strip, starting at the same middle longitude. The terminal half-turns now have some labels passing across a smoothed seam. The whole product metric stays exact. On the smoothed closed surface the total area, enclosed volume and total mean curvature are constant. In station coordinates the side area factor is $1+z\kappa$, where $z$ now denotes the signed horizontal offset of the centered section. The term proportional to $\kappa$ integrates to zero by symmetry, on both the profile and the filled section. In the mean integral the transverse curvature multiplies this same factor, with its $z$ term again odd, and the remaining longitudinal contribution is proportional to the horizontal component of the section normal, also odd. The cap and join changes are rigid. Reflection in height preserves equality of the areas of the two remaining disks separately. Hence one may register area relative to the band on each disk.

The chord bound transfers with arbitrarily small loss. For hard pairs with distinct limiting positions on the initial body use convergence of arclength labels, compactness of bounded-speed initial minimizing paths and lower semicontinuity of length. Their subsequential limits are admissible for the ideal comparison. For coalescing labels the entire short initial path lies on a larger product neighborhood of the band where the metrics agree. The latter argument uses a fixed vertical buffer, and also applies to the smoothed seams. The interior registration does not change distances or hard labels.

Finally reserve an arbitrarily short open interval of equatorial labels within the common angular sector of (2), away from its ends. The material curvature there is a nonzero constant and the frame is fixed up to a rigid motion. In this short interval use the three constant-director windows and the correction segment of Section 2 of the [signed curvature construction](R940-full-signed-longitudinal-curvature-control-on-unshrinking-ruled-walls-of-the-rounded-sphere.md). Reverse the orientation of the normal convention there if necessary. Use the whole equator cut within that interval as the working longitudinal chart. The initial position and frame at the cut must be restored on return. After the fixed preparation, the derivative with respect to six longitudinal-curvature controls inside the reserved interval is onto all six pose coordinates. The independent directors and the translation moments from three noncollinear points in each window give this rank before any work on the long remainder of the loop. The downstream frame can be integrated backwards to determine the required exit of the prepared segment, exactly as in that proof.

Choose $\beta=\mu>0$ sufficiently small throughout the complement of the reserved interval, tapering inside the reservation and leaving the prepared part unchanged. Restore the prescribed closure pose with those six controls. All periodic germs at the cut are unchanged. No lower bound on the absolute curvature of the **downstream** planar trace is used. In fact it changes sign and vanishes on intervals. The ruled immersion $C(x)+v D_*(x)$ from that construction has orthonormal-frame second form
$$
 \begin{pmatrix}
 p/J+v\beta'/J^3&\beta/J^2\\ \beta/J^2&0
 \end{pmatrix},
 \qquad J=\sqrt{1+v^2\beta^2}.
$$
Thus at constant $\beta=\mu$ it has negative curvature $-\mu^2/J^4$ and the sharp strict window $|p|<1-\mu^2$. Its material metric $J^2dx^2+dv^2$ is fixed everywhere on the band. Use the construction through a slightly larger fixed width, cutting back to the smoothed carrier outside the band. It can be made arbitrarily close in two derivatives by choosing the preparation small and then choosing $\mu$ small.

For the finite point controls use (5) of the signed curvature construction on the complement of the reservation, allowing either sign of the smooth baseline curvature. The partition and the signed-amplitude changes may extend a little inside the reservation where $\beta$ is still constant. Here take $\mu<.01$, a target interval inside $[-L_*,L_*]$ with $.998<L_*<1-\mu^2$, and a periodic mean-zero bump with minimum at least $-.001$ and maximum 1. The possible overshoot outside the interpolation towards the desired value is at most $.002$ over the baseline bound $.99$. The six pose corrections are disjoint from these prescriptions. The fixed-width argument there applies literally to signed baseline values, since the curvature comparison uses the absolute value of $p$. It gives exact control at the chosen points with a positive margin for the chosen compact target interval. The width $.10$ is retained, and the longitudinal frequency is fixed once the finite set and that margin are chosen.

For both insertions take three independent small normal bumps inside each of the two free disks. In the original central straight use an unchanged piece of the plane above the designated low strip. Its two curvatures vanish. For two further centers use opposite tilted angles on the round profile at the midpoint of the long turn. The transverse curvature is nonzero and equal at these centers, and the longitudinal curvatures have opposite signs and are uniformly separated. In coordinates given by station and profile angle they depend smoothly on the clocks. Thus the three rows $(1,2H_{\rm mean},K)$ of the local normal variations are independent. Narrow bumps retain the uniform inverse. Correct each disk area, and the changes of volume and integrated mean curvature assigned to its side of the equator, by small controls. These corrections are justified as in Section 5 of the signed curvature proof. The first insertion is small in two derivatives. In the second, bounded second derivatives and small first-jet error suffice also for integrated mean by freezing the smooth coefficients of the baseline and integrating the second-derivative difference by parts once. Relative area registration now works separately in the two disks. The strict curvature bounds and compact comparison off short chords give true reach above one. Arbitrarily small first-jet changes before area registration preserve (1) with the chosen loss by integrating the change along an initial minimizing path. The reparametrization fixes the hard labels. The displacement witnesses and the initial diameter retain the stated strict margins.

This gives fixed material and fixed-width tests at the large displacement. The common metric still has to be extended across both free disks to obtain a closed solution.
