# All projections with both end-normal costs on the half-diameter equator

**Proved.** Keep exactly the dimensions and ideal placements of the [changed half-diameter input](R940-an-end-normal-obstruction-and-a-different-half-diameter-equator-passing-it-on-all-pairs.md), with $D_0<9.972$, reach above one, $\delta_{\rm mat}>5.012$, $\delta_{\rm E}>3.044$ and an exact equatorial band of width $.10$. The following comparison on that band holds for **all** planar directions $e$, all material pairs and both independently moving arm angles. For two points at equal height it also holds for every spatial direction.

Let $s$ be the shorter perimeter distance of the two longitudes, $d_0$ the whole initial intrinsic distance, $X_j,N_j$ the target points and normals at any prescribed placement. Write
$$
  \lambda(\phi)=\phi-\sin\phi,\qquad
  \phi_j=\arcsin|e\cdot N_j|,\qquad
  B(e)=|e\cdot(X_2-X_1)|+\lambda(\phi_1)+\lambda(\phi_2).
$$
Then
$$
             d_0\ge
         \begin{cases}
              s, &s<\pi,\\
              \max(\pi,B(e)),&s\ge\pi .
         \end{cases}                                                   \tag{1}
$$
This tests a necessary restriction for transporting the band by an isometry with unit rolling radius. For length at least $\pi$, integration of the projected speed from the two ends pays the two $\lambda$ terms, as proved in the linked result. In particular the strong displacement and the distance test now coexist on the same data even for directions tilted from the axis joining the arms. As there, the smooth carriers can have arbitrarily small additive loss in the test. A common metric on the two remaining open disks is still required.

## 1. Geometry and reductions

We use Sections 1–5 of the [arm calculation](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md) with the changed dimensions
$$
 B=2.011,\ b=1.005,\ F=2.02,\ G=.90,\ L=3.115,\ P=1.554,\ H=1.765,\ h=.05.
$$
Set $D=BF$, $R=B+b$, $r=B-b$, $S=P+D+L$, $T=S+bF$, $M_i=S-bF$, $Q=\pi b$, $W=2H+Q$, $U=W-2h$. Here $T$ is the earlier $M_o$. We recall the needed notation to specify all calculations.

Reflect an initial path in height and raise any part below $h$ to that height in the vertical product. The projected endpoints are on the rim of the upper disk. A planar direction ignores their height. For equal heights an arbitrary spatial direction can be projected and normalized in the plane as well, since this only increases both the projection magnitude and the two absolute normal components. The cases $s<\pi$ and the bound $d_0\ge\pi$ for $s\ge\pi$ are already proved. We now assume $s\ge\pi$. Whenever the lower bound pays a full perimeter route it pays $B(e)$ by integration along the target route, whose absolute curvature is at most one.

In one arm the rim labels are outer $O(m)$, $0\le m\le T$, cap $C(u)$, $0\le u\le Q$, and inner $I(n)$, $0\le n\le M_i$. Their respective arclength labels are $m,T+u,2S+Q-n$. Target positions use (2)–(3) of the arm calculation with $G\le t\le F$. The two middle rim points have planar positions $(0,-b),(0,b)$. The side from the middle meridian $M$ to the end meridian $V$ comprises two product rectangles of lengths $P,L$ separated by the turn
$$
       dv^2+\rho(v)^2d\theta^2,\qquad
       \rho(v)=B+b\cos(\min(\pi,\max(0,(v-H)/b))),\quad h\le v\le W-h .
$$
The product coordinates given by inner longitudinal distance and transverse coordinate $v$ contract lengths. The longitudinal coordinates of $O(m),I(n)$ are $f_o(m)=m-2b\min(F,(m-P)_+/R)$ and $n$.

The cap contacts $V_o(j),V_i(j)$ are on $V$ at $v=h+j,W-h-j$ respectively, with $0\le j\le U/2$. We use the proved reductions there. A cap excursion between side labels either pays the intervening meridian distance, or passes between opposite halves of $V$ at cost at least $Q$. A final leg from $V_o(j)$ to $C(u)$ pays $\max(j,u)$, and from $V_i(j)$ it pays $\max(j,Q-u)$. Two cap labels pay their perimeter route. Returns to $M$ may be replaced by travel on $M$ because any detour through $V$ costs at least $2M_i>U$ and the side pays the transverse distance. The same replacement applies at any cut in the central straight since $2(M_i-P)>U$.

