# A scale-independent test for the remaining material shear on a marked torus

Let $g_0,g_1$ be the actual two endpoint induced metrics in the same marked unit torus coordinates. Each sampled or certified form must belong to its stated complete physical family. In two dimensions set
$$
A(g)=\sqrt{\det g}\,g^{-1},\qquad
E_g(\xi)=\min_f\int_{T^2}(\xi+\nabla f)^T A(g)(\xi+\nabla f)\,dx
       =\xi^T H_g\xi .
$$
Here $f$ ranges over periodic $H^1$ functions of zero mean. Positive continuous metrics on a compact torus give coercivity, so each period column has a unique minimizing differential. Gradients and divergences here use periodic coordinates and the coordinate measure $dx$, not an assumed flat physical metric.

Conformal multiplication $g\mapsto s(x)^2g$ cancels exactly in $A(g)$. Pullback by a diffeomorphism isotopic to the identity preserves the periods of each closed one-form as well as its Dirichlet energy. It therefore preserves $H_g$. Any continuous family of material registrations starting at the identity has this property. In particular, for R453 one may use the two original physical surfaces before the R456 area scalings and pointwise area registration.

Suppose the registration of $g_1$ has relative Gram error at most $\varepsilon<1$ against $g_0$. In a $g_0$-orthonormal frame the two relative eigenvalues lie in $[1-\varepsilon,1+\varepsilon]$. The two relative energy-density factors are the square roots of their ratios. Thus $K^{-1}H_0\preceq H_1\preceq KH_0$ for $K=\sqrt{(1+\varepsilon)/(1-\varepsilon)}$. A verified period energy ratio at least $k>1$ in either order forces $\varepsilon\ge (k^2-1)/(k^2+1)$, regardless of any intermediate area scalar or material diffeomorphism isotopic to the identity. In particular a ratio greater than $\sqrt{1000001/999999}$ would exclude the one-ppm target for this fixed pair of physical images and markings. The displayed inequalities alone give no numerical exclusion for R453.

## Two complementary continuous bounds

Let $J(x,y)=(-y,x)$. At each point $A$ is positive symmetric and $\det A=1$, hence $AJA=J$. For a minimizing form $e=\xi+\nabla f$, its flux $Ae$ is divergence free and $\int Ae=H\xi$, by the first variation. The rotated flux $JAe$ is a closed form with harmonic (period) part $JH\xi$. Its flux is $Je$, also divergence free. Uniqueness of the minimizing closed form therefore gives $HJH=J$, so $\det H=1$.

For any two trial periodic scalar potentials form the columns of $D=[e_x+\nabla f_x,e_y+\nabla f_y]$ and the trial energy matrix $U=\int D^T A D$. Direct minimization gives $H\preceq U$. Inverting and conjugating by $J$ gives $U/\det U\preceq H$ in dimension two. Either certificate uses actual continuum integrals. Numerical quadrature alone cannot provide a directed semidefinite enclosure.

There is a correlated lower bound on the difference of energies at two times. Choose any closed trial $e=\xi+\nabla f_0$ and any periodic divergence-free flux $j$. Periodicity gives $\int e\cdot j=\xi\cdot\int j$. Completing the square in the dual energy for endpoint one and using the trial upper bound at endpoint zero yields
$$
 E_1(\xi)-E_0(\xi)\ \ge\
 \int e^T(A_1-A_0)e
 -\int(j-A_1e)^T A_1^{-1}(j-A_1e).
$$
A periodic stream function produces an admissible flux, including its constant component, by $j=-J(\eta+\nabla f_1)$. Unequal per-phase longitude shifts in forming $A_0,A_1$ are allowed if each is constant in space; these translations are isotopic to the identity. All marks must follow the same phase shifts as their actual surfaces. If a directed interval gives a positive lower bound $d$ for this displayed difference and an upper bound $u$ for $\int e^T A_0e$, then the energy ratio is at least $1+d/u$. Both signs are tested by interchanging the two endpoints.

## Numerical search for witnesses

The companion [period-energy estimator](../scripts/3f95_r262_conformal_period_energies.py) consumes a real six-chart factory with its own arguments. It uses periodic, conforming tensor-product Lagrange elements on $q=(j+x)/6$ and $a=u/(2\pi)$, fixes the unique additive constant, and solves for both period corrections. The physical derivatives in these unit coordinates are $6X_x$ and $2\pi X_u$. Element boundaries align with the six native seams. Conforming trial potentials may have jumps in their one-sided normal derivatives; their function values agree, which suffices for $H^1$. The code independently requadratures both complete energies and evaluates the signed coenergy term and negative flux-defect term above. Its potential coefficients, physical identity and quadrature orders identify a numerical witness. A proof at a claimed tolerance needs directed evaluation over the complete domains of the two actual endpoint metrics, including the marked disks.
