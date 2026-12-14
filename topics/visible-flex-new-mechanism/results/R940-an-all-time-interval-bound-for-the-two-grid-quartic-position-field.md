# The complete quartic motion obtained by fitting two spatial grids

**Proved by interval arithmetic.** The new motion is continuous in the spatial $C^2$ topology on a single closed material sphere. There is one smooth positive metric $g$ for which every relative spectral error is strictly below **75.25 ppm** at all times. All surfaces are embedded, $D_0<2.986716$, and the whole motion satisfies
$$
 \operatorname{reach}(F_t)\ge .298672>.1D_0.
$$
At one time $\delta_{\rm mat}>.300157D_0$ and $\delta_{\rm E}>0$. This is an intermediate result. Both the one ppm condition and convergence under refinement with fixed input remain open.

## Precise motion

Use the [free quartic position formula](./R940-free-quartic-control-of-every-link-in-the-thick-mirror-motion.md#positions) with the 123 original local terms in the base $P_\ell$, and the new [two-grid table](../notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#double-grid-step-acceptance-on-the-full-quartic-position-table). The two fitting grids determine a single array. There are no additional corrections to this array in this statement.

* [Run 49308755090](https://github.com/Rogerhu12/math-research-public/actions/runs/49308755090), job 151720270372, artifact 16772265372, archive SHA-256 ebeedcda1a44a140572f49983cabce32600c867db4a87b55eb0a57ee7bee3afc.
* The belt-quartic.npz digest is df77751d84f647ebf1fd4bdf31a02ff75f7e980e79b9d05f66d6dd334d8e3b9c. Each verifier checks the 285 by 5649 row-major little-endian binary64 array digest 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe.

Start with the 43 independent linear sections and 28 cubic sections. Reserve their 72 correction slots for the original compact terms alone. The ordinary correction is instead
$$
  \sum_{p=0}^4\binom4p t^p(1-t)^{4-p}J(x_{4\ell+p})
$$
on independent link $\ell$ at local clock $t$. Both occurrences of a shared endpoint use exactly the same row. This gives continuity in spatial $C^2$ since the underlying sphere and $J$ have this regularity, including the polar terms. For each Cartesian component the index maps are checked to have zero or one entry per row, and all entries have modulus one. The coefficients are thus copied or negated exactly before the interval transforms. The final horizontal controls are checked to exchange under angular reversal, with the vertical controls even and the odd polar coefficient zero. Hence the second half with time reversal and axis exchange fits at the middle.

## Complete interval computation

Group $p$ has $0\le j<120$ with $\lfloor j/6\rfloor\equiv p\pmod5$ and $0\le k<102$. A record for $(j,k)$ covers both $j$ and $239-j$ and the mirror copies over both halves in time. Each verifier checks equality with its whole list of pairs. All 12240 pairs give strict success and no unresolved geometric tests.

| Group | Pinned input | Run and job | Pairs at each threshold in ppm | Geometry leaves | Movement bound |
|---:|---|---|---|---:|---:|
| 0 | [source](https://github.com/Rogerhu12/math-research-public/blob/58b5fe73d2d9c5a0d407324ab9935bdda0a88d4b/topics/visible-flex-new-mechanism/scripts/r940_cover_the_initial_axis_and_every_time_of_the_new_physical_quartic_pressure_field.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/58b5fe73d2d9c5a0d407324ab9935bdda0a88d4b/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49331274076](https://github.com/Rogerhu12/math-research-public/actions/runs/49331274076) 151800802231 | 2443 at 74.75, 3 at 75.0, 2 at 75.15 | 745603 | 0.0001115060 |
| 1 | [source](https://github.com/Rogerhu12/math-research-public/blob/b0a51287e9113d24a62af65eec7ab568676fa69c/topics/visible-flex-new-mechanism/scripts/r940_verify_the_two_grid_quartic_updates_across_the_tight_orbit_of_the_new_pressure_point.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/b0a51287e9113d24a62af65eec7ab568676fa69c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49323463761](https://github.com/Rogerhu12/math-research-public/actions/runs/49323463761) 151772800678 | 2444 at 74.75, 2 at 75.0, 2 at 75.25 | 672612 | 0.0001311055 |
| 2 | [source](https://github.com/Rogerhu12/math-research-public/blob/b51abcd462f3cf0bd3d8fc786771c13e9ba96677/topics/visible-flex-new-mechanism/scripts/r940_enclose_the_next_four_quartic_sectors_after_adding_the_real_fine_belt_step.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/b51abcd462f3cf0bd3d8fc786771c13e9ba96677/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49334621823](https://github.com/Rogerhu12/math-research-public/actions/runs/49334621823) 151812880106 | 2445 at 74.75, 3 at 75.0 | 653648 | 0.0001316730 |
| 3 | [source](https://github.com/Rogerhu12/math-research-public/blob/a873aeb051c6747c91e3bd92c94c07b8ad24bc69/topics/visible-flex-new-mechanism/scripts/r940_enclose_quartic_belt_group_three_over_every_physical_parameter_and_time.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/a873aeb051c6747c91e3bd92c94c07b8ad24bc69/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49337396803](https://github.com/Rogerhu12/math-research-public/actions/runs/49337396803) 151822862767 | 2445 at 74.75, 3 at 75.0 | 715770 | 0.0001218617 |
| 4 | [source](https://github.com/Rogerhu12/math-research-public/blob/b51abcd462f3cf0bd3d8fc786771c13e9ba96677/topics/visible-flex-new-mechanism/scripts/r940_enclose_the_next_four_quartic_sectors_after_adding_the_real_fine_belt_step.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/b51abcd462f3cf0bd3d8fc786771c13e9ba96677/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49334621823](https://github.com/Rogerhu12/math-research-public/actions/runs/49334621823) 151812879346 | 2446 at 74.75, 2 at 75.0 | 755395 | 0.0001027735 |

| Group | Artifact | Archive SHA-256 | support.json SHA-256 |
|---:|---:|---|---|
| 0 | 16784458408 | b29611049900367541bb097f76f9f7d091b4338ab3e0532c555f71abcddde73d | a14677eb822d046c30f2d6faa2e76fd0f74fb11449bee3b1318e5c064c293233 |
| 1 | 16782407396 | dca30aa2f445abf2375115dfbb9b13bced6f3a9bff6d80b33075944885b4144a | df4df513157e5ddd6e11267b316068f104407f3edb5b9f6f4b2dd1abb272b148 |
| 2 | 16785167389 | 4150a57f10b3cb8e882fbc472cd1634388b0c0f8ceb7a1008491afd02013a56f | dcc0d721817ee680d7c0eda88919726aa6f7b4cc1111dc21d1b17033e6fcfb46 |
| 3 | 16790261860 | 39d186731bb0cd40ee3d62503881eb74869d9b05d6b02e80878adbd3c89f2bf9 | 95b374ee272c83f5a1f5b69297fb021cad84110559a57875a4c3bcc6ced22f2c |
| 4 | 16791406583 | ca74b901a03655e8e24824e31bfc1bdcad63c0389469d111345088831aa76876 | dd9e651b5c7fc1a9353f6fd4a8e9562dfca72a207eb3e5069de1c555022f692a |

For each pair the verifier first raises the degree of the base positions, then adds the five actual physical controls for each link. As in the [earlier interval proof](./R940-free-quartic-control-of-every-link-in-the-thick-mirror-motion.md#interval-inequalities), one reference and $142\cdot5$ spatial differential controls give one reference and $142\cdot9$ time coefficients for the Gram matrices. The use of **all ordered products** with factors $\binom4i\binom4j/\binom8{i+j}$ encloses the exact real degree-eight forms. Both strict inequalities $(1-e)H<G_t<(1+e)H$ use the same positive matrix at each spatial coefficient across every time interval. They are preserved by Bernstein averaging over space. Thus the worst verified level yields a strict pointwise test for every material tangent direction and time. The polar check uses a regular frame with the limiting azimuthal factor cancelled. Each pointwise comparison extends to a smooth local tensor in a coordinate neighborhood, by strictness and compactness in time. A finite smooth partition of unity gives one global $g$ by convexity. In particular the maps are immersions.

Both curvature signs pass at radius $.298672$ on 3543028 geometric leaves. The displacement calculation includes the original compact terms with affine weights at the quarter clocks and the new quartic controls. These give exactly the Bernstein coefficients of the combined displacement. The degree-four convex weights transfer the control bound to every clock. The largest bound from every group is below $.00014$. The [one-sided position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) applies since $.00014<.0002174$ and $.2986651<.298672<.30$. This proves embedding and reach throughout. Also $D_0<2.986436+2(.00014)=2.986716$.

## Simultaneous displacement

In group zero the verifier evaluates the initial waist half-chords $X_0,Y_0$ on the axes and the next endpoint $X_1$ on the first axis. The outward bounds give
$$
 X_0-Y_0>.89648629622149,\qquad X_0-X_1>.00079821520517.
$$
The original short-axis material pair therefore takes every half-length in $[X_0-.0000005,X_0]$ on the last link. Subtracting $Y_0$ gives a lower bound for maximum material displacement after any rigid motion, strictly greater than $.300157(2.986716)$. Each axis endpoint is critical for squared radius by the mirror symmetries and immersion. Select a positive half-length in this interval whose square avoids the critical values of the initial $C^2$ squared radius, using Sard's theorem. Any congruence must map the unique center of inversion symmetry to itself, so must preserve that set of critical values. The resulting two images cannot be congruent and their rigid-motion Hausdorff distance is positive by compactness, as the translation in any minimizing sequence is bounded.
