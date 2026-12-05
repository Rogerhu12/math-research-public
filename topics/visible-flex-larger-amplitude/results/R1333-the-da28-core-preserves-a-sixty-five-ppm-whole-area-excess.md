# R1333. The da28 core exceeds the common target area by more than 65.62 ppm

The independently rebuilt 308-piece Cartesian `BODY` of R1328/R1330, SHA-256 `d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1`, gives \(A_X/2>8.612849928819\). The unchanged R1324 target has \(A_*/2<8.612284761757\). Every material chart thus has relative operator Gram error greater than \(65.62\cdot10^{-6}\). This includes the pure 68c material registration of the same world. A physical successor needs its own area comparison.

Use the [R1332 proof and its two source files](R1332-the-total-area-of-the-0280-core-excludes-one-ppm-for-every-material-map.md) with `BODY` rebuilt from the R1328 archived solver states and packet command. For this body the earlier physical splice starts at material \(v=.995\). Use cut parameter 992: \(t<.992\) gives \(v<1-.671(.008)<.995\). The positive and negative polar disks are then bounded by the projected da28 curves there. The semicollar and both possible polar-roll signs share the same interior. For each integer \(a=0,\ldots,255\) replay

```sh
./projected-area BODY "$a" "$((a+1))" 1 .0015 992
```

Each displayed integer is a lower bound in units \(10^{-14}\) for the next consecutive block of 16 angles, already multiplied by four for quadrant symmetry. They were obtained by reading the round-trip binary64 `surface_lower` and `cap_lower` entries as exact rationals, adding each angle once, then rounding downward. All 256 returned. The same fixed-area rational upper bound from R1332 applies.

```text
55122390208822 54855619805007 54599955897525 54352345022558
54223791854037 54168852147966 54318645029535 54225771036330
53768115225337 53553695349611 53417214991173 52993572456091
52885452165112 52703898160073 52635743970741 53459929562014
```
