# Physical meridians and full-time metric calculations for R1607

[R1607](../results/R1607-two-macroscopic-quarter-screw-torus-families.md) distinguishes its two physical inputs. The earlier embedded thin return uses the R1591 hard strip throughout. Only the broad input below has the directed estimates for the new Frenet curve and the broad initial image.

## Physical inputs and results

1. Two complete R1602-type saddle spheres used shared smooth cubic time controls, seven training times and 17 independent evaluation times. Words 0 and 1 gave initial diameters 1.98829 and 1.97526. Their terminal Gram errors were 1.04497 and 1.05514, and their terminal sampled normal-chord radii were .12387 and .09933.
2. Three original-band nonrigid meridian tori, words 0 through 2, were evaluated at 13 times. The outward word 1 gave terminal Gram error .919013 and sampled normal-chord radius .160665. The two inward configurations gave terminal errors above 536 and 631. Their regularized initial Gram comparisons used an explicit denominator floor .035, so those nonzero initial diagnostics cannot measure a discrepancy between a map and its own metric. The next geometry uses the unregularized initial position derivatives.
3. The changed-curvature three-word search first stopped during compilation. Numba 0.61.2 rejected the scalar NumPy clip before the first physical row of any word. The subsequent scalar min/max implementation completed the 512 proposed inputs per word, with 447, 319 and 511 valid coarse trajectories and 8, 7 and 8 fine trajectories. Word 2 attained sampled material ratio .22508047 and focal product 12.0633. Its normal-chord radius alone was .250894. Taking both focal and normal-chord constraints gives radius/initial diameter about .08290. The two source packages are byte-identical after the single literal replacement in the serialized working JSON, from `c=max(.6,min(3.15,b-y*(b-a)/(y-x)));` to `c=np.clip(b-y*(b-a)/(y-x),.6,3.15);` to reconstruct the original failed input. Preserve the original bytes including trailing newline conventions; the reconstructed blob is `c37590112a8f4a89808c023381eba68b2af1fe76`.
4. The four turning-density words 0 through 3 use the given seeds, 18 generations of 48 candidate proposals, four search times and 13 final times, each evaluated on 100 by 112 angular and radial nodes. Their best final material ratios were .23313242, .27635227, .20980503, .23597150. The corresponding minima over the focal and ordered normal-chord radius tests, divided by the initial diameter, were .09762193, .09732501, .10279275 and .09687180. The respective maximum Gram errors were 4.23824, 2.70806, 2.28637 and 4.80310. These are sampled diagnostics.
5. Freeze the first final row of turning-density word 2. Its parameter order is `[T,pt,b6,dp,a,b,c2,p,off,jit,R0,g,as,e,m,u4,p4,kc,a2,d]`. The physical parameters are the binary64 reals represented by the following round-tripping decimal literals.

```json
[1.6352470111022877,0.914222060971791,-0.2320870607474939,-0.15341138918710653,0.9878768741037031,1.0405746525377746,0.0279666884158205,5.212008817013445,2.855208641428336,0.19998150013571186,0.34487165696918964,-0.0806102210681115,-0.034286973109827784,0.04939262481508607,6,0.005236458234369279,-0.5585982496875705,-0.03414464955079331,0.027617311787509837,0.012]
```

The selected material indices are radial 70/112 and angular 95/100 on domains of respective periods 2 and $2\pi$. Its sampled initial diameter was 2.95712091, marked displacement .62041884, and minimum focal/normal-chord radius .30397058. The 128-bit directed calculation takes this one literal input. Its words 0 and 1 treat the continuous root and the actual endpoint orbits. Its words 2 through 5 cover the entire initial image, with a separate assembler using all four original partial supports. The original interval and integer bounds give displacement $>.61961483$ and $D_0<3.035275$. They do not certify a broad-body normal tube or full metric.

## Reproducing the numerical fields

