# Four actual second-saddle launches on the unchanged first 2.26/.018 shoulder

Use the [unrestricted target](2026-12-10-the-rotation-selected-rim-opens-a-new-saddle-when-all-three-physical-layers-and-the-density-are-released.md) after the Cauchy field at the [selected port](2026-12-10-mirror-length-room-and-the-discrete-phase-flux-on-the-twelve-new-terminal-sections.md). [Code](../scripts/r940_test_both_unit_rotation_slices_and_redevelop_the_newly_created_signed_saddle_after_the_018_port.py) and [settings](../computations/20261210-twelve-rotation-slices-and-four-new-radial-continuations.json). Evaluate the saved density in the squared polar radius. With $s=0$ at the seam and $y=1-s/L$, change the subsequent radius to
$$
 J_\lambda(s)=\lambda J(1-s/L)+(1-\lambda)(J_0+sq_0).
$$
This preserves position, first derivative and zero second derivative of the intrinsic radius at the seam, not the fitted interior jets. Continue the actual $Jc,J^2 b$ system, position and orthonormal frame. The goal is depth .21682445497. Stop at 1.2 times the allowed curvature.

|strength|first sample crossing 1 (4096)|stop depth 1024|2048|4096|4096 final max angular frame residual|
|--:|--:|--:|--:|--:|--:|
|1|0.00555559|0.00704915|0.00723542|0.00708497|0.00012902|
|0.5|0.01460903|0.02149361|0.02150244|0.02162052|0.00167828|
|0.25|0.03350347|0.21110266|0.20602978|0.20199306|0.04330666|
|0.125|0.02035386|0.10917395|0.03586282|0.02587632|0.01605872|

None reaches the next zero. Especially for .125 the stops depend strongly on resolution and should not be interpreted as an exact singular time. The first two cross early with a much smaller angular discrepancy. Stored fields outer-band-*.npz in artifact 16429011236 are interrupted saddle traces, **not** parabolic mouths. Change the onset and taper independently, keeping the same initial physical frame.
