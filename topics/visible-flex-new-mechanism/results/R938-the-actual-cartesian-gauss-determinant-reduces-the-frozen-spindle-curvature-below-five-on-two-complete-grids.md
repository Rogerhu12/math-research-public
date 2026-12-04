# The actual Cartesian Gauss determinant reduces the frozen spindle curvature below five on two complete grids

**Computed result.** Starting from the [two complete signed spindle charts](R938-the-frozen-spindle-admits-a-short-negative-cauchy-continuation-and-a-lower-curvature-complete-world.md), twelve new Cartesian updates reduced the maximum measured normalized metric errors from $0.26591233$ and $0.26524954$ to $0.23622636$ and $0.23619335$. The maximum measured absolute principal curvatures decreased from $5.43006914$ and $5.43251826$ to $4.99783989$ and $4.99788800$. Both registered hard rims retained all six Cartesian position and derivative traces. The material metric descriptor is still `62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77`, the two-pole diameter lower bound is $2H$ with $H=1.219982696097145$, and the necessary physical curvature bound is $5/H$.

For a candidate immersion, write its first and second forms in the two target unit directions as $I$ and $h$, with the outward normal $X_u\times X_t/|X_u\times X_t|$. The working Gauss residual was $K_X-K_g$, where $K_X=\det(h)/\det(I)$. At a fixed material label its derivative was taken as
$$
 \delta K_X=\frac{\operatorname{cof}(h):\delta h-K_X\,\operatorname{cof}(I):\delta I}{\det I}.
$$
Here $\delta h$ includes the motion of the normal in the actual Cartesian frame. The second new row used $K_g/B+\kappa_{\max}(X)$ on $K_g>0$, for the constructive choice that the outward second form is negative on each positive-curvature island. The generalized eigenvectors were normalized in the actual first form. The two signs of the determinant residual and the signed curvature row were independently compared with centered Cartesian differences on the first new direction. The largest absolute derivative discrepancy was $9.37\times10^{-7}$ with derivative magnitudes up to $2533.02$.

| Physical measurement | $218\times173$ | $234\times218$ |
| --- | ---: | ---: |
| Normalized Gram error | 0.23622636 | 0.23619335 |
| Largest absolute principal curvature | 4.99783989 | 4.99788800 |
| Curvature times the two-pole diameter | 12.19455637 | 12.19467375 |
| Negative and positive normal-ball penetrations | 0.02701661, 0.00536656 | 0.02703044, 0.00532243 |
| Minimum area ratio | 0.82656963 | 0.82651884 |
| Largest absolute Gauss residual | 10.89006830 | 10.89006830 |
| Largest positive-island signed curvature deficit | 4.67965711 | 4.18336841 |
| Count with an outward principal curvature $\geq0$ on $K_g>0$ | 6,635 | 8,958 |
| Largest six-trace change on either rim | 0 | 0 |

On both grids the worst Gauss discrepancy occurred at $t=0.0136224426$. The world gave $K_X=-10.90324294$ where $K_g=-0.01317464$. The worst signed curvature deficit occurred near the other seam at $t=0.87997225$ and $0.89027030$. On the first grid its actual principal curvatures were $-0.854559$ and $4.670047$ where $K_g=0.039388$. The maximum defect decreased while the number of samples with at least one incorrect sign increased. These spatially distinct discrepancies obstruct acceptance of this numerical world. The positive-island branch remains a choice in the construction. Neither its finite deficits nor the measured curvature-diameter product exclude other immersions on this fixed material.

The 648 new spline and Fourier coefficients were shared between the two charts. The optimizer performed 35 linear programs across twelve new directions, evaluated seven amplitudes per direction and accepted all twelve directions. The accepted amplitudes were 0.07, 0.07, 0.13, 0.07, 0.13, 0.035, 0.035, 0.035, 0.13, 0.13, 0.13, 0.13. Both old Cauchy continuations and all previous world updates were consumed exclusively through their saved states. The true diameter/reach and $10^{-6}$ normalized metric test remain unsatisfied.

[Official run 47283440287](https://github.com/Rogerhu12/math-research-public/actions/runs/47283440287), job `144874304052`, head `783af16a9a83cde8741a22df97feff7717396703`. Inner time 77258929675 ns. Enclosing call 77822481837 ns. The operator, entry, configuration and workflow blobs are `f9d79aefa8dad7244acfd16c0c88ab77548bbf9a`, `684d6c9817eda049feba1a030e64dce45198bb0c`, `33470d1019e6466c2fa75e9af0b672484e8fe295`, `6aa833cd6738f5d784f5d1a0ab0f061b5ec18057`. Configuration SHA-256 `3cba61b399c211f80c3808a60820ece5abdaf2cc9552db52c30be63acfc09f6e`. Artifact `15815739730`, 17953930 bytes, archive SHA-256 `4a6a1a1706b7145fddf3291496482495a9409f0830bea63aa2c4c586966f23a6`.

| Complete member | Bytes | SHA-256 |
| --- | ---: | --- |
| `physical-determinant-controls.npz` | 18336 | `5d78047038e3471fdaaf5113574b2dc28296e240fffdbef00aee9cb917046fa8` |
| `summary.json` | 587866 | `aa2ba93cb1ee3c881ec9a65792dd8d36b31e9af7a86a33b4ec7e64195d6791c0` |
| `whole-spindle-after-physical-gauss-exchange-0.npz` | 7542359 | `08a1385db074415f26692ffcb7415fa1c22c5d1758acc519582d42c445bca034` |
| `whole-spindle-after-physical-gauss-exchange-1.npz` | 10373614 | `9782166c6282246144a31ee48150dd2fb10b5e549dad4ad5da950560ef9d20e2` |
