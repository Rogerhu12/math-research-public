# All projections and two-normal prices on the closed long bend with two free disks

**Proved.** The [one-sided long bend](R940-a-long-bend-with-one-whole-stationary-side-and-only-two-unpaid-disks.md) passes the two-end projection comparison on **every pair of prescribed points** at every clock. This includes the entire stationary part through the indicated transverse section, all height labels of the $.48$-wide equatorial band, and the labels that move past either terminal seam. The comparison lengths are on the initial **closed** body. There is no loss on the limiting geometry. The smooth embedded spheres retain the common metric on area greater than $90$, the three integral conditions and
$$
        D_0<9.964,\qquad \inf\operatorname{reach}>1,\qquad
        \delta_{\rm mat}>3.084,\qquad \delta_{\rm E}>1.611,
$$
with arbitrarily small additive loss in the full comparison and arbitrarily small relative loss on the ordinary chord bound. This checks the boundary data for the two disks. Their common metric is still missing.

For $L$ the length of **any** initial route between assigned points, $D_*$ the target displacement and $N_i$ the target unit normals, the comparison at radius one is
$$
 |e\cdot D_*|\le\int_0^L\cos\left(\max(0,\phi_1-s,\phi_2-L+s)\right)\,ds,
       \qquad \phi_i=\arcsin |e\cdot N_i|                            \tag{1}
$$
for every unit direction $e$ in three-space. Use the comparison and concatenation in [Section 1 of the earlier cut proof](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md). For each excursion through a free disk it suffices to exhibit a target route with the indicated endpoint and normal lines, of no greater length, or to prove
$$
     L>\pi/2,\qquad L\ge\mathcal P
       :=\sup_e\left(e\cdot D_*+\sum_i(\phi_i-\sin\phi_i)\right).       \tag{2}
$$
The route alternative uses the actual normal speed bound on the shell. A shorter route can be padded at an endpoint. The contribution in (2) remains sufficient if the two charges overlap, since the allowance in (1) subtracts only the larger instantaneous deficit there. The condition $L>\pi/2$ allows the use of a complete single charge on each end when concatenating. Hard portions already have the target-route alternative.

## 1. Rectangle and end

Use the upper free disk. Reflection handles the lower one. In the notation of the one-sided construction we have
$$
 B=2.93,\quad b=1.004,\quad H=2.69,\quad h=.24,\quad H_0=H-h,\qquad
 F=3.65,\quad G=1.92,\quad D=BF,\quad G\le t\le F .
$$
Put
$$
   R=B+b,\quad r=B-b,\quad T=RF,\quad I=rF,\quad Q=\pi b,\quad
   U=2H_0+Q,\qquad Z(x,y)=\sqrt{x^2+y^2}.
$$
In the side rectangle $0\le\theta\le F$, $0\le d\le U$ the initial metric is
$$
 dd^2+\rho(d)^2d\theta^2,\qquad
 \rho(d)=B+b\cos\min(\pi,(d-H_0)_+/b).
$$
Use the following endpoint names, with distances on the material rim as in the one-sided construction.

* $M(d)$ is the stationary cut $\theta=0$.
* $O(m)$ is the outer rim at $(m/R,0)$ for $0\le m\le T$.
* $I(n)$ is the inner rim at $(n/r,U)$ for $0\le n\le I$, with perimeter label $2D+Q-n$.
* $C(u)$ is on the cap, $0\le u\le Q$, with perimeter label $T+u$.

The other end of the rectangle at $\theta=F$ is made up of two half meridians $V_o(j),V_i(j)$ at $d=j,U-j$, respectively, $0\le j\le U/2$. The remaining material is a half cylinder topped by the corresponding half of a hemisphere.

By the reduction in [Section 3 of the changing-turn proof](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md) all contacts with the cap can be combined into one excursion between the two half meridians, or one final leg to a cap label. Indeed returns through the side between cap contacts pay the transverse distance and can be moved onto the terminal meridian. Between two cap labels the intervening cost pays their perimeter separation. A cap excursion between side labels either pays the side meridian route or connects opposite half meridians at cost at least $Q$. Call the latter case a transfer.

For a final cap leg from $V_o(j)$ or $V_i(j)$ to $C(u)$ put $v=u$ or $Q-u$, respectively. It costs at least
$$
                \max\{j,Z(\min(j,H_0),v)\}.                         \tag{3}
