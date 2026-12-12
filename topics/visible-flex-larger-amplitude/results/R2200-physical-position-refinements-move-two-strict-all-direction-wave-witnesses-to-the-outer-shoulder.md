# R2200. Physical position refinements move two strict all-direction wave witnesses to the outer shoulder

At the two difficult early times of the fixed R2151 movement, four complete Cartesian surface fits move the main original wave obstruction away from its old material label. At $t=.015225383132953851$ the certified price at $(x,q)=(1.3969001680482642,.0002)$ changes from $1.39464985607$ to $.82821195717$ ppb. At another old point $(.3994958813907708,.1330796891903374)$ the test that originally returned $1.12883306774$ ppb now gives no positive lower bound. The fourth real shape has a new all-direction lower bound of $1.21636981774$ ppb at $x=2.035668422552843$. The same outer shoulder radius carries a bound of $1.15887949047$ ppb at $5/256$. These are bounds on the remaining common-wave relaxation for the specified physical shapes. Further changes of the world positions remain available.

## Four physical fits on the same fixed initial sphere

Use the original curve, degree-five shoulder join, real disks and $g_*=F_0^*e$ from R2151. The Cartesian fields and true waist and polar registration are as in [R2192](R2192-cartesian-position-corrections-across-the-true-waist-shoulder-seam-and-polar-disk-of-the-fixed-fine-sphere.md). The spline and longitude counts $(n,m)$ are $(117,34),(205,44),(321,56),(449,64)$; the horizontal modes have odd orders up to $2m-1$ and the vertical modes even orders through $2m$. The last field has 86,657 real position coefficients. The fit uses a common spectral threshold on all material cells. The proximal step clips the two eigenvalues of each whitened strain matrix, with one threshold for the sum of the excess absolute eigenvalues over all cells. Use the three stages of 38, 52 and 60 iterations in the pinned generator. Independent longitude nodes number 312 and the opposite radial offsets use both the fixed 501-control-knot mesh and the current spline cells. The full step is evaluated on the actual first derivatives after adding the three-component position field.

| Fixed time | Level 1 ppb | Level 2 ppb | Level 3 ppb | Level 4 ppb |
|---|---:|---:|---:|---:|
| $.015225383132953851$ | 2.428 | 1.580 | 1.449 | 1.432 |
| $5/256$ | 1.768 | 1.397 | 1.380 | 1.387 |
| $1/2$ | .612 | .551 | .449 | .431 |
| $1$ | .833 | .668 | .579 | .529 |

The table is a sampled whole-surface maximum. A separate rigorous, pointwise calculation below concerns the same frozen numerical shape at each displayed clock.

## Rebuilding the wave cone after the world coordinates change

Write the five derivatives of the new position at each tested label in the order $F_x,F_q,F_{xx},F_{xq},F_{qq}$. The immutable R2355 source reconstructs the corrected R2151 coefficients from the original physical Hermite and Fourier words. Add the actual fitted Cartesian displacement and the waist correction to these derivatives. For each cubic spline evaluate the Cox–de Boor recursion on the four active bases with its first two derivatives. Treat the saved real coefficients, the regenerated knots and the clock and label words as exact binary64 values. Evaluate the finite longitude series, the polynomial cutoffs and the tensor products using 320-bit Arb. At these shoulder points the polar cutoff vanishes. Both fundamental forms then use the true new tangents and the unit normal obtained from their cross product.

In the fixed initial orthonormal basis put $R=g_t-g_*$ and $H_\pm=B_0\pm B_t$, with the new second form $B_t$. If $H_j$ is definite of sign $s$, the test $Y=s\,\mathrm{adj}(H_{-j})$ is nonnegative on every common-wave generator. As in [R2355](R2355-strict-physical-shoulder-prices-against-every-common-wave-direction.md), $\langle Y,R\rangle/\|Y\|_*$ is a lower bound after arbitrary nonnegative superposition over all wave directions. The other valid test uses the largest eigenvalue of $\operatorname{sign}(H_-)\operatorname{sign}(H_+)R$ if both forms are definite. Take the larger certified test and zero. A zero entry records the outcome of these tests. The angular cone need not be discretized.

