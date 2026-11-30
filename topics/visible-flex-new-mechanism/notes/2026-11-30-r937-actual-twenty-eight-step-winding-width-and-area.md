# Winding, conformal width and area on the twenty-eight-step R937 annulus

Both computations read the twenty-eight-step spatial embedding and the original eight-angle material. They test necessary conditions for a two-dimensional registration preserving the hard boundary labels. The previously certified curvature failures on this embedding remain in force.

## One common winding

At relative Gram tolerance $10^{-6}$, the lifted length tests for momenta $-1/3,0,1/3$ leave the integer interval $[0,0]$. A degree-one registration respecting the registered hard ends would therefore have to use zero relative winding. For momenta $-2/3$ and $2/3$, the computation enclosed the fixed-material lengths and left the physical path upper bounds unresolved. The three successful physical upper bounds are in the public return. Winding zero remains available.

Public run [46347081142](https://github.com/Rogerhu12/math-research-public/actions/runs/46347081142), job 141611793488, completed at 03:40:36 UTC on 2026-11-30. Source 1d3a350aebb317d269416b58a0d51fb7ec10ff4f. Artifact 15344234658, 74861 bytes, SHA-256 84e6b4f0a5b4b9806af91895435066035c99139c8d7bcd0d621890ba21693794.

## A degree-one angular test and the two areas

For a continuous piecewise bilinear angular lift $\psi=\phi+v$ of degree one, the Thomson bound for the conformal width of the physical annulus with induced metric $h$ is
$$
 B_h\ \leq\ \frac{1}{2\pi}\int
 \frac{|\psi_\phi X_t-\psi_t X_\phi|^2}{|X_t\times X_\phi|}\,dt\,d\phi .
$$
Quadrature of the test energy yielded 1.2589753393781087. Outward integration enclosed the whole fixed target in 663 radial cells. The four physical sectors retained respectively 490, 960, 314 and 800 cells where the lower bound for $|X_t\times X_\phi|$ reached zero. The full integral's upper bound remains unresolved. Integration of the two areas using the same tangent boxes and target cover gave a lower bound of zero on the relative Gram error.

The public archive includes the periodic coefficient table. Its energy can be differentiated with respect to spatial coefficients while the test function is held fixed on the raw material labels. Such an energy can change under a tangential Cartesian variation. A derivative of the optimized conformal width requires stationarity or a separate variational argument. A diffeomorphic reparametrization of a fixed physical annulus preserves its total area and optimized conformal width.

Public run [46348265745](https://github.com/Rogerhu12/math-research-public/actions/runs/46348265745), job 141615600275, completed at 04:06:08 UTC on 2026-11-30. Source 8fad01dd4241c01230f5e8c700355e8be73f8457. Artifact 15346082150, 553941 bytes, SHA-256 8eef67116b273be8fc332840830f0276a2e47cef72282844a66d60b6bd3abe0c.
