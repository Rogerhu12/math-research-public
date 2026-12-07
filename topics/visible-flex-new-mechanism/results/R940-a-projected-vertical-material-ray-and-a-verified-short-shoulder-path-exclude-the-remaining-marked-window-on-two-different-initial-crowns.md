# High shoulder paths exclude the certified marked phases on two different initial crowns

Let $S$ be the radius of the spherical bounding core, $R=.998$ its exterior parallel distance, and $\lambda$ the phase of the prescribed terminal hard longitude. The central closed longitude and its marked unit-speed coordinate $l$ are the same in both experiments. Changing $S$ changes the initial wall heights, the rolling circles, the spherical material patch, and the full initial metric.

| Initial $S$ | Complete interval excluded by the new calculation | At $\lambda=.817$ | At $.820$ | At $.825$ | At $.830$ |
|---|---|---:|---:|---:|---:|
| $3.991$ | $[.815,.825]$ | $.154401$ | $.105170$ | $.021201$ | undecided |
| $3.920$ | $[.810,.830]$ | $.271004$ | $.222221$ | $.139076$ | $.055883$ |

The positive entries are rigorous lower bounds on the excess between a terminal chord and a genuine initial material path, after including both terminal placement uncertainties and the full one-ppm allowance. The first interval adjoins the [previous complete high-wall exclusion through $.815$](R940-the-whole-common-height-flat-cylinder-above-the-relative-smoothing-inherits-a-quantified-vertical-direction-cone.md). Together with the low-label intervals through $.76$, this excludes every $\lambda\in[.02,.825]$ on $S=3.991$ for this particular initial metric and this terminal hard annulus. The original $.817$ hard material amplitude lower bound, $2.99369646589$, is genuine and its required cap extension is impossible. The new $S=3.920$ result directly excludes its proposed $.82$ terminal placement. These results leave other initial geometries, other hard motions, and untested later phases open.

## A metric length bound at an individually chosen height

On either raw initial crown, fix a label $l$ and any $h$ with $.30<h\le b_S(l)$. The actual vertical segment from $(C_0(l),.30)$ to $(C_0(l),h)$ lies on the raw wall. Its nearest projection to the smoothed initial surface is a material path to a selected true point $p$. Write $\delta=2\times10^{-18}$ for the raw-to-smooth error and $R_0=.9979996$ for the verified initial normal radius. Projection bounds the initial path length by $\ell/(1-\delta/R_0)$, with $\ell=h-.30$. From the two fixed initial stations $H_-=(C_0(l),.05)$ and $H=(C_0(l),.30)$, Euclidean distances to $p$ bound the corresponding initial intrinsic distances below by $a+\ell-\delta$ and $\ell-\delta$, where $a=.25$. This argument only needs the one raw meridian from $.30$ to this height. It applies above the least wall height elsewhere around the crown.

For $\xi=\sqrt{.999999/1.000001}$, the terminal length $b$ from $H$ to $p$ is bounded by $b_-=\xi(\ell-\delta)$ and $b_+=\ell/(\xi(1-\delta/R_0))$. The distance from $H_-$ to $p$ is at least $c_-=\xi(a+\ell-\delta)$. The known backward hard segment at the terminal time points downwards. For every shortest forward geodesic at that time, Toponogov comparison gives its initial angle $\gamma$ to $e_y$ the bound
$$
 \sin^2(\gamma/2)\le
 \frac{\cosh((a+b_+)/r)-\cosh(c_-/r)}{2\sinh(a/r)\sinh(b_-/r)},\qquad
 r=[2(S+R)-2\delta]/10.
$$
Both actual axial roof poles are present: $Q_z$ at the two fixed horizontal meridian labels brackets the core center height $3.1212$. Thus $2(S+R)-2\delta$ is a lower bound on the initial diameter. It follows that $r$ is a necessary terminal reach and $K\ge-1/r^2$. Given an upper bound $\gamma_+$ from the inequality, put $\theta=\min(\pi/2,\gamma_++b_+/r)$. Integrating the tangent speed on that forward geodesic gives the horizontal position uncertainty
$$
 e_H=r(\cos\gamma_+-\cos\theta)
      +\max(0,b_+-r(\pi/2-\gamma_+)).
