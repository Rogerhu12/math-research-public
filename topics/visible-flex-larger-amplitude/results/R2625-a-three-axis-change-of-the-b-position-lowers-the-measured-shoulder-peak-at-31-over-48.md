# R2625. A three-axis change of the B position lowers the measured shoulder peak at 31/48

Use the complete fourth B position at $t=31/48$ and its own shared initial metric. The 434/284/83 endpoint is Chrono artifact 16609797856, run 48949350509, ZIP SHA-256 `e3fe2d12bd290c81fc61d9c92484d47a5dc78bb37dba134fd54ae21fa1e8688a`, coupled-state.npz `934078c3a89ce54bf2419055d0f4e16cf5f7b77df1c5d45c437ae68abbde3511`. This calculation uses the original marked endpoint. The six released positions of run 48971370636 are different inputs.

For world coordinate $i$, multiply the actual position coordinate by `sqrt(1+1e-9*c[i])`, with $c=(-.0508288118963069,-.065439148598841,.05929909198972457)$. For reference-orthonormal tangent columns $T$, the new Gram matrix is exactly $T^t T+10^{-9}T^t\mathrm{diag}(c)T$. Signed Rayleigh constraints on this affine family give the cutting-plane minimax fit. The map preserves the material seams and reflections.

| Whole-sphere held mesh | Original peak | Common scale | Three-axis least squares | Three-axis minimax | Original / minimax Frobenius RMS |
|---|---:|---:|---:|---:|---:|
| 1 | .308464 | .273624 | .327341 | .251855 | .095773 / .126283 |
| 2 | .307561 | .273509 | .327421 | .250696 | .095785 / .126270 |

All entries are in ppb. The peak is the largest absolute eigenvalue relative to the initial Gram. On mesh 2 the original positive peak lies at shoulder $(x,q)=(1.966976,.313921)$. After the update the positive peak there is .246162 and the controlling negative value is −.250696 at $(2.203266,1.169985)$. The measured maximum absolute principal curvature is 2.865308 on mesh 2. Both independent checks lower the peak, while the mean square price increases. These are finite-grid results at one clock. The continuous-time and continuous-material error remains open.

Recompute from public commit `8e0fd548186728e11abc10146b42f33fe6887050`, workflow `.github/workflows/larger-6b811939-spatial-four-fans-1661.yml`, part 1, run 48965836886, job 150605301534. Artifact 16619432179 ZIP SHA-256 `d827e87e5c93f802ab8a80c19edfccbafe986a43e9f35695f99336d9164f5318`. File `true-global-affine-1.json` has SHA-256 `2b7feff317745548b2beec31305c7eca1c7f7db50651b25e7f065bbd46be02c8`. The compressed physical mesh `true-global-affine-1.obj.gz` has SHA-256 `588cadde17c1b701473f92488dd3e6299494669cb017c2ea44570310d1413118`.
