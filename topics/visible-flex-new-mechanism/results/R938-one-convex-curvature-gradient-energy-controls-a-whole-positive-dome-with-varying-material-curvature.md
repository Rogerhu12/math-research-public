# A single convex energy controls the full Gauss equation on a pole cap with varying positive curvature

Let \(g=dt^2+p(t)^2du^2\) on a regular polar disk, where \(t\) is physical arclength out from the pole, \(p(0)=0,\ v=p',\ v(0)=1\), and \(K=-p''/p\). Assume a regular extension of the metric in Cartesian polar coordinates at the pole, \(p>0\) elsewhere, \(p\in C^2\), and \(K\) is continuous and piecewise \(C^1\) with integrable derivative. Take \(K>0\) in the interior. A parabolic outer edge is allowed by continuity. Assume half-turn symmetry and the angular regularity of the [signed curvature-gradient identity](R938-a-signed-curvature-gradient-balance-for-a-complete-waist-to-pole-annulus.md). In particular smooth angular data, bounded polar second form and piecewise smooth Codazzi fields with summably differentiated Fourier series suffice. Put \(C=v^2+p^2 K\) and assume \(\max C<4\). This is a convenient nonresonance condition for the first nonconstant material frequency \(k=2\).

Fix two physical rim traces \(\ell,m\); these are the angular normal curvature and mixed curvature in the frame given by the unit angular tangent and the outward meridian tangent. With a fixed metric and normal, the space of periodic, pole-regular solutions of both Codazzi equations with those traces is affine. The [full signed moment construction](R938-one-signed-moment-per-frequency-registers-a-whole-mixed-curvature-polar-disk-to-the-actual-shoulder.md) is an example that does not require analytic angular data. Write the eigenvalues of the shape as \(H\pm |y|\) in the conformal polar frame. Thus \(E=H^2-|y|^2-K\) is its signed Gauss error. Use the normal giving the positive branch. Impose the pointwise second-order cones
\[
        \|(\sqrt K,y)\|\le H,\qquad H+|y|\le B .                       \tag{1}
\]
They give \(E\ge0\) throughout, including a parabolic edge.

## The increasing-curvature part

Write \(L=p\ell=L_0+\operatorname{Re}\sum L_k e^{iku}\), \(M=p^2m=M_0+\operatorname{Re}\sum iB_k e^{iku}\), and \(D_k=(v/p)B_k-kL_k\); the sums use positive even \(k\). The radial weight \(B\) in (1) and these Fourier coefficients \(B_k\) are distinct quantities. With
\[
 W=L_0^2+v^2+M_0^2/p^2+
 \tfrac12\sum_k\!\left(|L_k|^2-\frac{|D_k|^2}{k^2-C}\right),
\quad
 J_{a,b}=\frac12\int_a^b p^2 |K'|
                  \sum_k\frac{|D_k|^2}{(k^2-C)^2}\,dt ,
\]
\(J\) is a nonnegative convex quadratic functional of the chosen Codazzi field. At each nonresonant circle, \(W\) uses only \(\ell,m\) and the given metric. Boundedness of the physical second form at the pole implies \(W(0)=1\), also for this varying \(K\). Indeed \(v\to1,\ C\to1,\ M_0=O(p^2)\), and the sum of divided squares is \(O(p^2)\) by Parseval and the bound on \(k^2/(k^2-C)\). This also justifies taking the pole limit in the integral identity; for bounded fields the sum in \(J\) is \(O(p^2)\) near the pole and \(K'\) is integrable. Under a reversal of the radial coordinate, convert the sign of \(v,m\) together before using the derivative identities.

If \(v>0\) in \(0<t<t_R\) and \(K'\ge0\) there, a positive shape with \(\|II\|_{\rm op}\le B\) and the full Gauss equation exists with the given Codazzi data **if and only if** a Codazzi field satisfies (1) and the single convex constraint
\[
                         J_{0,R}\le1-W_R .                             \tag{2}
\]
Here \(W_R\) is known from the fixed rim. To see this, the signed identity gives
\[
              \frac1\pi\int_{0<t<t_R}v E\,dA=W_R-1+J_{0,R}.             \tag{3}
\]
The two sides of (3) are respectively nonnegative and nonpositive under (1)--(2). Continuity gives \(E=0\) everywhere, including at \(v(t_R)=0\) if the equator is an endpoint. The converse follows by the same identity. The feasible positive field is unique: its feasible midpoint with any other solution is also exact, and strict convexity of \(\|(\sqrt K,y)\|\) in \(y\) gives equality of the fields on the positive interior and hence on its closure. Constant \(K\) gives \(J=0\), recovering the [spherical-core test](R938-a-convex-Gauss-inequality-and-one-rim-value-determine-a-whole-spherical-core.md).

## A full dome that turns past the equator

Suppose \(v>0\) before \(t_e\), \(v(t_e)=0\), and \(v<0\) between \(t_e\) and the outer rim. Let \(K'\ge0\) up to \(t_e\), \(K'\le0\) after \(t_e\). Use the same positive Codazzi field, including continuous common traces at the equator. The exact Gauss equation is equivalent to (1) and
\[
             W_e+J_{0,e}\le1,\qquad W_e+J_{e,R}\le W_R .                \tag{4}
\]
Indeed (3) applies before the equator, while after it the signed identity gives \(\pi^{-1}\int_{e<t<R}|v|E\,dA=W_e-W_R+J_{e,R}\). Each integral is independently nonnegative and hence zero under (4). An exact field attains equality in both. The criterion includes \(K=0\) at the outer boundary, provided the positive interior reaches that boundary. If either monotonicity or definite sign fails on a separate transition outside this dome, that region still requires its own Gauss equation and matching.

For a linear or conic search one need only prescribe the **nonconstant angular normal-curvature trace at one equator**, in addition to the two outer traces. Indeed \(M_0=0\) by regularity at the pole and the mean Codazzi equation. With \(C_e=p_e^2K_e\) there follows
\[
 W_e=L_0(e)^2-\frac{C_e}{2}\sum_{k>0}\frac{|L_k(e)|^2}{k^2-C_e}.
\]
Fixing \(L_k(e)\) for all nonzero \(k\) leaves the mean and all shear components at the equator free and makes both constraints in (4) convex. Equivalently an outer search can vary this one real periodic trace, solving a convex problem at each fixed choice. With the trace free the scalar constraints (4) remain exact; convexity of their sublevel sets is not asserted. By developing the two forms on the simply connected disk, an exact field gives one immersion; a spatially prescribed rim must also satisfy the angular frame equation with the registered traces. The result does not provide the additional hyperbolic donor extension to a parabolic edge or guarantee that prescribed boundary data are feasible. Quantitative embedding, closed normal radius and the material phase condition still belong to the assembled sphere.

## Residuals

If (1) holds and the right side of (2) is enlarged by \(\delta\ge0\), then \(0\le\int vE\,dA\le\pi\delta\). For (4), enlarge each bound by \(\delta_1,\delta_2\) to obtain \(0\le\int|v|E\,dA\le\pi(\delta_1+\delta_2)\). If the pointwise test gives only \(E\ge-\eta\), use \(E+\eta\) as nonnegative integrand and add \(\eta\int|v|\,dA\) to the upper bound. Off the equator division by a lower bound for \(|v|\) gives an ordinary \(L^1\) bound. Near an equator where \(K\ge K_*>0\), the area of \(|v|<\nu\) there is at most \(4\pi\nu/K_*\), because \(dv=-Kp\,dt\). If the equator is the only zero of \(v\), sufficiently small such bands lie in that neighborhood. With a uniform supremum bound on \(E+\eta\) this controls the unweighted integral; a uniform Euclidean Lipschitz bound, inverse conformal density upper bound and nonvanishing coordinate radius then give the full supremum estimate of the spherical-core test. Nonzero Codazzi errors add their own terms to (3) and (4). All cones and energy bounds here are global statements about the given fields, independently of a sampling mesh.
