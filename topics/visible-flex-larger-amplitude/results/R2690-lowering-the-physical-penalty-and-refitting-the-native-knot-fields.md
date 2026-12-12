# R2690. Lowering the physical penalty and refitting the native knot fields

**Reducing the rms of the actual R2606 third grid and then enriching it.** The fixed B input is unchanged throughout. At $31/48$ the two modifications together decrease the larger observed peak from $.30834$ to $.11519$ ppb, with the caveat that the second measurement uses a finer independent grid. At $29/48$ the first change alone reduces the peaks on both held grids by more than a factor of 3.6. At six of eight clocks the first change lowers the measured RMS on shift .723 but **increases** the peak. The particularly large response to lowering the penalty at $31/48$ survives nonlinear correction. The remaining peak there after both changes is over eleven times the final target.

**Penalty and physical steps.** Use the R2606 $(434,284,83)$ positions, five radial probes with shift .5 and the R2590 constrained normal equations. Whiten all three Gram errors with the B metric. Let $J$ denote their derivative, $r$ the error after subtracting the numerically evaluated reference residual, $Q$ the quadratic part, $D$ the diagonal of $J^TJ$ floored entrywise at $10^{-6}$. Use the constrained inverse with penalty $4\cdot10^{-14}D$ and the waist mark retained. Start with the true residual and repeatedly apply this inverse to $J^T$ times the unremoved residual. Twice orthogonalize the image under $J$ against earlier images, transforming the input vectors identically. Stop at 18 directions or the small-direction tests in the program. In column notation the result is $V$ with $W=JV$ having nearly orthonormal columns. Use $C=V^TDV$ and candidate penalties $\mu=4\cdot10^{-14},10^{-15},10^{-17},0$. Form
$$
 y=-V(I+\mu C)^{-1}W^Tr .
$$
To compute a preimage of $Q(y)$ first solve with the original penalty, giving $d$. Correct by adding
$$
 V(I+\mu C)^{-1}\big[W^T(Q(y)-Jd)-\mu V^TDd\big].
$$
Let $z$ be the negative of this preimage. Along $\alpha y+\alpha^2 z$ the actual residual is a quartic. Evaluate the degree-eight squared norm at the listed dyadic steps including zero and approximately real stationary roots in $(0,2)$. Compare the measured nonlinear costs again before accepting. Run up to three cycles. At $31/48$ on the first cycle the zero-penalty linear remainder has norm about .488 times the original while its uncorrected quadratic part is over 41 times the original. The selected $10^{-15}$ trial in that cycle uses step .77459 and gives a measured nonlinear ratio below .651.

**Re-evaluation on the entire physical grids.** Each row gives time, original and final peak on eight radial probes at shift .267, then the same pair at .723 and the original and final Frobenius RMS at .723. These are dimensionless numerical measurements.

