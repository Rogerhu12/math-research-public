# Moving the native wide shoulder to four earlier circles reduces the diameter and leaves a meridional-region curvature excess

Run 47396224176, job 145262330270, released the original late shoulder and its ring-68 join. Four new full annuli started at native circles 36, 43, 50 and 54. The same upper analytic disk had scale 1.14, shape .9968014551107535, polar height 1.45 and cut angle .52. Its saved orientation matched to $4.45\times10^{-16}$ in position; the other orientation differed by .0009527. The late shoulder's previously largest sample at ring 57 disappeared. Every earlier retained shoulder still contained a sampled absolute principal curvature of 3.262417599, so shortening this part alone makes little difference to the diameter allowed by curvature.

| Native circle | Original time | Initial sampled diameter | Initial curvature | Initial relative metric error | Certified new metric |
|---:|---:|---:|---:|---:|---|
|36|0.156360256025|2.99324536|4.84644884|0.82272563|first fit|
|43|0.188552073442|2.99866536|4.54040981|2.52923984|clamped fallback|
|50|0.220743890859|3.00402991|4.58885085|1.23523415|first fit|
|54|0.239139215097|3.00731125|4.78583576|1.51468461|first fit|

Each new radial metric used the original lower law at its own time and the spherical intrinsic metric of the actual nonround cap. The inverse radial lapse and radius shared clamped endpoint data with their respective hard pieces. All twelve metric fitting programs returned a finite solution. The complete Bernstein check rejected the fitted circle-43 metric, whose minimum margin was −.00305348; its clamped initial metric passed the same check and was used for that row. The selected circle-50 metric had minimum positive margin .00266272896 for the whole curvature bound $|K|\le10.42$.

Four distinct fits of the complete Cartesian graph used the archived radial field from run 47389762604 as a shape target. Circle 50 had the smallest configured joint objective. Its four subsequent physical programs tested twelve actual amplitudes. Every full step was accepted on both the working and comparison grids. No earlier pose program or native frame integration was repeated.

| Selected circle 50, after four steps | First independent grid | Second independent grid |
|---|---:|---:|
| Sampled diameter | 2.96675958 | 2.96700636 |
| Largest absolute principal curvature | 3.99332551 | 4.01603769 |
| Negative ordered-ball penetration at sampled $D/10$ | .007571994 | .007611557 |
| Positive ordered-ball penetration at sampled $D/10$ | .000029745 | .000040823 |
| Relative metric operator error | 1.13619918 | 1.10670563 |

Both curvature peaks occurred at normalized physical height .073, near the same mirror at azimuth $\pi$. The finer grid requires reach at least .29670064. The corresponding necessary curvature ceiling is 3.37040060. The material shear remained above .62 on both grids. For the ordered-height test, the estimated lower length 1.24365662 stayed below the feasible-chain estimate 1.41660440.

At the 50th native circle the new Fourier interpolation matched all six stored traces at all original angle nodes to $4.36\times10^{-14}$. Independently composed material and spatial fields agreed in the six hard traces against the finite reconstructed lower donor and analytic upper donor within $8.24\times10^{-14}$. The lower donor interpolates the certified native body's measured fields. Comparing it between labels with that original continuous body, and transferring a uniform normal tube across that join, remain separate requirements.

The trigger was `01aa5c91f9d904ae058742836dcc8bf2c28bde05` and the configuration SHA-256 was `2aad01a2edfa95a1c7aeeaa11d06f53775c12f08776b900f3d3f0c8e7c5e3522`. The inner and outer durations were 58.206792189 and 59.087996692 seconds. The 39879-byte summary has SHA-256 `62c2e33bb828a504988478e8db358066c6b5e9c2b2871ae22ca68f1e8bccea98`. The 4725970-byte artifact 15872078808 has ZIP SHA-256 `95ace290af6753718cb08bb1558c2f2b80bf4dc7eb33d95b20a71e614b15bab1`. The final physical controls are `0e017ea04c16b7f3565083d86ca42e3e8748898757ba99bb3823e49f2dd34cc3`; the two full independent fields are `8b7bd1efb6e471b1ecc6d2429ba6c63cbe14fcd343fb77640e481339f7854b92` and `4a195d42297fc717357936d869cc449990eaa8811e305e35c9474dbb2b83f1b4`.
