# Four local changes reduce both held-out curvature and normal-ball excesses at one fixed initial metric

**Numerical result.** Four changes to the moving physical surface lower the maximum metric error, absolute principal curvature and opposed normal-ball penetration on both held-out layouts. The induced metric of the final initial surface from run 47531319779 is frozen throughout these four steps, including on the independently reconstructed fifth layout. The highest held-out curvature is 1.591515 and both held-out surfaces retain positive penetration at radius .716. The target curvature bound is \(1/.716=1.396648\ldots\).

| Layout | Maximum relative metric error, before → after | Maximum absolute principal curvature, before → after | Maximum opposed-ball penetration at .716, before → after |
|---|---:|---:|---:|
| Working 0 | .192579 → .185314 | 1.709187 → 1.523501 | .012723 → .007860 |
| Working 1 | .190652 → .184494 | 1.616694 → 1.526680 | .013114 → .007666 |
| Working 2 | .191281 → .184531 | 1.622598 → 1.520948 | .012761 → .007666 |
| Held-out 3 | .192716 → .185913 | 1.749051 → 1.591515 | .012405 → .007848 |
| Held-out 4, native layout 13 | .187554 → .184515 | 1.595181 → 1.543425 | .012630 → .008124 |

The input fields of layouts 0–3 came directly from the previous artifact. Layout 2 previously served as a held-out layout and entered the solver in this run. For layout 4 the stored native Cartesian field was carried through the actual saved cap frames, free cap parameters, interior fields, initial velocity and three accepted finite controls. This uses the common stored frame splines and true cap formula at the new material points. Both held-out layouts were evaluated before and after the four steps. Their values did not enter the linear programs or the amplitude choice.

## Physical changes and acceptance

At each step the source of the new correction is the just-accepted surface \(Y\). A column has spatial displacement parallel to a fixed unit vector \(d\). Its scalar coefficient is a compact time weight, a material cap cutoff and
\[
  (1-|Y-x|^2/R^2)_+^4 f(e\cdot(Y-x)).
\]
The three choices of \(f(l)\) are \(l^2/2\) for a principal-curvature witness, 1 for a contact endpoint and \(l\) for a principal-stretch witness. The quadratic field changes the selected normal curvature at its central point while its value and first derivatives there vanish. All material first and second derivatives are differentiated through \(Y\) itself. The temporal factor vanishes to second order at time zero, and the cutoff vanishes identically for \(|s|\ge6.290\), before the actual hard cap. Consequently the original initial immersion, its velocity and the entire moving hard polar regions are preserved across all four changes. In particular their prior initial diameter bound \(D_0<7.156447804\), terminal separation 7.30, two-pole material bound \(>2.377\) and endpoint diameter-gap Hausdorff bound \(>.071776\) continue to apply with the same scope as in the parent record.

Each solve selects 94 physical scalar coefficients, at two spatial widths per selected location. The three working layouts yield 2485 signed metric, curvature and opposed-ball rows at each of the four stages. One linear program gives the least common scaled slack, and a second minimizes the scaled sum of absolute coefficients near that slack. Ten finite trials per stage compare both programs at five physical amplitudes. All original metrics, normals, principal curvatures and spatial ball centers are evaluated again for the decision. The accepted minimum-coefficient amplitudes are \(1/2,1/4,1/8,1\). The joint working metric maxima are .192578730, .186986808, .185313983, .185313983 and .185313983; curvature and contact continue to decrease in the final two steps. The finite layouts do not bound the continuous suprema from above.

## Reproduction

GitHub Actions run 47533301168, job 145715088061, attempt 1. Trigger 7b4015a25591d2b0178193616992a93faca2aef3, source blob eea98ccfd0dca196c80c1cc9057084073486a7e8, configuration SHA-256 326fecb042f66fe2d1e608ee56a6ee4e5c924e86906fea83854fac8ecc6cb609. The measured science step took 207.399634207 seconds including imports. Archive 15938815317 is 153208535 bytes, SHA-256 b1cf682bbcffa3eec736de4542023b74f08754b479de5ca9c7b0e219b2ae1e14. The 144911-byte summary has SHA-256 f609112b0a48f4f58f86a2ec7b856200999dbe74f6e8316e21f92c2383507bf1. The archive contains the fifth parent field, the five final position/two-jet movies, all four sets of physical centers and directions, their linear systems, both LP coefficient vectors and the four accepted controls.

[Parent moving-initial result](2026-12-05-47531319779-three-finite-spindle-changes-lower-the-four-layout-errors-against-the-moving-induced-initial-metric.md) · [Physical kernel](../scripts/r939_repair_the_focal_curvatures_and_opposed_ball_centers_of_the_actual_pole_separated_spindle_at_fixed_initial_metric.py)
