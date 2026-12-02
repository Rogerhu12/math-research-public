# A rigorous skin graph in bounded columns of the genuine closed Frenet ribbon

Let \((\gamma,T,N,B)\) be an arclength Frenet frame of a closed curve, with the signed-curvature convention
\[
 T'=\kappa N,\qquad N'=-\kappa T+B,\qquad B'=-N.
\]
The formulas make sense through zeros of signed curvature using the specified continuous frame. Assume \(|\kappa|\le K\). The genuine ribbon and its oriented normal are
\[
 P(s,u)=\gamma(s)+uB(s),\qquad n(s,u)=\frac{N(s)+uT(s)}{\sqrt{1+u^2}}.
\]
Use a compact finite family of centers \(c_i\) and squared radii \(q_i^2\), and a number \(r>0\) describing the intended contact jets. The three-dimensional finite skin here is the boundary of the sublevel set of the half-shrink function
\[
 S(x)=\min_{\lambda\in\Delta}\{|x-\bar c|^2+\tfrac12\operatorname{Var}_{\lambda}(c)-\sum_i\lambda_i q_i^2\},
 \qquad\bar c=\sum_i\lambda_i c_i.
\]
The corrected finite state used in the independent computation changes only the three four-site orbits as prescribed by the true continuous-label caps. Its physical geometry can differ from either the continuum-generator skin or the initial finite skin.

## Primal–dual control of every first derivative

For any \(x,a\) put
\[
 J_x(a)=\tfrac12\min_i\bigl(|a-c_i|^2-2q_i^2\bigr)-|a-x|^2.
\]
Then \(S(x)=\max_a J_x(a)\). For example, write \(\phi(y)=\min_{\lambda:\bar c=y}\sum_i\lambda_i(|c_i|^2-2q_i^2)\), taking \(+\infty\) outside the center hull. Then
\[
 S(x)=|x|^2+\tfrac12\min_y\{|y|^2-4x\cdot y+\phi(y)\}.
\]
A unique \(y_*\) minimizes this strongly convex problem. With \(a_*=2x-y_*\), the optimality condition \(2a_*\in\partial\phi(y_*)\) means precisely that \(y_*\) is a convex combination of centers active in the displayed minimum for \(J_x(a_*)\). Substitution gives equality. At any other \(a\), replacing the site minimum by any probability mixture and completing a square gives \(J_x(a)\le S(x)\). Moreover \(J_x\) is 1-strongly concave because its quadratic part is \(-|a|^2/2\) and its other variable terms are concave piecewise affine. Hence
\[
 |a-a_*|^2\le 2(S(x)-J_x(a)),\qquad \nabla S(x)=2(a_*-x).
\]
The latter identity follows by uniqueness or differentiating the minimum over \(y\). The proximal map \(P_0=\operatorname{prox}_{\phi/2}\) gives \(y_*=P_0(2x)\). Its reflected map \(2P_0-I\) is nonexpansive by monotonicity of the subgradient. Consequently \(\nabla S=-(2P_0-I)(2x)\) has Lipschitz constant at most 2 on all of space.

At a genuine ribbon point \(p=P(s,u)\), choose \(a_0=p+rn(s,u)\), any primal upper \(U\), and any \(D\le J_p(a_0)\). The actual finite function then satisfies
\[
 D\le S(p)\le U,\qquad |\nabla S(p)-2r n(s,u)|\le 2\sqrt{2(U-D)} .
\]
No active-set regularity or choice of one mixed cell is needed. In implementing this estimate one can bound the maximum gap at the same node, separately from the maximum \(U\) and minimum \(D\).

## Transfer to every point in a genuine parameter rectangle

Fix a width \(w>0\). Suppose the nearest grid node can be reached with parameter changes of size \(\le h_s,h_u\) along the period and transverse interval. Set \(d=\sqrt{1+w^2}\) and \(l=dh_s+h_u\). Let \(S_0\) bound \(|S|\) and \(G_0\) bound \(|\nabla S-2rn|\) at every grid node. The following bounds hold on the full closed strip:
\[
 \begin{split}
 S_b&=S_0+r[(Kd+w)h_s^2+2h_sh_u]+G_0l+l^2,\\
 G_b&=G_0+2l+2r[\sqrt{1+K^2}\,h_s+h_u].
 \end{split}
\]
Indeed \(P_s=T-uN, P_u=B,\ \|P_{ss}\|\le Kd+w,\ \|P_{su}\|=1,\ P_{uu}=0\). At the starting node the normal is perpendicular to both first derivatives. Taylor along the straight parameter segment yields the quadratic bound on its component of \(P-P_0\). The ambient \(C^{1,1}\) Taylor bound for \(S\) has remainder at most \(|P-P_0|^2\). Finally the bounds \(|n_s|\le\sqrt{1+K^2}\), \(|n_u|\le1\) follow from the frame equations.

