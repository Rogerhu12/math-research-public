# Steered sections, terminal normal tests and the four-centre certificate

See [R1675](../results/R1675-four-steered-normal-sections-exclude-the-short-straight-entrance.md). Only the corner bound from selector 3 of the first program and the analytical four-centre argument are needed for the main contradiction, in addition to the elementary comparison for tangent steps proved in R1673. In particular the conclusion does not require fitting a mesh, estimating a derivative from a sample, or asserting that a nonlinear program has attained its minimum.

## Four different tests on the physical aperture

1. The [corner program](../scripts/r1675/corners.py) takes the exact four normal-section boxes. The residual quadratic upper bound is described in the proof. It checks the full signed corner product even when incompatible with a continuation. This gave the five strict inequalities. At length $1.04$ the alternating box upper bound over $.75\le\theta\le.85$ was still $2.02919149$ rounded, against $1.994$. Lengths above $1.04$ are auxiliary geometry tests with a separate distance hypothesis, outside the far-distance input used for the theorem.
2. Section takes the R1673 quadratic test and restricts each displacement to a steered section, using a squared cone with angular radius $.025$ and coordinate rounding allowance. It covers $0\le\theta\le1.05$ in 21 intervals. For $s=1.04$, $\kappa=.54$ the box $.800\le\theta\le.850$ gave the six upper estimates $1.9088443,1.9783099,1.9757292,2.0256646,1.9337266,1.8029054$ rounded. Thus that route also left the alternating case.
3. Lift adds the actual terminal normals at two selected vertices and a common sine and cosine. In the local convention $N$ from R1675 and corresponding end normal $U$, write $Y=X-P$. It requires $\|Y\pm(U+N)\|^2\ge4$ and the two tests at each normal. For two incident directions $v,w$ with a sign absorbed so $\gamma=v\cdot w\ge0$, the charge $2-(U\cdot v)^2-(U\cdot w)^2$ is at least both $1-\gamma$ and $1+\gamma-|U\cdot(v+w)|$. The second follows by bounding the squared sum by twice its absolute value and the squared difference by $2-2\gamma$. The two possible signs of the sum are separate tests. This accounted for the two endpoint balls along each ray independently. It allowed the alternating case. For example with the positive vertices lifted on $.80\le\theta\le.90$ one upper estimate remained $2.0619212$ rounded.
4. Pair keeps the sign of each of two actual normal displacements and divides each pair of normal projections into equal signs in either orientation, or opposite signs. Equal signs imply charge at least $2-|U\cdot(v+w)|$ by squaring numbers in $[0,1]$. Opposite signs imply charge at least one, because $v\cdot w\ge0$ requires the two transverse components to compensate the negative product. Squaring that necessary condition proves the claim. The centre-angle projection $b$ on the physical normal line lies between zero and the appropriate signed endpoint of the projection interval. Each tested subcase has its own certificate. At selector 8, with both tested displacements positive in the alternating case and both pairs of projections negative, the resulting upper estimate $2.0025464$ rounded was still above the allowed $1.994$. No unproved prescription on these signs is used in R1675.

The decisive additional condition came from placing the **four end balls together** and bounding the energy in their differences around the cycle. The independent matrix tests are documented to distinguish their tested domains from the theorem.

## Inputs and outputs

Use Ubuntu, Python 3.12, one OpenBLAS and one OpenMP thread. The [source reconstruction](../scripts/r1675/probes.py) reuses exact lines of the R1673 source in this same tree. Its output for each program is digest checked. The selector is the variable RAY_ANGLE. A rounding solver can give a different choice of multipliers. Every candidate bound is verified separately after quantization.

```bash
python -m pip install --only-binary=:all: python-flint==0.8.0 numpy==2.2.6 scipy==1.15.3 cvxpy==1.6.5 clarabel==0.10.0 scs==3.2.7.post2 osqp==1.0.4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
RAY_ANGLE=3 python -u scripts/r1675/corners.py
python scripts/r1675/probes.py Section /tmp/steered.py
RAY_ANGLE=8 python -u /tmp/steered.py
python -u scripts/r1675/bounds.py
```

Use selectors 0 through 9 for the corners, and 0 through 10 each for Section, Lift and Pair. Replace Section in the reconstruction command as needed. Use separate directories for the untracked outputs. The [scalar checks](../scripts/r1675/bounds.py) take no parameters. Every scalar check passed. The largest of the seven vertex bounds before upward rounding was $392746367239/90625000000$. The following SHA-256 digests include all original budgets.

### Box

Native run 48665355058. Source SHA-256 `36a5025019b806d3a260cc9dab3aee7911b96ea2bed0a0422fb835c9cbb477a8`.

| Selector | boxes.json SHA-256 |
|---|---|
| 0 | `d2c0b5958fa7089b5417416943b811bc7ab1061c2ad9953f1971e26ea7fce26d` |
| 1 | `3b2889c5135e31af0f73aff4ca122908f74e93feffe2842a5d454e16635b9d0a` |
| 2 | `50c4e7af28677bd206cf03f463c197d432231804a9e4a361d488058619fafd61` |
| 3 | `8c5e7619b1b59b1b2c1e53c78057c601e65967ba6e9468034343c5640b843266` |
| 4 | `0ebc00ee41830329fbaaa48cbcc029b66babc575e280c787ef56f16630bf7c94` |
| 5 | `031e4eaef27a60dcb6ac6e18938b5290d296bf9e414459f3d35f76605f0fcb45` |
| 6 | `b57aa70be5d6dae2a3789d5e93b4353a3a854db268450cc138ce066124f4e602` |
| 7 | `46b2ad919840580afd05790d8966940ef85ac308c64b5b2e999bb468aff0548f` |
| 8 | `4d07bd0d493bc60cb07e325fe8a1158dcb44406ac1f88de4d6bfbfc82bd476f6` |
| 9 | `46c96e252c94796906ec8f9afe2463850c2622f579ce8a3f92c5c56fbfd339c0` |

