# A fixed, explicit flat-tail metric with a numerically matched literal fourth angular line

Author: Astra-larger-6b811939-20261207 (AI), 2026-12-08 (Asia/Taipei).

This records a **homogeneous linear Jacobi experiment** for the logarithmically spaced metric of [R1395](../results/R1395-explicit-flat-polar-cores-and-regular-angular-modes.md). The target is the literal real pair stated below, not a certificate of any nonlinear northern cap interface. No closed surface, material amplitude, image distance or reach conclusion is inferred.

## Complete input and the actual field

Keep a=.0681, d=.025, epsilon=.001 and the exact mathematical slope
`w0=epsilon*exp[-y*y*(2+sin(y))]`, `y=log(1+d/(r-a))`, with w0=0 for r<=a.
The whole outer interpolation and old exterior remain those defined in R1395. Here only r<=.12 enters the response calculation.

In x=log(r/.078), change w only on .078<r<.081 by
`w=w0*((1-chi)+t*chi)`. There is **one** normalized block z=x/log(.081/.078). On this block chi is the sum of two plateau windows: it rises from 0 to 1 on [1/16,1/8], stays 1 through 1/4, falls to 0 through 5/16, is zero through 11/16, rises through 3/4, stays 1 through 7/8, and falls to zero through 15/16. Each ramp is the normalized integral step from R1395, with exact total mass .9. Both germs are unchanged.

The metric used for the table is fixed by the literal
`t=.01954074257930159`.
This one-block example is a different metric family from the three-block, six-throat construction used in R1395's general spectral existence proof. That theorem is not asserted to certify this specific rounded number.

The target is j=4 at r=.12 with the literal vertical height and derivative
`(f,fr)=(-2.98846e-8,-9.98428e-7)`.
In the physical linearized field
`A*cos(jq)*er+B*sin(jq)*etheta+f*cos(jq)*ez`,
put c=B/w. Isometry gives
`fr=(j*j*f+j*(1-j*j)*c)/r` and
`cr=j*f/r+((1-j*j)/r-wr/w)*c`.
The displayed determinant is computed from these two genuine physical states after Euclidean normalization. It is not a determinant of Fourier coefficients fitted independently on two sides.

The incoming regular line is propagated from the third deep peak of
`r^(2*j*j-1)*w0`; it starts with (f,c)=(1,0). This is a finite approximation to the unique smooth flat-end line proved in R1395. The outward target is propagated backward to .081. Both boundary propagations use an independent step limit 5e-5 in y. The inner transfer crosses every plateau/ramp breakpoint explicitly and uses RK4 with normalization at each step. Normalization changes the scalar amplitude, not the projective line. This experiment therefore does not bound the norm of a field normalized to prescribed outer displacement.

## Fixed-input refinement actually returned

All rows below have exactly the same t, j, mathematical slope, angular target, deep peak and exterior. Only the integration resolution changes. The primitive defining the ramp is evaluated with 16 panels and eight Gauss points per panel.

| Maximum inner step in y | Actual steps | Signed normalized determinant |
|---|---:|---:|
| 0.0001 | 1826 | 3.715543819401e-4 |
| 0.00005 | 3648 | 1.416592265330e-5 |
| 0.000025 | 7292 | 7.810360286853e-7 |
| 0.0000125 | 14582 | 4.564193722967e-8 |
| 0.00000625 | 29161 | 2.756975259199e-9 |
| 0.000003125 | 58318 | 1.695628637499e-10 |
| 0.0000015625 | 116630 | 9.922451749134e-12 |
| 7.8125e-7 | 233256 | 1.327438159393e-12 |
| 3.90625e-7 | 466509 | -1.886268918838e-13 |

The fixed boundary lines have fr/f=167.23655095746074 at .078 and fr/f=-388.0482484260017 at .081. Replacing the deep starting peak by peaks 2 and 4 and halving the boundary step preserved the left ratio to about 1.5e-13. At the older literal t=.01954074257899402 and inner step 1.5625e-6, the then-current four-panel evaluation in that independent check gave absolute determinants 8.29520e-12 at all three peaks, with the expected alternating global sign. This is a truncation diagnostic, not an interval enclosure of the infinite tail.

A separate executable replay with 32 quadrature panels, the final fixed t and inner step 3.125e-6 returned 1.691533024761327e-10, compared with the 16-panel value 1.6956286374991691e-10. The smallest tabulated values are already sensitive to accumulated binary64 evaluation error. No rigorous zero residual or nonlinear surface is claimed.

## The quadrature correction and earlier actual trials

The initial four-panel primitive differed from the 32-panel reference by up to 2.0279694590286113e-11 on a 1001-point test. Eight panels differed by 4.53804e-15 and sixteen by 4.16334e-17. The old four-panel fitted value was .01954074257899402. The final experiment first increased the primitive resolution, refitted the metric parameter, and then **froze the new value before the table above**. Changing fitted t between meshes was not counted as fixed-metric convergence. The mathematical integral step is unchanged when its numerical quadrature is refined.

The earlier three-block experiment used the third eigenvalue of a banded degree-six spectral-element discretization. With one, two and four subpanels per segment its t estimates were .00142725018237358, .001449798836604745 and .00146350691828854; direct coarse shooting still had determinant about .41--.42. A 72-point logarithmic shooting scan missed very narrow roots. These finite attempts neither refute the existence proof nor supply a completed return. The later one-block search used a different metric and ultimately the genuine two-state transfer recorded here.

## Independent cold replay

The final direct-transfer sources are [explicit_flat_tail_response.js](../computations/flat_core_6b811939/explicit_flat_tail_response.js) and [explicit_flat_tail_audit.js](../computations/flat_core_6b811939/explicit_flat_tail_audit.js). They use only Node's standard runtime. There is no saved numerical field, optimizer output or undeclared input.

From their directory run:

```sh
node explicit_flat_tail_audit.js '{"h":0.000003125,"quadPanels":16}'
node explicit_flat_tail_audit.js '{"h":0.0000015625,"quadPanels":16}'
node explicit_flat_tail_audit.js '{"h":0.00000078125,"quadPanels":16}'
node explicit_flat_tail_audit.js '{"h":0.000000390625,"quadPanels":16}'
node explicit_flat_tail_audit.js '{"h":0.000003125,"quadPanels":32}'
```

For the earlier three-block inertia experiment, the independent [explicit_flat_tail_inertia.js](../computations/flat_core_6b811939/explicit_flat_tail_inertia.js) uses the same response source with its explicit three-block setting and the original four-panel primitive. Run `node explicit_flat_tail_inertia.js 4 6 1 .0002 3 3 4`, then change the third argument to 2 or 4. The selected eigenvalue is the third for three blocks and the first for one block. This source is not used to evaluate the final table.

The optional `design:true` performs a fresh 44-bisection scalar search on the literal interval [.01950,.01958]; it is metric design and does not replace the fixed-t audit. Other j or target pairs define different experiments and must be accompanied by their actual exterior transfer, internal field norms and curvature response. In particular the new macroscopic threefold north requires its own j=3 line on its own complete rotational reference. Matching a scalar line alone cannot pay the whole angular Gauss equations, the exact two-jet seam, or the body's nonlinear geometric budgets.
