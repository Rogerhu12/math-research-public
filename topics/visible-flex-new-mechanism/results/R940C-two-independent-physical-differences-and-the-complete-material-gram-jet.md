# Two independent physical shape differences and exact completion of their material first jets

The [single scalar interpolation](R940C-the-two-material-slopes-of-an-interpolation-between-two-macroscopic-spatial-positions.md) supplies values and slopes of one coefficient for two complete measured positions. With three positions one may instead vary two coefficients on the same material. The pointwise completion below gives an open feasible set when the two physical differences are independent. It also gives the differential equations that a common coefficient field must actually satisfy. The [two-scalar frame development](R809-two-scalar-spatial-frame-and-actual-two-cap-material-development.md) remains the registered reconstruction from a spatial frame; here the inputs are already defined Cartesian positions.

Let \(g\) be a positive \(C^1\) material metric on an open coordinate chart, and let \(X_0,X_1,X_2\) be \(C^2\) maps into \(\mathbb R^3\). They need not already induce \(g\). Put
\[
 V_1=X_1-X_0,\qquad V_2=X_2-X_0,\qquad
 V=(V_1,V_2),\qquad
 Y=X_0+w_1V_1+w_2V_2 .
\]
All values and derivatives refer to the same material label. Work first on the open set where the two columns of \(V\) are independent. The functions may depend on physical time; the statements hold at each actual time, without changing the labels or prescribed metric.

## Pointwise completion

Choose locally an orthonormal matrix \(U\in\mathbb R^{3\times2}\) spanning the columns of \(V\), let \(e\) be a perpendicular unit vector, and set \(K=U^\top V\). Thus \(K\) is invertible and \(UU^\top+ee^\top=I_3\). Choose \(G\in\mathbb R^{2\times2}\) with \(G^\top gG=I_2\). For fixed coefficient values \(w=(w_1,w_2)\), write
\[
 B=dX_0+w_1\,dV_1+w_2\,dV_2,\qquad
 a=e^\top BG,\qquad C_0=U^\top BG.
\]
Here \(B\) has its two material tangents as columns and \(a\) is a row. The actual differential is
\[
 dY=B+V\,Dw,\qquad
 (dY\,G)^\top(dY\,G)
   =a^\top a+C^\top C,\qquad
 C=C_0+K\,Dw\,G .
\]
Since \(K\) and \(G\) are invertible, the four entries of \(Dw\) give every real \(2\times2\) matrix \(C\) at that one point. Consequently
\[
 \boxed{\ \min_{Dw}\left\|G^\top(dY^\top dY-g)G\right\|_{\rm op}
              =\max\{0,\ |a|^2-1\}.\ }
\]
For a proof, the largest eigenvalue of \(a^\top a+C^\top C\) is at least \(|a|^2\). If \(|a|^2\le1\), take \(C^\top C=I_2-a^\top a\) and the error is zero. If \(|a|^2>1\), choose \(C^\top C\) to be the orthogonal projector onto the line perpendicular to \(a^\top\). The two resulting Gram eigenvalues are \(|a|^2\) and \(1\), giving equality in the lower bound.

For fixed values \(w\), exact completion is therefore equivalent to \(|a(w)|^2\le1\). In the native material coordinates this is
\[
 g-B^\top ee^\top B\succeq0.
\]
The vector \(e\) depends on the two supplied position differences, not on \(w\). Hence \(a(w)\) is affine in \(w\), and its feasible value set is the inverse image of the closed unit disk under an affine map. It is convex; it can be empty, unbounded or degenerate. On a nonempty compact convex permitted value set \(W\), the least pointwise first-jet error is
\[
 \max\{0,\ \min_{w\in W}|a(w)|^2-1\}.
\]
The minimization in this expression is a convex quadratic problem. A restriction on the values throughout a neighborhood, such as a coefficient lying on the boundary of \(W\), may impose additional derivative conditions. The pointwise formula is then a necessary lower bound. It does not exclude an improvement using other Cartesian controls.

## Every completed first jet and the choice closest to the current tangents

Let \(S=I_2-a^\top a\succeq0\) and let \(R=S^{1/2}\) denote its symmetric positive square root. Every matrix satisfying \(C^\top C=S\) has the form \(C=OR\) for some \(O\in O(2)\). For singular \(S\), extend the isometry from the range of \(R\) to its orthogonal complement to obtain \(O\). Thus all exact derivative completions are
\[
 \boxed{\ Dw=K^{-1}(OR-C_0)G^{-1},\qquad O\in O(2).\ }
\]
The two components of \(O(2)\) must both be allowed in this pointwise classification. Choosing one of them independently at each label does not give a smooth coefficient field.

One useful proposal minimizes the change in the *normalized planar tangent matrix*, \(\|OR-C_0\|_F\). If \(C_0R=L\Sigma H^\top\) is a real singular value decomposition, \(O=LH^\top\) is a minimizer over \(O(2)\): after expanding the square, the only variable term is \(-2\operatorname{tr}(O^\top C_0R)\). If a component of \(O(2)\) is prescribed, use the corresponding signed Procrustes choice and keep its larger cost if necessary. This is a choice of a target first jet, not a solution of the spatial differential equations.

