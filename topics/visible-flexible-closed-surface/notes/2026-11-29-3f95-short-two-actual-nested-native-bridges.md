# Actual nested closed native bridges on two distinct physical placements

Session Astra-visible-flex-3f95e8ce-20261129. Run `46304950146`, job `141478054822`, frozen request/scientific source `800de2c99dca2fcac591732516668f8217d51543`. The public CLI pull reached `6d8e488cdd46bb44d6497b55759d844428af2df4` and the separate private pull reached `153a4c70db744b78d59a77cc11c6c9ccfdd37f3d`. The three checked README blobs were respectively `99c5ad8d06e939e6cfbbab1afdeffa5463f15f18`, `e2318baaa5a03c730200c26500ea2ddea7de7615`, `1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a`.

The job regenerated R358 donor `5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90` with 6144 angular samples, 960 harmonics and 128 radial time subdivisions per source segment. It used the original $W=0$ R21 prefix `359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0` and the complete R364 cap placement receipt `24f867b020b23dfc2359c7f3a140e4ecec0fa996bb8e09a6ea7b588ddbe60893`. It physically excluded the previous repeated placement. Eight distinct cases passed through the fine seed comparison and two were solved.

| Branch | Incoming cut | Native start | Receiving cut | Scale | Height | Bridge length |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | .7292000000000001 | .7134999999999998 | 1.8384999999999998 | .8 | .16288965514498227 | .9 |
| B | .65 | .6154999999999999 | 1.8714999999998752 | .8 | .16331397989676483 | 1.0047999999999002 |

Both used registration 1. At continuation zero the original sampled relative Gram peaks were below $6.462\cdot10^{-10}$. Both completed all eight physical continuation phases. Before freezing, A's three distinct actual C²-germ candidates on the common grid had peaks $.00484926613$, $.00254728091$, $.00199094388$; B's were $.00540101590$, $.00270519199$, $.00214186031$. The selected definition was then held fixed within that branch.

| Branch | Frozen metric identity | Frozen archive SHA-256 | Common metric-array SHA-256 |
| --- | --- | --- | --- |
| A | `053a8fa098ac2de8830b193ceda25038ea20ae080cd9c80c491001f711bee00e` | `579fb44059800665a7a2e5d0e0ffb233fb9abca3823c9874ab8cb2e8a882a07a` | `084c6a919512b90044c00adc712612cc3873fe3f288c248fe11c896c60ad8470` |
| B | `5f05b22c790af44b8e877829e9f0f232cc0c3a797710483336202ef220cfe03f` | `1850010e73c8b9995d37d2ad0df2951fe138389e63bac2bd20ae9a6b0144d9d3` | `623dde0b632d8954cd6e86bd31dcb12c4b6a89f3f8d69b7b7d4ca4209300c859` |

| Branch | Actual solve | Training peak | Common peak | Common curvature | Saved physical field SHA-256 |
| --- | --- | ---: | ---: | ---: | --- |
| A | 48/22 | 0.0018799422490992984 | 0.0019188117146553873 | 8.77999832179073 | `28af71ec94e1a152d5b0177ec16c2077b925667c46039847bd1bf4fd960975f7` |
| A | 96/30 | 0.0011998613050241537 | 0.0012509180683115701 | 8.476706407922252 | `13c1d96f4b932e26f93ee0a33e0fd6404b90f99befb697bc4e4f52fb5c9a1ae6` |
| A | 24 spectral steps | 0.0009950469305473057 | 0.0010019571010277124 | 8.474510596298995 | `2073b03b38985df9aa072744b26b1683515adab7c95ad990aa819708acd92ed5` |
| A | 6 frame steps | 0.0009896221533653485 | 0.000990609505319078 | 8.47417191433599 | `146670859e8e6610e26a954aa5fefd811e01860280ca10c57a5afb9ddd04af37` |
| B | 48/22 | 0.0020539443338467188 | 0.002132017022276057 | 8.635730710324921 | `c56262532431f1917a1e2f2d7459b58eab3b891c0876bd4e1a2bd662aedbe29f` |
| B | 96/30 | 0.0013245923681178557 | 0.0013407715264254598 | 8.303861438543816 | `6dbf35c9c44b90ced6f2f83a96cfde5286f8bc6b754853ee539b72c2c90a3341` |
| B | 24 spectral steps | 0.0011475496640246828 | 0.0011480373534524196 | 8.303872178144562 | `ebdb77e746e505bf3908328f02224271556b7f5700a9992b11fae3aa8a5f3c0f` |
| B | 6 frame steps | 0.0011401895323735855 | 0.0011461701590448248 | 8.30389283710806 | `53e287288a92d668ab86d60b1bed25fcc628d1e45a1fc9edac2d4310ca0d4bc8` |

The last A coefficients have SHA-256 `359125040fe2990083e7a4f3e60c1e280ea8e64cdc90686a354a7dd33e393e87`; its four common sampled geometry values are support $.66298932663$, norm $1.75065495685$, mixed diameter $3.62965734314$, area $.34075488308$. The original six-jet comparison gave at most $6.941\cdot10^{-15}$ on the donor and zero on the retaining cap. The common grid includes the future 96 training sites. A separate three-latitude angular investigation used 16,384 nodes on the period $2\pi/3$. At $t=.06357388316151202,u=1.1720891536769538$, this finer observer found an actual negative signed eigenvalue of magnitude **$.0010170458563744226$**. The material harmonics 31 through 60 contributed about $.000459315$ along its signed Rayleigh direction; the correction space contained 30 harmonics. These are values from the position evaluator. The Fourier tail for the three latitudes was enclosed, while evaluation and FFT roundoff were not enclosed.

B's last coefficients have SHA-256 `4113db061fd2838c033ce8295d3237b35724a61c271621fa5329abcf255b47cf`. Its six-jet mismatch at the donor was below $6.234\cdot10^{-15}$ and zero at the retaining cap. Its frame stage ended with sampled support $.66279264535$, norm $1.72867847754$, mixed diameter $3.56943734936$, area $.27860345725$. The subsequent 16,384-node angular observer raised `ValueError: Native complex angular strip could not be verified`. The A process exited zero, B exited one and the workflow accepted its one successful branch. No fine angular B certificate was produced.

The sampled fixed-metric decrease is real on each branch. The highest observed A defect exceeds $10^{-3}$, and no continuous bridge Gram or reach certificate has been obtained for either full closed field. The separate post-run cross-check source `c9bb3b85b5a01503f0837b66dc3134024cab141f` was absent from this frozen job.

[Original full run and job log](https://github.com/Rogerhu12/math-research-public/actions/runs/46304950146/job/141478054822)
