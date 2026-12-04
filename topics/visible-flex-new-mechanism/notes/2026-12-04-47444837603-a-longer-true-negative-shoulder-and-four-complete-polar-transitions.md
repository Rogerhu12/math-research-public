# A longer constant-curvature shoulder and four complete polar joins

Run [47444837603](https://github.com/Rogerhu12/math-research-public/actions/runs/47444837603) continued the two original material fields from physical arclength $.50$ through $.638$ with $K=-.22^2$. The analytic donor, its two finite continuations, and each selected complete annular field have separate estimates. The new transition gives a measurable loss of accuracy on both independent layouts.

## Physical continuation

The computation used the saved position, moving frame and Cauchy state on the full $.50$ circle. The 8,192-angle and 16,384-angle evolutions took 1,261 and 2,515 new steps with maximum CFL $.432$ and $.412$. The restored initial rows agreed to $0$ and $7.22\times10^{-16}$. The table reports curvature from the six spatial derivatives of the represented position.

| Physical arclength | Coarser maximum curvature | Finer maximum curvature | Finer metric error |
| --- | ---: | ---: | ---: |
| 0.5 | 2.71889 | 2.68786 | 2.987e-7 |
| 0.528 | 2.74972 | 2.69025 | 5.843e-7 |
| 0.55 | 2.93816 | 2.75129 | 4.486e-6 |
| 0.56 | 3.40256 | 2.76583 | 6.830e-6 |
| 0.58 | 4.08997 | 2.75304 | 1.342e-5 |
| 0.6 | 4.37305 | 2.85202 | 1.874e-5 |
| 0.617 | 4.52724 | 2.97889 | 2.355e-5 |
| 0.638 | 4.86462 | 3.06698 | 3.021e-5 |

Across a common $35\times443$ mesh spanning the entire extension, the six maximum componentwise differences in $(X,X_s,X_u,X_{ss},X_{su},X_{uu})$ were $(1.014\times10^{-5},1.584\times10^{-4},.004103,.007373,.06170,5.196)$. The angular second derivatives have substantial resolution dependence. The analytic bounds on the original continuous equations come from the separate proof of the $.638$ shoulder.

## Complete surfaces

Each candidate retained the full nonround cap, the far part of the actual 474422 world, and the original material labels. Each used a new rotational metric with the exact constant-curvature donor clock through its selected cut. The radius and lapse make one smooth transition to the previous reference. A capped radial parameter and a quintic spatial interpolation define a single position function. All six spatial derivatives come from that function. The ending column below gives the normalized material radius where the previous world is restored.

| Physical cut | Ending radius | Two search-grid metric errors | Two search-grid maximum curvatures |
| ---: | ---: | ---: | ---: |
| 0.56 | 0.34 | 0.53699 / 0.53664 | 11.3336 / 13.5917 |
| 0.56 | 0.48 | 0.89441 / 0.90999 | 11.3757 / 13.7277 |
| 0.6 | 0.38 | 0.76806 / 0.76844 | 11.8072 / 12.0403 |
| 0.6 | 0.52 | 0.92272 / 0.92808 | 8.9986 / 10.9364 |

The merit incorporating curvature, material error and the two ordered ball penetrations selected the cut $.60$, ending radius $.52$ and roll width $.044$. On the independent 56,277 and 69,715 point layouts its metric errors were $.925382$ and $.929885$, its peak curvatures $8.99875$ and $10.98080$, and its sign-resolved penetrations $(.165719,.158391)$ and $(.165863,.158391)$ at radius $.36$. The maximal radius from the origin was $1.828509$. The selected surface differed from its parent by up to $.13319$.

The donor region of this complete surface had metric errors $1.59\times10^{-5}$ and $1.62\times10^{-5}$ on those layouts. The free join produced both global curvature maxima. The retained part had errors $.183249$ and $.185252$ and maximum curvatures $3.51353$ and $3.51457$. None of the four measured joins achieves the required common metric and tube.

## The rejected direction of the previous full-space solve

The archived summary of 474422 contained one rejected direction, index 17 in zero-based indexing. Its two full-layout proposals at amplitudes $.016$ and $.04$ lowered the largest curvature from $3.54365$ to $3.54152$ and $3.53865$. The largest tangent-frame excess changed from $.189662$ to $.189901$ and $.200205$. The first ball penetration decreased from $.0349522$ to $.0349139$ and $.0348563$, while the second increased from $.00720494$ to $.00720966$ and $.00721674$. The respective horizontal-support lower estimates relative to the old frame were $-.07335$ and $-.07452$, with positive direct readings $.02553$ and $.02520$. The combined scores rose from $1.83924085$ to $1.84025499$ and $1.84790104$. These readings came directly from the saved summary. Both proposals reached full evaluation.

## Recoverable outputs

The official job was 145431530630, attempt 1, at commit `8d35c262225b9f5c05b713c55ccee64f20a233be`. Artifact 15898663721 contains 107,547,222 bytes with SHA-256 `03509d0c3e7325c5e6117f264b452114a180d69632e45bda5db1c56856b442ae`. The entry blob is `4e3d200f16c7a40a5adad102f0fafa8d63aaa6a9`, the continuation and position kernel is `0c2ce4b59727893aa885f1c167161edd803d6e6e`, and the configuration is `b79f0627049519a8cc2ff4583f58dc0e6b84c41e`. Measured inner scientific time was 95.990400830 seconds.

| Object | Bytes | SHA-256 |
| --- | ---: | --- |
| `actual-constant-curvature-shoulder-extension-8192.npz` | 16384239 | `1c193be801e21a9ff0c20cf74c410949cee9f108e352f0efc771b5bcfa92bc37` |
| `actual-constant-curvature-shoulder-extension-16384.npz` | 49757986 | `d1963415a50c62922e750e3e074395b04dd7f18f56789ab8fcce9e7f0f545e86` |
| `complete-extended-polar-clock-and-material-splice.npz` | 372811 | `21b7c59e11f942cb5d21c36251d1440b74cf8fdf49dfc2b6da53a26815c47ca4` |
| `whole-polar-material-position-with-extended-donor-0.npz` | 18022884 | `2c173e60f4632c49412579b44be3a755ac72647efea1c2aa4107732f909bf66b` |
| `whole-polar-material-position-with-extended-donor-1.npz` | 23066430 | `6586bf3f70935027132231bfe053d9e0d557bfe923b7adc2dbaa58a020a5609f` |

The continuation objects contain the initial six-trace function, all radial position, velocity and acceleration data, the angles, material density, terminal Cauchy and frame states, and the clock. The two complete world objects preserve the working and material six derivatives, both full material labels, normal and curvature measurements, and the identification of the clock and donors.