$$
This is the cylinder and hemisphere argument of [Section 3 of the cut proof](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md). For $j\le H_0$ the hemisphere between visits to its equator pays the equatorial separation, so the cylinder can be unrolled. For $j\ge H_0$ use the first departure from that equator toward the round top, projecting any subsequent excursions in the cylinder onto the equator. For angular separation on the sphere at most $\pi/2$ the spherical distance from the equator pays this angular difference times $b$. For larger separation it pays at least $Q/2$. Here $H_0+Q/2>Z(H_0,Q)$, so in either case the leg pays $Z(H_0,v)$. The radial cost $j$ holds throughout.

## 2. Three side estimates

If a side path reaches maximum transverse value $q$ and has angular advance of magnitude $w$, put
$$
        p=\rho(q),\qquad
        A(q)=\int_0^q\sqrt{1-p^2/\rho(s)^2}\,ds .
$$
Then
$$
                 A(q)\ge1.90(R-p).                                  \tag{4}
$$
For $q\le H_0$ both sides are zero. Up to $H_0+.8$ use $A(q)\ge H_0\sqrt{1-(p/R)^2}$, which suffices at the smallest $p$ there and hence on the whole interval. For $q\ge H_0+Q$ use the value at $H_0+Q$. The intervening interval is tested in **controls** of the [verification program](../scripts/r940_all_boundary_pair_projections_for_the_two_disks_of_the_long_bend.js). It takes 512 equal subintervals, the lower $q$ and corresponding larger $p$ in the integral, and the upper $q$ in the right side. The shoulder integral uses 256 right rectangles. The lower difference exceeds $.312$.

The covector with angular coefficient $p$ and transverse coefficient of either sign and magnitude $\sqrt{1-p^2/\rho^2}$ has norm one. Thus a side route between two outer marks costs at least $pw+2A(q)\ge Rw$ since $w\le F<3.80$. From $O(m)$ to **either** terminal half meridian the same argument gives at least $pw+A(q)$. Consequently that leg pays $Rw=T-m$ when $w=F-m/R\le1.90$.

For the second estimate use angular coefficient $r$, valid on the entire rectangle. On an $O(m)$ to $V_i(j)$ leg the route reaches transverse value $U/2$, so it costs at least
$$
             r(F-m/R)+3.45 .                                        \tag{5}
$$
The extra integral from zero to $U/2$ is greater than $3.4558$ using 512 right rectangles in **controls**. For a leg from $M(d)$ to either terminal half, a third bound is
$$
           I+J(d),\qquad J(d)=\max(0,\min(1.20,.54(4.70-d))).          \tag{6}
$$
If it stays below $4.70$, $\rho(4.70)F>I+1.38$. Otherwise up to the first visit to that value from below the transverse coefficient for $r$ is greater than $.55$. For $d\ge4.70$ the inner longitudinal projection is enough.

## 3. Reduction to the tests

Write $w_m=F-m/R$, $m_0=T-1.90R$ and let $L(m,d)$ be the actual shortest distance from $O(m)$ to $M(d)$ in the initial rectangle. The program proves that every displayed lower bound on initial length is greater than the full price $\mathcal P$ throughout its stated range. These bounds are all greater than $\pi/2$ by inspection or the longitudinal projection.

| Row | Pair and range | Lower bound |
|---:|---|---|
| 0 | $O(m),I(n)$ | $Z(U,rm/R-n)$ |
| 1 | $O(m),I(n)$, $m\le m_0$ | $r w_m+Q+I-n$ |
| 2 | $O(m),O(a)$ | $r(w_m+w_a)+Q+3.45$ |
| 3 | $O(m),C(u)$ | $r w_m+3.45+Q-u$ |
| 4 | $O(m),C(u)$, $m\le m_0$ | $T-m$ |
| 5 | $O(m),M(d)$, $m\le m_0$ | $I+Q+r w_m$ |
| 6 | $O(m),M(d)$, $m\ge m_0$ | $I+Q+J(d)+T-m$ |
| 7 | $I(n),M(d)$ | $2I+Q-n$ |
| 8 | $C(u),M(d)$ | $Z(I+Q-u,U-d)$ |
| 9 | $C(u),M(d)$ | $I+J(d)+Z(H_0,Q-u)$ |
| 10 | $C(u),M(d)$ | $L(T,d)$ |

Here is the full accounting.

