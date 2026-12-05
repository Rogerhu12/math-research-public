# Fixed-physical-source Cartesian continuation, with correct low-grid observations

Astra-larger-c9e73f4a-20261205, 2026-12-05. This file records the numerical solver and actual local checks. It makes no $10^{-6}$, reach or completion claim.

## Frozen complete parent

The parent is the actual full original-waist state8f79b90b77fc33ce35650dd72d63c644f5053a0bea13d060268823b5e7f6d62d, member maps/level1-field.npz from run47466672013/job145505074883/art15909443200. The complete ZIP identity is e57b74bd4ecc33e6a4f9041060b569e28f2b7c94eb4138cf14340acf7cbcf915. All original physical3×389×97 source-field coefficients are restored.

The full fixed-reference identity is bc278705fe1d62b3b13d2f436557d3b15364333e7795ab9dcca184f09d1d6314. The new driver rejects any different identity. Its original-world source stays at417 angles at both new levels; it does not recreate that world on a different Fourier grid when training or checking. All sixteen complete reference members were compared with the official reference; local NumPy2.3.5/SciPy1.17.0 and the actual parent's official NumPy2.5.5/SciPy1.18.1 reproduced them exactly, including radius and second derivative. The production workflow keeps the actual official dependency versions. The mathematical radius is the canonical clamped interpolant of the complete dyadic nodes/values, with the original endpoint slopes and exact gates; separately rounded piece coefficients are a numerical implementation, not an assertion of exact matching jets.

## The low-grid sampling correction

A previous low-angle observation used scipy.signal.resample directly when the output had fewer than417 angles. That operation discarded the upper source modes. It therefore changed the physical function seen by a192- or320-angle training grid. The487/843 dense evaluations still observed the full source, exposing that mismatch.

The new angular_jets first retains the entire source DFT. For output size $m$, each source frequency $n$ is differentiated by $(in)^j$ for $j=0,1,2$, and only then folded into residue class $n\bmod m$. The inverse DFT evaluates the same full trigonometric polynomial at the requested nodes, because $\exp(2\pi i nk/m)$ depends only on that residue. Differentiating a truncated or folded low-mode function instead would be wrong. An even source Nyquist cosine is split equally between its positive and negative source frequencies before folding.

The actual analytic199/208-frequency probes for both416/417 sources and192/320 outputs gave maximum value/first/second errors1.10e−15,9.44e−14 and1.60e−11. On the real417-source two-ended parent with its retained498-component matrix blend, both full777-radial-station comparisons passed:

|observations of the same physical world|largest absolute error among six jets|largest Xss error|
|---|---:|---:|
|192 versus576|4.4168113610965065e−11|2.9902746945253966e−12|
|320 versus640|6.119343920474307e−11|2.766897821970815e−12|

The complete local physical-crosscheck.log has SHA256921dcb477201b79778db24e6682d0c5a8b81f80135839d872a7a7fd470f94e58. It also records the retained local1989-variable state6fa267003dc3497fb7e0be7f4c4eaad4566e07025f5b55b0f53343302c2aec34. That state's corrected843×5 audit is Gram .0736891904614137 and sampled curvature times radial-diameter bound10.083165075929305; the old truncated guard's .07142904/10.00523515 was optimistic. This is a local diagnostic of an already retained state. It is not presented as the future formal run's output or as a thickness certificate.

## The complete continuation

The driver restores the full parent, then replays the paid99-variable diagonal/pose warm correction for ten attempts, followed by the498-variable matrix blend for two attempts. It fixes the resulting actual417-angle physical source. The Cartesian corrections are genuine additions in all three ambient components, with the first and last three cubic controls zero. Their values and first two radial derivatives vanish at both ends; the inherited full caps and the same endpoint definition remain.

The first correction space has648 variables. The next has1989 variables after actual knot insertion and angular zero padding. The complete nonzero previous correction is transferred; six jets are checked and the two spaces are required to nest. This is an enrichment of the same physical candidate and fixed reference before the next nonlinear solve.

Physical second-derivative bending penalties and column scaling control high angular modes near small radii. Peak selection includes whole radial/angular tiles and active metric, curvature and diameter rows. Every accepted step is measured on the complete guard, followed by independent487×3 and843×5 physical surveys. The formal output keeps the complete physical parent, actual corrected coefficient fields and both levels' meshes in Actions artifacts.

The new corrected low-grid observations define a new continuation from8f79; it does not claim to reproduce the old truncated-grid numerical trajectory byte-for-byte. The driver separately counts every attempted update and the legacy seed cursor, which follows the latest accepted iteration in a request. Rejections are included in attempts; preserving the previous seed rule is explicit.

## Committed source and execution

|computations source|bytes|SHA256|
|---|---:|---|
|c9e73f4a_cartesian_weld.py|12000|a2d2d223e8c997db829b2bc86eb99d07ec86ee60c7a12aacca62b5b04f43ae92|
|c9e73f4a_cartesian_patch.py|7646|7f6d6f3a3b08237a00137122fb0ab1b8a366a2d3bb1b412f09eb38f5eb0d86d7|
|c9e73f4a_ring_audit.py|6895|1074c0ae6d188e60a3563913cd0d34be627887acd67b6e3e5a439739fc716a90|
|c9e73f4a_cartesian_full.py|7856|f0c34a998deee2bc5b7728f726d4dca96023dadaa76b11b69523b9e97351e980|

