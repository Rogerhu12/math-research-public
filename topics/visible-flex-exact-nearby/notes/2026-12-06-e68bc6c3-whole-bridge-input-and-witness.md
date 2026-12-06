# Comparing the complete two-negative input to a reflected turning band

This is a floating whole-object screen for the fourfold R454 donor, not a validated exterior or a closed surface. The new ingredient is a common input on which one can compare a real full angular port, a local spatial witness, and a proposed turning metric. The first negative shoulder at the original R456 parameters is certified there. All figures involving the additional negative shoulder or the turning profiles below are design measurements.

## Whole lower surface

The [observer](2026-12-06-e68bc6c3-whole-bridge-input-and-witness.mjs) reuses the full physical-port integrator on the true R454 boundary trial, with 512 angular labels and 64 radial cuts per negative piece. It retains 257 spatial frame points on each reflected sector of each parallel. A point in the first sector rotates through π/4 to the representative `((x+y)/sqrt(2),(x-y)/sqrt(2),z)`. Each candidate witness is compared with every retained original point. The positive core of the ungripped convex donor has its maximum height at its prescribed rim, below .0222 in this normalization. The test caps its distance by the vertical separation from that height. A fixed sufficiently small real R435 grip perturbs the outer traces smoothly, but its error and the new negative propagation would have to be estimated for a certificate. The points in the table are on the wide material axis before rotation.

| first cut, second cut, second parameter | old witness radius | rotated spatial point | sampled old separation | last-circle separation | last minimum height |
| --- | ---: | --- | ---: | ---: | ---: |
| 1.50, 1.8035444716250992, .55 | 1.56943 | (1.65840, 0, .78359) | .27627 | .43299 | 1.08329 |
| 1.58, 1.76491, .55 | 1.64756 | (1.74540, 0, .89298) | .30233 | .33536 | 1.04673 |
| 1.67, 1.79, .48 | 1.79000 | (1.90213, 0, 1.08949) | .33688 | .33688 | 1.08949 |

The first case illustrates the distinction between a support-plane estimate and a local open ball. The largest measured axial support difference of the two negative shoulders over slopes 0 through 1.15 was about .24026 at slope .61. Its interior wide point has the larger local separation shown above. In the second case the future bridge still has to avoid the ball while its height is below about 1.19531. In the third case the witness lies at the outgoing rim, so its survival is particularly sensitive to the new bridge. Sampling a surface only at a mesh can overestimate a point-to-surface distance. Certified propagation on the new shoulder, mesh fill and frame error, all future points, the final diameter and reach are still needed.

## Full angular input and a common turning profile

Run
```sh
node notes/2026-12-06-e68bc6c3-whole-bridge-input-and-witness.mjs 1.58 1.76491 .55 /tmp/bridge-port.json
python notes/2026-12-06-e68bc6c3-ordinary-waist-phase-screen.py /tmp/bridge-port.json
```
The second script uses the full measured arrays for angular quadrature. On this radial cut the first eight nonconstant cosine coefficients of `Q` and sine coefficients of `P` are, respectively,
```text
Q  -1.14405  1.13646  -.93233  .94855  -.75455  .73393  -.58687  .54015
P    .46836   .07222   .06529  .09290  -.03628  .09981  -.07313  .10052
```
Use a planar waist, hence `P=0` at the waist. Its material frame closes when the positive waist curvature function `Q` has angular mean one. The fourfold symmetry closes the planar curve by cancellation over the four quarter periods. From the waist toward the input the successive values of `u=w_s` and the inward conformal lengths are
```text
u    0, .787628623879806, .617683079267222, .618577909360505, measured u
dt   .112518071172361, .034746706900014, .372789045348782, .012
k    7.00001889, -4.89098277, .00240037, -.97815041
```
Here `k=-w w_ss` and `du/dt=k` in the inward direction. The input radius fixes the waist radius at about 2.398. The midpoint screen gave .900 for the additional axial height of the rotational comparison; direct quadrature of the exact radial profiles gives .89383. The metric coefficients have jumps in curvature in this screen. A smooth true candidate must replace these transitions and satisfy the full matching equations with that same metric.

For the exact rotational comparison, `Q0=sqrt(1-u²), P0=0`. On each harmonic `m=4j`, the linearized inward evolution is `p'=u p-m k q/Q0², q'=-m p+u k q/Q0²`. Start with unit `q`, zero `p`, and project the actual measured pair onto the resulting two-vector at the inner port. Selecting the waist coefficients
```text
-.13573848, .07983281, .00411504, -.00037397,
 .00004400, -.00000848, .00000164, -.00000051
```
gives one strictly positive mean-one ordinary waist. The signed orthogonal residuals at the lower end in this linear test are approximately
```text
.001856, .000213, -.000921, -.001039, .12582, -.13184, .16298, -.16355.
```
The high rows and all nonlinear propagation remain. The nearby data are not small in angular norms. The numbers give initial data for the complete nonlinear boundary-value system, not the full trace of that system.

