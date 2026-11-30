# R940C derivative checks and first curvature screening

Administrative run 46450721810, job 141960185059, read the original JSON of scientific run 46449482980. All four direction checks at $h=0.0002$ passed. The position, scalar and three-Gram relative errors by direction were

| Direction | Position | Scalar | Three-Gram |
| --- | ---: | ---: | ---: |
| 0 | 6.316185638746696e-12 | 4.138095022941078e-10 | 2.3710655075621923e-11 |
| 1 | 6.262100647053126e-12 | 8.234156518616764e-10 | 2.4547634541391417e-11 |
| 2 | 5.76370982191543e-12 | 5.40147261120997e-10 | 2.3813556571675382e-11 |
| 3 | 6.095823065072059e-12 | 9.458950723378878e-10 | 2.2012805532371782e-11 |

All 72 physical previews exceeded the curvature screen on its expanded neighborhood labels using the parent radius. The lowest preview Gram error, 0.14004541990259578, came from joint field 2 at gain 1 with a curvature ratio of 5.0767461186141425. The smallest curvature ratio among all previews was 1.1178092536805522. It came from angular field 0 at gain $-0.09$. Among the positive gain 0.035 previews the smallest ratio was 1.1191620812419605. No preview entered a whole-geometry trial.

The earlier 103-angle whole-geometry observation gave 0.9654671995834304 on its tested labels. The preview included shifted material labels and did not save a zero-step curvature on them. A comparison between those two sampling sets therefore cannot establish whether the peak was present on the unchanged C5 body. The next physical comparison measures the zero step and its principal directions on the same shifted labels, refines their neighborhoods, and keeps them in the candidate tests.
