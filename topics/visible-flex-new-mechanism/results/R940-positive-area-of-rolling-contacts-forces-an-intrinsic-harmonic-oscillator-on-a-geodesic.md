# Positive area of rolling contacts forces an intrinsic harmonic oscillator on a geodesic

**Proved.** Let $Y:(M,g)\to\mathbb R^3$ be a $C^{1,1}$ isometric embedding, $g$ smooth on a closed surface, of reach at least $r>0$, and assume $|r^2 K_g|<1$ everywhere. Fix a sign of the rolling ball. If the set of sites whose ball has a second, nonantipodal foot has positive area, there is a nontrivial **unit speed material geodesic** on which
$$
          f=\frac{K_g}{1-r^2K_g},\qquad r^2 f''+f=0.                 \tag{1}
$$
In fact almost all those sites lie on such arcs. No open band, differentiability of the endpoints, or regularity of the family of balls is assumed. For analytic $g$ the equation continues along the entire complete geodesic. Either $K_g$ vanishes identically there, or the geodesic meets the parabolic locus at spacings exactly $\pi r$.

## The contact set as pencils of disjoint arcs

Write $S=Y(M)$, $N$ its unit normal, $B=D_SN$. The Gauss equation gives $\det B=K_g$ a.e. To see the identity at this regularity, mollify $Y$ in a coordinate patch. The first derivatives converge uniformly and the second derivatives in every finite local $L^p$ with uniform bounds. Thus second forms converge strongly in those spaces. For the induced metrics the first derivatives also converge strongly in the same spaces. Write intrinsic curvature with all indices down as a linear combination of second metric derivatives plus terms quadratic in the first derivatives with smooth metric coefficients. It converges as a distribution to that of $g$. The smooth Gauss identities therefore give the asserted a.e. equation. Reach gives $\|B\|\le1/r$.

For a ball touching at two sites with angle $<\pi$, the whole shorter arc lies on the surface, by the [contact arc property](./R940-excluding-antipodal-normal-contacts-at-every-radius-in-the-price-problem.md). One can also see this by taking the chord between the two feet. Every point on the chord has distance less than $r$ from $S$, hence admits nearest projection. The short intrinsic chord comparison gives length distance at most $2r\arcsin(\text{chord}/(2r))$; radial projection onto the supporting sphere gives the reverse and forces the minimizing path to stay on that sphere. For completeness, the upper comparison follows by integrating tangentially toward the initial point: at distance $l<2r$ the surface gradient of the distance to it has length at least $\sqrt{1-l^2/(4r^2)}$ by the ball inequality. Follow unit negative gradient down to zero, integrating this bound. Such paths exist up to the endpoint by compactness and the positive lower bound away from $2r$.

The arc pulls back to a minimizing material geodesic. At a common site of two same-sign arcs the centers coincide. Two different tangent lines there would give a spherical triangle by the same shorter-arc argument applied to nearby feet. This gives an open spherical piece, impossible by the strict curvature bound. Thus the arcs meeting at a site lie on one great circle and on one material geodesic. In particular distinct maximal arcs of the same sign cannot cross. Here only local intervals are needed; endpoints may be shared by collinear subarcs.

Cover all such arcs by countably many local descriptions as follows. Use short smooth transverse segments in material charts with a countable choice of centers, directions and lengths (parallel coordinate segments at rational levels suffice). A given arc contains a transverse crossing in its relative interior. In a sufficiently small chart its geodesic is a graph with bounded slope on both sides of the crossing, over a common coordinate interval. Choose closed positive rational lengths on the two sides for the common graph interval and bounds on slope. Use also rational lower and upper arclengths from the crossing, with the graph condition on a smaller central portion. This permits covering even a given endpoint by a common slightly longer geodesic chart, by retaining the actual possibly truncated contact interval for that crossing. Equivalently one may just use the common graphs in the interior and extend each of their material geodesics for length $2\pi r$ in either direction to parametrize possible endpoints of its component.

In each such group let $z$ be the coordinate on the transversal. The initial slope is a Lipschitz function of $z$ on the selected subset. Indeed writing the material geodesic graph as $y_z(x)$ with crossing at $x=0$, its smooth second-order graph equation on the bounded chart gives
$$
 y_z(x)-y_w(x)=z-w+x(m_z-m_w)+O(x^2)(|z-w|+|m_z-m_w|).
$$
The graphs are ordered at fixed small positive and negative $x$ by noncrossing. Taking the sign opposite to the slope difference for $z>w$, and absorbing the quadratic term, proves the claim. The selected crossing data can be taken compact by closed chart, slope and contact-interval bounds: constancy of the center along a closed subinterval is a closed condition and uniqueness of the slope was proved above. Extend the initial slopes Lipschitzly to the whole transversal.

The resulting unit speed geodesic family $P(z,t)$ is Lipschitz on bounded parameter rectangles by smooth dependence. The endpoints of the maximal interval of constant center containing the central graph lie on two measurable graphs in this rectangle (use closed conditions for constancy up to each rational time). If a component covers the full circle, treat every point as interior and take a finite length covering from the crossing. Otherwise the component has length at most $2\pi r$ since on it the spatial geodesic is a unit speed great arc and $Y$ is injective. Hence the endpoint sets have zero area by Fubini and Lipschitz mapping. It suffices to work on countably many common interior time intervals.

## Jacobi equation on a measurable set of rulings

For almost every parameter pair in these interior rectangles over the selected crossing sets, the initial slope has a derivative and $z$ is a density point of the set. Then $P_z$ is a Jacobi field, by differentiating the smooth geodesic flow in its initial data. Write $J$ for the signed component perpendicular to $P_t$ in a parallel frame. Thus
$$
               J''+K_g(P)J=0 .
$$
The initial transversal guarantees $J(z,0)\ne0$. Its zeros are isolated. The exceptional sites for the Gauss and Weingarten identities have null preimage away from $J=0$ by the Lipschitz area formula since the absolute Jacobian is $|J|$. For almost every such $z$ the Lipschitz center $c(z)=Y(P(z,0))+\sigma rN(P(z,0))$ has a derivative too. On the selected set the very same center holds for every $t$ in the interval. Differentiation at density points and the chain rule thus give, a.e.,
$$
 (I+\sigma rB)Y_*P_t=0,\qquad
 c'(z)=(I+\sigma rB)Y_*P_z.
$$
The transverse principal curvature is $-\sigma r K_g$. Consequently
$$
                 |c'(z)|=(1-r^2K_g(P(z,t)))|J(z,t)| .
$$
For each good $z$ this identity extends in $t$ by continuity. Its constant is positive since $J$ is not identically zero, so $J$ has constant sign. Absorbing that sign gives $J=C/(1-r^2K_g)=C(1+r^2 f)$ with $C\ne0$. Substitution proves (1). Null exceptional parameters map to zero area, giving the claimed coverage. Analytic continuation and the last assertion follow directly from the constant-coefficient equation.
