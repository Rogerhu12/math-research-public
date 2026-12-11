# R1842. Exact space and time prolongation of two complete closed material movies

## Retained inputs and genuinely new degrees of freedom

Continue R1838 word 1 and word 2, in that order. Both completed 64-step states are retained exactly. The first has the original pole geometry. The second has the R1830 rank-one pole profile with peak parameter .03. The original source and state SHA256 checks remain in the producer.

Insert the midpoint of every meridian interval in [0,2] into the quintic spline. Keep every outer interval and insert two new angular orders with zero coefficients. Insert time knots .25 and .75 into the old cubic time spline. The new angular orders run through 8, the time dimension is 7, and there are 17 training times. Retain the original pole translation profile length.

For a single inserted knot x in span k of a degree-p spline, the changed coefficients satisfy

$$
 c_i^{\,\mathrm{new}}=\alpha_i c_i+(1-\alpha_i)c_{i-1},
 \qquad \alpha_i=\frac{x-t_i}{t_{i+p}-t_i}.
$$

The unchanged left and right coefficient blocks are copied. This is exact spline insertion. Before insertion, apply the old equatorial parity map to the physical spatial coefficients. Copy the three pole translation coefficients separately. The new parity map is then imposed on the refined first cells. Odd modes have c_1=c_0, and even modes have c_0=0 and c_2=3c_1. The old physical fields already satisfy these equations.

At five distinct times and eight latitudes with 57 angles, all six position jets agree with the retained input to less than 5.69e-14. The two new joint objective directional checks have absolute discrepancies 8.455e-8 and 9.445e-10. These checks concern the newly introduced representation and its derivative.

## Complete original budgets and independent returns

Each word received 48 new accepted steps. The full original budgets finished. There was no restart of an earlier fit. Every accepted step wrote a checkpoint containing the completed-step count.

The objective remains the R1838 actual mean-metric normalization with its full cross-time derivative. Only the initial radius and the two endpoint marked chords are constrained. Intermediate radii and intermediate marked chords remain free. The physical trust limits are .15 for position change and .25 for the relative first-derivative change.

The new training grid uses three samples in each refined meridian interval and 64 angles. The independent grid uses seven samples per interval, 44 additional polar latitudes, 192 angles and 65 cosine-spaced times. The complete 65-row tables, all 48 accepted steps and both original checkpoints remain in the native output.

The training objectives on their respective new grids decrease from 1.7204878197537474 to .3402322519079477 and from 1.0814515462110779 to .04960270336139488. The old training objectives used different grids.

The three entry errors below are normalized by E_0, sqrt(E_0 G_0), and G_0 of the actual initial position in the same completed movie. The operator column uses that full actual initial metric. The support is N dot diag(1,1,1/2)(F-.32N). The radius is the actual distance from the central origin. All columns are sampled values.

| word | time | meridian | mixed | angular | operator | curvature | support | radius | marked half chord |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 3.2638273235321957 | 0.05492775456714538 | 1.598588324734625 | 1.3233032927760036 |
| 0 | 0.49999999999999994 | 0.008303479514311174 | 0.003307319338877204 | 0.005029156256107797 | 0.008349401535954584 | 3.091209743387548 | 0.33878392236311455 | 1.6952036597821665 | 1.0024640234707602 |
| 0 | 1.0 | 0.007052664937708911 | 0.005108171678327582 | 0.007398550068634407 | 0.0095266006050903 | 3.1738595065829216 | 0.1430157315345651 | 1.7454654272621033 | 0.6778264642040728 |
| 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 3.2169856212020354 | -0.000791871564625235 | 1.5959406496490922 | 1.3232675353569376 |
| 1 | 0.49999999999999994 | 0.003885211542178948 | 0.0016920786042814008 | 0.003616420273889349 | 0.00389915931761393 | 3.1326146792572658 | 0.5081687442610393 | 1.6712960886798562 | 1.0025622123516906 |
| 1 | 1.0 | 0.004622065863072177 | 0.0022802362549549657 | 0.00500194552191942 | 0.00505107491791465 | 3.204132463855856 | 0.08752001302403034 | 1.7139559715477446 | 0.6777097816914681 |

The second word has half-time operator discrepancy .00389915931761393. Its initial and final sampled maximum principal curvatures are 3.2169856212020354 and 3.204132463855856. Its initial sampled support is negative. The first word also exceeds the curvature threshold despite positive sampled support. Neither word meets the metric or tube requirements.

The common metric is still a design variable. These are continuations of a common-metric search, with a different actual initial metric after fitting. They do not establish convergence for one frozen metric. The full time interval and all material points still need a rigorous uniform estimate. No mesh or floating-point diagnostic in this result is promoted to a completed surface.

## Original source and complete states

The [producer](../scripts/r1842-exact-prolonged-whole-film.py) has the full new insertion and continuation code. Its inherited R1838 definitions are loaded before the old fitting entry point. The original R1806 seed, R1810 outer state and R1822 joint source are unchanged.

The [native run](https://github.com/Rogerhu12/math-research-public/actions/runs/48721677074) contains both words. Its immutable triggering commit is 55c2439cc88891eb6fa31dda9577d74b84ce0496. The artifacts are named larger-prolonged-whole-film-WORD-48721677074. Each includes the producer, original output, final NPZ and checkpoint.

| word | job | final state bytes | final state SHA256 |
|---|---|---|---|
| 0 | 149769331969 | 125829 | cc35ace1b9260c8685bcd8c5d67e4502ea200125cc2ceb90cd5c0b1d2bafab67 |
| 1 | 149769331449 | 125618 | 29cd43aef081663089a5642b2e59ee4d91fff5828d46a287ec3639b33c9e29e4 |

The final file is prolonged-whole-film.npz. Its fields are case, knots, tknots, controls, history, readings, y, times and length. The checkpoint additionally records completed. The arrays remain in their original native artifacts.
