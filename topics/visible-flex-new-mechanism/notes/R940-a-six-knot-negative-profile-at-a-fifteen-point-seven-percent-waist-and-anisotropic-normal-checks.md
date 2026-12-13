# A six-knot negative profile at a fifteen-point-seven percent waist and anisotropic normal checks

**Numerical evidence.** The [standalone Node evaluator](../scripts/r940_evaluate_the_interpolated_sphere_with_six_negative_knots_and_the_full_polar_ramp.js) defines a $C^2$ map on a whole sphere with the three coordinate reflections. Its opposed waist marks give a displacement of $.46862108679$ and the sampled diameter is about $2.976525$, for a ratio of $.157439$. The sampled curvature radius divided by diameter is about $.100255$. The same metric and all waist and profile coefficients are used for every resolution, including those with fewer polar modes than waist coefficients. A useful extra test is to project along a linear expanding flow. For these samples the ordinary support at one shoulder is below the desired radius.

This measures one orbit of the angular action, giving $\delta_{\rm E}=0$. The samples give no uniform error bound, no reach certificate and no proof of an exact solution at the fixed data. The desired marked amplitude is still substantially larger.

## Reproduction

Run the linked script with Node, without dependencies. The default prints the first four resolutions below. The option `--extra` adds the fifth. As a module it exports `source`, `levels`, `diagnostic` and `model`. For example

```js
const trial = require('./r940_evaluate_the_interpolated_sphere_with_six_negative_knots_and_the_full_polar_ramp.js');
const X = trial.model(trial.levels[2]);
const frame = X.at(0.08 * X.L, 0.5, Math.PI / 2);
```

The inputs are signed meridian arclength $s\in[-L,L]$, material angle and phase, both in radians. A quarter-turn path takes phase $t\pi/2$, $0\le t\le1$. The returned triples are $X,X_s,X_\theta,X_{ss},X_{s\theta},X_{\theta\theta}$ after the shift. The reference metric is $ds^2+R(s)^2d\theta^2$, with $R$ given by `X.radius(s)`. The function `source.rows(mesh)` gives the underlying shooting data before the polar correction and interpolation.

## Profile and spherical map

Use $f_{xx}=B f$, $f(0)=1$, $f_x(0)=0$, $R=1/f$, $ds/dx=\sqrt{1+f_x^2}/f^2$. These are the variables of the [mixed boundary calculation](R940-matching-the-positive-ramp-and-the-pole-as-one-boundary-problem-at-the-fifteen-percent-waist.md). In the upper half the six negative knots have square-root magnitudes
$$
  (1.0734180939399829,\ 1.4414700731896872,\ 
     1.220691917099993,\ 1.225310307512155,\
     1.630143176591933,\ 1.4822406865127087).
$$
Use the six negative **squares**, followed by zero, at equal spacings on $0\le x\le t_1=.38596539834688204$. In the next length $t_2=.015561264295269722$ use the five values
$$
       0,\quad .6506263514329178^2,\quad
          1.9680092639889304^2,\quad 2.2547920319811783^2,\quad 2.25^2
$$
at equal spacings. Between successive values $a,b$ use $a+(b-a)u^2(3-2u)$, where $u$ runs from zero to one. Finally $B=q^2=2.25^2$ to the pole. The values of $K$ on the two ramps follow by $K=Bf^4/(1+f_x^2)^2$. The zero between the two ramps is not simple. None of the simple-turn analytic inverse results is assumed for this calculation.

The full list `coefficients` consists of 36 waist data and $t_1,t_2$. The material angle on the waist satisfies
$$
       W(\eta)=\theta_\eta=1+\sum_{j=1}^{36} c_{2j}\cos(2j\eta)
$$
with normal angle $\eta$ and $\theta(0)=0$. In particular $c_2=-.7054232328765528,\ c_4\approx-.063752,\ c_8\approx.033618$. The primitive of $W(-\sin\eta,\cos\eta,0)$ is centered at the origin. The opposed half-width difference is
$$
                2\sum_{1\le j\le36,\ j\ {\rm odd}} c_{2j}/(1-4j^2).
$$
The quarter-turn comparison takes two antipodal marks on the first axis to two on the second. The change in their distance divided by two bounds the maximum registered error from below for every spatial isometry. This gives a witness, without asserting that the chosen pair maximizes displacement.

