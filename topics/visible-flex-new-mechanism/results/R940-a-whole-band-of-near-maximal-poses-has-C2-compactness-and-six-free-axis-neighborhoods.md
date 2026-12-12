# A whole band of near-maximal poses has spatial $C^2$ compactness and six free axis neighborhoods

**Proved.** Keep the [fixed smooth initial sphere and metric, imposed axis trajectories and common positive marked and unmarked margins](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md), and $I=(.298826,.298830)$. For each tube threshold in $I$ we give a fixed objective lying between $1/(1+\eta)$ times and one times the maximum absolute conformal log error, for any prescribed $0<\eta<1/4$. Write $E(R)$ for its infimum on smooth motions of minimum reach strictly greater than $R$. The zero-infimum question is unchanged.

Fix $R\in I$ where $E$ has finite upper left slope, hence almost any $R$. Suppose $E(R)>0$. Take **any** sequence $s\downarrow0$ and any motions of cost $\le E(R)+o(s)$ at $R$. There are constants $L,C$ independent of these motions and a deformation of each entire motion with the same initial condition and axis data such that, with $R_s=R-Ls$,

* the new minimum reach exceeds $R_s$ and the new cost at $R_s$ is within $Cs$ of $E(R_s)$,
* for **each fixed** $A<\infty$, the new poses of individual cost at least $E(R_s)-As$ are sequentially precompact in spatial $C^2$ as $s\downarrow0$. Every limit is $C^{2,1/3}$, has reach at least $R$, cost $E(R)$ and a genuinely free neighborhood of **every** axis point.

A free neighborhood has a uniform strict principal curvature gap and no distinct contact at radius $R$ in either order. The neighborhoods and gaps may be taken uniformly for the limiting family for fixed $A$. In particular this applies to maximizing poses, without assuming equicontinuity of second forms on the input sequence. No uniform time modulus follows here.

This is a different cost from [the almost-everywhere saturation result](./R940-almost-every-point-of-a-critical-limit-must-saturate-curvature-or-have-an-actual-distinct-contact.md). The two necessary conditions cannot be imposed simultaneously on one maximizing pose by these arguments.

## The objective

Use the [image heat quantities $Q,D,K_p$](./R940-a-bounded-heat-cost-controls-spatial-curvature-oscillation-and-probes-the-true-axes.md) on the common window of bounded log and reach $>.14$. Write
$$
 z_p=R^{-1}-K_p,\qquad
 S_R=b_0\left(Q_0-Q+\sum_{p}\sqrt{z_p}\right),\qquad
 c_R(X)=\max_m\frac{|w_X(m)-u(m)|}{W_0(m)+(\eta/2)S_R(X)} .             \tag{1}
$$
Here $p$ runs over the six physical axis points, $m$ over material points, $g=e^{2u}\sigma$ is the fixed initial metric and $X^*e=e^{2w_X}\sigma$. $W_0$ is the nested-net weight of the fixed initial proof with parameter $\eta/2$. Take $Q_0$ a uniform upper bound from the kernel estimate and $b_0>0$ small enough that $0\le S_R\le1$. The bound on $Q$ only uses the cutoff and tube. All terms of (1) are continuous under spatial $C^2$ convergence in the common tube, allowing $z_p=0$ at limits. For $K_p$ this follows by uniform convergence of the truncated distance Hessians in a common tube by the nearest point formula, including heat parameter zero. $D$ is used in the proof, not in the cost.

The motion cost is $\max_t c_R(X_t)$. Increasing $R$ both shrinks the feasible class and increases the cost pointwise there. The original smoothed motion is feasible on all of $I$, so $E$ is bounded and nondecreasing. Take the log window with a unit margin over the bound from this competitor and (1).

## Uniform smoothing time and the actual tube

