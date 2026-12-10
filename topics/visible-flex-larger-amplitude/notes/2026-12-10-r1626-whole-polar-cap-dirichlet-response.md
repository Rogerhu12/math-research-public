# Full Fourier polar-cap traces and their nonlinear normal response

The [R1626 theorem](../results/R1626-a-full-fourier-neighborhood-of-isometric-polar-caps-at-the-inner-latitude.md) uses the fixed R1600 metric at $X=3.5$. The [source restorer](../scripts/r1626/sources.py) and [literal map](../scripts/r1626/physical_sources.json) verify all four original full source identities. The directed runs use python-flint 0.8.0 and the sampled Cartesian comparisons use NumPy 2.2.6 and SciPy 1.15.3.

## The nine physical Fourier traces

The `actual_caps` program takes the R1622 inner-cap output `inner_dirichlet.npz` for the relevant saved word at $X=3.5$ and checks its SHA-256. The latter outputs are recoverable from the [original source chain and numerical inputs](2026-12-10-r1622-finite-polar-work-and-inner-latitude-tests.md). Here `SAVED_WORD` selects 0, 1 or 2 and `SCIENCE_INPUT` is `0`, `.16` or `.28`. Every floating Fourier coefficient is converted by its exact integer ratio before interval computation. The analytic base is the true fixed $H+\alpha D$. [Run 48606780620](https://github.com/Rogerhu12/math-research-public/actions/runs/48606780620).

| Word | Amplitude | Job | Completed cells | Output SHA-256 |
|---:|---:|---:|---:|---|
| 0 | 0 | 149367824154 | 23349 | `6170af5656c8a3722a08edd2410d8e9117126aac8b0e20b7cc3d30c71d1b1ad6` |
| 0 | .16 | 149367823917 | 33953 | `09c774e4b72c1f791e102c48aeb122b0f775ce1eb7acd3073bad7c2699ad00d9` |
| 0 | .28 | 149367824123 | 31296 | `7f49530e9439623bc3101b6f8582fad8ba4976c0803adbcce8f7a8f96d4bb7f6` |
| 1 | 0 | 149367823791 | 23421 | `3642e2ed75a317d7eb264e0f96dfb27702764cababbcc55f00e2a5675e5011cb` |
| 1 | .16 | 149367823873 | 33920 | `fa405cfeae4fbfe08ec9c73254c0f23d1dd116eb2077ff33a1452c2a3974f2b6` |
| 1 | .28 | 149367823774 | 31194 | `b84ee8e9c32cd799cf6df8eafb786c0f93e9c59f9799deb6c8607b6b91910668` |
| 2 | 0 | 149367823911 | 23389 | `af145f22b671ff6c286152d7cd6c4c5cf8aaad7ac5e664e8a703743896be308b` |
| 2 | .16 | 149367823372 | 33964 | `604aca127eea3436afcde129dc85c484444386ff0bd4601e1da4bd29ebf6b9d8` |
| 2 | .28 | 149367823834 | 31282 | `80b129ce644859f6b15c4851f1767f6b1c8703da005a3e0488bed0afa3df0d86` |

The sum of the amplitudes removed by the physical mirror projection in any one of the nine words is below $1.13\times10^{-16}$. The complete higher-mode norm bounds for the nine actual words are below $.00741$ for the gradient and $.02041$ for the raw Hessian. Every direct word passes both strict Darboux barriers including the entire pole. The outward conormal width is below $.157$.

## The full higher-harmonic neighborhoods

For `uniform_caps`, `SCIENCE_INPUT` selects one of the eight equal closed intervals dividing $0\le a\le.332$. `CONTROL_RADIUS=generous` uses the $.025,.010,.030$ bounds in the theorem and `close` uses $.004,.0075,.021$. For every amplitude cell the reported final comparison is strict on the complete material disk. The source also returns all original rejected scale pairs before each successful comparison. [Run 48607422138](https://github.com/Rogerhu12/math-research-public/actions/runs/48607422138).

| Amplitude cell | Neighborhood | Job | Accepted lower and upper scales | Output SHA-256 |
|---:|---|---:|---|---|
| 0 | close | 149370125353 | .90, 1.10 | `ba866b0af9d85d96ea999d5b8109c2cb4be253a24322ca28917eec4340b63be9` |
| 0 | generous | 149370124689 | .90, 1.10 | `9d80546be632024604bc1662501ee07d3ae2550356511edc065e8944fadcb42f` |
| 1 | close | 149370125360 | .90, 1.10 | `07e3d94a50998d0d8d9083e76ceda45353061dc1753fa66f7e478c67f0472228` |
| 1 | generous | 149370125457 | .90, 1.10 | `ba9038bc00d79b5ff607c204377be098e0975fbf48cc49335c5b81461e49d1bc` |
| 2 | close | 149370125484 | .90, 1.10 | `d5caf2140399cd8bc578269c61ebf998233ee519bafff32e8bb0a5b9cf3e8cab` |
| 2 | generous | 149370125157 | .90, 1.10 | `78079c79866e01d6379e70156daa36d1ce078c9f63ce51b1aae384c933c52290` |
| 3 | close | 149370125336 | .90, 1.10 | `b95c400894ec66734afede998d679816f1000f3eec958cbfed6f93da957bdf23` |
| 3 | generous | 149370125295 | .90, 1.10 | `30487d79a6eef78a7245137cf205b969068a49a90c7df0b2cb1ff44b726483a4` |
| 4 | close | 149370125461 | .90, 1.10 | `aab0b0f6a07ff98d3a61b64b897916b5f69de398d3fa958b88467693dcd199e8` |
| 4 | generous | 149370125349 | .85, 1.16 | `5f2fc4e777b5ed126020df5f1c5104bdc858b10a59e71f8f9a2661577fe9936f` |
| 5 | close | 149370125543 | .90, 1.10 | `c848932e898f16eca68e697726220bebfcc829df137e355c75490e4ee6cbe481` |
| 5 | generous | 149370125128 | .85, 1.16 | `0dd65951e312d4f0c12eeb489cdd29345ac32a5816a57507e836e4d3cdec9e62` |
| 6 | close | 149370125470 | .90, 1.10 | `018d172a7a33466486e888b1c2d8fd93ed20353cf9bb187991becb9ba72737e1` |
| 6 | generous | 149370125181 | .85, 1.16 | `fc17704804e55e40563c1d25620d1376ea00d4eb5862f99fdf723322725c2f0e` |
| 7 | close | 149370125467 | .90, 1.10 | `d8408aba16edc9353d63ffb291f2ea5c9c65ec1259bacdc4edb39ed8c7524a38` |
| 7 | generous | 149370125456 | .85, 1.16 | `4b4a21eade87d0d35d931bc132797ecdb0ddf6944260e23b57dfa37f86cf107a` |

## Nonlinear normal feedback into the full joining annulus

The `coupled_response` program takes the original R1619 `source.py`, `join.npz` and `cap.zip` for each saved word. It uses R1622’s exactly restored `inner_disk` as `inner.py`, the R1604 `physical_normal.py`, and the matching `inner/inner_dirichlet.npz` file. All source and data identities are checked. Set `SCIENCE_INPUT` to the saved word and `SAVED_PHASE` to `0`, `.16` or `.28`. The ring variables are actual Cartesian displacements inside $0\le x\le3.5$. Horizontal components are even at the waist and the vertical component is odd. Their boundary height feeds the nonlinear cap solve at every block. The derivative of the cap Dirichlet equation is solved for all free boundary directions at once. Its conormal response enters the joint linear solve along with the full Cartesian Gram, sampled shape and support terms. A central difference in the fourth angular mode independently tests the response matrix. Four blocks of seven trust-region steps are followed at each of two radial and angular resolutions by a fresh nonlinear disk solve and an independent normal comparison. [Run 48607983148](https://github.com/Rogerhu12/math-research-public/actions/runs/48607983148).

| Word | Amplitude | Job | Whole band Gram | Direct numerical normal gap | Whole disk residual | JSON SHA-256 | NPZ SHA-256 |
|---:|---:|---:|---:|---:|---:|---|---|
| 0 | 0 | 149372147841 | 0.0011686 | 0.00019539 | 0.000015841 | `94cb92ecf7a6898ebe8d4313eb79112e48c9b1b200503ed13bdef6c56e3b503e` | `292c9c128952868ffdb6749aa79b042a5b5c7abd37aaccf7551e9c61f7375237` |
| 0 | .16 | 149372148527 | 0.0041602 | 0.000022076 | 0.0000091290 | `e51441d2faf115e9ead7393f5487bb22f38804c7851c37cfe41607cf475a0883` | `c205003e1c8d0fa4ddf48e939e64b19cd98681bcc0e57f942ccba5c2afaa8af6` |
| 0 | .28 | 149372148792 | 0.0027027 | 0.000014529 | 0.0000097934 | `df1445d984a0bcd36296857d76d8a85bc46db1e6664d423ee91a0b4935c92e40` | `033cab92fd27df57dfb18add77636d7b284c361da911bbce55179580eec35578` |
| 1 | 0 | 149372148055 | 0.00093605 | 0.000017014 | 0.000014846 | `0134199abe56ab9c905d453e7823563dc346a7cea1664f5d3949ad7357bdb23d` | `daf3e1f0e0d33aaebdf77ce5e4b9023cc8cd362bfe283320e8edad8895207b85` |
| 1 | .16 | 149372147831 | 0.0036617 | 0.0000060833 | 0.0000099442 | `42d3e10bf5b5b19c144d58bbb043fc5cf92891a6312ebf7bc52d37e6c3cf4525` | `bb03affa7163fff7079b91ad3d08dcffef3e271425a556ab466cc8f2d42df2c4` |
| 1 | .28 | 149372147209 | 0.0042225 | 0.000014786 | 0.0000085585 | `53dbfb2fa5f5ddc3dfb640059424b360431ceb7898d586f9015445ea5f64d201` | `cbcdf1650a0f6624a0532b43507456ad0735ddceb8c90f752499118de528565f` |
| 2 | 0 | 149372147984 | 0.00092111 | 4.0535e-7 | 0.000013155 | `9ecce2584335982d755a00ccb7787f65bf943bb5d292394d602a330d06185d4d` | `fcabdb9fba7f46773f768c734b9c0b936f9915ae1ad778380aa135d6aedd1898` |
| 2 | .16 | 149372147917 | 0.0037738 | 0.000089940 | 0.000013882 | `f6ea98c93f54d99aa04d7380f7a2c8681aa54f0c99f075eb413b97a042226ccf` | `6efe70d8d9436c9bf32bc6f3c584df4287e49f549e3e31263c00b647c039c19a` |
| 2 | .28 | 149372147897 | 0.0037197 | 0.000022695 | 0.000015434 | `299bb5ca956e738409cfa0ab946974d8b9066d36f74a79b0b252ddf3ba4af143` | `764c6a00f0b4b927f55c09804c2eee7e75730951cde3b8d1e53e621fe6a75ade` |

The smallest terminal whole-wall Gram error is $.00092112$ and its directly recomputed sampled normal gap is $4.06\times10^{-7}$. The associated complete sampled cap has relative scalar residual $1.32\times10^{-5}$; this normal comparison has no rigorous error of order $10^{-7}$. No changed wall passes the one-ppm whole-surface test. The directly certified boundary words above use the original inner Fourier data. The adjusted Fourier words of these nine Cartesian solves need their own membership and true-normal checks.

## Whole radial Darboux bands from the actual adjustable disks

The `radial_band` program uses saved word 2, independently recomputes the complete free Fourier polar disk at radial/angular orders 12/10 and 16/15, and attaches the reconstructed boundary value and two radial derivatives of $\phi=|F|^2/2$ to a band on $0\le x\le3.5$. The vertical pose of the cap is free. It fits all scalar interior rows and the reflected-waist condition, with 9, 18 and 36 radial spans and separate standard and minimax weights. The second-order actual metric determines the connection of $(g-d\rho^2)/\rho^2$, where $\rho=\sqrt{2\phi}$. Development from the physical cap frame uses fourth-order Magnus steps and a separate spectral angular derivative of the resulting Cartesian positions. The original unchanged embedding calibrates this test with a sampled Gram defect below $3.54\times10^{-9}$. [Run 48611159103](https://github.com/Rogerhu12/math-research-public/actions/runs/48611159103).

Use `SCIENCE_INPUT=2`, `SAVED_PHASE=0,.16,.28` separately and `RADIAL_MODE=standard,minimax` separately. Restore `radial_band` as `d4.py`, `coupled_response` as `feedback.py`, and R1622 `inner_disk` as `inner.py`, next to the R1604 `physical_normal.py`. The word's original R1619 archive, its R1622 interior archive and its R1626 response archive occupy the working directory, `inner/` and `current/` respectively, exactly as specified in the [original workflow](https://github.com/Rogerhu12/math-research-public/blob/ae5c2505261a3ac01a99c25baf30bf4a84d06017/.github/workflows/larger-6b811939-radial-darboux-with-an-actual-free-fourier-cap.yml). These three producers and all inputs have the permanent source chains above. The independent test below uses 360 steps and 256 angular points.

| Phase | Mode | Job | World Gram | Waist plane defect | JSON SHA-256 | NPZ SHA-256 |
|---:|---|---:|---:|---:|---|---|
| .16 | minimax | 149383577981 | 0.224385 | 0.081763 | `ef9a593b481a3793157cedf058d75b1cb398f531ecf7fecb0f122813be39b7ed` | `00385b52f937aa4d01a0e72e00a4b95909ed8f3dce3ca276b90ebc20a138e21e` |
| .16 | standard | 149383578585 | 0.216005 | 0.081625 | `6d30ebe0a63562e5e8157915a4985fac6f375b9fbcd73002c9820f41ebbf88c5` | `3d463d4da4ca6f6018588c2204acac0fcf3b316c335f9a67846681839bd93a38` |
| .28 | minimax | 149383578890 | 0.505448 | 0.068877 | `be92e4521eee6490b58f71684b4a866c4bbed2cab6e31793c18023202879ddf9` | `50a6bbf229ded26e8cf4b1b608f97dfd4aa1e97a9d35c44b6ffde74cc1bd8fb4` |
| .28 | standard | 149383578577 | 0.495211 | 0.059629 | `6cbc36b19d40508cd00bbf0852d95a98c5e9816c2d734e1686e349dff82537df` | `9368908022b78fa3bc6fa8eae560c736ce7c36f6f071c03f11a3c26eebac8160` |
| 0 | minimax | 149383578768 | 0.0326739 | 0.018206 | `a9c02133e025bd94f17a59e47d223864049f35f27e46e099f848a1ef8b88b763` | `dd43f93f02c04f15253c9035c4aaeac90cf9a1bd80fe93b7f2f3c8ea2dffe5dc` |
| 0 | standard | 149383578687 | 0.0308164 | 0.014531 | `84a86aebb959638acc8dac1c37c904dd650c5e7c38173e5a21cc8d2422a5781a` | `b011d7751d2324a7b2b174e7177e17bd4333b0ca1b0d6ea78040499d91916419` |

The terminal standard case obtains a Cartesian Gram defect of $.0308164$ and a waist plane defect of $.01453$. Even its finer direct cap solve has a nonzero sampled scalar residual near $5.16\times 10^{-7}$. The remaining radial error and loss of waist closure persist under independent development. All six physical words fall short of the requested metric accuracy.
