# R1639. Closed physical conformal-radius calculations on R1600

All inputs use the original R1600 sphere, actual induced metric, two true terminal worlds and one fixed origin. The three producers are reconstructed by [restore.py](../scripts/r1639/restore.py) and [sources.json](../scripts/r1639/sources.json). In a working directory restore the desired producer as `unif.py`, copy the [R1635 material module](../scripts/r1635/d4.py) as `d4.py`, and preserve its original `prior/positive_world.npz` input, SHA-256 `5a76b949ac271943ce51af4c3ef58e1b59befc83539216830a58f272361bcb94`. The [original physical disk chain](2026-12-10-r1630-full-physical-cap-cones-and-radial-traces.md) identifies the generating program and native artifact. The numerical environment is Python 3.12, NumPy 2.2.6, SciPy 1.15.3, one BLAS/OpenMP thread, `SCIENCE_INPUT=prior` and the stated `UNIFORM_WORD`. Each phase has an independent Cartesian Gram, shape-operator, orientation and central-support check at two material resolutions. Output arrays stay with their original native artifacts.

## Complete normalized disk map

Restore `uniform`, 10182 bytes, Git `94d29af255004e32dee90de8a89ecbe70a9a9eb2`. Push `f91e03254c14dea3e946096971b74d2edd25180b`, native run **48629485760**. The words `direct` and `resolved` use scalar and Green radial/angular orders $8/5,13/8$ and $13/7,19/11$. The least-squares target is the conformal radius $a$ minus the trial $u$, after its mean is removed. Every state is represented over the entire hemisphere and reflected at the waist. The independent $40/72$ and $74/112$ position audits include the actual directional map, rather than assuming a fitted conformal scalar gives the three Gram entries. The sampled orientation is positive in both grids and all changed states fail the full target. The fine initial Cartesian control itself has error $.0060963$.

## Exact physical endpoint Green coordinates and a gradient target

Restore `anchors`, 12121 bytes, Git `74660904a68ee07ed6316534d4c5c6079438c38c`. Push `76da3059420ca042301da15d1570a1a35abb2fcd`, native run **48630674904**. Both original discrete control consumers preserve the two known physical Green coordinates $v_\pm=\operatorname{asinh}(F_{\pm,z}/|F_{\pm,h}|)$ and $\theta_\pm=\arg(F_{\pm,x}+iF_{\pm,y})$. Their interpolated angular flux is divergence-free. Subtracting it before Galerkin quadrature gives an identically zero forcing on the original exact endpoint in exact arithmetic. The angular reconstruction also adds the known angular coordinate before taking the Fourier primitive of the correction. The updated objective includes both components of $d(a-u)$ in the actual $g$-orthonormal frame. The physical initial Gram control improves to $1.64\cdot10^{-10}$ in the independent world audit. The words `anchored` and `gradient` use $9/5,16/9$ and $15/9,22/14$, with the indicated quintic radial Green spline spaces.

| $\alpha$ | Original direct Gram | Original resolved Gram | Anchored Gram | Gradient Gram | Gradient maximum curvature |
|---:|---:|---:|---:|---:|---:|
| 0.332 | 0.067140 | 0.0060963 | 1.6365e-10 | 1.6236e-10 | 2.9086 |
| 0.32 | 0.14382 | 0.016859 | 0.0050496 | 0.0055844 | 4.3137 |
| 0.28 | 0.17999 | 0.25259 | 0.019580 | 0.024549 | 8.2923 |
| 0.2 | 0.15962 | 0.27086 | 0.034430 | 0.051553 | 17.673 |
| 0.12 | 0.10968 | 0.25267 | 0.041522 | 0.064502 | 23.767 |
| 0.04 | 0.071217 | 0.063386 | 0.036312 | 0.063220 | 27.072 |
| 0 | 0.080016 | 0.017653 | 0.034361 | 0.058491 | 27.556 |

The refined gradient terminal error is concentrated at $x=.03940$. The positive sampled orientation is retained, while the terminal curvature $27.56$ lies far above the target curvature threshold for this computed world. The sampled diagnostic leaves other exact realizations open.

## Free physical waist with its fourth derivative

Restore `free_waist`, 17048 bytes, Git `5e8ec511f59aa0737fa3ae44b6e65f13a9f980fc`. Push `78e7107b4afcdd5485fefe955e188bf1354baf67`, native **48633066414**. The `short` and `broad` words use collar widths $.95,1.65$, four freely varied even angular cuff modes and actual fourth-order meridional data. Their scalar and Green orders are $11/6,16/9$ and $15/8,22/13$. Both are configured for the seven phases in the table and both terminate before the first changed fit: at $\alpha=.32$ the zero-control initial trial violates the bound $1-|du|_g^2>.002$. The caught warm-start error and uncaught zero-start error refer to the same initial controls at that phase. No fit of the free coefficients or later phases was completed. The true initial Cartesian fine-grid errors were $1.637\cdot10^{-10}$ and $1.543\cdot10^{-10}$, respectively. This guard only tests those initial trial fields. Job 149461912973 retained archive 16449741539 (2480 bytes, SHA-256 `b3570bab8305d417536cde9f55976571e7a4f57d83e53bc78598e6dcecf45598`); job 149461911693 retained archive 16450801233 (3638 bytes, SHA-256 `eda4d23c3692ed58d5a9e46f4294b5cd969ca924662d1bb7a31e6e37c6352232`). The two job failures occurred before the per-file digest command. The archived arrays are the original initial-phase checkpoints.

## Original output identities

| Native job | JSON SHA-256 | NPZ SHA-256 |
|---|---|---|
| 149449182483 | `a6f021cc7b0a2b99c6eb57ae411202c62edb803f99dc32642dd0871fe4d8f568` | `c8e11e833aaf9f8ef58964e232ffce62599f30b77f3d5243a38030b9f634eb88` |
| 149449183194 | `f0c2272fac13daee4ec0575699101ce4e7bf702c1706e26ccc25d1ec8227225c` | `aa47ee5c23b7a8b71e95d6c20cdd3b0328686337418762d4cc8586a66245ca64` |
| 149453445717 | `24e2ae456ec25c4d3c3c6acf53729c937d4bee822d2b94391d514a4809ec835b` | `b046ceb38a451ed490a4a2cc076c0d8b2a915d5037e94b22ff86cb835b7ad2b3` |
| 149453446570 | `cc163b6e60bc82a46a5df2ba01bca70a29f398e40f4a98b38aa027257ea43088` | `3aa0da0bb551858da83abe7480c811e82d56c2ebc10307e417cc5b2de435f597` |