| Time | Physical label $(x,q)$ | Original ppb | Fourth physical fit ppb |
|---|---|---:|---:|
| $.015225383132953851$ | $(1.3969001680482642,.0002)$ | 1.39464985607 | .82821195717 |
| $.015225383132953851$ | $(2.035668422552843,1.1840372309684606)$ | .52556521715 | 1.21636981774 |
| $5/256$ | $(1.3969001680482642,.0002)$ | 1.31102305799 | .73477986678 |
| $5/256$ | $(2.035668422552843,1.1752880961096293)$ | .62036425728 | 1.15887949047 |
| $1/2$ | $(.12884157669328733,1.2565170614359173)$ | .25419384814 | .32127585471 |
| $1$ | $(1.9036214597649868,.0002)$ | .12078747897 | .42333291283 |

Every displayed price in this table is rounded down. The numerical search locates candidate labels. The pointwise intervals in the output supply the bounds. At the first new outer label the four fitted prices are respectively greater than $1.27369332379$, $1.27259004890$, $1.23099370997$ and $1.21636981774$ ppb. These true outer labels are separated from the near-waist sampled full-strain maxima of the finest position fit, so a correction localized to the full-strain peak alone would leave a finite shoulder cost.

## Reproduction

[Position generator at 91818e69](https://github.com/Rogerhu12/math-research-public/blob/91818e69d566ef0311d66fa72cbace7b492cd2b4/.github/workflows/larger-6b811939-osc-frozen-metric.yml), [run 48925013981](https://github.com/Rogerhu12/math-research-public/actions/runs/48925013981). [Exact new-form program at d3d19391](https://github.com/Rogerhu12/math-research-public/blob/d3d193911798703cd1023c5060f933002257ed54/.github/workflows/larger-6b811939-osc-frozen-metric.yml), [run 48929921651](https://github.com/Rogerhu12/math-research-public/actions/runs/48929921651). The latter restores the three original R2355 contacts per clock from run 48924773811, independently selects three disjoint maxima on each of the original and four changed shoulder fields, and evaluates all five physical surfaces at their union.

| Clock in table order | Real position archive and ZIP SHA-256 | Exact contact archive and ZIP SHA-256 |
|---|---|---|
| 0 | 16596112057 · e0ac9a39b45fa73d3fb876f8d086a45cda622934fc5704f44cadd6948c835139 | 16597508361 · 2babb6ca683d7e47df4b7a5ecb01fdea6df0609f99a9ef83ff046a05c4df72dd |
| 1 | 16595457489 · e881fb600d00fd069c1b6f310c1535207854e5f751c15f904400f229d782d4d2 | 16597678970 · a1e3593201bc15fecb7b20c1cc229e272e278deb3d13499a739d9d66a17b9e76 |
| 2 | 16595053781 · c5faac690fda90243791535159d80d96db03f83bbc571ec1d43207b8dc993879 | 16597108579 · b12928e68653e4f7845fedadcc9572ea8c8e0e72862c51fc5bb0e4c55905f91d |
| 3 | 16595622440 · 72ef6cc71c9aa5bb1923cca0ea526442b4ed15eb73213686ab1974bc8ff6da04 | 16597093226 · 807341404cf973c1d9b433c7e7f4ad0d8e11bccb0b27c809a325fc7a8a3f3ddd |

The four uncompressed contact reports have SHA-256, in that order, 447e1a685e7ae651f2b79f2a1323c373f62f0d6d34168ddbc8ad3e8829505d39, 516e26c8a5d5a4e8b8fb9ca3d6f1edd96d1195e07407de16ed0c2d972f413e64, ff20f2fd7b7696dea36148595ee9e8cfd276db09eed621ceff780839aac04424, and eeb3b9d2622c152fddadc45c187b8480e64586d64b0ba51c8c97835288c9a4b7.