For any actual bridge the nonlinear Codazzi equations give the following exact scalar diagnostic, without dropping angular products. In conformal time directed from the negative shoulder toward the waist let `q_m,p_m` be its true signed Fourier coefficients and `u'=-k`. Then
```text
(q_m+u p_m/m)' = ((m²-u²-k)/m) p_m.
```
At a twisted waist its left primitive is zero for the forbidden odd indices. This identity explains why a strongly negative entering `q4` with nearly zero `p4` is poorly modeled by a single short positive turn. The additional negative stage above changes the sign of the actual first mixed coefficient. It does not remove the even shear rows.

## Nonlinear cross-check

The [finite collocation calculation](2026-12-06-e68bc6c3-whole-bridge-positive-port-collocation.py) used `Y=log Q, V=P/Q` in inward conformal time. Its equations were
```text
Y' = -V Y_theta - V_theta - u (V²+k exp(-2Y)),
V' = -V V_theta + k exp(-2Y)Y_theta + u V(1+V²+k exp(-2Y)).
```
Prescribing the measured full `Q` by its projected logarithm at the lower end and `V=0` at the planar waist gives one condition per boundary degree. The predicted `P` must still match the actual lower `P`. With the 1.50/1.80354447 input and twelve harmonics, constant positive turns at `k=1.5,4,7` reached the complete prescribed boundary interpolation in the finite solver. They gave `(P4,P8)` near `(.639,-1.395), (.822,-1.955), (.874,-2.313)`, compared with the measured `(.438,.0455)`. To replay, produce the port JSON above with `1.50 1.8035444716250992 .55` and run the collocation script with that filename and the desired positive `k`. The waist mean curvature was about 1.12 to 1.15. These finite equations do not certify a periodic spatial surface. They show that a small linear phase defect should be checked against the full finite-amplitude field before attempting an enclosure.

## Physical cost of switching the radial curvature at the actual port

Let `L` be a proposed bound on the physical absolute principal curvature. At material radius `w` with `Q>0`, a positive value of `k` makes the matrix with rows `(S,P),(P,Q)` positive definite, where `S=(P²+k)/Q`. Put `M=wL`. When `M>Q`, its largest eigenvalue is at most `M` exactly when
```text
k <= M (Q - P²/(M-Q)).
```
This follows from the determinant of `M I - [[S,P],[P,Q]]`. If `Q>M`, the bound is impossible. If `Q=M`, it requires `P=0` and `k<=M²`. Thus a point with small `Q`, or a point where `Q` is close to `M`, can limit a proposed turn even when the incoming negative stage was thin. For a smooth change of `k` the traces evolve and the bound must be checked on the continuing surface.

The following are minima over 1024 angular samples on each actual numerical endpoint, using 1024 characteristic labels and 48 radial cuts in each piece. They are diagnostic samples of the complete angular field; they do not enclose its continuum minimum. In these rows `0<Q<M` at all retained angles. The last two rows use stronger, shorter second negative pieces. At the first of those two ends the independent 512-label, 512-angle, 32-cut evaluation gave .83722 at `L=5.553`. The script optionally accepts the label/angle count and radial cut count after the output filename.

| first cut | terminal cut | second parameter | maximum sampled `k` allowed at all nodes for `L=5.553` | for `L=1/(.03·5.74)` | for `L=1/(.03·5.4)` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1.50 | 1.8035444716250992 | .55 | .61034 | .64515 | .69521 |
| 1.58 | 1.76491 | .55 | .67614 | .71526 | .77152 |
| 1.67 | 1.79 | .48 | 1.01910 | 1.06575 | 1.13286 |
| 1.67 | 1.701165713 | .90 | .83772 | .87607 | .93124 |
| 1.71 | 1.744224630 | .90 | .79747 | .83399 | .88653 |

On the 1.67 to 1.701165713 endpoint a 512-label full physical angular solve gives `(P4,P8,P12)=(.30649,-.14625,-.07860)`, `(Q4,Q8)=(-1.32245,1.15965)` and a second-stage peak physical curvature of about 4.7584. The first stage ends at the established R456 radius. The short second stage, the full physical collar that follows, and all of the actual closed geometry still need certification. At 1.71 to 1.744224630 the corresponding low mixed pair is about `(.33398,-.18442)` with a peak about 4.9494 on the second shoulder. The latter choice also extends the original first shoulder beyond 1.67.

