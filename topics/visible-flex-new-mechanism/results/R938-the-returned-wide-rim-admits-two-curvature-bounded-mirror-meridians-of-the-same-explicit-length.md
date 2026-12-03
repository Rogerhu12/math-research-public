# A common physical length for the two mirror meridians of the returned wide disk

**分类**　已证有条件结果；含原始回执的有限端数据应用。全桥未完成。

On the integrated wide disk use material radius $P=.55$, pole height $H=1.218$, and the original registered shoulder. The two planar mirror curves can both have physical arclength $.885$, positive vertical tangent, and absolute curvature strictly less than $4$. This statement uses the registered finite endpoints. The construction persists on an open neighborhood of their data. A rigorous continuous comparison of the shoulder endpoints with this neighborhood, the intervening full latitudes, their common metric, and the global normal tube are separate questions.

## The attainable lengths with fixed endpoints and tangents

Use coordinates (outward horizontal radius, upward height) in one mirror plane. The arclength tangent is $e(\theta)=(\sin\theta,\cos\theta)$ with $-\pi/2<\theta<\pi/2$. The supplied data are the displacement $q$ and the two angles $\theta_0,\theta_1$. Fix a curvature bound $b>0$. Select $m\le\min(\theta_0,\theta_1)$ and $M\ge\max(\theta_0,\theta_1)$ strictly inside this angle range. Choose one of the orders in which the minimum and maximum are attained. Start from the list of angles $t_i=(\theta_0,m,M,\theta_1)$ or $(\theta_0,M,m,\theta_1)$. Define
\[
 l_b=b^{-1}\sum_i|t_{i+1}-t_i|,\qquad
 q_b=b^{-1}\sum_i\int_{\min(t_i,t_{i+1})}^{\max(t_i,t_{i+1})}e(\theta)\,d\theta .
\]
The integrals have primitive $(-\cos\theta,\sin\theta)$. With $U=q-q_b$, $\mu=(M+m)/2$ and $h=(M-m)/2$, the full interval of attainable lengths in this order is
\[
 \boxed{\quad l_b+|U|\ \le L\ \le\ l_b+\frac{U\cdot e(\mu)}{\cos h}.\quad}                  \tag{1}
\]
An inverted interval is empty. For $m=M$, the tangent is constant and the condition reduces to a straight segment. Here admissible curves have Lipschitz continuous unit tangent, with $|\theta'|\le b$ almost everywhere.

Indeed, before the first selected extreme, between the selected extremes, and after the second extreme, angular occupation measure dominates $d\theta/b$ along the corresponding interval. For every nonnegative continuous test function $f$ and a portion of the path joining angles $a,d$, this follows by integrating $f(\theta)|\theta'|/b$ and applying the fundamental theorem to a primitive of $f$. Thus there remains a positive measure of mass $L-l_b$ on $[m,M]$, with vector moment $U$. The convex hull of the unit arc is the intersection of the closed unit disk with the half-plane $v\cdot e(\mu)\ge\cos h$. These are exactly (1), also when the remaining mass is zero. Conversely, run the listed arcs at angular speed $b$ in their prescribed directions. Pause at at most three angles for the durations in a positive atomic representation of the remaining moment. This provides a single spatial curve with the exact data. The union over the two extrema and their order exhausts all strict upward curves.

When (1) is strict, take the three headings $m,\arg_{\rm vert}U,M$, where $\arg_{\rm vert}$ measures from upward towards outward. The ray through $U$ meets the chord $[e(m),e(M)]$ and the unit arc. Interpolating along this ray writes $U/(L-l_b)$ as a strictly positive combination of the three headings. All are visited by the arc itinerary. This gives an implementable degree-three linear system for the dwell lengths, with columns $(1,e(\theta))$. Its determinant is nonzero since three different points of a circle are not collinear.

## A smooth pair for the returned registered data

The official return for run 47224463106, job 144674968415, lists the following data in the order $(q_x,q_z,\sin\theta_0,\sin\theta_1)$. They come from the same height, pole, shoulder, and $P=.55$ wide rim.

| Mirror | Outward displacement | Height gain | Initial sine | Final sine |
|---|---:|---:|---:|---:|
| long waist axis | $-.5734129913248074$ | $.635132709735954$ | $.013695965297125025$ | $-.7746874536313452$ |
| short waist axis | $.17946872692054966$ | $.6773722708509669$ | $.3564562466676526$ | $-.8257747876967374$ |

Take $b=3.95$. On the long axis go straight through the angle range from $\theta_0=M$ down to $\theta_1=m$. On the short axis rise to $M=\arcsin(.84)$ and then descend to $m=\theta_1$. These choices include all values in both angular supports and do not add a reversal to the long axis.

For reproducible conservative comparisons, all four supplied numbers on each row may first be enlarged by $10^{-6}$ in both directions. On the long axis $\theta_0\in(.013,.014)$, $\theta_1\in(-.888,-.885)$, $\cos\theta_1\in(.631,.634)$. Hence $l_b\in(.2273,.2284)$, $|U_x|\in(.4798,.4809)$ and $U_z\in(.4352,.4360)$. We have $\sin(-\mu)>.421$, $\cos\mu>.905$, and $\cos h<.902$. The lower endpoint of (1) is below $.879$ and the upper is above $.887$. On the short axis $\theta_0\in(.363,.366)$, $m\in(-.974,-.970)$, $M\in(.995,.999)$. This gives $l_b\in(.656,.661)$, $U_x\in(.073,.077)$, $U_z\in(.1327,.1336)$, $\mu\in(.010,.015)$ and $\cos h<.557$. The lower endpoint is below $.817$ and the upper above $.894$. The displayed trigonometric comparisons follow by bounding sine and cosine by consecutive alternating Taylor sums through powers 9 and 10 on $[0,1]$ (and by sign on $[-1,0]$). Thus both intervals contain all of $[.880,.886]$ in their interior. At $L=.885$ all three dwell times are strictly positive on each axis and the vertical unit tangent exceeds $.54$ along both curves.

For a smooth construction, round the turns of the angle law in arclength. A monotone connector changing angle by $\Delta>0$ can have smooth speed between $0$ and $b$, zero on endpoint neighborhoods, with total time $\Delta/b+o(1)$. For example, smoothly ramp the speed up to $b$ and down from $b$ on two short fixed end intervals and adjust the length of the central constant-speed segment to preserve the angle. Subdivide a turning interval at the interior dwell heading first. Each heading and the exact two endpoints of the angle law are preserved, while its total length and vector integrals change by $o(1)$. Recompute the three dwell lengths using the same invertible matrix. Positivity survives and restores all three targets *exactly*. To keep prescribed physical $C^2$ donor germs with $|\kappa|<4$ at both ends, retain arbitrarily short true end portions and turn off their angular velocity on small additional arcs with $|\theta'|<4$; fit the just-constructed middle to the resulting data. Equivalently one can insert small endpoint angle transitions before the fixed dwell sections. The strict interval and determinant conditions are open. This yields shared arclength, the two registered positions and tangents, and the donor curvature on both sides of each seam. A registered donor on a mirror plane has a normal curvature bounded by its full shape-operator norm, as required here.

The admissible pair provides physical mirror data for interpolating the angular tangent field across the bridge. It does not impose common transverse speed on other material generators or verify the true ordered-ball inequalities there. The $P=.75$ obstruction in the same return concerns one monotone mirror already at the displacement level; the two curves above use the genuinely shorter retained disk on the same recovered ruled surface.

[True expanded disk and its material registration](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md) · [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47224463106)
