# A full transverse band across the onset of the real turn on both walls of the long bend

**Proved.** On the [long bend](R940-a-long-bend-with-one-whole-stationary-side-and-only-two-unpaid-disks.md) one can pay a whole interval of transverse sections past the start of the active turn. The additional turn made inside this interval continues to the far end. The upper and lower closures on the same interval are exact, as are both walls. The two low walls change their relative distance. In particular one can start a turn, finish it, leave a positive interval beyond its support, and still have the full closed transverse sections at one material metric throughout this part.

The smooth embedded spheres retain
$$
 D_0<9.964,\qquad \inf_t\operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.084,\qquad \delta_{\rm E}>1.611 .
$$
The area of the open common region exceeds $90$. The area form, volume and integrated mean curvature can all be preserved. There are still two distal disks requiring a common metric. The new exact part is local. Although the output angle is bounded below linearly in the axial length of the insertion, we do not show how to concatenate enough insertions to cover the long bend.

## 1. Specification

Use the constants of the long bend
$$
 B=2.93,\quad b=1.004,\quad H=2.69,\quad h=.24,\quad
 F=3.65,\quad G=1.92,\quad D=BF,\qquad F\ge t\ge G.
$$
Use initial axial arclength $s$ with $s=0$ at the old transverse cut. Let $\delta>0$ be sufficiently small. On the low axis in $[0,\delta]$ prescribe the curvature
$$
 K_t(s)=1/B+\epsilon(t/D-1/B)\psi(s/\delta),                         \tag{1}
$$
where $\psi$ is smooth, zero off $[0,1]$, positive inside, between zero and one, and one on $[.2,.8]$. Here $\epsilon>0$ is sufficiently small but can be taken **independent of $\delta$**. Before and for a while after this interval keep the curvature $1/B$. Farther along make the principal change from $1/B$ to $t/D$. On the low walls we use the true outer and inner parallels of (1) at distance $b$ with their own material arclengths. The extra outgoing rotation is
$$
 \Delta(t)=\epsilon\delta(t/D-1/B)\int_0^1\psi(v)\,dv,\qquad
 |\Delta(G)|\ge .6\epsilon\delta(1/B-G/D)>.096\epsilon\delta .         \tag{2}
$$
There is no compensating reverse turn.

All transverse sections through $s=1.5\delta$ have one common metric, including the complete top and bottom, with a stationary region through $s=-.5\delta$. On these paid sections the wall portions above height $1.88$ in absolute value and the rest of the shoulders are stationary. Thus the high stationary margin below the nominal shoulder onset is $H-1.88=.81$. The entire equatorial belt through $|y|\le h$ continues around the moving end at the same material metric. The intervals can be taken with open collars.

## 2. The comparison walls

On each side write $R=B+\sigma b$, with $\sigma=1$ outside and $-1$ inside. Use Cartesian coordinates in the tangent and inward radial directions of its initial circle at station $s=-\delta$, and vertical unit vector $E$. On the initial circle the tangent coordinate and the radial graph are
$$
 u=R\sin((s+\delta)/B),\qquad F_R(u)=R-\sqrt{R^2-u^2}.
$$
Use the scaled coordinates
$$
 w=R\delta/B,\qquad U=u/w,\qquad v=y/Y,\qquad Y=2.35.
$$
On a fixed interval containing $.3\le U\le7$, $|v|\le .86$, take as reference immersion
$$
             Z=(u,y,f),\qquad f=q(y)F_R(u),\qquad
             q(y)=(1-v^2)^8 .                                       \tag{3}
$$
The radial coordinate in this formula is measured from the corresponding point of the initial wall. The induced metric of (3) is held fixed. The graph is the actual circular arc at $y=0$, with $Z_y=E$ there. We will change the horizontal curve there without changing its speed.

Write the entries of the second form in $u,y$ as $a,l,c$ and let $\mathcal D=l_0^2-a_0 c_0$ for the reference second form. For subscripts indicating coordinates the equations are
$$
\begin{aligned}
 ac&=l^2-\mathcal D,\\
 a_y&=l_u+\Gamma^u_{uy}a+(\Gamma^y_{uy}-\Gamma^u_{uu})l-\Gamma^y_{uu}c,\\
 l_y&=c_u+\Gamma^u_{yy}a+(\Gamma^y_{yy}-\Gamma^u_{uy})l-\Gamma^y_{uy}c .
