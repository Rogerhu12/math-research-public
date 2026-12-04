# A registered squared distance develops a complete annulus but misses the material metric and thickness

The first squared-distance search changed one scalar field and one common rotational metric on the annulus between the native ruled shoulder and the selected scale-0.5680362933 polar donor. The two independent developments of the same saved field have relative Gram errors 0.736975 and 0.737205. Each contains a sampled penetration of a radius-0.25 normal ball. These measurements disqualify this particular finite spatial trial. The family in which the polar disk itself can change remains open.

## Scalar field and material radius

The meridian length is 1.05. The radius, its physical slope and its physical second derivative at the left rim are 0.8193743055868251, 0.038052729489629455 and 0. The corresponding values at the right rim are 0.3783694009168971, −0.7458617773788708 and −1.172637660365885. The optimizer changes the interior radius through quintic splines. Eighty scalar coefficients and eight radius coefficients give a total of 88. The reference point for the squared distance is (0,0,0.61).

The scalar and its five derivatives at each material end come from the same true donor position. At the initial work angles the absolute scalar trace errors are bounded by 4.22e-15 on the left and 1.12e-16 on the right. The original signed support has sampled minima 0.46828 and 0.58283 respectively. The discrepancy between its square and the squared support computed from the finite target metric is at most 9.52e-10 on the left and 1.67e-16 on the right.

One weak Poisson solve was tried at five amplitudes and amplitude 0.1 was retained. Seven joint linear programs each received an updated center. All 35 finite line-search evaluations completed and one trial per program was accepted. The successive accepted amplitudes were 0.33, 0.12, 0.12, 0.12, 0.12, 0.04, 0.04. The work objective after each of these steps was 11.406760, 11.059155, 10.810343, 10.443157, 9.993944, 9.896230, 9.801933. No Gauss-front solve, old convex-support fit, polar-donor search or shoulder PDE occurred. The complete scalar and radius parameters occupy 58,540 bytes, SHA-256 `53b9f8bcedf282c70ab9c864c810c19a6f02b72cdd4b0136f8c9572b677730c9`.

| Scalar diagnostic | First independent grid | Second independent grid |
| --- | ---: | ---: |
| Maximum absolute Gauss-equation residual | 5.624670624207657 | 5.624579854568325 |
| RMS residual | 1.333815514717988 | 1.3641161490986948 |
| Smallest squared support | 0.11904054522689916 | 0.11909237876405473 |
| Negative part of smallest eigenvalue of identity minus Hessian | 1.144749374675065 | 1.144809048107416 |
| Excess over curvature times support | 0.3747990882965233 | 0.37508504719287106 |
| Largest intrinsic Gauss curvature | 3.1120577150514785 | 3.1120577150514785 |

The complete local Bernstein coefficient checks in floating arithmetic give lower bounds 0.3783694 for the radius, zero for its negative second derivative and 4.88127 for sixteen times the radius plus its second derivative. A directional difference check on the merit fields agrees within 8.53e-10 for the scalar Gauss residual, 1.99e-10 for squared support, 4.54e-10 for intrinsic curvature and 1.33e-7 for either eigenvalue.

## Two recovered spatial developments

The original spatial pass encountered an undefined local radial step array in its reporting code after evaluating the first grid. The selected parameters and the two scalar validations had already been archived. The recovery used those exact parameters and their saved hard spectra. It performed zero prior Poisson solves, linear programs, trial amplitudes or re-evaluations of the failed spatial layout. The two new physical layouts use radial midpoint integration and actual evaluations of the complete registered world at four neighboring material angles for angular differentiation.

