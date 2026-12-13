# Strict physical descent for a free common metric even on a network of maximizing arcs

**Proved.** Let $X_t$ be a compact continuous family of $C^2$ embeddings of a smooth compact surface $M$ in three-space, indexed by a compact subset of a real time interval. Use continuity in $C^2$. Denote their first forms by $A_t$. Put
$$
 T(p)=\min\{r:\ \exists\,Y,\quad A_t(p)\preceq Y\preceq rA_t(p)
                      \quad\text{for every }t\},\qquad T=\max_p T(p)>1.
$$
Suppose the locus $T(p)=T$ is contained in a finite embedded graph, with regular $C^2$ open edges and continuous endpoints. Isolated vertices, curved edges, cusps at vertices and a continuum of maximizing times over any point are allowed. There exists **one** world vector polynomial $P(t,x)$ such that replacing $X_t$ by $X_t+h P(t,X_t)$ strictly decreases $T$ by at least $ch$ for some $c>0$ and every sufficiently small $h>0$. In particular the new family has a smooth common metric with maximum error strictly below $(T-1)/(T+1)$. Strict geometric margins persist.

This concerns the exact objective before freezing a metric. A maximizing four-direction balance need not depend continuously on the foot and the optimal comparison tensors need not have been selected continuously anywhere. The proof applies also with finitely many poses. There is no mesh in the assertion.

## Balanced contacts and the measures they would give

Use an auxiliary smooth metric on $M$. As in [R938](./R938-four-tangent-directions-determine-the-obstruction-to-any-common-material-metric.md), $T(p)$ is the maximum of the ratios
$$
 \frac{\sum_{j=1}^2 A_{a_j}(x_j,x_j)}
      {\sum_{j=1}^2 A_{b_j}(y_j,y_j)},\qquad
 \sum x_j\otimes x_j=\sum y_j\otimes y_j,\qquad\sum |x_j|^2=1 .
$$
Here times are independent and a zero vector is permitted. The tests form a compact bundle and denominators are bounded below. This also gives continuity of $T(p)$ in a moving local orthonormal frame. The pointwise minimum exists by boundedness and closedness of the admissible tensor sets at a sufficiently large finite upper bound.

On the compact set of maximizing tests take the derivative of the numerator minus $T$ times the denominator, with $T$ held fixed. If no polynomial displacement makes these functions strictly negative, separation from the negative open cone and representation of a positive functional give a probability measure on these tests annihilating the derivatives. Introduce on $M$ times the time set positive semidefinite tensor measures $P_+,P_-$, placing $x_j\otimes x_j$ at $(p,a_j)$ and $y_j\otimes y_j$ at $(p,b_j)$ and integrating against that probability. Then the material projections of the two tensors agree and for $S=P_+-TP_-$
$$
       \int \partial_i X_t\cdot\partial_j V_t\,dS^{ij}=0 .              \tag{1}
$$
Here and below equations are local in material coordinates with compactly supported tests, or global with a partition of unity. We may use any continuous-in-time $C^1$ material test $V_t$. At a single time extend it from the embedded image using local graph charts and a cutoff and approximate in $C^1$ by world polynomials. Each of these approximations works nearby by continuity. A finite time partition of unity followed by uniform polynomial approximation of its coefficients gives the assertion.

Use conditional measures over $(p,t)$ with the positive trace measure of $P_++P_-$ as base, and denote the two resulting positive matrix densities by $B_+,B_-$. At almost every such pair and for **every** feasible $Y$ at $p$ for the bound $T$,
$$
              (Y-A_t)B_+=0,\qquad (TA_t-Y)B_-=0.                      \tag{2}
$$
To see the simultaneous quantifier, include the full maximizing test in the conditional data, together with the chosen slot, weighting by its squared auxiliary length and using unit directions. The conditional probability is supported on maximizing tests over that same foot with that slot time, ignoring zero-length slots almost surely. Each such test has its ratio deficit decomposed into nonnegative terms for any one feasible $Y$, by the displayed balance. Every term is zero, for every such $Y$. Averaging gives (2). We use only the usual disintegration of a finite measure on compact metric spaces. In this setting it also follows by taking Radon–Nikodym derivatives of the integrals of a countable dense rational vector space of continuous functions of the data against base indicators, including the constant one. Outside a common null set positivity and the uniform norm bound extend these derivatives to probability functionals. Representation gives the conditional probabilities, and the integral identities extend to all Borel functions by monotone classes.

The two ranges in (2) are orthogonal in $A_t$, since their generalized eigenvalues for $Y$ are $1$ and $T$. Hence the rank of $B_+-TB_-$ is the sum of their ranks. There can be no hidden cancellation at a single pose and foot.

