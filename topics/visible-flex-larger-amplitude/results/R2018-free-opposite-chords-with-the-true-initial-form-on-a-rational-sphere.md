# R2018. Releasing the two marked chords with an exact initial-form normalization

**Numerical evidence on the complete connected material domain.** The first design in this space has a largest sampled normalized entry of 96.18 ppm with a marked change of half-chord .66500. The other two sampled entries also exceed 90 ppm. The area and total mean curvature diagnostics change much less than the signed volume. This last comparison uses direct quadrature of the actual positions, without inferring any integral identity from the small Gram differences.

## Free endpoints

Use the complete rational field of [R1998](R1998-a-common-positive-rational-denominator-on-the-complete-movie.md) with $n=8,k=6$. For the opposite waist labels at $0,\pi$ let $d_i$ denote the half difference of their positions at the two ends and $m_i=|d_i|$. Replace the two endpoint residuals by just
$$
                 .52(m_0-m_1-.665).
$$
The derivative on their positions is obtained by contracting the half differences of the variations with $d_i/m_i$ and taking the same signed combination. The nonzero half-chord difference is a lower bound on material motion by subtracting the two errors for any isometry. The ratio must use the initial **whole** diameter.

Write $G_t=(E_t,F_t,H_t)$ in the material frame, with $F_t$ the undoubled mixed entry. The actual initial form changes during design. Set
$$
 s=(E_0,\sqrt{E_0 H_0},H_0),\quad r=(G_t-G_0)/s,\quad
 l=(\delta E_0/E_0,\tfrac12(\delta E_0/E_0+\delta H_0/H_0),\delta H_0/H_0).
$$
All vector operations in the next formula are entrywise:
$$
 \delta\big(r\sqrt{1+(r/\eta)^2}\big)
 =
 (2w-1/w)\big((\delta G_t-\delta G_0)/s-r l\big),
 \qquad w=\sqrt{1+(r/\eta)^2}.
$$
It is essential to retain the $rl$ part in the initial block. This same formula holds if one first takes differences and diagonal scales relative to the fixed analytic seed and then divides each by the corresponding initial scale in that normalization. The seed mixed entry cancels.

Release the previous proximity guards on individual Gram entries. Instead guard both diagonal ratios and the area ratio from below at .51 of the analytic seed. The other soft guards start at absolute curvature 2.973, weighted support .02 at offset .333 with weight matrix $\operatorname{diag}(1,1,.12)$, and initial radius 1.654. These guard values are design inputs. They are not guaranteed inequalities.

## Real computation

Native run 48781000402, commit c8003f33cc679fe92064d375751ac3c1d2f37b6d, SECTION 0, WORD 0, PART waist. Expand [the source](../scripts/r2018/source.py) and use the R1998 dependencies. Lift the degree-eight section 0 of R1998 from six to ten disk terms by copying the inner coefficients, including shoulder and rim constraints, then recovering the coordinates of the larger kernel. At time nodes interpolate the old numerator and divide by the old denominator. The complete configuration is $(D,M,K)=(17,14,10)$, $(37,28,45)$ shoulder, disk and half-circle counts, nine position and seventeen residual times, $\eta=.000055$. The state has 9303 coordinates. The two scaled centered differences at step $10^{-8}$ gave errors below $1.85\cdot10^{-8}$. All 88 updates were accepted.

Use 119 shoulder, 62 disk and 288 full-circle nodes for independent checks. The three measured time-grid peaks and their scalar R1998 time extension estimates on these **spatial samples** are

| Entry | Peak in ppm | Time estimate in ppm | Disk time estimate in ppm |
|---|---|---|---|
| Radial | 90.58 | 93.93 | 30.17 |
| Mixed | 91.62 | 95.14 | 20.55 |
| Angular | 96.18 | 98.16 | 24.74 |

The largest entry occurs at $t=.117416$, shoulder $x=.290716$, $q=2.988876$. For this particular pair of angular entries, even a common reference chosen after the solve leaves at least 48 ppm by the R1966 two-value inequality. The mixed row and the full operator still need to be tested independently on a successful design.

For the independent geometry quadrature use the 65 equally spaced times. Integrate the actual area density against $1$, the signed mean of the two principal curvatures in the outward-positive convention, and $P\cdot N/3$. Use Clenshaw–Curtis weights in both radii with the extra physical radius in the rotating polar frame. Multiply the angular means by $4\pi$ for a complete circle and central inversion.

| Time | Half-chord | Sampled diameter | Area | Total mean curvature | Signed volume | Peak absolute curvature |
|---|---|---|---|---|---|---|
| 0 | 1.36711697 | 3.304919 | 29.76779688 | 20.59418232 | 12.41556567 | 2.98452 |
| .5 | 1.01574866 | 3.509166 | 29.76778129 | 20.59417776 | 13.05070340 | 2.78585 |
| 1 | .70211755 | 3.605499 | 29.76781966 | 20.59416971 | 12.13278890 | 2.97913 |

These are rounded numerical measurements. The curvature and support checks are sampled, the reference changes in this design, and the volume and diameter diagnostics have no rigorous error bound here. A difference of true diameters would give an image-distance lower bound of half that difference. The actual finite field is an input to a separate piecewise polynomial construction and to a half-turn projection solve. The other larger spatial sections of the workflow are independent designs.

Uncommitted archive with ZIP SHA256

- 16522367202  d8797fe1576b7f2ce6295b57dc593e584dcfb170ce6a85eb4f746adcd15232b3
