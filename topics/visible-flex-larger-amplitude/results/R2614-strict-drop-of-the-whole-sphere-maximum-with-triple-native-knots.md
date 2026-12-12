# R2614. Strict decrease through solver tolerance at the second positive B clock

**Strict drop of the actual spatial maximum at $t=81/256$.** Use $g$ from R2530 B throughout. Write $E(X)$ for the largest absolute eigenvalue of $X^*e-g$ relative to $g$, maximized over the complete material sphere and expressed in ppb. Denote the R2566 first, second and R2530 higher positions here by $X_1,X_2,X_3$. The new position $X_4$ adds a quintic field to $X_3$. We obtain
$$
 E(X_1)>.2389064,\qquad E(X_2)>.0988520,\qquad
 E(X_3)>.0432105,\qquad E(X_4)<1/110 .
$$
Thus $E(X_4)$ is below $.01$ ppb and smaller than $E(X_3)$ by a factor greater than 4.75. The lower bounds alone do not order the first three maxima. This is the second positive clock with a whole-sphere proof, after [R2594](R2594-certified-whole-sphere-metric-at-the-early-positive-b-clock.md).

**A different spatial discretization from R2594.** Use the three common layers, $X_3$ with $(434,284,83)$, and part 1 of the following solve. Every interior radial knot of R2118 has multiplicity three in the new degree-five space. Allow additional simple knots from the high mesh when their relative coordinate is above .95 in either chart or below .032 on the shoulder and the distance to the nearer native break exceeds .037 of the local cell. Use the actual stored dyadics, $(1229,768,92)$ counting intervals with multiplicity and angular modes per component. Angular frequencies thus reach 183. The training step uses seven probes per positive span and eight physical band solves with quadratic reprojection. The proof uses only the resulting field, independently of solver accuracy.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/efb352828529bdd7b284df2c529ab2d27a0fe1b9/.github/workflows/larger-6b811939-streamed-native-hermite-and-exact-quadratic-restoration.yml) · [Public run 48954924037](https://github.com/Rogerhu12/math-research-public/actions/runs/48954924037)

For the extra layer the verified knot arrays are nondecreasing with $t_i<t_{i+3}$ wherever both indices occur. The endpoint spans have positive length. The standard knot vectors then add five endpoint copies. Each interior univariate basis function is at least $C^2$, and the end equations still apply with repeated interior knots. For instance to suppress a second derivative with the first two positive knots $r_1,r_2$, equal first derivative controls require $(P_1-P_0)/r_1=(P_2-P_1)/r_2$ also when $r_1=r_2$. This is imposed on the first horizontal harmonics at the pole with $P_0=0$. The remaining endpoint conditions are the same as R2506. These changes preserve the spatial regularity of the whole marked sphere.

**Upper bound.** Use the R2594 integer construction for $g\pm 11\cdot10^{10}(X_4^*e-g)$, evaluating the middle native slab. The form multiplier is 10 percent larger. In particular the contribution from rounding both tangent fields is less than $8.0\cdot10^{-7}$ per entry since $3(20+6\cdot10^{-20})6\cdot10^{-20}(2.2\cdot10^{11}+1)$ is below this number. Keep the full $2\cdot10^{-5}$ arithmetic allowance. The 1,234 shoulder and 802 disk intervals split into odd and even indices on each chart. Both signs pass everywhere. The smallest lower margin exceeds $2.60\cdot10^{-6}$ after the allowance.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/66deb88c219744423dc966874bdb515831fe3c76/.github/workflows/larger-6b811939-three-complete-signed-gram-bounds-on-the-native-knot-spheres.yml) · [Public run 48958709226](https://github.com/Rogerhu12/math-research-public/actions/runs/48958709226), parts 0 through 3, in R2594 output format including SHA256.

```
0 0 617 2.606132775754467e-06 0 [] 07df40ccd3539d6d2f7ed71609eb052be0a741f132ae2f7e3506c760121557ee
1 1 401 0.013863292002007498 0 [] b27cb0de19e67ca79d8a8d4b3af664b370ebf6d6c5e299f386403a630a8571c7
2 0 617 9.279864431204285e-05 0 [] ed87621ff18ba427b74b08ebcbaff1e820fd04ada1d7c6a21909b95227aaad07
3 1 401 0.03118266977618641 0 [] 10e73877cdcd414e7da76720466a718b425852871e6a2f5a336e0095d5353b4d
```

**Independent lower bounds.** At three material labels use 640-bit balls to reconstruct the two exact tangent vectors with the same endpoint and radial rules. The labels below are exact binary64 values of the given decimals. On the disk use normalized radius and divide the angular derivative by the physical radius. Put $V=\det g$, $B=X_i^*e-g$ and $T=\operatorname{tr}(\operatorname{adj}(g) B)$. The larger absolute eigenvalue is
$$
 (|T|+\sqrt{T^2-4V\det B})/(2V).
$$
The checked radii around the following computed decimals are less than $10^{-15}$ ppb with the decimals interpreted as binary64. In each row use the indicated resolution.

Grid|Chart|Radius|Angle|Value in ppb
---:|---|---:|---:|---:
1|Shoulder|.0030107199775068934|.685673988813847|.23890640465950327
2|Shoulder|1.8174583135184492|.7505871121692498|.0988520195532378
3|Disk|.8394145889366766|.5259818409933972|.043210573114301085

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/1ac16ab31ffd69b9cb136ce168e9cb6514de3a2f/.github/workflows/larger-6b811939-strict-material-witnesses-on-all-three-complete-clock-meshes.yml) · [Public run 48959203985](https://github.com/Rogerhu12/math-research-public/actions/runs/48959203985), successful part 1 only, coupled-report.json SHA256 `9e6bafed83a320c975d013742bcd150d5c31cb3fa0a924b2c15261c0a67fdc18`. Other clocks and their neighborhoods require their own enclosures.
