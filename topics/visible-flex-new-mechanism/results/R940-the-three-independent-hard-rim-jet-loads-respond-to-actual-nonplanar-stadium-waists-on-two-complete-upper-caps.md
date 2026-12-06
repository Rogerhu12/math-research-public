# Three independent hard boundary loads on two complete upper stadium caps

Four genuine nonplanar waist controls were applied to the two previously saved complete asymmetric cap fields. Each controlled waist extends across the common negative-curvature strip to its outer edge. The physical input there consists of $w_0=\delta X$, $w_1=\delta X_v$ and $w_2=\delta X_{vv}$ at $v=.30$. These are Cartesian vector fields on the same material circle. The phase-dependent angular shift is already included.

| Time | Derivative for the Gram residual | Derivative with active curvature rows | Hard amplitude giving smallest held Gram error | Held maximum Gram error | Held maximum absolute curvature |
|---:|---:|---:|---:|---:|---:|
| $.025$ | $-.018712708$ | $-.018460757$ | $+.004$ | .024760967 | 1.074681968 |
| $.10$ | $+.030803319$ | $+.090490664$ | $-.004$ | .089800616 | 1.322493185 |

The signed derivative refers to the frozen, weighted finite projection defined below. The maxima in the last two columns come from the spatial maps after applying the true boundary input and the full responding spatial coefficient step. At $.025$ the best tested Gram error decreased from .024793093, while the curvature rose from 1.074560543. At $.10$ both quantities decreased from .089803373 and 1.322621968. The changes are small compared with the remaining metric and curvature gaps.

## Boundary work and independent checks

Let $M$ be the derivative of all weighted residual rows in the actual spatial cap coefficients. The Gram-only case uses the three Gram entries. The second case adds the active signed principal curvature rows. For residual vector $r$ and spatial regularizer $D$, the stored dual vector is
$$
p=r-M(M^TM+D)^{-1}M^Tr .
$$
To evaluate its work on the rim, differentiate the actual Gram matrices and ordinary principal curvatures in the reference orthonormal frame. Return these derivatives to the native spatial 2-jet and apply the transpose of the same hard lift and its physical partition. On the 1,024 original periodic nodes this gives three loads
$$
g_k=b_{k,0}-\partial_s b_{k,1}+\partial_s^2 b_{k,2}.
$$
The arrays already include their discrete weights. The summed virtual work is $\sum_{k,i}g_{k,i}\cdot w_{k,i}$. The Fourier differentiation and its transpose use the same Nyquist convention. Evaluating without this angular integration by parts on independently generated smooth vector traces reproduced all four virtual works to $8.1\times10^{-13}$. Total rigid-rotation work was below $1.2\times10^{-15}$. Independent centered differences on the two pairs of true controlled rims reproduced the sign and size of the reported derivatives.

The remaining interior coefficient works $\|M^Tp\|_2$ for the Gram-only rows were .0012753 and .0519895. These are numerical boundary loads for the regularized finite coefficient space. Use of an exactly self-equilibrated continuum membrane stress requires a separate interior equilibrium calculation. With the physical coefficients frozen, the worst transition on the cap was insensitive to all four hard perturbations because its support lies beyond the hard lift. Releasing the cap coefficients produced the changes in the table.

## Data

Run `47698625635` used actual full-cap fields from `47698218787` and the independently developed waist data from `47695674616`. Its source was `2d5ff207740dc06ed3194f4d73003e8d37e6b3a3`, blob `5f044ffe7547a6a48166e68e8f472c9ac12a7686`. The workflow was `798ac17c6c0bea5e432b90bd5f90d25f38f4014e` and the trigger was `668e9fde4f581c1d141de7bc7b3baf6946f1e5fc`.

| Time | Job | Artifact | Bytes | SHA-256 |
|---:|---:|---:|---:|---|
| $.025$ | 146237276211 | 16007893919 | 1,244,008 | `59cfbb953e1c0165c86489d8a1cde1655be7294150d0702735d8425382f871b4` |
| $.10$ | 146237275884 | 16008471553 | 1,239,159 | `c4751e0153876ffb482f524f9857150caa86c0eec4803456845e040c46b042e2` |

Each artifact contains the Gram-only and Gram-plus-curvature rim loads, their half-turn parity components and the initial and responding coefficients for each physical control. The two known lower strips, common reference and full held cap data can be reproduced from the verified hashes in the workflow.

[Boundary work and physical trial source](../scripts/r940_pull_the_complete_asymmetric_cap_gram_and_focal_residuals_back_to_the_three_true_shifted_boundary_jet_fields.py) · [Two complete reference fits](R940-two-complete-asymmetric-high-caps-carry-the-shifted-hard-two-jet-and-localize-the-largest-physical-strain-to-their-transition-zones.md)
