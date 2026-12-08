# An exact two-field splitting on one registered material grid

Fix the complete physical hemisphere truncated in the regular polar logarithmic coordinate, together with a constant correction trace on the outermost polar ring. Let $G$ be the positive Dirichlet coefficient matrix of determinant one. Use the same physical chart, integration weights and pointwise matrices for every field being compared. The waist Green value is zero, and the variable polar correction trace has one value $v_*$. Write $h=dx+d\theta$, with periodic single-valued angular correction, and $R(a,b)=(-b,a)$. Define the measured squared defect by
$$
 B(v,\theta)=\int (dv-RGh)^T G(dv-RGh).
$$
Because $G R G=R$, the cross term is independent of the physical metric. Cellwise Stokes and periodicity give $\int dv\cdot R h=2\pi v_*$. Adjacent oriented edges cancel, the waist is at zero and the angular degree at the polar ring is one. Hence
$$
 B(v,\theta)=\int dv^TG\,dv -4\pi v_* + \int h^TGh .
$$
On a rectangular biquadratic cell the oriented wedge product is of degree at most three in each coordinate. The quadrature used here integrates that contribution exactly, including on nonuniform material partitions.

Let $(v_1,\theta_1)$ solve the Green and degree-one flux equations in an enriched finite space containing an earlier pair $(v_0,\theta_0)$. The coarser functions can be any admissible functions in the enriched space. They need not have solved the original PDE at this physical shape or with this finer quadrature. The Green weak right-hand side is $2\pi$ times the test value at the polar trace; the degree-one flux equation is stationary against periodic corrections with the harmless additive constant fixed. Testing with the differences gives
$$
 B(v_0,\theta_0)-B(v_1,\theta_1)
 = \|d(v_0-v_1)\|_G^2+\|d(\theta_0-\theta_1)\|_G^2 .
$$
This separates an algebraically resolved component of the discrepancy from the remaining one. The equalities also hold if the parent material shape has changed, provided both pairs are reevaluated on exactly the same current physical geometry and same quadrature. An earlier printed scalar at another shape or on a different cubature cannot be substituted for the first term.

The eighteenth two curved grids had radial cell counts $(6,8,28,12,12,13)$ and $(10,14,48,20,20,20)$ before the extra side nodes were added. They shared a physical map and a chart but their radial spaces were not nested. Here the original higher grid is retained literally and selected angular and radial intervals are subdivided. Its biquadratic function is prolonged by polynomial evaluation, preserving the single polar unknown and the periodic angular seam. The previous Green and flux PDEs need not be repeated. The enrichment checks the equality on one common Gaussian quadrature, then tests both sets of fields again by a different quadrature. A rigorous continuous defect still requires enclosures of those physical integrals or another integration-error bound.
