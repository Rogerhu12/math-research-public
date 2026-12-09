# A space waist and two complete cap responses on the fifth controlled sphere

The specific base object throughout is the finite C² sphere with coefficient SHA `6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae`, constructed from the fifth accepted controlled field `81789f38`. Its original complete normal tube and fixed original material estimates are in the [carrier certificate](../notes/2026-12-09-an-explicit-material-interface-for-whole-finite-Fourier-cap-certificates.md). Its two reflected caps meet its genuine, generally noncircular cylindrical waist at heights $v=\pm0.025$.

## Exact boundary load

Use the [closed rectifying strip](R940-the-two-boundary-circles-of-the-free-upper-sleeve-are-linked-by-a-closed-rectifying-developable-of-exact-material-metric.md) on the actual closed curve. Write $s$ for true arclength, $T,N,e$ for its positively oriented Frenet frame, $a=e'\cdot N/\kappa$, $d=e-aT$, $x=s-va$, and $D=1-va'$. The surface $Y=\gamma(s)+v d(s)$ has $Y_x=T$, $Y_v=e$. Its three second jets in those material coordinates are $\kappa N/D$, $a\kappa N/D$, $a^2\kappa N/D$. They are the actual boundary data wherever $D>0$.

Take a vertical displacement $h(\theta)$ with modes $2,4,6$, both sine and cosine. Normalize each perturbed curve to the length of the actual initial curve and invert its arclength. The first perimeter variation vanishes. Differentiating the fixed-material map gives
$$
W=h e_z+v B,\qquad B=-h_sT-\frac{h_{ss}}{\kappa}N .
$$
Indeed $\dot T=h_s e_z$, $\dot N=(h_{ss}/\kappa)e_z$ and $\dot e=B$. The two terms $v\dot aT$ from the implicit longitude and the ruling cancel. At the upper cut, in the saved cap's $y$ chart, the prescribed jets are $h e_z+.025B$, $2m(0)B$, and zero. Reflecting the lower copy and changing the sign of the perturbation gives the exact corresponding lower boundary data. Angular differentiation gives the tangential and mixed traces. The actual waist angular coordinate carries speed $|\gamma_\theta|$ throughout. A rigid velocity restricted to its centerline has vertical component $c+a\gamma_x+b\gamma_y$. The antipodal parity of the horizontal coordinates excludes every nonconstant half-turn-even $h$ in this bank. The nonzero normal component $-v h_{ss}/\kappa$ also excludes a purely material velocity.

## Whole-cap linear experiment

Use the single position field consisting of the clamped lift $(1-y^3)^3[h e_z+(.025+2m(0)y)B]$ and independent world-vector corrections with vanishing boundary jets through order two. A degree-five radial spline times $r^{\min(m,3)}$ supplies each angular mode $m$ and a Cartesian C² pole. Solve the three components of $2\operatorname{sym}dF^T dW$ simultaneously in the frame of the fixed prescribed material; the reflected cap gives the same norm. Select the lowest training singular response within the six actual boundary motions and price on a separately shifted and denser grid, including the pole and a near-pole ring. The adjacent columns report the smallest held RMS over the three stated damping values and its own held operator peak.

| Radial spans | Angular order | Held RMS | Held peak |
|---:|---:|---:|---:|
| 15 | 9 | .14773697 | .72666915 |
| 29 | 15 | .02844320 | .16103062 |
| 41 | 19 | .01249205 | .07528051 |

The nonzero final residual leaves infinitesimal compatibility unresolved. These finite spaces give trial upper values on the sampled objective. The returned full coefficients and all three ridge trials are in run `48431979940`, job `148760711775`, artifact `16347354795`, ZIP SHA `cf5d752d9faa7643ab597fd5f7e3066118d98cd9581f5878e0ddd5d34380ad6c`, source commit `8fd99a2a1375b42f5d207ecea27d380471e33abe`.

## A strict image witness independent of the free cap continuation

On each of the 512 open radial cells the original position and its Gaussian-curvature numerator are real analytic in both variables. An Arb evaluation at one interior rational $y$ and $\theta=0$ per cell proves that numerator nonzero. Every open subset of a cap contains part of an open cell, so neither original cap contains any open flat patch. Moreover the closed original waist curve has everywhere positive curvature, with lower bound $.9483670594$. Every open flat patch in the interior of the original cylinder has a unique ruling direction, parallel to the same vertical axis. Seam points cannot be interior to an open flat region meeting a cap.

In the perturbed space curve, subtracting an affine plane equation at $\theta$ and $\theta+\pi$ would force its two horizontal coefficients zero because the planar waist spans a plane; nonconstant $h$ then violates the remaining equation. Thus the closed perturbed curve is spatial for $t\ne0$. A closed space curve of positive curvature cannot have constant $a$ unless it is planar: $d'=-a'T$ would make $d$ constant, then $0=d\cdot\oint Tds=-aP$ and $e=d$ is fixed. Consequently some open flat patch of its strip has $a'\ne0$ and varying unique ruling $d$ (the derivative $-a'T$ is not parallel to $d$). No Euclidean motion, with either orientation, takes that patch to the old surface. For every complete embedded candidate containing this admissible patch the compact-image distance modulo rigid motions is strictly positive. This result gives no macroscopic material lower bound. For small enough $t$ the C²-continuous whole field inherits embedding and the strict tube-to-initial-diameter margin by C² openness; a numerical endpoint requires its own stated range or a quantitative estimate.

The 512 directed tests left zero unresolved cells. The two determinant factors had absolute lower bounds $8.2934\cdot10^{-7}$ and $.0261243$ at the selected points. The outward sign was positive in 459 tests and negative in 53. The sign counts concern the chosen points only. See `scripts/r940_check_every_analytic_fifth_cap_cell_for_a_nonflat_point_before_spatially_bending_its_only_open_flat_waist.py` at `d66d8601b5a9345a752a130026b050aa99697f54`, run `48432489871`, job `148762538633`, artifact `16348465581`, ZIP SHA `c68f156d284aca5283eb714c3f8b0cb9ad05e03d45ab82920f0aca5b1de14e2c`.
