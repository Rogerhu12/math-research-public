# Motion of the whole broad family with and without the two physical ramps

Reconstruct the two original modules by running [restore_original_modules.py](../scripts/r1642/restore_original_modules.py) with a new output directory. Use Python 3.12 with NumPy 2.2.6 and SciPy 1.15.3, OPENBLAS_NUM_THREADS=2 and OMP_NUM_THREADS=4. The input is the full original broad variant of [R1607](../results/R1607-two-macroscopic-quarter-screw-torus-families.md). All numbers below are sampled diagnostics without interval radii.

## With the real ramp

Use curvature.py with HARD_CENTER=0 through 5. Along the original time parameter add four coefficients to $\kappa$ on $\cos4q,\sin4q,\cos8q,\sin8q$ and four to the multiplier of $\sin^3\alpha$ on $1,\cos4q,\sin4q,\cos8q$. Preserve the tilt law and re-solve for the closing constant after the change. Use the two-sided quarter recurrence with midpoint quaternion factors. Integrate the full meridian velocity with a periodic Fourier primitive chosen to vanish at the first label. Curvatures use the moving-frame differentiated velocity and longitudinal Fourier derivatives. The exact meridian speed is independent of the eight new coefficients.

In the material order $(r,q)$ write $E,F,G$ for the form entries and $A$ for the area density. In the original orthonormal frame the spectral error comes from entries $0,(F-F_0)/A_0,(A/A_0)^2+((F-F_0)/A_0)^2-1$, by the unchanged $E$. The small angular energy approximation minimizes directly in the quarter-even trigonometric space through the indicated orders, with one fixed angular period. The orbit diagnostic uses the change in $(\rho,|z|)$ at the original four-point witness.

Use the $60$ by $72$ longitudinal and meridian grid with angular and meridian mode orders two and twelve frame substeps to fit successive tenths of the stroke. Each fit uses bounded least squares, at most 42 objective evaluations in the solver count. The targets are zero changes in total area and angular energy relative to their own initial values, $.61h$ in the orbit diagnostic, zero closure residual and zero nontrivial strains. Add a hinge penalty at curvature $3.31$ and a small coefficient penalty. Words 0 through 2 use the previous point, the others use $.6$ times that vector. All six audit on a separate $160$ by $192$ grid with orders four and 28 frame substeps. The table gives terminal values. No fitted terminal state passes the joint requirements.

## Without any prescribed ramp

Run space.py with ORBIT_WALL=0 through 5. Add three Cartesian components of a periodic cubic spline to the entire initial torus. Work over one quarter in $q$ and a full meridian, continuing the spline by meridian reflection and the improper spatial quarter action. In both computational and test frames compute the complete original jets from the actual velocity and the original moving frame. The spline index mapping includes spatial component permutations and signs where its support crosses the quarter. Allow the original straight portions and both edges to move freely.

Minimize all three Gram discrepancies including $\sqrt2$ times the mixed one in an original orthonormal frame. Include a penalty on maximum absolute principal curvature above $3.302$ and a term with weight $25$ on the two orbit coordinates. Prescribe their increments in a fixed direction for each word, with angle $-.905,-.71,-.91,-1.05,-.82,-.59$ in radians, respectively. Increase their target norm in twelve equal steps to $.606$ at $(10,16)$ controls, then transfer by interpolation to $(15,24)$ and $(20,36)$, solving at the full target. Allow 28,48,42 damped iterations respectively at each point of each order. The training grids have twice as many nodes as controls on each axis, and the audit grids four times as many. The base field for these grids is itself oversampled by two and four, respectively. Only the deformation is interpolated between orders.

In both tests the tube statistic takes the lesser of the reciprocal peak curvature and the two directed tangent-ball ratios among sampled pairs closer than $.70$. Sample using strides $\max(1,\lfloor M/80\rfloor),\max(1,\lfloor Q/96\rfloor)$ on the whole surface. It is not a verified tube. In the second test the location indices at the worst metric error use the audit grid on the first quarter.

Terminal ramp tests. The two relative integral changes are labeled mod and area_error. The speed statistic checks the squared meridian velocity.

