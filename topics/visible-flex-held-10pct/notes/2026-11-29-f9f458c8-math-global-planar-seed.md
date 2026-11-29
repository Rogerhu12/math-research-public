# A full-prefix planar initial state using the original exact-core lift

状态：**有限数值证据；仅为原完整模型提供初值。**

Use the actual slow36 profile, `delta=.0645`, original M24 cylindrical basis, original 65-knot adaptive angle chart and original reference lift with the standard window [.5,.9] of the prefix length. The original core, physical controls, meridian profile, all boundary equations and model Jacobian stay in their published coordinates. This finite state supplies an alternative initial guess after the previous cold field failed the Frenet square root in 92 unchanged intervals.

At the true original inlet let `q Y0=P0`, the cylindrical orthogonal projection at 3072 angles of `Gamma(theta0)−exp(i theta0)`, and let `H0=Gamma(theta0)−exp(i theta0)−P0` be the exact-core lift remainder. The native state at physical station `s` is simply
```
Y(s) = a(s) mu(s) Y0
mu(s) = chi(s) [c + (1-c) W(s;.01,T)] .
```
Here W is one before its first endpoint, zero after the second, and one minus the standard quintic smoothstep between them. The original `chi=W(s;.5*prefix_end,.9*prefix_end)`. Use `c=.6` for R119 B, `c=.3` for R116. All nonconstant vertical modes vanish. The independent reference uses the complete native core at its actual material label. The horizontal physical latitude divided by its radius parameter equals
```
exp(i theta(s,psi)) + chi(s) H0(psi) + mu(s) P0(psi).
```
This is the expression measured in the scan. It retains the high-frequency inlet remainder at its original coefficient chi; only the represented low Fourier state changes. On the inlet it is the full specified curve, so the native inlet equation holds. After the original lift window the entire field is the round revolution background. At the outlet, the exact planar circle has vertically constant Frenet velocity, hence all modeled nonzero height components and their terminal derivatives vanish. Floating-point normalized boundaries and the native complete collocation and five-point RMS require the original program separately.

The scan reads the real regenerated chart from native job 141396779929, including its actual flow end 1.5024539658400866 and prefix end .5717616959064328. It evaluates all angular jets from the full analytic inlet core, the exact reference lift and the original finite Fourier projection. For a planar unit-scaled latitude the Frenet margin simplifies exactly to `1−(a'/kappa_unit)²`. Tracking **signed** curvature as well detects reversed orientation at a sampled angle, which an absolute-value minimum would miss. All stages of the six-part physical prefix are included, with the ramp breakpoints added explicitly.

| Mother | T | Radial stations × angular samples | Minimum sampled margin | Minimum signed unit curvature | Minimum chart speed divided by a |
| --- | ---: | ---: | ---: | ---: | ---: |
| R119 B | .18 | 786 × 6144 | .2881554003 | .2044663508 | .904000 |
| R116 | .18 | 786 × 6144 | .7179583802 | .1680589126 | .904000 |

The two coarser checks have 210 × 1536 and 402 × 3072 points. The source also records end stations .06 and .24 for the same inlet transition. No angular or radial enclosure is claimed for these sample extrema. The full bridge is round, with exact margin `1−a'²`; its actual native finite domain and the full-system merit are checked in the native transport. A valid initial square root does not imply small collocation residual or convergence. No BVP, all-time metric, tail closure, embedding or reach is inferred from this check.

The input chart resides in the short-lived native run artifact and is regenerable from the original reference inputs. From the topic directory run
```sh
node scripts/geometry_f9f458c8_global_planar_seed_scan.mjs ACTUAL_CHART_JSON \
  scripts/geometry_f9f458c8_cap_slow36_profile.json \
  notes/2026-11-29-f9f458c8-math-cap-held-q1235.json \
  notes/2026-11-29-f9f458c8-math-compact-gap-cores.json \
  .5717616959064328 1.5024539658400866
```
The scan's scalar output is `2026-11-29-f9f458c8-math-global-planar-seed.json`.
