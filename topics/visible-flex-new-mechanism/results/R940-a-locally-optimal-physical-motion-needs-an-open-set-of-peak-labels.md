# A locally optimal physical motion needs an open set of peak labels

**Proved.** Let $F_t$ be embeddings of a compact smooth closed surface $M$ in $\mathbb R^3$, continuous in spatial $C^2$ over a compact time interval. Write $G_t=dF_t^T dF_t$ and let $e(p)$ be the smallest $\epsilon$ admitting one positive form $h$ at $p$ with
$$
                (1-\epsilon)h\le G_t(p)\le(1+\epsilon)h
                    \qquad\text{for all }t .
$$
Set $E=\max_M e$ and $K=\{e=E\}$. Suppose $E>0$. At each time assume the following conditions.

* The image contains no nontrivial straight segment.
* Away from a finite graph of regular smooth arcs with intersections only at vertices, the embedding is smooth. At each point off the graph the Gaussian curvature is either nonzero or has some nonzero spatial derivative of finite order.

The graphs need not agree between times. If $K$ has empty interior, arbitrarily small physical changes in the same family topology give a **strictly smaller** maximum relative spectral error against one smooth common metric. The initial embedding can remain fixed, in which case the two hypotheses need only hold at positive times. One can preserve a finite spatial symmetry group as in the [finite graph criterion](./R940-a-graph-of-peak-costs-on-a-locally-optimal-physical-motion-must-support-balanced-straight-bars.md), and all strict geometric margins in that result.

In particular this applies whenever the spatial embeddings are real analytic, with no analyticity required in time. A straight interval on a compact analytic embedded surface would extend to its whole line. Indeed at any finite endpoint of continuation use a local analytic defining function restricted to that line and closedness of the surface. On each component there is a point of strictly positive Gaussian curvature, by touching from inside a containing sphere of positive radius at a point of maximum distance from its center. In tangent graph coordinates the Hessian there is bounded on one side by the definite Hessian of the sphere. Analyticity then excludes infinite-order zeros.

This strengthens the restriction on the **peak labels** from a finite graph to an arbitrary closed set of empty interior. Even a positive-area set of that kind cannot itself sustain the optimal error under the hypotheses. The conclusion concerns the full space of small physical perturbations, with no prescribed finite-dimensional ansatz. It gives no lower bound on the improvement, and does not assert convergence under iteration. For the current finite-element candidates one would first need to verify the spatial hypotheses and the structure of the true peak set.

## The equilibrium problem on a closed set

Fix a time and write $F=F_t$. We will show that, on every closed set $K$ of empty interior, the restrictions of
$$
              \mathcal D_F W=dF^T dW+dW^T dF
$$
for smooth $\mathbb R^3$-valued fields $W$ on $M$ are dense in the continuous symmetric covariant tensors on $K$ in the uniform norm. By Hahn–Banach and measure representation of continuous linear functionals it suffices to rule out a nonzero symmetric contravariant tensor measure $T$ supported on $K$ with
$$
                    \int \partial_i W\cdot\partial_j F\,dT^{ij}=0 .       \tag{1}
$$
Local formulas use a chart and the pushforward measures, with no extra area factor. The representation follows componentwise in a finite system of local trivializations with a partition of unity. All compactly supported $C^1$ tests are allowed by approximation.

On smooth patches the distributional equation is $\partial_i(F_j T^{ij})=0$ in vector notation $F_j=\partial_j F$. Taking its normal part gives
$$
                              {\rm II}_{ij}T^{ij}=0.                     \tag{2}
$$
Its tangential part has divergence as principal part, with smooth terms of order zero.

## The positive-curvature region

On a small positive-curvature patch choose a smooth frame for the two-dimensional kernel of the contraction in (2). In this frame the two tangential equations form a first-order elliptic square system for the two components of the measure. Indeed at a nonzero real covector $\xi$ the principal symbol kills just the symmetric matrices $T$ in this kernel with $T\xi=0$. These would be multiples of one line tensor $v\otimes v$ with $\xi(v)=0$. Definiteness in (2) forces the multiple to vanish.

