# Interior times need stationary area on an open patch to support a positive physical optimum

**Proved.** Consider a continuous motion of $C^2$ embeddings as in the [empty-interior criterion](./R940-a-locally-optimal-physical-motion-needs-an-open-set-of-peak-labels.md). At each positive time there is no straight segment in the image, and away from a finite graph of smooth interfaces the surface is smooth and each zero of Gaussian curvature has finite order. Write $G_t$ for the first forms. Use $[0,1]$ for time and keep the initial embedding fixed.

Suppose the optimum uniform relative spectral error over smooth common metrics is $E>0$, and no arbitrarily small physical change of the motion in $C^0_t C^2_x$ reduces it. One may discard **every** interior time at which $\dot G_t$ exists in the continuous tensor norm and
$$
                \partial_t dA_{G_t}
                =\tfrac12\operatorname{tr}_{G_t}(\dot G_t)\,dA_{G_t}
$$
is not identically zero on any nonempty open patch. Retaining the other times, including the two ends, still gives optimum uniform error $E$. More precisely the dual measures below give those discarded times no mass.

Consequently, if **every** interior time can be discarded and both endpoint maps on a connected sphere are real analytic in the same material atlas, there is an arbitrarily small physical change strictly reducing $E$. The same conclusion holds for just two analytic poses of a sphere, with the first one fixed, whenever their error is positive. No empty-interior condition on their peak labels is needed. For a motion with $G_t$ and $\dot G_t$ spatially analytic on a connected surface, nonzero area derivative at even one point at each interior time suffices for the discard test.

