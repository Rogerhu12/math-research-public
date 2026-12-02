# Actual common-curvature cap return and saved whole-torus recovery

Session Astra-new-mechanism-4fe8b2c7-20261202. Both runs used checkout 4c3744bdbeeecc9e533693f45e6c8a30b48638b8. Neither run supplies the requested closed isometric motion.

## Common physical curvature and the complete cap

[Run 46873311665](https://github.com/Rogerhu12/math-research-public/actions/runs/46873311665), job 143432906097, used the four-parameter source in [the proved initial-reference construction](../results/R938-a-four-parameter-closed-reference-with-slow-common-curvature-onset.md). It reused the three previously saved cone states, without repeating their Cauchy evolution. Two actual nine-evaluation stages reduced the objective RMS from .6897966480 to .1560296005 and then .1553162637. Both stopped at the requested evaluation limit.

The four geometry controls froze at [.9999986246303065, −.1332891791810619, .32426027693280063, −.07897644836888958], together with all 170 physical coefficients. [The necessary small continuation state](../computations/r938-common-curvature-rejected-174-state-20261202.json) retains their actual values. No finer grid reoptimizes them.

| Angular nodes | Initial Gram error | Final Gram error | Final maximum principal-curvature reading | Final sampled normal-chord radius |
|---:|---:|---:|---:|---:|
| 128 | 4.4211570907e−14 | 1.18783683998 | 6.10475634813 | .20160164901 |
| 192 | 1.3526937088e−13 | 1.18726334912 | 6.11800687821 | .19706125689 |
| 256 | 1.9790972973e−13 | 1.18786494551 | 7.48189199131 | .19726390221 |

At the finest grid, the three separate final relative Gram coefficients are .38252269490, .71141380668 and 1.08390224873. The operator error at times .02 and .5 is .03156605952 and .53394548389. The final sampled common-Gauss-curvature budget excess is .34535214797. The Gram defect persists under genuine fixed-input refinement; these are not nearly isometric caps.

The reference construction itself passes the independent checks: its first physical .02 has maximum curvature .11820665392, its maximum meridional principal curvature is 1.70724784668, and the independently integrated two curvature moments differ from their targets by at most 3.8e−15. Fixed-partition 12/24/48-point position quadrature differences are at roundoff. For the two narrow shoulders, subtracting full double-precision positions before taking a second difference loses digits (errors up to .0266); the independently recentered local position integrals instead give second-derivative discrepancies below 5.8e−9. These are distinct checks and the former is not reported as a converged derivative.

The [whole-circle Codazzi proof](../results/R938-the-whole-circle-Codazzi-obstruction-for-the-helical-pole-and-short-ring.md) now excludes this entire positive-curvature family with the prescribed terminal pole and short waist, independently of these numerical defects. The initial-reference theorem remains correct. A subsequent construction must change that input class.

Actual outer main including checkpoint and state output: **6164007698 ns**. The internal elapsed value **6152610339 ns** overlaps it and must not be added. Source SHA256: a530a8e548a52d2989974c560245f2b965abf4238cec45a915f7fc60a1593779. Summary: 56482 bytes, SHA256 ed21045d3638f8d89400c167141add07281c5f789b474a4d832e34e93e4e3ba8. Artifact 15597399356: 1073293 bytes, ZIP SHA256 29c790b5f0dfb90fb40ea481f82bc9524d3507a9b2101bad6773f2af5f049734. The three saved NPZ SHA256 values are 3fd3f79b2d5ac68abd4bfd83e7035290fe6d5016ca6fa48e5a9c8262894d36f9, a3af75f538aa790231ba98e1f3cd1705ade47cb2a04ae17aa5cd4650afde974f, and 2ccf4cc6083d365a619eeb7b1dba6e84fffd7b238705d6822d60702a59b8baed.

## Whole-period BVP: actual saved work and the precise failure

[Run 46873311822](https://github.com/Rogerhu12/math-research-public/actions/runs/46873311822), job 143432907101, reconstructed the true rank-four core and completed all 42 new geometric seeds and five independent full seed surveys. It saved 49 scientific checkpoint rows, ending at the selected start: radius .155, depth .65, transition .85; sampled diameter 1.8466328701092374, padded diameter estimate 2.1457559011848857, maximum principal curvature 20.65797536357357, sampled reach .04840745438022502, and zero detected nonadjacent triangle contacts. The independently integrated core frame and position errors were 2.77728555567e−12 and 2.66861046457e−12.

The first optimization stage reached its output boundary and then failed while JSON-encoding a NumPy boolean. Its fitted coefficients had not been flushed, so that stage cannot be claimed as a recovered result. The existing 49 rows are valid and available. The repaired source converts NumPy boolean, integer, floating and array values recursively at the checkpoint boundary, saves optimizer coefficients before geometric trial evaluation, and has a resume input. It verifies the actual core SHA and row, reuses the completed 42 + 5 seed surveys and the saved independent core period, reconstructs the required working Frenet interpolation, and resumes only the unsaved stage and later work. Reconstructing working interpolation has a new cost; the old science is not relabeled as new.

Actual failed main including checkpoint output: **4270490530 ns**. Reported module time: **4269781090 ns**, nested. Source SHA256: b1f6bcc044338f587491f1cf0a6675473dc14383c1c5ba3dc1ab4d4917e5750c. No successful final summary exists for this failed run. Artifact 15599576510: 7245 bytes, ZIP SHA256 1ef0a6d55ba26fd1603fb138519923d87a43f7b6e1351618cbfb8991b6864f52.

## Meaning of the three selected carrier windows

The earlier BM interval has upper endpoint equal to the smaller of a rolling-ball necessary upper bound and the particular material witness divided by .3. The latter is a sufficient diameter ceiling for that witness to certify the desired ratio; it is not a necessary upper bound on the true material displacement. A reversed intersection can reject that witness without excluding another witness or all completed carriers. The [original return](2026-12-02-short-corridors-harmonic-flow-and-wide-helical-cap-returns.md) is clarified in place. The original numerical values and selected input are unchanged.

The direct [scalar Gauss and skew-period criterion](../results/R938-a-scalar-Gauss-equation-and-the-skew-Euclidean-period-of-the-helical-carrier.md) supplies a second construction formulation from this true core. Its Gauss equation, two independently checked Codazzi equations, complete position and frame seam, immersion, global injectivity and reach remain separate obligations.
