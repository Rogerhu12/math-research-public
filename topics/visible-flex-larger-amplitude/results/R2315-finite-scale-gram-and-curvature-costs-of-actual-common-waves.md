# R2315. Finite-scale Gram and curvature costs of four actual common-wave patches

**Physical numerical experiment.** Use one material phase shared by the initial and eight moving R2151 positions. Add the actual compactly supported normal and tangent displacements of R2270, including its slow-derivative correction. The rows below use initial wave energy 30 ppb and material frequency scale $h=.0015$. Each peak covers all nine physical times as appropriate, two common phase shifts and a separate $137\times113$ material grid. The remainder is the norm of the actual incremental Gram difference minus the ideal shared-wave increment.

| Patch | Remainder without slow term (ppb) | With slow term (ppb) | Actual total relative peak (ppb) | Largest sampled absolute principal curvature |
|---|---:|---:|---:|---:|
| Near-mirror shoulder contact | 532.55282 | 290.40948 | 627.72262 | 1.79814140 |
| Shoulder near $(1.3563,.5139)$ | 158.11582 | 38.46667 | 39.78638 | 1.74870155 |
| Interior saddle | 125.31035 | 52.74081 | 70.79657 | 2.42612842 |
| Positive-curvature shoulder | 67.05346 | 14.30980 | 13.80611 | 3.06368120 |

At 1 ppb reference energy and the same scale, the corrected remainders for these four patches are $51.78982,7.02342,9.63222,2.61567$ ppb. Thus the small-parameter existence formula alone does not pay the observed finite costs. At 30 ppb the positive patch exceeds the existing sphere's curvature budget.

**Reconstruction.** On each material chart, choose a fixed linear phase among 36 directions from the same physical nine-clock second forms; keep only directions whose transverse second form is separated from zero with common time sign. Fit a shared scalar energy, and also test two fixed energies. The normal height, tangential first harmonic, tangential second harmonic and slow compensator are world-vector spline fields on a $39\times37$ independent construction grid. Multiply by a compactly supported sixth-power material bump and its first derivatives so the global new positions, continued by the unmodified sphere, are spatially $C^2$. The slow linear tensor is $-2\operatorname{sym}\langle dP,d_sD\rangle$. Invert it in the moving second form and the noncharacteristic phase, as in R2270. Differentiate the complete new positions twice, compare their true Gram with the true perturbed initial Gram, and form their actual principal curvatures. The sampled peaks and costs describe these particular finite constructions.

[Immutable program](https://github.com/Rogerhu12/math-research-public/blob/f80271146bb4ca5fdaab5d1175ac7e27a2613cf7/.github/workflows/larger-6b811939-finite-scale-common-wave-physical-positions.yml) · [Run 48918628468](https://github.com/Rogerhu12/math-research-public/actions/runs/48918628468). SHA-256 of the four uncompressed JSON files:

```
bfa234eed77890a90cb89d39deb33149daadc25f4398eb842f9da4c866177ca6
23587952a7c5aadcb00b4fba15d3aa5611931e2c9065f6cb139cc14c388f35d8
dd2ee282082418120b919be01dac81ace71fea04d29017ed2f192c69ef5908f1
b030a0bf76317b7bd6f23aa15f39d907cf35a7b75e88d768eb8cef735c21b3e9
```
