# Two nested radial waves with mixed curvature and common metric on the long bend

**Proved.** There is a change of the actual initial disk geometry of the [long bend](R940-a-long-bend-with-one-whole-stationary-side-and-only-two-unpaid-disks.md) which keeps its entire assigned portion and the [full projection comparisons for those marks](R940-all-projections-and-two-normal-prices-on-the-closed-long-bend-with-two-free-disks.md). It removes the vertical product over two long intervals on **both** walls and on both sides in height. The changes of radial position on the inner wall reach into the thin space between the original walls. In the original ideal dimensions the difference between wall spacing and two unit radii is only $.008$.

* There is an exact common open region of area greater than $128.3$, including $38.3$ additional units on the moving material. There are strips of both signs of intrinsic curvature with reciprocal changes in the two spatial curvatures. The marked band, the whole stationary side and the two disks left to complete use the same arrangement as before.
* The two waves have a fixed amplitude multiplier $0<\epsilon\le1$. With $\epsilon=1$ the peak on the outer wall moves outwards by more than $.0919$ initially and $.1537$ finally. The corresponding **increases in radius** on the inner wall exceed $.0159$ and $.0379$. There are more than $10.3$ units of common area of each of $K>.031\epsilon$ and $K<-.031\epsilon$. The signed roll test covers the full waves and their return to the original walls.
* The smooth closed spheres have $D_0<9.964$, reach strictly greater than one throughout, $\delta_{\rm mat}>3.084$ and $\delta_{\rm E}>1.611$. For all sufficiently small fixed positive multipliers one can keep also the global area form, enclosed volume and integrated mean curvature. The correction does not change the new initial shell.

This is a device for changing the initial lengths and bending the formerly straight generators while preserving earlier tests. We do not claim the complete projection tests for the **additional** elevated marks or an isometric filling of either disk.

## 1. Material and world coordinates

Use planar polar coordinates centered at the center of the moving circular bend, with $n(\theta)=(\sin\theta,-\cos\theta)$ the radial direction and $y$ the vertical world coordinate. Recall
$$
 B=2.93,\quad b=1.004,\quad F=3.65,\quad G=1.92,\quad
 D=BF,\quad H=2.69,\quad h=.24 .
$$
Put $C=D/t$ for $t$ decreasing from $F$ to $G$. With $\sigma=+,-$ write
$$
  P_\sigma=C+\sigma b,\qquad R_\sigma=B+\sigma b,\qquad
  s_\sigma=P_\sigma/R_\sigma,\qquad x=P_\sigma\theta,\quad l=\theta/t.
$$
The old vertical side on either wall is at radius $P_\sigma$ for $0\le\theta\le t$, $|y|\le H$. The two $x$ coordinates are independent arclengths along the rim from the stationary cut. Their upper bounds are $D+\sigma bt$. In particular they need not have equal increments at a given pair of stations. Both radius ratios increase, with final values in $(1.6710,1.6711)$ and $(2.3707,2.3708)$.

For the upper side use a meridian coordinate $v$ starting at height $.30$, and on each wall put
$$
\begin{array}{c|cc}
       \sigma&A_\sigma& a_\sigma\\\hline
       +&.092&2\\
       -&.016&1.6
\end{array}
$$
Define $f_\sigma(v)$ by smoothing
$$
       A_\sigma \cos^2(\pi(v-1.05)/a_\sigma)
          \ \text{ for }\ |v-1.05|\le a_\sigma/2 ,
