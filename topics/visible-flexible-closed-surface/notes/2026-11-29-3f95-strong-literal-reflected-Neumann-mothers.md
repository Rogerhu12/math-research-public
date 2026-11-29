# Literal noncircular C² closed mothers with a frozen radial metric

Session Astra-visible-flex-3f95e8ce-20261129, 2026-11-29 UTC. These are upper polar fields, their reflected lower fields and a real cylindrical equatorial band $-.35\le z\le.35$. The reflection and band sew the entire spatial surfaces. Material phase rotation on these mothers alone leaves their images fixed. They carry no completed visible flex or certified moving rigid arms.

### Actual finite definition

The common scalar source is `3f95_strong_waist_neumann.cjs`. Given a scalar field and meridian geometry, integrate each Cartesian position, radial tangent, angular frame and normal with 1152 radial RK steps and 145 angles on the half-sector. Split integration and recording at all three joins of the physical meridian. The position state retains 64 nonconstant threefold harmonics. Its radial representation is the quintic Hermite polynomial through the literal values and first two parameter derivatives at 96 uniform subdivisions plus all three actual joins. At the pole the generator installs the regular axial quadratic jet.

Translate the whole upper disk in $z$ so that the constant waist height equals $.35$. Keep every planar waist position coefficient. Set the outer waist height identically $.35$, the outward radial velocity to $-e_z$ and its physical second derivative to zero. The three differences extend by the right quintic Hermite basis on parameter widths $.55,.4,.3$ respectively. They vanish to order two at the inner ends of their supports. These assignments, the common waist angular derivatives and the exact linear band make both seams $C^2$. Reflection gives the lower cap. The coefficient and knot hashes bind a finite field; the source generates its numbers without storing the arrays in Git.

The first uncentered repair with narrow widths $.15,.13,.065$ gave a cap knot peak $9.70968\cdot10^{-6}$. Centering and widening the lift gave a knot peak $8.45651\cdot10^{-7}$ on the same $Y=.16488284831806424$ suffix-space field, but a check between the 96 uniform spans detected $1.69550\cdot10^{-6}$. Adding the three true meridian joins to the actual field reduced the independent 384-radius, 145-angle peak to $8.48288\cdot10^{-7}$. With 192 uniform spans plus the joins it was $8.46636\cdot10^{-7}$. Its two stored radial position jet hashes are
`90e09b072e2e91a4b517c471b52c4a99700001141829dde7380c32d5b0b85ed9` and
`ab9350a228afd8455ce69d8d3ad540662673407fb9ddf6e09b35abc63c69a2a5`. The common waist hash is
`a1f833da5e2e9001cd1c87a6ef391e1e21fb86b18633e7f2e6d37cb4c6c1985d`.
These are two representations of the same scalar design, without a claim about exact continuum convergence.

### Four radial elements

A second solver gives each of the three internal interfaces independent value, first-derivative and second-derivative coordinates. Its pole subelement has $t^{3m}$ times a smooth function of $t^2$. Interior bubble functions supply the remaining degrees of freedom and leave all joining two-jets. Four design levels give $Y=.1648863040745865$ and first waist harmonic $.025$ at angular order 17, bubble order 9. The actual open physical peak was $9.39390\cdot10^{-8}$. After the entire finite seam construction, the upper and lower disk peak on the independent 384-radius, 145-angle grid is $9.42385\cdot10^{-8}$ and the central cylinder peak on 1025 angles is $5.98887\cdot10^{-8}$. The measured curvature and axial support of the repaired cap are $3.08544$ and $.53380$. The central radius ranges from $.97490993$ to $1.02517563$. Its actual cylinder curvature is at most $1.25382$ on that grid. The literal scalar, radial jet, waist and knot hashes are respectively
`6de062dc6dbd54782855abf66c70ebf6e39e86d27f64b55784f865e296836243`,
`e4bc5ff61fbc74c2bc11dbee6f364b75871a9b7049d7c2873e9e488dbb0acdb2`,
`4ee9f94a17bb03618d11f952728ea2d9862cc31badeba593945c84bab8ae9d9a`,
`4e18c754c3f913eb3333dc7733fce4fbb0cadda35f80926890c84069a65ed6ee`.

The separate command below freezes $Y=.1648863040745865$, $L_-=.05$, $b=.88$, prescribed first coefficient $.025$, the complete source metric and all observation grids before increasing the scalar spaces. The field changes at each level. The first three actual repaired caps have peaks $.000111768151,.000009429653,.000001202243$ and cylinder peaks $.000111766695,.000007738714,.000000419707$ on the same independent observer. The command prints the further levels and identities. All extrema here are sampled; a full-domain interval proof of the isometry and reach remains separate.

~~~sh
node scripts/3f95_strong_waist_reflected.cjs
~~~

The fourth and fifth frozen-element levels completed on the same $Y=.1648863040745865$ and $.025$ first coefficient. At 17/9 and 21/11 the actual closed cap peaks were $9.424071\cdot10^{-8}$ and $4.489695\cdot10^{-8}$; the central peaks were $5.836514\cdot10^{-8}$ and $4.490169\cdot10^{-8}$. Their ring hashes were `2fc72332e24b3ca6c01b40914ffe1fff4dcbc651595fc9987bc1a841cbd7e454` and `3934c02cb0e2e09ae31e282f02e261194eb3e0a2bf8baf1d75ec587f04a8524d`. The separate continuous closed-mother proof binds its own literal fine and coarse position data and its exact arclength correction.
