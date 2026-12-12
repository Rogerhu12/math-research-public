# Recovering a free region of the actual limiting surface despite curvature peaks in the approximants

**Proved.** Keep the fixed starting metric, first map, axis data and weight from [the three-mirror descent](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md). Allow the tube threshold $R$ to be chosen once in
$$
                 I=(.298826,.298830).
$$
Throughout this open interval $R>.1D_0$. Write $E(R)$ for the infimum of that cost over smooth motions with these fixed data and minimum reach strictly greater than $R$. It is finite and nondecreasing. We prove the following alternative at every interior $R$ with finite upper left slope
$$
             \limsup_{\rho\downarrow0}
                  \frac{E(R)-E(R-\rho)}{\rho}<\infty .             \tag{1}
$$
This includes almost every $R$ by differentiability almost everywhere of monotone functions.

If $E(R)>0$, **every minimizing sequence** has a subsequence of individual maximizing-in-the-limit poses $X$ with a nonzero signed relation among active observations under the following tests. Define an open set $U_X$ using the $C^{1,1}$ limiting immersion itself:

* the absolute principal curvatures have essential supremum strictly below $1/R$ on a neighborhood;
* there is no distinct partner of the point attaining equality $1/R$ in the normal-chord quotient in either order.

Take the set satisfying both conditions. The relation vanishes on all smooth ambient variations supported over $U_X$ away from the axes. The signs of its coefficients agree with the upper and lower peaks. Its real-pole differential is orthogonal to the trace-free second form almost everywhere on $U_X$. Thus at **each** charged point either the complement of $U_X$ has positive area in every neighborhood, or a neighborhood is spherical or planar. At a charged point actually in $U_X$ the latter possibility must be planar.

In particular, if the excluded region of every maximizing limit has area zero and none of these limits has an open umbilic disk, a positive infimum is impossible, even if the [accumulation graph](./R940-contact-must-accumulate-in-positive-area-at-a-maximizing-material-point.md) of the approximating motions covers the whole sphere at the tube threshold. The new assertion makes no claim of second-order descent in the exceptional disk case.

## Compactness and a local reserve for nearly coincident points

The limits are taken in $C^{1,\alpha}$ for both $X$ and its log factor as in the [uniform prescription proof](./R940-uniform-simultaneous-prescription-of-finitely-many-conformal-factors-throughout-a-moving-sphere.md), with $1/2<\alpha<1$. They remain embedded and have reach at least $R$ by passing every distinct normal-chord comparison to the limit. The set $U_X$ is open. To see the diagonal part of this assertion, on a relatively compact coordinate patch with strict curvature slack the a.e. inequality
$$
      |N_X\cdot D^2X[v,v]|\le (1/R-\delta)|dX v|^2
$$
gives a strict normal-chord bound for close pairs on smaller patches. One may convolve in chart coordinates: the uniform first derivatives and normals vary by $o(1)$ on the averaging balls and the Hessians are uniformly bounded. Thus the smooth convolutions satisfy the same inequality with $\delta/2$ on the smaller patches. Taylor's integral formula along a coordinate line gives the close-pair bound with $\delta/4$ uniformly since the first derivatives are uniformly Lipschitz. Pass to the limit. Off the diagonal use compactness of the possible partners and continuity. The argument applies in both orders.

Fix a limit $X$ and a smooth equivariant ambient field $A$ whose intersection of support with the image pulls back into $U_X$ away from the axes. It is enough to use such fields with compact support. Let $Y$ be a sufficiently close **actual** pose in the normalized class with reach $>R$. For a fixed $\varepsilon>0$, we construct a velocity $V_Y$ on the material sphere such that:

1. Its log observation derivatives differ from those of $A\circ X$ at $X$ by less than $\varepsilon$.
2. At all ordered pairs of $Y$ sufficiently near the upper quotient bound $1/R$, the derivative of the absolute normal-chord quotient along $V_Y$ is at most $\varepsilon$.
3. These claims hold throughout a neighborhood of $X$, with common gap for “sufficiently near”, common $C^2$ bounds on the velocities, and uniform expansions up to $o(s)$ in the observation changes and $O(s^2)$ in near-active quotients at step size $s$. The velocities vanish near the axes and depend continuously on the original smooth poses.

The new issue is that a sequence $Y$ can have almost maximal curvature on this patch, regardless of the slack for $X$.

## A correction using the smoothed limiting shape

Choose a smooth invariant cutoff $0\le\chi\le1$ supported compactly in $U_X$ away from axes, equal to one on a neighborhood of the pulled back field support, with room for all sufficiently close $Y$. Choose a smooth equivariant approximation $Z$ of $X$ close in $C^{1,\alpha}$ with a bounded Hessian and a strict two-sided normal curvature gap on a neighborhood of $\operatorname{supp}\chi$. This is possible by the chart convolution argument above and a fixed smooth partition. Derivatives of the partition multiply differences going to zero in $C^1$ and the coordinate connection terms from changing charts have vanishing normal contribution in the limit. More explicitly the extra term is a first derivative evaluated on a bounded vector, tending uniformly to a tangent vector. Averaging over mirrors preserves the gap after a possible fixed decrease, since the compared normal and first derivatives converge uniformly to those of $X$.

Use the material velocity
$$
                   V_Y=A\circ Y+C\chi(Z-Y).                       \tag{2}
$$
Here $C$ is fixed large **before** choosing the accuracy of $Z$ and the size of the neighborhood. The resulting first variation in conformal normalization is arbitrarily close to that for $A\circ X$ by (1)–(2) of the finite pole proof: the metric velocity depends continuously on the first derivatives in $C^{0,\alpha}$, and the base log derivatives converge. The required uniform bounds follow from the uniform spatial Hessian estimate for the normalized poses. All changes are made before conformal registration.

