# Real second intervals, with a zero and a nonzero incoming second derivative

Use the [first parabolic launch](2026-12-10-restarting-the-real-developed-frame-with-the-released-radial-density-crosses-focus-long-before-the-next-zero.md) and the [new two-cell station](2026-12-10-the-corrected-whole-wave-survives-its-true-second-cell-but-fails-off-center-immediately-beyond-it.md) as distinct inputs. [Source](../scripts/r940_fit_the_second_physical_saddle_by_two_smooth_signed_degree_charges_and_the_actual_roll_inequalities.py) and [settings](../computations/20261210-second-physical-saddle-and-signed-area-fitting.json). Integrate a degree-seven Bernstein $J''$ twice, keeping the actual first control 0 or .392804506336 and the last zero. Solve for six controls and true length against the re-developed geometry. A smooth localized degree charge uses the line integral of $(-Y,X)/(X^2+Y^2+\delta^2)$ about each target point divided by $2\pi$, exact on each polygon edge. This is a positive-kernel average of winding, not a degree certificate.

Two seeds per input. For seeds 0 and 1 after 512/1024 adjustment, freeze and test at 2048/4096. At 4096:

|seed|depth|peak .295 focus|center exposure|$S_h$|$A_h$|height gap|
|--:|--:|--:|--:|--:|--:|--:|
|0|0.0132966|0.9898403|0.1111273|2.4318522|4.9403916|-2.0544710|
|1|0.0080000|0.9852312|0.0604520|1.5563415|4.7198431|-2.8398708|
|2|0.0132873|0.9897637|0.1111282|2.4319638|4.9404117|-2.0543398|
|3|0.0080000|0.9852320|0.0604520|1.5563405|4.7198431|-2.8398720|

Seed 0 reduces the earlier deficit 3.21800, but the vertical degree charge at (1.118,.478), width .065, is −.05465752, whereas all coarse charges were positive. Seed 1 ends at the lower length bound. The focal and exposure numbers are finite samples; the new exits still fail the stated direct positive height test numerically. Full sampled fields including all 40 depth stations: artifact 16430060301, new-shoulder-0-4096.npz and new-shoulder-1-4096.npz. Change the actual upstream curvature before reattaching an interior.
