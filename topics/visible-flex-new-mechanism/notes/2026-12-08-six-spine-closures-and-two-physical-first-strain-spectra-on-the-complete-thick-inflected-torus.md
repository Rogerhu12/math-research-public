# Closed moving spines and actual first strains on the complete inflected torus

The [certified initial torus](../results/R940-a-complete-analytic-torus-containing-the-inflected-asymptotic-circle-has-reach-at-least-1-73-and-diameter-at-most-17-15573.md) has reach at least 1.73 and diameter at most 17.15573. Its [small continuous moving-spine family](../results/R940-six-controlled-periods-produce-a-continuous-family-of-complete-thick-inflected-tori-with-moving-spines-and-common-metric-data-to-transverse-order-two.md) preserves the full material meridian speed and all three Gram components through order two along the spine. The large numerical continuation and the complete initial-metric calculations answer separate questions on that same physical input.

## Six large closed moving-spine trials

Each of the six actual routes took eight continuation steps to amplitude 2.6. A second grid with 640 longitudinal stations repriced and corrected the full position and rotation return before measuring the surface. The table gives the nonlinear corrector return, the registered rigid-quotient RMS on the actual point cloud, the relative Gram extremes, the largest measured absolute principal curvature and the minimum of the ordinary and opposed signed ball margins. The RMS is a lower bound on the maximum material displacement after rigid alignment, so an insufficient RMS alone would leave the macroscopic question open. The actual focal failures and ball intrusions reject all six large endpoints.

|Route|Sign|Steps|Fine corrector return|Rigid RMS|Gram minimum|Gram maximum|Peak curvature|Minimum ball margin|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|-1|8|1.173e-12|3.853136|1.339e-5|34.4392|76428.0|-3.4248|
|0|1|8|2.026e-11|4.337101|8.414e-6|36.7124|509285.0|-3.4251|
|1|-1|8|8.370e-13|4.877508|1.241e-6|20.0513|176741.7|-3.4243|
|1|1|8|3.789e-11|4.470168|2.761e-6|20.6324|24412.7|-3.4248|
|2|-1|8|1.443e-15|4.608644|3.166e-6|85.9091|17141.7|-3.4251|
|2|1|8|7.399e-11|4.922851|6.316e-6|25.1536|644436.7|-3.4233|

Native 47952374542, job 147093490028, artifact 16119910571 (46,703,613 bytes, SHA-256 b072125c28dc71d3beed0692484bfb953ad8e0e3a514646ef743243b2e872c32). An earlier 47952151622 stopped on a one-dimensional index before producing a physical result. The indexing repair was 201b868c. These large terminal trials do not invalidate the strict small-parameter existence and reach result.

## Curvature residual and material work

The [full two-period Gauss–Codazzi equations](../results/R940-the-first-bending-equations-on-the-whole-circular-tube-split-into-invariant-angular-half-spaces-with-both-spatial-periods.md) were first solved with unit curvature-coefficient norm. Six true axial return rows and the closed circular meridian conditions were imposed. The three leading singular residuals were 1.745964, 1.187948 and 0.778664. Independent physical re-differentiation gave full GC RMS 1.234591, 0.840007 and 0.550599, but the actual Gram peak per unit rigid-removed RMS motion was 0.879097, 0.945484 and 1.584372. Native 47953417025, job 147097137378, artifact 16119728357 (6,786,834 bytes, SHA-256 0fabc977ddc392f2504dbc3ff9501bc32c0b08bc1d295d709d7d7b467acc763e).

A different computation minimized the area-weighted physical metric variation divided by area-weighted spatial motion after least-squares removal of all six rigid motions. The normalization used the actual reconstructed world field and the initial metric at every material point. The complete retained physical ranks equalled the indicated dimensions. Independent 384-by-96 evaluation gave the following results. The last column prices an actual straight world trial of amplitude 0.1. Each trial is a closed parametrized surface on the original material torus.

|Real dimension|Linear RMS|Linear peak|Quadratic Gram peak|Uncorrected second RMS|Restricted corrected second RMS|Actual curvature at 0.1|
|---:|---:|---:|---:|---:|---:|---:|
|126|0.0841318|0.2863957|2.7485|1.224644|1.189974|0.790851|
|334|0.0337554|0.1431162|9.4060|2.394368|2.341111|1.088626|
|694|0.0178469|0.1170939|19.7069|3.816193|3.745475|1.625859|

The best linear RMS decreases while the quadratic metric load and true focal violation grow. The second correction in this computation was restricted to recovered homogeneous first-meridian fields. The [complete scalar first and second equations](../results/R940-two-periodic-scalar-fields-describe-every-first-bending-of-the-complete-inflected-tube-and-fix-the-quadratic-meridian-forcing.md) identify the mandatory inhomogeneous normal acceleration to include in the full second-order problem. No rigidity or exact non-rigidity conclusion follows from these finite-dimensional spectra.

Native 47954240751, job 147100000704, artifact 16118519451 (7,619,386 bytes, SHA-256 45bdb91991b508321ff54f3d2cf70c19b4bdb549c288e6bd9776ee04eed52bff). The archive stores all reported leading fields, accelerations, gauge corrections and Fourier coefficients. Source db92100d9c3684f9205cdab470802edb95f1a02e.