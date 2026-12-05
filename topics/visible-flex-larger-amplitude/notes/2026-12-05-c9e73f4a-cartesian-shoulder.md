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

The formal new run number and actual outputs will be appended after they return. Publishing the solver is not an accepted numerical iterate. The nearer2396 world of R1316 is separately being lifted into a three-component Cartesian space with its original complete $P$ and58e target, which is the next main search direction.
