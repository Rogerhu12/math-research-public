# A complete fixed-circle disk on the certified sphere

The starting position is the complete embedded Gamma20 sphere with $D_0\le10.045003$ and reach at least $1.01$. Its polar geodesic fan developed a fold on the canonical cap. A pair of scalar Dirichlet equations with circular boundary values gives an independent material map of the whole disk. The physical variations change the same cap in all three world coordinates while preserving the exact seam and regular planar pole.

The disk has a single pole node, complete periodic radial rings and exact physical first derivatives at triangle centroids. The stiffness is assembled from $A=\sqrt{\det G}\,G^{-1}$. Both right hand sides share a factorization, following the earlier complete-disk implementation in source `af19275c7d90492a6ce399a788f878830bda29d6`. For this physical model the prescribed rim is $(\cos u,\sin u)$ and $G$ is the actual tangent Gram. The material map is clamped near the rim by a fifth-degree transition to a radial coordinate having the two prescribed conformal collar derivatives. This clamp is included when differentiating the final map. A finite piecewise-affine map supplies the material seed. A continuous $C^2$ material map with a positive Jacobian still requires a separate realization.

For every world direction let $P$ denote the full physical differential in reference Cartesian coordinates. The responses obey

$$
dG=dP\,P^T+P\,dP^T,\qquad
dA=\sqrt{\det G}\,\bigl[\tfrac12\operatorname{tr}(G^{-1}dG)G^{-1}-G^{-1}dG G^{-1}\bigr].
$$

The harmonic variation has zero boundary values and satisfies the two Dirichlet equations with load $-\int \nabla\psi\,dA\,\nabla W$. Write $D$ for the full gradient of the clamped map in the convention that its rows correspond to reference directions. Then $B=D^{-1}GD^{-T}$ is the actual comparison-coordinate Gram. A radial conformal target $e^{h(|U|^2)}I$ gives the three-entry residual $\log B-h(|U|^2)I$. All world columns include the material derivative of both parts, including $2h' U\cdot dU$. The curvature, pole and collar conditions act on that same radial spline. The code tests the spectral peak, focal matrices, centred diameter and ordinary and opposite ball pairs after each physical trial. The original continuous tube certificate remains attached to its original world until a new world has been checked.

[Original closed sphere](R940-one-actual-negative-annulus-joins-the-exact-broader-product-waist-and-the-full-canonical-cap-with-all-position-two-jets.md) · [Intrinsic geodesic fan](R940-the-intrinsic-polar-geodesic-fan-and-its-transverse-jacobi-fields-test-the-whole-certified-gamma20-cap.md)
