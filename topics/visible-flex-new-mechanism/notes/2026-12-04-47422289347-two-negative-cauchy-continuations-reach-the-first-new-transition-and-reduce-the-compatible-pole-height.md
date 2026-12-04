# Two negative continuations reduce the admissible pole height at the first new transition

The two native shoulder states from [run 47414214239](2026-12-04-47414214239-both-native-negative-shoulders-reach-half-arclength-and-five-complete-cartesian-annuli-retain-a-free-bending-and-contact-defect.md) were restarted at physical arclength .50 on the same blended polar radius. [Run 47422289347](https://github.com/Rogerhu12/math-research-public/actions/runs/47422289347), job 145353660853, advanced the stored diagonal Cauchy residuals and Euclidean frames for 781 new radial steps at 8192 native angles and 1546 at 16384 angles. The recovered positions, velocities and accelerations at the restart agreed exactly in these arrays.

The blended curvature numerator $-P_{ss}$ is strictly negative from that restart through $x=.18619240784086166$. Eleven outward Arb subintervals gave an upper bound $-0.00004342168773527435$ over that closed interval for the stored radial definition. The first numerical zero candidate is $x=.18631240784086167$. The computation stopped .00012 in normalized radius before it. The last physical station was $s=.6393087448035779$, with $P=1.1807649202$, $P_s=.0321178334$ and $K=-.00012155413$.

| Outcome | 8192 native angles | 16384 native angles |
| --- | ---: | ---: |
| Largest relative Gram error at final latitude | .001606 | .001448 |
| Largest absolute physical curvature at final latitude | 13.2754 | 25.1759 |
| Smallest characteristic variable $C$ there | .116869 | .065357 |
| Upper compatible $H$ from sampled geodesic support tests at bend bound $1/.36$ | 1.673248800 | 1.673248873 |
| Excess at the original $H$ | +.022489115 | +.022489074 |
| Excess at $H=1.66$ | −.007631279 | −.007631321 |
| Excess at $H=1.58$ | −.051500689 | −.051500734 |

The upper support witness uses the meridian near material $u=0$ and the two end tangents of a curve of length 1.48304668. The two-sided height tests used 13 signed Clairaut slopes, 4096 or 8192 actual azimuths and split Gauss quadrature orders 22 or 36. Their lower bounds were .62027 and .62187. Each coordinate triplet in the two JSON objects identifies the actual endpoint, tangent and world test direction. The comparison to the complete eight-step spatial annulus contained 6657 interior positions at the same material points. Its maximum position discrepancy was .013924.

The sampled discrepancies between the two native continuations in position, normalized radial derivative, angle derivative, second radial derivative, mixed derivative and second angle derivative were .0000815, .009397, .042675, .83616, 5.35744 and 60.02557. The curvature peak stayed at a transverse mirror and grew with resolution. The two arrays give candidate continuations and a numerical meridional obstruction at the frozen pose. A transfer from these numerical second derivatives to the analytic free strip has not been proved. Neither terminal array is used as a thick new hard collar.

| Definition or receipt | Immutable identifier |
| --- | --- |
| Continuation / entry | `6bb8c5ed33c1ea8c867baf75210c8b609c9e5a9c` / `bac2f0fc96f94653b0fa1756ab800f3e8ffcf372` |
| Config / workflow | `03caa928e584caa2bf66b9a90f8c344ec9ea0832` / `68c61315bfe8d402690b2a93d9e150b4325e436e` |
| Trigger | `8983f0748e78070d8208804c4c1f7da4c2207d9a` |
| Artifact 15890190999 | 49,411,477 bytes, SHA-256 `1d2419e775b6e91bf0e8913067353aa0af207b639f5d35a17ae404a159253fdc` |
| `new-blended-negative-prefix-8192.npz` | 11,003,500 bytes, SHA-256 `f1da5cdda08aef1ad35b122e86264a10160e816c06a06497bea633b43eac9e46` |
| `new-blended-negative-prefix-16384.npz` | 38,418,062 bytes, SHA-256 `4b6eb54452150952efd06b9c84037ef535dfa95ddca7cc16dcfb6cb3aecb4475` |
| Summary | 5,528 bytes, SHA-256 `37753e52f17890c8fac7afcb43869858646f09a4a79c1e482e102a48d73bd12f` |

The official run took 50.8192 seconds including imports. Each saved Cauchy object includes all radial primary functions, its native angle chart, the final state and frame, and the full previous source hashes.
