# Resetting the asymptotic directions to control the full movie with a fixed entrance

**Proved.** In the geometry of the [tilted negative belt](./R940-a-moving-noncharacteristic-belt-forces-both-displacements-under-any-isometric-return.md) fix **any finite list of distinct angular stations**. One can first design a new smooth incoming movie on the very same intrinsic annulus, possibly narrower, with the following properties.

* At every chosen station on the central seam the position and frame of the original movie are unchanged, at **every** time. The new normal differential there can be taken to have entries
$$
             a=1,\qquad b=.2(t-1/2),\qquad c=b^2-.94 .
$$
* Fix this entire incoming movie. On a sufficiently short strip beyond it, **one** change of metric, independent of time and supported strictly inside the strip, allows arbitrary sufficiently small independent prescriptions of the exit positions and full oriented frames at these stations, for the **whole interval $[0,1]$ simultaneously**. Take prescriptions close in $C^{440}$ of time. All prescriptions are exact.
* Both the prepared and the controlled belts can be kept in closed embedded torus movies with initial diameter below $2.625$, reach above $.263$ and simultaneous marked displacement above $.89$ and positive image displacement. Only the belt has a common metric. One can leave an extra nontrivial open patch of the original central movie untouched.

The preparation is made before giving the prescriptions. In particular this result does not claim arbitrary-time control for the *unmodified* incoming frame functions. Earlier [whole-path control](./R940-actual-nonlinear-control-of-continuous-pose-paths-on-the-moving-negative-belt.md) used short time intervals around suitable angular marks. The new construction removes the time restriction and the angular choice restriction together. This still leaves a positive-width physical return to be solved, including traces **between** the stations.

## Changing a full second form at a material point

On $v=0$ the metric is orthonormal in the seam coordinates $s,v$, and $K=-.94$. Orient as in the tilted belt and let
$$
             S(a,b)=\begin{pmatrix}a&b\\ b&(b^2-.94)/a\end{pmatrix}.
$$
The old data satisfy $a>.31$ and $\|S\|<3.36$. Straight interpolation of the pair $(a,b)$ to the new values stays in
$$
             a>.30,\qquad \|S(a,b)\|<3.4 .
$$
Indeed in $a>.30$ the condition for $C=3.4$ is just $a<C$ and $b^2<(C-a)(a+.94/C)$ by the two determinant tests. The negative-side determinant has positive terms $(C+a)(C-.94/a)+Cb^2/a$. This is a convex allowed region. The same control of the matrix holds on a sufficiently small neighborhood of each interpolation segment uniformly in time, with an arbitrarily small enlargement of the bound.

We show that any sufficiently small step on each segment can be made with the size threshold **independent of the previously attained width and high derivatives**. This matters because those widths can decrease very fast. All constructions below are uniform on the compact time interval. In particular the endpoint corrections in the proof use a right inverse at each time, and may vary with time. They change the immersion, not the intrinsic metric.

For one station use $s=0$ locally and call the old map $X$ for this step. Start inside its exact belt, with $\|S\|<3.41$ on a rectangle around the station and seam metric as above. Such a rectangle exists by continuity. It can be made as small as needed at each step. Throughout it keep the metric within $.01$ in operator norm of the identity. On the seam prescribe a change in $(a,b)$ of size at most $\delta$ times a fixed smooth cutoff in $s/h$, supported in $|s|<h$, identically one near zero. Here $\delta$ is the step bound and $h$ can be taken arbitrarily small after the rectangle is given. Integrate the seam frame system from the unchanged position and frame at zero, in both directions,
$$
 P_s=T,\quad T_s=-.95 W-a n,\quad W_s=.95T-bn,\quad n_s=aT+bW .
$$
Here $W=X_v$ at the seam. On each side restore the original position and frame before the edge of the rectangle. Use two fixed disjoint correction intervals, one on each side, strictly inside the rectangle and away from zero. The [six independent gap columns](./R940-exact-full-time-attachment-on-arbitrarily-many-open-arcs-of-one-negative-annulus.md) apply also with reversed integration direction. Their inverses are bounded for this fixed step since $a$ stays positive. The mismatch to be corrected has size $O(\delta h)$ by integration. The implicit function theorem gives smooth corrections of size $O_{\rm old}(\delta h)$ through any fixed number of spatial derivatives. Subscripts allow dependence on this step's old neighborhood and its data. In particular we may require these corrections in $C^2$ to be at most $\delta$ by taking $h$ small. They have no effect near the chosen station. The resulting closed seam carries the same metric data and has $a$ uniformly positive.

Use the strictly hyperbolic transverse continuation of that same argument on both sides of the seam. Smooth data give a smooth common-metric immersion on a smaller positive width, with no requirement about the dependence of this width on $h$. Where the seam data are unchanged on an interval, so is the solution on a narrower two-dimensional neighborhood of every compact subinterval. We next explain how to use this immersion in the thick closed movie.

## An extension estimate independent of the previous width

The main point is that an order-one change to the seam curvature can be spread over finitely many small steps. Only the core of a preceding step, where the new exact shape is known, needs to receive the next one. We must avoid any cost proportional to the inverse width of the new hyperbolic continuation times the endpoint mismatch.

Take the preceding rectangle to be $|s|,|v|<L$ with $L<1$. Finish restoring the seam before $|s|=L/2$. Write $p,w,d$ for the changes along it of position, transverse derivative, and second transverse derivative. The last of these is the change of $-c n$ by the common metric and the normal convention, since the $v$ curves of the metric are geodesics. Let $\rho=(h^2+s^2)^{1/2}$. For $j=0,1,2$ one has
$$
 |\partial_s^j p|\le C\delta\rho^{2-j},\qquad
 |\partial_s^j w|\le C\delta\rho^{1-j},\qquad
 |\partial_s^j d|\le C\delta\rho^{-j},                         \tag{1}
