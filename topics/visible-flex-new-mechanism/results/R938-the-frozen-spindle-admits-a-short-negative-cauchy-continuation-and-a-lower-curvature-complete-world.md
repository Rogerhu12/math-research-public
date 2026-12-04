# The frozen spindle admits a short numerical Cauchy continuation and a lower-curvature complete world

**Computed result.** The compatible material metric of the earlier [clock selection](R938-a-new-hard-compatible-spindle-metric-clears-both-true-diagonal-obstructions-before-the-next-whole-shape-step.md) is fixed throughout. Its descriptor SHA-256 is `62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77`. The two material charts of [the preceding complete world](R938-ten-physical-extremum-updates-resolve-the-entrance-and-central-errors-on-the-same-frozen-spindle.md) supplied the starting shape. The two permanent registered seam locations and their first and second Cartesian derivatives agree with the preceding input on both returned grids.

## Short initial continuation

The integral enclosure places the whole interval up to each consecutive cell endpoint in strictly negative $K$. The last certified endpoint is $3855518705985849837301240945417327/2658455991569831745807614120560689152$. The following endpoint is $15709789720258087181150706232989685/10633823966279326983230456482242756608$ and that cell has $K\in[-1.35\times10^{-4},1.35\times10^{-4}]$ with outward rounding. The endpoint used for the new physical evolution was rounded down to $t=389307/268435456$. This is a lower bound for the length of a negative interval in the original $t$ coordinate. A zero of curvature need not be present in the following cell.

The two independent new Cauchy continuations start at the same paid 32,768-angle shoulder frame. The initial data preserve the finite shoulder's physical circumferential and mixed second-form components in the new radial coordinate. The radial second-form component follows from the new $K$. At 27 radial stations the two angular resolutions advanced 54 and 87 steps, respectively, with maximum measured CFL number $0.271$ or less. The maximum raw Gram errors were $3.067\times10^{-9}$ and $1.351\times10^{-9}$, and the maximum absolute principal curvatures were $3.391077$ and $3.391098$ after upward rounding. At the final station the fine curvature was $3.390868$ or less and the angular frame-position second derivative discrepancy was below $3.987\times10^{-5}$. The data below are the largest differences on each of the two original material grids in the order $X,X_t,X_u,X_{tt},X_{tu},X_{uu}$.

| Grid | Position | First radial | First angular | Second radial | Mixed | Second angular |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 6.54516e-13 | 2.37591e-10 | 1.38912e-9 | 5.83440e-7 | 7.71232e-8 | 1.37004e-5 |
| 2 | 1.21304e-12 | 1.35047e-10 | 5.33506e-10 | 3.20518e-7 | 1.37409e-7 | 2.29731e-5 |

The curvature enclosure concerns the fixed mathematical metric. The two Cauchy maps use the archived finite shoulder and numerical transport. The interlevel differences quantify grid agreement here. They do not certify a uniform spatial $C^2$ error bound against the analytic shoulder or its extension.

## Shape update on the whole material annulus

For the new trial directions all connected positive-curvature regions were assigned the negative second-form sign relative to the outward normal $X_u\times X_t$. Regions of negative curvature allowed both eigenvalue assignments. Inside the resolved negative prefix both full registered grids supplied Cauchy targets. The angular and radial derivatives of each new complete physical world come from the same Cartesian position. A clamped spline and Fourier correction with 540 coefficients preserved all six seam traces. Each of eight new least-squares directions used three blocks of rank 180 and 120 active physical rows. Each direction was tested at six amplitudes on both working grids. The selected amplitudes in order were 0, 0.37, 0.2, 0.1, 0.1, 0.1, 0.1, 0.045. No previous shoulder integration, clock choice, or physical optimizer step was repeated.

| Whole-world check | $218\times173$ | $234\times218$ |
| --- | ---: | ---: |
| Maximum normalized Gram error | 0.26591233 | 0.26524954 |
| Maximum absolute principal curvature | 5.43006914 | 5.43251826 |
| Curvature times the two-pole diameter lower bound | 13.24918077 | 13.25515654 |
| Largest sampled excess inside the negative normal ball | 0.03842271 | 0.03843518 |
| Largest sampled excess inside the positive normal ball | 0.00775826 | 0.00844644 |
| Minimum area ratio | 0.86312676 | 0.86312676 |
| Largest sampled absolute Gauss residual | 13.30516421 | 13.75706748 |
| Largest $K/B-\min_i(-\kappa_i)$ on the positive samples | 5.12266479 | 5.00831537 |
| Positive samples with at least one nonnegative outward principal curvature | 5,950 of 20,721 | 7,924 of 27,943 |
| Positive samples with both principal curvatures strictly positive | 82 | 106 |
| Maximum change among both seam traces in all six fields | 0 | 0 |

Here $B=5/H$ with $H=1.219982696097145$. The largest curvature occurs at $(t,u)=(0.08942395,2.42692868)$ and $(0.08941051,5.57138609)$. On the second grid the shape eigenvalues there are $-0.388827$ and $5.432518$, with actual Gauss curvature $-2.112308$ against target $-0.01827345$. On the early band the fine grid gives $5.153678$ at $t=0.00857802$, beyond the certified negative Cauchy prefix. On the full material the curvature-diameter target is $10$ and the normalized metric-error target is $10^{-6}$. Both remain open. The positive-sign counts are diagnostics of this selected immersion. They do not exclude a different full immersion on the same metric.

## Reproducibility

[Official run 47282674240](https://github.com/Rogerhu12/math-research-public/actions/runs/47282674240), job `144871812391`, fixed head `8e33892551c24c6ef36b29c9abd63cc23e014f4f`, return code 0. Inner computation 35873226692 ns, enclosing call 36427794846 ns. The five source/config/workflow Git blobs are `d13415211b5377d0c65c8e400eda1815c1534c44`, `90cf343a23c57e8f2f714b5f4b3a2c406679995b`, `093b2914ce104df32e59416f2cd017bb8b86e2f3`, `dc4d2a9f14bc3e3369d9a4fea0642ce32b6befac`, `62efb3caa71bef488656ae052718cc50d51909f6`. Configuration SHA-256 `1578da23f6e9c84b2439d324a2e318246bed8d83094c82f10e9f939b2725e3e9`. Artifact `15816515188`, 17961017 bytes, ZIP SHA-256 `524d4237196d896292556a55b7576394e67df7667acb9414d480067049b2b14c`.

| Restorable member | Bytes | SHA-256 |
| --- | ---: | --- |
| `complete-signed-cauchy-spindle-0.npz` | 7534925 | `d8d7dcfa1c443e71ee6fb60943f3f56b0312cbcb82385367b97cf4b1cb070c93` |
| `complete-signed-cauchy-spindle-1.npz` | 10367610 | `d386e9f48db7416f43b900c6a540facbbbcc42c158d16df4805db67d0fe92c8c` |
| `new-fixed-clock-negative-cauchy-0.npz` | 50817 | `52e065e5c67fb24c9d59a8ef877c3f07bb637d50735710a71cff426cc3821e93` |
| `new-fixed-clock-negative-cauchy-1.npz` | 64813 | `0af079905b5f2ead841b214c4f12dddefc89a2745b6527739d2d8a8bc22d45bd` |
| `signed-cauchy-projection-parameters.npz` | 12970 | `644d2fbe5c9ae6357de59ef6ce5d5bead441ea9e21aafb33c9d954ec18015a81` |
| `summary.json` | 301673 | `6d72840ff9281d09a6e0215a65762c2402491359c4606ed3d552fc1b7fcda758` |
