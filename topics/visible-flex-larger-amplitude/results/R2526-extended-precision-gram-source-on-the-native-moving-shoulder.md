# R2526. An extended precision forcing term and the limit of the measured physical prefix

Repeat the three R2522 substitutions, but form the small forcing $g_0-g_t$ using extended mantissas. Recontract the original degree-25 time coefficients in this precision. Retain the same binary64 radial correction coefficient inputs and evaluate their jets and the original Hermite pieces in extended precision for this difference. Assemble the metric directly at 256 equispaced angles by long-double real Fourier synthesis and apply the reflection parities. The product degree is at most 114 because each position uses at most frequency 57. Thus this operation uses the whole angular spectrum of the forcing. Return the difference coefficients to binary64 for the evolution. Keep the independent full-position audit of R2522, including the original binary64 evaluation against the original initial metric.

**Peaks in ppb.** Compare the prefix through 1.7 on all three grids. The last two columns give the same test through 1.8 and 1.85 on the finest grid. Grids differ from R2522, so this is not a controlled precision-only comparison.

Time|480 × 6|720 × 12|960 × 18|Fine 1.8|Fine 1.85
---:|---:|---:|---:|---:|---:
7/512|.030799|.000617|.000618|.000618|.000618
.25|.004772|.0000533|.0000172|.0000172|.0000172
.75|.070019|.000480|.0000231|.009550|1.804218
1|.552012|.003219|.0000363|.801655|382.862582

On the finest prefix through 1.7 the largest sampled absolute principal curvature is below 3.010145. The largest values at time one for the position change, its two first derivatives and its three second derivatives respectively are below $1.309\,10^{-7},6.437\,10^{-6},3.528\,10^{-4}$. These are norms in the indicated material coordinates. At time one the 1.8 values on the coarser two grids were 6.93978 and 2.82212 ppb. Finer resolution there still misses the target, and at 1.85 the last level deteriorates. This propagation supplies actual position fields for later matching. It gives no all-time or outer-surface bound.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/c9599849343c64bd206081e69ef123b9dc623903/.github/workflows/larger-6b811939-extended-native-residual-transport.yml) · [Public run 48947237964](https://github.com/Rogerhu12/math-research-public/actions/runs/48947237964). Level-major order then time. Part, position NPZ SHA-256, artifact, ZIP SHA-256.

~~~text
0 befdc261f02312f55709badc909aa91863d9a4caf4318f8e75a3ee156875d9e1 16604744478 bde495d9be3bf9d799118dbb4e1df7352f3b46d9fa2fc147c5ef398c074abe41
1 34fce80fa562aea9681f2f97de4eda97016e3f8cd16e8e9482fc2e28ac54f382 16605387624 d35628e71d913002141f70ca987d2384c98d32b85450e64b8a42032e57f893db
2 adb20a91ebb5f94b90b862150a35758e1e79786cf37250a47152801896929fb6 16604822441 2de8ff88f319048966d177d8364072e4844d19163e55813b07a159b46ab49fbe
3 3bf2f8c1aa410fda0564522e3455691f492e1e109a58307842261dc3b575ee3c 16605192859 798139493dc9f6d49297f712b509fd9f5bb61b339a9046c9861965f0334199fd
4 8b5cb3483dceb28741409fd1862d3fcbf498dc5b48a7694caa72099a7c3a5dc8 16605602260 a81b8a730c8d7945ae70d05cc9c5e0c4ee08cba248c3f73ae9a022f17a2ca2d9
5 1a5d08c02cb87e24982a23f611ac999be767382996ba43d9c62078422668ff35 16605487827 0b85556bb5e09f206a55366bc11062896b84cf2edf11c62d428b17ed71a29cae
6 b6cd3726f5713c25ccd03a15a5bbefd0d99af68a8a8286e626aefe143188e4f2 16604948720 1066f99d7819227d75adc6d6b7f6afaf042051766f6825a1795317724faa7447
7 1f334d0601e6f9a7aa7e6dc89553faf66b96368dbdeef554e3bde20e7cfa346a 16605252871 e6b399f4cf263923233f9612056c9232143fb20d070a392afe3ac090ce27bdc8
8 3547f255a8ac96b722e73835e3b0a2ffc43f6f69d89df630b3d067d67b67dabe 16605288574 29884f4508261392d340a07c7c1663fd65300ac7177b583ed56a0e5448c8def2
9 7465cbff2b06cd70d0e94072262e4f7d8be5a4e06f36352da526990cddbd960a 16605483421 704606e7f37043055c9242be2655ea1aa8039eadc8c374172450cc3ec95477a2
10 f8c6baedede22beec46abc43947192e8438ee1c0d9da2c9768f904fdb66f7cdf 16605222425 9d969cef99a98dc37fbcea2d990c9c5bbfa1dacd77d914f5d6836216f9a29b8f
11 944de326a54b64188d0771498424f6ee46b498a04963360abd210c6f32d26443 16605681923 af6262c23b397eeccb517ba2ceda75d70cce1f2d0aabfc6a6f4da76052364473
~~~
