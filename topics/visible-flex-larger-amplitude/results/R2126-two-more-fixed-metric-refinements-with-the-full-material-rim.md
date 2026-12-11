# R2126. Two further fixed-metric refinements with the full material rim

**Numerical evidence.** Continue the same [R2122](R2122-separated-spatial-refinement-at-the-unchanged-initial-form.md) displacement spaces at the identical six times of [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md). The metric in all comparisons is the pullback by the original time-zero map. The shoulder and cap material gauges, rim, waist mark and interval remain unchanged.

Use [the program expansion](../scripts/r2126/source.py), run 48838342704 at 23e9c7cc6cbdc8e7fb50f64ff41d59acb4723b60, SECTION 0 through 5 in table order and the R2122 environment. Retain its derivative and directional checks. At levels four and five use $(D,M,K)=(69,69,40),(83,83,49)$ and grids $(157,110,115),(183,139,142)$, respectively. Again start each displacement at zero. Start damping at $5\cdot10^{-13}$. Use four steps of order two followed by $3,4,6,8,10,12,12$. Each solve accepted all eleven updates. Use independent checks on $(337,231,229)$. All metric entries below are in ppm, the first three give the largest relative operator error found at each level. Level three is included for comparison on its previous independent grid.

| Time | Level 3 | Level 4 | Level 5 | Final RMS | Final maximum absolute curvature |
|---|---|---|---|---|---|
| 0.125 | 0.055384 | 0.049620 | 0.042576 | 0.026806 | 2.969273 |
| 0.25 | 0.094617 | 0.079769 | 0.073453 | 0.026661 | 2.923970 |
| 0.40625 | 0.103170 | 0.092064 | 0.088207 | 0.025142 | 2.876460 |
| 0.75 | 0.040880 | 0.031756 | 0.028742 | 0.009416 | 2.915134 |
| 0.975 | 0.019378 | 0.014779 | 0.011987 | 0.005660 | 2.991022 |
| 1 | 0.022462 | 0.019027 | 0.016304 | 0.011147 | 3.011784 |

At time .40625 the peak on the finest grid is on the cap near relative radius .861 and angle .799. Although the pointwise changes to the original positions are below .000021 on all fine checks, the maximum change in the radial derivative exceeds .00071 at this time. At least one of the three second derivative fields in the regular charts changes by more than .44. Thus the small position correction cannot on its own transfer the full tube test to these refined samples. The error falls at all six times but the rates vary, and there is no evidence here of a uniform limiting rate. For example the final-time RMS barely decreases. These checks also give no information by interpolation alone at untested times.

Uncommitted Actions ZIPs with SHA256, by section.

- 16552257376  32895ec5e6149ea84e30df1efc4d429a60e88c40acf225ca44ac00f54910cde2
- 16553741092  8c52804b8abb1b1a4193880b954764cb12ad49062626a2085c036b0fb6b0fdbe
- 16554105292  c022988d04ce9e0bca11379100bcbe45b5def84b5f87de1b9918f57a3ec85e51
- 16552832318  14352804a28e2ea93a6f04655c0a4622bb272323863d91012af7f55769df309a
- 16552961778  fbd7a8f305668b82a3bc5eca34d9f086049936a2eea1dab5e6cacfc4275ac595
- 16553222519  de09404cd07c3a3560b6c61e1aff0e06e268d871a84753041668da84cca6cedf