* On the side between two outer labels use (4), between two inner labels use the inner length projection and between cut labels use transverse variation. These pay the corresponding paths in the hard region. From the cut to an inner label use the exact contraction of Section 3 of the one-sided construction. Between outer and inner use row 0, by the lower product metric with constant radius $r$. From cut to outer use Section 4 below.
* For transfers between outer and inner or two outer labels, use (4) and the perimeter route when the outer leg in the first pair has $m\ge m_0$. In the other cases use rows 1 and 2, where one of the two outer legs in row 2 reaches the inner half and pays (5). Two inner endpoints pay their own separation. Transfers from the cut to either rim use rows 5, 6 and 7 by the estimates above. A transfer from cut to cut costs at least $2I>U$.
* A last cap leg from an inner label via $V_i$ pays the perimeter route by (3) and projection to inner length. Via $V_o(j)$ put $x=I-n$. Its two legs cost at least $Z(x,U-j)+j\ge Z(x,U)\ge x+Q$, since $x\le I$ and $U^2>2IQ+Q^2$. Thus again the perimeter route is paid. From an outer label via $V_i$ use (5), (3) and row 3. Via $V_o$, use (4) and (3) to pay the perimeter route for $m\ge m_0$. Otherwise the last leg pays $j$, so the cost is at least the side distance to $O(T)$, hence $T-m$ by (4), and row 4 applies.
* From the cut via $V_i(j)$ with $j\le H_0$, combine $Z(I,U-d-j)$ and $Z(j,Q-u)$ by the triangle inequality to obtain row 8. For $j\ge H_0$ use (6) and (3) for row 9. Via $V_o(j)$ spend $j$ from the last leg to obtain row 10. Routes between two cap marks were already dealt with in Section 1.

## 4. The side distance from the cut to the outer bend

Use the [variance comparison](R940-a-variance-remainder-in-the-two-normal-price-and-the-short-outer-routes-on-the-long-bend.md) for small $m$. Its ranges are precisely the regions **before** the following starting values, and it includes equality at each start. The following tests use (2), since $d\ge H_0$ or $rm/R\ge4.70r/R>2.30$.
$$
\begin{array}{c|rrrrrrr}
 d\text{ from}&0&H_0&H_0+.60&H_0+.75&H_0+.90&H_0+1&H_0+Q\\
 m\text{ from}&4.70&1.80&1.50&1.20&.75&0&0
\end{array}
$$
Each column extends to the next $d$ breakpoint, with the last ending at $U$. All columns go up to $m=T$.

Here is the numerical lower bound **low** for $L(m,d)$. If the maximum transverse coordinate is at most $H_0$ include $Z(m,d)$. For maxima in an interval $q_-\le q\le q_+$ on the shoulder take $a=\max(d,q_-)$, $v=\rho(q_+)$ and use
$$
   Z(v m/R,2a-d),\qquad
   p m/R+2G_p(a)-G_p(d),\qquad
   G_p(s)=\int_0^s \sqrt{1-p^2/\rho(w)^2}\,dw,\quad 0\le p\le v.       \tag{7}
$$
Both are lower bounds by projection and the angular covector, using absolute transverse travel at least up to $a$ and back to one endpoint. For maxima beyond the shoulder one can use the same test with $q_-=q_+=H_0+Q$, since $v=r$ remains a lower bound. This last part is included in the final shoulder cell or handled separately if $d\ge H_0+Q$.

Use 4096 equal shoulder cells. Right rectangular sums define $G_p$ there by piecewise linear interpolation of the primitive and use the exact constant slope on the two straight pieces. Although $G_p(d)$ is subtracted, the difference in (7) uses only **positive** integrals with the chosen lower step coefficients. One may formally extend a trial slope by zero wherever its radicand becomes negative. The candidates for $p$ are the multiples $jR/512$, $0\le j\le512$, and $r$, reduced by $10^{-9}$ and clipped below at zero. The search takes only values below the permitted radius with a further check. For each interval of possible maxima the larger lower bound in (7) works. Bisection in the candidate list only selects values to try. There is no requirement that the search find an optimal value. If the bound already exceeds the current minimum over processed cells, skip all subcells of that interval. Otherwise subdivide until a single grid cell is reached. Take the minimum across the alternatives.

For interpolation we use upper second derivative bounds on the **actual** distance $L$, evaluated at the vertices by these lower bounds. Here they are 1 in $m$ and 6 in $d$. To verify the bounds, take a unit-speed minimizing path of length $\ell$ with
$$
         2.30<\ell\le Z(T,U)<16.48.
