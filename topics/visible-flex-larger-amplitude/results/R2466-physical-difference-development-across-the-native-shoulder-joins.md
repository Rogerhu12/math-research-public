# R2466. Develop the difference through native shoulder joins on a fixed physical sphere

Evolve the difference $D=Y-P_t$ relative to the actual R2151 position on the *same* fixed initial metric as R2369. Keep that result's periodic waist data and seven phases. For each of the 352 native radial cells use 2, 4 or 8 equal substeps. In the R2369 physical acceleration equation supply the exact-form reference jets separately, apply Fourier differentiation only to the difference variables and subtract the reference acceleration before advancing them. The zero-mean waist primitive likewise integrates the difference of the tangent vectors. The target connection, mixed and angular second form, all normals and the radial acceleration in the equation use the full positions. Use ordinary binary64 and the same fourth order stages.

The independent positions are the analytic-form native representation plus the radial quintic Hermite interpolant of $D$ using its endpoint position, first and second radial derivatives, with angular modes through one third of the grid size. Test both fractions .239 and .761 of each substep with 17 more angular points offset by .419. At time zero use the initial position exactly as the reference, retaining the numerical development as a control.

**Measured relative spectral peaks on the whole prefix to $x=1.6$, in ppb.** The last two columns give the finest-grid absolute principal curvature and the radial step start at which the later numerical development first failed its angular normal check.

Time|216|324|480|Curvature|Stop
---:|---:|---:|---:|---:|---:
0|.00000202|.00000403|.00000913|3.008697|2.25803
7/512|22.4731|1.29651|.00758707|2.985087|2.15544
5/256|33.7548|3.68007|.0763272|2.974751|2.14889
.25|18.1626|.548246|.00457087|2.506719|2.12584
.5|34.4133|2.24349|.0424377|1.894631|2.04553
.75|59.3760|5.87467|.130459|2.442241|1.98409
1|122.083|40.2149|.931225|3.010143|1.93394

The worst finest-grid peak at the first tested breaks past .2, .4, .8 and 1.2 was respectively .0000181, .000843, .08572 and .45992 ppb rounded up. Thus the whole measured prefix to .4 reaches .01 ppb on these seven phases. Near the waist this preserves the initial control to roundoff. Through 1.6 the finest-grid displacement difference from the native movie is below $4.65\,10^{-8}$ on the independent grid. The stops beyond the prefix also occur for the known initial position, so they do not certify an obstruction. A full-sphere extension and continuous motion check are still needed.

[Program and input retrieval](https://github.com/Rogerhu12/math-research-public/blob/03c08b3066303459c66bf186b0941fe5aa55376e/.github/workflows/larger-6b811939-difference-waist-development.yml) · [Public run 48936998295](https://github.com/Rogerhu12/math-research-public/actions/runs/48936998295). Artifact, report SHA-256 and ZIP SHA-256 by increasing resolution

~~~text
16602352789 f2b31e74121bfdabdaec2aca026a9dd9e29062c01a3caa49838e1e9eae0dd1b2 3799cfc27f707b022ba9c4b9751f0689f1f0ea6b547af61ecc9143ca10b55510
16604086992 33ae10e71f7962b877da6b425eacb43044172f50d6751a4ad20f6120250975a8 af7f80726015e2de4193957094c95fbcc7bced966c8d536d2807d7429566d1eb
16604850420 10edf7ecd91123ac82255b8d8caf34b1288c4d691a9e0a38060dfb1aaae56dc6 485cf905bd0388c5720e5f02f708dc1ac4cc98eb37d61c0df73334154badd5e9
~~~
