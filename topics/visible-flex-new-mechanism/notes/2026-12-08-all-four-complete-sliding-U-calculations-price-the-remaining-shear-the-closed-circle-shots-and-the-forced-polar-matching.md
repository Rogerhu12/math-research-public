# The two-bend U sphere with a wide polar transition

The complete initial metric uses the cap shoulder of width 0.50 at every phase. The actual tube radius is 0.55808664632, cap depth 0.79949999215, centerline length 7.73575191895 and pole-to-pole intrinsic distance 8.21034697027. The geometric proof gives the whole continuous rolling radius 0.52, initial diameter below 4.91, marked displacement at least 1.55 and positive terminal unmarked displacement. The physical material metric still differs across time.

## Whole-surface distances and actual geometry

For each phase, the maximum over the entire material sphere of the sum of its two pole distances is a registration-independent number. Contracting the straight axial pieces to the shortest length in each of twelve time intervals gives a comparison surface. A piecewise affine potential on its angular half-strip extends by reflection and then over both caps. The minimum of the twelve computed lower bounds for this maximum was 9.71130856224. The computed upper bound across all times for the corresponding sum of two Euclidean chords was 9.42668633658. These calculations used floating-point certification margins. The two-focus inequality that excluded the oblate body has positive margin here. It concerns the largest distance sum, and gives no pointwise matching of free material.

In the fixed longitudinal registration the graph of 111 by 44 physical stations with the two poles has a different result. BLW short chords give upper bounds for the intrinsic lengths of its edges. Taking a shortest path in this graph and the largest bare chord of the same two labels in another phase gives an excess **1.3809743581**, at row-major labels 3712 and 1293, with the chord at phase 8 of 0 through 8. The graph calculation supplies a candidate for a strict obstruction to this registration. The zero angular correction had the best working-grid peak of the seven tested scalar registrations. Across the nine times, the independent physical two-jet grid gave maximum pair log 1.3878586665 and RMS 0.2593925282. None of the four positive trial sizes of the conservative Cartesian correction lowered the working-grid peak. The retained coefficient was zero. No common-metric step was accepted.

## Two-ended closed-circle development

Thirty discrete shots covered three angular cutoffs for each of five middle profiles and five spherical end data. The round control from the middle reached a polar circle 0.0008 before the tip. Its finest maximum Gram error was 1.65e−12. The inverse round control reached the actual middle with zero plane residual and maximum Gram error 2.27e−14. The maximum sampled principal-curvature magnitude of the round control was 1.845314.

Every nonround forward shot violated the physical curvature or Gram tolerance before reaching the pole. At cutoff 18 the four forward profiles stopped at axial coordinates 4.81511, 4.73617, 4.57830 and 4.45990, starting at 3.86788. Every nonround inverse shot also stopped too early. The finest cutoffs stopped between 8.18207 and 8.19560, well before the middle. Increasing the angular cutoff generally shortened the development. These failures of a Cauchy algorithm in a mixed-type problem do not exclude a solution of the two-ended boundary value problem.

## Actual second- and third-order polar loads

Seven bend angles and six Fourier cutoffs gave 42 static leg-length pencils. Of three candidate degeneracies, the best independent full-angle first-order strain after reconstruction was 0.225639, at bend 0.55, cutoff 14, refined leg 0.754567. Its normalized forced quadratic component was 0.454171. Its complementary cubic component was about −63614. The two other refined full-angle defects were 0.550809 and 0.486240. The large cubic load depends on the complementary solution chosen after the failed quadratic equation. None of the candidates gives a verified infinitesimal bending field, much less an integrable branch.

## Reproduction

The unique trigger was 9bb345e0594baed18cdca767982b23b60308d769, run 47988603412. The world, flow, potential and Taylor jobs were respectively 147215050636, 147215050922, 147215051012 and 147215051046. All four finished successfully.

| Artifact | Bytes | SHA256 |
|---|---:|---|
| 16136406045 whole-sliding-u-sphere-world | 2038172 | e42fb80f8900fb1b355fc0c581e948e9ac960b4fef22db9a6d4c02f986a0bc17 |
| 16136145933 whole-sliding-u-sphere-flow | 4444903 | b7568faee6321b7a3f8aa6fa3a52f01ac590705094e196fd4cdf2c2d30cd0e8b |
| 16135509817 whole-sliding-u-sphere-taylor | 1944 | 9311e4432db15960cb9098d4055fbc5fce143eaccfd23ea84447d93acb2d5f36 |
| 16135478045 whole-sliding-u-sphere-potential | 81515 | 4fb21204b8f932469d05bd40ccdb0981064a95c5e43e441e7e775046f4a91769 |

The full input configuration pins the Cartesian evaluator, all four scientific sources and their dependencies. The ring equations and exact positive polar data are in [the circle development result](../results/R940-periodic-binormal-circle-development-reduces-the-closed-u-sphere-common-metric-to-one-real-evolution-and-one-mirrored-closing-circle.md). The second- and third-order equations are in [the forced polar matching calculation](2026-12-08-physical-static-leg-length-pencils-and-the-regular-second-and-third-order-matching-conditions-of-the-sliding-bend-sphere.md).
