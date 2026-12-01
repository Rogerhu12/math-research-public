# Four further C493 position steps under the 200 ppm paired metric ceiling

The 756-variable search resumed from the two-step position `38e784c2fdb281655cb1fa23c4c6dbb32327bfb1b39a542f1df167d49dd0f7dd`. It changed the initial immersion along with the later immersions. The three observation grids contained 280,924 points in total. Each nonlinear observation recomputed the signed positive-curvature set from the current initial position, the maximum branch deficit, and the sum of squared positive deficits divided by all 280,924 points. The original 53d metric supplied the units for the paired first-form difference.

| Accepted step | Line fraction | Peak paired error (ppm) | Maximum branch deficit | Mean squared positive deficit | Retained initial directions |
|---|---:|---:|---:|---:|---:|
| Starting field | — | 190.59 | 0.7196223324326794 | 0.0056498991844819 | 419 |
| 1 | 1/8 | 191.77023396 | 0.7189991550122166 | 0.005648443110157676 | 562 |
| 2 | 1/16 | 192.28597221 | 0.7185408063048353 | 0.005642959167252467 | 706 |
| 3 | 1/32 | 192.52734294 | 0.7183080011633356 | 0.005638344525238121 | 850 |
| 4 | 1/16 | 192.99594324 | 0.718285942657427 | 0.005632186761112008 | 1228 |

For the fourth step the initial contact list was insufficient. After one constraint exchange the line search accepted one sixteenth of the radius-12 proposal. The three measured paired peaks in ppm were 161.39104301, 192.99594324, and 189.21136717. The material witness was 0.19600163954917194, the sampled maximum absolute principal curvature was 2.5834439946073005, the maximum normal-pose excess was below $1.78\times10^{-15}$, and the smallest retained principal margin was 0.0034059199917658564. The search controls were 12 periodic quintic spans, three Fourier harmonics and Legendre degree two. The native input and units archives were `257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f` and `275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5`. The entry point and all geometric search parameters are those in the two-step predecessor note. For warm resumption the producer checked the previous field plus half its recorded direction and carried over all 419 retained directions.

The four coefficient arrays and archive SHA-256 values were

| Step | Coefficients | Archive |
|---|---|---|
| 1 | `1a0486e438c952768135a03264688f2e0ef44ee8f44e56d24df269fde57ca297` | `37bfc9068e064f18432f59a6c2981393012481509f99d129397bd265434abe06` |
| 2 | `3dff641734636e62544cd68880a86839e9d202b58b4846959024e7b7cc309deb` | `7c128ea4064a31997dd4e4ab67c27e44bf632dfffeb16f3e231f599bbb704fbc` |
| 3 | `590dc636f241b007426c803012956f62d80f93e12be2752145313ffc0eb7db91` | `9bc4d6c7fe572f4e4521b77a2fe2f8d26476010dd3e0238ef232b1cde394beed` |
| 4 | `ecbeb8dcd75854cccd4fe3c3a8bd231ccbfac00c4d59cc2635b59e886a318fec` | `e8f2453e92c62c8a0f3fec93e4765d2a19890a231907f00a5bd6f1dec3758051` |

For each of the four archived directions, the stored parent plus the recorded binary line fraction reproduced every byte of the accepted coefficient array. The independent checkpoint that holds the five parent/child fields, the four accepted directions and their material indices, and a per-file digest manifest has SHA-256 `cda523c484f129da6a03b4b7819bf82284f0e80497ae9cd07ec2c0ad0349df74` (160,671 bytes). The terminal process log SHA-256 is `6721bdeab7720814e7e11e60c7f321ff906bf29142d8b014dc66519b03e64c35`. During the search for a fifth step the process was killed; four accepted archives were present. The last actual maximum branch deficit remains positive. These measured changes describe the common-metric discovery objective. Fixed-metric convergence and full-domain geometry for these new positions remain open.
