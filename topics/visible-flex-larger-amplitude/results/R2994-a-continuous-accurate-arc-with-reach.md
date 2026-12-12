# R2994. Two strict decreases to the solver threshold on a complete thick physical arc

**Continuous closed-surface result.** On $I=[.697,.703125]$ with the R2698 initial position and its actual metric $g'$, take the three [specified position corrections](../notes/2026-12-12-short-common-reference-quartic.md) $Q_h$ to the exact R2151 background. Each can replace this entire interval of the same R2970 path, leaving all thirteen special poses, the initial surface, the endpoint displacements and all five R2862 meshes for this input unchanged. They are continuous into spatial $C^2$ and embedded throughout. All three have reach $>.3307>.1D'_0$ on $I$. For the true supremum of relative spectral error over every material point, direction and time in $I$, in ppb,
$$
 E(Q_1)>100>26.2>E(Q_2)>2>.00870>E(Q_4).
$$
In particular the last arc reaches the fixed tolerance **including between the tested times**. These are time refinements with identical spatial spaces and fixed end times. They do not lower the remaining parts of the full movie.

**Geometry.** R2970 proves the result for the quartic. Its position and first-jet bounds hold also after dropping all, or all but the midpoint, of the interior fields since those bounds are by absolute values with the common cardinal norm bound. Use R2778 as in R2970 also for $h=2,1$. Both calculations retain degree 17 and both signs pass all $1234+812$ cells. The singular lower bounds exceed $.21608,.81765$ and the residual signed margins exceed $.001449,.31051$. Retained masses are below $6.80$ and tails below $4\cdot10^{-51}$.

**Whole spatial test.** For $h=2,4$ use $N=24,40$ and multipliers $10^8,160\cdot10^9$ respectively. At each of the $N+1$ rounded times of the linked note test $g'\pm M(g_{Q_h}-g')$ on the common partition. All 1278 shoulder and 834 disk cells pass both signs at every time. The R2698 convolution, radial tails, interpolation and rounding reserves apply as in R2970. For the lower bounds use just the minus sign at the following shoulder points of cell zero. Before interpolation, the minimum eigenvalues are below the displayed values even with the $2\cdot10^{-5}$ reserve. Angles indicate the exact program grid points.

$h$|Stored time|Local radius|Angle|Multiplier|Eigenvalue below
---:|---:|---:|---:|---:|---:
1|.7000624999999999|−.5|.9694758579437253|$10^7$|−1.9995
2|.6981981681236608|−.25|.9265243958829272|$5\cdot10^8$|−2.3008

**Time.** Apply R2990 with degrees 10 and 8 from R2618 on this interval. Removing the square of the difference of the two approximants leaves degree at most 18 for either correction. At the nodes the replacement costs below $.000201$ ppb as there. The angular distance bound $\pi/(2N)+10^{-6}$ gives secant factors below $2.614$ and $1.316$ respectively. Thus the two bounds follow from
$$
 2.614(10+.000201)+.000201<26.2,\qquad
 1.316(.00625+.000201)+.000201<.00870 .
$$

[Run 49001011308 source](https://github.com/Rogerhu12/math-research-public/commit/b5f2ed6bc3e0bfe09ffe7f5b23a6fd3b71cd272b) parts 2–5, [Run 49001295158 source](https://github.com/Rogerhu12/math-research-public/commit/47f0eba74239bbb967d5fdcee37cd345d63d15bd) parts 0–5, [Run 49000813154 source](https://github.com/Rogerhu12/math-research-public/commit/f4676feea5e9f7fef7fd6bd35eb29a543745030b) parts 0–9. Pinned inputs are as in R2970 and the linked construction. Report SHA-256 in order

```
25eaa72b9026bd5419ac86d041ebdca78a7714af88b2c4d7a3da6708f9c38471
139980d8016d8727d1c861ad9dc1aa5fac852c10795c357d6d8b73b7e898f71f
75e10227309221728bc3452f98f9db75616d2e9b3b32259849f86256d23a0024
9741d8258cb6ee99512d4b6403e7d7ff5043ce41fdbdeeb1b6a8561b4522b8fe
2fb460a07161af7529985d7246254226b3be3df633db64f16a834ab2b0281d1c
f06cfd14f026a184d7515a0cf4f09bf6061b5a1a29a074408ac31d3362c26ffb
0e63262ea41c8c3541e0087d23756f9a4da0d0a914fe408359d2809e9ee1ae0a
ef8f99c5e858b757827a4e695072a1bd52b16c740b3d56446c7c4725c75a0519
5a7828cb297aedaf894d75e3f8eb4a9320c4d06eb37800e828c32e67f3d1aa8c
e08bacb2bcfcdfb2e5d2d3ecec5715da528328ac77c09f6007fca3da353ded6c
0a15851a67de4671ce2997ca2e81b120d481eac89af6fba936ef9d73bdc6ffb1
26aa57692bd67f0a5b71a45f1d2af3b63e8636a63a45c6c68963eb6e4370388a
46b729cfb4c615ef5d470dfeda0e7424ed9ebf857cc47b4d5bbc79c2f4e5aa85
4134ea1780a238e174e101b493fd16e43b6f7aead41e9ac9a066cd64f70e8bc5
b6d01f06f1200bb4788ade1e125743167c742c5d513ee96b1f5688ece443b849
e6b17128523d49ae43d39d29079dbad38ba288ee73f2f9c5c57039da412b73c2
294b1ac7c2c569571a763718cc16f36d906e64e74b3847d06d4b3736e0dc4079
42304518d1b1b012b77aa26b7fdfc61dff097dc97a7c36633b3ed98d9f190eb9
169689320c76f0ea3a04598da666d111de8ac1478d2319053dde26b4da9c4d34
63c465aef8c5e79d92f9f93542a46d1f18d70627e5ee2ad9828d99849a85e5a7
```