Read each JSON package, install its `files` by their given relative names, and recursively install the packages named in its `parents` fields as separate literal Python files in the same working directory. The older parent of the saddle-ring package is in scripts/r1602. The original-band parents are already in the R1524–R1530 source chain. The other dependencies are the new packages below. Use NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0. The first two groups also used CPU JAX 0.5.3; the remaining groups used Numba 0.61.2. Create the runtime directory before running each driver. Each driver's integer argument selects its word. The final assembler consumes the four support files with their original part indices.

### cwRing

[Literal source package](../scripts/r1607/continuous-time-saddle-rings.json). Scientific run 48572579970, source `c76d1510a42fd4a9edd6f42d73d97021f4a4b9e1`. The uncommitted complete numerical record has 17379 bytes, Git blob `da1e2c4cdfc2501d34ba7ddc427150a6f77df564`, SHA-256 `c82a64866f74d97cc4b4a56ec3c9371a7f200e8b0734f93543c52435f547e7be`. Commands from the original matrix used `quarter_screw_continuous_time_complete_ring_metric.py`; the input numbers and driver order are given above. Each original numerical artifact is identified below by ID, archived bytes, and SHA-256.

- 16417333089, 19500 bytes, `50cd4f85d7860547337dbe1b19051a9207bebf4da6be1b2cc873fc72fb6fde89`
- 16416863756, 27379 bytes, `ccabcf0555e01736cc7719520511b894ddbdfc967a51166fc3be94dd178676de`

### openTorus

[Literal source package](../scripts/r1607/original-hard-band-meridians.json). Scientific run 48574359011, source `83d520d7757245211d62efe027764c0c6cec7810`. The uncommitted complete numerical record has 21296 bytes, Git blob `37db5acbf41751f442a8f13004eda126baad8420`, SHA-256 `96e62dd891993d558787eb51c566966eda10beeb18a43fc9ffb4c480d94592fa`. Commands from the original matrix used `quarter_screw_closed_nonrigid_meridian_torus.py`; the input numbers and driver order are given above. Each original numerical artifact is identified below by ID, archived bytes, and SHA-256.

- 16420150041, 9764 bytes, `8b7445db873df2dc9dd879be64894285c3738d9f37b73eaa867e7332a4917d2a`
- 16419855487, 8772 bytes, `41b0c0f2fc1783369a3a7db69028723822ac7c3c15d6cbde9ee500be616304ff`
- 16417069960, 8662 bytes, `dc0fb95181e46333d3fc240249b7c9f0d0337930b96fa217b027e4652946ac17`

### newHardTorus

The reversible one-token source change above restores this original input. Scientific run 48576305898, source `c37590112a8f4a89808c023381eba68b2af1fe76`. The uncommitted complete numerical record has 5550 bytes, Git blob `a838edebb24ec09ca54a6da4a7cbe8c06bdbf9bf`, SHA-256 `82cc746c5ab6a78a126a7a8dd4bd7bfd17702ae40af06ae2c3fb536b18c6da83`. Commands from the original matrix used `quarter_screw_changed_physical_frenet_torus.py`; the input numbers and driver order are given above. Each original numerical artifact is identified below by ID, archived bytes, and SHA-256.

- 16420595454, 160 bytes, `09b64fb473bc3d01ead28a3047e2605830bbae6a1bd600a4222a35f12ce08d05`
- 16420201120, 160 bytes, `783af7884ae0df65aaedece792782c20ee63e2d54286e04e82be082db6c7f8ae`
- 16419916375, 160 bytes, `9086809fe64421b475c39fef374f9b6a8f5aa7f2dbaa2adb47f680c3e229ae6e`

### newHardReady

