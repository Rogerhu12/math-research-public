# R2642. Nested physical corrections at the two interior peaks

**Refining the actual position between two fixed endpoints.** On the unchanged R2566 first grid, at interval 8 keep the nested degree-sixteen control from part 0 below, and at interval 13 use part 5. Keep the other 24 degree-eight intervals of R2586 unchanged. This gives one continuous motion in the spatial $C^2$ topology, with one initial embedding. On the combined audit of the used pieces, the former maximum of $.56645$ ppm (R2586, rounded up) falls to **$.125587$ ppm** rounded up. The two reconstructed pieces have maxima $.125587$ and $.025182$ ppm. Both peaks are internal. They are still much larger than the errors at the ends, even with $16$ subintervals in cosine phase.

Use the actual $L(t)$ and the signed endpoint tensor interpolation of R2586. For $d=2,4,8,16$ put $u_j=(1-\cos(j\pi/d))/2$. The endpoints have zero added correction. Retain every even control exactly. For each new odd control evaluate the preceding interpolant as a seed. Use three quadratic corrections and step selection as in R2586, with ridge parameters $\mu,.015\mu,.0005\mu$. Parts 4 and 5 use $\mu=8\cdot10^{-9}$, the others $8\cdot10^{-11}$. Use the R2586 spatial space, knots and training probes. All claims about errors on the selected pieces use the actual initial metric, with seven shifted radial probes, offset .438 and the original angles of the independent audit, at all seventeen cosine clocks and 36 independent fractions $(i+.186)/36$. The seed and all controls are actual position fields in the same space. In the exact continuous definition interpolate the stored positions at the ideal cosine parameters. The audit evaluates this construction numerically.

Here the ridge choice has a visible effect well away from the training times. On 13 it reduces the degree-sixteen peak from $.139826$ to $.025182$ ppm, whereas on 8 the weaker ridge does better. The other four tested intervals already have sub-ppb sampled peaks at degree sixteen. These comparisons do not bound continuum maxima, curvature over a whole slab or reach. The R2618 test applies directly to this choice of time degrees.

The columns are part, zero-based interval, its two clocks, peak at each of the four degrees, degree-sixteen maximum RMS, maximum sampled absolute curvature at that degree, and clock of its peak. Errors use dimensionless units.

```
0 8 0.3333333333333333 0.4166666666666667 0.000007604371209100135 9.789369646316857e-7 1.9774283001526837e-7 1.255865225110894e-7 1.9584269851561263e-8 2.8718818815612415 0.37080092592592595
1 13 0.622 0.6666666666666666 0.000003031023295281755 0.0000011297182464024587 4.632097184497357e-7 1.398257574995427e-7 1.6984149981728017e-8 2.868767874588192 0.6420826296296296
2 4 0.08333333333333333 0.16666666666666666 0.000006896529840438093 6.947268804497033e-7 1.8224560301978149e-9 2.517696709448386e-10 2.3022524955490803e-11 2.9638499338576176 0.08333333333333333
3 9 0.4166666666666667 0.5 0.000004155908568619891 3.4181508256905974e-7 9.235237535381824e-10 3.7180296165701653e-10 3.556118883157117e-11 2.8484467622627525 0.4166666666666667
4 8 0.3333333333333333 0.4166666666666667 0.000007762915817522317 6.535146702968463e-7 1.9668660368544935e-7 1.7030114374230278e-7 2.7081961082478336e-8 2.8718818815612415 0.37080092592592595
5 13 0.622 0.6666666666666666 0.000001960776712078132 6.043434021918184e-8 2.5631095666186146e-8 2.5181250143012466e-8 3.0589119362131482e-9 2.868767874588193 0.6420826296296296
6 5 0.16666666666666666 0.25 0.000006334043724887018 5.998221029610676e-7 1.3107756256506135e-9 1.9705058030705974e-10 2.21524698085472e-11 2.9325760424046834 0.25
7 3 0.01953125 0.08333333333333333 0.0000024413496155283464 2.926622936247304e-7 1.7429058417966185e-9 2.517695864991504e-10 2.3180574695842012e-11 2.9980782297617403 0.08333333333333333
```

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/88f902cc4d265d6ebc310fed13ec688023c3db25/.github/workflows/larger-6b811939-nested-corrections-in-the-long-physical-intervals.yml) · [Public run 48957662686](https://github.com/Rogerhu12/math-research-public/actions/runs/48957662686). Part, position SHA-256, artifact ID and ZIP SHA-256 follow. Each archive includes the full shifted audit.

```
0 e5b48a0c8a28c16cadb82b30ea0e82b514af1756de3b36400b3ce113016dbbe8 16610535021 2fa6da893d9852caa5dd06c00252de877feb49c3e72fe05523195ae5309316e8
1 c9a59c36e3d89988f59e2aa44fb131653cafa1add010d95cbeb6ec4ea75288d6 16610606235 491fcf5674c907fbef15b52d20c2a7a6c503138fa97ddae1b5b6db414fa2b6db
2 42418fb66fae4fbf5b2b2d2a8361a59f5eb0b752ef28c8c6c471b7635b06396f 16610765264 23014c25bc52587e6ed7365d0b73f40c9411cc96e85949eb2b1447394bd7f5b2
3 91501aae34d66d173cfe0df0f4dac398e5ce2f25858a1370f1f48516e64c92b7 16610503669 6e741c0cc6cfb637b22fd5cae2a46d1d004263a81366b246a06fef32a756636e
4 905503eba8b60ad02e6c07462f75811491bb4f727889cd477c8b5155e3cc393c 16611491285 8573dba1718ec53b16a81084f2142483a605a94b236f2b69204d22ead0c8fa8b
5 0e34c42ec8811311aa48dd7e08ecb25f3f502d63addb9b7fed6db935c117b765 16611038536 1bc8116d177229805db4d537f9fb99cde4c19a55be20e497c86e631371867c75
6 1c54c224c61faa3b428ad50ba4a6ca579536dabfc3dfad724e6f1f712f68cd6e 16611866908 5e56b8f60b3844ad702e65cb1f78a11ed43a49590744239ce8d208b0fe6f75b9
7 1ab3f46f4d03d4cb7521a0dc119be76d62081b79ef040d64ddd343d38124ab16 16610894735 9c13b4a22f78bab1c7ef88087594d80497a9d8bb69ba63eab3dbec751333e3d3
```
