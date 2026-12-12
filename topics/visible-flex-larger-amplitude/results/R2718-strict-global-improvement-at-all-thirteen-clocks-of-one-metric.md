# R2718. Strict whole-sphere improvement at every one of the thirteen B clocks

**Same initial metric, same four spatial rules as R2678.** At *every* one of the thirteen physical clocks of R2634 we have $E_3(t)>E_4(t)$, for the true global relative spectral error in ppb. At exactly ten of them $E_4(t)<.01$. At the three others $E_4(t)>.01$. In particular the maximum over these thirteen complete material spheres falls from above $.07949468$ to a value strictly between $.02295347$ and $.025$. This comparison fixes the supplied position arrays. New optimizations at individual clocks must be assessed on their own positions. The result places no upper bound between clocks.

**Closing the four remaining comparisons.** Use R2678 for its nine clocks. The following bounds are strict, with the same clock convention as there. The two lower columns each concern a specific material point. Different material points are permitted for lower bounds on maxima.

Time|Lower on $E_3$|Lower on $E_4$|Upper on $E_4$
---:|---:|---:|---:
.951|.03406754|.00513417|1/100
.916|.03301977|.01142834|1/80
.972|.03459450|.02295347|1/40
1|.03573983|.01895715|1/48

The third level is the $(434,284,83)$ addition to the three earlier B layers. The fourth adds the $(1229,768,92)$ physical field of R2634 without changing the reference. At level four apply R2594 and R2658 to the two signs of the exact Gram difference, multiplying the difference by the denominator in the last column times $10^9$. Positive lower margins and empty unresolved lists certify the four upper bounds on all cells through the polar limits. The lower bounds are the generalized eigenvalue test of R2678, with 640-bit balls and absolute error below $10^{-15}$ ppb relative to the indicated binary64 result.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/0c6d2fc5448b5a76e7738fd149587b5e0c1393da/.github/workflows/larger-6b811939-signed-material-witnesses-on-the-nine-later-fine-clock-positions.yml) · [Public run 48964581220](https://github.com/Rogerhu12/math-research-public/actions/runs/48964581220) parts 5 through 8 for the third position, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/769036bee3946845b0c1b492ff69998388b1cf11/.github/workflows/larger-6b811939-exact-material-tests-of-the-remaining-five-triple-knot-positions.yml) · [Public run 48965982484](https://github.com/Rogerhu12/math-research-public/actions/runs/48965982484) parts 2 through 9 for the fourth. Use the R2678 inputs and their pinned hashes. Witness rows give time, point index, zero-based spatial level, chart, radius label, angle, ppb. At level index 3 **add** $2^{-40}$ to the radius label. At index 2 use it as given. Then multiply by the full chart radius on chart 1 only.

```
[0.951, 2, 2, 1, 0.7576880033596942, 0.0008475851147514984, 0.03406754798543172]
[0.916, 2, 2, 1, 0.7576880033596942, 0.0008475851147514984, 0.03301977116788763]
[0.972, 2, 2, 1, 0.7490137324561651, 0, 0.034594508978589476]
[1, 2, 2, 1, 0.7490137324561651, 0, 0.03573983930764562]
[0.951, 0, 3, 1, 0.7613132263381326, 1.5554508549869772, 0.005134177820318178]
[0.916, 0, 3, 0, 1.613273337212347, 1.405454388767836, 0.011428345660418313]
[0.972, 1, 3, 0, 1.4723026278434723, 1.5493926643791263, 0.02295347916205879]
[1, 1, 3, 0, 1.4437404148564628, 1.5493926643791263, 0.018957157099703487]
```

SHA-256 of the four third-level coupled-report.json files and the four fourth-level witnesses.json files in table order. Upper-test records follow with part, chart, interval count, least margin, unresolved count and indices, SHA-256 of coupled-report.json.

```
e4256a3fedde8ef4a7690307a0c015fea27e5e4fdf12ad8451aed32bdf5b5511
f21d3f9a072f1953a670d231e9af72367937ce7bd986ceb1ef8c8bfe2356004d
ea1aa67d86c2313d3125a3e1116d70953083da4f2573f72121634b876be42413
b87561837fb2b0ce4ba34edee33b8115fb639fafe8be0fd9047bbede7ca27f5f
cabe6e612743d068f2d5cb83db3cfae61fe63a4e0c26b0af36a26c7f48083138
cc9cf3d380f603ab3855c125b8c51de4323e5063f20b705fe8c6ef09951f2a86
55c542a3e19406bb8b51997cabf3df20e72f0004c20e464b250915cc16b9c3da
9b6aef6d467874948cf6e40223e5db1da71ab92f63c01b4e15405a1864250a39
2 0 1234 0.0001599169023710967 0 [] 4ca6afdca8b951da8bf358bc14fe19fc020d0fb57f4850780f76f5b6e136f3de
3 1 802 0.003239333060205871 0 [] a4a06cc76f9b6e2b5a244003491296eebe8424721b6b8bc9f5bb3e0e93d1cdfc
4 0 1234 2.9608245082921868e-05 0 [] c744eb93e89b8aa0b9b8475684bfa8fd294d1a811569b306a3986f936c7ed753
5 1 802 0.006546515413342799 0 [] e0a91525dc3d7637aad398ce435bd1e6a1a92e3a219f1de4bf8b8f15f1402be5
6 0 1234 1.6839782766399756e-05 0 [] 211a5a422221db37ef26a563b1249269957bb6b36a29e3a604ca84fc053b13f1
7 1 802 0.006718408830556569 0 [] ee7ef05c125e636acd3726b640d50a91aba015b2ae77998f8667d5ebf68d6103
8 0 1234 1.0577710022942514e-05 0 [] 73b2159eaa3cb1582917598beca676296af693716ba61b4e4f3be6e69ce7a663
9 1 802 0.03428321146684991 0 [] 6d19da4fbc82a48f230136540c60d0348b8c13093c92bd5c5458c639156e3228
```