During the search we varied the profile with the waist data. A penalty was used on the negative-belt expression
$$
       \left(1.18-
         \frac{R'(S)+.23(R(S)-1)/S}{S R''(0)}
       \right)_+ ,
$$
where $S$ denotes the arclength at $t_1$. The fraction is about $1.181532$, above the $1.112$ threshold of the [weighted acceleration test](../results/R940-a-weighted-acceleration-test-and-a-required-positive-cap-integral-for-a-thirty-percent-waist.md). The fit also used the pole mismatch and sampled curvature and distance from the origin. With this profile initially selected, we fixed the knot heights, $q,t_2,c_2$ and used the remaining coefficients and $t_1$ to zero the 36 nonconstant projected matching errors on the third mesh. This selection happened before freezing all inputs in the evaluator. At the other resolutions no matching equation is refitted.

On the negative part use the transported angle initialized by $\eta$. At $B=0$ convert the second-form data to the material angle with the transported Jacobian. Use the coupled positive ramp and ellipsoid iteration of the mixed boundary calculation above. Compute the Cartesian nodes and frames by the same integration. The constant angle trace, modes above the truncation and terminal Cartesian frames need separate checks even when all retained matching coefficients are small.

The construction of the map and the regularity argument are those of the [whole sphere interpolant](R940-a-closed-C2-interpolant-with-analytic-coordinate-derivatives-for-the-fifteen-percent-waist.md). Specifically, first correct the two meridian jets approaching the pole, then use the degree-nine angular interpolants, with the integer Bernstein test of the angle derivative against $1/4$. The material-angle meridian jets are now evaluated on each row. Use the quintic between consecutive rows and the exact polar endpoint jets. These give $C^2$ regularity for the interpolant, including the poles and mirrors, with stored values considered as real coefficients. The separate fixed reference radius calculation uses 3072 panels for the negative region, 512 for the positive ramp and 3072 in the final polar variable. Use the common arclength remapping and its derivative factors as in the linked construction.

## Fixed-input sample checks

Here $n$ counts nonconstant even frequencies retained for the ramp and pole. $N$ counts quadrant panels. The next three counts give the transport, positive ramp and polar panels. Join measures the larger sampled mismatch in the two normalized second-form variables at the two joins. Frame is the largest of the uncorrected pole position and frame component errors. The Gram column is the maximum operator error in parts per million for the interpolant, on the uniform $N$-panel grid of material angles and four equally spaced samples per arclength panel including its initial endpoint. This excludes the pole itself. The curvature column uses the actual metric of the interpolant and the triples of second derivatives. $D_h$ is twice the largest sampled norm, as the three reflections give central symmetry.

| $n$ | $N$ | Panels | Join | Frame | Gram, ppm | $D_h$ | $\max\lvert\kappa\rvert$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 18 | 54 | 90,20,72 | $5.67\cdot10^{-5}$ | $2.80\cdot10^{-6}$ | 136.80 | 2.976507 | 3.35091 |
| 26 | 72 | 120,28,96 | $1.11\cdot10^{-6}$ | $5.65\cdot10^{-8}$ | 2.6138 | 2.976525 | 3.35109 |
| 36 | 102 | 180,40,144 | $8.45\cdot10^{-8}$ | $9.90\cdot10^{-9}$ | .25190 | 2.976525 | 3.35093 |
| 48 | 138 | 252,56,194 | $6.26\cdot10^{-8}$ | $4.36\cdot10^{-9}$ | .09557 | 2.976525 | 3.35108 |
| 60 | 174 | 306,68,244 | $6.82\cdot10^{-8}$ | $4.19\cdot10^{-9}$ | .10164 | 2.976525 | 3.35093 |

The final sampled Gram error rises slightly, so the table cannot establish convergence to solver tolerance at this fixed input. The raw pole and join tests refer to the shooting calculation. The Gram and curvature samples refer to the closed map. No interpolation between the displayed mesh sizes is used for these tests.

## An expanding flow in the normal-layer test

For this shell the sampled minimum of $X\cdot N$ is about $.239815$, below $.1D_h$. Here $N$ is the exterior unit normal. For $A=\operatorname{diag}(1,1,1/2)$ the sampled minimum of
$$
                         \frac{N\cdot A X}{N\cdot A N}
$$
is about $.59891$. This suggests using the flow of $x\mapsto A x$ to check the whole layer, including the portion above the short axis where the vertical component of the normal is negative.

More generally, on any connected closed oriented $C^2$ immersed surface in space suppose $A$ is symmetric positive definite and the inequalities
$$
                 N\cdot A X>r N\cdot A N,\qquad \|dN\|<1/r
$$
hold everywhere, with the norm using the induced metric. Then $X$ is an embedding of reach at least $r$. In fact for each $|\xi|\le r$, $X_\xi=X+\xi N$ is immersed with the same normal, avoids the origin and satisfies $N\cdot AX_\xi>0$. Every nonzero point has a unique representation $e^{tA}u$, $|u|=1$, since its norm increases strictly along the flow from zero to infinity. The projection to $u$ is smooth and has kernel spanned by the velocity of the flow. Thus on the immersed layer the projection is a local diffeomorphism, hence a covering of the sphere by compactness. It is one-to-one by connectedness and simple connectivity of the sphere. At fixed $u$ differentiate the intersection of the layer with this orbit and take the normal component. This gives $dt/d\xi=1/(N\cdot AX_\xi)>0$. Consequently different layers are disjoint. Existence of a closest point and normality of a minimizing segment now give the assertion.

Application to this particular numerical family would require continuous bounds, including on the metric and the polar limits. Such bounds on one parametrized member would suffice throughout the pure angular shift, since the image is fixed and the shift preserves the comparison metric.
