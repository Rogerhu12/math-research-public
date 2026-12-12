# R2547. The actual Cartesian poles remain elliptic through the entire motion

At either pole of R2151 the original material coordinates have a regular Cartesian disk chart. Its two coordinate tangent speeds stay above .42728094 and .48394908 respectively. The two true signed principal curvatures have the same strict sign for every clock, and the Gaussian curvature satisfies **$K>.0016596437$**. By continuity and compactness there is a common positive-width elliptic neighborhood of both poles for the entire clock interval.

| Time | $\kappa_1$ enclosure | $\kappa_2$ enclosure | $K$ enclosure |
|---|---:|---:|---:|
|0–.25|[−.516904, −.18305237]|[−.919776, −.28519529]|[.05220567, .475436]|
|.25–.75|[−5.045754, −.03571488]|[−2.835450, −.04646924]|[.0016596437, 14.30698]|
|.75–1|[−5.086922, −.06564067]|[−1.927818, −.03688662]|[.0024212627, 9.80666]|

The signed columns use the representative disk's coordinate cross-product normal. Reflection transports ellipticity and the Gaussian curvature to the other disk. At the polar center the material Fourier coefficients through quadratic order give $P_x=(\alpha,0,0), P_y=(0,\beta,0)$ and a diagonal vertical height Hessian $(h_x,h_y)$. Unallowed native coefficients of the finite degree-two Taylor part are checked to vanish exactly. The added Jacobi modes are differentiated at the origin by their polynomial endpoint identities. Therefore $\kappa_1=\operatorname{sgn}(\alpha\beta)h_x/\alpha^2$ and $\kappa_2=\operatorname{sgn}(\alpha\beta)h_y/\beta^2$. Reconstruct the four signed numerators and common denominator at 1600 bits using the full physical time word. Their Bernstein bounds fix every required sign on each original time slab in one piece. For each quotient take the four combinations of numerator and denominator endpoints after squaring the strictly signed denominator endpoints. Then multiply the signed curvature endpoints. The verifier requires all values to be finite, all lower Gaussian bounds positive and the entire interval covered. The first audit had overwide ball quotients in two pieces. Only the revised outputs below furnish the quantitative table.

[Immutable corrected verifier, run 48952652170](https://github.com/Rogerhu12/math-research-public/commit/e4a15ee3acfe399cbe0748f690b6ab8673b773d4). SHA-256 in time order is `f0b65e022206e2448c32adb44029e209151fb44f187fc6a552cae66a2bb96ef8`, `d7cfa7adaff5f6754c997a7164c3e7b0b1a5f6fc7f4ddeb75925a8b7265ebbde`, `63064602eacc5e515c8426ac5539ad31d5a339c90af636fd131a01dcfa084c5e`.
