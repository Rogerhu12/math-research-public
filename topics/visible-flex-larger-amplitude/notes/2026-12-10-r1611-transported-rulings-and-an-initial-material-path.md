# Opposite-strip motion and a true initial shortcut on the frozen broad torus

The physical coefficients and material normalization are those of [R1607](../results/R1607-two-macroscopic-quarter-screw-torus-families.md). [R1611](../results/R1611-an-initial-material-shortcut-for-the-opposite-ruled-strip.md) gives the continuous estimates. All dimensions below are in that same unscaled physical space.

## Necessary conditions and the competing path

The enclosed source packages restore ordinary Python modules by writing the UTF-8 values of their `files` objects under the corresponding filenames. Their older frame and turning-law parents are in scripts/r1607. The original runs used Python 3.12, NumPy 2.2.6, SciPy 1.15.3, Numba 0.61.2 and python-flint 0.8.0.

1. [Forced opposite ruling and path search](../scripts/r1611/forced-rear-ruling-and-material-paths.json), run 48581951841. Inputs 0 and 1 use $(Q,M)=(160,192),(320,320)$ and 33 or 49 equally spaced times. The true front, the back-strip derivative in the transported local frame, and the old four-point marker were held fixed. At a single meridian the strongest terminal front/back chord has spare length about .02787. On the full initial material the finer path search instead detected a terminal chord 2.860905 against a path of length 2.768419 between two back centers. Its seven change-of-direction nodes give the polygon in R1611. The graph lengths come from numerical integration of short Hermite segments on the initial map.
2. [Interval chord and material path](../scripts/r1611/directed-chord-and-physical-domain.json), runs 48583004203 and 48583590735. The first run's input 0 returned the continuous chord lower bound 2.8463539860722647. Its input 1 stopped at a domain guard when an interval ball covering the first closed radial cell extended past zero. The next run evaluates only that path, with the same physical vertices, angular cells, quadrature and root error budget. The explicit intersection uses the true affine path range from the material endpoints. Its six full segment enclosures give upper length 2.7749514640942866. The earlier version is recovered exactly by the paired substitutions in the script below.
3. [Three-entry tolerance on the actual strip](../scripts/r1611/one-ppm-strip-stability.json), run 48585673302. Initial root-wall margins exceed $.0000162,.0000299$. Across 2880 closed angle cells the longitudinal velocity exceeds 1.4027144 in the relevant interval and the absolute transverse, binormal and total speeds are below $.0444442,1.038434,2.786135$. Within the cells that can meet $|\tau|\le.2$ the derivative of the torsion exceeds 5.43449. The more conservative bounds in the proof give an integrated perturbation below .016112228.
4. [Independently turning rear rulings](../scripts/r1611/independent-rear-rulings-and-free-meridians.json), run 48584448498, inputs 0 and 1. Both physical families change the rear binormal, retain exactly the prescribed rear-strip first form, and allow a separate axial rotation. The second also changes four rear Frenet-curvature constants smoothly with time. Each evaluated 130 physical proposals before fitting free meridians to the two strips and the original material marker. With 17 independent time samples on 160 by 192 nodes, the maximum observed shortening gaps were .170991 and .087422. The maximum spatial closing discrepancies were .210442 and .097759. The maximum three-entry errors were 5.83118 and 1.44082. Both initial three-entry comparisons were zero, with independent initial quadrature discrepancies of order $4\times10^{-6}$ in the position checks. Because closure and marker matching failed, the observed terminal marker differences .55160 and .53219 do not carry over the R1607 bound for the original broad input.

5. [Completely free rear wall](../scripts/r1611/free-rear-wall-whole-gram.json), run 48587452256. These two new finite position families retain the true front and release both the rear ruling and the antipodal tangent constraint of the original broad meridian. The complete position is periodic, with 115 or 203 spatial coefficients per temporal basis. The two optimizations used three or four temporal basis functions and 12 or 16 Gauss–Newton steps. Independent checks at 17 times on 100 by 128 material points gave maximum Gram operator errors .315320 and .263631, absolute principal curvature maxima 15.2094 and 13.0353, and minimum sampled ordered normal-chord radii .069975 and .082937. Their sampled true four-orbit marker differences were .607630 and .608400 on initial diameter 2.957164. These are new numerical fields and a continuous whole-metric solution remains open.