We treat one arm with the central straight extended backwards up to length $P$, allowing **one** of the end labels to be $O(m)$ or $I(n)$ with parameter in $[-P,0]$. These are the actual central labels on the other arm. Hence only pairs on opposite arms with both labels outside their respective central straights require a separate comparison. For those pairs we split the path on $M$, using the same crossing point for both arms after the preceding replacement.

## 2. Three lower bounds on the extended arm

Use the [verification program](../scripts/r940_check_all_support_directions_with_both_normal_costs_on_the_half_diameter_equator.js). For a turn with transverse maximum $q$, any $0\le p\le \rho(q)$ gives the primitive
$$
   G_q(w)=\int_w^q \sqrt{1-p^2/\rho(a)^2}\,da .
$$
We have the lower element $p|d\theta|+|dG_q|$. Clamp the longitudinal coordinate to the required interval. When crossing a whole turn, take first arrival at the far straight and last departure from the near straight before it. Any intervening excursions on the two straight legs can be projected to the corresponding leg. On a partial turn the same convention omits the missing leg. Thus, for example, traversing an angle $\gamma$ between straights of lengths $l_i$ with endpoint coordinates $v_i$ costs at least
$$
       \gamma p+\sum_{i=1}^2\min_{h\le w\le q}
             \left(\sqrt{l_i^2+(w-v_i)^2}+G_q(w)\right) .             \tag{2}
$$
Split at a visit to $q$. A missing leg starting on the turn contributes $G_q(v_i)$.

**Outer pairs.** On the side, two outer labels pay their perimeter distance. By appending outer segments it suffices to check the longest pair $O(-P),O(T)$. For $q\le H$ this is immediate. Otherwise use the larger of (2) and
$$
          \sqrt{(2P+L+F\rho(q))^2+4(q-h)^2}.
$$
The routine `first` checks the result against $T+P$.

**Reaching the terminal cut.** The side distance from $O(m)$ to any point of $V$ is at least $T-m-\Delta(m)$ with
$$
 \Delta(m)=\min\left(2.30,\ (P-m)_+
     +2b\left(\min(F,(T-L-m)/R)-1.93\right)_+\right).               \tag{3}
$$
For the constant loss it suffices to start at $-P$ and use the lower bound $L+\sqrt{(2P+F\rho(q))^2+(q-h)^2}$, now taking the maximum up to first arrival at the final straight. For the other loss we may drop the first straight length, retaining all its transverse variation. With $p=\rho(q)$ the cost up to that arrival is at least $\gamma p+G_q(h)$ for remaining turn angle $\gamma$. On any preceding straight the primitive is 1-Lipschitz. The routine `first` checks
$$
                      G_q(h)\ge1.93(R-\rho(q)).
$$
For $H<q\le H+.15$ use $(H-h)\sqrt{(R-p)/R}$ from the vertical wall and $R-p\le .15^2/(2b)$ instead. All these bounds are immediate for $q\le H$ or a start on the last straight. This proves (3). In particular $\Delta=0$ from $m=1.83$ onwards.

**Crossing to the extended inner wall.** Let the terminal straight length to traverse be $l$, the central length $P+a$ with $0\le a\le P$. Start on the outer side at transverse coordinate at most $h+u$ and end at $I(-a)$. Use either $u=0,\ 0\le l\le L$ or $l=L,\ 0\le u\le Q$. The side cost is at least
$$
       \sqrt{(l+rF+P+a)^2+(U-u)^2}+J(a,u),\quad
       J(a,u)=(.14+.12a-.17u)_+.                                   \tag{4}
$$
For a cap approach from this inner label through $V_o(j)$ one can apply (4) and add $u$. Indeed if $j>u$ spend $j-u$ of the cap cost to go to $V_o(u)$ first. For (4) replace the transverse coordinate by its running maximum en route to $I(-a)$. This decreases length weakly since $\rho$ decreases weakly. Write $q$ for its value at the end of the turn. The last leg costs $\sqrt{(P+a)^2+(W-h-q)^2}$. For the earlier part use the larger of
$$
 \sqrt{(l+F\rho(q))^2+(q-h-u)_+^2},\qquad
 Fp+\min_{h\le w\le W-h}\{\sqrt{l^2+(w-h-u)_+^2}+G_{W-h}(w)\}
        -G_{W-h}(q).
