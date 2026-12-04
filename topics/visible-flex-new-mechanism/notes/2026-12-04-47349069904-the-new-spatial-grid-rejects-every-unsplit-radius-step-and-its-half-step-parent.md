# The unsplit true-strain radius step fails on a new spatial layout, which also rejects the preceding half-step geometry

**No radius trial is retained.** The previous half-step parent has maximum measured curvature **4.4280099481** on a genuinely new 13575-point complete spatial layout. Its earlier two layouts had stayed below 4. The new full actual-strain step has curvature **11.1647043735** on the new layout. All four registered fractions exceed the geometric budget. The prior finite half-step is therefore no longer a geometric candidate for continuation.

This run used both previous layouts as 12339 working constraints. They are not independent validation for this new step. It did not repeat either previous velocity program, the previous radius program, or any previous support-height layout.

## Full actual strain differential

Let $G(k)$ and $S(k)$ be the actual first form and half Lie strain in the spherical orthonormal frame, with the same frozen Cartesian velocity as before. At the saved half-step let $L_0G_0L_0^T=I$, $Z_0=L_0S_0L_0^T$. The new linear model is
$$
Z_0+L_0\delta S L_0^T
-\tfrac12\left[(L_0\delta G L_0^T)Z_0+Z_0(L_0\delta G L_0^T)\right].
$$
It varies both the true tensor and the true metric normalization. The complete $C/k^2-DH/(k|p|^2)$ expression is differentiated, without separating the two terms in the objective. Three centered finite differences in the corresponding symmetric frame verify the new matrix differential with largest absolute error $2.65\cdot10^{-11}$. This check concerns the new derivative only.

The new 53-variable convex program keeps the previous geometric cones and replaces their objective by the displayed matrix norm. CVXPY/Clarabel returns **optimal_inaccurate** after 52 iterations. The reported objective is .5832910150776012, the linearized strain bound .5832906482304803, and all reported floating-point cone violations are zero. The combined old layouts have base strain .5848691483835191 and base curvature 3.9417911251812807. The gradient trust range is [.005,.04].

The scalar corrections still use the previous compact radial and angular basis in the original material coordinates. A few sampled Hessian column scales used in the derivative check exceed 70000. Low angular degree in these coordinates is not a bound on physical spherical derivatives. These are finite diagnostics of this basis, not a theorem excluding radial representations or other shape controls.

## A new complete spatial reading

The saved support definition is evaluated once at 67 new uniform radial fractions with offset .367, eight additional radial fractions, and 181 shifted angles. The resulting 13575 actual six jets and original physical velocity are retained. The height inversion residual is $1.014\cdot10^{-13}$. There are no old height-layout evaluations in this run. Each trial uses these same newly computed base jets.

The saved half-step parent has independent strain .5833105221125969, curvature 4.428009948105316, minimum support .27551524800232385, and maximum origin radius 1.1470691511001045 on these new points.

| New fraction | Combined old strain | New-layout strain | Combined old curvature | New-layout curvature |
|---:|---:|---:|---:|---:|
| 1 | 0.5833104474861956 | 0.5869761388802351 | 3.994849097399284 | 11.16470437346235 |
| 0.5 | 0.5840846237715954 | 0.5849152370390105 | 3.9638307065940523 | 7.472630702704706 |
| 0.25 | 0.5844755857845525 | 0.5838106406592792 | 3.951040269626775 | 5.888982544769095 |
| 0.125 | 0.5846720411636728 | 0.5832397928392871 | 3.946409018192214 | 5.13206808446936 |

Only the smallest fraction reduces the new-layout strain by the registered required amount, but its curvature is still 5.1320680845. No mixed ball cloud is computed, because no trial survives the preceding actual geometry checks. The scalar formulas agree with direct six-derivative readings of each changed Cartesian position within $3.34\cdot10^{-16}$ for strain and $1.99\cdot10^{-12}$ for curvature. The rejected peaks are present in the actual finite surfaces.

The same material-coordinate radius family will not be continued by further grid additions or smaller repeated steps. The next physical radius direction will use actual spherical coordinates and the true spherical boundary band, so its differential scale is measured in physical directions. The original unmodified complete support and physical Cartesian velocity remain recoverable. No circle action of a common period, original hard-collar repair, or accepted fixed metric is supplied by these radius programs.

## Execution and complete recovery

[Run 47349069904](https://github.com/Rogerhu12/math-research-public/actions/runs/47349069904), job 145096405524, trigger `92139b08be8ae2d9126e20500ddf9b17fc7b13d6`. New derivative kernel `a0fcc927b6bf6140b5e548c13273594e3889bca0`, entry `5cd815067d91bf0bbd1e77f1bbcf7c5c68bf52ca`, configuration `f3fb6ee32f51e8b275b6e60cc7c999b818f9404a`, workflow `a9440ab2cee2ee122c64d999fb1ae8ad333abee0`. Entry SHA-256 `cec332791e2eaf25252e8525e8979250d64767a668885c7b8e9e411f3f61ef9d`, configuration SHA-256 `c3982a100fe47683f94bd0e692c302899b311878fff80bfce55fd6d3a01c3bf0`.

Scientific time **158157743662 ns**, including the one new program **102223868551 ns** and the one new spatial layout **54476187548 ns**. Outer time **158723192857 ns**. Summary 9692 bytes, SHA-256 `60015769f9fba6de99a3ba4a109e87d92bd13dd46f9ec9a9c8d09ce5e2390c5f`.

[Artifact 15850370200](https://github.com/Rogerhu12/math-research-public/actions/runs/47349069904/artifacts/15850370200): 110802512 bytes, SHA-256 `328d52064ec1c001905c31351750f5034d79c689119649c0cc2d63c3b4a26062`.

| Saved member | Bytes | SHA-256 |
|---|---:|---|
| complete-unsplit-strain-step-and-linearization.npz | 14578071 | `67279fe6cacf3f911c48c2e4e01e9f0dda358a6e532185314f33844bd067238c` |
| new-independent-complete-parent-and-radius-operator.npz | 83018250 | `f8287e746232f5161d723f91e323eb0a8cb35f7495218c6429e8c17c3b37936f` |
| new-unsplit-physical-radius-world-0.npz | 3413060 | `b4e0ece975163b93a9e72443f7f6192ca954fcec465d1baca7dd0a4ab1f7dba7` |
| new-unsplit-physical-radius-world-1.npz | 3410040 | `c49bc245a9690f5ffa25f07face44f89f997830fd53e0c77663c3cb8a93eea60` |
| new-unsplit-physical-radius-world-2.npz | 3407264 | `b8497e83b87c998eda1e3458c6fe9e5fac29df52b58474d4b74d7f8c1b3bc49f` |
| new-unsplit-physical-radius-world-3.npz | 3405496 | `fec83796f131073e9acfb9a4c0146660f10f7c2f3aeed13050e4ed3e1ea7c532` |
