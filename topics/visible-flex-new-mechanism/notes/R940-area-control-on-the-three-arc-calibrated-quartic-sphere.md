# Area control on the three-arc calibrated quartic sphere

## Numerical response with several fixed supports

[Source](https://github.com/Rogerhu12/math-research-public/blob/f86aa2b58dd035272dc386a09a7a1f21293882c7/topics/visible-flex-new-mechanism/scripts/r940_full_area_and_support_responses_after_calibrating_the_eleven_change_movie.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/f86aa2b58dd035272dc386a09a7a1f21293882c7/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49396323962](https://github.com/Rogerhu12/math-research-public/actions/runs/49396323962), job 152033795058. Archive 16812076371 SHA-256 93a022982a1d491df9acbf0ab2bac78f1d5931c528adc30a136b6b66691734a2. The whole-area.npz SHA-256 is 58493628fae70e8cae030d3ee10a6275f5d7e66a2e677fab8997865f1fedacf9.

Use the [eleven-change motion with three exact mirror lengths](../results/R940-calibrating-the-three-complete-mirror-arcs-on-the-macroscopic-eleven-patch-motion.md). The intended fourth equation is a common total physical area at all clocks. Here we recompute the three log multipliers by three Newton steps at each sampled time, using composite Simpson quadrature in angle, closed Newton–Cotes on each meridian span and the true polynomial extrapolation of the meridian derivative at the pole. For the full area the angular measure at the pole itself vanishes. The physical scale and eight reflected octants are included.

| angular steps | radial degree | first-half clocks | $A_0$ | sampled minimum | sampled maximum |
|---:|---:|---:|---:|---:|---:|
| 480 | 6 | 143 | 23.060723457 | 23.060651051 | 23.061106086 |
| 960 | 8 | 285 | 23.060723426 | 23.060651019 | 23.061111205 |

On the second mesh the minimum was at time 53 and the maximum at $38.75$. The largest absolute log scale sampled was $30.781$ ppm rounded up. Try spatially fixed fields $hX$ and $he_z$ on a positive octant of the calibrated position $X$, with reflection elsewhere. Here
$$
 h(v,\phi)=\left[\frac{4(v-a)(b-v)}{(b-a)^2}\right]_+^3\sin^4(2\phi).
$$
These vanish on the three complete mirrors and have a spatially $C^2$ extension by reflection to the entire surface. For the orientation used by the physical reader the integral of $\operatorname{tr}S$ times the normal component of each field gives the area derivative.

| $(a,b)$ | sampled derivative for $hX$ | sampled derivative for $he_z$ | smallest sampled focal radius in spans meeting the support |
|---|---:|---:|---:|
| .10,.80 | 13.748 to 14.064 | 3.973 to 4.621 | .298821 |
| .24,.92 | 9.121 to 9.398 | 4.272 to 4.396 | .299283 |
| .40,.92 | 4.297 to 4.456 | 2.532 to 2.542 | .302721 |
| .24,.72 | 10.138 to 10.409 | 3.843 to 4.110 | .299283 |
| .50,.98 | 3.665 to 3.833 | 2.261 to 2.264 | .303494 |

These are diagnostics for choosing a spatial region. In particular the $.40,.92$ window avoids the measured near-focal events while retaining a substantial vertical response. A choice of the actual initial area as target would require no initial change, thus avoiding a further initial diameter estimate. Full-clock area enclosure and a proof of the response and focal radius for a nonzero parameter interval are needed before using this construction.