[Literal source package](../scripts/r1607/changed-frenet-closed-meridians.json). Scientific run 48576612567, source `55c597235d003ac9ae75e9d6b482113f21d36fb2`. The uncommitted complete numerical record has 39587 bytes, Git blob `11cf93ee40826e2dc7aad24e8c4cb6ad94bfba64`, SHA-256 `25e10a8e5b7aefaef8398203716a2c71b73ca5b965512b94cee695565a586b2d`. Commands from the original matrix used `quarter_screw_changed_physical_frenet_torus.py`; the input numbers and driver order are given above. Each original numerical artifact is identified below by ID, archived bytes, and SHA-256.

- 16420342453, 43284 bytes, `939ff86abd9ea77a2aaa8ceb53b4580a43ef1b34ceb14a86694bdd4faed1d670`
- 16419871890, 58991 bytes, `32cca4961a2e5027e960921596162a9e0df22a8cba099e34cf4f98049d77af79`
- 16418253989, 65386 bytes, `0fa79d010275717eca2f7dfb81e92a01b0b997b90e82b9eb6a378d4df967ba73`

### curvTor

[Literal source package](../scripts/r1607/shaped-turning-density-search.json). Scientific run 48577618974, source `65e8ca00a9f2ac2278bcf6e30c8f78afca4565fc`. The uncommitted complete numerical record has 89185 bytes, Git blob `f8fde17b6c018acdbdbe52f4341becbe0c28b109`, SHA-256 `bb3eb07cb2cc19e51f84fc2335ca936a1a73816cc89972fefd81be2ba673dfef`. Commands from the original matrix used `quarter_screw_true_turn_density_and_shaped_cross_sections.py`; the input numbers and driver order are given above. Each original numerical artifact is identified below by ID, archived bytes, and SHA-256.

- 16421045886, 9666 bytes, `0dd659dea4f7c5e4b8ef283d3a22f8533983d70dff98e169637d37f792737eb3`
- 16420213861, 9584 bytes, `16369902337c69dc2f0e03122baa7d2796f83cded9022bf979555e0bfec55445`
- 16419727780, 9525 bytes, `32e25d06c597d071a3dd8d9a94079d503c39827a21bb9116384af72a99c96bfb`
- 16419543002, 9945 bytes, `1f40e494503d0106f1c0c207a76d53892ba4dc66c20be0a42c94d5fe6dd44652`

### arbTor

[Literal source package](../scripts/r1607/directed-closure-marker-and-whole-diameter.json). Scientific run 48579064953, source `bc56ccbf2397d6fe8cbfb91fe0033b31e50f926e`. The uncommitted complete numerical record has 6600 bytes, Git blob `5749aa21fdad8decab685d243bf8b6a4e8c4975b`, SHA-256 `6d1bb4d589b1ccfcd8b2c6643876b1c4f65b1682450d6c323c5be9beabcf7a15`. Commands from the original matrix used `quarter_screw_directed_new_torus_positions.py` and `quarter_screw_collect_new_torus_directed_support.py`; the input numbers and driver order are given above. Each original numerical artifact is identified below by ID, archived bytes, and SHA-256.

- 16421880308, 25561 bytes, `ca9c57747f795747186e5b2bb18158bae69e2f257bf057c7b7e78913820484ef`
- 16421471815, 25755 bytes, `16d6fc03fefc3256f59726e0b0ba3dcf212d4e9acd153f0a051b2eb4d325a8a6`
- 16421165948, 25682 bytes, `64359382a790db64991aa2593c516a2eba6f4870890cece075c8ffa80bc6e35c`
- 16420388487, 407 bytes, `51d520019b5d513b7e9e0d18bdf677faa793964a862f2e98acb26d317ea57c4d`
- 16420368518, 342 bytes, `6611a4e722f8cd6ecabddb5911ba1de77081d62d7e8dba2c27966ab8e944a098`
- 16419718968, 419 bytes, `42dfa32d19eee8b79e4451b2ef3efef32f50b87462a06671ec93dfc8c385ebcd`
- 16419089533, 25518 bytes, `81996aac207a733af91570e130a6dbbfa4982c7af421b6dfded47b5192f0448d`
