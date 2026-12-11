# Coupling the horizontal profile of the spatial waist to the entire moving pair

The [script](../scripts/r940_jointly_change_the_full_horizontal_waist_outline_with_both_spatial_lids.py) and [parameters](../computations/20261211-true-horizontal-waist-and-both-signed-radial-disks-with-physical-turns.json) for run 48694552618 start from wave-2.npz of [the moving-slope pair](./2026-12-11-new-spatial-waist-harmonics-and-the-shape-of-both-physical-disks-at-fixed-horizontal-projection.md), run 48692089604, SHA-256 60a6b2da67bc005ae4c7cca3ec94863ebac96b7cc7bccc4f4541530e17d4a650. Run Python from the repository root with the configured input, passing the parameter path and an output directory. The saved outline-0.npz and stage 1 output have the following SHA-256 digests.

- 3de1c29a0cf9414f2cea4af45d7d3ab0a475f89497bf8510f1eef4ede7d2ad80
- 7312298929cdb2647b5c3280ec3e0fa6ec823ce52e48b3c926302f5c5242049d

Keep the same Cartesian disk variables, the analytic spatial seam jets and the local physical circular sweep. In addition to inclination, three slope harmonics and starting Gaussian curvature, move the base radius, circular width, transition width and exponential slope of the projected radius of curvature. Their starting vector is $(.345,.27,.335,2.2)$. Rebuild both planar support integrals, the spatial arc clock, the frame, the boundary and collar fields used by the solve, and the full pair of Cartesian positions for the external shape columns. The Schur complement uses the same sparse disk solve with all these extra columns.

The semiaxis difference is fixed to $.8845$ by using $M=.8845/(I-J)$ in the horizontal profile, where $I,J$ integrate the normalized transition against sine and cosine over the quadrant. In this run the projected curve changes at both mirrors and through the swept circular arc. Its quarter length is determined afresh, rather than being prescribed by the starting geometry.

## Independent physical measurements

Use the same independent checks as in the starting pair. The peaks compare the full Gram tensor to each radial target, and the focal ratios use $.2948$ times the largest absolute principal curvature. The last two columns use the physical full-body cloud pairs, with maximum chord and minimum tested tangent ball radius.

|stage|north peak|south peak|north focal|south focal|chord|ball|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.05886180|0.05960342|1.00965089|1.12762453|2.93015791|0.29850880|
|1|0.04933844|0.05041668|1.05279026|1.06013262|2.93021335|0.28596035|

The final shape components are $(-0.16972907,0.00253093,-0.00501390,0.00108007,-0.31770234)$ in the earlier variables and $(-0.02971166,0.01912653,-0.05773944,0.05462044)$ in the additional increments. The circular reserve before subtracting the $.011$ and $.032$ buffers is 0.12728607. Both final sampled sweep errors are below $10^{-15}$. The largest northern focal ratio occurs at $(y,x)=(0.00206317,0.98242188)$ and the southern one at $(0.96613000,0.06640625)$. Even using only the sampled chord as a lower estimate of initial diameter yields focal failure at the required radius on both lids. These trials do not certify a globally embedded surface with reach or a common metric under refinement.
