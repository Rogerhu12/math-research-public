# The actual common-affine entry stopped at its source identity check

The first public invocation finished its wrapper, but the scientific result is **incomplete**. Its `levels` array is empty; there is no newly optimized affine material, connection field, Cartesian position or saved nonlinear state.

The exact error is `ValueError('the certified double-meridian archive differs')`. The call chain is the new `geometry_source`, the existing `RingGeometry`, `PoleGreenGrid`, the long-double meridian constructor, and `inputs` in `r935_missing_regular_harmonics_at_the_certified_double_octic.py` at its archive-identity guard. This happened before the first level of the proposed common-material solve. A successful Actions exit does not change that scientific status.

The next action is to compare the restored original archive and its expected configuration with their actual saved origins, repair the source-routing mistake if confirmed, and retain the identity guard. Only then can the first full solve execute. No previously computed affine state exists to feed the rational Gauss/common-connection interfaces. This failure is not evidence against those equations or against a finite family.

## Actual receipt

[Run 46933999313, job 143650468706](https://github.com/Rogerhu12/math-research-public/actions/runs/46933999313/job/143650468706). Source commit `b117d05867c078c0425bb8084622275f492dfbcb`; entry git blob `1f8d6158ff8da66f37fd76c838adf59811d13cb7`; source SHA-256 `033776213c412e57181111c0e1d2f43d318d8ec4d1e798a60dad2753b7df8308`.

Summary: 1931 bytes, SHA-256 `3b746002feb07e3ec40711e85c6c7b82f6bbffbf96a68f13318edc5e51db65f4`. Artifact 15639351786: 1254 bytes, ZIP sha256:3dbd8c5262a7996c5132a93567c6a4821a27abaace90a5fc8fca5cb2c7c0436d. Actual entry/import/output time: 613451316 ns; internally reported time: 31511217 ns, contained within the outer time and not additive. Artifact retrieval and dependency installation are excluded. The complete original result stays in the official artifact; it is not duplicated here.

## Verified correction (2026-12-02 18:55:53 UTC)

The root and independent reviewer compared both actual configurations and the guard itself. The static artifact, summary SHA, fee and all other source gates are identical to those of the successful Hopf entry. The sole incorrect field is `original_identity`: it named the Hopf result although `old` passed to the guard is the original static double-meridian document. Restore `R935 two genuine static octic meridians and two independently movable physical ends`. The scientific entry remains git blob `1f8d6158ff8da66f37fd76c838adf59811d13cb7`; none of its guards is removed. The next actual run will be the first one that can enter a level of the affine solve.
