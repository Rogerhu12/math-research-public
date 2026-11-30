# Seven measured spatial changes from the released noncircular waist

The complete H9 solve used the same retimed metric `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`, the original marked disks and the H8 body with 37 accepted spatial changes. Six coupled waist/bridge updates and one odd-support width seed were accepted. The resulting shell has 44 accepted changes on this branch. Of the twelve separately evaluated odd-support seeds, only the axis $\pi/2$, support ending at $y=.70$, and fraction $.35$ met both working-grid gates. The optimizer also recorded 90 coupled finite trials. The separately running cylindrical-radius construction started from H8's 37-change body.

| Held-out whole-shell observable | Incoming H8 body on this grid | Final H9 body |
|---|---:|---:|
| Peak relative Gram error | 0.9237693484036001 | 0.9263344931525076 |
| Peak absolute curvature times $.1D_0$ | 3.2269751884745794 | 2.535674600910132 |
| Least sampled squared signed-ball clearance | −0.04215768218150717 | −0.05026344647167923 |
| Best tested bidirectional image separation | 0.8159721285986403 | 0.8167635378776698 |
| Its comparison phase (radians) | 2.796017461694916 | 2.796017461694916 |
| Half-turn separation | 0.8123826221924157 | 0.8091017007125771 |
| Reference diameter $D_0$ | 3.1632157392759064 | 3.167015355646998 |
| Joint image and normal-ball residual | 0.20905981757828995 | 0.22387507354852798 |

Both columns use the same 49-by-55 held-out grid definition plus all additional radial joins and phase candidates. The final radial, mixed and angular signed normalized Gram discrepancies at their respective peaks were $+0.9159205716002494$, $+0.8531632667408032$ and $-0.34205020364935323$. Their actual $(y,p,\beta)$ were $(.56,.6660176425610362,2.419026343264141)$, $(.29,1.4656957725657107,0)$ and $(.3763265306122449,2.1511341697125745,1.0053096491487339)$. The largest seam discrepancy was $4.547473508864641\times10^{-13}$, the open-waist Gram error was $8.881784197001252\times10^{-16}$, and the grids found zero identical distinct vertices. Across seven signed two-direction differential checks the largest relative error was $4.904993410460322\times10^{-8}$. Peak curvature improved on this independent grid; the Gram tolerance, rolling-ball and $.3D_0$ image requirements remain open.

The original public job concluded successfully at 13:35:08 UTC on 2026-11-30 after printing `science budget`. It measured the seventh accepted state again before the final save. It charged 23,163 new named operands and 2,784,578,851,291 exclusive scientific nanoseconds. The original accepted controls and registered waist are in the run artifact. Run 46422122999, job 141859674466, head `757c6d0523e730e5918112cd02a180544c761853`, artifact 15383177660 (1,603,930 bytes, SHA-256 `1b6872cc916907d755a1117303df46af590639fe58e923f24c748732de111977`). [Public run](https://github.com/Rogerhu12/math-research-public/actions/runs/46422122999)
