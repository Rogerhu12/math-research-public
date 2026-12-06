# The compensated thin-lid lobe under complete angular registration and physical boundary-energy stresses

This computation uses the exact integral map from the [five-junction record](2026-12-06-the-five-thin-lid-seam-images-separate-the-true-positive-transverse-diagrams-from-the-failed-interpolated-axial-clock.md), evaluated with compensated acceleration quadrature. The later finite closed-form radial-clock construction defines different maps. All angular tests use the original hard Enneper functional phase and static complete lower mouth. The new data retain both the position and full two-jet of each moving candidate.

## Five actual spatial maps on three radial layouts

Run 47641520435 retained the entire initial shape and its strictly positive quintic angular probability density on \(101\times37\), \(151\times53\) and \(201\times79\) grids. Density controls exceed .18308. Artifact 15984333689, 3791126 bytes, SHA256 `5dbfc2ef7e46941d1baeb81f80dac064c404ce5b1e1664c9b378646de154ca1d`. The initial batch inverse missed its residual cutoff at individual points after 15 Newton updates. Phase three had already completed the first layout, artifact 15984920805, 526555 bytes, SHA256 `7d94837c1ec598b8b3ff3dea4503d07e4180b706a0e1f0372171fffe94e86eb2`. Run 47642705180 restored those four completed blocks, froze each converged scalar root, and bisected the remaining positive angular lifts inside their true turns. It completed all twelve moving layouts at four phases. The largest full metric error over the three layouts was 2710.109735. The largest sampled curvature magnitude was 2.000791571. The smallest hard/self signed gap was \(-1.84\,10^{-15}\), and the lower/static pair minimum was zero. A simultaneous least-maximum perturbation of complete latitude rotations and translations retained zero finite steps under all of the physical acceptance tests. Job 146061629195, artifact 15984484308, 34528657 bytes, SHA256 `82c2340d81c17e815459a4d8562931ee8ad36cb27d2a18c40b071efe3bf3a02d`. Its work, held and independent arrays preserve five full actual fields and the attempted finite-pose history.

## Boundary forms and independent material flux

Write \(A=\sqrt{\det G}\,G^{-1}\). The primal trial functions are cubic radial splines times complete angular Fourier functions. Traces include a unit potential difference between the two boundary circles and the independent first three angular harmonics on each of the two ends, making 13 data. A dual trial current \(J=(\psi_u+c,-\psi_x)\) includes a free mean period \(c\). For each trace the two finite variational problems are
\[
 U=\min_{P|_{\partial}=b}\int dP^\top A\,dP,\qquad
 L=\max_{\psi,c}\left(2\int_{\partial} b\,J\cdot n-\int J^\top A^{-1}J\right).
\]
These formulas apply to the continuous energies when all integrals are exact. The computations use angular trapezoidal quadrature and positive radial weights on the retained surface samples, chosen to integrate the degree-five Green pairing of the two spline spaces exactly. The initial version used unaligned spline breakpoints: the constant flat-cylinder test missed \(2\pi/5\) by \(1.85\,10^{-5}\) and stopped before any original shape solve. The corrected version passed that test and verified that the integrated squared primal–dual flux discrepancy agrees with \(U-L\). The tabulated curvilinear-surface values still depend on quadrature. They are numerical diagnostics, without an interval bound on the continuum conductivity integrals.

| Initial layout | Primal constant-difference energy | Dual energy | Actual flux discrepancy | Minimum sampled derivative of the increasing primal height |
|---|---:|---:|---:|---:|
| 3737 points | 2.73508118 | 1.41001768 | 1.32506350 | −.001360 |
| 8003 points | 2.63754999 | 1.44527478 | 1.19227521 | .002527 |
| 15879 points | 2.63956362 | 1.49792466 | 1.14163896 | .002829 |

Run 47643293404, job 146062349004, artifact 15984532900, 40474923 bytes, SHA256 `e5c23e8c7f8f5225cd191e7e933017b994bb449b783f97157dda2efff91521bf`. Each layout contains the physical six-jet and \(G\), the continuous radial/Fourier coefficients and knots for every potential and stream, their six scalar traces, both capacity fluxes, the local energy discrepancy and the quadrature weights. For the independent layout the raw increasing harmonic height has sampled radial derivative between .00282867 and .79049581. Pairing this height with the normalized dual conjugate gives sampled minimum area determinant \(-.02985155\) and a maximum hard boundary angular mismatch .626523. That combined chart fails the positive orientation requirement.

## Physical shape steps with both boundary stresses

For a generalized boundary ray \(b\) and covector \(h=dP\) on the primal branch or \(h=A^{-1}J\) on the dual branch, the derivative of its optimized energy is \(\int h^\top\delta A h\). Here
\[
 \delta A=\tfrac12\mathrm{tr}(G^{-1}\delta G)A-
              \sqrt{\det G}\,G^{-1}\delta G\,G^{-1}.
\]
The actual displacement basis has three independent Cartesian components, quintic radial splines, and angular harmonics through four. It fixes both hard boundary two-jets. Each LP includes both forward and reverse boundary ratios, the current generalized metric rays and the actual principal-curvature derivatives. Finite steps recompute all three complete layouts, both signed sphere clouds and the six static-body orders. The initial reference is frozen during these particular steps.

| Phase | Largest fine generalized eigenvalue of \(L_t\) relative to \(U_0\) | Largest fine generalized eigenvalue of \(L_0\) relative to \(U_t\) | Fine full metric error |
|---|---:|---:|---:|
| \(\pi/8\) | 1.050570 | 1.045213 | 430.7353 |
| \(\pi/4\) | 1.285247 | 1.283771 | 907.7805 |
| \(3\pi/8\) | 1.457967 | 1.408658 | 1777.3875 |
| \(\pi/2\) | 1.482748 | 1.376881 | 2341.4829 |

The work layout gives 1.233799 and 1.159582 at the terminal phase. This material variation across layouts matters for any proposed rigorous claim. On each working surface the true independent finite differences of optimized primal and dual energies at the retained eigenvector matched their Cartesian shape derivatives within \(7\,10^{-10}\). None of the four finite shape directions passed the simultaneous acceptance tests. Run 47643463339. The four complete fields, operators, boundary rays, solved streams, zero accepted controls, and true response histories are retained in artifacts 15984424934 (3619894 bytes, SHA256 `69aee25549b048abb3f94b55d6dea3d69fe45649f3cdf6792587b43bbe6afb1d`), 15984474510 (3624717 bytes, SHA256 `8570085d5f3c4c6983f53f325398b2f320a5ea85a4ee8d16b189bdd82b6a7564`), 15984778650 (3630283 bytes, SHA256 `76e7398acd45c11474c33a6fd73c2d68f2c1f6635b1c8106cac67681fc3c33ec`), 15985190797 (3631132 bytes, SHA256 `b324a9b4f566a0551a81dd411340bd3c72db08b254b2ee7096c5bbbcf214ffd3`). These values motivate a different initial geometry or more effective physical shape degrees of freedom. They do not exclude arbitrary nonaxisymmetric closed realizations of a common metric.
