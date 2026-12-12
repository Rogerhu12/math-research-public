# An open region of exact spectral saturation is necessary to prevent fixed-metric descent

**Proved.** In the setting of the [fixed-metric descent theorem](./R940-thin-active-sets-cannot-arrest-the-entire-closed-motion-at-a-fixed-metric.md) for spatial $C^2$ poses and $C^1$ comparison metric, replace the area-zero hypothesis with **empty interior**, at each maximizing time separately. The same conclusion holds. In fact, if no strict descent is possible, at some maximizing time and on some open material rectangle one has either

* both eigenvalues identically $1+E,1-E$, or
* one of them identically $1+E$ or $1-E$ with a simple eigendirection whose integral curves on the rectangle map to straight lines.

In the second possibility the pose has a ruled open patch. Thus, if there is no ruled patch, there is an open set on which both $\operatorname{tr}(g^{-1}G)=2$ and $\det(g^{-1}G)=1-E^2$ exactly. A positive-area fat Cantor peak cannot by itself arrest a smooth pose. The argument uses continuity of the second derivatives.

## Force coefficients in the two material directions

By the time-patching proof it is enough to consider one maximizing time admitting no strictly improving velocity. Use separation to get the two positive semidefinite tensor measures and the two ambient currents $J_\pm$ of the linked proof. Their common divergence $T$ cannot vanish identically, by testing both currents with the pose $F$ and using $E<1$. It is supported on the intersection of their supports. Choose a point of its support. On a neighborhood the eigenvalues are simple. Take simultaneous $C^1$ coordinates $x,y$ along the two eigenline fields, shrinking to a relatively compact open rectangle. Write $e,f$ for the **ambient unit** tangents in the positive coordinate directions, on the larger and smaller eigenlines respectively. They are $C^1$ even though the coordinates need only be $C^1$, by normalizing the images of the original $C^1$ eigenvector fields and composing with the inverse coordinate map. They are orthogonal throughout the rectangle.

In the new coordinates the two currents have sole components $e\alpha$ in $x$ and $f\beta$ in $y$, respectively, with nonnegative scalar measures $\alpha,\beta$. This absorbs the positive coordinate speeds. We have
$$
 T=\partial_x(e\alpha)=\partial_y(f\beta).
$$
Multiplying by the unit frame, with $n=e\times f$, yields
$$
 \partial_x\alpha=(e\cdot f_y)\beta,\qquad
 \partial_y\beta=(f\cdot e_x)\alpha,\qquad
 (n\cdot e_x)\alpha=(n\cdot f_y)\beta.                       \tag{1}
$$
These are precisely the three components of $T$. All multipliers in (1) are continuous. Some component is nonzero. Interchanging axes and signs of the populations if needed, on a smaller rectangle we are in one of the following situations:

1. $e\cdot f_y$ has a strict fixed sign, bounded away from zero, and $\beta$ is nonzero.
2. $|n\cdot f_y|$ is bounded away from zero and $\beta$ is nonzero.

Indeed take any nonzero component measure and restrict to where the indicated coefficient is nonzero. In the first case orient $x$ so $\partial_x\alpha\ge c\beta$ for some $c>0$. In the second case the last identity of (1) gives $\beta\le C\alpha$, and hence $\partial_x\alpha\ge-C'\alpha$. In either case $\operatorname{supp}\alpha$ contains $\operatorname{supp}\beta$ relative to that rectangle. In the first case this follows because the derivative is supported on the support of the original measure.

## A genuine rectangle in the support

First, $\operatorname{supp}\beta$ contains a nontrivial open vertical interval on a single vertical line. Disintegrate $\beta,\partial_y\beta$ over $x$ with respect to the projection of the sum of their total variations, restricting to a bounded subrectangle with nonzero mass. For almost every conditional pair the first measure has distributional derivative equal to the second, as follows by the countable test argument of the linked proof. Its density in $y$ is locally of bounded variation. Select a nonzero conditional measure, also concentrated on the section of the closed relative support. A nonnegative nonzero BV density is positive on an interval up to null sets, by choosing a positive continuity point of its one-dimensional BV representative. This proves the assertion.

Second, if $(x_0,y_0)\in\operatorname{supp}\alpha$, every point $(x,y_0)$ farther to the right within the rectangle belongs to that support. Indeed $\partial_x(\exp(C'x)\alpha)\ge0$, taking $C'=0$ in the first case. Integrate against any nonnegative smooth test of $y$ supported near $y_0$ and positive there. The resulting measure in $x$ has nonnegative distributional derivative and is a nonnegative nondecreasing density. Its support contains $x_0$, so it charges every open interval to the right of $x_0$. This proves propagation of the support without assuming pointwise continuity of a stress density.

Applying this to the entire vertical interval gives an open rectangle in $\operatorname{supp}\alpha$. On it the corresponding extremal eigenvalue is everywhere saturated. If $\operatorname{supp}\beta$ covers this rectangle, both eigenvalues are saturated. Otherwise restrict to a nonempty open subrectangle disjoint from $\operatorname{supp}\beta$. There $\partial_x(e\alpha)=0$, hence $\partial_x\alpha=0$ and $e_x\alpha=0$. The full support and continuity give $e_x=0$ everywhere. The corresponding position curves have constant unit direction and nonzero speed, as asserted.

## Consequence on the actual two free annuli

Use the protected exact waist belt and polar disks and the same finite-prefix search as in the [individual snapshot argument](./R940-a-positive-error-plateau-needs-area-concentration-or-unbounded-metric-gradients-with-no-time-compactness-assumption.md). If the individual poses are precompact in spatial $C^2$ and the geometric margins stay uniform, a positive limiting error forces a **single limiting snapshot** with one of the above two open rectangles on a free annulus. Indeed form the intersection of the tail closures in $C^2$. If every maximizing limit has a decreasing velocity, the same finite-cover, quadratic variance and positive-weight argument there gives a uniform step and uniform decrease for all sufficiently late iterations, a contradiction. The velocities can be cut off near the protected cuts since $E>0$ and the protected data are exact. The argument is unchanged by finite symmetry averaging. No equicontinuity in time is required.

Consequently forbidding these two open-patch alternatives at all limiting snapshots suffices under these compactness and margin assumptions. The theorem does not supply those assumptions and does not rule out extended saturation in a limit with all finite iterates having thin peaks.