For each smooth input use mean curvature flow with velocity $-HN$. Gerhard Huisken, [Flow by mean curvature of convex surfaces into spheres](https://math.jhu.edu/~js/Math646/huisken.convexflow.pdf) (1984), Theorems 3.1 and 3.4, gives short-time existence for compact smooth initial surfaces and the local evolution identity for the second form. We use neither convexity nor the convex convergence assertion. For the general closed-flow continuation criterion see Yan Leng, Entao Zhao and Haoran Zhao, [Notes on the extension of the mean curvature flow](https://msp.org/pjm/2014/269-2/pjm-v269-n2-p09-s.pdf) (2014), Theorem 1.1, p. 385. Continuous dependence along each individual path follows in local normal graph charts over a smooth surface. In those coordinates the scalar equation has principal part the inverse induced metric applied to the graph Hessian, hence is strictly parabolic in a small graph neighborhood. The parabolic initial value map there is locally invertible by linear parabolic solvability and the implicit function theorem in parabolic Hölder spaces. Repeating on finitely many short intervals along a given smooth solution gives continuity in each spatial smooth norm. The geometric flow respects the mirrors by uniqueness.

For the mixed shape operator the evolution is $(\partial_a-\Delta)B=|B|^2 B$ in moving coordinates with flow time $a$. Comparing both signs against a scalar barrier gives
$$
                       |\lambda_i(a)|\le R^{-1}+C_1a
$$
on a uniform short interval by the tensor maximum principle. Indeed use $k(a)g\pm\mathrm{II}$ with $k'>2k^3$ and take an arbitrarily small initial excess. Terms containing $H$ from the metric derivative cancel on a null vector. Continuation gives uniform lifetime. Speed is bounded on this interval.

The full inverse reach is at most $R^{-1}+C_2a$ after increasing the constant. Use a strictly larger linear barrier $k(a)$ than the curvature bound with strict initial excess. At a first equality in the two-point absolute normal-chord quotient the points are distinct by the curvature gap and smoothness for this input. Write the touching ball center as $p\pm N(p)/k$. Differentiating the squared distance to the second point $q$ with respect to the base gives
$$
               (I\pm dN_p/k)\Pi_p(q-p)=0 .
$$
Thus the chord is normal and has length $2/k$ by the strict curvature gap. In differentiating the quotient in time the derivative of the normal drops out. The upper derivative at this fixed pair is at most $4\sup |V|/|q-p|^2$. Choose a larger barrier speed on a short common interval with $k$ bounded. This rules out first equality. A first failure of embedding cannot intervene since the positive tube bound gives uniform separation away from the diagonal up to such a time by chord comparison and bounded metric speed. Send the initial excess to zero.

After flowing for time $a$, move all six axis points back by a smooth equivariant ambient change. They are uniformly separated on the original motion, and their displacements are $O(a)$ along their axes. Add the opposite constant translation vectors near each point with disjoint fixed-size smooth cutoffs, interpolating linearly through the changes. The changes have $C^2$ size $O(a)$. All absolute normal-chord quotients increase by at most $Ca$. Indeed for displacement $P$ the change in a chord $v$ is $dP_p v+O(a|v|^2)$, the component of $v$ tangent at $p$ is mapped exactly to the new tangent space by $I+dP_p$, and the normal component and squared length change by bounded relative factors $1+O(a)$ in this estimate. The corrected surfaces still have a common tube. By the ambient estimates for $Q,K_p$ both change by at most $Ca$. The normalized log factors change by at most $Ca$ as well, since for the ambient step the raw metric rate has bounded Hölder norm per unit change by the uniform $C^{1,1}$ bound and the conjugated ambient velocities have bounded $C^2$ norm. Apply the conformal inverse as in (2) of the heat note. All normalization steps preserve the mirror labels, hence the last correction restores exactly the prescribed material axis data.

## Integrated improvement with a moving radius

For the uncorrected flow of a pose define $\rho(a)=R-L_1a$. Choose $L_1$ uniformly large so that the tube is strictly larger than $\rho(a)$ and each
$$
                 z_p(a)=\rho(a)^{-1}-K_{p(a)}(X(a))
$$
increases at rate at least one. This uses (3) of the heat note. For small $s$ and $0\le a\le s$, choose $L>L_1$ sufficiently large that the final threshold $R_s$ pays for the additional tube loss and all the possible increases of $K_p$ in the correction step. In particular all $z_p$ after correction, now taken at $R_s$, are at least their uncorrected values at $a$. The corrected cost is therefore at most the uncorrected cost at $\rho(a)$ plus $Ca$. This uses the favorable sign of the square roots and requires no Lipschitz bound for a square root at zero.

Along the free flow, integrating (1) of the heat note gives $\int_0^s D\,da\le C$. Hence the log variation up to any time $a\le s$ is bounded by $Cs\log(2+C/s)$ by (2) there and concavity. This justifies use of the larger log window by a first-exit argument. Also $S_{\rho(a)}$ decreases by at most $Ca$ from its initial value, by (1) of the heat note and monotonicity of the $z_p$. The same statements apply on every subinterval. Thus any upward cost change on a subinterval is uniformly $o(1)$.

Write $e=E(R)>0$. Wherever the free cost is at least $e/3$, the maximum rule and (1) of this proof give
$$
 \frac{d}{da}c_{\rho(a)}(X(a))\le
       C_e-b_e\left(D(a)+\sum_p z_p(a)^{-1/2}\right),\qquad b_e>0.   \tag{2}
$$
Indeed the log derivative is bounded by $C\log(2+D)$, absorbed by half of the linear $D$ improvement in the denominator since the cost is bounded below. All active labels obey the same bound. The maximum and the terms on each particular smooth compact flow interval are absolutely continuous (the original tube is strict), so integration is legitimate.

For each pose let its flow time be $a=s\chi(c_R(X))$, using one continuous cutoff equal to zero below $e/2$ and one above $3e/4$, with $0\le\chi\le1$. Apply the restoration step and conformal normalization. This is continuous in physical time in the spatial smooth topology, fixes the initial map, and all margins in the starting assertion hold by the imposed axis data and bounded log window. A pose ending at cost at least $E(R_s)-As$ must have started above $3e/4$ and remained above $e/3$ through the free flow because upward changes are $o(1)$ and $E(R_s)=e+O(s)$. It thus ran for the full $s$. In particular a maximum of the output motion has these properties. Integrating (2), using the final correction estimate and initial upper bound $e+o(s)$, shows both the stated bound on the output maximum and, on each such near-maximal trajectory,
$$
              \int_0^s\left(D+\sum_p z_p^{-1/2}\right)\,da
                                  \le C_A s.                        \tag{3}
$$
At some intermediate flow time $a_*$ the value of $D$ is bounded by $2C_A$ and all the $z_p$ have a common strictly positive lower bound. By monotonicity and restoration the axis gaps retain that bound at the end.

## Passing the regularity estimate to the output itself

By (3) and the heat note, at $a_*$ the ambient shape tensor $\mathcal B$, extended by zero on the normal direction, has a uniform $1/3$ Hölder modulus in ambient distance. To see why the remaining free evolution cannot destroy spatial precompactness, for a fixed matrix $B_*$ of bounded size we have
$$
           (\partial_a-\Delta)|\mathcal B-B_*|^2\le C.              \tag{4}
$$
Here the spatial Laplacian acts entrywise in fixed ambient coordinates. Indeed, in coordinates $\mathcal B$ is the contraction of the twice raised second form with the two first derivatives of the immersion. With the metric connection on the material indices, $(\partial_a-\Delta)$ of the raised form is bounded by the evolution identity and bounded curvature. The first derivatives of the immersion have bounded covariant derivative, and their heat operators are bounded by the Ricci commutator applied to $\partial_a X=\Delta X$. The product rule gives a bound $C(1+|\nabla\mathrm{II}|)$ for the absolute heat operator of $\mathcal B$. The tangent-tangent block of its first derivative is the covariant derivative of the form. Thus $|\nabla\mathrm{II}|\le|\nabla\mathcal B|$, and the negative gradient square in (4) absorbs the linear term.

For each material point $q$ put $y=X(q,a_*)$ and $B_*=\mathcal B(q,a_*)$. At time $a_*$ the left-hand quantity inside the heat operator in (4) is bounded by $C_A|X-y|^{2/3}$. A supersolution through the remaining time is
$$
             C_A\big(|X-y|^2+4(a-a_*)+\epsilon\big)^{1/3}
                            +C(a-a_*).
$$
This follows from the heat equation for $X$ and concavity of the cube root. Apply comparison and let $\epsilon\downarrow0$. At $q$ itself, speed is bounded, so the shape tensor changes uniformly by $O_A(s^{1/6})$. The restoration step changes it by $O(s)$ by the differentiated ambient map formula. Points have moved by $O(s)$ in total.

In particular the output second forms as ambient matrices have modulus bounded by $C_A d^{1/3}+O_A(s^{1/6})$ in ambient distance $d$. After conformal normalization, use the uniform $C^{1,\beta}$ bounds on the logs and $C^{1,1}$ bounds on the maps from the fixed initial argument. Any sequence in the indicated band with $s\downarrow0$ has a subsequence with uniform convergence of the pulled-back ambient matrices and $C^1$ convergence of the maps and logs. The Christoffel formula gives $C^2$ convergence and the $1/3$ Hölder bound on the limiting second derivatives. This proves spatial precompactness. The distinct-pair tube inequalities and separation pass to the limit. Continuity in (1) and $E(R_s)=e+O(s)$ give limiting cost $e$.

## The six free neighborhoods

The axis gaps above imply $\|dN_p\|_{\rm op}<1/R$ at each marked point of every such limit, with a common gap. Any distinct contact with $p$ in either order gives a radius $R$ ball tangent at $p$ and at another point. Use it based at $p$ and apply the stationarity computation of the first-contact argument. The chord is normal with length $2R$. The normal is along the axis, and only the two opposite axis marks belong to that axis by equivariance and injectivity. But their distance is strictly greater than $2R$ since in the fixed starting motion their normal-chord inequality holds at radius $.298831$. This excludes every distinct contact. Continuity of the second forms with a uniform modulus handles close pairs by Taylor's integral formula, and compactness handles the others. This gives the asserted neighborhoods.

The conclusion does not imply a decrease of the cost by arbitrary variations on a free patch. Such variations also act on $Q$ and the six heat probes. One must control these extra variations, or obtain a different route to actual fixed-metric refinement.
