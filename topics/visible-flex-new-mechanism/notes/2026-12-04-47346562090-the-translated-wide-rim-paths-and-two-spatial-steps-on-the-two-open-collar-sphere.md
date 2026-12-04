# The translated wide rim paths and two spatial steps on the two-open-collar surface

The two rigid material boundaries are the wide shoulder at its registered cut and the scale-two Smyth disk at cut $.375$ and height $1.43$. The inherited spatial surface has the two literal open archived donor collars of the third compact return. The new deformation multiplies its actual Cartesian position by a quintic radial B-spline times a cosine series added to one. The free displacement is supported in the material fraction interval $[.13,.87]$. This keeps the collars and the earlier physical surface as an independent backup. [Original position and collar reads](2026-12-04-47343979692-both-open-wide-rims-survive-the-spatial-curvature-and-normal-ball-tests.md)

For a fixed signed angular offset, an exact rotational metric makes the complete intrinsic distance between the two hard rims independent of simultaneous rotation. The hard-end chords and the tangent planes give a lower bound under the stipulated reach. Let $d$ be a chord, $B=10/(2H)$, $\theta_i$ its two angles to the end tangent planes and $a_i=\min(d/2,\theta_i/B)$. Every shortest geodesic on the complete carrier has length at least
$$
d+\sum_i\left(a_i-\frac{\sin\theta_i-\sin(\theta_i-Ba_i)}B\right).
$$
The two disjoint end intervals spend at least these turning losses. For another simultaneous rotation a single path on the fully specified body has length $U$. A relative metric tolerance $\varepsilon$ would require $L\le U\sqrt{(1+\varepsilon)/(1-\varepsilon)}$ if $L$ is the previous lower bound.

| Angular offset | Largest hard chord | Hard chord plus turn | Shortest final path | Longest tested final path | Numerical relative-error floor |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.50321270 | 1.54806351 | 1.18233576 | 1.55687438 | 0.26317149 |
| 0.45 | 1.52490393 | 1.57065201 | 1.21387206 | 1.58136684 | 0.25212009 |
| 0.92 | 1.59455445 | 1.64235210 | 1.33773442 | 1.69579669 | 0.20232151 |
| 1.49 | 1.73805138 | 1.78845902 | 1.54487462 | 2.02974583 | 0.14537433 |
| 2.12 | 1.92526787 | 1.98098556 | 1.80447453 | 2.33282715 | 0.09305505 |

The path search evaluated 240 positive-metric interpolation proposals. It selected 69 paths for independent integration on the actual physical field at quadrature orders four and seven. The largest disagreement at the final state was $.07887631$. The values in the final column are numerical indications. The longest tested path is used only to choose a direction, since it need not be a shortest path.

Two physical linear programs used 15064 and 15070 rows, respectively, including 180 active two-ended normal-ball rows each. The original five angular offsets were held fixed. Each proposed spatial state was measured on both material layouts, the saved hard transverse sections and the retained canal witnesses. The fitted coefficients had final absolute amplitude bound $.00517945$. 

| Direction | Fraction | Largest physical curvature | Largest sampled penetration at $.30049$ | Length objective on the same paths | Outcome |
|---:|---:|---:|---:|---:|---|
| 1 | 1 | 3.34140097 | 1.893e-8 | 0.23622978 | rejected |
| 1 | 0.68 | 3.31855264 | 2.220e-16 | 0.23633735 | selected |
| 1 | 0.38 | 3.29716237 | 2.220e-16 | 0.23643777 | admitted |
| 1 | 0.18 | 3.28672636 | 2.220e-16 | 0.23650449 | admitted |
| 1 | 0.08 | 3.28672636 | 2.220e-16 | 0.23653778 | admitted |
| 1 | 0.035 | 3.28672636 | 2.220e-16 | 0.23655275 | admitted |
| 1 | 0.015 | 3.28672636 | 2.220e-16 | 0.23655940 | admitted |
| 1 | 0.006 | 3.28672636 | 2.220e-16 | 0.23656239 | admitted |
| 2 | 1 | 3.44930419 | 3.238e-6 | 0.23614391 | rejected |
| 2 | 0.68 | 3.32755561 | 2.220e-16 | 0.23622051 | selected |
| 2 | 0.38 | 3.32281517 | 2.220e-16 | 0.23629213 | admitted |
| 2 | 0.18 | 3.31965962 | 2.220e-16 | 0.23633976 | admitted |
| 2 | 0.08 | 3.31808328 | 2.220e-16 | 0.23636355 | admitted |
| 2 | 0.035 | 3.31737424 | 2.220e-16 | 0.23637425 | admitted |
| 2 | 0.015 | 3.31754316 | 2.220e-16 | 0.23637900 | admitted |
| 2 | 0.006 | 3.31814884 | 2.220e-16 | 0.23638114 | admitted |

Both selected fractions were $.68$. A new search on the final world gave length objective $.23624854$ and same-angle relative-error estimate $.26317149$, following $.23656438$ and $.26355643$ initially. The final world had origin radius $1.47698248$, sampled signed offset flow minima $.15954916,.41524809$, and maximum principal curvature $3.32755561$. The work and independent material grids measured ring-relative Gram errors $12.63564377,12.05717843$ and latitude phase errors $1556.23988,740.40381$. The stronger auxiliary ball radius $.3058$ had inward penetration $.0001807281$. The two selected steps preserve the literal open archived donor collars. Whole-surface continuous reach, a rotational metric, and transfer to the original analytic donors require separate proofs.

[Official run 47346562090](https://github.com/Rogerhu12/math-research-public/actions/runs/47346562090), [job 145087691594](https://github.com/Rogerhu12/math-research-public/actions/runs/47346562090/job/145087691594). The new path, physical constraints, entry, configuration and workflow blobs were `d7c9d66d275327314b017a6441a62ded96111711`, `ea7d1289c7229c4c69d4cae9d6f281682ce3fbbd`, `482e9da2b79f45308b9ffb0f165fc4fbbbd4371f`, `c146bcd49e8f4c4a30c734d003cc65f7227e2853`, `3d288d8b6ae6da6ae9c1092658a3c5d7302bf08d`, with main trigger `12531321f7f8c0778ea66d060afa5b64f3d316d6`. Inner scientific time was 217159845144 ns and outer time was 217994132575 ns. [Artifact 15848651785](https://github.com/Rogerhu12/math-research-public/actions/runs/47346562090/artifacts/15848651785) has 1327518 bytes with SHA-256 `f1460f8df883da96c6d1e7f3a11d19dac994d6b89fd6a4ddb3a3b927e480b14f`. Its 55283-byte summary has SHA-256 `6146c87ea27299166d9c747954d0946c4a2eb99978f1ba73e75d0f5fd47d1d45`. The parent source panels, three compact returns and earlier material-coordinate solves were read from their archives.

| Member | Bytes | SHA-256 |
|---|---:|---|
| wide-distance-shape-material-0.npz | 434617 | `08239d9437bac640260edc55cc2efb14c9a6bdd54dafc4784e6c7ad7ee89bbce` |
| wide-distance-shape-material-1.npz | 831024 | `7f5a47a4d546d1739557fae05b5e556c9036f6244d6dbcbf314178347c0f90f1` |
| wide-registered-path-spatial-controls.npz | 1276 | `40dd58721d7266a6f70fac1a1ec30285419a5e2da505b4eaaac16ae012109ece` |