$$
with an absolute $C$ for the chosen cutoff and the above fixed ranges, provided $h$ is sufficiently small depending on the old data.

For detail, in $|s|\le h$ the frame difference is $O(\delta |s|)$ and the position difference $O(\delta |s|^2)$. Work in $s/h$. The original functions $a,b$ have bounded rescaled derivatives through order two with absolute bounds by first choosing $h$ small. Their changes have rescaled derivatives $O(\delta)$. The smooth function $(b^2-.94)/a$ has the same difference bounds. The frame equations have the factor $h$ in this variable, giving rescaled frame differences $O(h\delta)$ with two derivatives and position differences $O(h^2\delta)$ with two derivatives. Between this core and the correction intervals the two frames and positions are related by a constant rigid motion, whose rotation differs from the identity by $O(\delta h)$. Thus $p'=O(\delta h)$, $p=O(\delta h|s|)$ and $p'',w,w',d=O(\delta h)$ there, with the higher derivatives $w'',d',d''$ of higher data bounded by $O_{\rm old}(\delta h)$. Such higher bounds are at most $\delta$ after decreasing $h$. On and beyond the correction intervals the same old-dependent $O_{\rm old}(\delta h)$ bounds for all quantities suffice since $|s|$ there is bounded below by a fixed positive number for this step. This proves (1). All the differences vanish outside the restoration.

Let $\zeta$ be one smooth cutoff, one near zero and zero for $|v/\rho|\ge1/2$. First add to the old closed movie the ambient field
$$
                 \zeta(v/\rho)\,(p(s)+vw(s)+v^2 d(s)/2).             \tag{2}
$$
It is supported in the rectangle. Derivatives of order one and two of the cutoff are bounded by $C/\rho,C/\rho^2$ on its support. Formula (1) gives a second derivative change $O(\delta)$ with an absolute constant. The field tends to zero in $C^1$ as $h\to0$ at the fixed step: near zero use bounds $C\delta\rho^2,C\delta\rho$, and off zero all the data changes tend to zero with their derivatives. In particular no uniformity of high derivatives in the previous widths is needed.

The new auxiliary map now agrees in the whole spatial two-jet at $v=0$ with the exact continuation. For this fixed $h$, replace it by the latter in $|v|<\lambda$ with a smooth transition at $|v|$ between $\lambda$ and $2\lambda$, inside the existence strip. The change tends to zero in $C^2$ as $\lambda\to0$ by the vanishing two-jet and Taylor's formula. Outside the rectangle use uniqueness on the unchanged angular collars to leave the rest of the old movie unchanged. This is possible by keeping a gap between the restoration intervals and the edge. The new exact annulus includes the entire seam and has positive width uniform in time.

On the support of (2) the original spatial first derivatives have a uniform lower singular value bound, and the second derivatives an absolute bound from the metric connection and the curvature window. Thus there is an **absolute** step threshold for which the principal norms on the changed part stay below $3.6$, after taking the last transition sufficiently thin. There is no accumulation of this allowance: before the next step shrink its rectangle into the newly exact strip where the center has precisely the next interpolated shape of norm below $3.4$. This gives the starting bound $3.41$ on a neighborhood once again. The finite number of steps may consequently be chosen before starting. Use disjoint rectangles for distinct stations. The untouched portion of the original tilted construction can be chosen with principal norms at most $1/.267+o(1)<3.76$. All maps can be kept arbitrarily close to the original one in $C^1$ by choosing the successive widths small. Hence they are embedded with reach above $.263$. Indeed separated pairs have strict uniform normal-chord slack in the original compact movie, while for coalescing pairs the uniform curvature bound below $1/.263$ gives the same conclusion on small graphs with slopes tending to zero, as in the original proof. This argument can also be applied to a sequence of increasingly close choices. The strict diameter and both displacement inequalities persist by uniform convergence. The rectangles may avoid some other open arc.

This proves the preparation claim with arbitrarily thin but fixed positive exact width. In particular arbitrarily high spatial derivatives in the narrow transitions do not enter the curvature budget of the next step.

## A single fixed input for the whole time interval

Use $v=0$ as the incoming seam and keep the prepared annulus on its negative side unchanged. At **each** chosen station the two actual entrance slopes are now
$$
              m_\pm(t)=-.2(t-1/2)\pm\sqrt{.94}.
$$
They have derivative $-.2$ and disjoint compact ranges even after a small extension of time. This is exactly the hypothesis of the [bounded inverse for the two directions](./R940-a-bounded-linear-right-inverse-for-continuous-position-and-frame-traces-in-a-moving-negative-belt.md), now on $[0,1]$. The continuation and inverse estimates in the nonlinear result linked above use only the smooth background on a fixed strip, the strict negative curvature, positive $a$, this slope separation and nondegeneracy, and uniform finite derivative bounds at the chosen background. All hold after fixing the preparation. In particular the ray coordinates use the new slopes and the new actual characteristics. Take $\epsilon$ small after all preceding choices. The domains of dependence of the selected exits stay separate, and one obtains one log conformal control supported in $\epsilon/4<v<3\epsilon/4$, with the original intrinsic metric on both outer neighborhoods. All angular stations are controlled simultaneously. The solution agrees with the prepared movie near the entrance by uniqueness. The perturbation is arbitrarily small in $C^2$ for sufficiently small data. Use the unchanged continuation for a short fixed width beyond the exit with the new Cauchy data and the original intrinsic metric, then blend back on the auxiliary carrier, exactly as in the nonlinear proof. This last operation has a fixed available width after preparation. Finite propagation also keeps a smaller open piece of the reserved original arc unchanged. This establishes the stated whole-time control.
