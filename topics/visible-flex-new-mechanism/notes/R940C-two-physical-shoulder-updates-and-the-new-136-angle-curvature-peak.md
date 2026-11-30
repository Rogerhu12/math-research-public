# Two physical updates to the C19 shoulder and a newly resolved curvature peak

The solver continued the fixed material `R940C-broad-upper-flat-constricted-sleeve-smooth-axial-speed-v1` from the nineteen spatial updates. The preceding time-dependent run had accepted zero updates. Its saved records show 35 previews and eight full trials. Its signed three-Gram, signed curvature and two-component material alignment derivative discrepancies were respectively $2.033\cdot10^{-11}$, $2.770\cdot10^{-10}$ and $3.326\cdot10^{-8}$.

The current public run accepted two time-dependent Cartesian updates and zero material maps. Both used trust .001 and gain .018. Its exclusive scientific cost was 291569782837 ns. The previous diameter witness was located at upper $(.55,3.3094640167587133)$ and lower $(.43478260869565216,.191852986478766)$, with reconstructed distance 9.888547867740675. Both physical endpoints were recomputed after each change. Their updated chord is 9.888468544860068.

| Final finite material rule | Largest relative Gram error | Largest $0.1D_s|\kappa|$ | Largest ordered ball defect | Two-component alignment lower | Sampled fitted upper | Sampled initial diameter $D_s$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 64 angles | .1236082742 | 1.04003118 | .0000316198554 | .52006788 | .52743535 | 9.88846854 |
| 120 angles | .1236082742 | 1.04003118 | .0000316198554 | .52503931 | .53789038 | 9.88846854 |
| Fresh 136 angles | .1236082763 | 1.06407600 | .0000360184443 | .51806957 | .52316921 | 9.89479513 |

The 136-angle rule located its largest curvature at the upper shoulder $(.6976744186046512,3.159472011780076)$. Its negative-normal moving/moving ball pair at phase index 64 ran from upper $(.5915945945945946,3.1826951574742592)$ to upper $(.6186216216216217,3.1826951574742592)$. Positive defects measure the excess $2s(0.1D_s)n\cdot(Y-X)-|Y-X|^2$. The values of the two fitted parities and the diameter use finite material samples. Continuous reach, material amplitude relative to the whole diameter, positive rigid-registration shape distance, and fixed-metric convergence remain open.

[Public run 46512837023, job 142180454859](https://github.com/Rogerhu12/math-research-public/actions/runs/46512837023/job/142180454859), head `b9cda0c394829117d7cbf998ff319ecfc1409823`, finished 21:10:05 UTC. The returned shoulder coefficients and summary are in artifact `15424335788` (8086 bytes, SHA-256 `dd4f27e0b2c514651321fedaa53ebc984bb11ca6bea19ead53e3a27f187d7804`).