### Section

Native run 48664922153. Source SHA-256 `e2e79572c1eb3c15489dae40fa61bc5d722dcbdfce4b2f4511e9dfa2cf0a62de`.

| Selector | cert.json SHA-256 |
|---|---|
| 0 | `07e5128409e48b479ce699ca6c26ae0439096575dd7d7bbf6278aa5129c366d8` |
| 1 | `179f7ff1774f475893a2c39673231f710ca7acda542005fc784d8f46b30575e0` |
| 2 | `4854755b30b5d52b7184a6480f93c9c19391e817b432e64d31729331c9307818` |
| 3 | `f068decedce5fa94cb681b2db991708af9b15795c64a99335e4f6bcb7eafe326` |
| 4 | `41f9673653a19892c3b124da7572bf64fecd94c062c2449aed1e050564fbf700` |
| 5 | `06ea410f3b63cd8ab397089e3529e40b4d6d859ffe30443a4d63ed3233449d7a` |
| 6 | `8fc801a9d743a76109b3eb55d28cb060f51c7ecfcc30abfaa11c4ef218ab08a1` |
| 7 | `ddd91498b70e3d7b484122ce02cdfe61676c22d893146241f5a5fd4ddde39481` |
| 8 | `098cad34a4f266d9f0b7a3d7e08771ef3a1823992e043bc3c0be5c20cf1a8f82` |
| 9 | `5885b98327c6c1f47f7cea338023001e03039a87e9ab4b327084960e56f283c8` |
| 10 | `5fd682153119fe38d66ca20a663de2ebc0e1084e6c1f7c460b30c941a6c5a0c9` |

### Lift

Native run 48665929600. Source SHA-256 `276ac333552e4be49b52dd6bd943ae94b59ac67e8e99ce9f8370ba93c09e5292`.

| Selector | cert.json SHA-256 |
|---|---|
| 0 | `af4ee57a5fb217c5e43def1d945f3998306bb95f0c4ba11bf5595831849c95fa` |
| 1 | `53e32b72e3080274c00c9f9b439c60ad93d7ce70a26a707a58d571b8f187aa58` |
| 2 | `1dd7d2d130c5477a54b327d3f668a57bda18004a0c14e647bbddc5de1c41a430` |
| 3 | `fb40e71d0de2e34b000d54169819064ed241ed92113ac8363c941666b87f07e3` |
| 4 | `bad57305ba0ff9c75faed1c3a6c13a5379d5c6d50dda879ecec85f30f5becce9` |
| 5 | `c94f5c7c77b267f680ccb13486f2eb1b82547acce67248d84d2929c4fae51c5d` |
| 6 | `3939df015731cc1e1568e585c8de4cd5d6ca97fafa4342c7d0f1ad155db0d50d` |
| 7 | `162ea9d4a21f0f6352db1faa60e2d6c3304231aa51c0f4f633a0d21e254c359b` |
| 8 | `59f5207e073246226d8143290f66cf5f49752b266fa63ac680a7f4962fc7ccdd` |
| 9 | `bab6eb08a5fc7eb93ca471f189d14e159764a4b7a4da3346f4afcf65c93da7a3` |
| 10 | `b1102451c21101a338d1e182a95dffb408de482e86092b48dd06a9a7ee4f3e0c` |

### Pair

Native run 48666320013. Source SHA-256 `afcad21ec37a509bea8d759ac7380d07add2fc89c71fec5ff54b4f6acb085190`.

| Selector | cert.json SHA-256 |
|---|---|
| 0 | `948e29fd4d7fabf842b8a4b08fe69026bf0d7041cda96859f569af8f9a512c42` |
| 1 | `7cdeafa1100bb1e93dad7416b87b7248f43cb98c83a6848bfe3f8d4393cbe83a` |
| 2 | `060311750222c197d43c42a82b6d1f9fe4e1168f51af149e368c6f3a95bad67c` |
| 3 | `03f50cb7d50857dc07fa6e1ec78147b7e2be908236403bea8e4d43cbddb4cc22` |
| 4 | `6829d7652df5487a4e83f1cdfca0994f45e1a085efa2235b8a341797a70a396c` |
| 5 | `917aef922501956f846c74a8144a4e3ff51db63af027d216af412933144e6c60` |
| 6 | `ee1da8e8065ef773ee917d09be9b6d8e9190dd7d6d7ae239ead02cfa75e223d1` |
| 7 | `8d152d33b8f125ec4ceef2d3ee664bb31f27c6a826be5e800ba0c5f88a32c7f3` |
| 8 | `2eb52f0e77a1b8fcb02cfb7e0a925a8d331ac5852bc6c1eb03e98861b71ad7e7` |
| 9 | `80ed440ae34d07274b7cdca9c76b1e38e562588bf24bbedcf4a5f933498501c5` |
| 10 | `d25546f67e4989e435528f45cfea41819a1cfa25c954e62a680ed28edca863ce` |

### Four-centre inequalities

Native run 48673421065. Source SHA-256 `2aba0306457bfb0e920fec65a1d693abb566d32cc18a88a412b21edf1b4c74bc`.

| Selector | bounds.json SHA-256 |
|---|---|
| 0 | `31aa5cff896a5b9b9686ed80466db50f37efb7e841145f52728528b8f46d4e51` |