Here is a local regularity argument to specify the measure version used here. Each compactly localized measure belongs to $H^{-2}$ in two dimensions by boundedness of its Fourier transform. Rescale a small ball to a unit ball and freeze the principal operator at its center, obtaining $P_0$. On the unit ball write the system as
$$
                P_0 u=\sum_j B_j\partial_j u+D u .
$$
The $B_j$ extend by a cutoff from a slightly larger ball with arbitrarily small $C^3$ norms as the original radius shrinks. Use a fixed smooth high-frequency cutoff times the inverse symbol of $P_0$ as Fourier multiplier $Q$. It maps $H^s$ to $H^{s+1}$ by the symbol bound $O(|\xi|^{-1})$ away from zero. The operator $I-QP_0$ has compact Fourier support and is smoothing. On all $H^s$ with integer $-2\le s\le2$, the operator $A=\sum Q B_j\partial_j$ has norm below $1/2$ after taking the ball small enough. This follows by the product rule for integer Sobolev norms and duality, since multiplication is used at order $s-1$.

If locally $u\in H^s$, then for a compactly supported smooth cutoff $\chi$ the expression $(I-A)(\chi u)$ belongs to $H^{s+1}$. Indeed only the smoothing term and $Q$ on zeroth-order terms, including the cutoff derivatives, remain. For $s=-2,-1,0,1$ the convergent inverse series of $I-A$ agrees in both successive spaces. Localizing on nested smaller balls therefore gives $H^2$ and hence continuity. A continuous density supported on a closed set with empty interior vanishes. This proves $T=0$ throughout the positive-curvature region.

## Transport on a saddle patch

Use a small rectangle in smooth asymptotic coordinates $r,s$. These exist by straightening each of the two smooth transverse line fields with a first integral for the other coordinate. Equation (2) gives $T^{rs}=0$, since the mixed second fundamental coefficient is nonzero. Put $a_0=T^{rr}$ and $b_0=T^{ss}$. We obtain
$$
                     \partial_r(F_r a_0)+\partial_s(F_s b_0)=0 .
$$
Both $F_{rr}$ and $F_{ss}$ are tangent. In the basis $F_r,F_s$ write
$$
       F_{rr}=A F_r+C F_s,\qquad F_{ss}=B F_r+D F_s .
$$
After multiplying $a_0,b_0$ by the positive integrating factors
$u=\exp(\int A\,dr)$ and $v=\exp(\int D\,ds)$ respectively, the measures $a=u a_0$, $b=v b_0$ satisfy
$$
                 \partial_r a=\beta b,\qquad
                 \partial_s b=\gamma a,\qquad
                 \beta=-uB/v,\qquad \gamma=-vC/u .                     \tag{3}
$$
Work in an open rectangle $I\times J$ compactly inside this chart, so the measures and the needed coefficient bounds are finite.

### Why a nowhere dense support kills both transfer terms

For $r\in I$ define a measure on $J$ by
$$
                B_r(ds)=\int_{\{x\in I:\ x<r\}}\beta(x,s)\,b(dx,ds).
$$
Then $a=dr\,(\rho+B_r)$ for a measure $\rho$ on $J$. In fact $dr\,B_r$ has $r$ derivative $\beta b$ by Fubini. The difference has zero $r$ derivative, giving a constant measure in the other variable by testing against functions of zero integral in $r$.

For **every** $r$, $B_r$ has a density of bounded variation in $s$. Its distributional derivative in $s$ is the same partial integral with integrand $\beta_s b+\beta\gamma a$, by the second equation of (3). To justify the half-open restriction, take smooth compact cutoffs in $I$ converging pointwise to the indicator of $x<r$, with value tending to zero at the endpoint $r$. No derivative of such a cutoff enters. A one-dimensional measure with measure derivative has a bounded variation density, by subtracting the indefinite integral of its derivative and using the constant-distribution property.

The map $r\mapsto B_r$ is continuous in total variation at every $r$ outside the at most countable atoms of the projection of $|b|$ onto $I$. Also there is a dense residual set of $r$ with $K_r=\{s:(r,s)\in K\}$ of empty interior. Indeed, the $r$ for which $K_r$ contains any one fixed closed subinterval of positive length with rational endpoints form a closed set of empty interior. Remove all such sets and the exceptional atoms.