$$
Each endpoint may have its own meridian and height. The horizontal chord between their prescribed longitude positions, minus both $e_H$ values, is a lower bound on their true terminal spatial distance. An initial path of length $U$ gives the competing upper bound $U/\xi$. This argument uses no terminal ruling assumption and no equality of the two Levi–Civita connections.

## The actual paths

Four initial paths were varied on the $S=3.991$ wall, canal and roof. Both endpoint meridians and their heights were allowed to move independently. The numerical station counts were 91, 91, 177 and 177. Every proposed vertex was then independently reconstructed with directed arithmetic. Wall heights are true admissible rational heights. Canal angles are rational fractions of the true material fan angle. A spherical station uses genuine core coordinates in the interior of its horizontal rim. A new interval cover of the complete inner meridian and an exact rational winding number certify the latter points. The verifier permits replacing an ambiguous roof station by an actual sphere–canal seam point. The four verified $S=3.991$ routes required zero such replacements. Directed short-chord metric distortion bounds, endpoint smoothing error, and the moving phase's material-arclength registration are paid independently. A representative route used heights $1.39391495$ and $1.39433212$; its whole initial length is below $10.293637$.

For $S=3.920$ we reconstructed all twelve routes on this different surface. Four material words were each tested with scaled interior and endpoint heights, preserved endpoint heights, and absolute input values clipped to genuine new stations. The new generator values, fan opening, sphere normals, real initial positions, winding tests, path lengths and terminal comparison radius were all evaluated on the new input. For the representative scaled first route the endpoint heights are $1.36545422$ and $1.36538825$, its initial length is below $10.228377$, and its horizontal uncertainties are below $.527183$ and $.527125$. The fine four templates carry 31 or 61 actual spherical nodes. No previous spatial path length is transferred between these two metrics.

The $S=3.991$ interval certificate uses 20 leaves with minimum positive excess $.001852$. The independent $S=3.920$ certificate uses 18 leaves with minimum $.005697$. Both use outward rounding to $10^{-6}$ in reported lower bounds. A nonpositive excess from these paths at a later phase is inconclusive.

## Reproducibility

- [Path optimization on the three actual pieces](../scripts/r940_shorten_the_real_crown_crossing_on_its_three_surface_pieces_and_optimize_the_two_material_heights_beyond_the_uniform_outer_slab.py), commit `d50408d109519fc78c44738652935d738b26434b`. Run 47737575127, job 146361115723, artifact 16024896099, 23,453 bytes, SHA-256 `69bea475d4a33552d57a0dbee5fa91c4005c547f933450baedb83cbed38dc469`.
- [Original-radius independent verifier](../scripts/r940_verify_the_free_station_crown_paths_with_a_material_vertical_projection_and_bound_the_remaining_phase_intervals.py), commit `17747e71bcd54e69f73594907ab9cd2802dab800`. Run 47737934966, successful job 146363066823, artifact 16024554281, 41,727 bytes, SHA-256 `379a0f2c4d07739d957b9fa37cfdbae30daed8462b49e37eaaca8a56bcfa7a08`. The first attempt stopped on HTTP 502 during source download, before scientific execution.
- [Changed-radius material reconstruction and verifier](../scripts/r940_rebuild_every_shoulder_wall_canal_and_roof_station_on_the_new_3920_spherical_crown_and_reprice_the_remaining_hard_motion.py), commit `8fc34c56c739c83238e6b53e5ed485b892de67cd`. Run 47738151520, job 146362943303, artifact 16024783253, 128,025 bytes, SHA-256 `333dc2208011e5f4e715d7c755d361621f22b2433fb2c944cbf9e634635afe26`.
