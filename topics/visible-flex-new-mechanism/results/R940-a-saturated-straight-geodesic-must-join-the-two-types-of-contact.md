# Any obstruction on a strictly star-shaped sphere needs a saturated straight geodesic joining two different types of contact

**Proved.** Consider a single $C^2$ strictly star-shaped embedded sphere $X$ and a $C^1$ target $g$, with $A=X^*g_{\rm Eucl}$ and spectral error $0<e<1$. Write $\lambda_\pm=1\pm e$. If no displacement gives strict negative first variation on all maximizing directions, then there exist a sign $\sigma$ and a nontrivial $g$-unit-speed geodesic $\gamma:[0,l]\to M$ such that
$$
 \begin{split}
       A(\gamma(0))&=\lambda_\sigma g(\gamma(0)),\\
       \operatorname{spec}(g^{-1}A)(\gamma(l))&=\{\lambda_-,\lambda_+\},\\
       X(\gamma(s))&=X(\gamma(0))+s\sqrt{\lambda_\sigma}\,u
                        \quad(0\le s\le l),\qquad |u|=1 .
 \end{split}                                                           \tag{1}
$$
The open segment may be taken to have just one active line at each point, with strict inequalities on the other eigenvalue. Every point on this segment, including the ends, is nonelliptic on $X$. For $\sigma=+$ this is also a globally shortest path for $g$. If $L=\|\nabla^g\operatorname{tr}(g^{-1}A)\|_\infty$, then $L>0$ and
$$
           2e/L\le l\le \operatorname{diam}X(M)/\sqrt{\lambda_\sigma}.
$$
In particular no assumption on the area of either contact set or on the presence of scalar contacts is needed for strict descent if the image contains no straight segment. One may even have ruled patches, provided the saturated connections (1) are absent.

## A one-sign support has no local farthest point

Take the nonzero stress of the [signed area theorem](./R940-a-signed-area-test-for-peak-stresses-on-a-strictly-star-shaped-sphere.md) and let $S$ denote the compact support of the projected positive mass. The signed area argument ensures that for some sign the scalar-contact set
$$
           C=\{p\in S:A(p)=\lambda_\sigma g(p)\}
$$
is nonempty. Let $D\subset S$ be the closed set where both opposite signs are active. It is disjoint from $C$. In a neighborhood of $C$ only $\sigma$ occurs.

At any one-sign point of $S$ no positive distance to a fixed point $Q$ can be locally maximal on $S$. Otherwise first make the maximum strict by replacing $Q$ by $2Q-X(p)$, using the triangle inequality with equality only at the maximizing image point in this local comparison. Now choose a small relatively compact neighborhood of $p$ with this one-sign property. Near its boundary the distance on $S$ has a strict gap. The equilibrium test $\sigma\chi(|X-Q|^2/2)(X-Q)$ with the new center, high nonnegative increasing cutoff and a further local spatial cutoff gives a strictly positive integral and no negative contribution, exactly as in the [zero-area proof](./R940-straight-segments-cannot-hold-a-zero-area-peak-of-the-fixed-metric-error.md).

## Propagation up to a change in the active set

Choose $Q$ with positive maximum distance on $C$, and choose any maximizer $p$ there. There are points $p_i\to p$ in $S$ having greater distance. For large $i$ these have a unique active line of sign $\sigma$. Locally this line is $C^1$, by simplicity of the extremal eigenvalue. Choose a section normalized to unit speed on $X$. In a flow box the equilibrium equation reads $\partial_x(U\mu)=0$ with $U$ the unit spatial tangent along the line and $\mu$ a positive measure equivalent to the base mass there. Testing with a multiple of $U$ gives $\partial_x\mu=0$ and then $U_x\mu=0$. Thus a whole local line through each support point belongs to the support and maps to a straight segment at unit speed. The same assertion follows by integrating the measure in the flow parameter against a bump of integral one.

Continue both ways from $p_i$ as long as only one simple contact occurs. Along the continuation the sign remains $\sigma$, and all subsegments are on the same straight line. The two travel times are bounded by the spatial diameter, and endpoints exist by compactness and the continuous inverse of the embedding. Each belongs to $C$ or $D$, since otherwise the local flow box continues the segment, with the same active direction and the same unit tangent up to orientation. At least one endpoint must be farther from $Q$ than $p_i$, by strict convexity of squared distance along the line. That endpoint belongs to $D$.

Pass to a convergent subsequence of those endpoints. The straight segments starting at $X(p_i)$ converge to a segment from $X(p)$ to a point of $X(D)$, nontrivial by compact separation of $C,D$. It lies in $X(S)$, with sign $\sigma$ saturated along its tangent. Indeed positions converge uniformly at equal affine fractions and tangent vectors pull back continuously by the inverse differential on the image. Stop at the first point of $D$ and start at the last point of $C$ before it. This gives the stated single-contact interior. The straight segment forces zero normal curvature in its direction, hence nonpositive Gaussian curvature also at the endpoints.

## The two connections and an intrinsic equilibrium

Parametrize this preimage curve by $g$-length. It has constant speed $\sqrt{\lambda_\sigma}$ on $X$ and is a geodesic of $A$. Put $E=A-\lambda_\sigma g$. Its semidefinite sign and saturation give $E(\dot\gamma,\cdot)=0$ throughout. For any vector $w$, $(\nabla^g_w E)(\dot\gamma,\dot\gamma)=0$ since evaluation on a local extension of the tangent has an extremum at this zero. Differentiating $E(\dot\gamma,w)=0$ along the curve shows
$$
  (\nabla^g_{\dot\gamma} E)(\dot\gamma,w)
                      =-E(\nabla^g_{\dot\gamma}\dot\gamma,w).
$$
The connection difference formula and the $A$-geodesic equation now imply
$A(\nabla^g_{\dot\gamma}\dot\gamma,w)=E(\nabla^g_{\dot\gamma}\dot\gamma,w)$, hence $\nabla^g_{\dot\gamma}\dot\gamma=0$. For the upper sign the endpoint chord is $\sqrt{\lambda_+}l$, and every competing curve has $X$-length at most $\sqrt{\lambda_+}$ times its $g$-length. This proves global minimality. The length bounds follow by the chord identity and the change of trace by $2e$.

There is also a global identity. Let $S_\pm$ be the unsigned second-moment tensor measures of the active directions for each sign. Besides the spatial equilibrium one has
$$
           \operatorname{div}_g(\lambda_+ S_+-\lambda_- S_-)=0
$$
in the sense of testing tensor densities. Indeed take $W=dX(Z)$ for an arbitrary $C^1$ tangent field, so the metric variation is $\mathcal L_Z A$. On every active direction of sign $\sigma$ the evaluation of $\mathcal L_Z(A-\lambda_\sigma g)$ is zero by the same semidefinite extremum argument. This gives the displayed identity using $\mathcal L_Z g$.

For a whole movie it suffices to exclude (1) at every maximizing time, with strict star-shapedness there. The compact time argument then gives strict descent by a single world polynomial, retaining the fixed metric and the strict geometric tests. Conversely in the [fixed polynomial middle search](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md), uniform geometric slack and $C^2$ compactness with strictly star-shaped embedded limits require an actual connection (1) at some limiting pose if the infimum is positive. The curve has to join the two specified spectral types in that one pose for the fixed target. The argument does not rule out this limit.