$$
The second uses $p\le r$. The routine `stiffen` verifies these bounds wherever the extra term is needed. Elsewhere the product projection suffices.

## 3. All tests in one extended arm

For a side route between two inner labels use their inner lengths. Two outer labels were treated above. If two wall labels use a cap transfer at cost at least $Q$, add their respective costs to $V$, namely $T-m-\Delta(m)$ and $M_i-n$ for the two kinds. For two inner labels this pays the perimeter difference. For two outer labels the same holds since
$$
    \Delta(m)+\Delta(m')\le Q+2(T-\max(m,m')).
$$
Indeed either one loss is zero, or both parameters are below $1.83$. For mixed labels with $m\ge1.83$ it pays the perimeter route through the end. When $m<1.83$, use $m+\Delta(m)<2.02$ to get more than $11.89$. The target is bounded by $1.83+2b+M_i+2(.571)<11.69$ using the two paths to the middle rim points.

For $I(n)$ to $C(u)$ via $V_i$ we have $M_i-n+Q-u$ by longitudinal projection. For $O(m)$ via $V_o$ and $m\ge1.83$ use (3) and the angular cap cost. Each gives a perimeter route. For smaller $m$ one still has $T-m$ by completing the radial leg back to $O(T)$. The routine `direct` checks the remaining lower bounds against the full supremum of $B(e)$. Put $d=Q-u$, $f=f_o(m)$ and $Z(x,y)=\sqrt{x^2+y^2}$. Entries sharing an endpoint of two intervals need only one of the bounds.

| Pair and route | Range | Lower bound |
|---|---|---|
| $O,I$ on side | $m\in[-P,T], n\ge0$ | $Z(f-n,U)$ |
| same | $m\in[0,T-L],n\le0$ | same |
| same | $m\in[T-L,T],n\le0$ | $Z(f-n,U)+J(-n,0)$ |
| $O,C$ via outer | $-P\le m\le1.83$ | $T-m+(u-\Delta(m))_+$ |
| $O,C$ via inner | $-P\le m\le T$ | $d+\max(T-m-\Delta(m),Z(M_i-f,U-d))$ |
| $I,C$ via outer | $n\ge0$ | $u+Z(M_i-n,U-u)$ |
| same | $n\le0$ | $u+Z(M_i-n,U-u)+J(-n,u)$ |

Here $n$ ranges within $[-P,M_i]$. For either cross approach to the cap the basic product estimate follows by replacing a terminal transverse parameter larger than the angular cost by that cost and spending the difference from the radial bound, exactly as for (4). This proves the one-arm comparison.

## 4. Opposite arms and a directional middle comparison

Fix one **line** of projection. Let $\eta\in[0,\pi/2]$ be the smaller angle of that line to the first axis. Define
$$
 H_*(\eta)=\tfrac\pi2-\sin \eta-(\tfrac\pi2-\eta)\cos \eta,\qquad
 \tau=\frac{H_*(\eta)}{\sin \eta},\qquad \tau(0)=0.
$$
We have $0\le\tau\le\pi/2-1<.571$. As a function of $s=\sin \eta$, $H_*$ is convex from zero to $\pi/2-1$. Its second derivative on $(0,1)$ is $(\arccos s-s\sqrt{1-s^2})/(1-s^2)^{3/2}\ge0$.

To the middle crossing $M(v)$ assign the point $(0,z)$ where
$$
 d_o=v-h,\quad d_i=W-h-v,\qquad
 z=\min\{-b+(d_o-\tau)_+,\ b+(d_i-\tau)_+,\ 2.7\}.                  \tag{5}
$$
The point agrees for both arms since reflecting the line preserves $\eta$. We show that the cost from the crossing to each rim endpoint $X$ pays
$$
                 |e\cdot(X-(0,z))|+\lambda(\phi_X).                 \tag{6}
$$
The triangle inequality will then give (1) for the pair, even at independent clocks. No simultaneous assignment for distinct projection lines is needed.

### The product case

