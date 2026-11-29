# A low-positive-G resonance for the actual slow36 design

状态：**有限线性数值证据；新原生非线性种子尚待实际返回。**

A finite transfer calculation in the first physical Fourier mode gives the slow36 resonance at physical delta **.074912604577**. The base of the current nonlinear design is .0645, so the corresponding additive solver coordinate is **+.010412604577**. At the original base the normalized linear cut mismatch is +.06546951654. The new value lies inside the R120 first-cycle diameter window delta≤.075. This computation supplies a finite linear input for a small-amplitude continuation; no nonlinear, tail, complete geometric or fixed-metric result follows from it.

## Actual stable bridge and meridian transfer

For the plain planar support perturbation in mode m=3, unit material arclength at the inlet gives the horizontal vector `cos(3u) er − sin(3u) et/3` and zero height. Denote the scalar horizontal/height amplitudes by f and g, and let a be the radius parameter, v=a', b=sqrt(1−v²). The original meridian linear system is
```
f' = [−(m²−1) v f−m² b g]/a ,
g' = [(m²−1) v² f/b + m² v g]/a .
```
The actual stable port determines a line at the start of the common bridge. The given native 65-node chart was generated from the fast45 reference linear solution, with tabulated values f/a, normalized by f(0)=1. We use all 20 positive interior reference-prefix samples, without differentiating the clamped chart. At each sample we propagate both basis inputs (1,0),(0,1) and fit the one unknown g(0) by least squares. The clamped cubic's imposed initial derivative is separate from this reconstruction. Both profiles start the same bridge at radius 1 with the same original port, curvature four, peak fraction .2. The physical bridge length is 1.5024539658400866−.5717616959064328. The old reference prefix length is .42966341120154283.

Propagating the resulting fast45 solution up to its bridge entrance gives the oriented unit ray approximately (.8961766668060542,.4436973989921403). For slow36 define M(delta) as the determinant of the full six-stage image of (1,0) with that ray. Its zero is the same linear transversality condition as the original `flow.backward_line().core[1]=0`. We propagate the actual profiles using their analytic turn-ramp velocity and primitive, with RK4 split at every .05 and .95 piece break as well as each physical stage endpoint.

| Nominal steps per stage | Max interior chart f/a mismatch | Slow36 root |
| ---: | ---: | ---: |
| 32 | 3.78035e−7 | .0749124499231 |
| 64 | 2.35864e−8 | .0749125949760 |
| 128 | 2.51316e−9 | .0749126035563 |
| 256 | 2.11222e−10 | .0749126044961 |
| 512 | 1.32056e−11 | .0749126045770 |

At the finest level the inferred reference g(0) is −9.45674e−12. Slow36 gives M(.0645)=.06546951654, M(.075)=−.0005480028172 and central derivative about −6.27061002 at the zero. Its physical image at the bridge entrance is (.279354944902,.138308736480). These are refined floating-point calculations with an independent 20-sample consistency check. They do not establish interval uniqueness over the design domain.

The terminal end provides an independent direction. The actual cut from job 141404721777 has radius .3, planar slope .08000000000000027 and radial slope derivative −1.866666666666673. The original 64-point Gauss–Legendre ShortBridge yields length .9306922699336538. At the cut, the original chart value h=f/a and its prescribed reference derivative determine f directly and f'=(a/Lref)h'_chart+v h. Substitution in the first linear equation determines g. This gives (f,g)=(.00006692117032769453,.00271825223126194). Propagating these terminal data backward through the actual bridge at 1024 nominal steps yields the unit ray (.89617666681570,.44369739897265). It agrees with the forward prefix reconstruction within 2.2e−11 in Euclidean norm. The terminal line relation gives an independently inferred physical m=3 port slope of 21.79360306621; this last number is inferred from the terminal samples, not a claim of a direct listing of the port's slope array.

## A compatible native seed

Keep the original slow36 base .0645, the original q scale and angular warp reference .012, and the same native port, flow, full Jacobian and terminal equations. Set p[0] equal to the physical root minus the retained base. At each small positive G begin with the pure first harmonic a1=G, a2 through a24 zero. The extrinsic design still freely solves the higher physical coefficients. Scaling R119 B's higher coefficients linearly in G instead would generically impose nonresonant higher-mode cut defects of first order. An asymptotic predictor with higher terms of order G² and above is a different possible start.

Build the original model with the desired G in the plain odd-sum gauge. Call its actual `flow(p[0]).backward_line()` and recover f,g over the whole prefix *and bridge*. The original unmodified `model.seed(401)` obtains its meridian from `flow(0)`, so just overwriting p[0] after generating the old native shape uses the wrong linear solution. The accompanying native seed consumer instead uses the same original base chart breakpoints, evaluates `model.chart(t,p[0])` for physical locations, and then projects
```
(G/q_scale) [ f (cos(3 theta) er − sin(3 theta) et/3) + g cos(3 theta) ez ]
```
in the original basis at the actual computational chart. It enforces the exact original inlet with the original taper and high-frequency lift, reports the actual native stable-line transverse component and all original BC rows, and writes an unaccepted binary checkpoint in scratch. Choosing G=q_scale=.012 avoids any amplitude mismatch in the first projected seed. The template may use a smaller G only with the stated global scaling. Each later amplitude must pass the original physical and nonlinear tests. Actual returned high-G coefficients and delta, the complete DN, and fixed-g refinements remain open.

The scalar investigation was executed in V8 at all five resolutions. Run it from the topic:
```sh
node scripts/geometry_f9f458c8_slow36_linear_resonance.mjs ORIGINAL_CHART_JSON \
  scripts/geometry_f9f458c8_cap_slow36_profile.json
```
Its complete scalar output is `2026-11-29-f9f458c8-math-slow36-linear-resonance.json`. The original-Python seed consumer is `scripts/geometry_f9f458c8_low_g_resonant_seed.py OPTIONS_JSON OUTDIR`, with native slow36 low-positive-G options and p0 as above. No native execution or convergence of that new low-G seed is asserted by this scalar note.
