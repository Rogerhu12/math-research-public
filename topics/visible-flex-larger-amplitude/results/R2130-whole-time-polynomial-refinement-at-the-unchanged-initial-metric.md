# R2130. Whole-time polynomial refinement at the unchanged initial metric

**Proved reconstruction and temporal estimate, numerical application.** On exactly the R2118 initial metric, three explicit full-time position families give decreasing measured spectral error. On a common independent spatial grid the six-update motion reaches .5660643, .2096763 and .1305493 ppm respectively. These are neither spatial enclosures nor errors near the requested solver tolerance. The initial form, material labels, three rational base slabs, marked trajectory and the physical time interval stay fixed.

## One polynomial position correction for the entire time interval

Use [R2122](R2122-separated-spatial-refinement-at-the-unchanged-initial-form.md) for the separated position basis and [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md) for the fixed position $P_t$ and exact $g=P_0^*e$. For every row below, $D$ is the shoulder degree, $M$ the last angular mode, $K$ the number of weighted Jacobi modes per disk frequency. The next three columns give the actual counts of training nodes in the shoulder, disk and first quadrant. The final column is the degree of one polynomial on $[0,1]$.

| Level | D | M | K | shoulder | disk | angle | n |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 29 | 27 | 15 | 66 | 46 | 47 | 32 |
| 2 | 39 | 37 | 20 | 88 | 60 | 65 | 64 |
| 3 | 52 | 51 | 28 | 118 | 82 | 85 | 96 |

Let $B$ denote the linear position basis, including the homogeneous reflection, seam and polar conditions. At $t_i=(1-\cos(i\pi/n))/2$ start with $A=P_{t_i}$ and zero coefficients. Whiten the Gram residual by the same pointwise initial frame throughout and store the entries as $(S_{11},\sqrt2 S_{12},S_{22})=r$. Let $J$ be the differential in position coefficients. For a step with parameters $(p,h,\mu)$ define pointwise weights
$$
 \beta=\left(1+\frac{|r|^2}{\operatorname{mean}|r|^2+9\cdot10^{-18}}\right)^{p/2-1}.
$$
Put $H=J^T\beta J$, using the diagonal of $H$ floored at $10^{-9}$ for $D_H$. Solve $(H+\mu D_H)y=-J^T\beta r$ restricted to the kernel of the single marked waist row. Use the same restricted inverse for a second right hand side $-J^T\beta Q(y)$, obtaining $v$. Here $Q(y)=r(A+By)-r(A)-Jy$ is precisely the whitened Gram of $By$. Update the coefficient vector by $hy+h^2v$. The $h^2$ term cancels the part of the pure quadratic defect fitted by this linear solve. The six triples are
$$
 (2,1,3\cdot10^{-10}),\ (2,1,10^{-11}),\ (2,1,8\cdot10^{-13}),\
 (3,.55,5\cdot10^{-13}),\ (4,.37,5\cdot10^{-13}),\ (6,.22,5\cdot10^{-13}).
$$
There is no node-dependent stopping step. Save the coefficient vectors after steps 1, 3 and 6 separately. At node zero take the exact zero vector. For each saved stage interpolate these vectors by the degree-$n$ polynomial $Z(t)$ in physical time, using the Lobatto barycentric weights. The actual movie is $P_t+BZ(t)$. The homogeneous position constraints and the marked row hold on every interpolated vector by linearity. In exact arithmetic this gives a continuous curve of spatial $C^2$ maps with precisely the same initial map. Rounding in the numerical null spaces and in the marked solve is not a proof of the identities. The row residuals at the stored nodes were checked below $10^{-10}$.

## Continuous time at each fixed material point

On one base slab write $P=N/w$ with Bernstein degree 25 and positive weights. Set $W=w^2$ and $C=(\max_j w_j)^2$. The matrix $T=W S$ has entries of degree at most $d=2(n+25)$ because the new position numerator is $N+wBZ$. This holds also for polar derivatives taken by their regular limits. Interpolate $T$ from $d+1$ cosine nodes by DCT-I and evaluate by zero padding at $N_*=12d$ equal angular subintervals. With $\gamma=\pi d/(2N_*)$, put
$$
 \delta=C(1-\cos\gamma),\qquad E=\max_i\frac{\|T_i\|_{\rm op}}{W_i-\delta}.
$$
Here every sampled denominator is positive. At a fixed unit vector $v$, consider the even trigonometric polynomial
$$
 f(\theta)=v^TTv+E(C-W)
$$
under the affine cosine coordinate on the slab. At the samples $|f_i|\le E(C-\delta)$ since $W\le C$. A degree-$d$ real trigonometric polynomial has maximum modulus at most $\sec\gamma$ times this sampled maximum. Indeed normalize the continuous maximum to one, take the sign giving a positive extremum, and compare at the nearest node with the cosine starting at the extremum. For the comparison, $|f'|\le d\sqrt{1-f^2}$ in the normalization: a strict violation would persist after slightly shrinking $f$ and matching a unit cosine of frequency $d$ in value and derivative sign. The alternating extrema of that cosine give one crossing per half-wave, and the excessive slope gives at least three crossings in the matching half-wave. This exceeds the $2d$ zero bound, obtained by multiplying the difference by $e^{id\theta}$. Integrating the derivative bound for $\arccos f$ gives the comparison. Thus $|f|\le EC$ everywhere. Apply the same argument with $-T$ and conclude $|v^TTv|\le EW$ for every time. The spectral estimate uses all tangent directions.

