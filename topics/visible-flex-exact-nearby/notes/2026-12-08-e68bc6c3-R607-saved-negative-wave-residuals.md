# Full product residual of the saved negative-wave trials

The saved 1152-harmonic trials have a substantial residual outside their retained angular space. The new consumer reads their literal degree-seven Bernstein polynomials, without another ODE solve, and evaluates every direct product mode through 1860. This is a diagnostic of the reference cubic coefficients. The numbers below are floating numerical centers, with no floating-point enclosure or true R607 error claim.

The fields use \(e_0=1,\ e_j=\sqrt2\cos(3j\theta)\) and \(d\theta/(2\pi)\). If \(D=CJ,\ S=-MJ,\ G=XJ\) and \(V\) is the saved value row, define
\[
 g=p+D h_\tau+S h_\theta,\qquad
 \widetilde R=p_\tau-\partial_\theta(S h_\tau+G h_\theta)+Vh .
\]
For the associated reference Hamiltonian, \(a=-1/D,\ c=S/D,\ d=G-S^2/D\), its first-order forcing is exactly
\[
 r_1=g/D,\qquad r_2=\widetilde R+\partial_\theta(cg).
\]
These formulas retain the product modes above 1152. No finite projection is substituted for either residual. Eleven-point Gauss quadrature suffices for the exact time integrals of their squared polynomial Fourier coefficients: the product degree is at most ten. The quadrature root signs and weight neighborhoods are checked over rationals; the subsequent floating norms are intentionally not certified.

## Computed reference data

Each original direction has two energy-unit calibration columns. The forward direction additionally has the complete old southern pressure column divided by \(\lambda_{355}=\sqrt{1134226}\).

| Direction and column | proxy integrated energy forcing | \(\int\|g\|_{H^1}\) | \(\int\|\widetilde R\|_2\) | \(\|\widetilde R\|_{L^2_{\tau,\theta}}\) | same norm on modes above 1152 |
|---|---:|---:|---:|---:|---:|
| South to north, height | 9.63254715 | 3.89559542 | 1.19586023 | 2.40765241 | 2.39992695 |
| South to north, pressure | 59.06288306 | 24.00587194 | 7.36765255 | 15.09292132 | 15.04464216 |
| South to north, old complete cap | 16.63087726 | 6.72408083 | 2.06411564 | 4.15312434 | 4.13981707 |
| North to south, height | 10.60733896 | 4.12431668 | 1.46836428 | 2.32312836 | 2.30446479 |
| North to south, pressure | 258.75474207 | 100.36782856 | 35.73403776 | 57.19045958 | 56.71863237 |

The proxy uses continuous-time cubic Bernstein coefficient bounds and Fourier sums for the model \(D,c,c_\theta,a_\theta\). At exact arithmetic the relevant local majorants are
\[
 \|r_1\|_{H^1}\le D_{\min}^{-1}\|g\|_{H^1}
       +\|a_\theta\|_\infty\|g\|_2,\qquad
 \|r_2\|_2\le\|\widetilde R\|_2+
       \|c\|_\infty\|g_\theta\|_2+\|c_\theta\|_\infty\|g\|_2.
\]
The displayed values still require their arithmetic fees even for the reference model. The true cubic-bank remainders, current R607 changes, both actual root windows, initial conormal errors and complete double-residual propagation cost remain separate.

Exact rational time endpoints cover 8663 forward and 9020 reverse cells. The saved canonical endpoint coefficients coincide bit for bit on each join. These continuity checks and the earlier small finite Hamiltonian symplectic discrepancy do not control the omitted angular modes. The residual data justify choosing new trial spaces; they do not establish a signed full matching scalar. The true cap evaluations of the old literal endpoints are recorded separately in [the expanded southern column and terminal readings](2026-12-08-e68bc6c3-R623-expanded-southern-column-and-terminal-readings.md).

## Reproduction and immutable receipts

The new [consumer](r508_physical_material_integral/r607_negative_wave_reference_residual.py) is commit c57a5e39b678301190a038a035113dca876fba2d. Workflow b59309491b4bf8361d4fee3141635c908a02202c completed [run 48168663268](https://github.com/Rogerhu12/math-research-public/actions/runs/48168663268). It verifies all 24 original signed-bank members and each wave block against the successful trial run 48163772573.

| Direction | job | artifact | ZIP SHA256 | residual NPZ SHA256 |
|---|---:|---:|---|---|
| South to north | 147840359185 | 16220539117 | 36bd134677dd0ccae12961e7cb8d3ad8671b6ab948798f6d3beb93be29eff516 | 533948409037b55f0cf6893e429d942248acc855fcd67fca98cc9df92ae3bca6 |
| North to south | 147840359630 | 16223290692 | 309d32364c6a6c43cd44eb4327ad5f877a8a9fbb1af9cc839c7ce6e3287960bc | d912ddb665fce6a7efabb491540c84b46c3d33b9803afe5e23adb18ac0c7229f |

The complete per-cell norms and integrated modal spectra remain in these temporary artifacts. The input endpoint SHA256 identities are 08b60e2eb2f90658e9d2e0fe83ba8770a9529222d18dfc39893b00ec80f0baf6 and 199a8ac7603b6c40be7452ed7e836245f91d61cb0ae3d769073009e5d46a7fb7; their block-manifest SHA256 identities are 085688eb203d3234ae593439c99a0d4a83182cf4f6ca548f5c8809f41a5399c3 and 3909b41d9ce74b8e0d2d4c8e28260fa04893c0cc665986749a657146649cbd29.

The actual pulls were 2026-12-08 21:56:14.200060150 UTC at 8356e2c6278976807a23984742fc70a260eaae5f and 21:56:40.375340617 UTC at 766db8d7146fbd8ade92d09f7b44f51f2adfb09d. Root personally read both successful logs. Both root and topic README blobs remained b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.