The strict decrease preserves any strict diameter, reach and simultaneous displacement margins by the [stability argument](./R940-a-graph-of-peak-costs-on-a-locally-optimal-physical-motion-must-support-balanced-straight-bars.md#a-common-strict-decrease). A finite spatial symmetry group independent of time and intertwined by the motion can be preserved by averaging the linear test below before taking a small step. The perturbation class permits changes of physical positions. The conclusion is qualitative and provides no one ppm estimate or quantitative continuation. A motion already corrected to preserve the full area form at every material point has no times removable by the area test alone.

## Rank of an equilibrium measure

We first strengthen the [equilibrium lemma](./R940-a-locally-optimal-physical-motion-needs-an-open-set-of-peak-labels.md#the-equilibrium-problem-on-a-closed-set). At a single positive time let $T$ be a symmetric contravariant tensor measure satisfying
$$
                     \int F_j\cdot\partial_i W\,dT^{ij}=0                \tag{1}
$$
for all smooth fields $W$. On any open region where its density with respect to total variation has rank at most one almost everywhere, its support has empty interior. In particular if that rank condition holds on a dense open subset of $M$, **the whole measure vanishes**. Indeed the support then has empty interior globally, so the previous equilibrium lemma applies.

For the local assertion it suffices to work off the interfaces and at nonzero Gaussian curvature. Those points form an open dense set by the finite-order condition. At positive curvature the normal equation $\mathrm{II}:T=0$ eliminates every rank-one density.

On a saddle rectangle use the coordinates, integrating factors and measures of [the transport argument](./R940-a-locally-optimal-physical-motion-needs-an-open-set-of-peak-labels.md#transport-on-a-saddle-patch). The mixed component vanishes. The two rescaled diagonal measures satisfy
$$
                  \partial_r a=\beta b,\qquad \partial_s b=\gamma a.    \tag{2}
$$
Here $\beta,\gamma$ are smooth, and vanishing identically of either coefficient in an open rectangle would force straight segments by the equations for $F_{rr},F_{ss}$. Thus the open set where $\beta\gamma\ne0$ is dense in the saddle patch. Work inside any rectangle compactly contained in this open set.

Equation (2) gives the decomposition
$$
 \begin{split}
       a&= dr\,\rho_{\rm s}(ds)+A(r,s)\,dr\,ds,\\
       b&= \nu_{\rm s}(dr)\,ds+B(r,s)\,dr\,ds,
 \end{split}                                                           \tag{3}
$$
where the one-dimensional measures are singular and $A,B$ are locally integrable. Indeed write $a=dr\,(\rho+B_r)$ as in the preceding proof. For every $r$ the measure $B_r$ has a bounded variation density in $s$. Hence $dr\,B_r$ is absolutely continuous by Fubini. Split $\rho$ into its absolutely continuous and singular parts and interchange coordinates for the second decomposition.

The rank condition gives $AB=0$ almost everywhere. For almost every $s$ the distributional derivative of the one-dimensional function $A(\cdot,s)$ is
$$
               \partial_r A(\cdot,s)
                   =\beta(\cdot,s)\,[\nu_{\rm s}+B(\cdot,s)\,dr] .       \tag{4}
$$
Indeed the first term of $a$ in (3) has zero $r$ derivative. Test the first equation of (2) by products of test functions in $r,s$ and use a countable dense collection of the $r$ tests on compact subintervals to take a common exceptional set. Thus $A(\cdot,s)$ has a bounded variation representative whose ordinary derivative equals $\beta B$ almost everywhere, by differentiation of the indefinite integral in (4). At almost every point of the set $A(\cdot,s)=0$ this derivative is zero, using density points of the zero set. On its complement $B$ vanishes almost everywhere. We conclude that $\beta B=0$ almost everywhere on the rectangle. Interchanging variables gives $\gamma A=0$.

Consequently $A=B=0$ there, since $\beta\gamma\ne0$. The remaining measures in (3) have zero derivatives in their respective transport directions. Equation (2) forces $a=b=0$ as well. This proves the local support assertion, including for measures with singular parts.

## A simultaneous linear alternative

Write $P$ for the compact bundle of unit tangent vectors in a fixed smooth background metric. A point consists of a label $p$ and a unit vector $u$. For a symmetric tensor write $G[u]=G_p(u,u)$. We have $0<E<1$ by compactness and uniform definiteness. Consider continuous symmetric tensors $B$ on $M$ and continuous families $W_t$ of spatially $C^2$ vector-valued fields with $W_0=0$. The following strict test on $[0,1]\times P$ suffices for descent:
$$
       (1-E) B[u] < G_t[u]+(\mathcal D_{F_t}W_t)[u] < (1+E) B[u].       \tag{5}
$$
The inequalities imply positivity of $B$. Combine an old minimizing tensor pointwise with $B$ in proportions $1-\lambda,\lambda$, and take the motion $F_t+\lambda W_t$. The uniform slack of (5) multiplied by $\lambda$ dominates $\lambda^2 dW_t^T dW_t$ for small positive $\lambda$. A finite smooth partition of unity combines locally constant strictly feasible tensors into a smooth common metric. The same open-cover property at any tolerance strictly above the pointwise optima shows that the infimum over smooth metrics equals the maximum of the pointwise optima.

If (5) is impossible, separate the affine image of the two gaps from the open positive cone of pairs of continuous functions. The separating functional gives finite positive measures $\mu_+,\mu_-$ on $[0,1]\times P$, of total mass one together. Here $+$ refers to the upper bound and $-$ to the lower bound. The resulting equations for all $B,W$ are
$$
 \begin{split}
  &\int B[u]\,[(1+E)d\mu_+-(1-E)d\mu_-]=0,\\
  &\int (\mathcal D_{F_t}W_t)[u]\,d(\mu_+-\mu_-)=0,\\
  &\int G_t[u]\,d(\mu_+-\mu_-)\ge0 .                                    \tag{6}
 \end{split}
$$
For example the first line is forced by unrestricted linear variation of $B$ before intersecting the open cone. It holds for bounded Borel tensors as well, being equality of tensor measures over $M$.

There exists a bounded Borel choice $h$ of feasible tensors at error $E$. To specify one, minimize the squared background norm of the tensor at each point subject to all inequalities at $E+\epsilon<1$. These compact convex feasible sets have uniform positive bounds for small $\epsilon$. The minimizers are unique and continuous. Indeed at a limiting point there is a strictly feasible tensor at the enlarged tolerance, by feasibility at $E$. Mixing a competitor with this strict one approximates it by competitors valid in an entire neighborhood. Compactness and uniqueness imply continuity. Letting $\epsilon$ decrease to zero gives the unique minimum norm choice at $E$, by nested compactness. This pointwise limit is Borel.

Use $B=h$ in (6). The third line is then an equality, and
$$
                  G_t[u]=(1\pm E)h[u]\quad \mu_\pm\text{-a.e.}          \tag{7}
$$
Disintegrate the two measures over the common time marginal of their sum, writing the conditional measures as $\mu_{t,+},\mu_{t,-}$. All spaces are compact metrizable. The identity (7) holds conditionally for almost every time with respect to the time marginal. By taking products of time cutoffs vanishing at zero and a countable dense family of smooth spatial tests in (6), at almost every positive time the measure
$$
           T_t(dp)=\int_{u\text{ over }p}
                  u\otimes u\,d(\mu_{t,+}-\mu_{t,-})(p,u)
$$
satisfies (1). The formula denotes weighted pushforward to $M$. This measure is nonzero because
$$
       \int (G_t-h):dT_t
           =E\int h[u]\,d(\mu_{t,+}+\mu_{t,-})>0 .                       \tag{8}
$$
Strict positivity uses total conditional mass one and the uniform positive bound on $h$.

## Two active rays force stationary area

Fix such an interior time where $\dot G_t$ exists. At a contact as in (7), the time function $G_s[u]$ has an extremum at $s=t$. Hence $\dot G_t[u]=0$. At any fixed label all possible active rays of a given sign are precisely the lines in the kernel of the corresponding semidefinite gap matrix. If that kernel is two-dimensional, every ray is active and $\dot G_t$ vanishes as a tensor there. Two active rays of opposite sign are orthogonal for $h$ and for $G_t$, as generalized eigenvectors with distinct eigenvalues. Their two zero derivative values then imply $\operatorname{tr}_{G_t}\dot G_t=0$.

Thus on the open set where the area derivative is nonzero all the conditional mass over almost every label uses at most one line. This follows directly by disintegrating the conditional measures once more over their spatial marginal. The density of $T_t$ there has rank at most one, also with respect to its own total variation. If this open set is dense then (8) contradicts the rank lemma. This proves the measure restriction. The exceptional-time criterion is measurable. Existence of the derivative in the uniform norm is a Cauchy test on rational time increments by continuity. Vanishing on an open patch can be tested on a countable basis of subdomains.

Removing the indicated times cannot lower the infimum. Otherwise a single smooth tensor strictly feasible at $E$ on the retained times with uniform slack would make the last integral of (6) strictly negative by its first line. In the other direction restriction never raises the infimum.

## Only the two endpoints remain

Suppose all interior times are discarded. A common metric for $G_0,G_1$ at error $E$ exists pointwise if and only if
$$
        \lambda^{-1}G_0\le G_1\le\lambda G_0,
                        \qquad\lambda=\frac{1+E}{1-E}.
$$
Indeed these follow by comparing to any common metric and they suffice by taking $h_*=(G_0+G_1)/2$. We may now use $h_*$ in (7) and (8), since the measures are supported at the endpoints. The final time has positive mass. If all mass were at zero, taking $B=G_0$ in the first line of (6) would contradict its third line.

At the final time every active line is a generalized eigenline of $G_1$ against $G_0$ with eigenvalue $\lambda$ or $\lambda^{-1}$. For analytic maps on a connected sphere the set of labels with two distinct active lines has empty interior unless $G_1=\lambda G_0$ or $G_1=\lambda^{-1}G_0$ everywhere. In fact it is contained in the union of those two tensor equality loci and the simultaneous zero set of
$$
                 \det(G_1-\lambda G_0),\qquad
                 \det(G_1-\lambda^{-1}G_0).
$$
All three loci are closed and any one containing an open patch extends to the whole sphere by analyticity. In the determinant case there would be two everywhere distinct eigenvalues, giving a continuous tangent line field on the sphere. Its unit double cover would have a section by simple connectivity, contradicting the hairy ball theorem.

In either proportional case the final family of contacts for $h_*$ has just one sign everywhere. Its nonzero measure cannot be in equilibrium, as testing (1) with the position field gives zero total trace against $G_1$. Otherwise the rank lemma on the open dense complement of the three loci contradicts (8). This proves the strict decrease, including when the original time set consists only of the two poses.

For piecewise smooth paths the possible corners in time remain in the retained set. For example on a polynomial link of degree $d$ in physical position, suppose each of finitely many connected analytic material cells has some witness point where the area density varies on the link. Stationarity on an open patch implies stationarity throughout at least one such cell by spatial analyticity. At each witness the derivative of $\det G_t$ is a nonzero polynomial of degree at most $4d-1$. Thus the test retains only finitely many interior candidates on that link in addition to its ends. The hypotheses on the cells and the absence of straight segments must be checked for any particular input.