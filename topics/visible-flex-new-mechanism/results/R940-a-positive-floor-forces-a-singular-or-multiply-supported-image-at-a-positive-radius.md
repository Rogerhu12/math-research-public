# A positive floor forces a singular or multiply supported image at a positive radius

**Proved.** Work with the [polynomial middle, exchange and fixed observation times](./R940-fixed-middle-and-all-observations-at-arbitrary-accuracy-with-a-free-positive-tube.md), and $R_0=.298772$. The following alternative removes the strict-margin hypothesis on optimizing sequences and all tests on limiting strain directions. It uses one unmarked spatial image at one positive radius.

Call a compact surface regular for radius $r$ if it satisfies the hypotheses of the [zero first-order price theorem](./R940-releasing-an-entire-normal-tube-at-zero-first-order-metric-price.md), including the four-derivative alternative where available. Consider the original whole-movie infimum $e_*$ at $R_0$ with its original non-strict geometric constraints. If $e_*>0$, the following must occur.

There are $0<a<R_0$ and arbitrarily small $\alpha,\lambda>0$ such that in the augmented problem below **every** minimizing sequence, after passing to a subsequence with radii converging to some $r\in[a,R_0]$, has single poses on a further subsequence whose unmarked images converge to a surface of reach at least $r$ which is **not** regular for $r$. This conclusion holds for every such subsequence with convergent radii. The possible failures are:

* a ball with two distinct feet at radius $r$,
* loss of $C^3$ regularity at a site without strict local essential curvature room,
* or a positive-length set of simultaneous opposite curvature saturation on the regular patches, requiring an actual regular arc if these patches are $C^4$.

In particular, it suffices for zero infimum that one can find regular-limit minimizing sequences for the indicated small-price problems at every sufficiently small positive lower cutoff. There is no requirement on the limits at zero radius.

## Augmented problem

Allow the scalar $s\in[a,R_0]$ to vary. Keep the same polynomial classes with unrestricted finite degrees and the **same** $g,H,t_*,b$. Keep the error cap $.000148$ and replace the geometric inequalities by
$$
 \begin{aligned}
       \operatorname{reach}(X_t)&\ge s &&\text{at all times},\\
       D_0&\le 2.98768-\alpha(R_0-s),\\
       d_{\rm mat}-.300060D_0&\ge\alpha(R_0-s),\\
       d_{\rm E}&\ge b+\alpha(R_0-s).
 \end{aligned}
$$
Minimize
$$
                           E(X)-\lambda s.                            \tag{1}
$$
At the right endpoint the constraints are the original ones. Increasing the tube requirement relaxes each observation at a specified strictly positive rate. This is what permits the use of the price theorem even when the observations have no slack.

Suppose $e_*>0$. Use the free-positive-tube construction with error less than $e_*/4$. Choose $a>0$ smaller than its minimum reach and $R_0$, and choose $\alpha R_0$ below the uniform strict observation slack of that construction. Take $0<\lambda R_0<e_*/4$. The infimum $I$ of (1) is at most $e_*/4$ while every feasible movie at $R_0$ costs at least $e_*-\lambda R_0>3e_*/4$. The same choices work with every smaller positive $a,\alpha,\lambda$. On the tail of every minimizing sequence the errors themselves are below $3e_*/4$, hence uniformly clear of the error cap. Notice that $e_*$ is finite by the original strict seed.

## A uniform upward move including small final steps

Write the sequence as $(s_j,X_j)$ with $s_j\to r\ge a$. Center each image by translation to zero mean in the fixed material measure. Centering respects the exchange, after centering $H$ once and for all. The speed bound gives a common spatial ball by the bounded diameter of the fixed material metric. Take all possible single-pose Hausdorff limits on this subsequence. They form a compact collection of $C^{1,1}$ surfaces of reach at least $r$, by the [signed-distance proof](./R940-only-the-unmarked-Hausdorff-limit-family-needs-a-uniform-tube-margin.md) applied on every smaller tube. It suffices to take poses in the first half. Suppose every such surface is regular for $r$.

Pick $\epsilon>0$ so small that $100\epsilon<\min(\alpha,\lambda)$. For each limiting image use the field of the price theorem. There is a Hausdorff neighborhood and a uniform positive step size on which its estimates hold on the approximants in that neighborhood for all sufficiently large $j$. Otherwise shrink neighborhoods and step sizes to zero and select a contrary subsequence converging to that image, contradicting the estimates there. More explicitly one may impose the strict bounds $|V|<2\epsilon$, $|2w\cdot DVw|<2\epsilon$ and negative price derivative $>5/r$ at all chord prices above $1-\theta$, for a fixed $\theta>0$ in that neighborhood. The last assertion follows by the same sequential argument at prices tending to one. Use a finite subcover, the smallest such $\theta$, uniform higher field bounds and a continuous time partition on the first half of each movie. At the exact middle use the zero field on a time neighborhood small enough that all prices are below $1-\theta$, decreasing $\theta$ first by the strict reach margin of $H$. Such neighborhoods exist by the $C^2$ continuity of each movie, with no uniform lower time width needed. In the partition use zero alone at the middle and mixtures only where their individual bounds hold. The differential inequalities are linear in the fields. The uniform Taylor estimate of the price proof therefore gives for one $\sigma_0>0$ and every sufficiently late $j$, simultaneously for $0<\sigma\le\sigma_0$,
$$
 \begin{aligned}
       \operatorname{reach}(\widetilde X_t)&>s_j+2\sigma,\\
       E(\widetilde X)&\le E(X_j)+4\epsilon\sigma,\\
       \sup|\widetilde X-X_j|&\le 2\epsilon\sigma
 \end{aligned}
$$
by the ambient changes and the exchange on the other half. The last estimate refers to the centered input before any further recentering.

For each late $j$ we have $s_j<R_0$ by the objective gap. Take $\sigma=\min(\sigma_0,R_0-s_j)$, reducing $\sigma_0$ so the cap remains strict. The diameter and either displacement test change by at most $4\epsilon\sigma$ by the triangle inequality before combinations. Hence at $s_j+\sigma$ all the new constraints have strict room including the marked difference test. Restore polynomial positions at the exact middle, with $C^2$ approximation fine enough for that particular $j,\sigma$ to preserve these strict inequalities and cost at most $\epsilon\sigma$ more error. The new objective is at most
$$
                  E(X_j)-\lambda s_j-(\lambda-5\epsilon)\sigma.
$$
If $\sigma$ hits the right endpoint this contradicts the objective gap there. Otherwise it equals the fixed positive $\sigma_0$, contradicting minimality in the limit. This proves the alternative, also excluding an unexamined left jump at $R_0$ under the regularity assumption.

The conclusion is conditional on ruling out actual bad limiting images, not on retaining slack in a trial family. It is compatible with many smooth finite computations having nearly saturated focal products. A bad limiting image is a necessary outcome under a positive floor, not evidence by itself that the floor is positive.
