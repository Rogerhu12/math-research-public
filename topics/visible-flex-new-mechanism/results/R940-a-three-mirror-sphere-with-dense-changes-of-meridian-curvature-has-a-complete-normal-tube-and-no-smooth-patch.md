# A three-mirror sphere with a full normal tube and no \(C^2\) patch

For every \(R>0\) and \(0<\mu<1\) there are \(C^{1,1}\) closed embedded spheres of revolution with all of the following properties. Their reach is exactly \(R\). At almost every point one of their principal curvatures has absolute value \(1/R\). No nonempty open subset of the image is \(C^2\). They can be made arbitrarily close in \(C^1\), in a common material parametrization, to the round sphere of radius \(A=R/\mu\). With \(\mu=1/5\) their diameters approach \(10R\). These are individual shapes. No critical pressure balance, macroscopic motion, or optimizing property is asserted.

### The actual meridian

Let \(L=\pi R/(2\mu)\) and \(\alpha_0(s)=\mu s/R\) for \(0\le s\le L\). Choose a tolerance \(\delta>0\). Partition \((0,L)\) into intervals accumulating only at the endpoints, with each closed interval \([a,b]\) of length at most
\[
 \min\{\delta R/2,\ \mu a/4,\ \mu(L-b)/4\}.
\]
Geometrically graded intervals near the endpoints and a finite mesh in the middle suffice. In each interval choose a measurable set \(E\) of relative measure \((1+\mu)/2\) such that both \(E\) and its complement have positive measure in every open subinterval. One construction enumerates the rational subintervals. In each, reserve two disjoint compact nowhere-dense sets of positive measure, disjoint from the previously reserved sets. Give one set each color, while choosing their measures in a summable budget strictly smaller than the prescribed totals for the two colors. Assign the unreserved points measurably to attain the exact totals.

Set \(\alpha(a)=\alpha_0(a)\) and take \(\alpha'=(2{\bf1}_E-1)/R\) almost everywhere. The right endpoint agrees exactly with \(\alpha_0(b)\). Throughout the interval the difference from \(\alpha_0\) is bounded by \(2(b-a)/R\), so \(\alpha\) extends to a Lipschitz function on \([0,L]\), stays strictly between 0 and \(\pi/2\) in its interior, and satisfies \(\|\alpha-\alpha_0\|_\infty\le\delta\). No open interval admits a continuous representative of \(\alpha'\).

Use cylindrical radius \(\rho\) and height \(z\). Define the upper profile and the outward unit normal by
\[
 \rho(s)=\int_0^s\cos\alpha(v)\,dv,\qquad z(s)=\int_s^L\sin\alpha(v)\,dv,\qquad
 n(s)=(\sin\alpha(s),\cos\alpha(s)).
\]
Rotate about the vertical axis and reflect across the equator. The normals match there and the poles are regular \(C^{1,1}\) graphs. At the north pole, for instance, \(z_\rho=-\tan\alpha\) has zero trace, bounded derivative on a sufficiently small punctured disk, and \(|z_\rho|/\rho\) is bounded by the estimate below. Those are the radial and tangential Hessian bounds for the graph over its horizontal tangent plane.

The outward meridian curvature is \(\alpha'\) almost everywhere and the other principal curvature is \(\sin\alpha/\rho\). Integrating \(1-R\alpha'\ge0\) against \(\cos\alpha\) from zero and against \(\sin\alpha\) toward \(L\) gives
\[
 \rho\ge R\sin\alpha,\qquad z\ge R\cos\alpha,\qquad X\cdot N\ge R .
\]
In particular \(0<\sin\alpha/\rho\le1/R\). Any open \(C^2\) subset would contain a meridian subarc away from the poles and the equator, where the surface meets the meridian plane transversely. That subarc would have continuous signed curvature, contradicting the two essential signs of \(\alpha'\) on every interval.

### The signed normal tube

At offset \(-R<q<R\), the upper profile is \((\rho+q\sin\alpha,z+q\cos\alpha)\). Its derivative exists a.e. and equals \((1+q\alpha')(\cos\alpha,-\sin\alpha)\). Its coordinates are strictly positive in the interior and its support along \(n\) is at least \(R+q>0\). The polar angle from the vertical increases from 0 to \(\pi/2\). Its derivative is \((1+q\alpha')(X_q\cdot n)/|X_q|^2\). Thus, on each compact subinterval of \((-R,R)\) for \(q\), the transformation from \((s,q)\) to (polar angle, \(q\)) and its inverse are Lipschitz with a positive lower bound on the meridian derivative.

Write \(D(\vartheta,q)\) for the offset radial distance along the ray of angle \(\vartheta\) with unit direction \(u\). For almost every pair of arguments, differentiating at fixed world ray and taking its dot product with \(n\) gives \(\partial_qD=1/(n\cdot u)\ge1\). Absolute continuity in \(q\), Fubini's theorem, and continuity in \(\vartheta\) then give the integrated inequality for every ray, including the pole and equator. Each signed offset is embedded and any two distinct offsets are disjoint. A point at distance strictly less than \(R\) from the compact surface has a normal nearest foot, so this injectivity proves reach at least \(R\). The a.e. meridian curvature bound attained in modulus shows reach at most \(R\).

As \(\delta\to0\), the profiles and their unit tangents converge uniformly to those of the sphere of radius \(A\). In the shared spherical material chart the normalized angular scale is \(\rho/[A\sin(s/A)]\). Since \(|\rho-A\sin(s/A)|\le \delta s\) and \(A\sin(s/A)\ge(2/\pi)s\), this scale tends uniformly to one, including at the poles. This gives \(C^1\) convergence on the complete material sphere and uniform convergence of the intrinsic metrics. The true Gaussian curvature on every open meridian interval takes both signs on sets of positive measure. In particular the example is compatible with local regularity theorems that require a *positive open set* in a \(C^{2,\beta}\) intrinsic metric. The [roundness theorem for a \(C^2\) sphere with differentiable curvature](R940-a-closed-sphere-with-one-curvature-saturated-in-absolute-value-almost-everywhere-is-round-under-differentiable-gaussian-curvature.md) uses precisely the extra regularity that fails here.
