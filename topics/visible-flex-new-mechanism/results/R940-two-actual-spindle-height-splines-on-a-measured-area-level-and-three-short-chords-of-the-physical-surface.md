# Two actual spindle height splines on a measured area level and three short chords of the physical surface

The family uses the bounded, resealed initial spindle as the reference metric. Its established initial diameter interval is $3.55801837<D_0\le3.56055$. The sufficient radius used in the tests is $r=.356055$. For a point pair $P,Q$ of an embedded surface, either orientation of the unit normal gives the necessary reach inequality

$
k_\sigma$P,Q$=\frac{2\sigma N(P)\cdot(Q-P)}{|Q-P|^2}\le \frac1{\operatorname{reach}(\Sigma)} .
$

The tests below give finite floating-point values. Directed enclosures of the endpoint coordinates and normals would turn an excess over $10/3.55801837$ into a strict obstruction for the corresponding candidate.

## Height fields on the measured area level

On a positive physical height interval the new speed is $1+\sum b_i B_i(z)+c B(z)$, where the $B_i$ are clamped quintics and $B$ is the retained nonnegative compact profile. The upper hard disk translates by the integral of the speed change. The lower hard disk remains in its identity region. On the opposite half the position map extends by odd reflection. At each trial the scalar $c$ solves the mean of the two selected area quadrature equations. The true metric, curvature, closed spectral diagnostics and both orders of the normal-ball comparison are evaluated again.

| Time index | Physical time | Accepted amplitudes | Largest sampled absolute principal curvature before and after | Final fine-pair Gram peaks |
|---|---:|---|---|---|
| 2 | .3594361647896472 | none | 2.83906316 | original |
| 3 | .4297180823948236 | .16, .16, .34, .62, 1 | 2.82195565 to 2.80857997 | .26307608, .26262899 |
| 5 | .5702819176051764 | 1, .34, .16 | 2.84975202 to 2.82702321 | .41315501, .42259086 |

At index 3 the two root rules give +21.28 and −21.28 ppm. The independent smooth rules give +40.51 and −158.91 ppm, and the closed triangle areas give +22.91 and −22.46 ppm. At index 5 the corresponding pairs are ±75.60 ppm, −6.00 and −232.04 ppm, and −64.18 and −67.48 ppm. Thus a discrete scalar root at roundoff coexists with appreciable integration uncertainty. The far ordered-ball residual at index 3 is −7.24e−7. The residual at index 5 decreases from +3.2260e−5 to +1.4275e−5.

The complete family replaces two of eight positive axial profiles with these two accepted splines. Each nonzero time weight is positive and its complementary weight sums with it to at most one. The actual complete cap clearance gives the same protection on intervening times. Coefficient bounds give minimum speeds .9968843 and .9724294 on the two spline fields, with upper pole translations +.00076496 and −.00213284. The six remaining profiles retain their original fixed coefficients. All eight fields preserve the same initial embedding. The reconstruction read 1,246 placed material points on fourteen layouts at the two replaced anchors and compared complete position and derivative data, normals, second fundamental forms and curvatures. The largest component error was 7.11e−15.

Run 47604924243, job 145941258698, used 727.443638901 scientific seconds. Its accepted control and surface archive is 15969695511, SHA-256 `ed215250e247c2043f05d8fd168f98f2c5c336342137a0da5abf7f38154fef5a`. The all-time reconstruction is `scripts/r940_recover_the_whole_positive_speed_spindle_with_two_area_constrained_spline_speeds_at_the_corrected_middle_material_times.py`, blob `f0af0898e9e7df77662938151853e5d56b69e209`. The full configuration is `computations/registered-complete-moving-spindle-with-two-area-constrained-splines-and-six-single-profile-speeds-20261206.json`, blob `02f5c749b005112f344d43afa8730157e75de6f2`. Reconstruction run 47608421018, job 145952294229, used .21156312 scientific seconds and made zero new bare-surface calls or area-root solves.

## Short normal chords and their physical endpoints

The mixed-layout search retains both endpoint addresses, both normals and both spatial positions. At indices 3 and 5 the search uses the final axial spline at the reported time. The index 8 row is on the 61-stage physical input **before** its final scalar height correction. A material address in one layout can describe a different parametrization from the same numerical coordinates in another.