|word|energy|mod|area_error|C|reach|mark|gram|speed|
|---|---|---|---|---|---|---|---|---|
|0|0.2804465|0.02646676|-0.03934692|3.672459|0.2722972|0.2729114|0.8118941|6.661338e-16|
|1|0.2864099|0.04829334|-0.07126684|4.661436|0.2145262|0.505884|1.428112|6.661338e-16|
|2|0.280476|0.02657472|-0.04094863|3.785782|0.2641462|0.2934655|0.7373828|6.661338e-16|
|3|0.2807682|0.02764395|-0.04441037|3.827162|0.2612902|0.3207835|0.7134088|6.661338e-16|
|4|0.2885657|0.05618378|-0.08200697|5.9521|0.1680079|0.5759756|1.150111|6.661338e-16|
|5|0.2804806|0.0265916|-0.04082935|3.773243|0.265024|0.2923441|0.7072065|6.661338e-16|

Terminal physical-space tests. Even the smallest sampled peak strain exceeds $.115$.

|word|maxG|mean|mark|C|tube|row|column|
|---|---|---|---|---|---|---|---|
|0|0.224389|0.04124886|0.5689105|8.783678|0.1138475|51|0|
|1|0.1966968|0.02965271|0.5841864|9.50922|0.1051611|52|0|
|2|0.1511415|0.01738142|0.6017643|21.15206|0.04727672|56|4|
|3|0.1802914|0.01975479|0.5972709|18.84822|0.05250987|61|1|
|4|0.1152989|0.01458504|0.6031919|24.33377|0.04109515|56|4|
|5|0.2035248|0.02466409|0.5907445|12.06677|0.08287221|89|69|

## Original outputs

Run 48629505545. Selectors in increasing order.

axes.json SHA-256

- 0 8a7dd5870dbf42f4174fac2af29475d2870bf1aaf314877884b51dfe42977862
- 1 e1e0a8161cf639a765a6c65e9fa5b3b7bfac194ebef14da63a5c3dc977e9ad37
- 2 68233de84326f563eb6f1dfbf247820810dfc86d50aa0cde42dfb4c2afcda5f8
- 3 b8d7782ff230cd9108fa77cbe73871a284c02155c2048f09573d85900c8ace7a
- 4 213429f54ef3c7ee921fa5be9f861e568de2a4d248710fea3445984377fa2e2e
- 5 b745bfac161aa67169af12e19dd4c481fd5e881632e14bc6b5422e572cc39732

profiles.npy SHA-256

- 0 d9fcd6364ee71f3fc92856ca0fc05a4f8af53339aa719a0fe086408bdf299bea
- 1 e6515cf1b57da18f938bfb1cceaf090a2e310c337f0264148e08da0355441022
- 2 ef9d94673ca1d4c1f185324edaf911c19175de7babc210122b43aa6b7c8272d5
- 3 b118e2d7dd42030fbd3a849ee55b9e111f5d23299b60ba6e12f57efc309e299e
- 4 f30c2bc47fcbc21b05006fb6fe0b25d3cea14527177bd2525c592934e43d3339
- 5 ae324e5ac7d02fd34b7dc8259d8bf4d72f2df89995bc107c83f9a0c8e844289f

Run 48629488620. Selectors in increasing order.

poses.json SHA-256

- 0 fca36e4be077f5ac2f34b60269057904eb1eb96ed3d5b472a706df50d46cffde
- 1 c1a2c1a166e36cae89f3cb13f0e25fbd459a22832c397080e1e4244323fea4d4
- 2 8c724505c09e15a11818f1b7489fd359fc54fe4220be627457e6814aca29e3cc
- 3 55264f1dc73360c032f96ff13e62f4bdf7323fd4a0f65edeeccb611139bbb2e1
- 4 9a6da07f234fc23a3635f9a38629727399c78d3d06bdb3e21a3991e353b62547
- 5 0979d306237aec4a470e28f2e9a296bcf4cc83f7927ea3150f79ec0e180ee8a8

poses.npz SHA-256

- 0 2c72f89cf60819c5d57df0bd6ba6a78f64a44df7883ab834f78c492eca7106a5
- 1 ce0f058efe5d8914bd0c7e7f479a8d00ccf42f425ace1a1fe5a0b2e9b337e0f8
- 2 108a1500c5c6546ecbc6d0271da213530a45fea8e4ebc475484ce9ebb53357f3
- 3 e51c8b9e136729c36a3a2e66b4a23a8bec66cc5449f5137c918512863897870d
- 4 ed92336c05bd80651f903d027277d75023d21f7bf3ca8822133f617ea5808593
- 5 7e84e1a53293e99e820001f84b70ee7c7b7d28ceddbde4a9fd5f0365fcf10ca5
