# Five physical sphere positions with a common metric strictly within one ppm everywhere

**Proved by interval arithmetic.** There are five $C^2$ **immersions** of the same smooth material sphere, in the order $0,9,18,27,36$, with a single smooth positive metric $g$ such that
$$
                 (1-10^{-6})g<F_i^*e<(1+10^{-6})g
$$
at every material point for every one of these positions. The extreme two have marked displacement greater than .8964517327 in the physical units used here. This is a simultaneous whole-surface result for **five stills**. Continuous time, tube and diameter bounds and fixed-input refinement are not asserted here.

## The actual displacement fields

Start with the [fifteen-layer positions and their all-material certificate](./R940-five-positions-on-the-whole-material-sphere-to-1-035-ppm.md). Let $N=191520$, $\theta=q\pi/(2N)$. On the first half quadrant of the upper disk use the rectangle
$$
              .1505\le v\le .171,\qquad 40736\le q\le44992.
$$
The five old positions here are in the order $18,0,9,36,27$. Thus the last two **already** include the paired angular reflection and spatial exchange. On this rectangle independently add to each a vector tensor-product cubic spline. Use the 18 decimal radial knots in rad of the parameter file, and the 29 angular knots $40736+152i$ for $0\le i\le28$. In each variable use all the cubic B-splines whose five consecutive knots are drawn from this list. There are 14 and 25 respectively. The coefficients in the unscaled pivot chart are the binary numbers of island.npy, divided by $10^9$. Multiply the entire resulting map by the original common scale. Extend each change by zero off the rectangle in the half quadrant. Every basis function and its first two derivatives vanish at its outer support endpoints, so the extension is $C^2$.

Extend to the other half of the quadrant by the simultaneous axis exchange and permutation $i\mapsto36-i$. Use the original three mirror symmetries to extend over the sphere. The supports miss the axes, diagonal, waist and pole by positive distances. This defines genuine physical corrections with the old polar charts and seam jets. The old positive waist intercepts $x,y$ of the first position are unchanged, with
$$
               .89645173272865 < x-y < .89645173272866
$$
by the TABLE ball. The final position interchanges the two intercepts. One opposite label pair therefore changes its Euclidean separation by $2(x-y)$. The triangle inequality forces a maximum displacement at least $x-y$ under every rigid alignment.

## Verification

Use [the compactly supported solve and rigorous local test](https://github.com/Rogerhu12/math-research-public/blob/e824a4ad9750dcf6e52ebdce7bbde575d6dc5c2a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e824a4ad9750dcf6e52ebdce7bbde575d6dc5c2a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49155661213, archive 16694380290 SHA-256 f22ef6239163a02e41c04207fb0920b95727de08a1370fff113b051e33d1a24a. The input hashes are the same as in the linked certificate. Output SHA-256 for island.npy is 45237b57c83e7ffcd4df7a7cb766f7609e2274fdaff9e8b7b6c80dc91e568f39, for zones.json edfc0d4418de91654ae77f16a548fc0431d0b9deb4f5f4b2db1db3845d9a7102. The generator fits the five derivative pairs together, adjusting a common tensor in the sampled optimization. The proof is independent of accuracy of the optimizer or of its suggested tensor. For a fresh floating fit use the accompanying interval check on its actual binary coefficients.

All five old panels with relaxed tolerances lie strictly inside the specified rectangle. On its complement the old strict one-ppm tests therefore apply. Inside, take the common refinement including the new radial knots. Its 18 local radial intervals have zero-based indices 222 through 239 in the enlarged grid. The 38 local angular intervals of the old angular refinement already include every new angular knot, since $N/1260=152$. The routine displace evaluates each radial cubic at six distinct interior nodes and converts it to degree-five Bernstein form by inversion in Arb. The angular cubic is evaluated as a polynomial in the normalized Taylor coordinate of the background panel. These are **added to positions before differentiation**.

The [common-metric interval test](./R940-a-common-metric-on-the-entire-material-sphere-for-five-fourteenth-level-positions.md) applies verbatim with these augmented position coefficients. It covered all $38\cdot18=684$ panels, with 1211 accepted leaves, angular depth at most 3, radial depth at most 4 and no tolerance increase or unresolved case. The coefficient tests give a strictly admissible common tensor at each point, including the boundary. Intersecting the open inequalities at each point, extending locally in a smooth chart and applying one smooth partition of unity over the whole sphere gives the claimed $g$. The finite reflection and exchange average preserves the inequalities. Positivity of all five pullbacks follows as well.