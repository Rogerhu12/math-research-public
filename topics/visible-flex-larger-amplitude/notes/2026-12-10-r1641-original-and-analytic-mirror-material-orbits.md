# Original harmonic-clock positions and fixed weighted mirror orbits

[R1641](../results/R1641-six-mirror-orbits-for-a-full-orthogonal-material-witness.md) applies to the three original physical inputs in [R1636](../results/R1636-the-full-two-mirror-metric-from-signed-gaussian-area.md). Each has two actual orthogonal reflection planes and a fixed original initial and terminal material map. The earlier reported RMS used two prescribed orbits. That value did not bound the full material displacement from above.

The [original-output reader](../scripts/r1641/original-harmonic-clock-weighted-orbits.json) consumes the three exact R1636 native ZIPs with their size and SHA-256 recorded in the source. The inputs in word order are 16448156569, 16445502732 and 16445829949. It reads each frozen physical parameter tuple, high-order shape control, uniform terminal scale and periodic material clock. Coarse source fields are reconstructed from [the R1636 modules](../scripts/r1636/whole-marked-curvature-measure-and-mirror-root.json), and their original parent packages are listed in the [R1636 note](2026-12-10-r1636-gaussian-area-on-the-entire-marked-torus.md). No previous optimizer is executed by the reader.

Execute the driver on integer inputs 0 through 2. The spatial positions are evaluated at $160\times192$ before interrogating the same original clock splines. The sampled fundamental set contains 2000 representatives; each stands for four actual material labels. Finite linear programs and explicit scalar translation cuts select weights. The affine nullspace of normalization and the five mixed or height moments reduces the support to at most six orbits. The sign of each reduction direction makes the sixth, squared-norm moment nondecreasing. The code recomputes the general full-orthogonal weighted Procrustes comparison from all four actual world positions on each selected orbit, separately from the diagonal-sign formula. The largest coordinate symmetry and clock-inversion discrepancies are recorded. The independent whole initial diameter estimate in this numerical test remains a sampled value.

| Input | Original two prescribed orbits | New weighted full-orthogonal RMS | Explicit diagonal upper on 8000 labels | Number of selected orbits |
|---:|---:|---:|---:|---:|
| 0 | 0.12701382 | 0.17203493 | 0.17203495 | 2 |
| 1 | 0.12484096 | 0.16873915 | 0.16873915 | 2 |
| 2 | 0.12738504 | 0.17633090 | 0.17633092 | 2 |

Ratios use the sampled original whole diameter $3.301582120743501$. The direct and idealized reflection computations return matching values to numerical accuracy on the selected pairs. All three clock-inversion residuals are below $4\times10^{-16}$ and the largest coordinate reflection residual is below $7\times10^{-13}$. The diagonal poses bound the 8000 sampled labels at the stated numerical precision. A uniform whole-surface upper bound still requires a continuous covering error.

## New analytic full-surface inputs

The [co-design source](../scripts/r1641/analytic-two-mirror-physical-co-design.json) uses a separate complete physical object for each word. Four groups read the earlier frozen R1631 two-mirror candidate files in their original order. The source evaluates the corresponding analytic-position construction on each of the five retained candidates. At nine fixed times it freezes physical Fourier coefficients, imposes the mirror parity on paired wave numbers explicitly and interpolates the coefficient arrays between knots. These true position fields are trigonometric polynomials in both material coordinates. They provide initial and terminal positions without the earlier piecewise turning interfaces. Their additional direction fields use the same fixed-knot convention.

For each word the selected original tuple and selected phase determine the candidate that proceeds to the finite continuation. The initial, terminal and intermediate shape controls are solved jointly. The objective includes signed Gaussian area and local area density in the same material clocks, the rectangular modulus, full-orthogonal marked displacement and sampled curvature and normal-chord conditions. The original accepted shapes, canonical controls, Fourier coefficients and all trial data stay in their native outputs. Each word defines its own single physical initial reference.

| Input | Initial sampled diameter | Terminal weighted RMS / initial diameter | Terminal maximum Gram error | Terminal curvature sample | Terminal sampled normal-radius upper / initial diameter |
|---:|---:|---:|---:|---:|---:|
| 0 | 3.2690359 | 0.28004052 | 0.59399434 | 3.728349 | 0.0820472 |
| 1 | 2.8139598 | 0.19558284 | 0.34906537 | 4.563999 | 0.0778640 |
| 2 | 2.8489670 | 0.22177316 | 0.54665064 | 4.152347 | 0.0845316 |
| 3 | 3.1352705 | 0.20542468 | 0.64676910 | 4.479806 | 0.0711977 |

These original budgets completed on all four physical inputs. Three terminal weighted samples exceed $.2D_0$; every terminal Gram error substantially exceeds one part per million and every sampled terminal curvature exceeds $10/D_0$. The computations use an estimated initial diameter, numerical harmonic charts and finite spatial samples. Complete curvature, noncontact, image separation and continuous metric bounds remain open for a new construction.

## Original records

The native publication preserves each original job identity, full small scalar return, source, output size and ZIP SHA-256. Large fields stay in the original native artifacts. Scientific execution uses the script versions specified in the R1636 note.

Run `48641861289`, trigger `4d6cf5054ba93ce9df62abaf99bbefc9c3a43d0f`. The complete original scalar records, source identifiers and output inventory are preserved in the publication archive under SHA-256 `60dc88eb1b713e234e6544bb43c35e1b2487374b199b3dc706f014752765edae`.

| Original input | Job | Artifact | ZIP bytes | SHA-256 |
|---|---:|---:|---:|---|
| Original coordinates 0 | 149493288358 | 16453917732 | 90042 | `9ec5a5a0f11cfbada4c2ca159b58207e9821866e82315e80142be0b83f1083e1` |
| Original coordinates 1 | 149493288178 | 16452254400 | 90039 | `575f9da07185fafe004b1428b794a9ce5de6bc26d55f52329375834bd636d403` |
| Original coordinates 2 | 149493288155 | 16451549995 | 89947 | `e765edb39b22d694e6d95e403f095c1d08f657df6f337920c926e25f9936f684` |
| Analytic co-design 0 | 149493288561 | 16453548351 | 206220 | `f5f9ee95b717d5d20a5170a40f834ace37ec4b4ded6ec58ebb690b010c2bc4f0` |
| Analytic co-design 1 | 149493288198 | 16453533604 | 236355 | `3cc40c31468075b8f11535a09476e3dc5638522b06c1126ee1055ff6d47131b5` |
| Analytic co-design 2 | 149493288247 | 16453428315 | 253853 | `6899d655534a7687938e1ecd63463632405f9eee6efc9169eb7b207ecebd3f2d` |
| Analytic co-design 3 | 149493287634 | 16454192400 | 269428 | `8418a23b035f10b33c9e22831c86a5d17e858567c836c991df5ec9b2f9afb667` |
