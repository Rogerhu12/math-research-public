# A full angular clock nearly attains the fixed-leaf obstruction

The sixteenth calculation used the same ID 3 physical position as [the single-patch return](R938-one-transported-waist-patch-on-the-fourteenth-physical-radius-sphere.md). On the independent grid its new angular clock gave a necessary common-metric error of 0.4977455971. Every angular clock preserving those material latitudes already has a lower bound of 0.4977455117 at the observed physical points. A physical change of radius brought the two readings to 0.4727247349 and 0.4727246305, respectively, but failed the held geometry budget. Pure relabelling at fixed latitudes has essentially exhausted the reduction measured by this test. [Official run 47166561520](https://github.com/Rogerhu12/math-research-public/actions/runs/47166561520)

## What was measured

The source read the archived coarse and held original position, its two first derivatives, and its three second derivatives. It changed the radius by a positive factor and used a single periodic trigonometric longitude with cubic radial splines. It differentiated the deformed position and the inverse material clock at the actual original labels. No interpolation of XYZ, old shape fit, old Green solve, forced solve or new Green solve was performed. The work grid contained 107 × 112 points and the held grid 154 × 208. All 3,315,312 unordered pairs of held positions lying on individual rings were used. For the one-sided comparisons to the initial phase the actual material separations were taken modulo the half-turn.

| Physical choice | Grid | Necessary tolerance for any common metric | Lower bound under every longitude change on these leaves | Worst measured relative change from initial phase | Largest absolute curvature | Minimum support | Maximum radius |
|---|---|---:|---:|---:|---:|---:|---:|
| Bare | Coarse | 0.519003568 | 0.497799372 | 2.158035004 | 3.388822982 | 0.311833529 | 1.463273047 |
| Clock | Coarse | 0.497799372 | 0.497799372 | 1.982472117 | 3.388822982 | 0.311833529 | 1.463273047 |
| Physical radius and clock | Coarse | 0.472814528 | 0.472814528 | 1.793731250 | 3.436234344 | 0.314233839 | 1.454125558 |
| Bare | Held | 0.519837886 | 0.497745512 | 2.165259904 | 3.415343635 | 0.311773995 | 1.463267349 |
| Clock | Held | 0.497745597 | 0.497745512 | 1.981544252 | 3.415343635 | 0.311773995 | 1.463267349 |
| Physical radius and clock | Held | 0.472724735 | 0.472724630 | 1.792619736 | 3.455978477 | 0.314144579 | 1.454077528 |

At fixed meridional coordinate, the Schur complement $D=E-F^2/G$ is the minimum squared speed with unit meridional velocity over all choices of relative angular velocity. It is unchanged by every smooth reparametrization of longitude, including a latitude-dependent one. Applying the two endpoint metric inequalities to that minimum gives the lower bound $(D_{\max}-D_{\min})/(D_{\max}+D_{\min})$ on a ring. Half-turn symmetry places an unordered pair of angular labels in a common quarter-phase interval. This obstruction belongs to the specified foliation of the given physical sphere.

The full Fejér arclength seed was selected. Its reported uniform density bound was 0.80720898. The angular-only optimization accepted no additional step. Joint control of 48 physical and 40 angular coefficients then accepted one half-size least-squares direction. The following iteration accepted no step. The new physical positions moved by up to 0.0172895 at the held labels. The reported full clock-density bound was 0.81924132. The maximum measured discrepancy of the chain-rule curvature with its independent computation was $7.33\times10^{-14}$. The open waist and polar collars had exactly zero reported six-jet discrepancy from the original.

For the changed physical surface the product $0.2 R_{\rm sample}\,\kappa_{\max,\rm sample}-1$ was −0.00065676 on the coarse grid and **+0.00505213** on the held grid. By central symmetry the diameter is at least twice the largest *sampled* radius. The sign reversal therefore matters for the held candidate. There is no continuous positive reach certificate or exact common metric for this candidate. For the angular-only map the same held product was −0.00048783. It retains the original physical image, with the four-axis witness lower reading 0.95060563. A different foliation or spatial shape is required to remove the whole fixed-leaf defect.

## Saved states

| NPZ | Bytes | SHA-256 |
|---|---:|---|
| clock-coarse.npz | 2466126 | `aaf1f0c0b890f2509a10f0e432a25e608f412be391fc14a4de6ad6eab1eb2240` |
| clock-fine.npz | 8371500 | `4cb08cd50a0a74ef805e34c1b5ac1b9e80fa3dfeb3f45ca07c13c10c0f564a68` |
| shape-and-clock-coarse.npz | 2721016 | `a6d07012574b4fbfc320d5387a5e8b95ad549ffaeea8260cd5f04f604e4d2eab` |
| shape-and-clock-fine.npz | 9258799 | `8a26a29a02618c12e07b0dbe776b6f3992339fb47107c328df0f2a61027421be` |

The clock and radius coefficients and their knots are saved with the original labels, physical two-jets in both coordinate systems, first forms, shape readings and perpendicular speeds. Trigger `f068cd74a36f05df95171d5ea0d7ddf65b3c5676`, job 144468143753, source Git blob `4a6a15f68c9046e03ceb27a5312b2a920f75bb39`, configuration `3af0a0e018a0d4c1e46713f03e5364bfeb448bb5` and workflow `405732732200318d746ef14a21de8ba319851146`. Executed source SHA-256 `fc2421c151a66a945c1655fbb183428c06cb04918dd13e3536099c8c3edfe52b`. Summary 16808 bytes, SHA-256 `b65670e58971f309673ae415bce9d7574d84303c4a4d4bcfd7495187934bde7c`. Artifact 15757485383, 22237022 bytes, ZIP SHA-256 `a6b670ce3292966162519b370d170f066169cae9fd7dd68e37dc7ac71442e5bf`. Entry cost 4956342559 ns including the 4455616841 ns science interval.
