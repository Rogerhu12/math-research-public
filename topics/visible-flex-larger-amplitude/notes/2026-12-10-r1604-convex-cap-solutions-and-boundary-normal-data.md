# Finite isometric polar disks on the frozen R1600 sphere

The [proof and interface formulas](../results/R1604-four-finite-isometric-polar-caps-and-a-scalar-normal-interface.md) apply to the full original R1600 material metric. Each source below gives all physical coefficients, partitions, guards and output conventions. Each directed computation checks finiteness before recording a bound. Job numbers identify the individual native Actions executions. Hashes identify the output JSON bytes. The runs used Python with python-flint for directed bounds and NumPy/SciPy for the finite disk solves.

## First height barriers

[Literal source](../scripts/r1604/first_barriers.py), Git blob `20a213445195c5ba22c56161ce76e12440b98123`. [Actions run 48572101295](https://github.com/Rogerhu12/math-research-public/actions/runs/48572101295).

The integer input is $4X$. The prescribed barrier signs are those of this first test.

| Input | Job | Final guard or certificate | Output SHA-256 |
|---|---:|---|---|
| 6 | 149242607135 | positive disk graph | `6eeadd1b0a0a9ef3ee24711b60821de09ef662e781b2b0330aaa4565ffec3f03` |
| 7 | 149242607121 | positive disk graph | `ac726a46a4a254cc968b1d2287ef9f00722610baaf29414cbc3b863a12ce29c4` |
| 8 | 149242607046 | positive disk graph | `94f22e48e636924a135883b707c88967ae52dd6db9fd4a9dfd3378dd19e94808` |
| 9 | 149242607285 | positive disk graph | `8baec9d619a3e4c2b2bed8c7a33de6cdb1fd21c2324adbb0ac0f100fc7700853` |
| 10 | 149242607247 | positive disk graph | `3fb49f9f0b9811b8882a7f030896f9b5526fbe87641f124d24b8180a58a4d3fd` |
| 12 | 149242606759 | height subsolution sign | `f27c205f2d761b57a38180e07f751bf6fc3e2c189c4e011ca682bfaa6513e4dc` |
| 16 | 149242607226 | whole cap, 28466 boxes | `668835a79bb0b4b43eedc31a57cb9a5319a7e40d75ee88ffe3eb9d373f7020ce` |

## Radially corrected barrier

[Literal source](../scripts/r1604/radial_barriers.py), Git blob `cfec133baa7132c45295da42766aada96001cbee`. [Actions run 48573028402](https://github.com/Rogerhu12/math-research-public/actions/runs/48573028402).

The first integer is $8X$ and the second is 1,000 times the coefficient of the radial correction. All eight original words return at the boundary radial-Hessian guard.

| Input | Job | Final guard or certificate | Output SHA-256 |
|---|---:|---|---|
| 22_80 | 149245947961 | radial Hess | `25ee24a3d4eeac3396c5e533bc0d1fe5f33dd5bbd7d9ec8d51ab2910aef16ea3` |
| 22_200 | 149245947891 | radial Hess | `e9fe39f96f69762ccb811a6fae570a52a01eecf7fe57e92a5e2b811e089cadc3` |
| 22_450 | 149245947176 | radial Hess | `b6ac209197794e3d2299eb84b56a154ff033d8ad176f592d3e4ceac07b07fc37` |
| 24_80 | 149245948082 | radial Hess | `ea2b17932fb368572b360f221f153bbec0de6fc7919e568988c7717404735b36` |
| 24_200 | 149245947991 | radial Hess | `16db658865afd073fb17aeba93130d4a1ac784fdff0aced4800177c9be352e1e` |
| 24_450 | 149245948092 | radial Hess | `86da9d75dc1b00eb780cb59648e8d5d79df37f9a39988016ad3dd543200f6700` |
| 26_80 | 149245948046 | radial Hess | `4034cc97091600f9a9a3867a6ad64dc294aea8be6bc61600fe6f32faa04de53b` |
| 28_80 | 149245947966 | radial Hess | `4144490472a0d13abee20f979c25309d87c293262a17b3c3d07a37b11cab7ea2` |

## Polarized height barriers

[Literal source](../scripts/r1604/polarized.py), Git blob `3353d8fd4dbfa5eca187c2e666aabf6c8bbe4646`. [Actions run 48573761730](https://github.com/Rogerhu12/math-research-public/actions/runs/48573761730).

The integer input is $8X$. Successful bounds cover the pole and every latitude, angle and boundary parameter. An unresolved interval leaves that cut uncertified by this calculation.

| Input | Job | Final guard or certificate | Output SHA-256 |
|---|---:|---|---|
| 20 | 149248562266 | radius graph | `414acb072bd6080bc88157ae6d76db133bea0faf48b617a88492eb578569658b` |
| 22 | 149248562197 | unresolved sign or ratio | `5728ad9d316f66f083d5f21c1cd02cdf529a016f54b4d35fcf9890db7ac2ffba` |
| 24 | 149248561569 | whole cap, 249235 boxes | `d8afb7e4e7772f6a2e67a1b4f97399e1f9dcb55a1a190ef6e60d6eefb99855ed` |
| 26 | 149248562525 | whole cap, 195677 boxes | `9857389f0fca5c2967b24e0d4148dca5c1e91c7a639c6daed7b103ae6d56522e` |
| 28 | 149248562251 | whole cap, 173984 boxes | `15302bc72f3ed0f3e305ed53f2c4793a92ff166c09686ccbfe8df162a6e08442` |
| 32 | 149248562289 | whole cap, 158618 boxes | `3b415a9e0b79bc81d809697039725649079e92f7414c63f82153912c94e95040` |

## Nonlinear scalar heights and numerical boundary normals

[Literal disk solver](../scripts/r1604/physical_normal.py), Git blob `4dc1019c9a4cf98053adc628f9a6421a2b07c03c`. [Actions run 48572760571](https://github.com/Rogerhu12/math-research-public/actions/runs/48572760571).

Both physical cuts $X=3,4$ use all eight original parameters $.332,.331,.32,.28,.24,.16,.08,0$ on each of the four $(n,m,n_r,n_q)$ grids $(3,3,17,48)$, $(5,5,24,64)$, $(7,7,32,96)$ and $(9,9,38,112)$. Each solve uses at most 60 least-squares evaluations. The residual and normal were evaluated on an independent shifted radial and angular grid, including the material boundary. The final column below is the SHA-256 of the full original output including the coefficients at all grids and parameters.

| Cut | Job | Terminal held-out scalar residual, successive grids | Final terminal sampled inward normal | Output SHA-256 |
|---:|---:|---|---|---|
| 3 | 149244978111 | 4.59440e-2, 3.67181e-2, 2.60802e-2, 1.65207e-2 | $[-0.96316652,-0.95444294]$ | `93d92d2086b0f64b4e01ced48522b0a36d5d942b8f9b1e7653e36b02935dc0d0` |
| 4 | 149244978569 | 1.67057e-3, 1.31593e-4, 1.18573e-5, 8.85395e-7 | $[-0.56611730,-0.56307928]$ | `0944f307262a81dc0f7d37e9eea79116b2919a82f340873f5117705b08e05db0` |

The scalar residual compares the Darboux determinant with the prescribed curvature. The numerical normal intervals give boundary data for prospective joins. The four rigorously enclosed cap families and their certified normal brackets follow from the polarized barriers. The two intervening annuli of the closed movie still require solutions for the common metric.
