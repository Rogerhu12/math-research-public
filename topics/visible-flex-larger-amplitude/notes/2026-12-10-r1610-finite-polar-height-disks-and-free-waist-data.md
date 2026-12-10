# Finite polar-height disks and the free-waist normal data

All physical inputs use the frozen R1600 sphere and its full unchanged metric. The [theorem](../results/R1610-a-disk-of-finite-polar-cap-isometries-and-uniform-spatial-interface-bounds.md) specifies which cap interfaces are rigorous. The native source bytes of the four interval calculations are recovered exactly from the checked R1604/R1606 common kernels by the [source runner](../scripts/r1610/physical_sources.py) and its [literal difference map](../scripts/r1610/physical_sources.json). Run `python physical_sources.py --verify` to verify every full Git identity. Set `SCIENCE_INPUT` to a row's input and invoke the named source. `--emit PATH` writes the original full source. The normal-interval task uses the [seven fixed rational words](../scripts/r1610/normal-words.json) by default. Its `--native-fit` option instead reproduces the original selector using R1604 artifact 16417858903. Interval computations use python-flint 0.8.0.

## Joint amplitude families

For the `two_parameter_caps` source (Git blob `5905801acf682475c324abb2bfaed9e42035bd30`, 13199 bytes) the first input integer is $8X$ and the second is the radius of the complete $(a,b_1)$ disk. The directed calculation tests the whole material disk, including the polar tail. It tests every orientation of every permitted boundary amplitude. The proof explains how convexity and concavity reduce the two boundary checks to the outer amplitude circle. [Original run 48582281121](https://github.com/Rogerhu12/math-research-public/actions/runs/48582281121).

| Input | Job | Physical scope | Output SHA-256 |
|---|---:|---|---|
| 26_.20 | 149279004519 | Entire two-parameter disk | `37ba23b96a4b5f76b483bf0ac905f8373065005a168be16406c2a744a5243e16` |
| 32_.332 | 149279005084 | Entire two-parameter disk | `d3f16814af15a58f31148efaabfe58ae3fc7c28eeff784cb11b782d4103148fc` |
| 28_.332 | 149279005118 | Entire two-parameter disk | `7b9bdba14d6ceac37d3b85a80c0391bb9e0627ec25f5b8267f166142710e8c05` |

The earlier `diagonal_caps` source (Git blob `41c9a777d3e6ff7379960631686d3a457945622b`, 12402 bytes) tested the exact one-dimensional subfamily of signed diagonal heights. Each permitted amplitude ranges continuously from minus to plus the given maximum. The $X=3$, $.12$ case stops at its finite-barrier convexity guard. That guard does not exclude other comparisons on the same material disk. [Original run 48580933233](https://github.com/Rogerhu12/math-research-public/actions/runs/48580933233).

| Input | Job | Result | Output SHA-256 |
|---|---:|---|---|
| 28_.332 | 149274161231 | Entire diagonal interval | `df053352f7a782a917551ca3d7f37db3fb30156d846b86d1934bd7b75b647b58` |
| 28_.20 | 149274161525 | Entire diagonal interval | `11a6a399d46b698113ad058c83600557aa26cc8a4ecca0391dcc8909e11b8036` |
| 26_.20 | 149274161547 | Entire diagonal interval | `1371b3941b1a710d1edbb5f5647dc3b10db9eeb5369b6acb8b6f0d9492e71fcc` |
| 32_.20 | 149274161554 | Entire diagonal interval | `21e0320c214c593a6c832795c12ae8f6607bc1bee6daf3c78185a8dfaa0ed71e` |
| 32_.332 | 149274161636 | Entire diagonal interval | `1012cba53af0c25af546432757a972ffc6407e8f810179b63f2bdeb8f1fbc08c` |
| 24_.12 | 149274161938 | Convexity guard unresolved | `8746cd2dd4dbeaed1c6a65828b48ae5832469244173585c82b682e67dd1dbb13` |

## Complete original cosine-family normal

Source `all_time_normals`, Git blob `4b6bf919caffa49c9fe7f1dc0026918f3dfda814`, 14529 bytes. [Original run 48579586715](https://github.com/Rogerhu12/math-research-public/actions/runs/48579586715). The input is the pair of actual amplitudes joined linearly in rational polynomial coefficients. The final cap remains the unique exact nonlinear solution. At each node except $.332$ the 35 original rational numbers came from the R1604 output `0944f307262a81dc0f7d37e9eea79116b2919a82f340873f5117705b08e05db0` by the exact R1606 selection. The end uses the $.331$ input again; its polynomial is multiplied by a factor that vanishes at $.332$. The physical input hashes below are the compact individual word serializations printed in each original run. The single retained input map also supplies each directly.

| Input | Job | Result SHA-256 | Two input SHA-256 values |
|---|---:|---|---|
| 0_.08 | 149269325177 | `81975aa5a8e681606fe9a23dcfc95c90ae64dcaa02d6f73c61f30bed40bb2488` | `be7e499871f74912ddcc95e84b7139c23703bc6bd65ab1dc7b88a398ba203721`, `fad0c30654578ffacc7d462e9ac891d446224d425de51ce0ad08891b973d762e` |
| .24_.28 | 149269325797 | `ae9d7fe1b7c8af7f1b35780b5293cde88b0d4d9e95aed30d2db76a575f86d12b` | `3f13f89daac35979d627fc29a9df206e90d19bb49c5b4d01ba05a3911c413062`, `191ad92ae592e3ed489190c0f6d45df5bd83645a71db243a789361a69daeee10` |
| .28_.32 | 149269325844 | `d766d9761b535aad5c2c7b590f9ebde75af9f9f24ea812d7f4c46ddb1365a30d` | `191ad92ae592e3ed489190c0f6d45df5bd83645a71db243a789361a69daeee10`, `31953b446009b01eb3b1cc846c7d98364f4860977f3d7c2883f470abbe111705` |
| .16_.24 | 149269325905 | `5829a04e774a06bc936bf936d8b1f36a606bd508bf4de1377134881c5dc275d5` | `fcc7f8ffa3ae701358774ca3d4e94e5f367654230bbb966f54b46f0c6a1086df`, `3f13f89daac35979d627fc29a9df206e90d19bb49c5b4d01ba05a3911c413062` |
| .331_.332 | 149269325952 | `b9e5de653d248e880824b0f1cb55ec179e4ba03aa25acd2063970d95ddbc2260` | `74a1f817f19f7aee013ce260e2292fca6e324dd128da982e9a69e29ae2a2a9d1` |
| .32_.331 | 149269326024 | `99a5317b9425f7db22b8cfb6d35ffa3104d335b9e97740f2777fec2bad6ca8fa` | `31953b446009b01eb3b1cc846c7d98364f4860977f3d7c2883f470abbe111705`, `74a1f817f19f7aee013ce260e2292fca6e324dd128da982e9a69e29ae2a2a9d1` |
| .08_.16 | 149269326049 | `65406e8d735a384909ef8a2ee9fb1719495ac4f7b876add8162cd7175f587ba9` | `be7e499871f74912ddcc95e84b7139c23703bc6bd65ab1dc7b88a398ba203721`, `fcc7f8ffa3ae701358774ca3d4e94e5f367654230bbb966f54b46f0c6a1086df` |

## Three-mark interface test

Source `radial_seam`, Git blob `14c4562dca66e5e594128d064626a3c2e6dc8195`, 8236 bytes; [run 48580326525](https://github.com/Rogerhu12/math-research-public/actions/runs/48580326525). The input equals $8X$. All five marks $q=j\pi/16$ ($0\le j\le4$) and all ten triples were evaluated. The first three marks already yield strict separation on every cut. Each output is `rim_jet.json`.

| Input | Job | Output SHA-256 |
|---|---:|---|
| 28 | 149271972017 | `44f741e680cc321196f34e9e2a6dd549cce0c65c9165b3b66281dc69de3ed740` |
| 26 | 149271972354 | `7e50821a53c525eb7f06dfffa3a202f4fd1029d5502cf4bed10fc9ccaa13e61a` |
| 32 | 149271972695 | `1407c22309742baa7c3463157d4c4f6bdb71acf18bde3ab4f93284d0f7852301` |
| 24 | 149271972699 | `37f26d9f8205db8ef8095382f3cc2238634ae84c03e6480c246c4b5bf3e56dba` |

## Inward developments with a free geometric waist

[Inward solver](../scripts/r1610/inward_caps.py), Git blob `003c79ca6076d145af86a5ec7965bfa3496e23d2`, 5483 bytes, imports the R1600 `cap_transport.py` (df0ac1659438b7f4463295d52cfaddfa0ca21eb8) and R1604 `physical_normal.py` (4dc1019c9a4cf98053adc628f9a6421a2b07c03c). For standalone use add those directories to `PYTHONPATH`. The R1604 native cap outputs, their job/artifact identifiers, exact input hashes, highest grid and all eight amplitudes are in the [R1604 record](2026-12-10-r1604-convex-cap-solutions-and-boundary-normal-data.md). The original inward calculation reads those outputs under `RUNNER_TEMP/polar-seed/3` and `/4`. The same R1604 source and parameter grids reproduce the inputs. NumPy 2.2.6 and SciPy 1.15.3 were used. [Run 48583024407](https://github.com/Rogerhu12/math-research-public/actions/runs/48583024407).

The fitted boundary $n=w_\nu$ and its full angular derivative initialize $\mathrm{II}_{ss}=(\kappa_g n-w_{ss})/Z$ and $\mathrm{II}_{s\nu}=-(n_s+\kappa_g w_s)/Z$ in the R1606 orientation. The program develops inward with a Fourier-projected fixed-metric Gauss–Codazzi system. The original endpoint is independently matched to the known exact shape before using its unperturbed tensor as a control. The initial and terminal amplitudes reach $x=0$ at all six cut/degree choices. At the terminal constant-height cut the mixed waist component is large; a reflected smooth join is unavailable from these trials. Every intermediate amplitude runs to the free waist or an original geometric guard. The listed eight locations in each row are in amplitude order $.332,.331,.32,.28,.24,.16,.08,0$. A positive stopping location denotes the physical curvature guard at 4.2. These are finite computational developments with a prescribed fitted cap seed.

| Cut and degree | Job | Last $x$ in the eight actual states | Terminal maximum mixed component | Output SHA-256 |
|---|---:|---|---:|---|
| 4_16 | 149281701564 | 0, 0, 0, 0.41430, 0.47364, 0.17666, 0, 0 | 0.236909 | `4b666bd774be9e5d26cb64f091daf45dfb0efa647298b2973ce81f2600bcb2ee` |
| 4_32 | 149281702189 | 0, 2.04567, 2.10856, 2.04463, 1.92973, 1.81326, 0.31440, 0 | 0.272171 | `4dcbc412f86f0f83755802d904ce796c0e034e2dcdf0784cce5a25278d98525f` |
| 3_8 | 149281702286 | 0, 0.69950, 1.97296, 1.58781, 0.38037, 0, 0, 0 | 0.234285 | `643c3ad5b83190ff54d4480d6778096260bec9867d8bca0e6f0991fdd5d8e9db` |
| 4_8 | 149281702321 | 0, 0, 0, 0.56256, 0.46112, 0.16657, 0, 0 | 0.206529 | `76620063501f24c645363aa6cf1af674888afa15fc87f59954397eca49e9ecf0` |
| 3_16 | 149281702422 | 0, 2.11317, 2.37776, 2.15149, 0.40833, 0, 0, 0 | 0.248424 | `85c2b0a3b4c1524b063694b4cbf755d2525ca29c65438a75bc9fc132ffe8002b` |
| 3_32 | 149281702520 | 0, 2.37784, 2.49836, 2.23221, 0.38080, 0, 0, 0 | 0.262132 | `0226a79193e2bc66e89a399378566767d94d3cdd60426bfa64a06a075f21a766` |

If an exact development reaches the original material waist with zero mixed component, its inward material conormal is a constant spatial vector there: its derivative along the waist vanishes because the waist is geodesic and the mixed shape component is zero. The complete waist curve then lies in a plane orthogonal to this vector. This explains the free-waist matching diagnostic. The nonzero numerical mixed components above do not certify a closed surface or exclude other cap-boundary choices.
