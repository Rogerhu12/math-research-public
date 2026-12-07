# The complete complementary annulus has a measurable boundary-response and area defect

On the [deep saddle sphere](R940-a-deep-initial-saddle-and-a-positive-disk-on-one-thick-sphere-pass-every-hard-material-pair-distance-at-every-time.md), the known full-time material registrations give two labeled boundaries of the complementary annulus. This calculation uses both real sine and cosine modes through angular order four on both boundaries, including independent constants. It measures the conformal modulus, full boundary energy and the response with a positive area term. The endpoint images are far from compatible with the original material metric in this numerical reference. The calculation also identifies the size of a change that improves these necessary tests.

## An intrinsic test that includes the area density

For boundary functions $f$ define the quadratic form
$$
 L_g^k(f,f)=\inf_{v|_{\partial M}=f}\int_M \bigl(|dv|_g^2+k v^2\bigr)\,dA_g,\qquad k\ge0.
$$
At $k=0$ it depends only on the labeled conformal annulus. For $k>0$ the area density enters separately. If each of two metrics is within relative spectral error $\epsilon$ of one common metric, let $C=(1+\epsilon)/(1-\epsilon)$. Their relative metric eigenvalues lie in $[C^{-1},C]$. Diagonalizing at a point shows that the two Dirichlet densities have ratios in $[C^{-1},C]$, since their eigenvalues are square roots of ratios of metric eigenvalues. The two area densities have the same interval bound. Taking infima with the same boundary registration gives
$$ C^{-1}L_0^k\ \preceq\ L_t^k\ \preceq\ C L_0^k $$
for every $k\ge0$ and every finite boundary-data subspace. The common constant null direction is removed at $k=0$. No angular symmetry is assumed.

The real physical boundary locations are computed from the two exact patches. The interior uses the full radial mesh of the preceding construction at phases 0, 1/2 and 1. The two angular directions of the hard patches are registered by their actual material coordinates, independently of their spherical azimuths. The solver uses full angular periods and three refinements. For the finest annular grid:

| Phase | Annular area | Capacity for unit potential on upper edge, zero on lower | Relative $L^0$ eigenvalues | Relative $L^{12}$ eigenvalues |
| --- | ---: | ---: | ---: | ---: |
| 0 | 46.10962 | 2.85276 | 1 | 1 |
| 1/2 | 41.25744 | 3.20493 | [.74042, 1.35038] | [.99470, 1.00702] |
| 1 | 37.19414 | 3.43002 | [.57044, 1.75848] | [.99877, 1.02398] |

The endpoint massless upper eigenvalue on 64, 128 and 256 angular stations was 1.78754, 1.76569 and 1.75847; its lower eigenvalue was .57251, .57106 and .57045. The finite-$k$ boundary layer converges more slowly; at $k=12$ the upper estimates were 1.16098, 1.06244 and 1.02398. The areas and spectra are numerical. The largest radial correction needed to register a terminal analytic boundary point on the held mesh was $.05582$; the original sphere construction and its rigorous distance proof do not use this interpolated gauge.

## An actual shape derivative and two whole-annulus adjustments

For a minimizer $u$ and another boundary minimizer $v$, the shape derivative of $L^k(u,v)$ has integrand
$$
(\nabla u\cdot\nabla v+kuv)\operatorname{div}_S V
-\nabla u\cdot (DV)\nabla v-\nabla v\cdot (DV)\nabla u .
$$
The code uses the consistent triangle mass matrix and the actual spatial derivative of this energy. It minimizes the sum of squared whitened residuals at $k=0,.5,3,12$ over 66 radial displacements. Their support is in an open band disjoint from both true hard domains; every displacement and both derivatives vanish in their collars. The angular periods and the radial-coordinate constraints retain the entire annulus. Two centered perturbation sizes check the derivative independently. At the midpoint the analytic derivative was $-.00034100765961$ and the smaller-step difference was $-.00034100765952$. At the endpoint the corresponding values were $-.00203767595551$ and $-.00203767595501$.

After 20 accepted work-mesh iterations at each phase, the held midpoint cost fell from $.0028511$ to $.0020040$, and the held endpoint cost from $.0100494$ to $.0074922$. The endpoint area increased from $37.17888$ to $45.59997$ and its capacity fell from $3.43416$ to $3.10149$ on that held mesh. Its massless eigenvalues improved from $[.57060,1.76099]$ to $[.59666,1.68400]$. The required radial motions reached $.5720$ and $.8159$ at the two phases. A new reach estimate for these deformed annuli is outstanding. The remaining response errors are much larger than the common-metric tolerance.

The [physical response source](../scripts/r940_measure_and_vary_the_massive_and_massless_dirichlet_responses_of_the_whole_mixed_curvature_complementary_annulus.py) reuses the finite-element assembly of the previous [full-annulus response implementation](../scripts/r940_measure_the_true_two_boundary_harmonic_response_and_its_physical_shape_derivative_on_the_complete_joined_soft_annulus.py), blob a320e2d44df55c3c7214a4112ea25b7fc6c8cda8. Baseline run 47870973534 reused the archived three physical spheres and produced artifact 16081089833, SHA256 8a8422ec5b488e6929ae394f9b8ebbf7b072497deff8f0ec5b5d9bcf3e1b99a3. Two work meshes initially stopped before optimization because the 56-node colatitude interpolation did not reproduce the exact material rim; source a0ab09ceab6bbf1c1b146160e91c7791643b1c7b / blob 49d87d6d241d9c272129921ca9b4eea4cdc544a6 fixes that trace without relaxing its $10^{-11}$ check. Only the two unfinished adjustments were run in 47871313583; complete midpoint and endpoint fields are artifacts 16083282238 and 16083815259.
