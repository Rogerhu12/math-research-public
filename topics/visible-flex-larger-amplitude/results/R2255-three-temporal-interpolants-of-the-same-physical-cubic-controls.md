# R2255. Three temporal interpolants of the same physical cubic controls

**Independent numerical result.** Keep all three R2251 spatial control lattices ($h=.14,.07,.035$), the R2151 initial sphere, its pullback metric and the entire time interval. Linearly interpolate the actual saved world coefficients in time on 9 uniform nodes, 17 uniform nodes, and all 33 stored nodes. Each movie passes the same continuous physical guard. At 342 time checks, the largest relative spectral errors on the independent $(241+171)\times173$ material grid are

| Moving correction | Independent peak (ppb) | Attaining time |
|---|---:|---:|
| Before temporal correction | 1.640136943 | .0196533203125 |
| 9 coefficients in time per spatial entry | 1.640136943 | .0196533203125 |
| 17 coefficients | 1.640136943 | .0196533203125 |
| 33 coefficients | 1.549295063 | .013671875 |

**Reproduction.** Every entry uses the same R2167 fourth layer and R2195 Fourier rule. Clip the summed three physical cubic fields to the R2251 ambient budget, with a zero initial displacement, then apply the derivative/net bound to the actual summed position. On the two selection grids $(127+97)\times111$ and $(173+131)\times151$ choose the continuous nonnegative gain from trial fractions $1/4,1/2,3/4,1$. Re-evaluate the complete quadratic physical Gram on the independent grid. The guard caps the full-space relative error below $.998$ ppm throughout. The 33-node grid differs from the two uniform grids by retaining additional positive times near the early peak. The audit includes all baseline times and additional near-peak spacings $1/1024$ and $1/8192$. A reduction at the third temporal resolution is established on the measured nodes; further temporal convergence remains open.

[Immutable calculation](https://github.com/Rogerhu12/math-research-public/blob/5beb512b0e5bdb222b379822fe696883a1f1ed9d/.github/workflows/larger-6b811939-time-interpolated-projected-planes.yml) · [Run 48912186652](https://github.com/Rogerhu12/math-research-public/actions/runs/48912186652). SHA-256 of the twelve uncompressed time-audit JSONs:

```
72534d6518903dea7720b1e9349c83c24a9d5672dd7fec41aaca9d714c67b590
d8b77b9716bde49125d74f694023de5e7f89e41dccb05eea613beab6bf40fc15
7649ad06c2d4714ba621961c57750539267ce9be7b0836c9b89f6b956fb67e6e
43a3d8000498c79711085b66fd1d822b19e9a1f85d84183a011fc1051a68c71c
e6b16d8f888f28cdb9d56b184bc8175b814c375bf68b8eb9cb8b4c667943fe37
f1eeba11a8d21878477fa128bec965ccf2e22de374ccff82d84a263738cfc144
6a897118b1c04039aea9ca51ac19951838ed6341d09b9847f30a839e57a2a82f
bb4ca7732c99159cd2c0c567615e5b32e930db8cddec75a0f5c2ef81f67639a5
7cdf3c692616e03a108c255a0337cd239e1e9aeb86cc57c92584c5f625a53f97
f834b3085cf061adf9c85394efe430903681d21c4a5a047d76340cea36aeb935
79cd87f17344fa6c81d8d7eb373e246b08ce798e70457e8f65e6ff34ebba4ca4
016dfc0b9936db92d4d4eea074de84796326d40f15244c72bc86e17e948166f5
```