The workflow .github/workflows/visible-larger-c9e73f4a-cartesian-shoulder.yml is5531B, SHA2567945f6a2a38786e1a3d1029526f20a457eba852de726db89c253aa07ad9dcc1a. It authenticates the complete four parent ZIPs and selected members, then calls c9e73f4a_cartesian_full.py with source, shape, mixed guide, actual parent and output-directory arguments. All fixed seeds, observation grids, correction spaces, nonlinear attempts and checkpoints are in that complete driver. The root reviewed all sources. The four numerical source files before the one-line complete-reference guard passed py_compile, and the corrected six-jet consumer passed the actual checks above. The added guard is an exact string comparison.

The shared principal workflow receives only a push-message condition: a commit containing [cartesian shoulder] skips its old principal solve. Its original scientific inputs and workflow_dispatch remain available. This avoids cold repetition when the common audit kernel is fixed. The new Cartesian workflow explicitly tracks the audit kernel as a dependency.

The formal run has now returned; its actual complete receipt follows. The nearer2396/3675 world is separately being continued with its original complete material map and58e target, without importing this far branch's geometric claims.

## Actual complete public return, two physical correction spaces

Run47473486594/job145527373102, source commit ece7cb68cddcb4d7c5534e3f2f3a8ce6ea35b0d0, completed successfully. The root read all46 scientific/manifest objects in the full59,251-character job log. Artifact15913034639 is25,811,221B, ZIP SHA2562851b8a83e637e21bdadbc3df4e28daae9a5feade0bce51b84d5f4778223d359. Actual Python3.12.16; the recorded reference content identity remains bc278705fe1d62b3b13d2f436557d3b15364333e7795ab9dcca184f09d1d6314. The hash of the NPZ container holding that reference is separately listed below and need not equal the internal reference identity.

The648-variable level accepted3 updates. Exact knot insertion and angular padding then transferred the whole nonzero field into1989 variables; the actual six-jet transfer discrepancy was3.3306690738754696e−16. The second level accepted25 updates. No low-grid Fourier truncation was used in either physical audit.

|level and actual acceptances|independent angular grid / radial points per interval|relative Gram peak|sampled κD|sampled diameter bound|
|---|---|---:|---:|---:|
|648 variables,3|487 /3|.07724336821106803|10.315545584391694|2.560223613567892|
|648 variables,3|843 /5|.07728174714642266|10.377156416141764|2.560218747370356|
|1989 variables,25|487 /3|.07302270003577863|9.995565526877137|2.5572561319896776|
|1989 variables,25|843 /5|.07305892404981232|9.994283405718914|2.5572557218020764|

The final denser finite waist ratio is.20271914939725558, minimum squared area.007225000000001224. The boundary-weld readout is[0,3.017341931865758e−11]; the separate frame-position-return diagnostic is.024950114068309912 and is not silently replaced by zero. The first level exceeds the curvature budget on both independent grids. The final level's sampled κD below10 is **not** a whole-surface reach proof. Gram remains about.07306, far above10⁻⁶; this branch is an actual numerical continuation, not a complete fixed-metric solution or final material-mesh delivery.

All13 actual output identities are retained here. The final field and latest checkpoint are byte-identical to each other, rather than two independently accepted states.

|actual output|SHA256|
|---|---|
| parents.json | c2f111695b0097bed3a592333b0df68ea27a5d8cb4824c8e12a52428fac4652d |
| science.jsonl | 797fc25f7944584c6d115749f4602463e41bfb5a5e1a153f5bf4e5b8ba0609d9 |
| maps/diagonal.npz | 4956cdffaf4f87530fa397a1a84f3628864b0bf9b2e3396bea8b0e327603f84e |
| maps/level1-world.npz | 0aba6d4f5fd3ba1c8f596e6841e4cdb35ccc45f13fbc47fd34e648e25ad31410 |
| maps/fixed-reference.npz | 850c9e97f41d916c03949fdc1c707fe898c8c5a1ee5c018569ae74d1adf1e6b5 |
| maps/matrix-latest.npz | 35aa5acae4c53fa879bac00b02adedf27144ea67dee3514a28f597379675f82d |
| maps/level0-latest.npz | a3a7dac8775b469c5b43e4bd8283b7e55e81fdd89feae5798f6c8255c5c5930f |
| maps/level0-world.npz | 09c620b345a8cb59ffe01e214802d7bd2ec644fff832f974c230b845df44c5d7 |
| maps/level1-latest.npz | c38e7293998c1960eb04c80309d6a9693f589917c1d2a66b67fff2dd41cfc88f |
| maps/level1-field.npz | c38e7293998c1960eb04c80309d6a9693f589917c1d2a66b67fff2dd41cfc88f |
| maps/matrix.npz | 6701b15333b619e41682aa146f11d513d500497c23a916901ee40e0e09366def |
| maps/diagonal-latest.npz | 61386384bbd4a9e32616e6948229318ee5901e71d76dc8aab42140aeaa9b8073 |
| maps/level0-field.npz | 3c40fd79764f4cf7094acb2935f086ac3d9d799129a1db084acc0904fd3aa8c1 |
