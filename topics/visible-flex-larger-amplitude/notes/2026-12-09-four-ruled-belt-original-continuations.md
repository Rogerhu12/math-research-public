# Four complete native continuations of the short ruled belt

[Full original manifest and recovery information](https://github.com/Rogerhu12/math-research-public/blob/8188a47eaff72423c471914330bc061b5e8487b5/topics/visible-flex-larger-amplitude/notes/2026-12-09-four-ruled-belt-original-continuations.md). Numerical tables here show selected diagnostics. The linked version gives every original row, including intermediate iterations and all tested states.

The full Dirichlet boundary on each positive disk is the squared distance to the same chosen world origin. DN is the maximum discrepancy from the hard normal derivative. X, U, T, N are the maximum Euclidean discrepancies of the developed position, meridian tangent, circumferential tangent and unit normal at the common seam. G and C refer to the actual developed cap. All extrema and winding tests below use the stated finite grids.

The original 18 studies, including the six rejected finite interpolations, the two corrected six-disk studies and the 16 conformal controls are preserved in 3ca0e0801654274615b0fb70e24c7eda007e4fb9. The finite Herglotz charge for the older two widths and two grids is preserved in 8c76daf22948703f518076d6310e0c9d28234457.

## Actual waist and common disk density

Three waist curvature controls per state and six shared density controls per hemisphere. All six nonlinear updates, all six initial/coarse end/fine end disks.
Native run/job 48410504855/148684462272. Source dfe41fba86266d522bef3986d9e637749a3eac56.

|grid or stage|side|h|seed|level|G|C|
|---|---|---|---|---|---|---|
|base|1|0|1|1|0.2543734|3.216313|
|base|1|0.5|1|1|0.2208352|2.206601|
|base|1|1|1|1|0.1977791|2.38321|
|base|-1|0|1|1|0.1986641|2.28191|
|base|-1|0.5|1|1|0.2253475|2.195863|
|base|-1|1|1|1|0.256646|4.520395|
|final|1|0|1|1|0.2036361|2.527449|
|final|1|0.5|1|1|0.1816465|2.401688|
|final|1|1|1|1|0.178836|2.545453|
|final|-1|0|1|1|0.1709768|2.479816|
|final|-1|0.5|1|1|0.1780228|2.362871|
|final|-1|1|1|1|0.2012132|3.732219|
|fine|1|0|1|1|0.05229847|2.273351|
|fine|1|0.5|1|1|0.03894022|2.353683|
|fine|1|1|0|1|0.04678681|2.541643|
|fine|-1|0|1|1|0.04621252|2.524086|
|fine|-1|0.5|1|1|0.03894378|2.334783|
|fine|-1|1|1|1|0.05204981|2.458943|
base material sample 0.576665, signed prefix C 2.557688 and intrinsic K maximum 2.566658.
final material sample 0.5760089, signed prefix C 3.395586 and intrinsic K maximum 3.116123.
fine material sample 0.5760089, signed prefix C 3.395795 and intrinsic K maximum 3.137164.

## Half-turn screw waist without vertical reflection

Five true Frenet states and two signed sides on each grid. Half-period rotation and zero axial displacement fix the two independent waist constants. All 24 Dirichlet-plus-world returns use two actual seed heights per boundary and grid.
Native run/job 48411290495/148687301888. Source 91fd0d857405485d471a1c9a82183d7d7f57f84a.

|Q|steps|amp|width|h|material lower sample|
|---|---|---|---|---|---|
|160|300|original|-|0|0.5770762|
|160|300|original|-|0.25|0.5770762|
|160|300|original|-|0.5|0.5770762|
|160|300|original|-|0.75|0.5770762|
|160|300|original|-|1|0.5770762|

Winding +2 among the ten pairs, northern 10, southern 10.
|320|600|original|-|0|0.5770762|
|320|600|original|-|0.25|0.5770762|
|320|600|original|-|0.5|0.5770762|
|320|600|original|-|0.75|0.5770762|
|320|600|original|-|1|0.5770762|

Winding +2 among the ten pairs, northern 10, southern 10.

|grid or stage|side|h|seed|level|G|C|
|---|---|---|---|---|---|---|
|160|1|0|0|1|0.1689124|2.164988|
|160|1|0|0.65|1|0.1689124|2.164988|
|160|1|0.5|0|1|0.1744554|2.228648|
|160|1|0.5|0.65|1|0.1744554|2.228648|
|160|1|1|0|1|0.1824967|2.315361|
|160|1|1|0.65|1|0.1824967|2.315361|
|160|-1|0|0|1|0.1912036|2.310404|
|160|-1|0|0.65|1|0.1912036|2.310404|
|160|-1|0.5|0|1|0.1722928|2.218933|
|160|-1|0.5|0.65|1|0.1722928|2.218933|
|160|-1|1|0|1|0.1617826|2.152158|
|160|-1|1|0.65|1|0.1617826|2.152158|
|320|1|0|0|1|0.03856817|2.272419|
|320|1|0|0.65|1|0.03856817|2.272419|
|320|1|0.5|0|1|0.03541303|2.382144|
|320|1|0.5|0.65|1|0.03541303|2.382144|
|320|1|1|0|1|0.0308935|2.483291|
|320|1|1|0.65|1|0.0308935|2.483291|
|320|-1|0|0|1|0.0332325|2.471951|
|320|-1|0|0.65|1|0.0332325|2.471951|
|320|-1|0.5|0|1|0.03562787|2.368057|
|320|-1|0.5|0.65|1|0.03562787|2.368057|
|320|-1|1|0|1|0.03792156|2.259525|
|320|-1|1|0.65|1|0.03792156|2.259525|

## First-return geodesics of the original pole disk

The surface belongs to the original two vertical mirror family. The price uses the conditional curvature limit 10/2.6. Each gap is a violation when positive. Directions reaching the protected pole neighborhood or running over 5.5 units do not enter the returns.
Native run/job 48411815006/148689178523. Source 7173e2bd17f54a0535185a3e47815de99b856281.

|Q|rays per side|dt|side|returned|pole|long|h|chord|
|---|---|---|---|---|---|---|---|---|
|128|576|0.007|1|540|20|16|0|-0.9687075|
|128|576|0.007|1|540|20|16|0.5|-1.468909|
|128|576|0.007|1|540|20|16|1|-1.214721|
|128|576|0.007|-1|540|20|16|0|-1.256048|
|128|576|0.007|-1|540|20|16|0.5|-1.39354|
|128|576|0.007|-1|540|20|16|1|-0.9218757|
|256|1600|0.004|1|1528|48|24|0|-0.968711|
|256|1600|0.004|1|1528|48|24|0.5|-1.468911|
|256|1600|0.004|1|1528|48|24|1|-1.214703|
|256|1600|0.004|-1|1528|48|24|0|-1.25603|
|256|1600|0.004|-1|1528|48|24|0.5|-1.393543|
|256|1600|0.004|-1|1528|48|24|1|-0.9218793|

## Localized curvature change on the screw waist

Six distinct shared radii with a smooth integrated negative-curvature pulse. The best finite coarse C with winding penalty selected amplitude .145, angular width .27. The selected word alone was independently developed on the fine hard grid and all twelve actual seed/cap worlds.
Native run/job 48412662800/148692182347. Source 56c19673b8e59506bdd9b6b0a3417fc40f571ad6.

|Q|steps|amp|width|h|material lower sample|
|---|---|---|---|---|---|
|160|300|0.145|0.27|0|0.5770762|
|160|300|0.145|0.27|0.25|0.5770762|
|160|300|0.145|0.27|0.5|0.5770762|
|160|300|0.145|0.27|0.75|0.5770762|
|160|300|0.145|0.27|1|0.5770762|

Winding +2 among the ten pairs, northern 10, southern 10.
|160|300|0.145|0.41|0|0.5770762|
|160|300|0.145|0.41|0.25|0.5770762|
|160|300|0.145|0.41|0.5|0.5770762|
|160|300|0.145|0.41|0.75|0.5770762|
|160|300|0.145|0.41|1|0.5770762|

Winding +2 among the ten pairs, northern 10, southern 10.
|160|300|0.175|0.27|0|0.5770762|
|160|300|0.175|0.27|0.25|0.5770762|
|160|300|0.175|0.27|0.5|0.5770762|
|160|300|0.175|0.27|0.75|0.5770762|
|160|300|0.175|0.27|1|0.5770762|

Winding +2 among the ten pairs, northern 10, southern 10.
|160|300|0.175|0.41|0|0.5770762|
|160|300|0.175|0.41|0.25|0.5770762|
|160|300|0.175|0.41|0.5|0.5770762|
|160|300|0.175|0.41|0.75|0.5770762|
|160|300|0.175|0.41|1|0.5770762|

Winding +2 among the ten pairs, northern 10, southern 10.
|160|300|0.2|0.27|0|0.5770762|
|160|300|0.2|0.27|0.25|0.5770762|
|160|300|0.2|0.27|0.5|0.5770762|
|160|300|0.2|0.27|0.75|0.5770762|
|160|300|0.2|0.27|1|0.5770762|

Winding +2 among the ten pairs, northern 6, southern 6.
|160|300|0.2|0.41|0|0.5770762|
|160|300|0.2|0.41|0.25|0.5770762|
|160|300|0.2|0.41|0.5|0.5770762|
|160|300|0.2|0.41|0.75|0.5770762|
|160|300|0.2|0.41|1|0.5770762|

Winding +2 among the ten pairs, northern 10, southern 10.
|320|600|0.145|0.27|0|0.5770762|
|320|600|0.145|0.27|0.25|0.5770762|
|320|600|0.145|0.27|0.5|0.5770762|
|320|600|0.145|0.27|0.75|0.5770762|
|320|600|0.145|0.27|1|0.5770762|

Winding +2 among the ten pairs, northern 10, southern 10.

|grid or stage|side|h|seed|level|G|C|
|---|---|---|---|---|---|---|
|320|1|0|0|1|0.03907442|2.28211|
|320|1|0|0.65|1|0.03907442|2.28211|
|320|1|0.5|0|1|0.03553848|2.391762|
|320|1|0.5|0.65|1|0.03553848|2.391762|
|320|1|1|0|1|0.03129784|2.492814|
|320|1|1|0.65|1|0.03129784|2.492814|
|320|-1|0|0|1|0.03294937|2.476095|
|320|-1|0|0.65|1|0.03294937|2.476095|
|320|-1|0.5|0|1|0.03569238|2.3717|
|320|-1|0.5|0.65|1|0.03569238|2.3717|
|320|-1|1|0|1|0.03817477|2.262695|
|320|-1|1|0.65|1|0.03817477|2.262695|

The selected screw pocket lowered its sampled hard curvature from 9.24990 to 4.93023. Both endpoint caps retain large position and frame mismatches. The original positive disk geodesics found no additional finite obstruction at their specified curvature and angular cutoffs. No closed common-metric body was received from any of these four studies.