Time|Peak 0|Peak 1|Peak 0|Peak 1|RMS 0|RMS 1
---:|---:|---:|---:|---:|---:|---:
0.6458333333333334|3.0831998376859366e-10|2.3169046686345409e-10|3.0833730379805196e-10|2.322358911293108e-10|8.669600994787381e-11|4.658999841357813e-11
0.3333333333333333|5.080486577374191e-11|7.207242161023152e-11|5.1210773431251404e-11|7.204196669308262e-11|2.4488122029060382e-11|1.3561324023539456e-11
0.972|3.414473391972956e-11|7.890473276297527e-11|3.44455863597049e-11|7.797373149544803e-11|1.2152865026347784e-11|8.576829915361737e-12
1|3.5297935842609806e-11|7.193947334274155e-11|3.554523848866657e-11|7.273969527118936e-11|9.916216675636486e-12|6.793004311407158e-12
0.0625|3.605387557604646e-11|7.383263750478167e-11|3.612938071108619e-11|7.347350117246849e-11|1.976723466585865e-11|1.4292038694044853e-11
0.020833333333333332|3.196833110550674e-11|6.5207040756486e-11|3.1542700358914853e-11|6.529732013247696e-11|1.6962700632460186e-11|1.2113113677887412e-11
0.3541666666666667|3.253762197798696e-11|4.8805853669866746e-11|3.31126318328546e-11|4.932753609989889e-11|1.3267364727682054e-11|9.973758215035226e-12
0.6041666666666666|1.7409314564641793e-10|4.752448143992235e-11|1.7409314564641793e-10|4.782036402945059e-11|4.833771567231818e-12|3.730122942639738e-12

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/512f2dc19475c84880a0f15927e6a3e464bbdcf6/.github/workflows/larger-6b811939-resolve-hard-clocks-on-the-continuous-damping-path.yml) · [Public run 48960582870](https://github.com/Rogerhu12/math-research-public/actions/runs/48960582870), parts 0–6. Part 7 failed the time lookup because its archive did not contain $29/48$. The last row uses [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/4c001fa4fc92b0c87854cd729b7957234d3ed924/.github/workflows/larger-6b811939-stationary-physical-step-at-the-correct-twenty-nine-over-forty-eight-input.yml) · [Public run 48966037975](https://github.com/Rogerhu12/math-research-public/actions/runs/48966037975) with the correct source. The lines give part, SHA-256 of coupled-state.npz, artifact ID and zip SHA-256.

```
0 888c4fddefcf36f6df11973d61fb9cbe11e7a0ba6ee8c3472d02dbe7d6e4a63d 16611013379 090f7b768b093d72a9a18ab02e644e316782549291c83147f74987161fba4e1a
1 dd9e35e96dc19e4d0193475de80fcb7c6ae5a4ea0672fbd8751ce2a51b488eaa 16611703491 0cf69ad2353a450bbb2dee497aa397b012fb041b46d859ca073d36cea0656262
2 3692bdc65854ddd597c1af6dca3fe67286fe8d1e43fbe9149a709106f7be941b 16610874769 87f370ca16a581adb84cc4eee3c2a64d75c5cce176e38e3c859a4fb8dd546dee
3 1d297bcdb357c8cf21245bce51b870615ab758975162e3221d19670599a1ef7c 16612257491 fb4600a835618eab3ac70c8f7a10b6380fa61717c615aec967de7169ac2eadb2
4 f83afb3c6e34c16728d70a539c4d48d35085c108d70934702627ac2d80febe3f 16612771668 37deb23a5943d90f4fe48d3871e6c5bb4567de4d5c01fc3c73350591936ba247
5 08ba1e1e6abe81166761d6effd35116dd24959d236aba3c4dfe8e9b9381df16b 16612596288 b74a4793b8df18e2da1f17e4325a2d3a1c44f723d4a724db4df2a037a8355b15
6 7aa953dcd2832c99509dab629f87a000cac41c580123566282126c92609f3caa 16613521152 897e176e4fd8e2a5dccbbeaf400a67e64e27f6302ec7faa7c7d55f9982fa72b1
0 023ab1e4b757360a86f5ae3d088d2da533ea87b5465cfac4448b2053c9151e98 16612844793 af96190f00f2e828032573d8295115ea98e39414d1ca017b6cdd49bcda95e93f
```

**Subsequent spatial enrichment.** At the first three clocks, keep each final position and apply exactly the R2634 native multiplicity-three fit and eight weight levels to it. Use the true B initial metric, seven training probes and nine for each shifted comparison. Here are upper roundings of the larger of the two held measurements in ppb. The RMS rises in all three tests of this second step.

Time|Starting peak|Final peak|Starting RMS|Final RMS
---:|---:|---:|---:|---:
$31/48$|.232135|.115185|.050502|.061694
$1/3$|.072221|.031594|.014695|.017289
$.972$|.078839|.022952|.009267|.010877

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/f69e57c6c3d681fb0bb97a9016071f50b28cd1f2/.github/workflows/larger-6b811939-enriched-knots-after-physical-ridge-removal.yml) · [Public run 48963354169](https://github.com/Rogerhu12/math-research-public/actions/runs/48963354169), parts 0–2 in table order and hashes as above.

```
0 bcb5b5f920ce7f3bd0fbe858009c47d395a48f6608c309475ec8fbdc62e20093 16612433374 39717df966ca079909b3edea4f22f62b3673932a6c63af354da5716458ac5dc0
1 95c8abe815182f952e84b8d2b0f49da673ecce003026d6c5494e02a0774b8e56 16612902400 bf45e088e90ed50af05424e20bc7be699135d6fa126008bc4469fc707ebbfba7
2 d2d7d38a357b0dd8eaa8ac895cdcbe73c8b9a23a97f52f127612ec358a0293f2 16613681965 97453f09955840300afc54b42982e18972acd5877aa3db07cebb5927ee5af2fe
```
