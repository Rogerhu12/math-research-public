# R2280. The true full-sphere maximum metric error drops at four physical clocks

Use the original repaired R2151 initial metric $g_*=F_0^*e$ at every material point. At each time below the fourth R2200 shoulder fit, the mirror-projected physical waist and the matching polynomial polar caps give a closed $C^2$ surface whose maximum relative metric error is at most 62 percent of the corresponding original maximum. The spectral error is the supremum over the entire sphere and every nonzero material tangent vector.

| Time | Original complete sphere, ppb | Corrected complete sphere, ppb |
|---|---:|---:|
| .015225383132953851 | [2.58646093, 2.78922546] | [1.41805469, 1.55161789] |
| 5/256 | [2.43816872, 2.63286326] | [1.36879350, 1.49945514] |
| 1/2 | [.93089031, 1.02339776] | [.42279547, .46398879] |
| 1 | [1.08967959, 1.17640443] | [.53713241, .61300571] |

The cap matters in this comparison. At time $1/2$ it supplies the upper and lower endpoints of both full-sphere brackets. At $5/256$ the original cap maximum is below .484148 ppb and the corrected cap maximum exceeds 1.147996 ppb, even as the full-sphere maximum decreases. The four comparisons establish improvement at these clocks. They leave the continuous-time and successive-refinement conditions open.

## Physical surface and reproduction

Use the saved fourth shoulder positions with 449 radial controls and azimuthal index 64. Keep only the material mirror characters through frequency 128 in the waist command. The removed position and transverse modes cost at most .000378 ppb in the shoulder Gram comparison, computed by summing their absolute coefficients with the radial and angular derivative multipliers. Each cap is the physical-radius piecewise quintic with the saved interior two-jets and the exact R2200 cubic B-spline two-jet at the seam, pulled back by the native transition. At the pole the non-affine field vanishes through second order. Both hemispheres use the same material mirror extension. [Original shoulder controls](https://github.com/Rogerhu12/math-research-public/actions/runs/48925013981) · [Original repaired shoulder comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/48949894898) · [Immutable polar controls](https://github.com/Rogerhu12/math-research-public/actions/runs/48949303512)

The verifier checks the SHA-256 of each previously generated polar position definition before reading it. It treats the initial and positive material maps in the same chart on every native and fitted radial cell. At the center the regular polar tangent is evaluated by polynomial division. In the other cells a common constant tangent rescaling preserves relative eigenvalues. The whitened Gram polynomial has radial and angular degrees at most 252 and 288. The grid uses 384 radial Lobatto intervals and 768 angular intervals per quadrant. Degree-7, 14 and 28 radial surrogate bounds and full degree norming enclose the between-node residual. The job combines these polar bounds with the shoulder comparison after the directed waist allowance. [Exact program](https://github.com/Rogerhu12/math-research-public/blob/0a6fba519d77b0e2979eac5abc9b5d1caa5e186d/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Public run 48956333373](https://github.com/Rogerhu12/math-research-public/actions/runs/48956333373)

| Clock index | Job | SHA-256 of sharp-cap-polynomial-gram-{index}.json |
|---|---:|---|
| 0 | 150575096769 | 7985463438792a485c49fc1f4a8863c020df8d738f21549cf02dea5d2a381c32 |
| 1 | 150575096472 | a6a8df6cc41a8824f18628e0fa291d6772545c5fb2c620b0bb6bc689b58eb9e4 |
| 2 | 150575096771 | e802afd6038f21d0eea02da0042f1eeb886cef0ccb68734969673e003630c73b |
| 3 | 150575096738 | c0f14b8303daff8614e54bc58ec9c3f678c121b4cd278b8d3c1c14cf844cab22 |