| Index | Lower-half source and target material addresses ((x,u)) | Chord length | Signed reciprocal radius | Signed directional curvatures at the endpoints |
|---|---|---:|---:|---|
| 3 | ((.07142857,3.58241729)) to ((.09523810,3.58241729)), layout 0 to 0 | .0351712700 | 2.99195185 | 2.57357804, 2.65037292 |
| 5 | ((.03636364,3.22508777)) to ((.04800000,3.22508777)), layout 7 to 3 | .0133620557 | 2.84381515 | 2.81847941, 2.78955901 |
| 8 | ((.67272727,1.08750926)) to ((.65454545,1.08750926)), layout 1 to 3 | .0222779243 | 2.89337094 | 2.76750068, 2.18176503 |

These endpoint directions use the chord projected into each tangent plane. The complete pair ratio can exceed both endpoint directional curvatures. The corresponding squared ball excesses at $r=.356055$ are +8.078e−5, +2.242e−6 and +1.499e−5. A check of just principal curvatures at endpoints would miss those values.

The integrated-Hessian chord law in the companion result was evaluated for a total of 60 ordered positive-height cases. The finite formula agrees with independently transformed endpoints within 1.47e−14. Eighteen ordered spatial-quadratic cases compare the full step with two different evaluations, including the actual archived deformed cloud. The maximum disagreement with the cloud was 3.53e−10 and the maximum error of the tested 37 directional derivatives was 1.13e−10. Run 47608188709, job 145951533753, used .259525618 scientific seconds, zero new geometry and zero solves. The complete witness archive is 15970771119, SHA-256 `a47784133ed423d576a1271d9d2bec60e349dbebc8d57686dc64e4f1f461527a`.

## Oblique terminal trial

The actual transformed polar-patch distance allowed two compact quadratic radii to increase from .06411 to .10160 and from .06273 to .14984. Their axial compression factors were 1.6 and 2.4. The predicted progress was positive. Full and .55 amplitudes produced larger curvature peaks of 3.2596 and 2.8788. Smaller amplitudes lowered the sampled terminal peak, but the independent signed short-chord bins prevented acceptance. The stored 61-stage terminal geometry therefore supplies the index 8 row above. Run 47605742409, job 145943802424, used 318.00595805 scientific seconds and retained the complete trial measurements in artifact 15968743093, SHA-256 `9ca92898cd2d0ba6c01a1c9403b69b814fd0eef8692c301f68fd90cf9a5fa602`.

## Curvature inside the three measured arcs

Run 47608853569 recovers both endpoints in one material chart on each surface. The source-label discrepancy at index 3 was at roundoff. Indices 5 and 8 each needed three two-coordinate iterations to recover the common chart from the two independent material layouts. The final endpoint position discrepancies were at most $5.59\times10^{-14}$. For each pair the straight segment in common material coordinates determines a curve on the actual surface. The calculation read the full surface second derivatives at 961 points on each arc.

| Time index | Common material coordinates of the measured peak | Height | Principal curvatures there | Largest measured curvature in the material arc direction |
|---|---|---:|---|---:|
| 3 | (.0757679071, 3.5824172923) | .146736350 | −3.96953640, −.17778113 | 3.85165543 |
| 5 | (.0419035858, 3.2201112970) | .098156527 | −2.86646669, .13213627 | 2.86368853 |
| 8 | (.6662925151, 1.0852363188) | 1.054238654 after the area root | .51901124, 3.03347081 | 3.03341019 |

At index 3 all six older grids missed a negative curvature peak exceeding 3.96. At index 8 the entire tested arc lies above the support of the scalar speed change. The common translation lowers its height by .00247895096 and preserves every measured curvature and the ordered chord value. The final registered endpoint value there is 2.89337093615. Direct integration of the material curve acceleration against the source normal provides an independent check of the endpoint chord. The three quadrature orders gave 2.992015, 2.992032 and 2.991921 at index 3, where the measured endpoint value was 2.991952. Those values are numerical evaluations of a sharply varying integrand.

Job 145953639311 retained the sampled curves and all 300 physical input members in artifact 15971130244, 88,357,297 bytes, SHA-256 `a7b9f6fcf07a819f0ab9a002433ec9ea505cc7ad40a969408c19a7b6dbf9a246`. The new arc probes preserve the exact same movie and initial reference. They change the measured curvature peaks, so the six- and eight-grid maxima above must be read with their stated sample domains.
