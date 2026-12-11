# Interior orbit protection in a physical two-lid solve with free horizontal difference

The [script](../scripts/r940_transfer_the_material_mark_to_an_inner_latitude_and_change_the_physical_axis_difference.py) and [parameters](../computations/20261211-inner-eight-marks-and-free-horizontal-widths-in-the-whole-lid-solve.json) for run 48695419420 start from wave-2.npz of [the moving-slope pair](./2026-12-11-new-spatial-waist-harmonics-and-the-shape-of-both-physical-disks-at-fixed-horizontal-projection.md), run 48692089604, SHA-256 60a6b2da67bc005ae4c7cca3ec94863ebac96b7cc7bccc4f4541530e17d4a650. Run Python from the repository root with the configured input, passing the parameter path and an output directory. The saved latitude-0.npz and stage 1 output have the following SHA-256 digests.

- 3f7b6028a24895222a62a342046a1c9e93172a2148f7462a3739ab6d28e5aa43
- 10bccaea0d0846851f11a6232a8d580eccd746af0ef5bffdcff21c22307bfaf1

Keep the same Cartesian disk variables, the analytic spatial seam jets and the local physical circular sweep. In addition to inclination, three slope harmonics and starting Gaussian curvature, move the base radius, circular width, transition width and exponential slope of the projected radius of curvature. Their starting vector is $(.345,.27,.335,2.2)$. Rebuild both planar support integrals, the spatial arc clock, the frame, the boundary and collar fields used by the solve, and the full pair of Cartesian positions for the external shape columns. The Schur complement uses the same sparse disk solve with all these extra columns.

The tenth variable changes the actual difference of horizontal semiaxes from $.8845$. Recompute the projection multiplier by dividing this new difference by the difference of the two support integrals. The [complementary-latitude calculation](../results/R940-a-single-envelope-over-both-actual-lids-can-determine-the-exact-quarter-period-material-displacement.md) now provides a second set of marks inside the signed lids. At the beginning of each stage select a pair at normalized depth at least $.091$ by maximizing the smaller of the two single-orbit lower estimates over both lids, keeping $2m-h>.001$. The selected orbit stays fixed for this stage. Its explicit cost uses the smooth positive part of $.8852-e$ at width $.00065$ with the configured price. In particular this objective alone does not enforce the two sign conditions. Recheck both after the solve.

For fixed ring shape the differential of $e=|P-UQ|$ uses the unit vector along $P-UQ$ against $dP-UdQ$, where $U$ swaps the horizontal coordinates and leaves height fixed. The two physical position rows of the selected disk give this derivative. The external finite differences also move their frame.

The selected latitude in both stages is on the northern disk, at $y=.09253260869565218$ and the two mirrors. Initially the proper estimate there is $.84146545$. After the first and second solve it is $.88471238$ and $.88514085$. On the last pair the coordinates in the two mirror planes are approximately $(1.40864898,.13721658)$ and $(.52350877,.13615151)$ in horizontal radius and height. The pole separation is $2.89484006$; $2m-h>1.4748$ and the improper lower estimate exceeds $1.3857$. Thus the interior orbit carries a large displacement in both signs numerically. The fit **increased** the semiaxis difference to $.89203054$, so these physical steps do not demonstrate a reduction in the necessary axis difference.

## Independent physical measurements

Use the same independent checks as in the starting pair. The peaks compare the full Gram tensor to each radial target, and the focal ratios use $.2948$ times the largest absolute principal curvature. The last two columns use the physical full-body cloud pairs, with maximum chord and minimum tested tangent ball radius.

|stage|north peak|south peak|north focal|south focal|chord|ball|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.06024699|0.05975364|1.11672211|1.07487053|2.92868632|0.28408806|
|1|0.05240000|0.04812648|1.02367591|1.01507357|2.93228727|0.30090134|

The final shape components are $(-0.36753450,-0.01414630,-0.00676284,0.00147825,-0.31372357)$ in the earlier variables and $(-0.02769872,-0.00794719,-0.02034785,1.44862774,0.00753054)$ in the additional increments. The circular reserve before subtracting the $.011$ and $.032$ buffers is 0.11171639. Both final sampled sweep errors are below $10^{-15}$. The largest northern focal ratio occurs at $(y,x)=(0.00206317,1.65429688)$ and the southern one at $(0.02508100,0.41113281)$. Even using only the sampled chord as a lower estimate of initial diameter yields focal failure at the required radius on both lids. These trials do not certify a globally embedded surface with reach or a common metric under refinement.