## Forces along an open edge

There is no mass at a vertex. For each vertex take tests vanishing there with arbitrary first derivatives, multiplied by a smooth cutoff at distance $\rho$ equal to one near the point and by an arbitrary continuous function of time. Their first derivatives stay bounded independently of $\rho$. Letting $\rho$ tend to zero gives by (1) and immersion that $S$ restricted to that vertex is zero. Equation (2) gives the assertion also for the trace measure.

On an open edge choose straightening coordinates $(u,v)$ with $v=0$ along it. Tests $vW_t$ in (1) force $S^{iv}=0$ for both $i$ by immersion. Thus at almost every $(p,t)$ only one sign occurs, and the corresponding density is supported on the tangent line. Use any regular parameter $u$ along the open edge and write
$$
        S=\partial_u\otimes\partial_u\,s,\qquad U_t=X_{t,u}/|X_{t,u}|,
        \qquad m=|X_{t,u}|s .
$$
Here $s$ is a signed measure on the parameter interval times the times. Tests in (1) give $\partial_u(U_tm)=0$. Testing with the unit vector itself times scalar functions gives $\partial_um=0$. Consequently $m=du\otimes\beta$ for a signed measure on the times, by writing every zero-integral test in $u$ as a derivative. In overlapping charts this description is unchanged by regular reparametrization, including reversal. It follows that $\partial_u U_t=0$ on the edge for every time in the support of $|\beta|$, using continuity and a countable cover. If nonzero force occurs, the entire open edge at each such time is a straight segment traversed once by the embedding, with a constant direction. The endpoints are distinct. Integration up to both ends is legitimate since the length is bounded by the diameter uniformly in those times. This argument requires no endpoint control on the material parametrization.

An additional consequence of the material balance is important. At almost every edge foot carrying force, there are positive and negative slots on its tangent line (possibly at different times). Indeed disintegrate over the material point and use equality of the two projected traces. Therefore on this line, represented by any tangent vector $\xi\ne0$, every feasible $Y$ satisfies
$$
 Y(\xi,\xi)=\max_r A_r(\xi,\xi)=T\min_r A_r(\xi,\xi).                 \tag{3}
$$
The first extremum is attained at the times of positive force almost everywhere, the second at the negative times. This follows from (2). Since the conclusions about extrema involve only continuous functions, for $|\beta|$-almost every time the corresponding extremum holds on the whole open edge with sign given by $\beta$. This uses the product description of $m$, equivalent in total variation to the original trace measure locally on the edge. The magnitude $|X_{t,u}|$ is positive and the sign cannot change along the edge at that time.

## Why junctions cannot hold the maximum

Orient each edge and integrate (1) up to its two ends. At each vertex the vector sum of incident constant **outward from the vertex** unit directions weighted by their signed time measures vanishes. This follows by prescribing arbitrary continuous-in-time values of the tests at the finitely many vertices. For a common dominating time measure take the sum of the total variations over the finitely many edges. At almost every time the same balance now holds with real signed coefficients, their absolute values summing to one over the graph if there is any stress.

Fix such a time, using only edges of nonzero coefficient. At a vertex choose any feasible $Y$ there. Tangent lines of an incident edge in the material surface tend to a line at the vertex, because their images under the continuous injective differential at this time have the fixed straight direction. Passing (3) to the limit along the edge forces the limiting line to be in $\ker(Y-A_t)$ for a positive coefficient or in $\ker(TA_t-Y)$ for a negative coefficient. Indeed the bounds on $Y$ and (3) squeeze its value on the limiting line, and equality for a semidefinite form gives membership in its kernel. Thus at the vertex the spatial directions with positive coefficients are orthogonal to all those with negative coefficients. The two sums must vanish separately.

Choose a generic linear functional separating the finitely many vertex images of this nonempty subgraph. At its top vertex all incident active segments point strictly downhill. Neither nonempty sign group can sum to zero there. This contradiction excludes a stress, proving the strict derivative assertion. Compactness gives the claimed linear decrease, by uniform Taylor bounds near the maximizing tests and an old value gap on their complement. At an intermediate strict tolerance the pointwise tensors extend in local frames and average by a partition of unity to a smooth choice. The usual openness of strict geometric inequalities under small $C^2$ perturbations applies as in [fixed-target descent](./R940-strict-physical-descent-on-the-entire-time-interval-at-one-fixed-analytic-metric.md).

One may replace the world polynomial by any space of variations dense in the continuous-in-time $C^1$ material tests and consisting of continuous-in-time $C^2$ fields. Finite symmetries of the family can be kept by averaging when the variation space is invariant. No uniform step size along a sequence of improvements is asserted.