$$
The lower bound holds throughout the tested rectangles. For $m$ interpolate an angular displacement of the path linearly from zero to $\Delta m/R$ in arclength. This gives a supporting upper length with second derivative at most $1/\ell$. Clip excess angular travel back to the rectangle, a length nonincreasing operation. For $d$ change the transverse coordinate by $\Delta d(1-s/\ell)$, starting at the cut, and extend the radius constantly outside the transverse interval before clipping. The original speed vector for computing the length is $(d',\rho(d)\theta')$. For its norm the second derivative bound at zero integrated over the route is
$$
 \frac1\ell+\frac{\ell}{3}\left(\frac1{r^2}+\frac1{br}\right)<6 .
$$
Indeed $|\rho'|\le1$, $\operatorname{Lip}\rho'\le1/b$, $|\theta'|\le1/r$, and the second derivative of norm at unit speed has operator norm one. These estimates apply also to tangent joins by the Lipschitz derivative bound. The strict margins and uniform continuity of the curve speed coefficients under the small perturbations give the stated local supporting bounds, hence the usual interval interpolation losses. Equivalently subtract half the indicated constant times the coordinate squared and use local concavity from the upper supports. This does not assume uniqueness of a minimizing path.

## 5. Endpoint upper bounds and interpolation

For any split $D_*=D_1+D_2$ use
$$
  \mathcal P\le P_1(D_1,N_1)+P_1(D_2,N_2),\qquad
  P_1(Y,N)=\max_{0\le u\le\pi/2}
     \big[|Y\times N|\cos u+(|Y\cdot N|-1)\sin u+u\big].
$$
The routine **one** uses the stationary candidate and endpoint formula in [Section 4 of the cut proof](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md). Use nine proportional splits. In the side test where $m\le2$ and $d\ge H_0$ we also use a different split. Take the displacement from cut to outer mark. Write $T_o$ for the unit tangent on the new outer circle, $E_y$ for the upward height direction. At the outer endpoint use
$$
                  Y=.60(m T_o-d E_y)/Z(m,d).
$$
This is tangent there so $P_1(Y,N_o)=.60$ by the same one-variable formula. Charge $D_*-Y$ at the cut. This additional split controls the price very close to the cut above the rounded shoulder.

