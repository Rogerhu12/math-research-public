# R2498. Joint wavelength selection and the physical curvature of reconstructed cells

**A complete curvature screen followed by a finite position test.** On each R2458 annulus use the R2494 zero-shear pair of matrices simultaneously over all $145\times176$ slow training labels. Use the unattenuated RMS slopes after the true vertical compression and its squared taper, before the smooth amplitude limiter. For the sampled leading problem the sine threshold is explicit. For the optimized profile divide both constraints by the greatest of the two maximal eigenvalues, then bisect the sum of the two diagonal allocations. For a prescribed first entry $x$ the second entry must dominate all $b+c^2/(x-a)$ for matrices with diagonal $a,b$ and off-diagonal $c$. The code minimizes the sum of two such upper envelopes under the current first-entry budget and tests the resulting allocation directly by its least eigenvalue.

For physical reconstruction use sine profiles. At target 3 use the sine threshold (at the last time the compressed carrier already exceeds 3, so use 3.0235). Increase it if necessary to the code's fold safeguard, multiply by 1.006, then round the reciprocal **down** to an integer winding. Retain the R2458 limiter and construct both cell potentials with both parities. Include their physical two-jets and the quadratic metric term, comparing to the full uncompressed R2151 initial metric. As there, each of three locations has its own local position with constant offsets through the full phase torus, sampled at $123^2$ points, after $41^2$ training at the final degree six. The probes are respectively the held core peak, the held transition peak with taper above .15, and the fixed interior index. Locations are selected by the raw physical metric before the waves.

The leading sine and optimal triangular scales in the first pair of columns use 3.0235 throughout. The next column is the actual sine scale, including the stricter 3 target where feasible. The remaining columns give peak ppb / largest absolute principal curvature, rounded to four significant figures. W and N denote the wider and narrower annulus.

Time|Band|Sine|Triangle|Used|Core|Transition|Interior
---:|---|---:|---:|---:|---:|---:|---:
0.0078125|W|0.01468|0.005945|0.09091|5633/1.520|9.328e+4/1.269|2179/2.913
0.0078125|N|0.007524|0.003125|0.02632|210.5/1.202|1.538e+5/1.823|336.6/2.859
0.0625|W|0.001802|0.0007691|0.002198|1.080/1.670|0.5798/1.672|0.5599/2.872
0.0625|N|0.001735|0.0007387|0.002088|1.186/1.672|0.9165/1.671|0.6595/2.793
0.1875|W|0.0007142|0.0003283|0.0007657|0.3925/1.210|0.4397/1.200|0.07935/2.725
0.1875|N|0.0007043|0.0003232|0.0007553|0.3864/1.232|10.72/1.273|0.1199/2.674
0.375|W|0.0002794|0.0001595|0.0002895|0.06910/1.236|1.502/1.182|0.006978/2.518
0.375|N|0.0002795|0.0001595|0.0002896|0.01572/2.156|1.915/2.146|0.01470/2.477
0.51953125|W|0.0001527|0.0001139|0.0001643|0.1063/2.639|0.1043/2.633|0.01760/2.371
0.51953125|N|0.0001388|0.0001029|0.0001477|0.008103/1.588|0.002937/1.586|0.007596/2.302
0.8125|W|0.0005968|0.0002869|0.0006357|0.1281/1.681|1.836/2.626|0.02482/1.734
0.8125|N|0.0005838|0.0002812|0.0006196|0.08637/2.402|7.359/3.133|0.1165/1.758
1.0|W|0.04162|0.01812|0.04348|828.9/2.717|1083/2.765|537.1/1.574
1.0|N|0.03786|0.01634|0.03846|3394/2.940|7052/2.907|602.8/1.573

At .51953125 on N, **all three** tested local positions are below .00811 ppb with curvatures below 2.302. At .0625 the much longer period destroys the small errors in R2458. At the ends the loss is more pronounced. Even a leading curvature allocation over the whole grid need not keep the finite curvature of every probe below 3.0235, as seen on the narrow transition at .8125. These data do not give a common position over a positive-width patch. The carrier screen is a sampled one, and the two potentials still vary from one slow probe to another.

[Interior program](https://github.com/Rogerhu12/math-research-public/blob/c7eaeb90ef795d50098df60132b016eac7635ead/.github/workflows/larger-6b811939-finite-cell-reconstruction.yml) and [run 48942646722](https://github.com/Rogerhu12/math-research-public/actions/runs/48942646722) for sections 1 through 5. For sections 0 and 6 the original additional 2.98 test or the 3 test failed on the carrier. Use the [explicit feasibility screen](https://github.com/Rogerhu12/math-research-public/blob/c6fc841d2f7d758d14b42d77b1def01904bfe641/.github/workflows/larger-6b811939-finite-cell-reconstruction.yml) and [run 48945085718](https://github.com/Rogerhu12/math-research-public/actions/runs/48945085718). Reports include factors 1.14 and 1.38 and the $75^2$ comparison. Section, artifact, JSON SHA-256, ZIP SHA-256

~~~text
0 16603948714 d902ec693461f7e0e79e561f9ea62feb5e47620b70c3ca43b381f756f4ad9760 734a83e0eeb29c1d88d10d0d92d5eb3f781671915db703ce3a1d6045bb9765f6
1 16604051821 ea1908407c323e76fc8e7e2ee8b5b96c8c44af4e154635e0157d9e36079c62f7 eca1e9734e3ff4ef94977a29f3938087efb02403b44822426a8043b27239404b
2 16603687911 ce2c44bb70b778446ef6044e399012aacc7ef642c20886a65b9ec6b477c76599 7f3f13f0adcbc75d1ea277478461758a0e5bbb4117863b21c3bee958f93bd354
3 16604290899 6d223763c11828d3f354176b6f1fdd89942387b0ae95d53ebd6a126bd6b711c0 a7058c520d1dc6fb151a677ab8b581cee6dba467d62e004523424298d088db88
4 16603487310 9cd4fbe9fb79f305b73ea747c8c1e8a1a914aed7e3045cf26fa3774483cc14d4 f7e24ad44c117fb9bde7a389e15f5046db7f824b94f5eaaeafdc24d8716fb6d4
5 16604466611 a419e8618a74c0a96a43c648b072b2a1fc6a40b821c787756059353b33187c76 22745b1c73864e0e643ede1c89094f77e347a14b098dfa38c0bc202cde41616f
6 16604499405 642ca413137414ec33e210c0f5e78fd3d89eedcb9b5ab640a3999a67e9701156 e2020dd1b75d22f683bab72a5dc47ccdc4334c24d42a38324d6874bcc5fedf1f
~~~