For any remaining $r$, the measure $\rho+B_r$ vanishes on $J\setminus K_r$. For each little rectangle disjoint from $K$ this holds first on its vertical interval for almost every horizontal coordinate there, then at the chosen $r$ by continuity in total variation. For two remaining coordinates $r,r'$ we conclude that $B_r-B_{r'}$ vanishes on a dense open subset of $J$, the intersection of the two open complements. A function of bounded variation which vanishes almost everywhere on a dense open set is zero almost everywhere on the whole interval. This follows at its points of continuity, whose complement is at most countable for a bounded variation representative.

Thus $B_r$ is constant on a dense set, and by the total variation continuity it is constant except possibly at countably many coordinates. This gives $\partial_r a=0$ as a distribution. Interchanging the coordinates also gives $\partial_s b=0$. In particular
$$
          a=dr\,\rho_1(ds),\qquad b=\rho_2(dr)\,ds,\qquad
                     C a=B b=0 .                                      \tag{4}
$$
This argument uses empty interior, without a zero-area assumption on $K$ or absolute continuity of the original measures.

If $\rho_1$ has a point $s_0$ in its support, then $C(r,s_0)=0$ on all of $I$ by (4) and continuity. Thus $F_{rr}=A F_r$ along this entire coordinate line. The unit tangent is constant and the image contains a straight segment. This is excluded. The second measure vanishes for the same reason. We have proved vanishing on every saddle patch.

## Zero curvature and interfaces

First note that a nonzero stress locally supported on a single smooth arc forces a straight segment there. Take coordinates putting the arc at $s=0$. Tests $W=s\,\phi(r)$ times an inner cutoff in (1) give $F_r T^{sr}+F_s T^{ss}=0$ on the arc, hence both measures vanish. The remaining equation is $\partial_r(F_r T^{rr})=0$ along the arc. A nonzero constant vector density forces the regular tangent along the arc to have constant direction. This uses only $C^2$ regularity of the surface.

In each smooth region the remaining support is contained in the zero set of Gaussian curvature. If it is nonempty there, choose a support point where the finite order of vanishing is smallest in a local smooth chart. Let this order be $m$. Some derivative of order $m-1$ has nonzero gradient at the point, and it vanishes on all support in the chart by minimality. The implicit function theorem now places the nearby support on a smooth arc, already excluded. Off the vertices the graph of interfaces is likewise locally a single arc. Finally a measure on isolated vertices cannot satisfy (1) unless it vanishes, by testing arbitrary first derivatives at each vertex. This proves the density assertion.

## From density to actual physical motion

The [common strict decrease argument](./R940-a-graph-of-peak-costs-on-a-locally-optimal-physical-motion-must-support-balanced-straight-bars.md#a-common-strict-decrease) applies with its graph approximation replaced by the density proved here. For clarity choose a smooth positive $B$ satisfying $EB\pm(G_0-B)>0$ on $K$, by smooth approximation to $G_0$. At every positive time approximate $B-G_t$ uniformly on $K$ by $\mathcal D_{F_t} W$. Thus
$$
                      EB\pm(G_t+\mathcal D_{F_t}W-B)>0
$$
on $K$ and some time neighborhood. At time zero take $W=0$. A finite subcover and convex time averaging give a continuous family $W_t$, zero near time zero, with common positive slack on a neighborhood of $K$. If required, average over the finite symmetry group. The first form of $F_t+\lambda W_t$ is $G_t+\lambda\mathcal D_{F_t}W_t+\lambda^2 dW_t^T dW_t$. Using the same mixture of weights $1-\lambda,\lambda$ of an old minimizing tensor and $B$ proves strict uniform improvement on the neighborhood for small $\lambda>0$. Off the neighborhood compactness and continuity of $e$ give strict slack already. Smooth common interpolation of the strict tests follows by the open-cover argument in the linked proof. Its geometric stability argument preserves all strict margins, including the two displacements at the same witness time. The perturbations need only be continuous into spatial $C^2$.