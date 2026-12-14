# Fixed-metric refinement and continuation toward a large closed sphere

This continues [the full conformal and Gauss–Codazzi computation record](./R940-conformal-material-gauges-and-curvature-controlled-continuous-spheres.md). The prescribed target is still the complete topic README: one connected closed $C^2$ family, a single fixed metric, all-time one ppm and fixed-input convergence, reach at least one tenth of the initial diameter, material displacement at least three tenths, and positive registered image change. No computation in this note currently meets all of these.

## The frozen ninth input

The rotational metric is $g=e^{2h(x)}dx^2+r(x)^2d\theta^2$ on the complete ninth reference sphere, with the same reflected polar construction and the four smooth metric profiles specified in the previous note. The exact floating input is

- profile coefficients $(-0.024804483503863144,\ 0.000003159077252478794,\ 0.018593234954351723)$;
- polar quadratic coefficient $h_2=-0.00001563263259224231$;
- the fixed nonzero amplitude window $[0.015,0.05]$.

The root of the meridian shooting, the profile definitions, and this window are unchanged across the following refinement sequence. Amplitude is a solved variable in that window, not a change of the target input.

| Physical angular frequency | Run | Actual recovered closed-position metric error, ppm |
|---:|---:|---:|
| 28 | 49227382336 | 0.696373866 |
| 36, exact axisymmetric background | 49230464017 | 0.0653837311 |
| 44, added radial knots | 49232265548 | 0.00753365018 |

The last actual amplitude is 0.029984739798969682 and its four-label displacement is 0.05994492607705416. The exact same-input frequency-48 computation is run 49240221264, from source revision f6ecd937f0ed5f97781f8c5927434c3fd0850afb. It adds 27 knots at the independently identified low-mode radial residual peaks. It also preserves the restored amplitude as the numerical initial guess and changes the sparse linear solver, without changing $g$ or the amplitude window.

The recorded metric errors come from integrating actual positions and material variations, including the explicit $C^2$ waist correction. They are not identified with the formal Gauss–Codazzi residual. The sampled curvature diagnostic does not replace a global reach proof. A phase change of one fixed nonrotational image alone would have zero registered image change.

## Input search toward larger amplitude

The earlier three-profile continuation reaches amplitude .04 with a finite physical error of 51.23285249 ppm at frequency 28. Its coefficient state is retained by SHA-256 in the preceding record. Two continuations start from that state: one uses all three shape entries through frequency 56, and one represents $n=(K+m^2)/a$ exactly while extending $a,m$ through frequency 72. Both retain actual position recovery and the principal-curvature constraints. They may alter the three original smooth metric coefficients and the polar compatibility coefficient while selecting a larger static input.

A separate one-control branch fixes the other two profile coefficients and $h_2$ at zero. At amplitude .03, exact Gauss through frequency 52 gives 4.06147104 ppm in actual positions; its first unresolved Codazzi angular tail is at frequency 54. Run 49235754526 extends that branch through frequency 72.

These searches have different quantifiers from the frozen sequence above. On finding a useful larger input, freeze its metric and amplitude conditions and continue a separate refinement. A macroscopic static input still needs an actual image-changing closed movie and the all-time geometry estimates.

The whole-time branch currently has a rigorous 92.05 ppm upper bound with its material displacement and reach already proved; see [the 1565-term actual motion](../results/R940-the-1565-term-physical-motion-with-the-same-true-middle-and-a-perturbative-curvature-test.md). The [moving position and differential centers](../results/R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) allow substantially larger corrections while keeping a precise global tube criterion. Those results concern a different input from the ninth reference and are not transferred numerically between the two.