\end{aligned}                                                       \tag{4}
$$
Here the connection is that of (3). Set $A=a,\ L=l/w,\ C=c/w^2,\ Q=\mathcal D/w^2$ and $G_R(U)=F_R(wU)/w^2$. With $W=\sqrt{1+f_u^2+f_y^2}$,
$$
 (A_0,L_0,C_0)=W^{-1}(qG_R'',q'G_R',q''G_R),\qquad
 G_R=\frac{U^2}{2R}+O(w^2).
$$
Primes denote derivatives in each function's own argument, in particular $q'$ uses $y$. Thus
$$
 Q=\frac{U^2}{R^2}(q'^2-qq''/2)+O(w^2),\qquad
 q'^2-qq''/2=Y^{-2}(1-v^2)^{14}(8+136v^2).
$$
On the indicated compact rectangle $A_0$ and $Q$ have strict positive lower bounds for small $\delta$. In the scaled equations
$$
           AC=L^2-Q,\qquad A_y=L_U+O(w^2),\qquad L_y=C_U+O(w^2)         \tag{5}
$$
the last errors are smooth source terms on compact sets of the unknowns with $A>0$. All expansions are uniform in every fixed smooth norm in the scaled coordinates. Indeed $\Gamma^i_{jk}=f_i f_{jk}/W^2$ with $f_u=O(w), f_y=O(w^2)$, and in particular $\Gamma^u_{yy}=O(w^3)$.

## 3. Both characteristic speeds and the leftmost front

For $v\ge0$ diagonal variables $(L\pm\sqrt Q)/A$ have characteristic speeds $Y(-L\pm\sqrt Q)/A$ in $dU/dv$, respectively. The reference speeds tend to
$$
           U b_\pm(v),\qquad
 b_\pm(v)=\frac{16v\pm\sqrt{8+136v^2}}{1-v^2}.                        \tag{6}
$$
They are initially of opposite signs. Both are positive after $1/\sqrt{15}$. It is essential to account for the **current** $U$ in (6). Put $J_\pm(v)=\int_0^v b_\pm(z)\,dz$ and use the barriers
$$
       U_-(v)=.95\exp(J_-(v)-.05v),\quad
       U_+(v)=2.05\exp(J_+(v)+.05v).
$$
Use the left barrier through $v=.86$, the right through $.13$. The following bounds suffice:
$$
 \begin{array}{ll}
 .64<U_-<5.82 & (0\le v\le .86),\\
 U_->3.11 & (.80\le v\le .86),\\
 U_+<3.49 & (0\le v\le .13).
 \end{array}                                                       \tag{7}
$$
For example,
$$
 J_\pm=-8\log(1-v^2)\ \pm\
 \left[12\operatorname{atanh}\frac{12v}{\sqrt{8+136v^2}}
       -\sqrt{136}\operatorname{asinh}(\sqrt{17}v)\right].
$$
The minimum of $J_-$ occurs at $1/\sqrt{15}$ and exceeds $-.322$. At $.80,.86$ its values lie in $(1.228,1.230)$ and $(1.852,1.853)$ respectively. Also $J_+(.13)<.524$. These elementary enclosures follow, for instance, by reducing log arguments by powers of two to $[1,2]$ and summing $2\sum_{j=0}^{20}z^{2j+1}/(2j+1)$ with $z=(x-1)/(x+1)$ and the geometric tail bound, or by direct differentiation and evaluation. For the upper bound on $U_-$ one can use monotonicity on $[.80,.86]$ and the earlier bound on $J_-$ through $.80$.

Require that the initial deviations of $A,L$ from their reference vanish outside $.95<U<2.05$ and be sufficiently small in two scaled derivatives. Then (5) has a smooth solution on $.4\le U\le6.5,\ 0\le v\le .86$ for smooth data, uniformly close to the reference. It agrees exactly with the reference entries to the left of $U_-$, and to the right of $U_+$ through $.13$.

Here are details to justify this use of a truncated interval. Subtract the reference diagonal variables in the diagonal equations. The two differences satisfy a smooth diagonal transport system whose source vanishes at zero difference. In its coefficients replace $U$ by a smooth bounded function of $U$ equal to the identity on $[.4,6.5]$ with values in $[.3,7]$. Extend the initial differences by zero. On the line, for sufficiently small initial data the solution continues through the fixed time $.86$ and stays arbitrarily small in one derivative. Indeed freeze speeds and sources at the preceding iterate and integrate along characteristics. Short time bounds on two spatial derivatives follow by differentiating the transport equations and using bounded coefficients in a fixed neighborhood of zero. Differences contract in the uniform norm for short time by the first derivative bound. Interpolation gives classical convergence. In the actual equations the suprema of values and first derivatives remain bounded by their initial sum times $\exp(Cv)$ while they stay small, by the vanishing source and the first derivative equations. This proves continuation, and higher derivatives satisfy linear estimates at the highest order. The uniform bounds on the scaled coefficients allow the same smallness threshold for all sufficiently small $w$. The argument also gives smooth dependence on the clock for smooth data.

By (6) and the strict $.05$ margins both actual speeds exceed $U_-'$ at the left barrier and lie below $U_+'$ at the right barrier for the stated times. Backward characteristics on the unchanged sides stay there. The homogeneous difference estimate therefore gives zero difference on those sides. The artificial extensions require no boundary condition inside the rectangle. The comparison controls the nonlinear feedback on the front as well as the variation of the reference speed.

## 4. Common data from the actual changing axis

Integrate (1) from the old position and tangent at zero. The new axial arclength $\xi$ of a low label is given by
$$
 x=(1+\sigma b/B)s=\xi+\sigma b\int_0^\xi K_t(z)\,dz,\qquad
 p=\frac{K_t(\xi)}{1+\sigma b K_t(\xi)} .                              \tag{8}
$$
Here $x$ is signed arclength along the wall from $s=0$ and $p$ is its signed curvature with normal toward the circular center. These are the parallel-curve formulas with the prescribed material speed. The parameter $u$ in (3) has $dx/du=\sqrt{1+F_R'(u)^2}$. Thus the initial data in (5) are
$$
                  A=p(1+F_R'(u)^2),\qquad L=0.
$$
The two inversions in (8) must be made separately. In variables $\xi/\delta,s/\delta$ the derivatives of the forward maps are bounded below uniformly, and $s/\delta=(B/\delta)\arcsin(\delta U/B)-1$. Thus the deviations from the initial reference entries in each fixed scaled derivative norm are $O(\epsilon)$ and are supported inside $.95<U<2.05$. The support statement follows from $\xi=0,\delta$ giving $U=1+O(\delta^2),2+O(\epsilon+\delta^2)$ respectively. One choice of $\epsilon$ suffices for both walls.

Integrate the compatible frame and position equations of (4) with the prescribed planar data and initial vertical tangent $E$. On the rectangle the Gauss and Codazzi equations give compatibility of the two frame derivatives, and then the position derivatives integrate. Call the immersion $Z_t^*$. Reflect in height zero for the lower part. The reference metric has this symmetry, and two-sided uniqueness near the initial data gives smoothness through zero on the needed chart. Alternatively the extended difference coefficients can be reflected with $A$ even and $L$ odd, using the same retraction in $U$ on both sides.

On the left of the first barrier the immersion itself is exactly $Z$ since this connected part meets the unchanged low data. On the right of the second barrier through $|v|\le .13$ it is a planar rigid motion of $Z$ fixing height. To identify this motion, let $\mathcal R_t$ carry the old axis beyond the turn to the new one at the same axial arclength, with rotation angle $\Delta(t)$. By (8), past the turn, on the low wall the new position equals the old one at $x-\sigma b\Delta(t)$ followed by $\mathcal R_t$. On the circular part the shift is a rotation $S_{-\sigma b\Delta(t)/R}$ about the old circular center. The rigid motion of the right part is therefore
$$
               Q_{\sigma,t}=\mathcal R_t S_{-\sigma b\Delta(t)/R}.
 \tag{9}
$$
The two wall motions need not agree. The left barrier implies exact stationarity at $U\le3.11$ for $1.88\le |y|\le .86Y$.

For $s\in[.35\delta,.65\delta]$ the two low labels are initially $2b$ apart. At $t=G$ the outer $\xi$ in (8) is strictly greater than $s$ and the inner $\xi$ strictly smaller. Both are inside $[.2\delta,.8\delta]$ for small $\epsilon$. They are on parallels of the same circle of radius $C_*=(1/B+\epsilon(G/D-1/B))^{-1}$ with distinct axial angles separated by $\omega$. Their squared distance is
$$
                 4b^2+4(C_*^2-b^2)\sin^2(\omega/2)>4b^2 .
$$
In fact $|\omega|$ is bounded above and below by positive constant multiples of $\epsilon\delta$ by (8). This motion occurs strictly inside the interval of fully paid closed transverse sections.

## 5. Ordinary derivative bounds and returning to the old walls

Two details are important for the normal radius. The changes of the second form in the active chart are small even when the onset is narrow, and flattening the stationary comparison walls in (3) must leave room for all the old rounded shoulders.

First, on the chart the differences of second form entries from the reference are $O(\epsilon),O(\epsilon w),O(\epsilon w^2)$ respectively, by (5) and the difference estimates. For $V=Z_t^*-Z$ this gives
$$
       V,\ V_y,\ V_{yy}=O(\epsilon w^2),\qquad
       V_u,\ V_{uy}=O(\epsilon w),\qquad V_{uu}=O(\epsilon) .             \tag{10}
$$
Indeed the unit normals differ by $O(\epsilon w)$ by integration in $u$ from the common left collar, since the metric is unchanged and the second forms differ by $O(\epsilon)$. The same frame estimate gives $V_u=O(\epsilon w)$, and integration again gives $V=O(\epsilon w^2)$. The Gauss formula for the mixed derivative gives $V_{uy}=O(\epsilon w)$, and integration from the left gives the bound on $V_y$. The two pure derivatives follow by the same formula using $\Gamma^u_{yy}=O(w^3)$, $c=O(w^2)$. Consequently a cutoff at fixed scale in $U$ preserves smallness in two ordinary derivatives.

Second, extend $q$ as a smooth even function with values in $[0,1]$, equal to one by $|y|=2.5$, retaining (3) through $|v|=.86$. One can switch by a smooth convex combination before $|v|=1$. For the reference use over a larger interval
$$
          f=[1+(q-1)\chi(u/w)]F_R(u),
$$
where $\chi$ is smooth even, between zero and one, equal to one on $[-7,7]$, supported on a fixed interval $[-C,C]$, and
$$
              |U\chi'(U)|+|U^2\chi''(U)|<.10 .
$$
A sufficiently slow smooth cutoff in $\log(|U|/7)$ gives this with a finite $C$. For fixed $C$ and small $\delta$ the change to the original product is $O(\delta^2)$ in value and $O(\delta)$ in first derivatives. The mixed and vertical second derivatives tend uniformly to zero. In the $uu$ entry the term multiplying $F_R''$ is in $[0,1]$, the other terms are bounded by
$$
       2|U\chi'|\left|F_R'/u\right|
           +|U^2\chi''|\left|F_R/u^2\right|\le .21/R
$$
for sufficiently small $\delta$. Thus the principal curvatures of the comparison walls have absolute value below $.65$ for small $\delta$ since $R\ge 1.926$. The entire return in height fits in $H=2.69$.

## 6. Putting both sides on one smooth closed carrier

We detail the continuation around the far cap and the use of the strict normal radius. The nominal delay in the principal turn may be much larger than the insertion. It tends to zero with $\delta$.

* Choose a fixed $C_1$ sufficiently large compared to $C$ in Section 5. First make a base axis with curvature $1/B$ through $C_1\delta$, smoothly changing to $t/D$ by $2C_1\delta$ and staying between these bounds. Use the old lengths and the old initial curve. The axes converge uniformly in position and tangent to the old axes as $\delta\downarrow0$. The planar normal radii exceed $2.02$ for sufficiently small $\delta$. For turning at most $\pi$ use the chord projection of Section 1 of the long bend since curvature is at most $1/B$. For larger turning use compactness and the old chord margin $4.0649>2(2.02)$ including the end cones. The level $b$ of the axis times $[-H,H]$ retains its two-sided margin. The ideal three integrals are unchanged since the parallel volumes still depend only on axial length and height.
* Smooth the base by Section 4 of the long bend, taking the smoothing scale sufficiently small after $\delta$. In the stationary interval retain the exact circular products on both walls through $|y|\le 2.5$ where the comparison walls are inserted, with open buffers. This is done by smoothly returning the smoothed normal graph to zero on these products with cutoffs supported in the exact smooth pieces. For fixed $\delta$ the return is arbitrarily small in every fixed derivative norm. Throughout the low belt keep a vertical product, with the exact length correction on the middle of the outer wall as in that proof. The oriented perimeter arclength $m$ from the outer meeting at $s=0$ around the moving end to the inner meeting ranges from zero to $2D+\pi b$ because the parallel turn contributions cancel. Write $P_t(m)$ for the resulting planar curve. Near the two meetings the signed $x$ of (8) is $m$ and $2D+\pi b-m$ respectively. Retain these product charts at least through $|y|\le .7$. Insert the cut-off reference graphs of Section 5 on both walls as the new stationary comparison.
* To join the active graphs to the rest choose a smooth function $\tau(y)$ between zero and one, even, one for $|y|\le .26$ and zero from $.30$. Interpolate $\mathcal R_t$ by $\mathcal R_{t,\tau}$ using angle $\tau\Delta(t)$ about the old axial point at $s=-\delta$ and multiplying the residual translation by $\tau$. Put
$$
 Q_{\sigma,t,\tau}=\mathcal R_{t,\tau} S_{-\sigma b\tau\Delta(t)/R}.
$$
In the rest of the low chart after the reference returns to the original products use
$$
             \mathcal R_{t,\tau(y)} P_t(m-b\tau(y)\Delta(t))+yE .          \tag{11}
$$
For sufficiently large $C_1$ the shifted arguments stay in the product chart. Formula (11) agrees exactly with $Q_{\sigma,t,\tau(y)}Z$ on the old circular products beyond the reference cutoff by the opposite signs of the two $x$ coordinates. Where $|y|\le h$ this is an exact product in $m,y$ and transmits (2) around the whole cap.
* On the comparison chart let $\kappa(U)$ be one through $4$, zero from $5$, and $\nu(y)$ one through $|y|=1.88$, zero by $2.00<.86Y$, with smooth transitions. Use
$$
 Z+\kappa(U)\nu(y)(Z_t^*-Z)
      +(1-\kappa(U))(Q_{\sigma,t,\tau(y)}Z-Z).                          \tag{12}
$$
On the left extend the zero differences by zero. To the right continue the last rigid interpolation through the cut-off reference until (11) applies. Since $.30<.13Y$ and $U_+<3.49$, (9) ensures agreement throughout the overlap on the exact low region. Since $U_->3.11$ above $1.88$, the cutoff by $\nu$ makes no change at $U\le 3$ in its transition. In particular for $s\le1.5\delta$ we have the full isometric upper and lower closure, since there $U\le2.5$. For $s\le-.5\delta$ the left stationary margin of (7) applies. No modification extends to the rounded shoulders there.

To check the estimates in this join, the translation residual in $\mathcal R_t$ is $O(\epsilon\delta^2)$ by integrating the difference of unit tangents over $O(\delta)$, also allowing for rotation about the stated axial point. The rotation of $\mathcal R_{t,\tau}$ moves the wall point at $u=0$ by a first-order tangential term $\sigma b\tau\Delta(t)$ which cancels the first-order term of $S$ in (9). Consequently on the fixed scaled overlap $4\le U\le5$ the last difference in (12) has the same bounds (10), including $y$ derivatives. For example the residual at $u=0$ and its first two $y$ derivatives are $O(\epsilon\delta^2)$, and at other points the remaining displacement is a rotation difference $O(\epsilon\delta)$ acting on a horizontal displacement $O(\delta)$ with first two $y$ derivatives $O(\delta^2)$. Thus the second derivative cost of (12) is $O(\epsilon)$ uniformly in $\delta$ and its first derivative cost tends to zero. The continuation to the end of the comparison cutoff obeys the same estimates with constants allowed to depend on $C$.

In (11) use $m-b\tau(y)\Delta(t)$ itself as the local coordinate. The surfaces there are then $O(\epsilon\delta)$ perturbations of the base in two derivatives because the true planar curves have unit speed and uniformly bounded curvature. This avoids differentiating a curvature change across a sharply smoothed far seam. In the original coordinates the first derivatives still converge uniformly, by the curvature bound. Together with Section 5 this gives a uniform strict principal curvature margin below one, for fixed sufficiently small $\epsilon$ and all sufficiently small $\delta$, including the base outside the modifications. The surfaces are embedded and have two-sided normal radii strictly greater than one. Indeed they converge in first jets in local graph charts to the original compact family of levels. Separated pairs retain the strict two-normal-ball margin by compactness, and sufficiently close pairs use uniform small-slope graphs and the strict second derivative bound there, as in Section 4 of the long bend. Equivalently the small first-jet perturbations are single graphs over the corresponding regular base neighborhoods, with the same orientation. The implied graph radii here can be chosen uniformly since the old levels have uniform normal radius and all the changes tend to zero in first jets.

Finally the original witnesses for the two displacements persist by uniform convergence and (11). The area of the common region tends from the stationary side and the low belt to at least the old $90.0948$ lower bound. The differences of the three integrals from the initial values tend uniformly to zero. For the new walls this follows from the bounded curvature and shrinking support, and for (11) by the two-derivative comparison in the shifted coordinate. The original independent normal bumps per remaining disk, in the middle of the bend on the two high wall portions and the shoulder, still apply. Their variation columns for area, volume and integrated mean curvature remain uniformly independent by the two cylindrical signs and the nonzero Gaussian curvature of the shoulder. The corrections and relative area registration in the two free disks therefore preserve all the strict estimates and exact assignments.

The two free disks now begin after a completed additional low turn, with its entire curved onset covered by closed transverse sections. The arbitrary smallness of $\delta$ is used for geometric installation. For any one such installation the metric on the claimed region is exact at every clock.
