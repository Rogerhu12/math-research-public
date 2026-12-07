# Matching the full second jets of two nonminimal physical rims

Let the meridional metric be \(ds^2+P(s)^2du^2\), with \(P>0\) and positive conformal length \(T\). Put \(dv=ds/P\). Each Cartesian component of a proposed shoulder solves \(Y_{vv}+Y_{uu}=P^2 f\). The physical boundary data specify the position and all five first and second derivatives in the same registered coordinates at both rims. The force required there equals
\[
 f=Y_{ss}+(P'/P)Y_s+Y_{uu}/P^2 .
\]
A nonminimal rim generally has nonzero force even when it already realizes the selected metric.

The implementation interpolates both endpoint forces. In each retained angular Fourier mode it adds two functions vanishing at both ends. Their coefficients enforce the two derivative moments of the Dirichlet Green solution. For \(n>0\) the test functions are the harmonic weights \(\sinh(nv)/\sinh(nT)\) and \(\sinh(n(T-v))/\sinh(nT)\). Evaluate these ratios using decaying exponentials and \(-\mathrm{expm1}(-2nT)\). The zero mode uses linear endpoint weights. The boundary acceleration follows from the displayed force identity. Tangential derivatives require compatible input data, including that the mixed derivative is the angular derivative of the radial trace. A finite angular truncation reproduces the corresponding finite projection.

The manufactured audit uses a periodic field with nonzero boundary Laplacian, two independent boundary layers at angular frequency 128, and conformal length 8. It uses 512 native angles and 176 radial stations. In the order \(Y,Y_s,Y_u,Y_{ss},Y_{su},Y_{uu}\), the largest errors against the independent analytic field were \(7.11\,10^{-15},8.90\,10^{-15},3.11\,10^{-14},2.15\,10^{-12},7.49\,10^{-13},3.31\,10^{-12}\). The maximum endpoint modal error was \(2.67\,10^{-13}\). The largest force-moment matrix condition number was 7. The common acceptance threshold was \(3\,10^{-9}\). The scientific section took 0.237117255 seconds. This checks a numerical transfer operation. The metric and reach of any physical shoulder must still be tested on its complete image.

Source `scripts/r940_clamp_arbitrary_nonminimal_periodic_physical_receiver_two_jets_by_two_stable_harmonic_green_moments_per_mode.py`, blob `2dbc8138e926a7394b175358ec595f3c9359e71e`. Audit source blob `09e47b36070660fc2c7895825f51e9e82eefec8c`, configuration blob `933e87aee13a29d9a0ca76134e7648d92a54e1f0`, trigger `71287a699cf512976a597b3f8fed2ef156a42877`. Run `47745837755`, job `146387309052`, archive `16028315806` (76,478 bytes, SHA-256 `93fd04174abb260242faa62991bea8af14ce79d36a92eebe1b79fa204a2c51fd`).