For example, on a compact subset with smallest singular value of \(K\) at least \(\mu>0\), the target satisfies
\[
 \|Dw\|_{\rm op}
 \le\mu^{-1}(1+\|C_0\|_{\rm op})\,\|G^{-1}\|_{\rm op}.
\]
This follows from \(\|R\|_{\rm op}\le1\). Near a loss of independence of the position differences, the bound can deteriorate. The original physical interpolation and its independent Cartesian controls still make sense there; the divided formula is not required to define the physical candidate.

## The common coefficient field and its exact compatibility condition

In the strict region \(|a|^2<1\), \(R\) is positive definite. Fix a local component of \(O(2)\), write a local angle lift \(O=O(\theta)\), and define
\[
 \Theta(p,w,\theta)=K^{-1}\{O(\theta)R(p,w)-C_0(p,w)\}G^{-1}.
\]
The actual position \(Y=X_0+Vw\) induces \(g\) on a chart if and only if a single coefficient function \(w\) satisfies
\[
 \partial_i w_\alpha=\Theta_{\alpha i}(p,w,\theta),
 \qquad \alpha,i\in\{1,2\},
\]
for an appropriate local \(\theta\). In the reverse direction, use \(O=CR^{-1}\). If \(Y,w\) are \(C^2\), this matrix is \(C^1\), orthogonal, and has a local \(C^1\) angle lift in one component. The forward implication follows by substituting the actual derivative into the completed Gram tensor. Positivity of \(g\) then ensures immersion on that chart.

For a \(C^2\) solution, equality of mixed derivatives gives the two explicit curl conditions
\[
\begin{aligned}
0={}&
 \partial_{p_1}\Theta_{\alpha2}
 -\partial_{p_2}\Theta_{\alpha1}\\
&+\sum_{\beta=1}^2
 \left(
  \partial_{w_\beta}\Theta_{\alpha2}\,\Theta_{\beta1}
 -\partial_{w_\beta}\Theta_{\alpha1}\,\Theta_{\beta2}
 \right)
 +\partial_\theta\Theta_{\alpha2}\,\partial_1\theta
 -\partial_\theta\Theta_{\alpha1}\,\partial_2\theta .
\end{aligned}
\]
The \(p\)-derivatives here hold \(w,\theta\) fixed. They use the two material jets of the three input positions and the first derivative of the prescribed metric. When the two linear equations in \(\partial_1\theta,\partial_2\theta\) are invertible, they determine those derivatives; their own compatibility and any global periods still have to be satisfied. Solving the pointwise Gram completion or these two linear equations alone establishes no global isometry. At \(|a|=1\), use the undivided equation \(C^\top C=I-a^\top a\), which remains valid. At a loss of rank of \(V\), use \(dY=B+V\,Dw\); the one-difference formula applies when the span has rank one.

For clarity, every evaluated physical two-jet must be the derivative of the same coefficient field:
\[
 Y_{ij}=X_{0,ij}+
 \sum_{\alpha=1}^2
 \left(
  w_\alpha V_{\alpha,ij}
  +w_{\alpha,i}V_{\alpha,j}
  +w_{\alpha,j}V_{\alpha,i}
  +w_{\alpha,ij}V_\alpha
 \right).
\]
In particular, the two terms involving first derivatives of \(w\) belong in the actual second form.

## Use with the returned large spatial fields

Take three of the actual globally defined Cartesian fields supplied by the two [measured alternatives](R940C-actual-return-of-the-periodic-bend-and-180-spatial-coordinates.md) and their complete native bend variants, after recovering their common material labels. Their differences supply \(V_1,V_2\). At an independent pair, the completed derivatives above give targets for two globally smooth scalar functions. Values and both material slopes must be fitted using the same spatial and temporal basis coefficients for each function. All resulting first and second derivatives are then those of \(Y\) itself. The remaining full Cartesian coordinates can change together with this fit.

A smooth fit of pointwise targets is a physical proposal. Its actual Gram tensor can have a nonzero residual, which must be retained in the subsequent solve. Curvature, both ordered normal-ball comparisons, both components of the labelled rigid-motion quotient, and an independent unlabelled whole-image bound are evaluated on this same proposal. Nothing here moves a material label while keeping the spatial image fixed.

If all three fields agree initially, every mixture has that same initial position. Alternatively, coefficient functions vanishing at initial time preserve \(X_0\)'s initial position. In other cases the initial position changes and its full diameter must be bounded anew. Global chart agreement and joint \(C^2\) dependence on time come from the actual input fields and globally defined coefficients; local choices of \(O\) are only fitting targets. The finite spectral observations of the parents do not establish continuous metric, embedding or reach conditions for a new mixture.