At each leaf the program takes **one and the same split rule** at its eight vertices. It takes the least vertex difference between initial lower bound and target upper price, then the best of those least differences over the splits. For each of the three coordinates separately subtract an upper second derivative bound for the difference times the squared interval length divided by eight. This suffices by repeated linear interpolation. For one charge with a rotating normal, rotate the optimizing direction with the normal to make the angular term constant. A bound for the negative second derivative needed in that charge is
$$
 |Y''|+2|\gamma'||Y'|+(|\gamma''|+|\gamma'|^2)|Y|                      \tag{8}
$$
if the normal rotates with angle $\gamma$ about a fixed axis. This follows by differentiating the displacement in the rotating frame. The bound passes to the maximum of the charges' testing functions by semiconvexity. For proportional splits one may put the full displacement in (8) and take the larger angular bounds of the two normals.

Here are bounds to check the spacings in the program.

* For every pair $|D_*|<18$. Planar parts lie within $C+b<6.58$ of the moving circle center with $C=D/t$, and height differences are at most $H_0+b$. On each active parallel the material length $x$ from the cut gives angle $\gamma=p x$, with $p=t/(D\pm bt)$. At the cap the angle is the affine function of the label in Section 2 of the one-sided proof. The cut has the indicated stadium coordinates. At fixed clock and on each separate arc the speed in a label is one, its acceleration at most one and the normal angle is affine with slope at most one.
* For rows 0 through 10 use coordinates in $[0,1]$ on each material subinterval at fixed clock. In the outer domain split at $D+bt$, in the cap domain at $Q-b(F-t)$. On separated outer subranges also use $m_0$, always before $D+bt$. Split the cut at both stadium joins and both corners of $J$. These choices are the lists in **part**. The endpoint coordinates of each label interval are affine in $t$. Thus in the first two variables (8) costs at most $1+2+18$. The lower bounds have upper second derivative at most 6 by Section 4 or directly from the Euclidean norms with nonzero fixed component and the affine terms. Use 31 with interval widths in the original labels, maximized over both endpoints of the clock interval.
* At fixed normalized labels, each planar arclength input is affine with slope at most $b$ in absolute value. On the parallels $|p'|\le D/I^2$, $|p''|\le2bD/I^3$ and $x\le D\pm bt$, so $|\gamma'|<2.05$, $|\gamma''|<.88$. Write the displacement on the parallel from the fixed meeting as $x\int_0^1 T(v\gamma)\,dv$ with $T$ the planar unit tangent function. Thus its first derivative is bounded by $b+14.36(2.05)/2<15.73$, and the second by $b(2.05)+14.36(2.05^2/3+.88/2)<28.54$. For a cap point differentiate its center $D\int_0^1T(vt)\,dv$ and add the radius $b$ term with affine angle of slope at most one. The same bounds hold. The lower expressions have clock second derivatives at most $4$ since only affine labels move and the cut label stays fixed. In (8) one can therefore use $2(28.54)+2(2.05)(2\cdot15.73)+(.88+2.05^2)18+4<310$.

For the **side** test take coordinates $m,d$ and a normalized clock. Up to $W=D+bG$ the whole clock $[G,F]$ is one interval. For $W\le m\le T$ split the clock at $(m-D)/b$, parametrizing the two intervals affinely over $[0,1]$.

* In $d$ use 34, or 38 with the extra split. The ordinary case follows from (8) and Section 4. For the extra split the vector $Y$ is a constant multiple of a normalized planar vector in an orthonormal frame. The frame is fixed in $d$. Thus $|Y_d|\le .60/H_0$ and $|Y_{dd}|\le1.20/H_0^2$, and the rotating charge uses displacement norm below $18+.60$.
* In $m$ at a fixed ordinary clock use 3, since (8) plus Section 4 costs at most $1+3/R+18/R^2$. With the extra split use 4. Only the cut price varies in this latter rule and its normal is fixed in $m$. The derivative of the tangent frame adds terms bounded by $1.20/(H_0R)+.60/R^2$ to $1.20/H_0^2$ for $|Y_{mm}|$. For a varying clock endpoint the extra split is absent. At fixed normalized clock, $|dt/dm|\le1/b$ and $d^2t/dm^2=0$. The bounds $2.05,.88,15.73,28.54$ above also apply to the moving planar mark differentiated in $m$, since its own arclength label has slope one and the cap angle has slope $1/b$. Thus 250 suffices in (8) including the distance term.
* In the actual clock at fixed $m>W$ the same single-mark bounds give 95 with the following improvement on these outer and cap pieces. For an outer mark $|\gamma'|\le D/W<.85$ since $m\le D+bt$ on that piece, and $|\gamma''|\le2bD/W^2<.14$. The cap normal angle is constant. For $m\le W$ take $u$ the larger label on the interval, $v=uD/W^2$ and $j=2buD/W^3$. Then $|\gamma'|\le v$, $|\gamma''|\le j$. Differentiating the tangent integral gives a bound for (8) of
$$
               u(v^2/3+j/2)+uv^2+18(j+v^2).
$$
The extra split adds at most $.60(j+v^2)$, since only the cut price for $D_*-Y$ varies in clock. For clock interpolation take the maximum true span over both endpoints in $m$, times the normalized width.

## 6. Reproduction and precision

Run the [script](../scripts/r940_all_boundary_pair_projections_for_the_two_disks_of_the_long_bend.js) without arguments. Direct V8 run on December 13, 2026, at script commit `5d7e4dbdcdfede78fd844d3c7c53e4139b22c941`:

~~~text
{"controls":[312343,3455839],"side":[41371,20699,4617,31595,1207867,150],"pairs":[[0,12978,6490,8637,1390],[1,2757,1379,1958,1999],[2,9902,4953,7384,2900],[3,9964,4984,7809,1089],[4,7196,3599,5276,1101],[5,1307,656,1261,38319],[6,10596,5303,8571,1011],[7,2841,1423,2509,9337],[8,19206,9608,14231,1037],[9,5954,2982,5036,1065],[10,2614,1312,2573,5349]]}
~~~

The SHA-256 including LF is `42a32303ed45e3b66ebd20e27466da174920f62cd4bd64323d939c15efcf2812`. The side list gives visits, accepted leaves, distance vertices, price vertices, calls to **query** and the smallest accepted interpolation gap in millionths rounded down. The pair rows use row number, visits, accepted leaves, price vertices and the corresponding lower gap. The two controls likewise give lower bounds in millionths. No Actions run is used in this calculation.

Here are arithmetic allowances for the binary64 code.

* All angles lie in $[0,7]$ up to endpoint rounding. The Taylor recurrences through degree 42 or 43 have absolute term sums below 1100. With unit roundoff below $1.12\cdot10^{-16}$, fewer than 100 rounded operations per accumulated term and next-term error below $7^{44}/44!$, their errors are below $2\cdot10^{-11}$ even allowing $10^{-12}$ for angle inputs. The label arithmetic uses affine interpolation, additions, products and divisions with denominators at least one except for the normalized parameter arithmetic in table indexing. In particular changes between the two pieces at a rounded seam have the same continuous point and normal line there. Errors below $10^{-9}$ suffice for all position and direction components at vertices. The clock and label knots in the side test occur in their proper order up to $10^{-12}$ at coincidences. In the direct tests **edge** specifies the piece in advance. The outer formula used on terminal labels has no unpriced jump.
* A checked square root differs from the true square root of its floating input by at most $\sqrt{2\cdot10^{-14}(1+x)}$, and also by at most $2\cdot10^{-14}(1+x)/\sqrt{x}$ for positive $x$. Thus any vector norm used in a vertex price costs less than $2\cdot10^{-6}$, including perturbations of its components. The maximum defining $P_1$ is 1-Lipschitz in each scalar norm and axial input separately. For its evaluation regard the two floating inputs $V,A$ as exact. The radicand $V^2+A(A-2)$ has rounding error below $10^{-11}$. If it is nonnegative the checked stationary square root, including clipping and this error, has error below $.000005$. In the stationary formula the vector $(1-A+Vz,V-(1-A)z)$ has exact norm $1+z^2$ for the exact stationary root $z$, and perturbing $z$ changes it at rate $\sqrt{1+z^2}$. Componentwise clipping at zero cannot increase the vector error for a genuine maximizing candidate. The resulting angular error is below $.000011$ by the chord estimate and the half-angle arctangent series through power 23 with argument below $.415$. Endpoint selection uses slack in both skip tests. In particular the code never drops a possible larger stationary value through roundoff. An extra candidate cannot spoil an upper bound. Allow $.00005$ for the two charges together.
* For (7) and the controls the slope radicands have error below $10^{-10}$, from the above trigonometric bounds and radii at least $1.926$. The slack in **dual** ensures $p$ is admissible. The same error bound covers a radicand clipped at zero on a cell touching the end of the chosen range. The square roots of slopes therefore cost less than $.000011$ pointwise. Their coefficients in (7) are lengths of the two **positive** integrations. Beyond $H_0+Q$ the only extra integrated length needed for a larger starting label $d$ comes with a constant slope. For a tighter bound, the $10^{-10}$ radicand error can be replaced here by $2\cdot10^{-11}$: on $[0,\pi]$ the cosine absolute term sum is below 12, the angle errors are below $10^{-13}$, and a radius error of $10^{-12}$ gives this smaller allowance for all trial ratios, including after interpolation of the endpoint index. Thus a slope costs less than $.0000046$ in the side table. The total length coefficient is at most $2U<16.11$. The 4096-term sums, interpolation of the primitive within a cell and direct norms take less than $.000004$ in addition. In using a floor index at a grid point, either neighboring primitive expression agrees at the point, and the first maximum interval includes $d$ by using $a=\max(q_-,d)$ or misses only a rounding-sized segment. The constant tail is included even if the chosen first index is exactly 4096.

These allowances, including another $.000005$ for box widths and lower expressions, total less than $.00014$ for the side and less than $.0002$ for the direct rows, leaving the claimed strict margins. For the controls the larger elementary slope bound already suffices.

Finally pass to the smooth realizations in Section 4 of the one-sided construction. If a fixed positive additive violation persisted, take converging clocks, endpoints, directions and bounded-speed comparison paths on the initial shells. The limit has the indicated ideal hard labels and normals. Its length is at most the lower limit, contradicting (1) by monotonicity of the allowance. Bounded lengths suffice since the diameter of the entire clock family is bounded and only two charges occur. For the relative chord statement the only additional possibility is coalescing labels. Use full product collars of the hard band. At the stationary cut one can keep an additional fixed stationary collar after choosing the trim and then make all smoothing errors arbitrarily small. Alternatively there is a uniform first-jet estimate on the common maps on these labels up to their boundaries. At a junction of cut and rim the two closed assignments meet orthogonally in the product, so nearby labels there are connected within the assignments by paths of length at most a fixed multiple of their chord. Their image chords in any two poses differ in norm by a relative amount tending to zero: in arclength frames transported along those short paths the ambient frame variation is bounded by path length times the uniform shape bound, by the Gauss formulas and equality of the two metrics. This applies also to paths with finitely many corners by continuing the same parallel frame. Thus the relative chord assertion holds uniformly. This argument concerns lengths, normal lines and prescribed data only. It does not give full control of the unknown metric on the two complementary disks.