For completeness consider short ordered pairs in a chart, with $p$ the first point, $q=p+v$, and $\ell=|v|$. Write
$$
 \begin{split}
 d_Y&=Y(q)-Y(p),\qquad J_Y=d_Y-dY_p v,\\
 L_Y&=2N_Y(p)\cdot J_Y/|d_Y|^2 .
 \end{split}
$$
Use the same subscripts for differences and remainders of any velocity. We have $|J_Y|\le C_0\ell^2$ and $|d_Y|\ge c_0\ell$, uniformly. Differentiation gives
$$
 \dot L_Y[V]=\frac{2N_Y\cdot J_V+2\dot N_Y[V]\cdot J_Y}{|d_Y|^2}
                    -2L_Y\,\frac{d_Y\cdot d_V}{|d_Y|^2}.           \tag{3}
$$
In this formula $d_V$ denotes the **difference** of the velocity. The normal derivative has size at most $C_0\|dV_p\|$. The quotient and its first two step derivatives are bounded uniformly on sufficiently small steps by the first and second spatial bounds, also for linear combinations with bounded coefficients. One can see this by using the scaled quantities $d_Y/\ell,J_Y/\ell^2$ in the exact rational expression with normalized cross product. For pairs a fixed distance from the diagonal use separation. Near the upper bound the sign of $L_Y$ is locally constant under small steps, so the same applies to the absolute value.

Set $b=\|Z-Y\|_{C^1}$. For $P=\chi(Z-Y)$ the product rule for first differences, with Taylor's estimate only on $\chi$, gives
$$
                  J_P=\chi(p)(J_Z-J_Y)+O(b\ell^2),
                  \qquad \|P\|_{C^1}\le C_2 b.
$$
For $p$ in the support of $\chi$, all sufficiently short chords of $Z$ have absolute quotient $\le1/R-3d$ for a fixed $d>0$ independent of the smoothing scale, by the uniform curvature gap and the uniform Hessian bound. Choose the short-pair threshold uniformly small, then require $b$ small. Replacing $N_Z$ by $N_Y$ and $|d_Z|^2$ by $|d_Y|^2$ in that quotient costs $O(b)$, by the bound on $J_Z/\ell^2$. Thus when $|L_Y|>1/R-d$, (3) gives
$$
                \frac{d}{ds}|L_{Y+sP}|\bigg|_{s=0}
                         \le -d\chi(p)+C_3 b .                     \tag{4}
$$
This extends to $\chi(p)=0$ by the product estimate. The derivative for $A\circ Y$ is bounded by a common constant $C_4$ and vanishes on short pairs unless $\chi(p)=1$, after shrinking the threshold by the buffer of the cutoff. Choose $C>(C_4+1)/d$ and then $b$ so small that $C C_3 b<\varepsilon$. This proves claim 2 for short pairs. Every remaining pair touching the affected region has strict uniform slack for $X$, by compactness away from the diagonal and the second condition defining $U_X$. This holds also on a neighborhood in $C^1$. Pairs not touching the region do not change. The uniform expansion of observations follows from (1) in the pole proof and the uniform $C^{1,\alpha}$ bounds on the log factors: the perturbed metric in $C^{0,\alpha}$ has a uniform second-order remainder, and the inverse label shift in the evaluation of the first variation costs only $O(s^{1+\alpha})$. This proves all three claims. The near-contact derivative assertion for **all pairs** is linear in the velocity and can be averaged in time before taking the step.

## From first-order tube loss to the obstruction

Let $e_*=E(R)>0$ and choose a net as in the [contact proof](./R940-contact-must-accumulate-in-positive-area-at-a-maximizing-material-point.md) for cost at least $e_*/2$ and the larger window, using reach $R/2$. Take the compact limits of individual poses along a minimizing sequence, without adjoining any quotient graphs. Suppose every limit of cost $e_*$ admits an equivariant field supported over $U_X$ off the axes with strictly improving signed derivatives on every active net orbit. Multiply each such field to give weighted improvement at least four. Use (2) on a neighborhood to retain at least three while the upper near-contact derivative is at most $\varepsilon$. For submaximal limits take zero. As before use a finite subcover with uniform inactive gaps and exclude initial time from the nonzero neighborhoods. A time partition on any sufficiently late motion gives a continuous combination of velocities. New normalized observations have a uniform first-order expansion by the same estimates. Thus for sufficiently small common $s>0$ the new cost is at most the old cost minus $s$. Indeed the originally near-maximal net values decrease by at least $2s$ while all others retain a fixed gap, and the larger-window net controls the new supremum. The initial map and axes remain fixed.

All quotients stay below $1/R+2\varepsilon s$ for sufficiently small $s$ by the uniform near-active and remaining gaps, choosing $s$ after $\varepsilon$ and the cover. The maps stay embedded by the common local immersion and separation bounds. In particular the reach is strictly above $R-3R^2\varepsilon s$, and remains so after normalization. Passing to the infimum along the original sequence gives
$$
                       E(R-3R^2\varepsilon s)\le E(R)-s .
$$
Given a bound on the slope in (1) for sufficiently small arguments, first take $\varepsilon$ so small that $1/(3R^2\varepsilon)$ exceeds it. This is a contradiction.

Finite-dimensional separation therefore gives the claimed signed relation at a maximizing limit. The Cauchy-transform argument on $U_X$, the pole calculation where its complement is locally null, and the local pure-trace normal speed at a spherical charged point inside $U_X$ prove the remaining assertions.

The argument absorbs arbitrarily small **linear** losses in reach through (1). It does not absorb such losses into a purely quadratic improvement. The open disk exception is retained for this reason.