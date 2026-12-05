# Tilting the two whole nonround polar caps lengthens one crossing and increases the central bending

Run 47455479472 starts from the two complete separation-optimized worlds of run 47453251854. It changes the direction of each polar axis, the position of its pole, the horizontal position of intermediate sections, and their size. Of 128 proposals per polar cap, 124 and 122 passed the positive minimum tilt threshold. All 246 were evaluated on their full annulus at the work resolution. Five finalists per donor received 28 and 27 radial clock checks respectively. No old spatial steps or old poses were replayed.

The first ambient diffeomorphism changes height by a strictly increasing scalar function, and applies a translation and positive horizontal scaling depending on that height. The second rotates every sphere centered at the new pole through an angle depending only on its radius; its inverse is obtained by reversing this angle. This second map is one fixed proper rotation on an open neighborhood containing the entire hard cap, and it is the identity on the opposite shoulder. The finite source and the transformed right donor agree at the two original marked boundaries up to $2.23\cdot 10^{-16}$ in position, with zero reported discrepancy in the other five partial derivatives. The maps preserve the embedding of any embedded starting surface. Their global inverses do not preserve its reach.

| Actual polar instance | .82, trial 106 | .66, trial 38 |
|---|---:|---:|
| Horizontal-axis rotation magnitude (radians) | 0.19629837 | 0.19081307 |
| New pole height | 1.57074656 | 1.49371957 |
| New reference meridian length | 1.78921391 | 1.66071866 |
| Lower bound on the 256-shift comparison margin | .00406014 | .09150746 |
| Maximum intrinsic $|K|$ enclosure | 1.196026 | 1.626336 |
| Work / independent relative Gram error | 1.793862 / 1.766314 | 1.305534 / 1.315492 |
| Work / independent maximum absolute principal curvature | 11.928683 / 11.936026 | 10.422185 / 10.293893 |
| Independent sampled diameter and $D_{\rm samp}/10$ | 3.191345 / .3191345 | 3.257227 / .3257227 |
| Independent ball penetration, minus / plus | .217460 / .039038 | .131350 / .058778 |
| Independent conditional crossing-chain upper | 1.514321 | .871688 |
| Two independently sampled thin-collar curvature peaks | 4.402725 / 5.664656 | 4.437506 / 5.944210 |

Both selected references clear the implemented directed Gaussian curvature and 256-shift tests; the bidirectional signed-mean enclosure yields no contradiction. Each reference is new. The earlier independent crossing chains were 1.408990 and .968822. The .82 chain became longer with tilt, but this particular chain still falls short of its new reference length. The .66 short path became shorter. The independent .66 minimum bearing Jacobian is $-.016887$, so that particular bearing cannot serve as a positive material angle throughout. All reported principal-curvature maxima and penetrations come from spatial samples on the new explicit fields. The positive penetrations and high curvature are already enough to reject the returned bodies as solutions. The two open collars, all three-dimensional position derivatives, the clock choices, and all ten boundary envelopes are archived.

[Official run and job](https://github.com/Rogerhu12/math-research-public/actions/runs/47455479472/job/145467719948). Scientific runtime 42.238406 seconds. Summary 186621 bytes, SHA-256 `9b40a84d03b119db8b6ac76fae67f7435c942015857090df8743e57534735430`. Artifact 15902894632, 5315475 bytes, ZIP SHA-256 `6a48bc460feead7be55a68ebe79b23a7d5474e50d71095356a41300b312e074c`. [Spatial transformation](../scripts/r938_tilt_a_whole_nonround_registered_polar_cap_about_its_true_pole_and_bend_the_full_annulus_by_global_ambient_diffeomorphisms.py) and [configuration](../computations/tilt-the-two-whole-nonround-polar-receivers-about-their-true-poles-and-measure-the-entire-diffeomorphic-annulus-20261205.json).