$$
extended by zero. Use the same nonnegative smooth even convolution kernel of integral one supported on $[-.001,.001]$. Set
$$
 Y_\sigma(v)=.30+\int_0^v\sqrt{1-\epsilon^2s_\sigma^2 f_\sigma'(w)^2}\,dw,
 \qquad
 W_\sigma(Y_\sigma(v))=\epsilon s_\sigma f_\sigma(v).
$$
The two graphs are reflected in height for the lower side. Take a common angular cutoff $\chi(l)$, obtained by the same convolution from a function which rises from zero to one over $.02\le l\le.24$ by the sine squared of a linear angle from zero to $\pi/2$, stays one to $.76$ and returns symmetrically. Replace the old cylindrical walls by their radial graphs
$$
                P_\sigma+w_\sigma(l,y),\qquad
                w_\sigma(l,y)=\chi(l)W_\sigma(y).                  \tag{1}
$$
They change only material in $0<\theta<t$ and $.30<|y|<2.36$.

On $.25\le l\le .75$ the metric of (1) in $(x,v)$ is
$$
                dv^2+(1+\epsilon f_\sigma(v)/R_\sigma)^2 dx^2 .       \tag{2}
$$
Indeed the meridian speed is exactly one, and angular and meridian motions are perpendicular. Throughout the clock interval the fixed arclength intervals
$$
              3.60\le x\le9.45\quad(+),\qquad
              2.20\le x\le5.26\quad(-)
$$
are strictly within this range, by the extreme values of $D+\sigma bt$. Continue the prescription through $0\le v\le2.09$ and connect it by the unchanged vertical strip from height $.24$ to $.30$. The lower prescription is its reflection. The ends of the waves have genuine smooth product collars. The last straight portion after a wave can be shifted in height as $t$ changes, so the prescription ends inside the available open vertical wall and does not lock the former upper join.

The additional area is at least $2(2.09+.06)(5.85+3.06)>38.31$. Together with the limiting $90.0948$ lower bound on the old common area this gives room for the stated strict inequalities. The Gaussian curvature of (2) is
$$
                 K=-\frac{\epsilon f_\sigma''}{R_\sigma+\epsilon f_\sigma}.
$$
On $|v-1.05|\le a_\sigma/6$ it exceeds $.031\epsilon$. On $a_\sigma/3\le|v-1.05|\le.49 a_\sigma$ it is below $-.031\epsilon$. The cutoff of the original cosine squared does not occur in the integration windows on these intervals. Convolution multiplies the cosine in the second derivative by a factor at least $\cos(2\pi\cdot.001/1.6)$. The corresponding area lower bounds follow using the factor one in the area element and both signs of height. For example the shorter total lengths give
$$
          2(5.85\cdot2+3.06\cdot1.6)\cdot2(.49-1/3)>10.39 .
$$
At $v=1.05$ the meridian principal curvature magnitudes are $\epsilon s_\sigma|f_\sigma''|$. There is a substantial relative change in this curvature even though the peak material profile and metric are fixed. The statements about peak displacements follow by evaluating $W_\sigma$ there, allowing the same convolution factors.

## 2. Curvature and a graph for every signed layer

Use either wall and suppress the subscript. Derivatives in $x,y$ here are in true horizontal arclength $x=P\theta$ of the reference cylinder and true world height. If $A_*=\epsilon s A$, $g=\sqrt{1-(A_*\pi/a)^2}$, then
$$
    |W|\le A_*,\quad |W_y|\le A_*\pi/(ag),\qquad
    |W_{yy}|\le 2A_*(\pi/a)^2/g^4 .
$$
These follow by differentiating the inverse meridian coordinate. In particular the second derivative includes the factor $g^{-4}$. The cutoff derivatives in $x$ are bounded by $\pi/(.44\,P t)$ and $\pi^2/(2(.22\,P t)^2)$. Smoothing preserves these estimates because the unsmoothed functions and their first derivatives match at the cutoffs. Using $P t\ge12.622$ on the outer and $P t\ge7.029$ on the inner wall gives
$$
\begin{array}{c|rrrrrr}
& w & |w_x| & |w_y| & |w_{xx}| & |w_{xy}| & |w_{yy}|\\\hline
 + &.154&.088&.250&.099&.142&.857\\
 - &.038&.039&.075&.079&.077&.297
\end{array}
$$
The metric dominates $dx^2+dy^2$, since $w\ge0$. Up to sign the normal is the unit vector along $n-(w_x/(1+w/P))n'-w_y e_y$. Differentiating (1), the absolute second form coefficients are bounded respectively by
$$
       |w_{xx}|+\frac{1+w/P+2w_x^2}{P},\quad
       |w_{xy}|+\frac{|w_xw_y|}{P},\quad |w_{yy}|.
$$
For the two walls this gives entrywise bounds by
$$
   \begin{pmatrix}.369&.148\\ .148&.857\end{pmatrix},
      \qquad \begin{pmatrix}.611&.079\\ .079&.297\end{pmatrix}.
$$
Their largest eigenvalues are below $.91$. In particular the parallel maps through distance $1.001$ in either sign are regular.

For fixed signed distance $\lambda$ in this range project each parallel map to polar angle and height. This projection is a local diffeomorphism. Indeed if $N$ is the original oriented unit normal then $|N\cdot n|>.95$ from the table. Its dot product with the horizontal component of the displaced point relative to the axis is
$$
            (P+w)(N\cdot n)+\lambda(1-N_y^2).
$$
It has the original radial sign, since $P\ge1.926$. The parallel surface still has normal $N$. The vertical sides, top and bottom of the rectangle remain at their original angular and height coordinates. There is a continuous lift of the angular projection agreeing with the old angle on this boundary, since the displaced horizontal vector has positive dot product with the old radius. Thus each projection to the rectangle is globally one-to-one and onto, by boundary degree one and the fixed sign of the local degree. Equivalently apply degree both inside and outside the rectangle. The projected boundary has fixed collars.

It follows that the layers on a given wall are single radial graphs on the same rectangle, strictly nested. At fixed projected coordinates the radial speed in $\lambda$ is the reciprocal of the normal component in the new radial direction, since the velocity differs from $N$ only by a tangent. This proves injectivity throughout each full wall tube.

## 3. Separation of the walls despite the increase of inner radius

At every common $(l,y)$,
$$
                         0\le w_-(l,y)\le .28\,w_+(l,y).              \tag{3}
$$
We verify this in world height, since the two material meridian coordinates do not in general agree. For $y\ge.30$ the difference between $v_\sigma=Y_\sigma^{-1}(y)$ and $y-.30$ is nonnegative and at most
$$
     \frac{A_*^2\pi^2}{2a(1+g)}<.030 .
$$
Indeed integrate $1-Y'$ and bound the integral of the squared derivative by the corresponding one before smoothing, using Jensen. Thus $|v_+-v_-|<.030$. For the same kernel variable $\xi$ put $d=|v_- -1.05-\xi|$. If $.16\le d\le.8$, then $(d+.030)/2\le d/1.6$. The outer cosine squared is at least the inner cosine squared. For $d<.16$ the outer cosine squared exceeds $.90$. The comparison is automatic when the inner value vanishes. The scale ratio $s_-/s_+$ increases with $C$ and is less than $1.42$. Thus $.016(1.42)/(.092\cdot.90)<.28$ suffices for (3).

For a pair of points on the two walls set
$$
     \zeta^2=(y_+-y_-)^2+
        4P_+P_-\sin^2(t(l_+-l_-)/2).
$$
If $\zeta\ge2b$ their distance is already at least $2b$ by nonnegativity of both $w$ values. When $\zeta<2b$, the absolute angular difference is below $.76$. Indeed it is at most $3.65$ and the absolute sine of the half difference is at most $b/\sqrt{R_+R_-}$. Thus
$$
  2\sqrt{P_+P_-}\,|\sin(t(l_+-l_-)/2)|
       \ge .975\sqrt{D^2-b^2F^2}\,|l_+-l_-| .
$$

The outer square root $\sqrt{w_+}$ varies between these two parameter points by at most $.71\zeta$. The respective Lipschitz bounds in $y,l$ are
$$
       \frac{\sqrt{.154}\,\pi}{2\cdot .970},\qquad
       \frac{\sqrt{.154}\,\pi}{.44}.
$$
They follow from the corresponding bounds for the nonnegative square roots of the original profiles. Taking the square root after convolution preserves these constants by the reverse triangle inequality for the $L^2$ norm in the kernel variable. The inverse height change costs at most $1/.970$. Divide the second bound by $.975\sqrt{D^2-b^2F^2}$ and use the sum of squares to obtain $.71$.

Abbreviate the actual values on the two different points by $w_+,w_-$. From (3) at the inner coordinates we have
$$
             w_-\le .28(\sqrt{w_+}+.71\zeta)^2
                  \le .84w_+ +.42(.71)^2\zeta^2 .
$$
The true squared distance is at least
$$
       4b^2+4b(w_+-w_-)+\zeta^2\ge4b^2
$$
because $4b\cdot.42(.71)^2<1$. This proves that the two full normal tubes through distance $1.001$ cannot meet each other.

Nor can a new layer meet any remaining old layer. At each fixed $\lambda$ its radial extrema occur at points with horizontal radial normal, including the unchanged collar values. At an interior extremum the original normal is the same as on the parallel and is radial at the original point as well. Consequently the radial coordinate on the outer layer lies between $P_++\lambda$ and $P_++\lambda+.154$, and on the inner between $P_- -\lambda$ and $P_- -\lambda+.038$. In particular it is at least $C-(b+1.001)$. Every old layer is at radius at most $C+b+1.001$, since even the stationary arc lies in the closed disk with center the new bend center and radius $C$. A putative contact must therefore have $|\rho-C|\le b+1.001$ for its polar radius $\rho$, active angle and $|y|<H$ away from the unchanged collars. The planar normal statement of the one-sided proof gives the unique old core foot at precisely that angle, since $b+1.001<2.025$. Its height is $y$. The old layer would therefore belong to one of the two wall rectangles already treated. This proves the full signed separation. In particular the new ideal shells have reach at least $1.001$.

## 4. Initial distances, closure and smoothing

Both walls move to larger radius at fixed $\theta,y$. Therefore the map from the new initial shell to the old one obtained by forgetting $w$ on the two walls and leaving every other piece untouched is length nonincreasing. In the vertical charts this follows from
$$
   (P+w)^2d\theta^2+dy^2+dw^2\ \ge\ P^2d\theta^2+dy^2 .
$$
The map fixes all formerly prescribed physical points. Their positions and normals at **all** clocks are unchanged. The true old price result on arbitrary paths now applies to these marks, with no change at all in the limiting inequalities. This uses the initial distance on the full new shell, including both transitions of each wave.

The original initial body lies in the ball of radius $\sqrt{B^2+H^2}+b$ centered at the planar arc center at height zero. At the initial clock both changed walls stay strictly inside the same ball, since their radii are at most $R_++ .092$ and the changed heights have magnitude below $2.36$. All endpoint and stationary cap witnesses of the one-sided proof survive. In particular the increased last diameter uses the two axial endpoints at opposite heights with ball displacements along their difference. Those points of the old solid have absolute height greater than $H$ and therefore remain in the new solid. They need not maximize any support in advance. The diameter of a compact solid with interior is attained on its boundary. This proves the strict estimates with room for smoothing.

Here are details ensuring that smooth material realizations preserve **exactly** the desired open assignments.

1. Smooth the unmodified shells as in Section 4 of the one-sided construction. Keep the ideal vertical circular products exactly for $.015\le l\le .985$ through height magnitude $2.50$. This is possible by interpolating back to them with a smooth smaller cutoff on the smooth product portions, since the convergence there is in every spatial derivative uniformly in the clock. Use a vertical product interpolation at low height. Now insert (1). It has closed supports inside the exact regions. For each fixed multiplier the new shells still converge in first jets to the ideal modified shells and have uniform strict curvature margin. The preceding signed roll proof and the same separated-pair and small-slope chart argument give strict radius greater than one on smooth realizations.
2. Fix a trimmed stationary cut as before. In the low vertical product the two perimeter arclengths from the stationary meetings must give exactly $x=P_\sigma\theta$ plus fixed constants in the wave intervals. Use one small planar normal correction on **each** side in $.004<l<.010$, extended as a vertical product through a collar of the low band. Its first length variation is nonzero uniformly since the corresponding circular curvatures have fixed nonzero signs there. Correct the length to the station $l=.25$ to equal the ideal value with its constant from the trimmed part. The required change tends uniformly to zero. Since the intervening product is circular on the wave interval, all the assigned arclengths then match there. Correct the remaining total between the meetings by an additional such variation near $l=.992$ before reaching the terminal cap. The three supports are disjoint from the waves, have open buffers and are on regular arcs. All corrections can have vanishing two-derivative costs. Use the full arclength label on the low perimeter between the stationary meetings.
3. The coordinates $(x,v)$ now attach directly, with fixed material overlap, to the corrected low band. Prescribe them through $v=2.09$ and a small buffer on the stated intervals in $x$ with slightly larger open ranges. This includes both signs of height. The change from $v$ to the world height is strictly increasing. The hard regions extending into the free disks are two disjoint rectangles attached along the respective rim on each disk. The complements are again disks. Extend the prescribed material charts by the short-clock identification argument of the one-sided construction. Compact supports and open overlaps there can be used here because of the strict placement margins. The assignment is isometric for one fixed metric by (2), the product on the low band and the stationary placement on the remaining assigned side.
4. If also keeping the three integral conditions, choose the multiplier sufficiently small but fixed. In each still free disk use three normal bumps as before, for example one on each wall at absolute height $2.53$ around $l=.50$, and a third on the shoulder there, at normal angle $\pi/4$ from the outer direction. They are separated from the waves and the common areas. Curvatures there retain the original signed cylindrical and nonzero Gaussian entries. The variation matrix for area, volume and integrated mean curvature is uniformly nonsingular for small fixed supports. At zero multiplier the closed ideal carrier has all three totals constant and the two free areas constant by the one-sided proof and (2). The discrepancies relative to the actual new **initial** values thus tend uniformly to zero with the multiplier and the smoothing tolerances. Restore the area of each disk and allocate half the other two discrepancies to each disk. The implicit function theorem gives corrections small in two derivatives which are exactly zero initially. For all sufficiently small fixed multipliers the strict geometric bounds remain valid. Use relative area registration on the disks, leaving the common regions and the initial identification unchanged.

The estimates on the old labels hold with arbitrarily small loss after these operations. Indeed a sequence of violations would give, by the compactness argument of the long-bend comparison, a limiting path on the **new initial** shell violating a comparison already proved above. The integral corrections at later clocks do not move any of these assigned endpoints or their normals. For the relative chord assertion on coalescing labels the same fixed open product collars apply. The prescribed multiplier can be kept constant through this passage. No limiting claim about the error of a common metric on the two remaining disks is made.
