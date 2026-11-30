# R940B11 recovered one new physical path from a scalar mean field

The closed mean-curvature and all-edge position solver completed at 22:24:32 UTC on 2026-11-30. It used the two original eight-section physical paths from the completed material-anchor run, the same once-frozen initial metric, and both components of the Euclidean orthogonal group in the labelled displacement readings. The two paths have separate histories. [Scientific run 46525836522](https://github.com/Rogerhu12/math-research-public/actions/runs/46525836522)

The first path accepted zero spatial updates in three fully evaluated proposals. Its 160-angle grid gave a fixed-label time-envelope metric error of $0.033904533623980125$, scaled peak principal curvature $0.9812097199639992$, and displacement lower reading $0.04316713122704546$ in length units. Its 104- and 136-angle metric envelopes were $0.013929733194210729$ and $0.018631728527918938$.

The second path accepted one spatial update, proposal 5, and zero material maps. Two proposals received all three grid readings. The selected scalar field used the negative secondary drive, a finite nonlinear Gauss correction, full-sphere relative frame synchronization, and a joint Cartesian fit of the positions and two material derivatives. The nine recovered Cartesian keyframes are saved in the actual return. The original 104- and 136-angle displacement lower readings were $0.08127486955896579$ and $0.08318990374902004$. The corresponding prior time-envelope metric errors were $0.05980570190693979$ and $0.07438570797054225$.

| True angular labels | Selected time-envelope metric error | Scaled curvature | Ordered-ball defect | Displacement lower at the sampled labels | Rigid-fit upper at the sampled labels |
|---:|---:|---:|---:|---:|---:|
| 104 | 0.04602918030996275 | 0.9827370787977752 | 3.582916126192597e-15 | 0.27187315839415577 | 0.2795337061477821 |
| 136 | 0.05112604746655507 | 0.9681590730965904 | 3.904133758892273e-15 | 0.2727566850804777 | 0.28183936460487624 |
| 160 | 0.04898727250219416 | 0.9575266818796795 | 3.6397630466229086e-15 | 0.27567261256157866 | 0.2791181852180182 |

All rows used the same retained initial sampled diameter $10.242913910879034$. The gridwise metric envelopes cover the temporal polynomial at those material labels subject to floating-point error. The curvature, contact and displacement readings use finite space-time samples. The finite displacement values are lengths, and the rigid-fit upper readings apply only to their sampled sets. This experiment leaves continuous reach, the required full-sphere metric accuracy, and both motion requirements open.

The solver recorded 297698458178 new exclusive scientific nanoseconds. Head `0fb8968cda49a706bba1dbe3be5bcb739029d27e`, job 142226501635, source artifact 15428077393, returned artifact 15429228058 (193000 bytes), SHA-256 `8bb30a4d8648bc4f6b3c55e77b098cb2a00659b71b47de9cc0946710910bd9a9`.