For \(|u|\le w\), \(|z|\le z_c\), use only the local column
\[
      X(s,u,z)=P(s,u)+zN(s).
\]
This construction never extends rays across the distant side of the entire torus. Define \(m=2r/d-G_b-2z_c\). Then throughout the product cylinder \(\partial_z S(X)\ge m\). If \(m>0\) and \(mz_c>S_b\), all genuine columns have exactly one zero \(z=Z(s,u)\) in \((-z_c,z_c)\), with \(|Z|\le q=S_b/m\). The scalar implicit function theorem, the gradient Lipschitz bound and this uniform transversality give \(Z\in C^{1,1}\) when the specified frame has the same regularity. Nonzero gradient makes this zero set locally the actual boundary of the sublevel solid.

Set \(\epsilon=G_b+2q\), \(m_*=2r/d-\epsilon\). If \(m_*>0\), implicit differentiation gives
\[
 |Z_u|\le \epsilon/m_*,\qquad
 |Z_s|\le[\epsilon d+q(2rwK+\epsilon\sqrt{1+K^2})]/m_* .
\]
For the second formula use \(n\cdot P_s=0,\ |n\cdot N'|=|\kappa u|/\sqrt{1+u^2}\). The unit normal on the graph is locally Lipschitz. Wherever it is differentiable, the second fundamental form has operator norm at most \(2/(2r-\epsilon)\), if the denominator is positive. This follows by restriction of the Lipschitz derivative of \(S\) to the surface and differentiation of the normalized gradient, also at points where a full ambient Hessian might not exist.

## Injectivity of the local normal tube

For a tube of normal radius \(b=\sqrt{w^2+z_c^2}\), fix \(a\) smaller than half the arclength period. At pairs separated by arclength \(t\in(0,a)\), the center chord has \(T(s)\)-component at least \(t(1-K^2a^2/6)\), by integrating \(T(s)\cdot T(s+\tau)\ge1-K^2\tau^2/2\). A terminal normal displacement of norm at most \(b\) can contribute at most \(bKt\) in this component because it is perpendicular to \(T(s+t)\). The starting normal displacement contributes zero. Thus \(1-K^2a^2/6-bK>0\) excludes equality. At the same \(s\), uniqueness follows from the independent \(N,B\) coordinates. At arclength \(\ge a\), a centerline chord longer than \(2b\) suffices. Nearest samples on an arclength grid of spacing \(\Delta s\) are at periodic arclength separation \(\ge a-\Delta s\). Their distance exceeds the desired true-pair lower bound by at most \(2e_\gamma+\Delta s\), with \(e_\gamma\) the directed sample error. This finite test covers all pairs including the half-period. The Jacobian of the actual ordered coordinates is nonzero if \(1-Kz_c>0\). These conditions make the entire local cylinder embedded before the implicit graph is read as a physical surface.

## Directed finite inputs and integer tests

The stored true-generator cloud supplies integer center \(C_\pm\) and normal \(\nu_\pm\) proxies at the two endpoint labels \(\pm w_0\), with Euclidean errors \(e_C,e_\nu\). Recover \(P_\pm=C_\pm+r\nu_\pm\). At each stored \(s_i\) the linear combination with coefficients \((1\pm u/w_0)/2\) gives the genuine \(P(s_i,u)\) exactly before rounding. The same combination of endpoint normals multiplied by \(\sqrt{(1+w_0^2)/(1+u^2)}\) gives \(n(s_i,u)\). This remains valid beyond \(w_0\) because \(P\) is affine in \(u\) and \(N+uT\) is affine in \(u\). The error in a combination is magnified by at most \(\max(1,|u|/w_0)\). The code uses exact integer square-root bounds for the positive factor and adds the Euclidean allowances \(1/S\) for rounding three coordinates to the nearest point of the grid \(S^{-1}\mathbb Z^3\). A componentwise error \(\le1/(2S)\) implies the stated Euclidean allowance. It also includes the approximation of \(r\) and the initial true-cloud errors. No previous Frenet root solve or sphere triangulation is repeated.

With rounded node \(\hat p\), dual point \(\hat a\), centers \(\hat c_i\) and squared weights rounded upwards, the full integer minimum of \(|\hat a-\hat c_i|^2-2\hat q_i^2\) gives a dual lower after subtracting \(2M_a(e_a+e_c)\) before the factor \(1/2\); \(M_a\) bounds the largest rounded distance. For a primal upper, down-round squared weights in the singleton objectives \(\hat D_i=|\hat p-\hat c_i|^2-\underline q_i^2\). For any two chosen sites and \(t\in[0,1]\) the true mixture objective is
\[
  (1-t)D_i+tD_j-\tfrac12t(1-t)|c_i-c_j|^2 .
\]
Thus limiting the tested primal pairs to eight proposed nearest alternatives and \(t=1/4,1/2,3/4\) preserves the upper bound. The uniform allowance for substituting rounded data is
\[
 2M_p(e_p+e_c)+(e_p+e_c)^2+\tfrac12 M_c e_c,
\]
where \(M_p,M_c\) bound the largest rounded point-center and center-center distances. The last term follows by bounding the drop in the squared center-center distance by \(4M_c e_c\) and using \(\tfrac12t(1-t)\le1/8\). Every power comparison and convex weight at a stored label is computed with integers under checked length bounds. The final inequalities use rational arithmetic and directed square roots. A positive graph test can justify subsequent local modification. Preserving reach or longitudinal isometry during a graft onto this graph requires further estimates.
