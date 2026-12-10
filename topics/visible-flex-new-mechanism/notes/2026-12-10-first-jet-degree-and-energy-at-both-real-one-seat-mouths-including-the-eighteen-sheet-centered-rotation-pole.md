# A different first-jet degree at the two nonmirror mouths

Run 48631393925, [critical-point and normal test](../scripts/r940_count_first_jet_sheets_at_distance_extrema_and_pay_the_same_normal_on_both_nonmirror_seats.py) using [these physical rings and pole positions](../computations/20261210-first-derivative-normal-screen-on-both-physical-nonmirror-mouths.json). Apply the [two-sheet necessary condition](../results/R940-the-conjugate-pole-value-needs-two-sheets-with-no-mirror-and-every-distance-critical-point-gives-an-affine-test-in-the-polar-normal.md) to the affine scaled pair on each full polygon. The azimuths follow initial normal angle in order, which is sufficient for counting and line integrals. At a fixed candidate pole first require positive support at all vertices. Count distance minima, then pay the equal-weight cost on every selection of two minima and two maxima when there are at most nine of each. The last necessary linear relaxation bounds one common normal using a polytope containing the unit ball and 64 sites for separation, interior ball diameter and polar ball contact with r=.2948 and D≤2.949. A relaxed normal may have norm strictly less than one.

|classification of 1449 points|original 32768|centered 65536|
|--|--:|--:|
|nonpositive support|52|60|
|fewer than two minima|447|220|
|equal weights fail|877|964|
|remaining linear relaxation fails|59|124|
|relaxation left open|14|74|
|more than nine minima|0|7|

For the vertical normal, the maximum signed polygon energy among positive-support positive-height entries is −.51211476 and −1.36227658 respectively. In both cases the maximizer is (0,0,1.465). On the centered example, every one of the seven axial heights from .45 to 1.465 has **thirty minima and degree −2**. Thus even at the pole exhibiting a high positive rotation count, the measured first-jet loop has the wrong sign. The original displaced example (−.99004,.00393,1.05) has degree −1 with energy −4.33824. The largest discrepancy between the signed crossing counts and the sum of segment arguments in turns was below 4e−15. The centered 4096 grid had 973 equal-weight failures versus 964 at full resolution, so the coarse grid cannot replace the fine polygon.

These are floating point screens at a finite set of poles. They do not settle all inclinations at the survivors or bound the interpolation defect. Artifact 16447981807. SHA256 of charged-normals-0.json is 31bec43457536eded0a3465ad8bac13a67cd0fba1ccdc5b21e73559c56dc0169 and charged-normals-1.json is d4a6abe44ec07cebdc2a7b3ec76c3223b2012cd0c0c6b55c7f0eb27035d6d61f.
