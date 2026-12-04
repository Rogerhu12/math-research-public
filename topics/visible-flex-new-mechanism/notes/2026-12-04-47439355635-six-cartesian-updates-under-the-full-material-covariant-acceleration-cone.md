# Six Cartesian updates on the complete lowered polar annulus

Official run 47439355635, attempt 1, advanced the physical Cartesian map on the material coordinates and rotational metric frozen in run 47438046857. The same global spline coefficient changes apply to every angular point and to both measurement layouts. The underlying cap height is 1.65. The normal-ball test radius is 0.36. Each of six distinct directions was tried at five amplitudes. The accepted amplitudes were .052, .125, .125, .125, .125 and .052. Each passed a fresh complete read on both layouts.

| Full-position measurement | 56,277 stations | 69,715 stations |
|---|---:|---:|
| Initial maximum relative metric eigenvalue error | .186580 | .186823 |
| Final maximum relative metric eigenvalue error | .16591815 | .16591815 |
| Final minimum / maximum relative metric eigenvalue | .83408185 / 1.16161729 | .83408185 / 1.16161729 |
| Final absolute normalized off-diagonal metric entry | .145910 | .146193 |
| Largest absolute physical principal curvature | 4.190832 | 4.190122 |
| Initial largest measured covariant acceleration | 18.7797 | 17.3065 |
| Final largest measured covariant acceleration / angular upper bound | 18.44281 / 18.50427 | 17.15164 / 17.20718 |
| Minimum actual horizontal support margin | .0756301 | .0748718 |
| Minimum sufficient reference-plane margin | .0467485 | .0467456 |
| Ordered inner / outer ball penetration | .0519192 / .0113994 | .0520232 / .0113595 |

The curvature peak on both layouts is at material radius .125 and physical height .52635. The chosen basis starts at .14, so it leaves these positions and their derivatives fixed. The true donor shoulder reaches physical height at most .50. The high-curvature point therefore lies outside that shoulder. The upper covariant acceleration peaks are at material coordinates (.94998035,.03367432) and (.95832982,3.16965636). The all-angle bounds apply at the measured stations. The two layouts establish numerical performance, with further work required for the intervening material points, the two signed ball constraints and the requested metric tolerance.

The direct centered derivative check used an active displacement of magnitude .00825154 and curvature variation 1.45342. The discrepancies for the six position derivatives, the principal-curvature derivatives, the normal derivative and the chosen covariant-acceleration direction were respectively 2.94e-11, 4.17e-11, 4.25e-12 and 1.10e-10. Both complete reads use derivatives of the same Cartesian map. Maximum physical displacement was .004656 and maximum sampled distance from the origin was 1.79004136.

## Recoverable outputs

The workflow trigger is 89abf73d8bf00bcd0c10ead164b8862c520182d1. The acceleration operator is a76d993ce91c4a9893af006d5496f42832199342, the entry is 4c34490f7254718f2516b891caa9f5a86ac57adb, and the fixed configuration is d51a879a41f2575ab5708aa8246177f13e111ff4. The all-direction acceleration and tube sufficient conditions are in the six-dimensional cone result, blob 331f269f3664cad8b60200babcbd1686e9b5b2bd.

Archive 15896906109 contains 43,429,455 bytes, SHA-256 24db6f84a5b760ebdc140d489c1cec9fcbfa3e131778ca827d45a60b9b462788. The summary contains 25,721 bytes, SHA-256 43ca025d0e5877122722b8e56423a4bab067c02017f4b926d77a541317129f1a. The measured work took 164.424773 s. The outer receipt records 172.597851 s including imports.

| Archive member | Bytes | SHA-256 |
|---|---:|---|
| covariant-acceleration-controlled-complete-material-position.npz | 3352 | b583dc49db34c273135d485ecfe1d42cd61dba87ed64c1b6fb52e97dfe3ec42e |
| complete-polar-covariant-hessian-cartesian-field-0.npz | 19043266 | 7cc0ef83564845c573ec4dfbf6013a55efffba443a5866af2723bda0fbf5ecda |
| complete-polar-covariant-hessian-cartesian-field-1.npz | 24398845 | c885e7a1cba99f463c53b89d5b879eeb6b82922a0cfeba3be318f6fb16d3c596 |

The definition stores every new coefficient, the radial knots and angular order, the previous two full-field hashes and the frozen clock hash. Each layout stores its original coordinates, both material coordinate jets, all six position derivatives in both coordinates, the physical normal and curvatures, and the all-direction acceleration and horizontal support readings.
