# A physical displacement fitted to all three strains on the high rectangle

**Proved with interval verification.** The actual motion used in the [localized first variation theorem](./R940-every-first-order-metric-change-on-the-remaining-76-3-region-is-available-by-physical-perturbation.md) admits a finite update from a position fit to all three independent metric entries. With the original labels, its optimal common comparison error was greater than 76.3652913 ppm. With the update it is **strictly below 76.3 ppm** on the entire sphere throughout the 142 links. The updated sphere remains a continuous $C^2$ motion of embeddings, with reach at least $.298749$, $D_0<2.9864602$ and simultaneous $\delta_{\rm mat}>.30018D_0,\ \delta_{\rm E}>0$. The positions at the initial and final times and on all mirrors are unchanged. The [separate angular registration](./R940-one-angular-coordinate-change-keeps-every-image-and-beats-the-76-36529-material-bound.md) is omitted.

This supplies a finite step in the physical displacement variables. Its proof uses a new common comparison for the updated motion. It gives no convergence claim for a fixed metric and does not achieve one ppm.

## Actual positions

Use the [seven-change input at 16831d120](https://github.com/Rogerhu12/math-research-public/blob/16831d1202b5b1a07f230f6598497bee5c550c62/topics/visible-flex-new-mechanism/results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change). In the octant use $x=480\phi/\pi$ and meridian coordinate $v$. The original reader uses scales $L,C$, dividing the two derivatives by $L,C$ respectively, and $h=\pi/960$ is the angular half width. Write
$$
 X_*=59.552666665,\qquad v_*=v_{76}+.65683333(v_{77}-v_{76}),\qquad H=2hC .
$$
On $[v_{76},v_{77}]$ set $P_n=[L(v-v_*)]^n$ for $n=0,1,2$. Continue by the unique quintics on $[v_{73},v_{76}]$ and $[v_{77},v_{79}]$ matching the two-jets at the inner endpoints and having zero two-jets at the outer endpoints. Continue by zero. For the centered cardinal cubic spline $B$ of integral one let
$$
 \begin{split}
 Q_k(x)&=\sum_{i=57}^{62} b_k(i) B(x-i),\\
 b_0(i)&=1,\qquad b_1(i)=H(i-X_*),\qquad b_2(i)=H^2[(i-X_*)^2-1/3],\\
 U_{nk}&=100^{n+k-1}P_nQ_k,\qquad
 (n,k)=(1,0),(0,1),(2,0),(1,1),(0,2).
 \end{split}
$$
In particular on the high rectangle at $59<x<60$ these are the linear and quadratic monomials in the centered scaled coordinates, with the indicated factors. The identities follow from the first two moments of the four nonvanishing spline weights there, $\sum iB(x-i)=x$ and $\sum i^2 B(x-i)=x^2+1/3$.

At first-half vertices $t=2,35,36$ add to the original position before common scaling the vector
$$
                  10^{-12}\sum_{n,k}a_{t,nk}U_{nk}.
$$
Use the three by five integer vectors from the second member of strain-vertices.json, in the stated order. Extend the change by zero on other vertices and affinely between vertices. All modified links are affine. Only the listed angular side of the first half is modified. Use the same mirrors and reversed second half with exchange as in the original input. Thus at a given time the entire new field is one displacement of the actual positions, whose first and second derivatives are obtained by differentiating this same field. The spline and collar jets give spatial $C^2$ and the vertex interpolation preserves continuity into this topology.

## Selection of the step

This section describes the numerical selection only. For the exact acceptance proof see below. Take the $7\times7$ tensor grid of the [first rectangle](./R940-every-first-order-metric-change-on-the-remaining-76-3-region-is-available-by-physical-perturbation.md#the-actual-material-rectangle) including its endpoints, and the extra pair $(X_*,v_*)$. At each of these 50 labels take the sampled history on both sides with 32 equal substeps per link. Whiten by the Cholesky factor of the local reference metric. In these coordinates write $V_t$ for the two by three array of position derivatives and $G_t=V_tV_t^T$. Fit a free common comparison $M$ at this point by the two-dimensional cut method, as follows. In ppm coordinates $(r_t,z_t)$ for the trace half and two trace-free entries of $G_t-I$, find a tolerance $q$ and trace-free center $z$ for which
$$
 \max_t \left\{\frac{r_t-q}{1+q10^{-6}}+
              \left|\frac{z_t}{1+q10^{-6}}-z\right|\right\}
 \le
 \min_t \left\{\frac{r_t+q}{1-q10^{-6}}-
              \left|\frac{z_t}{1-q10^{-6}}-z\right|\right\}.
$$
Use the midpoint of this interval as the trace half of $M-I$ in ppm. With $J_t$ the two by three derivatives of the unknown displacement in these same coordinates, fit
$$
                   V_t J_t^T+J_t V_t^T=10^6(M-G_t)
$$
at $t=2,35,35.25,35.5,35.75,36$. There are 45 unknown real position coefficients. Minimize the sum of squared Frobenius residuals with row multiplier
$$
       \max\{.25,1-2(q_{\max}-q)\}\times
       \begin{cases}2&t=2,35.75,\\1&\text{otherwise},\end{cases}
$$
and add the squared Euclidean norm of the coefficients times $.004^2\cdot50$. The weighted residual norm fell from 1834.925 to 11.763 rounded up. Multiply the answer by $.002\cdot10^6$ and round to integer, giving the records above. Thus the position update includes both a time interpolation and a physical step of size .002 in the fitted direction.

## Acceptance of the finite update

The [program](../scripts/r940_recover_three_physical_strains_on_the_only_remaining_pair_and_recheck_the_tube.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/84689a44a9c9e63d7b64bcc88beb67bdf6449db5/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 84689a44a9c9e63d7b64bcc88beb67bdf6449db5 give [run 49298878897](https://github.com/Rogerhu12/math-research-public/actions/runs/49298878897), job 151685520345. All parameters are in the source. The reader restores the same base array with SHA-256 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. In this region only the additional physical field centered at 55 contributes, with $(55,4,73,76,77,79,.275425)$ and the unchanged integer input below. In particular, the [secondary fields](https://github.com/Rogerhu12/math-research-public/blob/16831d1202b5b1a07f230f6598497bee5c550c62/topics/visible-flex-new-mechanism/notes/R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#seven-simultaneous-changes-and-two-remaining-pairs-at-765) have upper meridian index at most 69.

| Object | SHA-256 |
|---|---|
| Input archive 16748972983 | c5939517b91f98bd4f964e397ee0ecc815fe1ff3170d524fb833f64658307d4c |
| chosen-55.json | 2fbb990be629658de8da1c0776978cb4d1dd3abf7fb4c504f7d1acc82220176c |
| Output archive 16758081310 | a72c980ac1039caefe1ae53c371d8486df7b9740844f94dc6647bd9422fbc209 |
| strain-vertices.json | 399e89952c0ced2f07142dee8fa64b9f80b989ce2badfa9aaaf54f9e71656e23 |
| strain-support.json | 6a839b840f6d17606e2bb9ea9cdc741aaa4739820393455f20dc24d3e313cb5b |

After rounding, build the Cartesian positions again and run the [joint metric enclosure](./R940-a-free-common-tensor-on-the-entire-79-target-motion-and-two-enclosed-physical-prices.md#joint-verification-on-the-full-motion). The added terms are polynomial of degree at most three in each angular panel and five in each meridian span. Thus the same space and time product degrees apply to the actual first derivatives, including the quadratic change in metric. A numerical center is only a proposal. Both matrix signs are checked outward at every accepted spatial control against all time pieces of the motion. These tests pass at 76.3 ppm on **54 closed panel pairs**, $55\le j<64,\ 73\le k<79$, using 80 angular boxes. Their union includes the full paired support, in particular $(59,76)$. Outside it all the old comparisons are already strictly within 76.3 ppm. The spatial Bernstein averages give pointwise common tensors, and strictness on the compact clock interval gives local extensions. A smooth partition of unity gives a single smooth positive tensor over the sphere by convexity.

On both physical members of every such pair the [geometric tests](./R940-three-disjoint-physical-patches-lower-the-uniform-price-of-the-entire-142-link-motion.md) pass on 9332 leaves for both principal curvature signs at radius $.298749$. The movement test, using maxima of the six meridian controls in each Cartesian coordinate over the angular interval and restoring the common scale, passes the same $.00014$ window from the original base. Its largest computed upper bound on these pairs was below $.00003566$. Vertex interpolation preserves this bound. Together with the unchanged exterior the [position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) gives the claimed embedding and reach throughout. Since all axis histories and the initial shape are unchanged, both the original diameter estimate and the simultaneous half-chord and critical-value argument remain valid.

## Correction on the pairs 95, 96 and 97

Use the [five-field construction](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md#actual-positions) on the unchanged physical input in this region, with $X_*=96.5$, $v_*=v_{76}+.63(v_{77}-v_{76})$. Use spline indices $94,\ldots,99$ and the same inner and outer meridian knots. Use $x_0=x$ and $x_1=240-x$. Each record $(s,t,a)$ adds at first-half vertex $t$ the vector
$$
             10^{-12}\sum_{n,k} a_{n,k} U_{nk}(v,x_s)
$$
to the Cartesian position before common scaling, in the same order of five terms as before. The extra change is affine between vertices. In a cubic link its four Bernstein controls are the linearly interpolated changes at fractions $0,1/3,2/3,1$. All other details of the reversal and reflection are unchanged. The closed support has $92\le j<101$, $73\le k<79$ in the paired-cell convention. On this rectangle the only extra field of the baseline seven-change input comes from $c=97$ with $(c,w,l,a,b,r,v_*)=(97,3,74,76,78,80,.28435)$, using its original chosen-97.json at the original $10^{-10}$ scale.

[Source](../scripts/r940_simultaneous_local_recovery_of_all_three_physical_strains_on_both_sides_of_the_next_cluster.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/bb197e387c87552f359c7aaa5b1715355c2275f2/.github/workflows/angular-projection-at-seventeen-spheres.yml) at bb197e387c87552f359c7aaa5b1715355c2275f2, [run 49299381180](https://github.com/Rogerhu12/math-research-public/actions/runs/49299381180), job 151687314899. The source samples 12 by 43 labels on each of the three paired cells $(j,76)$, $95\le j\le97$, at 20 subdivisions of each time link. For selection it computes a comparison from all sampled times at a label. On labels with current prices above the larger of $76.1-.18$ and the sampled peak minus $.45$ ppm, it collects times close to the upper or lower spectral limit and fits **all three** components against the same comparison. Both angular sides are updated. The normal equations include the affine time weights of the unknown positions at the individual interior vertices and a squared-norm penalty $.00010$ times the number of retained labels. The search can remeasure the true new metric, refit its center and repeat. Here a single step $.004$ sufficed on the selection grid, reducing the peak from approximately 76.21274 to 76.03729 ppm. There were 43 retained labels and 12 vertex records split equally between the two sides. These selection numbers alone have no effect on acceptance.

| Object | SHA-256 |
|---|---|
| Input archive 16750115271 | 528165983ede657c7e9db3c9ac4ba2059aed7ab6a6a5243c1a8ddd1dc92626af |
| chosen-97.json | ab4254e6b06abb7b94f46fd0afffa77c2397075279bce25898deb4803dfa72e7 |
| Output archive 16759601087 | 3568d75d0905fde0181b18e0dec5da89517760307f4d4acf0168fa7bd933ee6a |
| strain-vertices.json | 83ec4abf13beb0ff1f7a0c27ae17269a24a1906396a94165af39d2c55e3697a8 |
| strain-support.json | 1c63148e46ea9320dc19dd69bf7a9e8d8d1dbec7c83ad4a51b4cea7ec54ebf84 |

On these actual integer records the [joint all-time test](./R940-a-physical-displacement-fitted-to-all-three-strains-on-the-high-rectangle.md#acceptance-of-the-finite-update) passes below 76.1 ppm for the three named pairs and below 76 ppm for the remaining 51 pairs, including the collar, with 90 angular boxes. The two curvature signs at radius $.298749$ on both physical members of the pairs pass on 8570 leaves. The movement check from the original base passes the $.00014$ window, with the largest computed upper bound below $.00009615$.

This second correction can be added to the preceding three-vertex step without changing either proof. Their supports in paired labels are disjoint. The new correction is zero at the initial and final times, leaves the mirror network unchanged, and uses the same displacement and geometric criteria. The resulting motion is still below 76.3 ppm globally, with the stronger bound on this second support.