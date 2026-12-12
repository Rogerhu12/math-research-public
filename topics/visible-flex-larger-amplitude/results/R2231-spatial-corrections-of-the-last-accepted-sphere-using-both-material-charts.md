# R2215/R2231. Spatial corrections of the last accepted sphere using both material charts

All movies use the same R2167 initial sphere, material metric and physical interval $[0,1]$. They have complete relative Gram error $<.998$ ppm, reach $>.330796$, $\delta_{\rm mat}>.6633335$ and $\delta_E>.0650335$. The table gives maxima on 28 actual times and one common independent material grid $(241,171,173,.683)$. All maxima occur at $5/256$.

| Physical correction | R2215, ppb | R2231, ppb |
|---|---:|---:|
| Same-run Fourier input | 1.635641229 | 1.635578407 |
| Cubic spacing .22 | 1.480228214 | 1.479989472 |
| Add .11 | 1.448044063 | 1.412003888 |
| Add .055 | 1.474453744 | 1.375630096 |
| Add .033 | 1.503232724 | 1.438763365 |
| Continuous mixture | 1.447699564 | 1.437292077 |

The third R2231 spacing improves 23 phases over the second, regresses at three and ties at two. Its fourth improves five, regresses at twenty and ties at three. Both mixtures improve 27 phases over their own input and tie at zero. The two fixed runners have slightly different floating-point baselines. The true-time readbacks remain above the $.01$ ppb objective.

**Position fits.** Use the even/odd compact cardinal cubic world fields of R2199. At both design grids $(117,87,103,.341),(143,107,127,.197)$ resolve the full tangent Gram in twelve directions $j\pi/12$, $0\le j<12$. Iterate weights with powers $2,5,11,23,47$ and solve each regularized normal system by 48 diagonally preconditioned steps. A continuous weighted combination of tested amplitudes uses true signed quadratic Gram bounds on both grids. R2215 guards the accumulated correction from its Fourier input by R2211. In R2231 each new cubic is fitted to the last accepted position and only the new cubic can be damped. This preserves previously accepted physical displacements.

**Two-chart guard.** On the offset $(319,233,271,.233)$ net use the R2211 second-order tangent bound separately on the shoulder and regularized disk with their own covering lengths. R2171 bounds the base distortions by $380+489s$ and $26.33$ ppb, respectively, for the actual sum $s$ of the three nonzero vertex weights. Reserve $.72,.86,.95,1$ of the interval from the initial Fourier bound to the chart's allowance for $.9979$ ppm. In each chart let $b$ bound the last accepted distortion, $g$ bound the proposed distortion, $k>b$ be that chart's current allowance, and $d$ bound the differential of the proposed increment. In dimensionless units take the minimum across both charts of $(k-b)/\max(k-b,g+d^2-b)$. For this amplitude $a$, the Gram at the accepted point on the segment differs from the interpolated Grams by a negative semidefinite matrix of norm at most $a(1-a)d^2$. Hence the new absolute bound is at most $(1-a)b+ag+a(1-a)d^2\le k$. Carry forward the smaller of this bound and a fresh chart estimate. All operations are continuous in physical time, and at time zero all corrections vanish. R2211's finite soft minimum of the five accepted positions has the same stated geometric and metric bounds.

**Scope of octant symmetry.** On this R2167 base $P_t$, the three coordinate reflections act by material isometries of $g_*$ and commute with $P_t$. Consider arbitrary ambient displacements $U_t$ continuous in the spatial $C^2$ topology for the full interval, $U_0=0$, with the uniform R2211 position, Lipschitz and Hessian budgets ($10^{-6},\,d=900\cdot10^{-9},\,2\cdot10^{-5}$). Average the eight fields $R^{-1}U_t(Rx)$ over the reflection group. The averaged field obeys the same budgets, hence the same normal-tube and displacement estimates. If the original corrected movie has maximum relative error $\varepsilon$, the average of the eight conjugate Gram forms is also between $(1\pm\varepsilon)g_*$. Its difference from the Gram of the averaged positions on each $g_*$-unit $v$ is the variance of the eight conjugate displacement differentials applied to $DP_t v$. This lies in $[0,d^2(1+\varepsilon_b)]$, where $\varepsilon_b\le869\cdot10^{-9}$ is the complete base bound. Thus the optimal full space-time error in the unrestricted class and in its reflection-equivariant subclass differs by at most $.000811$ ppb. This concerns the full bounded class, with no density assertion for a particular finite spline bank.