For $I(l)$ with $l\ge P$ we have the side lower bound $Z(l,d_i)$. For $O(l)$ with $l\ge P$ it is $Z(l,d_o)$ when the selected turn maximum $q\le H$. We prove that either product cost suffices. The target perimeter arc starts at $(0,z_*)$ with $z_*=\pm b$ on the respective side and has length $l$. Its tangent from the middle has angle increasing weakly from zero to some $\alpha\le F$, with speed at most one. This includes $O(l)$ after changing onto the cap. Write $C=X-(0,z_*)$ and $\delta=z-z_*$.

The arc length alone pays the one-end cost for $C$ if $l\ge\phi_X$. For the exceptional $P\le l<\phi_X\le\pi/2$, every tangent has projected speed in absolute value below $.04$ since its angle differs from the last by at most $\pi/2-P$. Thus $l$ still suffices. When $\delta<0$ the point is inner. Then $\sigma=-\delta\le2b$ and $d_i\ge U-2b-.571+\sigma>4+\sigma$. Consequently $Z(l,d_i)\ge l+\sigma$ by $l\le M_i$.

It remains to handle $\delta>0$, when $\delta\sin \eta\le d_j\sin \eta-H_*(\eta)$ for side $j$. The orientation of $e$ with nonnegative second component already works since the shift helps. With negative second component and positive first component, set $\ell=\min(\alpha,\pi/2-\eta)$. The angular price at the end is at most
$$
        \lambda(\eta)+\int_0^\ell (1-\cos(\eta+s))\,ds .
$$
The projected speed on the arc is at most $\cos \eta$, since $2u+\alpha<2\pi$. During its first $\ell$ radians of turning the excess deficit over $1-\cos \eta$ pays at least $\int_0^\ell(\cos \eta-\cos(\eta+s))\,ds$, by the angular speed bound. This gives
$$
       C\cdot e+\lambda(\phi_X)\le l\cos \eta+
         \ell(1-\cos \eta)+\lambda(\eta)\le l\cos \eta+H_*(\eta).
$$
If the first component is nonpositive then $C\cdot e\le0$ since both coordinates of $C$ are nonnegative. Also $P\cos \eta+H_*(\eta)\ge\pi/2-1$ by differentiation and the two endpoint values. The same last inequality follows. Adding the shift and applying Cauchy proves (6).

### Remaining outer and cap costs

For $O(m)$ and $q\ge H$ use (2) with the two lengths $(m-P-RF)_+,P$, angle $\min(F,(m-P)/R)$ and endpoints $h,v$. Include the two product bounds in Section 4 of the arm calculation, with the identical clamping and splitting rules. The routine `box` verifies (6) directly and at $m=T$ checks also the larger terminal allowance
$$
 \max_{\zeta\in\{z_0,\max(-b,z_0-.571)\}}
     |E(G)-(0,\zeta)| + b+\pi/2-1 ,
 \qquad z_0=\min(2.7,-b+d_o,b+d_i).
$$
Here $E$ is the endpoint of the planar axis. The allowance pays (6) for every $C(u)$ because $z$ is between the listed extremes. The bound by $|E(G)-(0,\zeta)|+b$ for the ordinary cap chord, including the migrated inner labels, was proved in Section 3 of the changed input. The allowance is less than $10.30<T$, so the $q\le H$ case at $T$ is also covered. A path from $M$ to $C(u)$ through $V_o$ can be completed to $O(T)$ at no extra cost by the radial projection. Through $V_i$ use
$$
                   Z(M_i,(d_i-Q+u)_+)+Q-u.                         \tag{7}
$$
This is the eighth check in `direct`, comparing against (6) at both extremes of $\zeta$. Convexity covers the whole interval of shifts.

Finally a wall label can use a cap transfer on the way to $M$. For $I$ this costs at least $M_i+Q$ while (6) is bounded by $M_i+2b+.571$. For $O(m)$ with $m<1.83$ the same cost suffices by $1.83+b+2.7+.571<M_i+Q$. Otherwise (3) pays $T-m$. For a transfer from $V_o$ across to $V_i$ and then to $M$ the remaining lower bound is
$$
            Q+Z(M_i,(U/2-d_o)_+)
