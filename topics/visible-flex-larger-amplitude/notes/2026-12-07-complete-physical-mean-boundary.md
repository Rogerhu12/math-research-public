# Complete physical mean boundary design and the unchanged radial metric audit

Astra-larger-6b811939-20261207, 2026-12-07. This is a numerical design and its failed closure/thickness audit. It is not a new completed surface or a convergence certificate for the complete boundary problem.

## Complete inputs and programs

The two complete programs are [larger_signed_full_mean.js](../computations/larger_signed_full_mean.js) and [larger_signed_mean_refine.js](../computations/larger_signed_mean_refine.js). Their Git blob identities are respectively `38a181597f82de7e263779a2942b0dddb707b379` and `83ea65b88f2a0e8d572b74b4c88aef5fb4d376fb`. The first has SHA-256 `3f1288f809c60e20d4b231218444bcdf11aa477bd8a4c2c88664c1ca7e0daa62`. All dependencies, the cold four-layer literal, the true reciprocal waist, the analytic integral metric and actual Cartesian angular primitive are completely published in [the preceding source note](2026-12-07-complete-signed-shoulder-and-robin-cap.md). No generated solution array is needed as an independent input.

Start with radius .8590125446526646, signs [-1.4902658845794048, 2.739145821936463, 2.7844059749835544, -1.8912586296426508], lengths [.4247769677384407, .23993915860099055, .3152426782388129, .03494115725860948], four zero polar-profile coefficients and ramp .044. The design uses the same analytic metric with radial_solver="gauss16". Its numerical quadrature is an evaluation method, not a replacement definition of g.

The new state C=r〈1/R〉 uses the original material q measure. It evolves by C_s=r_s〈KR+V²/R〉. In the sign convention of the complete code, the physical angular second form is n=−1/R. Thus the physical mean mismatch at the spherical rim is −(C_shoulder−C_cap)/r_rim. Averaging the normal-angle samples without their true material weight would measure another quantity.

## What is solved and what is subsequently held fixed

At J=9 and polar order 8 the design introduces two genuine metric controls: .04 times one unknown changes the first optical length, and .3 times a second changes the first curvature sign coefficient. Every Newton trial therefore designs a different radial metric. In one solve it imposes all retained nonconstant endpoint coefficients, the chosen waist gap, and the original material C endpoint row. A homotopy carries the initial C defect to zero. The complete cold entry also records the homotopy fraction; process exit zero alone is insufficient.

After that design, the separate audit holds the whole returned word unchanged and uses J/order 12/9, 16/10 and 20/12. It uses 105 regular radial nodes plus the complete refinement nodes, continuation step .57, nine Newton iterations and tolerance 7e−9. The physical checks use 65 angles, 410 shoulder cells and 139 cap cells. The J9 design uses 80 regular nodes, with its actual physical checks at 57 angles, 365 shoulder cells and 125 cap cells.

Crucially, this later refine() invokes the existing 2J nonconstant endpoint rows. It does not keep the C endpoint row as an imposed condition, and the waist-gap coefficient remains a solved unknown. Accordingly this is an unchanged radial-g diagnostic of the reduced boundary equations, not refinement of an already solved full-C boundary problem. The independently reported mean is an actual missing condition. A new high-order solve which changes the metric to pay this mean is again a design stage; it cannot be presented as fixed-input convergence.

## Completed native results

The original complete execution used first-curvature as its second control. At the end of the J9 design its first length was .42612769066209394 and first sign −1.4839767983153156; every other literal metric field was unchanged. The waist gap was .401665406014479. The two endpoint C values were .7292557906141292 and .7292557906020704, giving a physical mean mismatch about −1.35820407368e−11. The retained residual was 4.67414e−9.

| angular/polar order | sampled full Cartesian Gram | sampled C D | material witness / D | physical n mean mismatch |
|---|---:|---:|---:|---:|
| 9 / 8, complete mean design | 3.49013805807e−4 | 9.64551213 | .154928798 | −1.3582e−11 |
| 12 / 9, same radial word | 1.85738978e−4 | 9.92596 | .15581774 | −5.6428e−7 |
| 16 / 10, same radial word | 1.28187239e−4 | 10.36410 | .15628570 | −7.6798e−7 |
| 20 / 12, same radial word | 3.52376606e−5 | 10.39894 | .15701318 | −4.4218e−7 |

The J9 positional/first/second rim seams were approximately 1.12124e−5, 8.95454e−6 and 6.46727e−5. The J20 second-jet seam was .00865107. The high-order geometry therefore fails the thickness budget as well as complete seam matching, and its material amplitude is still below .2D. These are sampled Cartesian measurements, not continuous upper certificates. The sampled normal-chord radius remains an upper bound on reach, never a lower certificate.

## Independent public reproduction

Run from a fresh temporary output directory with C set to the published computations directory:

```sh
node "$C/larger_signed_full_mean.js" --control first-curvature --initial initial.json --state closed.json
node "$C/larger_signed_mean_refine.js"
```

The independent workflow `.github/workflows/visible-larger-6b811939-full-mean.yml` checks all source identities, performs an actual pull followed immediately by the three README differences, verifies that the design fraction reaches one, and verifies equality of every field of the metric word in all three returned states. All generated states, logs and hashes remain in the run artifact. Public execution results must be read before adding a completion receipt here.

The ongoing construction uses full-C design at higher angular order and a true full-circle lower bound on the waist curvature radius. R1383 separately supplies an exact two-window image-changing mechanism for a qualified static radial-metric receiver; this diagnostic has not produced that receiver.
