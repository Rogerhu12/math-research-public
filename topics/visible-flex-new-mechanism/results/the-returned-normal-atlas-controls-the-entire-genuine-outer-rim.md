# Intrinsic Lipschitz constants for the returned normal atlas and genuine shoulder traces

Let \(\Sigma=\{S_\tau=0\}\) be the corrected analytic entropy torus, with proved reach at least \(\rho\). The finite globally registered native polyhedral torus \(X\) projects homeomorphically to \(\Sigma\). On every face including its traces assume the already returned strict bounds \(|d|\le b<\rho\) for the signed normal-fiber height and \(\nu_X\cdot\nabla S_\tau(\pi x)\ge m>0\) for that face's unit normal. For the actual complete certificate the usable values are \(b=3196430562109/70368744177664\) and \(m=21877597176887/140737488355328\).

Writing \(p_i\) for the minimizing entropy probabilities, \(\mu=\sum p_i c_i\), and \(q_i^2\) for corrected squared site radii, the defining primal formula on the zero set gives
\[
 |x-\mu|^2+\tfrac12\sum p_i|c_i-\mu|^2-\sum p_i q_i^2+\tau\sum p_i\log p_i=0.
\]
The envelope identity is \(\nabla S_\tau=2(x-\mu)\). Consequently \(G=2\sqrt{\max_i q_i^2+\tau\log n}\) bounds the gradient norm on the entire zero surface. An outward rational value for \(G\) is obtained with the already established \(\log 852<7\).

For the intrinsic path metrics of the two *physical* surfaces one has
\[
 \mathrm{Lip}(\pi)\le (1-b/\rho)^{-1},\qquad
 \mathrm{Lip}(\pi^{-1})\le L_*=(1+b/\rho)G/m .
\]
In fact on each closed face \(D\pi=(I-dA)^{-1}P_{T\Sigma}\) (the sign of \(A\) depends on convention). Since \(\|A\|\le1/\rho\), the inverse shape factor has singular values between \(1/(1+b/\rho)\) and \(1/(1-b/\rho)\). Tangential projection restricted to the native face has singular values \(1,|\nu_X\cdot\nu_\Sigma|\), the latter at least \(m/G\). For the forward estimate integrate on piecewise linear paths and take the infimum. For the inverse, take a minimizing geodesic on the compact analytic \(\Sigma\). The projected edges are compact regular analytic arcs, including analytic extension a little past the endpoints as maps, by transversality and the normal tube. Intersection with an analytic geodesic consists of finitely many isolated points and overlapping arcs on each compact parameter interval. This follows locally from analytic identity in a regular chart and by compactness (or finite real analytic stratification). Split there and at vertices. Along a shared projected edge the same derivative control holds by the closed-face bound. Integrate and use the already proved homeomorphism, which supplies the same inverse through every endpoint. Constant paths cause no issue. The constants apply to the native torus itself; a flattened parameter square can have very different distortion.

For either outer seam of width \(w\) the true point \(Q(s)=P(s,\sigma w)+z(s)N(s)\) is a zero of \(S_\tau\). Write \(|z|\le h\), \(|\kappa|\le K\) and \(\nabla S_\tau(Q)\cdot N\ge m_c>0\) from the genuine column certificate. Differentiating the zero equation makes \(Q'\) the oblique projection of \(P_s+zN_s\) into \(\nabla S_\tau(Q)^\perp\) along \(N\). The operator norm is \(|\nabla S_\tau|/(\nabla S_\tau\cdot N)\). The \(N\)-component of the input is discarded. The perpendicular component is \((1-\kappa z)T+z B\). Thus
\[
 |Q'(s)|\le C=(G/m_c)\sqrt{(1+Kh)^2+h^2},\qquad
 d_X(\pi^{-1}Q(s),\pi^{-1}Q(s'))\le L_*C\,|s-s'|
\]
for the shortest material arc. At a Frenet join the one-sided bounds give the same integrated estimate. This includes all true outer material labels, independently of the square interpolation or the apparent polygon.

For an explicitly frozen source knot \((\widehat Q,\widehat n)\), suppose interval evaluation at its genuine label gives \(|\widehat Q-Q|\le e_x\), \(|\widehat n-\nu_\Sigma(Q)|\le e_n\) in the same orientation. If an exact frozen ray hit \(x=\widehat Q+t\widehat n\in X\) is reported and \(a=e_x+|t|e_n\) satisfies \(|t|+a<\rho\), the segment from \(Q+t\nu_\Sigma(Q)\) to \(x\) has length at most \(a\) and lies at distance at most \(|t|+a\) from \(\Sigma\). Project the entire segment. Its first endpoint projects exactly to \(Q\), so
\[
 d_X(x,\pi^{-1}Q)\le L_*\,a/(1-(|t|+a)/\rho).
\]
With these **independently validated** knot errors, every point of a true registered arc over material separation \(\Delta s\) lies in a native intrinsic ball about at least one endpoint witness with radius its error allowance plus \(L_*C\Delta s/2\) (use the larger of the two endpoint error allowances for a uniform bound). Euclidean native triangle boxes intersecting the resulting balls form a conservative cover. Adjacency in the old indexed triangulation can further discard components that do not contain the start witness when one uses an inflated ball containing the connecting path. This is a physical localization bound for adaptive quadrature and for building a continuous true cut, not an assertion that a polygon through 72 frozen samples already equals that cut. It provides no bound on the reach of the modified shoulder or the strain of a completed exterior.