[Fixed R2215 program and parameters](https://github.com/Rogerhu12/math-research-public/blob/c70448686ab6172f1f5917b185a1b3647a2c4884/.github/workflows/larger-6b811939-directional-gram-reweighted-cubic.yml) · [R2215 run](https://github.com/Rogerhu12/math-research-public/actions/runs/48899771622) · [Fixed R2231 program and parameters](https://github.com/Rogerhu12/math-research-public/blob/5809f5dbd1fb091eca54a5dadb9ccbab26bfec36/.github/workflows/larger-6b811939-accepted-shapes-two-chart-correction.yml) · [R2231 run](https://github.com/Rogerhu12/math-research-public/actions/runs/48901209833). Both contain all 28 times. SHA-256 of the uncompressed result JSONs in partition order, R2215 then R2231:

```
9aafacf5a1439ce3d2f99730f8c8e8f68270aca199b2eb6cc683aafd6ebcd077
c4ba735497da0ad3fabe3f3fbb0a3f9ad523413347b974108a17a489131a4d36
beaa94bc473215bc5b5219b013a692eb8fc29f2ee835f35c8509e86443fd22d4
fd6ca25f1574f26b4ffb6ed08059baef53c722694e599769334a3d4a61933cc1
20703b6cf4893d51822985418e05b0200c8159db423558101344feec86891a02
44e7c5b4d939b385f4269cfea2d9620dc51c7b39bc0a5b0bee200718e3a2b466
fb396d92303dbca815265f293825aa473659f833c6966552faa03472ff8dd3c7
47f3ebea39ca02d1c66189fcf46129a883569285c5d310751fe178372e70accb
ea9004d4bb150b2fe0521f334c4721352e22a0ace6b410bfe6990b58c306f081
bce555e2377915741d87e2082513763db597110fc413cb1c7dbc52bc6d0ee1e9
1013419c8d225c21ddeb73d1a32ce8d59a5e3f88253028fd0fa9981543ec2717
44e5d702d4f85d5b1eb539dddcb5ce6b6e6f5aa25fa93fb3d329f38d318f5a1d

a03e82a7b62cd4fe3a6141900c300c34f4e8ec453800144063a3c097958c1c03
7623532bf3823ee9c48314abfa9070cd5bf82f80717f1e6e3a9944de3b904791
71c3ac5b1bf3fa0d0cd2c1132fea7a476449c15631a4bfa04bcc641711899b5d
35bbb8a3a330189a7fc535e4a9a0f85a15d19bc03f5c677a7ad499da31f0c784
e88fa5cb053af15d3bd2844d35e9adc2a91d88012c23f945ee9bc46fe60bec0d
5fc080b8f4cf39408372137c16bf9cab8394471fe6c5a75810edd6a4f91dab23
a75a693970ea79c652e09a0fa58539d9c3a190909637238eb0b6b32bee5e7f53
f8b5f29ad1278c99cfcd622f540a9ffdb6e03ecf4e04690e3311a4506e28d6f7
fd4d266e6c8f5dfe3f79d4f6164840d42063bc6a52a6284ae5c1f533613b27fc
28a2e0a845acd3a91bbd685bcba738c394f30eac3b2b8da51ba24867d38db595
bb6735660798d5e951270046a88ff62fca81f5ad05cb30d21678f5ab0cf678b5
7973c01da16af76efaf382f42fe070109fd84829eafbd21676961619f1086a83
```
