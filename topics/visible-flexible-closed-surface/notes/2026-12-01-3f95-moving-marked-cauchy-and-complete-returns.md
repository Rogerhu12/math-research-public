# Five actual moving-Cauchy inlets and complete six-chart waist observations

The full fixed metric for this computation is `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. It agrees with R395 outside the four marked disks; on those disks it equals the true initial normal-graph first form. The compact moving collar is exactly isometric on every material point and phase, with boundary-inclusive reach at least .43 and strict separation of a distinguished mark chord. [Finite marked motion](2026-12-01-3f95-finite-isometric-embedded-marked-collar.md) · [Two-boundary reach](2026-12-01-3f95-moving-marked-annulus-boundary-reach.md)

## Actual positions

At five times \(0,1/800,1/400,3/800,1/200\) start the filtered Gauss–Codazzi and frame system from the corresponding physically distinct exact spherical curve. Compensate the position by subtracting its actual value, first radial derivative and quadratic seam jet. Store the remaining finite Fourier position coefficients and both radial derivatives, and interpolate with a quintic Hermite polynomial in each radial cell. The time interpolant of these full coefficient tensors is degree four. The subtracted value, derivative and quadratic jet are added back from the genuine moving seam evaluated separately at the requested phase. Thus every interpolated time has the exact same spatial two-jet as its own collar at radius 1.02. The upper and lower physical shoulders use the actual vertical reflections and their native material-chart orientations.

Five solved and four intermediate times were evaluated. The second column counts independent radial and angular points per phase. All maxima below are finite observations.

| End radius, angular degree | Grid | Largest shoulder relative Gram error | Largest shoulder absolute curvature | Least oriented root on the sampled positive-\(K_g\) part |
|---|---|---:|---:|---:|
| 1.040, 36 | 181 × 263 | \(5.773437\,10^{-6}\) | .601437 | −.000690322 |
| 1.040, 72 | 289 × 263 | \(1.934214\,10^{-7}\) | .601437 | −.000003253 |
| 1.068, 72 | 289 × 263 | \(1.468520\,10^{-6}\) | .601437 | −.000897777 |

The three genuine complete Cartesian families are assembled with both real returns to the native R395 chart walls. At the six cyclic native joins, positions agreed to \(2.23\,10^{-16}\) and first and second derivatives in common physical arclength to \(5.59\,10^{-16}\). Centered differences against the same physical position gave maximum error \(4.95\,10^{-9}\).

| End radius, angular degree | Complete physical SHA-256 | Full six-chart Gram peak | Curvature peak | Least positive-target oriented root |
|---|---|---:|---:|---:|
| 1.040, 36 | `98b029ef465dfa0d33a246dc6bc769a6882edb9fe74557161dc0a84a119a651d` | 0.03817916 | 2.6771123 | -0.2047714 |
| 1.040, 72 | `c80a4c22f51065bfaabd7fe424429c3e3f26fd07270fbfe887457f47a5beb41a` | 0.03814511 | 2.6771123 | -0.2032622 |
| 1.068, 72 | `39361bbcd276111950584cf979ebd94860b5c17cfa6083c438a20883d2216ecf` | 0.04556361 | 2.7743365 | -0.2428809 |

The full maximum occurs on chart 0 at native meridian \(x=.81\), and its worst oriented root lies near \(x=.979\). The current complete return therefore exceeds the requested Gram tolerance and crosses the required positive-target principal branch on the outer wall. The observations on the shorter shoulder do not certify a uniform closed-surface improvement.

## Reproduction and rule refresh

The scientific source `3f95_strong_waist_moving_collar_complete_positions.py` was frozen at `4c93bc4ba96819dc654d029ae020cffa24e6d09e`. Run 46578799680, job 142407864819, executed all three parameter sets from that source. The three associated physical archive digests in the order above are:

- `edf19ad9cd663e132ae3336e9279de0375e1c4db5ef7e70f6adad59b20957c96`
- `408009eb368e4322c5cbc1718282ff6bfd4ef6e48b9f6c343c6aebef7ba124af`
- `bc342fa22c776c4948295326c8ed6a0c41ceb85a9e66df800e6b611203b91c1e`

The preceding run 46578443667 stopped at its initial rule check before building any position. The public root README added paragraph 17 and the private root README added paragraph 16. Both require continued work through execution, resource and network interruptions. Both updated documents were read and compared with their preceding registered versions. The topic README stayed at `0fcd0958b4c11d310601a8add083087d6c038b90`. The resumed job used literal pulls and verified both new rule blobs and this session's queue entry. Its last recorded pull was 04:53:56 UTC on 2026-12-01 at public `6ba7ffff481ce01097289451a559835d80dc0be6` and private `04a87c9c655504197b084cc7ef7a258db35e5d5e`, with root rule blobs `7995ed481ede27c17bd5bc67b80604612403a328` and `ed9da425aff9f33396e31bb43abfdf086c20f3f7` respectively.
