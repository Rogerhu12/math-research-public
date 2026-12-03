# Train the actual developed world metric and the real cap frame

The signed angular transport has now been independently executed on the saved actual maps, Actions47200867999. It reproduces the location and size of the large world errors in the first potential runs: fixed6.49821620 versus Fourier/ODE6.49806371, design1.55465854 versus1.55466972. Pointwise(B,C) differences were at most(2.221e-5,.00105454) and(9.992e-6,.00065213). The difference is still far from ppm and must be refined for a successful candidate. Fixed and log-length derivative checks were at most1.26e-9. The stored initial potential itself has world spectrum15.9769 at the last rim; merely preserving its attractive scalar radius readouts would not solve the world metric.

The source now uses the actual transport B,C as its principal metric residual. The three terminal frame-defect components are included too. The latter detect angular frame spin invisible to the two Gram entries. If the terminal defect vanishes as a function of angle, the true cap frame and developed frame differ by one constant orthogonal transformation, giving the same true position/tangent/normal two-jets. Approximate terminal defects remain measurable errors.

## Actual constraints, complete C² space

The former extra P_ttt(0)=r_ttt(0)=0 restrictions are removed. They were a C³ selection, whereas the reflected surface needs C². All original saved coefficients remain exactly representable in the larger space. P_t(0)=r_t(0)=0 and the actual polar two-jets remain exact.

The desired material waist gap d=.52 is imposed by eliminating one odd angular coefficient. If the two waist potential values have even mean c and odd half-difference o, the actual signed radius gap is imposed with

```
o = sign(original gap) (d/2) sqrt(2c-d²/4).
```

The eliminated coefficient's complete derivative is included. This prevents the scalar solver from paying its equation by silently reducing the actual waist displacement.

In the design arm, r(0) is another eliminated scalar. For the actual waist P, the integral of
`sqrt(r(0)²/(2P)−P_u²/(4P²))`
over a material quadrant is solved to pi/2 by a monotone scalar root. Trials with no positive regular root are rejected. The root derivative is included in every radial metric variation. This changes the selected metric and is explicitly a design step. In the fixed arm r and L remain the identical stored metric, and closure remains a residual.

The two arms both read the same immutable initial.npz, artifact15769554681, SHA256 `efa7caff3d3321c17b1f854082cafa4f80010b21fd2f57a389931b3c308b8a68`. They do not independently refit a reference metric. Its original identity is b57e1b19b31c4c808aaedff4afa87020e897b569c2c7a680c2f61006797f73e9; only design may change it.

## Independent actual geometry after training

The complete directional derivative check now includes all hard eliminations, physical length and the signed angular RK4 transport. Radial midpoint stations are represented explicitly, not inferred inside the integrator. A small scalar-equation term is retained for interstitial control, while world B,C and the cap frame receive the principal weights.

After solving, the program again develops actual periodic Cartesian coordinates. It computes actual first and second world derivatives, support, local curvature, area and all six cap two-jet differences under one fitted cap registration. Negative actual radial support is reported as a fold diagnostic. Those are independent finite evaluations and are not called a global reach proof.

The current physical geometry goals remain radius1.285, support.257 and curvature3.88, together with the exact.52 waist gap. They require dense checks and then continuous bounds on the same candidate. Positive image quotient still needs the genuine flat-region marks on that candidate.

The nested Cartesian trial separately showed why new physical waist input is allowed: the frozen reference's actual K(0)≈−2.29342 and the retained old waist's small planar curvature imply an incompatible large meridional curvature if that whole waist is preserved. This does not exclude a different waist with the same metric. The new P design keeps its radial second derivative free; it is not tied to that old curvature distribution.
