# R2264. Two positive physical times force a metric correction even with a freely chosen initial surface

For the mirror-exact fourth R2200 positions, holding the two positive clocks $t=.015225383132953851$ and $t=1$ fixed forces a worst relative spectral Gram error greater than **.8222747515 ppb** against any common positive definite reference metric on the fixed material labels. The reference may itself be induced by a redesigned initial sphere. Four well-separated interior shoulder labels independently force errors exceeding .80 ppb. These limits give direct tests for the joint update of the initial and positive physical positions.

Let $a$ and $b$ be the squared lengths of the same material tangent under the two fixed positive shapes, with $a\ge b>0$. If a common reference assigns squared length $h$, a relative bound $\delta<1$ implies $a\le(1+\delta)h$ and $b\ge(1-\delta)h$. Hence
$$
  \delta\ \ge\ (a-b)/(a+b).
$$
This bound applies for any assignment of the other entries of the metric. At each listed material label the tangent $v=(v_x,v_q)$ has the displayed exact integer components. The last column gives downward-rounded lower bounds from directed evaluation of the two genuine Gram forms.

| $x$ | $q$ | $v$ | Lower bound (ppb) |
|---:|---:|---:|---:|
| .01359562408834485 | 1.535412404718621 | $(-262144,32503)$ | .8222747515 |
| .5644552974472422 | .4125138257246791 | $(-233339,262144)$ | .8162561222 |
| .6880612420138097 | .4314390826740152 | $(-262144,194552)$ | .8202213684 |
| 1.3241466922071343 | .9045705064074177 | $(-262144,189923)$ | .8143074316 |
| 1.703891303654064 | .8667199925087455 | $(-262144,170974)$ | .8075506693 |

All five witnesses have their longer tangent at the early time. Separate witnesses in the archived report exchange the two times. In the first row the directed interval for the ratio in ppb is $[.8222747515472432,.8222747515472434]$.

## Physical input and reproduction

Use the four archived fourth-level R2200 Cartesian position controls from run 48925013981, the original R2151 time and radial words, and its exact shoulder seam repair. At the waist retain Fourier orders through 128 and project onto the two meridional reflection parities of each coordinate. Set the vertical waist position correction and the two horizontal transverse derivative corrections to zero. The waist cutoff has zero first and second derivatives at zero. These choices give the exact equatorial reflection conditions through order two for the material surface used here. The remaining fourth-level cubic shoulder field and its Cauchy data at the polar seam use the archived knots and coefficients. [R2200 physical fits](R2200-physical-position-refinements-move-two-strict-all-direction-wave-witnesses-to-the-outer-shoulder.md)

The public program screens all six pairs among the four positive shapes and twenty material labels in five shoulder bands. At those labels it reconstructs the native and corrected first jets in 320-bit Arb. The winning directions are re-evaluated with their exact integer components in those interval Gram forms. The broader search permits four signed rank-one forms with exactly balanced integer minors. The table needs only the two-time, single-direction test proved above. Material coordinates are the binary64 values specified by the decimals in the table. [Immutable program, common_screen.py and compare_metrics.py](https://github.com/Rogerhu12/math-research-public/blob/5fca9854a001671f942d6f270377d349431f824c/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Public run 48954343651, job 150568699623](https://github.com/Rogerhu12/math-research-public/actions/runs/48954343651)

The twenty-label output file shared-positive-clocks.json has SHA-256 ca092782d62dd65c8574ddfebb63511d13e80062e9fcc7a7735caa428c4bfe18.