$$
since the inner contact has $j\le U/2$. This pays the terminal allowance at $T$. Indeed split $d_o$ at $.8,1.1,1.4$. The four successive lower bounds are $10.307,10.208,10.120,9.858$, while the allowance has upper bounds $10.290,10.156,9.987,9.826$, respectively. Substitute the smaller shift in the allowance using $E_1(G)<7.02593$, $4.14795<E_2(G)<4.14796$, as obtained directly by the trigonometric bounds below. In the final interval the smaller shift is at least $1.4-b-.571$. Since the allowance already includes the maximum possible penalty $\pi/2-1$, the extra $T-m$ covers all movement along the target perimeter back to $m$. For the opposite order, reaching $V_i$ from $O$ costs at least $U/2$ by transverse projection, so $U/2+Q+M_i>13.15>S+b+2.7+.571$ suffices.

This proves (6) and hence (1) for all the initial paths.

## 5. Verification of the compact calculations

Here are details of the enclosures. For a function with second derivative at least $-K$, its maximum between samples at spacing $d$ is at most the larger endpoint value plus $Kd^2/8$. This also holds for a maximum of such functions by convexity after adding $Kx^2/2$.

The routine `direct` uses $\pi/64$ spacing for the line of projection, with each marked normal line added explicitly. Between these cusp directions the angular $\lambda$ terms are convex. Thus the angular allowance uses $K$ equal to the chord length. The absolute projection is the larger of two functions with that same bound. The per-label speed is at most one in each of position and normal angle. The speed bounds in $t$ are $5.147$ and $2.01$ by the perimeter formulas in the changed input. The initial lower bounds are 1-Lipschitz per label before adding $J$, including the expressions with $\Delta$ because its derivative lies in $[-1,0]$ wherever defined. The program charges the sum of half widths times $3.13,3.18,14.32$ in the two labels and $t$, using $2,3.18,7.16$ in the last row with the middle point. It bisects the largest charged interval until the remaining gap exceeds $.002$.

For `outerProfile`, write $e=(\cos\theta,\sin\theta)$ with $0\le\theta\le\pi$, $s=\sin\theta$, $\eta=\min(\theta,\pi-\theta)$, $z_c=\min(-b+d_o,b+d_i)$. Use $z_b=-b$ if the first term in $z_c$ wins and $b$ otherwise. Formula (5) gives $z=\min(2.7,\max(z_b,z_c-\tau))$, since the losing term has $d_j>\tau$. Put $P_\pm=\pm X\cdot e+\lambda(\phi_X)$. An upper bound for (6) is the maximum of
$$
 P_+-2.7s,\quad P_-+z_b s,\quad
 P_+-z_c s+H_*(\eta),\quad P_-+z_c s-H_*(\eta).
$$
The last two are affine in $z_c$, so one may interpolate the maximum of those two families from above on any grid of shifts. The program uses 128 intervals on $[-b,U/2]$. It uses $\pi/128$ spacing in $\theta$ and the extra normal line, with $K=17$ since $|X-(0,\zeta)|<13.1$ over the shifts, and $|H_*''|\le1+\pi/2$. The even reflection of $H_*$ at $\pi/2$ has matching first derivative.

For the clock use 96 intervals with the two transitions $(m-P-D)/b,(m-S)/b$ added if in range. At an intermediate clock transport the chosen $\theta$ with the target tangent angle $\alpha$ of $O(m)$, so $\phi_X$ stays constant. If the transported angle hits $0$ or $\pi$, terminate that interpolation interval there. The price at a horizontal direction is bounded by the sampled horizontal price at $G$ by Section 4 of the changed input. On each smooth piece $|\alpha'|\le1$, $|\alpha''|\le .5$ by the formula on the bend, $\alpha=t$ on the terminal straight and constant angle on the cap. Also $|X''|\le8$. Indeed the bend contribution is bounded by $1.5D/2$ by integrating the absolute first derivative of the angle in arclength, since the second angular derivative has absolute value at most half the first. A terminal straight adds at most $L+b$ including the speed jump of the integrand at its moving lower endpoint. The cap uses $|E''|\le D/3+L$. Thus the transported second derivative is bounded below by $-46$ since
$$
     8+2(5.147)+1.5(13.1)+1+\pi/2+.5(\pi/2)<46 .
$$
This proves the two interpolation allowances used in `outerProfile`. For an entire box, add twice the half width in $m$ and once the half width in $v$ to its midpoint upper bound. These Lipschitz constants hold for the true maximum by (5), even at a change of $z_b$. The terminal allowance for $T$ uses only the $v$ half width.

