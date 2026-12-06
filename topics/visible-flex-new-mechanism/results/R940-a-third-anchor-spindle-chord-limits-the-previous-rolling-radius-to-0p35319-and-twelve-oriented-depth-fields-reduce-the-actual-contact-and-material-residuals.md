# A measured third-anchor chord bounds the previous rolling radius by 0.35319

In the preceding complete physical spindle the expanded third-anchor search found an ordered pair of length 0.12483790136575784. At its measured source normal the largest compatible radius was **0.35318849669433944**. The necessary radius from the initial diameter lower bound exceeds 0.355801837. This is a floating-point witness on the actual candidate. A directed exclusion at this pair requires certified coordinates and a certified source normal.

The coordinates below are the generating points in the upper half. Both were reflected into the lower half for the actual ordered test. The source belongs to the extra physical cloud and the target to retained layout 1.

| | Source | Target |
|---|---|---|
| Upper position | (−0.1538337444, −0.4844948164, 0.1885092894) | (−0.1498426048, −0.4578393340, 0.0666156568) |
| Upper outward normal | (−0.0135605845, −0.9234873091, −0.3833892283) | (−0.0134014907, −0.9990562258, −0.0413165549) |

Writing $d=Y-X$ after the reflections, the positive-sign bound is $r\le |d|^2/(2N_X\cdot d)$. At $r=0.356055$ the recorded penetration $r-|Y-X-rN_X|$ was 0.00017766427017297735. The following controls alter this geometry, so the old pair's critical radius belongs to the preceding physical state.

## Releasing the material derivative in the deformation direction

Choose an orthonormal frame with first axis $e$, depth $w=e\cdot(X-C)$, and two in-plane spline coordinates. An odd depth control sends $X$ to $X+e\,w\eta(w)B$. The depth cutoff equals one for $|w|\le d/2$ and vanishes for $|w|\ge d$. On its transition it is the quintic $S(t)=10t^3-15t^4+6t^5$, where $t=2(1-|w|/d)$. The derivative of $w\eta(w)$ is $S(t)-(2-t)S'(t)$. Its range is $[-4+8/(3\sqrt3),1]$. Indeed the only interior extremum is at $1-1/\sqrt3$. Thus a sufficient lower bound for the derivative along every $e$-line is $1-\tfrac52\max_i|c_i|$, using the nonnegative in-plane B-splines. At $w=0$ the point is fixed and the derivative in the direction $e$ can change. Choosing $e$ along a material metric ray allows a direct correction there. The same implementation accepts even graph controls. Every accepted control below had global line speed at least 0.95975.

The cap guard encloses the full support of each control in its oriented rectangular box. For each near cap quadrilateral it uses directions $d$ with $|d|\le1$. The minimum of $d\cdot(P-C)$ over its four corners, minus the box support in direction $d$ and the inherited true cap interpolation remainder, bounds separation from below. The existing enclosing-sphere search handles the other quadrilaterals. This test protects the complete marked cap and permits an elongated box where a circumscribed sphere would eliminate the candidate.

## Physical results

Run 47631299869, job 146024223057, accepted eight changes at the third anchor and four at the terminal anchor. It took 435.636831722 seconds including imports. Controls and outputs are in artifact 15980117892, 267214900 bytes, SHA-256 `58cb55079cfe3685b810968fbae9a95e64995f36180b6c6ebd348b04fdb2f6c3`. Source blobs are `10f6107917860b01d0643a90404288e40442ec3b` and `76a65c3ea49085163bf75b849238cda50a245594`. The archive retains the original signed endpoint inventories, twelve controls, all current and earlier material layouts, two closed meshes per layout pair, and the independently sampled material patch.

| Expanded-cloud or current-material quantity | Third anchor before → after | Terminal anchor before → after |
|---|---:|---:|
| Largest sampled curvature magnitude, including independent points | 2.88265609 → 2.87249405 | 2.81471981 → 2.81471981 |
| Short-chord inverse radius | 2.87431473 → 2.86999295 | 2.80964005 → 2.80941810 |
| Maximum positive-sign distant penetration | 0.00017766427 → 0.00013782246 | −0.00015 → −0.00015 |
| Current Gram peak, first layout | 0.25566051 → 0.25074232 | 0.61751717 → 0.61578192 |
| Current Gram peak, second layout | 0.25562665 → 0.25189285 | 0.61810520 → 0.61725142 |

The final negative-sign distant penetrations were −0.000039253997 and −0.000000096497. The two terminal curvature fits produced zero trial directions satisfying the complete acceptance comparison. At the third anchor, the union still exceeds the necessary curvature ceiling, the expanded cloud still has a positive distant penetration, and the current metric errors remain large. The two triangulated area differences after the physical changes were +0.0000253879 and −0.0000195900 at the third anchor, and −0.0000276152 and −0.0000041344 at the terminal anchor.

## Full moving definition

The complete configuration is `computations/registered-complete-moving-spindle-after-twelve-oriented-depth-strain-and-actual-ordered-contact-corrections-20261206.json`, blob `22fcdaec19be993c8ab43c0b674b40eacedef362`. The source is `scripts/r940_restore_every_accepted_compact_oriented_depth_strain_on_the_complete_spindle_with_its_actual_polar_cell_guard.py`, blob `4bb5eab38e5c6b52aa27c5cb1148c7530416136c`. Run 47632244545, job 146027209867, checked 144 saved physical locations over the two modified anchors and another 28 at intermediate times. Across all Cartesian six-jet components the largest discrepancies were below 1.394e−11 and 4.892e−12. The replay took 55.578875336 seconds including imports. Artifact 15980138095 has 810 bytes and SHA-256 `48eb2910c0b1693bb489fe089ac310eda6a52a762b2c5ec494e767fd36dc39c9`.

[Preceding oblique physical movie and enlarged contact search](R940-eight-oblique-physical-graph-changes-expose-a-positive-third-anchor-rolling-ball-penetration-on-an-independent-material-cloud.md).