## Measurements

The common temporal test is on $(157,103,111)$ spatial nodes in the preceding convention. The two Gram columns for this test are the largest oversampled reading and the preceding all-time formula, both in ppm and evaluated in ordinary floating point. The independent column is the measured peak at $(227,151,163)$ using 83 equally spaced times and the three slab peak times. The recorded time is from that second test. Curvature and second-derivative change are maxima on the first grid at every fourth degree-$d$ node and the slab ends. The latter is the largest Euclidean change in one of the three stored second-derivative vectors, in physical polar frames on the cap.

| Level | Steps | Sample ppm | Time formula ppm | Time of independent peak | Independent ppm | Curvature | Second derivative change |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0.6668260 | 0.6735273 | 0.975610 | 0.6638849 | 3.014286 | 0.018927 |
| 1 | 3 | 0.6665069 | 0.6732050 | 0.975610 | 0.6636190 | 3.014286 | 0.018999 |
| 1 | 6 | 0.5647946 | 0.5716288 | 0.668474 | 0.5660643 | 3.014286 | 0.020042 |
| 2 | 1 | 0.3723092 | 0.3760303 | 0.029640 | 0.3736669 | 3.014286 | 0.055913 |
| 2 | 3 | 0.3727092 | 0.3764362 | 0.029758 | 0.3740739 | 3.014286 | 0.056320 |
| 2 | 6 | 0.2083398 | 0.2104408 | 0.031812 | 0.2096763 | 3.014286 | 0.072086 |
| 3 | 1 | 0.2493902 | 0.2565462 | 0.392958 | 0.2515670 | 3.014286 | 0.149766 |
| 3 | 3 | 0.2550081 | 0.2624064 | 0.389064 | 0.2575639 | 3.014312 | 0.150899 |
| 3 | 6 | 0.1277989 | 0.1313871 | 0.400346 | 0.1305493 | 3.015397 | 0.156860 |

Refining the three discretizations together gives a decrease at each of the three saved stages. Taking more steps at a single resolution does not guarantee monotonicity. In particular the fine independent reading grows between steps 1 and 3. The increasing second derivatives leave a real compactness and tube issue. Neither embeddings nor reach of these new full-step families follow by invoking the original certificate.

## Reproduction

Use the R2122 environment and the unchanged R2118 state. The launchers [times.py](../scripts/r2130/times.py) and [audit.py](../scripts/r2130/audit.py) print complete programs based on [fixed.py](../scripts/r2122/fixed.py). Write each output to coupled.py. Run with three OpenBLAS threads. Smooth run 48842294354 at dd84dc57dda294febd29acf32c653c4ddc09295b uses SECTION 0 through 6, with one, two and four interleaved sets of nodes respectively. Polycheck run 48844758866 at a6db49aa409fac47a9ba9d42db1dd20cd440fdb7 uses SECTION 0 through 8, the level varying fastest in blocks for 6, 1 and 3 steps. All inputs read in that run match the corresponding solver state SHA-256. If ephemeral archives have expired, supply the local products in section order to the two archive readers as in R2118. The uncommitted output ZIPs are identified below by run label, section, artifact and SHA-256.

```
Smooth 0 16552593939 100fab395933aca96362d894f4265ddbb421c65ee449ed0a3bacd1ff540d7ccb
Smooth 1 16552294663 70d3812d59e698d5458fa69106a74e878175fd2aafee38f0dcff7a30cafccb5d
Smooth 2 16552504209 69684b1584d52e841e54c070f3236f384d4735706c719b33423b94c20db0c90a
Smooth 3 16553479490 234005db7ed715c03c2811750d1ac7982af562ae4c8995e5b8c28ab429659070
Smooth 4 16555102031 7aa666c7f21a01a83a55155c471b0db7498b07aab8869e2c56d0498de6b66acd
Smooth 5 16552624742 695c498b1f404d61645530b2b835c0e980ce853e4db7653b16b10f18bdad803e
Smooth 6 16554876556 51e068e96c612a2a68a87a40652f971c68e4d3627767eed40d12fb13bb46f501
Polycheck 0 16554889078 a06f38c49c0e047eb505975ed84b7b2067a28ebc05b280cc613b2f88e422d13c
Polycheck 1 16556275288 a31610f243847167f79b4ff65ee3187fe041f5f7b6e5f1af7e92525636c5541d
Polycheck 2 16556120461 8a44478e5e437662b49cba297b3ccc4a3aede3e9d2b7972c771ae3e4830b4453
Polycheck 3 16554499346 94b5027d905f3e972e72073ff313d0d1ba7050137a4b9fbb6d8281e82b43d104
Polycheck 4 16555431327 40b6f09b52055be3c93cb301737208aebdaeee7b459f2e5791d917c8bee3c610
Polycheck 5 16554159858 ca8523e9163fcef4b1cf8d23dc0df61a2af2fa996f5d52b12018a16cddb969e1
Polycheck 6 16555123742 85ba1037fe99b52015f1293f999b8cbd2e78588d4f19520b15c8651de81d8d06
Polycheck 7 16554329515 a21e3e4aa6b4d9204d3b536ab411a28973e7f247131ebd81c4682d6f576a95ac
Polycheck 8 16554264630 bc294ccb13d4d190abc9bf62e3c95a35d7be78d2823bea98daeca795685b988f
```
