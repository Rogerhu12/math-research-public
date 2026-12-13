# The saturated geodesic alternative with bounded first derivatives of the material tensors

**Proved.** In the [polynomial-middle problem](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md), let admissible movies approach the infimum $e_\infty$ with uniform strict geometric slack. Write $A_{j,t}=dX_{j,t}^t dX_{j,t}$. Assume for some $L_0<\infty$ and $b>0$ that
$$
       \|\nabla^g A_{j,t}\|_\infty\le L_0,\qquad
               X_{j,t}\cdot N_{j,t}\ge b
$$
for the outward normals. If $e_\infty>0$, there are single near-maximizing poses converging in $C^1$ to an embedded $C^{1,1}$ sphere with a saturated straight segment joining a same-sign scalar contact to an opposite-sign double contact as in [(1) of the straight geodesic theorem](./R940-a-saturated-straight-geodesic-must-join-the-two-types-of-contact.md). With $L$ any uniform spatial Lipschitz bound on $\operatorname{tr}_g A_{j,t}$ relative to $g$, the limiting segment has spatial length at least
$$
                         2 e_\infty\sqrt{1-e_\infty}/L.                 \tag{1}
$$
For $L=0$ the positive-error alternative is impossible. No common time modulus, material third derivatives or modulus for the second derivatives is assumed. The two added bounds are hypotheses on a near-minimizing sequence, not consequences of the definition of that infimum.

## Compactness of the individual positions

In a finite atlas on precompact subcharts the first differentials are bounded and uniformly injective by the fixed metric bounds. The maps are bounded by centering and the upper metric bound. The coordinate derivatives of the first forms are bounded by hypothesis. In the Gauss formula the tangential Christoffel coefficients are therefore uniformly bounded. The second fundamental forms are bounded in the same charts by the uniform lower bound on reach. Thus all second partial derivatives of position are uniformly bounded. Arzelà–Ascoli gives $C^1$ precompactness and $C^{1,1}$ limit immersions.

Such a limit $X$ is embedded. Otherwise $X(p)=X(q)$ with $p\ne q$. Take a small closed disk about $p$ excluding $q$, with boundary mapping a positive distance from $X(p)$ by local immersion. In the approximants the closest point to $X_j(q)$ in the disk image is interior for large $j$. The chord to $X_j(q)$ is normal, nonzero, and tends to zero, contradicting the common normal ball inequality. That inequality passes to the limit as well. The positive support bound persists, choosing compatible orientation. The polynomial-middle alternative now gives a $C^{1,1}$ limiting pose with a nonzero equilibrium measure on its signed maximizing slots.

## Signed area at this regularity

We give the needed extension of the [signed area argument](./R940-a-signed-area-test-for-peak-stresses-on-a-strictly-star-shaped-sphere.md) to a $C^{1,1}$ embedded sphere. More generally the argument works on any such strictly star-shaped sphere with $C^1$ positive $g$ and positive error below one. The measure equilibrium is tested against $C^1$ displacements. Suppose its compact support contains no same-sign scalar contact. On a neighborhood of the support simple eigenlines are locally Lipschitz since the first form is Lipschitz. The closed one-form, atom exclusion, averaging of pullbacks and signed area estimates (2)–(6) in the cited proof go through verbatim: only the $O(h)$ change of the frames, sections and first differential was used. We do not need to test against the merely Lipschitz normal or to assert a curvature value at any given point. In particular for the two positive slot measures the smoothed product tends to zero in integral.

There is a regularity issue in the subsequent flux argument since coordinates made from Lipschitz flow boxes need not be $C^1$. Here are details resolving it. In a smooth chart near a support point let $Z,W$ be Lipschitz nonvanishing sections of the positive and negative eigenlines normalized by $|dX(Z)|=|dX(W)|=1$. Put $U=dX(Z), V=dX(W)$. Absorb the positive scalar weights into measures $\mu,\nu$, equivalent locally with bounded factors to the signed-slot masses for the two signs separately. The equation with respect to coordinate derivatives is
$$
                 \operatorname{div}(U Z\mu)
                         =\operatorname{div}(V W\nu),                  \tag{2}
$$
where $UZ$ denotes the flux with vector value $U$ along $Z$. The unit vectors $U,V$ are orthogonal. For some local constant $C$,
$$
     |\operatorname{div}(Z\mu)|\le C\nu,\qquad
                    |\operatorname{div}(W\nu)|\le C\mu .                \tag{3}
