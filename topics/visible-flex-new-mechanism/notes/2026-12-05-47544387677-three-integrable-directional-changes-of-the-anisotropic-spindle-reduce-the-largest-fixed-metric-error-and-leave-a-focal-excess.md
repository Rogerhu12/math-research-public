# Three integrable directional changes of the anisotropic spindle

[Run 47544387677](https://github.com/Rogerhu12/math-research-public/actions/runs/47544387677), job 145749607476, recovered all five six-jet layouts from the [first large-anisotropy movie](2026-12-05-47543284864-two-markedly-anisotropic-spindle-cap-families-respect-their-own-curvature-budgets-and-produce-excess-bending-in-the-connecting-surface.md). Its terminal spindle parameters are .85 and 1.16. Its reference is the actual initial induced metric. Each correction adds a scalar material spline times a single physical unit vector. The time basis vanishes initially and the spatial basis vanishes on both open caps.

For a proposed direction $e$, project the physical differential onto its perpendicular plane. In reference-orthonormal coordinates write the projected Gram eigenvalues as $h_1\le h_2$. After an unrestricted rank-one update along the smaller eigendirection, the resulting pair can be $(h_2,1)$ if $h_1\le1$. If $h_1>1$, adding zero already attains the best peak error. Eigenvalue interlacing gives the matching lower bound $|h_2-1|$ in both ranges. Each search used 121,050 point/time evaluations and a finite directional search followed by local refinement. The selected score measures a necessary pointwise condition for that direction. Integrability of the pointwise gradients is an additional condition.

| Stage | Selected direction | Maximum pointwise relaxed error | Accepted amplitude | Training metric peak |
|---|---|---:|---:|---:|
| 1 | (0.52807, -0.78787, 0.31687) | 0.176269 | 0.07 | 0.201958 |
| 2 | (0.84128, -0.28288, 0.46068) | 0.179090 | 0.025 | 0.201723 |
| 3 | (0.54407, -0.71728, 0.43531) | 0.175697 | 0.07 | 0.201144 |

The twelve finite models used the position, first derivatives and second derivatives of the source surface through the fixed-direction curvature and ordered-ball cones. Each stage solved four models with 330 physical coefficients plus one objective slack, with 864, 1,728, 2,592 and 3,456 rows. The finite line search evaluated the actual spatial jets again. Layouts 0, 2 and 3 supplied the constraints. The two others checked the final physical movie.

| Layout | Relative Gram error | Maximum absolute principal curvature | Opposite-ball penetration at .716 |
|---:|---:|---:|---:|
| 0 | 0.200815410 | 1.880161457 | 0.027013063 |
| 1 | 0.200317584 | 1.841081641 | 0.023982753 |
| 2 | 0.201144249 | 1.719442225 | 0.025753868 |
| 3 | 0.201084815 | 1.870351769 | 0.025110112 |
| 4 | 0.201617457 | 1.840697725 | 0.024114396 |

The largest five-layout error decreased from .202514 to .20161746. All five measured rolling-ball penetrations remain positive. The maximum curvature on three stages' training layouts remains above 1.88016, exceeding the .716 focal budget. The unchanged initial surface and two fixed pole positions keep the previous hard-point diameter and displacement comparisons. The continuous reach and fixed-metric completion remain open.

The [source](../scripts/r939_select_the_spatial_line_from_its_exact_pointwise_spectral_floor_and_fit_an_integrable_height_on_the_whole_spindle.py) is Git blob 8e31ebf2da48c988e91d5a39e34f1bce134b390c, and the [configuration](../computations/one-spatial-axis-and-one-integrable-height-on-the-full-spindle-20261205.json) has SHA-256 a7c0c8d4f626c845dbeea4069fcbdc51422355d850988c040375fff961962a40. The [141,356,415-byte archive](https://github.com/Rogerhu12/math-research-public/actions/runs/47544387677/artifacts/15942498774) has SHA-256 1d7a7be605708b2017a5fd878961a2cb8d3d4721c9a9850933271a3b306ba58b. Its 25,871-byte summary has SHA-256 4db47bd8126cf603e864222386292150b01e3e81ecbe351cdaf2566953ea2afc. It preserves all five corrected worlds and the finite optimization data. The timed scientific entry, including imports and summary writes, took 393.804 seconds.
