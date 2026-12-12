# R2426. Adaptive shared shape controls on twenty six to thirty physical sections

Start each row at R2246 Tile 3 plus R2354 section 1. Use the two entire cubic predictors. In the third layer solve simultaneously for an initial shape adjustment and all moving positions. Each row keeps one reference over its full time list, the actual induced metric at the resulting initial position.

**Select the shared columns from the physical errors.** At updates 0,3,6 let $J_i$ be the moving Gram derivative with the scalar waist constraint and $S_i$ its damped least-squares inverse. For the current residual $R_i$ pull $(I-J_i S_i)^jR_i$ back by the initial derivative adjoint for $j=1,3$. Project to the initial normal tile space. Include smoothed versions in radial and angular control indices and add low angular rows at twelve radial centers and seam controls. Retain up to 35 earlier columns. Use pivoted QR with relative column normalization, diagonal cutoff $2\cdot10^{-7}$ and at most 186 columns. The three actual dimensions are tabulated. Eliminate the moving fields with the eight-block normal equations and perform up to six quadratic re-projections in each trial. Each reported section accepted eight updates. Re-evaluate on seven probes per cell at shift .173 and $4L+9$ interior angles and the axes, versus four at .5 and $3L+5$ interior angles for training.

|Section|Initial grid|Moving grid|Grading|Shared dimensions|Positive times|Peak|Time of peak|At .703125|At 1|Max RMS|Max absolute curvature|
|---:|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
|0|33,23,17|132,92,54|.647|163,166,170|26|.604417|.14644661|.375448|.592357|.144856|3.019707|
|2|29,19,21|145,95,59|.772|169,172,174|27|.266915|1|.183147|.266915|.023150|3.019725|
|3|31,23,18|155,115,60|.60|180,182,185|30|.370819|.43473690|.207467|.247776|.021772|3.017690|

Relative errors in ppb. At section 2 the last nine peaks are at the same disk radial index. At time 1 the normalized radius is .9937791385033883 and angle $\pi/2$. Section 3 has a smaller maximum RMS but its worst contact is much nearer the waist at shoulder coordinate .050493672. The three initial changes from R2151 measure 80.852, 78.318 and 78.716 microunits. These varying designs and discrete checks do not establish all-time convergence.

Use the [program and inputs](https://github.com/Rogerhu12/math-research-public/blob/ee1c919d78fcd853b316e0a4645d128f58fb9a76/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) and [run 48929410407](https://github.com/Rogerhu12/math-research-public/actions/runs/48929410407). Add the six times $.015225383132953851,.31640625,.703125,.622,.776,.51953125$ to the positive cosine times for $n=20,21,24$ respectively. Section 1 used a different preceding layer and stopped at the check inside the sixth projection. Its incomplete state is excluded. In table order, SHA-256 of coupled-state.npz, artifact ID and ZIP SHA-256 follow.

~~~text
32c8eed1c5cd2e4c3ca76769f1afaf2084d7e83c147e359782be156bfbc54ad5 16600865074 fe54bc25d6afe811321f51dedc0dcb5926210fbffefd6a9d8cdfdfe268b762d4
7c3efac5a42d2cdbdf31f1da4183986630d50f303d2e27618cc994958d45d321 16601326007 3c91f218db437e833283c47211647f54e464b09306bdea3a8a3125fa347f0966
4693a4f5d3ca84f7ed04192a87d5665b54d1d197d18f241c00c86d54e72838b4 16602355047 d7ab668aeb6febff5a6a79d3100e60c9dc75659be9f0926b06d7372fa9c55d95
~~~
