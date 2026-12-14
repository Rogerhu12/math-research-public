# The true initial diameter and the third axis on all sixteen physical quartic pieces

**Proved by interval arithmetic.** For the same real functions as the [two-intercept verification](./R940-the-two-actual-intercepts-separate-every-positive-time-on-the-sixteen-piece-quartic-chain.md), the diameter of the entire original initial image satisfies
$$
              D_0<2.9868.
$$
Throughout the last $1/1024$ of the exchanged terminal piece the marked distance is greater than $.89640645>.30012268D_0$. At every such parameter except the endpoint itself, if the corresponding images are embedded, the registered image distance is positive simultaneously. Also $.298699>.10000636D_0$, so a tube verification at that physical radius will suffice.

Writing $s\in[0,8]$ for the half-chain coordinate increasing from the middle, the positive third intercept satisfies $z(s)>1.34$ throughout. Consequently **two embedded images of the whole chain are congruent exactly when their unsigned half-chain parameters agree**, including comparisons with the middle. Indeed every horizontal intercept is at most $x(8)<1.336$ by the two-intercept calculation. Comparing an embedded point $s>0$ to the middle, a congruence would give the four distinct axial half-lengths
$$
                  y(s)<x(0)<x(s)<z(s)
$$
on one surface, impossible by the three-length theorem. The earlier result already handled all comparisons away from the middle. This statement concerns image registration allowing reflections. The multiple mirrors also make the exchanged image congruent by a proper rigid motion.

These assertions require no enclosure of metric or curvature errors. Those and the embedding check are still open. Interior modifications preserving all three intercepts, the half-turn symmetries and exchange law, and leaving the initial image unchanged, retain these conclusions.

## Inputs and exact interpretation

[Run 49248203339](https://github.com/Rogerhu12/math-research-public/actions/runs/49248203339), [verifier](https://github.com/Rogerhu12/math-research-public/blob/9aca66371abdcee9763980a5bcb1b027dcce82b4/topics/visible-flex-new-mechanism/scripts/r940_bound_the_true_initial_diameter_after_the_shared_endpoint_correction.py), [workflow and source hashes](https://github.com/Rogerhu12/math-research-public/blob/9aca66371abdcee9763980a5bcb1b027dcce82b4/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml). Geometry and data through the endpoint replacement are exactly as in run 49247090949. The original position code is at 7d10aa45a61f4cafab77267db5e03f5d0b8532a3. The ball basis functions are imported from 5e520b72d99c135b98a11bd85e537f3fa5f49e06. Precision is 184 bits. The physical position code uses only horizontal odd Fourier frequencies and vertical even frequencies in the interior quintic splines. It ignores the old configuration field named `odd_terms` entirely. The ball basis accordingly has zero *additional* modes. Header extraction checks the exact coefficient count. For the third intercept, only the scaled original height and the scalar polar corrections survive at the pole. Use the true weighted midpoint, three corrected inner nodes and two repaired ends of every quartic, exactly as in the earlier computation. All forty Bernstein controls for height exceed $1.34$ by strict ball comparison.

## Initial surface calculation

Divide the northern quadrant into all 198 radial spans of the original thirteen-level union and all 1032 angular spans of the union of a 480-span angular model, all old correction grids and the new 80-span endpoint grid. The latter radial knots are already in the radial union. Use the base position with index 0 and its own corrections, the second block of each old joint correction after the exchange-symmetric block. The latter has a different number of coefficients. Angular models use the tangent Taylor expansion with order-14 remainder over each closed angular interval. The initial primitive is fixed by the half-turn. Evaluate every cubic position spline in its actual angular cell and elevate it to the shared degree-five radial Bernstein basis by six interior evaluations. All original mesh constants denote their decimal values. All physical correction entries are exact dyadics.

With the overall scale divided out, the only remaining terms are vertical. They have the form
$$
 h(v,\theta)=S(v)\left(c_0+\tfrac12 L^2(1-v)^2
                       (c_1+c_2\cos2\theta)\right),\quad
 L=2.285732426255858,
$$
where $S=0$ up to $.58$, $S=1$ from $.91$ onwards and between them $S=10w^3-15w^4+6w^5$ for $w=(v-.58)/.33$. Here $(c_0,c_1,c_2)$ is the sum of the old and new polar rows of the initial pose divided by the original scale. Enclose the full degree-seven expression directly using monotonicity of $S$ and interval products. In particular there is no fit to a lower radial degree for these terms.

Let $V_k$ be the three-dimensional radial Bernstein controls at a fixed material angle prior to the vertical addition, and let $J$ enclose $h$ over the current radial and angular subintervals. At every $v$ the corrected vector is a convex combination of the $V_k+h(v,\theta)e_z$. Thus it suffices to verify for each control, with the angular interval still enclosed,
$$
        V_{k,x}^2+V_{k,y}^2+(V_{k,z}+J)^2
                          <(1.4934/\mathrm{scale})^2 .
$$
Subdivide angular intervals and split radial controls by de Casteljau where necessary. All 204336 initial panels succeeded. The maximum additional angular and radial depths were three and two, respectively. There were 205556 successful local comparisons of the six-control test, counting successful children of attempts that subsequently split angularly. The proof uses success of every root panel, not this count alone. Symmetry gives the full image radius bound $1.4934$, proving the claim about diameter.
