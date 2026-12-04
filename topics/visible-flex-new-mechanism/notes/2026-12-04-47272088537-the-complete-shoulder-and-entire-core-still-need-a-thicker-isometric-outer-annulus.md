# The complete smooth shoulder and an entire exact core produce a measured closed trial position

**Numerical evidence; the topic remains unfinished.** Run [47272088537](https://github.com/Rogerhu12/math-research-public/actions/runs/47272088537), job 144836864213, used the complete original shoulder through $s=.24$ and two new full-core inputs. The old $.1005$ clock was already rigorously excluded by [the true scalar certificate](../results/R938-the-true-smooth-shoulder-generates-the-excluded-early-cut-long-polar-clock.md). It was not fitted again.

Both new targets use $a=23/50$, $b=77/100$; their inner constants are $c=3/20$ and $3/40$. The mathematical outer coefficients are defined by the true scalar shoulder at $.24$. This first computation substitutes the saved numerical $p,p',p''$; the directed scalar certificate encloses the actual values. Transfer of the finite spatial shoulder and the numerical coefficients to the fixed exact target remains separate.

## New complete-core windows

Each target had 240 new poses: three pole heights, four spindle parameters, four principal-axis angles and five relative yaws. The exact noncircular core was retained on **all** $r^2\le c$. The whole remaining material ray used the same sign on each positive-curvature component. The old two-axis fits were not repeated.

| Target | Full inner radius | Remaining meridian length in coarse quadrature | Poses passing the sampled coarse tests |
|---|---:|---:|---:|
| Old record 45, $c=.15$ | .387298334620742 | .752036285477985 | 17 / 240 |
| Old record 3, $c=.075$ | .273861278752583 | .959944888768583 | 189 / 240 |

The coarse layout used 73 angles and the independent surviving-pose read 197 shifted angles. The budget was $1/.242$, based on the proposed whole centered ball $B(1.21)$. These are necessary finite ray tests. Neither the counts nor a negative sampled excess proves an interpolating isometry or the full tube.

The selected whole-position starting map used record 45, $H=1.14$, $h=.95$, principal-axis angle $\pi/2$, zero relative yaw, sleeve width .47790729899582146, and the selected trace transport from mode 12 with scale .44. Only the actual former Cartesian map and its free controls were reused as a geometric seed. Its old metric, old mirror constraints and old certificates were not transferred. The new true outer six traces were imposed, and the exact core was inserted into the same Cartesian map.

## Seven new spatial steps

The seven new LP directions each had seven complete trial amplitudes: $1,.55,.30,.16,.08,.04,.015$. All 49 trials were recorded. Accepted amplitudes were
$$
.04,\ .08,\ .08,\ .08,\ .04,\ .08,\ .08.
$$
The two-layout working merit went from 2.98372719 to 1.92303792. No old shoulder PDE, radial screening, axis fit or Cartesian LP was repeated. The selected full-core controls preserve all six core derivatives and the hard outer two-jets.

| Actual independent read | Initial relative Gram peak | Final relative Gram peak | Initial principal-curvature peak | Final principal-curvature peak |
|---|---:|---:|---:|---:|
| First | .6381969142 | .5244133304 | 14.42310127 | 10.61878860 |
| Second | .6388817178 | .5244086247 | 14.42357155 | 11.47045980 |

The second curvature maximum lies near $s=.455346484$, $u=5.768051683$. The first lies near $s=.287951475$, $u=5.287892330$. The actual mirror reads are also deficient: Gram reaches .4743865613 and curvature reaches 9.84712715. The mirrors were free to move during these steps, so they cannot be replaced by the old nominal axes when interpreting the field.

The final sampled centered radius was 1.17535075, with least relative area .68215184. The smallest oriented support was negative, about −.21811. Thus these are regular sampled maps with non-star-shaped regions; no continuous embeddedness is inferred from these samples. The final whole angular phase ratio was about 2.85745. The hard outer six-jet discrepancies were at most $6.98\times10^{-16}$, while two separate full-core checks returned zero on each of the six Cartesian derivatives. At the pole the actual and target Gauss values both equal 1.4168, with principal values approximately −1.25294114 and −1.13077938.

The all-piece read included 9,454 points and 89,368,662 ordered pairs. Its sampled diameter lower bound is 2.3506005754 and its least ordered normal-ball radius is .0960552601. The pair lies at the same angle 1.2935969750, with meridian positions .3754310126 and .3571022309. The ratio is about .04087, below .1. The local curvature peaks also fail the intended tube. These numerical measurements reject this candidate as a completion; they are not a nonexistence theorem for the new metric.

## Reproducible files and actual cost

The source
\`scripts/r938_connect_the_complete_smooth_shoulder_to_an_entire_noncircular_core_on_a_new_fixed_polar_metric.py\`
has Git blob \`87d375bd7750304c7a305c655cca6d70f4ebfe69\` and SHA-256 \`75198cde45d235f4377f30dd6b1a34fc52bec95b2bb15373ec4b8e9ba0e9e598\`.
The [configuration](../computations/full-smooth-shoulder-and-two-entire-noncircular-core-receivers-20261204.json) has Git blob \`0ed0ab2ffcc5b30a94d470c146897b30823e122b\` and SHA-256 \`40a5719fbd71a7379e251b60718824c2c349bd615606e0939611d4eb14936dc4\`.
The unique workflow trigger was \`0dc06e1c13585a226a9aad77982e22af4870b59f\`.

| Returned object | Bytes | SHA-256 |
|---|---:|---|
| summary.json | 75142 | \`08958871da6c7284b278de9832cfdafb6a3b10de615ca83b436348d72d026ce3\` |
| new-complete-shoulder-core-and-fixed-metric.npz | 2804 | \`0e2d6ba3d5b733a43d8dbe92e862769906eeb88b24aa3247613d3f5fa40eb3b5\` |
| complete-analytic-core-and-annulus-control.npz | 3370 | \`ce93e51c565454cf83f1cd3104794f8b4e66d08a871642bbaeaf2450e3c3c187\` |
| analytic-inner-final-layout-0.npz | 1779510 | \`08e5c4f86bbd51483169d39978b4ca0647de443b653236061cf2df5501dba8ae\` |
| analytic-inner-final-layout-1.npz | 3365199 | \`514a4a0dfaf3db832023e00b2c421262fc7c82101f02925ead2b8cf9d5ae5e48\` |

Artifact \`15811713065\` has 10,506,263 bytes and SHA-256 \`eb6018065311649b43f43657d3f6cbb76b611b9948b9e4fe48d1761d0877dfcb\`. The outer 125,988,908,428 ns includes the inner 125,399,001,741 ns. Arrays remain in the artifact; only their source, parameter definitions and identities are committed.

## Continuing with a genuinely different input

The full summary preserves the already evaluated record-3 poses and whole-map seed definitions, including their actual scores and complete high-mode trace transports. Their additional remaining length provides a concrete alternative to another unchanged record-45 iteration. Recover one of these recorded seeds without repeating 480 pose tests or the seven accepted directions.

During further construction, the outer radial density may be varied by a small number of $C^2$ functions with zero two-jets at the exact core and the true shoulder. This explicitly changes the target during the search. The Cartesian position, its actual curvature and normal balls must still be measured independently. Such a radial change can center the angular metric eigenvalue range but cannot remove its anisotropy or improve a fixed spatial image's tube. Once a valid target is selected, it must be frozen and then genuinely refined under the topic's fixed-metric completion requirement.
