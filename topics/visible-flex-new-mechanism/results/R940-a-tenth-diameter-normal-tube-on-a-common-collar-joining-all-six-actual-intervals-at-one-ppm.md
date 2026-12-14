# A tenth-diameter normal tube on a common collar joining all six actual intervals at one ppm

**Proved.** Use the true $C^2$ sphere maps of the [six moving intervals](./R940-six-true-moving-intervals-at-all-five-spheres-share-one-ppm-and-the-entire-tube.md) and the same single smooth comparison $g$ as in the [unequal-speed quartic construction](./R940-a-single-quartic-for-unequal-end-speeds-on-every-corrected-waist-and-the-same-metric.md). The intervals can all be joined on a fixed positive-width collar of the waist, by curves of $C^2$ positions polynomial in time of degree at most four per piece. On this entire collar throughout the motion,
$$
    (1-10^{-6})g<X_t^*e<(1+10^{-6})g,
$$
and the full normal map
$$
    (p,\lambda)\longmapsto X_t(p)+\lambda N_t(p),
           \qquad |\lambda|\le R=.298653>.1D_0
$$
is one-to-one with nonsingular differential. All the original intervals keep the original maps on **both complete disks**. On the connectors the estimate is only for the collar. In particular there is no assertion of separation from the remote caps of a connector.

## Prescribed jets along the waist

Write $r=.298654$ and $C(\theta)=\sqrt{g_{\theta\theta}(\theta,0)}$. At each of the five centers $i$ use the actual waist $W_i$ with tangent $T_i=W'_i$, speed $c_i$, and tangent angle $\beta_i$. The transverse derivative in signed latitude is vertical with positive speed $l_i$. The transverse second derivative is a horizontal vector $Z_i$. Both $l_i$ and $Z_i$ are $C^2$ in longitude by the tensor splines and the smooth initial functions. The horizontal normal is $n=(b,-a)/|T|$ for $T=(a,b)$. Since the mixed derivative is vertical, the two principal curvature magnitudes along the waist are
$$
       |\beta_i'|/c_i,\qquad |Z_i\cdot n|/l_i^2 .
$$
Both are strictly below $1/r$ by the original two-sign test.

For a transition $i$ to $j$ use five pieces. All primitives are centered and all operations preserve the mirrors and half-turn antisymmetry.

1. With $W_i,l_i$ fixed, interpolate $Z_i$ linearly to zero.
2. With $Z=0$ and $l=l_i$, change tangent speed from $c_i$ to $C$ linearly at fixed $\beta_i$.
3. Use the [fixed-speed polynomial](./R940-the-sharp-angle-of-a-polynomial-material-tangent-and-a-single-quartic-on-the-actual-waist.md) of degree four on $[-1,1]$ with endpoint tangents $C\exp(i\beta_i),C\exp(i\beta_j)$. In this formula $C$ is evaluated at the current material label. Linearly interpolate $l_i$ to $l_j$ and keep $Z=0$.
4. Return to the actual speed $c_j$ at $\beta_j$ with $l=l_j,Z=0$.
5. Restore $Z_j$ linearly with $W_j,l_j$ fixed.

Each pair of tangent directions lies in a common open half-plane with angular gap below $\pi/2$ by the [ten-pair calculation](./R940-a-single-quartic-for-unequal-end-speeds-on-every-corrected-waist-and-the-same-metric.md). The signed gap is therefore a well-defined $C^1$ function. The implicit polynomial parameters are $C^1$ by strict positivity of the phase derivative in the construction. This gives $C^2$ primitives directly.

The full metric inequality at the waist follows from $g_{\theta v}=0$, the speed intervals, and the quartic squared-speed error below $.633$ ppm. During the central piece the derivative of the new tangent angle with longitude is a convex combination of $\beta_i',\beta_j'$ by the [phase derivative identity](./R940-the-single-quartic-waist-is-strictly-convex-and-refines-at-fixed-metric-to-the-exact-angle-interpolation.md). That identity has no dependence on positivity of the endpoint derivatives, since the proof uses just the angular gap and the roots of the factor. Both during this piece and on the linear speed changes we thus have
$$
 \frac{|\beta'|}{|T|} \le
 \frac1r\sqrt{\frac{1+10^{-6}}{1-10^{-6}}}<\frac1R.
$$
The transverse curvature vanishes on these three pieces and both endpoint flattenings retain the required bounds.

## Checking global injectivity at waist points

The velocity direction stays between the endpoint directions. The same projection and integrated lower bounds of the ten-pair calculation apply. In the first quadrant $b-a>0$ everywhere. Until the certified cut end $b>0$, and from the cut to the end of the quadrant $y>.307$. From the opposite end the corresponding facts hold for $-a$ and $x$.

Every planar offset $W+\lambda n$, $|\lambda|\le R$, has tangent a positive scalar multiple of $T$ by the curvature estimate. In the open quadrant its second coordinate starts at zero and is positive up to the cut, then exceeds $.307-R$. From the opposite end the first coordinate is positive in the same way. Each offset is thus a graph over the coordinate $y-x$ in that quadrant. Writing the original two intercepts as $X,Y$, the new projection interval is $[-X-\lambda,Y+\lambda]$, increasing with $\lambda$. On this graph the derivative of $x+y$ with $\lambda$ at fixed $y-x$ is
$$
 n_x+n_y-\frac{a+b}{b-a}(n_y-n_x)
       =\frac{2|T|}{b-a}>0 .
$$
The nesting allows comparison over the whole intervening offset interval. Hence the different offsets do not meet in a quadrant. On the axes the nonzero intercepts move strictly and distinct quadrants have disjoint interiors. This proves injectivity of the **whole** planar normal map, including across different offsets.

## Passing to a uniform collar

For each connector choose a straight interpolation $L$ of the complete endpoint sphere maps with the interpolation parameter changing linearly from zero to one on piece 3 only. Denote the current prescribed data by $W,l,Z$. The transverse first derivative of $L$ already has speed $l$. For unsigned latitude $v\in[0,1]$ use
$$
 X=L+(1-10v^3+15v^4-6v^5)(W-L|_{v=0})
       +\tfrac12 v^2(1-v)^3(Z-L_{vv}|_{v=0}).
$$
The horizontal corrections match through order two at the waist and vanish to order three at the poles. The formula gives a piecewise polynomial curve of $C^2$ maps retaining the complete endpoint maps exactly.

At the waist the normal map in the statement has invertible derivative in the two material coordinates and the offset, including at both extreme offsets, by the two strict curvature estimates. The injectivity just proved, compactness and uniform local invertibility give injectivity on a fixed collar. In detail, a sequence of coincidences on collars of widths tending to zero would have limiting material points on the waist at one limiting time. Injectivity there forces equal limiting points and offsets. The derivative of the normal map is continuous in material position, offset and time, so after multiplication by the inverse limiting derivative its spatial and offset differential is uniformly close to the identity in a convex chart. This prevents those coincidences. The strict metric estimate also persists on a uniform collar. The originals already have the full-sphere normal and metric tests with the larger radius.

One can visit each interval by excursions from its center, taking both choices at $18$, in the order $0,9,18,27,36$. Start at $F_0$ and visit a noncentral point of the last interval. There the **complete** original endpoint surface retains the simultaneous marked and image separations. Neither the radius test nor the metric bound during the four inter-center transitions is yet proved on the remaining two disks.