| Actual physical diagnostic | First layout | Second layout |
| --- | ---: | ---: |
| Radial stations × material longitudes | 192 × 117 | 266 × 177 |
| Maximum relative metric error | 0.7369746108354343 | 0.7372046011819235 |
| Smallest relative metric eigenvalue | 0.48804513774935987 | 0.4880285110464553 |
| Largest measured absolute principal curvature | 862.2896615969621 | 7234.400847066878 |
| Largest measured radius from origin | 1.1979567489685388 | 1.1979022353878164 |
| Two ordered radius-0.25 ball defects | -2.627025422104681e-8, 0.008109642408065387 | -3.486084319227301e-8, 0.007725934866188201 |
| Terminal position discrepancy before the frame correction | 0.49005834226052514 | 0.49006689140688126 |
| Maximum terminal correcting rotation in radians | 1.0037437401150135 | 1.003612866002652 |
| Maximum squared-distance identity discrepancy | 2.4424906541753444e-15 | 2.6645352591003757e-15 |
| Two-stencil disagreement in the angular second derivative | 2.050995569314775 | 19.35903349002953 |

Each ball evaluation included 2,820 actual sampled points from the annulus, cap, rim, pole and reflected pieces. Neither field needed squared-support regularization or the near-half-turn interpolation. The large difference in measured curvature peaks and the angular stencil discrepancy preclude a converged pointwise curvature estimate. The physical first-form failures are already visible at both resolutions. The largest six physical residuals at the two seams, in order position, meridian tangent, longitude tangent, meridian acceleration, mixed acceleration and longitude acceleration, are recorded separately in the two world results. The largest lower longitude-acceleration discrepancies are 1.0661 and 0.7222. At the upper end they are 5.94e-6 and 6.72e-6. Numerical donor trace matching and this physical derivative validation have distinct error budgets.

## Public records

The first [run 47329785471](https://github.com/Rogerhu12/math-research-public/actions/runs/47329785471/job/145030185246) ended at the reporting error. Its outer time of 5484482520 ns includes inner science time 4785577224 ns. The [recovery run 47330140628](https://github.com/Rogerhu12/math-research-public/actions/runs/47330140628/job/145031428562) completed successfully. Its outer time of 8525493814 ns includes inner time 7800538327 ns. The trigger commits are `5ff6315eb3c992c1a041a5b96972ea762857ae63` and `45fe7469b5a87ae3339b0bd5952c982cc7b84962`. The original source, development, entry, configuration and workflow blobs are `2cf9782de736b5c278fd6df8468b94ed028e5f93`, `6468fb9be4338de1f820e774be8f1a6d3ac9bf72`, `a420cc2f72728a02fd11c51aace107732d1f0122`, `07257d91a20c9c33f9d2403bc8b81dcfde9a10a1`, `5d237755daec427b06dc4d3afd33dccbeef4acdf`. The recovery entry, configuration and workflow blobs are `a36bb6fc0a3b783f59ce29849965a23c501b6b98`, `4ff799fea5304a35f6cdd0dcd1f7a0b4301f8e59`, `058c2d7c2150cc1e55f8b6f33465ce735e207616`.

| Stored object | Bytes | SHA-256 |
| --- | ---: | --- |
| First archive 15838817149 | 599718 | `8d2b3be0eb0100a1d6983df4c974092e1238a291a5092b86f1139f4af7070e4f` |
| First summary | 48369 | `a85d270e19c5a8ac112ac27b419791b7db6431a5527db9b6a51fc4dc53ea1ca6` |
| Recovery archive 15839242442 | 15920687 | `7c3b17b25420c5d3361fd2c5c39bda57bc8e326d8dfa8e605c8f6327774f3a3e` |
| Recovery summary | 4924 | `0cb607d46f6f660bf22c7f4b1f8f1dff218ae731c383957e2ea2f059ea9aad90` |
| registered-scalar-whole-world-0.npz | 5139370 | `4bf3c50c1bd469abfa7046272329cd999a5e40817b5f7a9211ec555f93781c21` |
| registered-scalar-whole-world-1.npz | 10774554 | `086862275b32b23fa8ba4388bf45e7b5e9ae7377017c51247320ef129ab267ec` |

The two complete world arrays include the six physical derivatives, normals, transported frames and terminal corrections. The original archive preserves each fitted direction and the scalar state after each accepted step.
