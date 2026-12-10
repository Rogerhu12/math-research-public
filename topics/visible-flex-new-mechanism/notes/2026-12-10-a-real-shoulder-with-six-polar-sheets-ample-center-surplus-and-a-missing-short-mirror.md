# Six sheets at the actual terminal mouth

Run 48606578545, [physical three-cell solver](../scripts/r940_force_three_mean_turn_crossings_and_six_polar_sheets_during_the_physical_three_cell_solve.py) with [these parameters](../computations/20261210-open-a-six-sheet-true-mouth-while-paying-the-physical-rolling-and-height-charges.json). Use the old rolling-mouth controls with exact angular knot insertion, then vary the waist, the lengths, and all three curvature bands. Charge the sign of the initial mean turn and the dot product of the projected vertical fields relative to (1,0) with a direction turning through 3π on the material quarter. The [required covering count](../results/R940-three-transverse-mean-turn-crossings-force-six-sheets-on-a-small-genuine-shoulder-and-preserve-the-planar-marks.md) is tested again on the propagated mouth independently of the target rays.

|angles|polar turns on full circle|distance to polygon|front focus|tail focus|physical center margin|
|--:|--:|--:|--:|--:|--:|
|384|6|0.0461137|0.9641077|0.9592404|4.2507778|
|640|6|0.0693412|0.9627049|0.9586966|5.6892172|
|1024|6|0.0908617|0.9625773|0.9581120|5.8695048|
|2048|6|0.0755462|0.9625312|0.9568756|5.8680457|
|4096|6|0.0720520|0.9625462|0.9568760|5.8712841|

All five have three initial mean crossings per quarter. No controls changed after 1024. The 4096 initial intercepts are 1.45000381 and .56500381, sampled front and tail radii at most 1.455254. Actual lengths .05600021, .05702063, .000032101; J=1.09981435 and slope .05145919. The short mirror requires .523278 but simultaneous entry and interior alternatives give at most .461281 on the finite hull calculation at ceiling 1.47. The separate tilt test reports a minimum height of 1.52842. At vertical translation .69895237 the affine level test reports a negative .006275 horizontal sum (four crossings); the vertical negative quarter lobe reaches distance .001297. The short leading travel also has to change to let the end wave reach the central circular meridian. The six-sheet gain is real on these finite grids, not a certified filling. Artifact 16435646857, triple-turn-4096.npz SHA256 ea22b320c316127b49094cc57c8a966526ce310407e599a393778b9354d69361.
