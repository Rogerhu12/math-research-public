# First-mode resonances for the slow36 low-positive-G design

状态：**有限线性计算与真实原生初值；未通过完整非线性BVP。**

The selected native preparation used physical delta **.07491260457701587**. This number comes from the frozen fast45 **reference-chart direction**. The formal low-G port has physical m=3 slope **21.398688018893054**, while the reference-chart terminal data imply **21.79360306621**. Two reconstructions of the reference-chart direction corroborate each other. Neither independently measures the formal low-G port slope. Using the separately recorded native slope and the literal bridge gives the current port's finite linear root **.0749125953185946**. The 9.26e−9 difference explains why the reference-chart anchor was already a close seed. No interval uniqueness or nonlinear solution is claimed.

## Separate input directions

For a plain support perturbation in mode m=3 the exact material inlet linearization has horizontal vector `cos(3u) er−sin(3u) et/3` and zero height. Let f,g denote horizontal and vertical amplitudes, a the radius parameter, v=a', b=sqrt(1−v²). The original meridian equations are
```
f'=[−(m²−1) v f−m² b g]/a ,
g'=[ (m²−1) v² f/b+m² v g]/a .
```
The slow36 transfer starts from (1,0) and propagates all six physical stages. For a chosen bridge entrance ray, the determinant between the terminal pair and the ray vanishes at the linear resonance. All runs split the actual turn ramps at their physical stage endpoints and their .05/.95 polynomial changes.

The old 65-point reference chart tabulates f/a of the fast45 backward-line computation. From its 20 interior reference-prefix ordinates, two independent basis transfers fit the single unknown g(0) after normalizing f(0)=1. The finest fit has g(0)=−9.45674e−12 and maximum ordinate mismatch 1.32056e−11. It gives entrance direction (.8961766668061,.4436973989921). Alternatively the final reference-chart value h=f/a and input derivative determine f'=a h'_chart/Lref+v h and hence g there. The actual-cut geometry (r=.3, w=.08000000000000027 and w_r=−1.866666666666673) gives the literal 64-point ShortBridge length .9306922699336538. Backward transfer of the **reference** terminal data gives entrance direction (.8961766668157,.4436973989727), agreeing with its interior reconstruction within 2.2e−11. Recasting that reference end pair as a Robin line implies D3=21.79360306621. Using this reference ray yields the original preparation anchor .0749126045770; the R120 base .0645 has normalized mismatch +.06546952 against that direction.

The separate formal native job 141409831471 directly records the actual `port['linearSlope'][:24]` for port SHA-256 `55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2`. Its first slope is D3=21.398688018893054. We start the independent backward bridge propagation directly from its true cut line `(−w(r D3−9)/8,1)`. This calculation does not use the reference-chart ordinates or their fitted ray. The subsequent forward slow36 transfer and scalar root give:

| Nominal resolution | Actual-port slow36 root |
| ---: | ---: |
| 128 | .0749125944754571 |
| 256 | .0749125952392551 |
| 512 | .0749125953139504 |
| 1024 | .0749125953185946 |

At 1024 the actual entrance unit ray is (.89617674949735,.44369723197285). The finite local determinant derivative is −6.27060698. Against this true direction the already used reference seed has determinant −5.80559e−8. The true port's root corresponds to additive p0=.0104125953185946 when the original base remains .0645. Both estimates lie in R120's first-cycle diameter window delta≤.075.

## What the original native preparation used

At the cluster's actual positive G=.012 the selected consumed field used the earlier additive p0=.010412604577015871, q scale=.012, zero higher physical support coefficients, the native exact inlet, the native chart and the full original port. The Python consumer calls the actual `flow(p0).backward_line()`; it does not use either fitted reference direction as its physical port. The actual native entrance ratio g/f was −1.8096514027536836e−8 and the physical cut pair was (.00005587760221567,.00216546818045150). Raw SHA-256 `88935ac060391bc5dbb9ef52dae6d5b8dc27e6a6bb66378e421e06db46fed135` passed the original square-root domain at every requested probe in its 414 cells. Full maximum RMS was .81324125; the largest outlet defect was the m=6 physical row 2.1583943443e−6 (weighted 1.0791971721e−4). The inlet BC was zero. This is a finite initial field. Its full original nonlinear solve is separate.

For a small positive G, start with pure first harmonic a1=G. Higher physical harmonics scaled linearly from the high-G B core would generally introduce nonresonant first-order defects. The native full-field seed at physical stations projects `(G/q_scale)[f(cos(3theta) er−sin(3theta) et/3)+g cos(3theta) ez]` in the real basis, then enforces the exact inlet with the original taper. The original `model.seed(401)` calls `flow(0)`, so changing p0 after that old call would leave the wrong physical linear solution inside the seed. The provided consumer evaluates `model.chart(t,p0)` and the true backward line at the requested physical delta. Its default preserves the historical prepared raw; a subsequent independent seed may request `--physical-delta .0749125953185946`. Changes in design G or delta are not fixed-g refinements.

The two ray calculations and their full scalar levels were executed in V8. From the topic:
```sh
node scripts/geometry_f9f458c8_slow36_linear_resonance.mjs ORIGINAL_CHART_JSON \
  scripts/geometry_f9f458c8_cap_slow36_profile.json
```
The output is `2026-11-29-f9f458c8-math-slow36-linear-resonance.json`. The original native seed entry is `scripts/geometry_f9f458c8_low_g_resonant_seed.py OPTIONS_JSON OUTDIR`.