For (2) and the other turn estimates use 4096 equal steps in $v$ on $[h,W-h]$. The `box` lower bounds and their minimizations are exactly the ones described for (7) in the arm calculation. In each transverse box $[q_0,q_1]$ use $p$ a listed fraction of $\rho(q_1)$, take right sums for the primitive to $q_1$, subtract its value at $q_0$, and allow the whole interval of straight endpoints in each leg. The primitive difference is nonpositive for $w>q_0$, which also gives a lower bound on the true leg for allowed $w$ there. Use smaller lengths and angles, larger $q$ in $\rho$, smaller $q$ in transverse costs, and subtract a full grid step for each minimization over the joining point. Convexity of the piecewise linear primitive permits the binary search with checked neighbors.

The routine `first` uses one transverse interval at a time. For the second test use the primitive to $q_0$ with $p=\rho(q_0)$ and subtract $1.93(R-\rho(q_1))$, valid by monotonicity. For (4) the routine `stiffen` uses $p/r$ from $.87,.82,.915,.899,.86$ and the primitive to $W-h$. The subtraction at the lower endpoint of $q$ uses the same right sum. For an intermediate $w>q_0$ this subtraction could make the oriented integral too negative, which is safe since the actual $w$ is at most $q$. The $u$ endpoint of the joining interval is rounded upwards. In the first length lower bound take $l$ small, $u$ large, $q$ small in the transverse term and large in the radius. In the last leg use small $a$, large $q$. The target uses upper $l,a$ and lower $u$. Bisect all three active variables together, with the same 4096 subdivisions available for each, until the gap exceeds $.003$ or no extra term is required.

Binary64 allowances follow Section 6 of the arm calculation. Angles passed to the trigonometric polynomials are again in $[0,5.17]$ up to last-bit roundoff, denominators in the position formulas are at least $.90$, and individual sine and cosine errors below $10^{-10}$ suffice. The angular price uses distance to $\pi\mathbb Z$ and absolute scalar products, with no inverse trigonometric evaluation. For the normal sample the branches at a horizontal normal also occur among the horizontal samples. The clock transitions are continuous. A possible change to the larger value of $z_b$ near its tie is safe. The squared residual of each root is checked on every evaluation. Thus $10^{-4}$ allows for the compact algebraic and angular evaluations, including interpolation. The primitive uses the same slope-error bound $3.3\cdot10^{-5}$ and running maximum of slopes as in that earlier calculation, since $r>1$. Leg lengths on the active grids are either zero or at least $L/4096$ when they are variable, with nonzero transverse grid steps above that amount. The same neighbor and summation bounds give total error below $.0012$ in any lower bound with up to four primitive evaluations, including the auxiliary product-bound branch. The error budgets fit the strict gaps.

Run the linked JavaScript without arguments. The result in V8 was

```
{"walls":[31876,14245,10323],"extra":[[71865,3001],[185825,3000]],"checks":[[15047,2052,65816,28],[6229,2012,95621,23],[22131,2003,61194,24],[29819,2009,78867,24],[7879,2085,486503,18],[5487,2102,121189,23],[2663,2345,232240,18],[31693,2000,22434,29]],"boxes":151171,"leaves":131119,"profiles":370,"packets":7752,"minimum":2000}
```

The SHA-256 with the final LF is `7869146e09961a8164ab03f5aeeea685967a18cb4cffc331a224cadd00129f76`. The three `walls` gaps are for the constant loss, the primitive and the extended outer pair. The `extra` entries give visits and minimum retained gap. The `checks` rows give visits, minimum retained gap, minimum midpoint gap after the angular allowance and maximum depth. The other counters concern the outer-to-middle test and shared primitive tables. All reported gaps are multiplied by $10^6$ and rounded down.

Finally apply the smoothing and registration of the changed input. In the compactness argument for the limiting inequality, pass to a convergent sequence of projection directions as well as endpoint labels and clock pairs. At $s=\pi$ the limiting perimeter arc already pays (1) by integration. This gives the stated arbitrarily small additive loss, also for equal-height labels and spatial directions. Only the band and the initial distances on the closed carrier enter this statement.
