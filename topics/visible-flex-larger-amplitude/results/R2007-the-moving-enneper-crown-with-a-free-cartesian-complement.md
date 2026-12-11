# R2007. Two complete complementary-disk fits for the moving Enneper crown

**Status.** Both frozen computations finished. Both failed the full common-metric, curvature and ball tests.

The core is the radius-$6/5$ Enneper disk of R1995. In each word the phase is $\alpha=\pi t/4$. The producer also rotates the full core about the vertical axis by $\alpha$, an ambient congruence taken into account in the boundary data. At unit meridian distance $s$ from the disk, set $K=-4/(1+r(s)^2)^4+.14\,\mathrm{smooth}(s/(.74T))\chi(q)$ with the asymmetric smooth compact angular control in the source. Integrate $H_{ss}=-KH$, the two Gauss–Codazzi evolution equations and the moving spatial frame in a buffered angular sector, with the exact analytical disk continuing outside it. The two prescribed widths were $.006$ and $.014$. R2003 proves the positive-curvature-window statement for sufficiently short widths. These particular widths are numerical developments.

From this outer edge a quintic Hermite annulus takes position, transverse derivative and second derivative to a radius-$.27$ planar disk at height $-1.73$. The angularly dependent Cartesian correction has zero two-jet at both ends. The fit uses six radial controls, a constant and eight angular harmonics (sine/cosine pairs of frequencies one through four), three coordinates and four temporal functions. Its objective uses the pointwise temporal-mean metric, both sampled normal-ball orientations at radius $.468$, principal curvatures and initial radius. A free material-dependent initial metric is shared by every training time. Five training times and the $15$-row mesh are compared with nine times, $31$ rows and new angular samples. Two additional position-difference widths $2\cdot10^{-4}$ and $5\cdot10^{-5}$ check the Gram rows directly from differentiated positions at independent material points. These fits do not bound a continuum between samples.

| word | larger-mesh Gram maxima after the first stage | after the second stage | last peak curvature | last initial radius | last ball penetration |
|---|---|---|---:|---:|---:|
| short | 3.2354, 1.5275, 2.2277 | 3.1680, 1.5394, 2.1692 | 13651.5 | 2.60832 | .46326 |
| wide | 3.0743, 1.3052, 1.6203 | 2.7347, 1.3000, 1.6939 | 4298.97 | 3.63741 | .46426 |

At the smaller position-difference width, the final independent Gram triples were $(1.48480,.89991,1.19377)$ and $(.96188,1.19956,1.95056)$ respectively. The discrepancies persist at both difference widths. The hard disk's rigorous opposite-ball inequalities in R1999 still hold. The signed-ball test on the combined sampled point set fails. The peak diagnostic does not separate core-center from complement-center pairs. A viable next initialization would have to address the geometry of the complementary region as well as its material registration.

## Reproduction

Run 48793605950 contains both original jobs. Extract the ENNEPER_COMPLEMENT heredoc as complement.py from the parsed shell step in .github/workflows/larger-6b811939-one-enneper-crown-and-free-whole-complement.yml at this run. Source size 11798 bytes, SHA-256 1fffc743a44fda975688210bc09690ac6c63ae8cc33f006a416498c668914e55. The workflow pins Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and JAX CPU 0.4.38. Set CROWN_WORD to the stated word. The fixed L-BFGS-B stage limits are 38 and 52. The retained arrays contain the final coefficients and the fine front checks. Each JSON contains the initial diagnostics and both training and independent returns.

| word | job | output | bytes | SHA-256 |
|---|---:|---|---:|---|
| short | 150012822806 | enneper-complement.json | 10469 | 930ac8b12e0ab00cc0973ada646b1ae9003b6dffd3f5ad39a6b3c01fabc12c9f |
| short | 150012822806 | enneper-complement.npz | 5645 | ab909d65a3ca8cf9302bb31bddfb74c3db73dcbacf23ec19f954bdc360063b44 |
| wide | 150012822151 | enneper-complement.json | 10507 | d56d65cec541a2ddb8fba5799f2f889e50a2d26b265ebfdaab64fd7580deb5fb |
| wide | 150012822151 | enneper-complement.npz | 5694 | 634e064725396d8ed6b7c0d7cdea09ce2d49b1020665d772107eea691e383b1a |
