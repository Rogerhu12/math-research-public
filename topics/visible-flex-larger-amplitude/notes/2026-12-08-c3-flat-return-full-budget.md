# Third angular harmonic on a flat polar disk and a signed return shoulder

The exact northern reference uses C = −.65, meridional cut 3, and pole parameter b₀. The target b₀=.1 has a seven-label separation of .8123933140 in absolute units. The two reflected three-point orbits and the pole supply these labels. The initial rotational surface is the member b₀=0.

The southern reference has an exactly Euclidean central disk of radius a=.0681σ. On the first ascending chart put rA=.12σ, D=(rA−a)expm1(3.5/8), y=8 log(1+D/(r−a)) and w=.003 exp[−.08y²(2+sin y)]. The meridional slope is w. The four following slope levels, three outer angular interpolation arcs and the eight independent control numbers are literal constants in c3_reference.js. The outer arcs cross their equator. At b₀=0 the north-facing outer port has radius 1.64886952794, outward southern radial derivative −.13229334443 and K=.13059260892. With the amplitude normalized as the derivative with respect to northern b₀, the target southern vertical displacement and its radius derivative are −1.36598760850 and −4.82041947156. The circumferential displacement is +1.35665999687.

The radial calculation transports the third-harmonic regular line of the logarithmic flat end. It truncates the interior at the fifth deep peak and propagates the normalized state with RK4. It uses 1600 inner radial samples and 700 per ordinary exterior piece for the nonlinear starting fields. The projective determinant was −2.5110e−12. The sampled first-order second-form coefficient peak was .042985 in the flat transition and 53.457619 in the exterior. The surface reference and its first variation enter as explicit fields in the nonlinear remainder equations. No interval enclosure for these measurements was performed.

The nonlinear calculation fixes the full material second form and plane on the southern edge and the true complete northern end data at each amplitude. It varies the intervening meridional metric, its length, and the angular shape tensor. The unknowns consist of the first six cosine or sine harmonics of H,n,m on 90 subintervals, the radius, radial derivative and the two physical meridians. The Gauss equation retains the complete nonconstant spectrum of the quadratic tensor product through angular frequency 36. Simpson integration enforces both Codazzi equations, the mean Gauss radius equation, and both meridional axes. It applies these equations to the remainder after the explicitly transported first variation. Each amplitude has at most 45 damped Gauss–Newton steps. The fitted radius with its endpoint first and second jets defines the metric used in each independent audit. Boundary interpolation can make its curvature differ from the angular mean determinant between radial nodes.

The independent physical calculation integrates the meridional Gauss–Weingarten system and differentiates the Cartesian positions over all 128 sampled material angles on 650 radial RK4 steps per disk. The columns give the north parameter, maximum nonconstant Gauss residual on the fitted grid, sampled southern relative Gram error, largest single-pose position or frame seam error, sampled whole-data diameter, actual Cartesian curvature times this diameter, and the seven-label separation divided by that diameter.

| b₀ | Fitted Gauss | Southern Gram | Seam | D | C D | Seven labels / D |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 7.727e-14 | 0.00001618 | 0.00001334 | 4.09537 | 10.3307 | 0.0000 |
| 0.0001 | 0.000004045 | 0.00001469 | 0.00001148 | 4.09515 | 10.3371 | 0.00020967 |
| 0.0004 | 0.00006419 | 0.00009184 | 0.00009613 | 4.09668 | 10.3486 | 0.00083836 |
| 0.001 | 0.0003830 | 0.0005776 | 0.0004231 | 4.10259 | 10.5018 | 0.0020929 |
| 0.0025 | 0.001864 | 0.004368 | 0.003363 | 4.11357 | 11.6652 | 0.0052180 |
| 0.005 | 0.006084 | 0.02456 | 0.01915 | 4.13666 | 15.0555 | 0.010377 |
| 0.01 | 0.01061 | 0.04005 | 0.05333 | 4.16809 | 22.9898 | 0.020587 |
| 0.02 | 0.05300 | 0.1282 | 0.1048 | 4.33464 | 37.3155 | 0.039518 |
| 0.04 | 0.1386 | 0.7758 | 0.4950 | 4.99273 | 43.0979 | 0.068119 |
| 0.06 | 0.1870 | 8.483 | 1.653 | 6.00829 | 29160.9 | 0.083921 |
| 0.08 | 0.3536 | 18.02 | 2.399 | 7.04936 | 1.66576e+7 | 0.093911 |
| 0.1 | 0.7601 | 16.21 | 2.514 | 7.08968 | 8.28692e+6 | 0.11459 |

The zero-amplitude continuum is exactly rotational. Its finite Cartesian development measures the baseline integration error. At .1 the southern minimum area factor was .00220167, the northern Gram error was 1.0271e−11, and the two incoming second forms agreed with their prescribed boundary data within 2.1e−15. The position seam of 2.5144 and the whole-southern Gram error of 16.2094 rule out this particular reconstruction. The maximum sampled ratio in this calculation is .11459. This continuation varies the metric with b₀. It gives no fixed-metric refinement, closed embedding, reach bound, or image-change realization.

## Cold replay

Place c3_reference.js, c3_branch.py and c3_world.js together. The two runtime dependencies are r389_receiver_core.js and r389_cap_tangent.js in the public reverse_6b811939 directory. The latter uses the optional angular fundamental, initial-frame and radial-value arguments for this annular run. Python requires NumPy and SciPy. Run the following command with writable output storage.

```sh
SOURCES=/absolute/path/to/reverse_6b811939 OPENBLAS_NUM_THREADS=1 python -u c3_branch.py /tmp/c3-flat-return
```

The command reconstructs every radial reference, all twelve solver states and the independent assessments from the source literals. Reports and meshes produced during a run are derived. The independent cold replay completed all twelve stages locally. No continuum all-domain or convergence certificate is claimed.