$$
Indeed test (2) with a smooth scalar test times local smooth unit approximations to $U$, obtained by convolution followed by normalization. The approximations converge uniformly with bounded first derivatives. The derivative of an approximating unit vector dotted with $U$ tends uniformly to zero by orthogonality to that unit vector, whereas its dot product with $V$ stays bounded. This proves the first inequality as an order-zero distributional bound. The second follows likewise.

Straighten just $Z$ by its flow $\Phi(x,y)$ from a small transverse segment with parameter $y$. This is bi-Lipschitz on a sufficiently small rectangle. For example choose a coordinate component of $Z$ bounded below by a positive constant, flow from its coordinate-zero segment, and use Gronwall both ways, with return time controlled by that monotonicity. The first equation in (3) transports to
$$
                       |\partial_x\widetilde\mu|\le C\widetilde\nu
$$
for pushforwards of measures by the inverse chart. To verify it on a smooth compactly supported test in the rectangle, use smooth approximating vector fields $Z_n$ converging uniformly with uniformly bounded first derivatives, and the corresponding smooth flow boxes. Their inverses converge uniformly near the test support and are uniformly Lipschitz by the same estimates. Pull the test back by these inverse maps. Its derivative along $Z_n$ is precisely the transported $x$ derivative, and the difference using $Z$ instead tends uniformly to zero. Extend by zero beyond the small chart and pass to the limit. This proves the transport statement, and the identical argument works for vector-valued fluxes.

Convolve in the rectangle on smaller compact subrectangles. The same small-ball comparison with the round averages as in the signed area proof gives $\int\widetilde\mu_\delta\widetilde\nu_\delta\to0$. Hence
$$
          \int|\partial_x(\widetilde\mu_\delta^2)|\longrightarrow0 .
$$
The line oscillation estimate of that proof yields $\partial_x\widetilde\mu=0$. This says that the measure is Lebesgue in the flow parameter times a transverse measure. In the $W$ flow the same holds for $\nu$. The two original measures are mutually singular by the smoothed-product estimate.

In particular $\operatorname{div}(UZ\mu)$ is absolutely continuous with respect to $\mu$: integrate along the $Z$ lines with their product representation, using the bounded one-dimensional derivative of $U$ on each line. The other side of (2) is absolutely continuous with respect to $\nu$, so both vanish separately. It follows that through every point of the support of either measure a local flow line in its support is mapped to a straight segment. Indeed its spatial unit vector is constant along almost every such line, then on those in the support by continuity. This contradicts a point of maximum squared distance to the origin in the compact support, by strict convexity of squared distance on a nonconstant straight line. A scalar contact in the support is necessary.

## Recovering the segment and a genuine target geodesic

In a patch with only one simple active sign the same proof of (3) gives zero divergence along that line directly since the other measure is zero. The single flux is constant in its flow coordinate. Thus the propagation from a farthest scalar contact to an opposite-sign double contact in the straight geodesic theorem works at this regularity, with the same strict convexity and cutoff argument. It yields a straight segment whose preimage has constant $g$-speed after affine parametrization.

We justify the intrinsic geodesic assertion without differentiating $A$ along an exceptional line. The preimage is $C^{1,1}$ by local inverse graphs. Use a variation of this unit $g$-speed curve in a chart with parameter $u$, obtained by adding $u$ times any smooth interior test with fixed ends in coordinates. Spatial velocities vary by $O(|u|)$ uniformly since $X$ is $C^{1,1}$. The old spatial velocity is a constant nonzero vector, so the linear term in the expansion of its speed integrates to zero by the fixed ends. Spatial length therefore changes by $O(u^2)$. For an upper contact the $g$-length is bounded below by this new length divided by $\sqrt{1+e}$, with equality at zero. For a lower contact it is bounded above by this length divided by $\sqrt{1-e}$, again with equality at zero. Either comparison forces zero first variation of $g$-length. The Euler equation for the unit-speed curve gives the geodesic equation in distributions, hence classically by continuity of the Christoffel symbols and the velocity. Its upper-sign global minimality uses just the endpoint chord argument. The change of trace is $2e_\infty$ in the limiting pose and its trace is still $L$-Lipschitz. This proves (1).

Consequently one can replace the single-pose compactness and analytic-limit hypotheses in this setting by the metric derivative and support bounds together with a uniform exclusion of these long straight chords in the limits. For example, a positive uniform distance of every spatial segment of the stated minimum length from being contained in a pose excludes that alternative, since the convergent poses converge in Hausdorff distance. For vanishing infimum this test would need to exclude the indicated alternative at every positive candidate level.
