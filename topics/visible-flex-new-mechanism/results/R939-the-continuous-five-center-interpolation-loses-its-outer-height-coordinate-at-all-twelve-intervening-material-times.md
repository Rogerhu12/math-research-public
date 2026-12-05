# A continuous interpolation of the five corrected wide surfaces loses its outer height coordinate at all twelve intervening times

**已计算。** Run 47504142123, job 145624520486, commit 7d381fd53f641ae83bff5d7a945911f782d9deee, rebuilt the real moving spindle support, its height and its two radial derivatives as functions of time. Its six fixed rows solve the same two hard-end conditions. The intermediate free control rows, both material maps and the independent zero-moment accelerations use the quintic time weights on each quarter interval. Amplitude $0.48$ is the previously returned branch of run 47502990936. The initial material field was recovered to $3.34\,10^{-11}$ on the reported six-jet comparison. The material maps' row-sum margin was $0.61165$. Both initial reference quadrature areas, 5.55167 and 5.57187, use the same surface.

The table gives actual extrema on the center grid at every newly tested time. Here $q=h_z/\sqrt{1+h_z^2}$, $Z_X=z-r_0q$ with $r_0=0.2997$, and $Z_{X+rN}=z-(r_0+r)q$ with $r=0.288$.

| $16t$ | min $h+h_{\phi\phi}$ | min $\partial_z Z_X$ | min $\partial_z Z_{X+rN}$ | max sampled $|\kappa_X|$ |
|---:|---:|---:|---:|---:|
| 1 | 0.002380 | -3.0963 | -7.0327 | 2567.81 |
| 2 | 0.002822 | -19.3573 | -38.9199 | 1205.36 |
| 3 | 0.002377 | -28.6811 | -57.2035 | 1148.97 |
| 5 | 0.003196 | -16.3329 | -32.9892 | 979.24 |
| 6 | 0.003143 | -6.4602 | -13.6293 | 1998.10 |
| 7 | 0.002568 | -56.1451 | -111.0593 | 679.87 |
| 9 | 0.002963 | -32.8322 | -65.3437 | 800.42 |
| 10 | 0.003216 | -10.5159 | -21.5821 | 494.05 |
| 11 | 0.003038 | -12.8862 | -26.2303 | 16055.26 |
| 13 | 0.004694 | -9.7674 | -20.1144 | 1735.76 |
| 14 | 0.005007 | -6.2656 | -13.2477 | 1964.36 |
| 15 | 0.002693 | -0.9156 | -2.7563 | 5461.26 |

All twelve high sections have positive sampled horizontal curvature radius. Their outer height rates change sign, with maxima of the positive center turn $q_z$ ranging from 6.3916 to 190.675. The largest sampled absolute principal curvature occurs at $t=11/16$, $z=0.853043$, $\phi=0.921081$. The four requested intermediate material reads stopped at the height and bearing chart check. No complete relative metric or whole-surface rolling-ball value was obtained at those times. The five previously sampled node surfaces remain separate finite results.

The official computation took 8.529873515 seconds. Its 26,451,415-byte archive 15925564237 has SHA-256 `98e167591c82dd10a9b6dac05f67d10fc570a3587623bd1395074d2a3778236f`. It includes all twelve actual center fields, their outer positions, normals and curvatures, and the independent initial material field. The official summary has SHA-256 `c1316b20f4f7942aa87cf29e9dceb3cbc19cdcc6550f83b7f408b221a0746a91`.

[Official run and artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47504142123)
