# R3538. An interior crossing on the closer common sphere

At the binary64 time $e=.622$ use R2718's fourth pose $Z$ with the exact increment below. On the R3526 initial surface this gives an additional positive time with whole-sphere Gram error below $1/100.1$ ppb. Retain the accurate maps at $.972,1$ and the eleven full motions with ten strict decreases. All three positive times have relative open neighborhoods passing $.01$ ppb.

Use only part 1 of [49174534479](https://github.com/Rogerhu12/math-research-public/actions/runs/49174534479), artifact 16701930606. The other parts did not select the right input archives and are unused. Read Z in coupled-state.npz as a **single increment**, without rescaling, in R3526's $(603,390,68)$ field with bias $.76$. Add it to the original pose using the common lower layers and the rows of 16604669077 and 16610290937 at $e$. The initial increment is still row zero of 16698317823.

Apply R3506's signed integer convolution and curvature tests with the same charges. [49175570819](https://github.com/Rogerhu12/math-research-public/actions/runs/49175570819) tests both signs at multiplier $100100000000$. [49175571425](https://github.com/Rogerhu12/math-research-public/actions/runs/49175571425) tests both curvature signs at $3.02378$. Lower bounds after deductions are

Chart | Gram cells | Margin | Curvature cells | Stretch | Margin
---|---:|---:|---:|---:|---:
Shoulder | 1836 | .00000337 | 1836 | .21820 | .0001367
Disk | 1190 | .07601 | 1208 | .81810 | .43258

By the same regular jet sums as R3506 the increment in millionths costs less than $.00257$ in position, $(.031,.085)$ in the two shoulder columns and $(.307,.088)$ on the disk. These fit the R2694 support proof with totals $.000381,.00771,.00831$ as in R3506. Thus the new pose is embedded with reach at least $1/3.0238$. Combining columns in quadrature and dividing by $.22477,.79$ respectively gives less than one millionth on $g_B$-unit directions.

The original $Z$ occurs at $e$ throughout by R3134, R3306 and R3398, has the R3134 curvature signs, and has reach at least $1/3.0238$ by R2694. Apply the R3430 outward and return join, fixing $e$ at the turn and using a common clock on a small interval avoiding all other prescribed times. The full ranges of all old motions survive. On the new reference $Z$ costs at most $(.01+1/39.2)/(1-10^{-9}/39.2)$ by R2718. With R3430's chord and projection allowance the entire join costs below
$$
 (.01+1/39.2+.0088/4)/(1-10^{-9}/39.2)<.038
$$
in ppb. Thus the true peaks, reach requirement, endpoints and displacements of R3526 are retained. Continuity gives the neighborhoods. The estimate $.038$ alone does not certify the entire join at $.01$.

SHA-256 of the incremental state, both metric reports and both geometry reports including the shift

    318f7bd46dd32223f317bdd8303bbd84a7e8e535e4791d5484a02ed536cd062c
    089be138c82ffa9e9534cc67161c1d846032d4951893ddaf7d1b8481902a179a
    4c48ecf65ebf60caa3ced63e29014bccd54bdc26d31c5819dcfb4f20449061d6
    679f655a918f1d2411fa5f72a8e0a89359e4518b26dcaab7f88ada4ef502cf7a
    c4ed48e7b94500ef41c8dda49b91bb38d7a26b3701926b68c7953ff328bcdd29