## Exact earlier path source

The current directed path module and its parent list determine both versions without a second full copy. On the raw UTF-8 JSON text, replace the source block corresponding to

```python
            assert 160<=j<=227 and 160<=k<=227
            # The exact affine radius has two nonnegative endpoints. An Arb ball
            # surrounding a closed cell can extend past zero by a radius ulp.
            s=S.clip(s,Z,arb(67)/160)
            assert s is not None
```

by

```python
            if s.lower()<0:
                assert s.lower()>arb(-1)/10**12
```

and change the full `scope` value to `Directed terminal displacement forced by parallel opposite rulings on the frozen R1607 broad metric, and the length of one explicit competing initial material curve.` Serialize with compact separators and the same key insertion order. The recovered earlier input has 5267 UTF-8 bytes and Git blob `ba1c9a1078a43bb3fab37dc4de7399dc18423040`. The directed chord word used that earlier file.

## Uncommitted output identities

Each row gives the run, the SHA-256 of the full original numerical record, and its original Actions files as artifact ID, ZIP bytes and SHA-256. No later scientific execution supplies an earlier row.

- Run 48581951841, complete numerical record `874a53c632aa8d5b5aeaefc8be39f16d75822eca8db91ff507889fbc07867278`.
  - 16422491676, 165929 bytes, `2a60a9e6c56adceca37310c4776e454d973052c0b85ed45301a8782075e4045f`
  - 16421587762, 306359 bytes, `5f94bc744756fd2ccedfd9f201cde916008ad0dbbbe05aa0b7c369ef3ce7fdd6`
- Run 48583004203, complete numerical record `aec2b77a5caa62fcdbf980ed2402545aa7a281c8ceb278b15d331c4e2f897e04`.
  - 16423526599, 423 bytes, `992cdf228347bbf92e46e9587e89ef76afe86c5187db29d306be3c25c946d06c`
  - 16423147752, 160 bytes, `ff418859423631c4e72c1496754111b575fe2322f115ba3a87ecb2261222285e`
- Run 48583590735, complete numerical record `2997a42ae64449d482c3f80fa5f09b42e462fa84881b7fa6525bd4ce099546a3`.
  - 16423567127, 474 bytes, `d4c1a2e358a7d5312ab018062dd0afcedc7de8fea24af4105700aec33c739b9c`
- Run 48585673302, complete numerical record `6dcf84430f964d0c29adc35d9a6ff3b319981e0d32bb860217e21618af672148`.
  - 16424720269, 433 bytes, `b1f37261141bff8a1ef62b22fcf251f6df107a643e87d22fc685184aa122d5a6`
- Run 48584448498, complete numerical record `4c295b28e943a11c8bf0607d9355c3a0d45088e13876dedc0ee079af322f03c1`.
  - 16423842679, 9584780 bytes, `a0c798d980adf50eea9dc44a504f28a6f0bce63b8392cafaace50bbb8e9950f8`
  - 16423089861, 9588141 bytes, `719c5a9cdb02ecfdc88a8b17b43b9b5967e2427227daa292e7147b514b31bd20`
- Run 48587452256, complete numerical record `16d3b39ff1b7fb3a5eee194c5c7ebf04e875dd2909e40a1b8118991d06d1014a`.
  - 16426555700, 430242 bytes, `5a93e3d23d547ec536bd5990fbe5fa23a5078925b9b90e25de96a73ad27a6ca9`
  - 16425181976, 426216 bytes, `fcbb066b6cc1a6ede363e05e0a75a0224f2266f7e04d4d993f3d21af683b9f02`
