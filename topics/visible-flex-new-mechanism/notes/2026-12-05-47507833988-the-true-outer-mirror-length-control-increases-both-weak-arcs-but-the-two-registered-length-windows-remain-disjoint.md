# True outer meridian length on five registered rolling-center surfaces

Run `47507833988`, job `145636071198`, completed on 5 December 2026. The lower interface is the true $s=.40$ negative shoulder. The receiver is the moving isometric spindle cap of the preceding seven-update trial. The material correspondence on both hard pieces is fixed.

## The two physical lengths

At each support angle let $q=h_z/\sqrt{1+h_z^2}$, $P(q)=q/\sqrt{1-q^2}$, and $L$ be the height difference between the two center sections. The angularly ordered lower and upper slope bounds give a field $q=l+(u-l)\Lambda(c-ax)$. The offset $c$ solves the actual displacement equation $L\int P(q)\,dx=h_R-h_L$. On each mirror the physical outer arclength is the sum of the original retained hard arcs, $L\int(1-q^2)^{-1/2}dx$ and the signed endpoint correction $-r[\arcsin q]$. The covariance derivative and uniqueness assumptions are recorded in the [length-control proof](../results/R939-a-decreasing-mixture-of-two-admissible-vertical-normal-fields-adjusts-true-outer-mirror-arclength-at-fixed-support-displacement.md).

Three new control bounds were evaluated on the five physical states. In order of increasing available tilt, the two intersection widths were $(-.122047,-.162267)$, $(-.095973,-.140212)$ and $(-.086955,-.132967)$. For each column the width compares the sampled length range on one initial physical mirror with the sampled range on the opposite terminal physical mirror, as required by the quarter-turn registration. Intermediate times receive their own clipped targets. This tests those finite choices of profiles and angles. More general turn histories remain available. The third choice used degree 84, $B=1.382$, $C=100$ and a maximum absolute vertical component of $.997$. Five complete displacement solves and the subsequent physical repair produced both positions and first and second derivatives. The maximum raw support-displacement residual was $3.56\times10^{-14}$.

| Time | Strong length, first grid | Weak length, first grid | Strong length, second grid | Weak length, second grid | Maximum sampled $|\kappa|$, second grid |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.488715 | 1.318756 | 1.489938 | 1.318589 | 20585.6 |
| 0.25 | 1.483892 | 1.339946 | 1.487773 | 1.339546 | 17977.2 |
| 0.5 | 1.479796 | 1.333927 | 1.475124 | 1.333536 | 19334.3 |
| 0.75 | 1.468221 | 1.350704 | 1.465620 | 1.350215 | 731926.8 |
| 1 | 1.451473 | 1.403283 | 1.450812 | 1.402980 | 54204.2 |

The weak initial and terminal lengths on the first layout rose from about $1.14286$ and $1.18025$ in the preceding input to $1.31876$ and $1.40328$. The fixed quarter-turn registration carries the initial strong material meridian to the terminal weak one and the initial weak meridian to the terminal strong one. Equality of their respective endpoint lengths is necessary in this mirror-preserving construction. Both endpoint equalities fail. Both whole-surface layouts also encounter negative center radius $h+h_{\phi\phi}$ and negative outer vertical Jacobian in all five states. On the first layout the minimum center radius reaches $-3.43869$. On the second the largest sampled principal curvature exceeds $731{,}900$. The largest measured cross-mouth chain ratio is $1.08403$ under the intended reach assumption. The negative Jacobians and curvature measurements independently reject these actual complete constructions. They do not bound the reach or the principal curvatures of the original true hard pieces.

## Reproduction

The [entry](../scripts/r939_build_five_new_whole_support_surfaces_after_solving_both_actual_registered_outer_arclengths_and_read_their_induced_material_tensors.py) has blob `7e5e92b3b0de6a53f80c7cd60fa1fbb01fb54323`. The [input](../computations/20261205-close-registered-physical-mirror-lengths-and-all-support-displacements-in-five-capped-spheres-before-the-complete-metric-read.json) has SHA-256 `c154913fd1ff119e3204d9f7bfbf45601740666e8e7a7d81f45d37183ddd4266`. The trigger was `a77052bab7f6760ccb53e70c329ff25956e3200e`. The single official [run](https://github.com/Rogerhu12/math-research-public/actions/runs/47507833988) took 346.23 seconds including imports. Artifact `15928105779` contains the twenty saved definition and sampled-world arrays, plus the report. Its size is 38,222,746 bytes and its SHA-256 is `5b204fa4e3daa0d6414b6a7ba7834b7d2444d0bda434b45e8195c86820923200`. The receipt gives the individual file sizes and hashes and the report SHA-256 `0a408ea173cafee029a03346e1b0ee386e073c71f84bc1e812ad1af508b5ef67`.
