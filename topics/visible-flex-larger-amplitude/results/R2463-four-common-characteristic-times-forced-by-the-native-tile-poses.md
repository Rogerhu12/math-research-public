# R2463. Four common characteristic times are forced by the native Tile 3 positions

Two distinct shoulder labels of the archived R2246 section 3 impose four separated characteristic times on **every** spatially $C^2$-continuous immersed interpolation of its original positions. This applies to the actual knot modulation .71 and the same fixed new initial surface. Only the second forms at the supplied poses are needed.

At $x=1.3933333333333333,\ q=.42074568714530575$, take the tangent direction $(.9949645973486487,.10022699248626198)$. At $x=1.7109523809523808,\ q=1.4105166941154068$, take $(-.9924162165169542,.12292295633515296)$. Inputs are the round-tripping binary64 values. With the radial-by-angular unit normal the 320-bit enclosures have the following signs and safe magnitudes.

| Label | Pose times in order | Signs of $II(v,v)$ | Minimum certified absolute value |
|---|---|---|---:|
| First | $0,.644,.6545084971874737,.7499999999999999,1$ | $-,+,-,+,-$ | $>.0000190943$ |
| Second | $0,.5522642316338267,.644,.6545084971874737,1$ | $-,+,-,+,-$ | $>.0000127012$ |

The intermediate value theorem on each of the four disjoint open time intervals proves the claim. The rows hold on neighborhoods of their respective material point and direction because the five signs have strict margins. Existing raw finite poses alone do not certify a thickness-controlled interpolation or space brackets for the four unknown zero times.

**Reconstruction.** The initial surface is the R2151 base at zero plus the archived `ini,z0` field. Each noninitial pose is the base at its actual clock plus the archived `cfg,Z[i]` field. Check `part==3`, `paid==8` and the recorded `peak==.71` from the original coupled packet, SHA-256 `8f0eab75b8df97c87651d8598174ea452b25ffbe88698ddf347588cfa2e829ff`. The radial knot centers are $R(s-{\rm peak}\sin(2\pi s)/(2\pi))$. Use their serialized binary64 values for the exact local Cox–de Boor recurrences, with exact dyadic controls. Add all five first and second Cartesian jet slots before forming the unit normal and the signed second form. The candidate search screened $22\times31$ material points per band at the initial and 21 positive poses. The certification recomputed each displayed sample with Arb.

For parameter auditing the same controls were also interpreted using the alternative .38 basis. The full scans returned the following counts with at least four sampled sign changes. Zeros here are only observations of the specified finite scan.

| Shoulder interval | Native .71 | Alternative .38 |
|---|---:|---:|
| [.055,.33] | 0 | 2 |
| [.33,.92] | 0 | 0 |
| [.92,1.63] | 2 | 6 |
| [1.63,2.48] | 1 | 1 |

The [pinned complete workflow](https://github.com/Rogerhu12/math-research-public/blob/ac71e057664228b060f9971e1183fe40a405e43a/.github/workflows/larger-6b811939-true-tile3-native-knots-and-repeated-common-characteristic-poses.yml) and [eight successful public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48941897872) include the dyadic weights, full sample enclosures and exact input recovery. Each entry below gives the SHA-256 of `tile-pencil-i.json`, ordered by band and native/alternative basis.

0. `d659826f368244ba32c41c765000a6168fdac3bfc75355303137fbaf06d9f4fd`
1. `c68638e2bf76c3372230c22b538634a7bec48e74df069697ca8bf6453f6f7964`
2. `2c518c102bc97c71dbd2840a6e7374a49ec4df42ab7f65e79740d3bc6b2e82c3`
3. `4226806601fa89c557d8f40cd55b865433fc162b02223be37af9b764091fa789`
4. `9025ee735d94c5faa6715b4b40ddac0f1d0a0e2b138daaba3727ab290cf55c9b`
5. `ed7eb48b055be2d53d51678baf0132fbbb3b461f990229cef0e516cbcb39450f`
6. `3d0ca9e20ae8d3d33f79bdc6b3dd9cf15cb315248034f160cddb226e2e382dc1`
7. `7bf8d8006c0e79c927b870240abcbe19e011da633b81c04b0e74f90d4c6c2597`
