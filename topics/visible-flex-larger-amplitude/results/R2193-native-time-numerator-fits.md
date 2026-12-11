# R2193. Native time numerator fits at fixed spatial order 25

The three time fits on each of three time partitions all exceed 1 ppm at each of the five tested damping fractions. The smallest measured peak is **8.0849697316 ppm**, at time 0.032961328125, using degree five, the three original time slabs and one eighth of the fitted correction. The unchanged R2118 base peaks at 0.80268936598 ppm on this common grid.

## Construction

Use the finest R2161 atlas (shape tuple (66, 44, 31)). At every one of its 257 recorded material phases, evaluate the two Taylor jets from each adjacent time center and blend them with the saved nonnegative R2161 weights including its zero option. Transfer each component to the native radial knots and angular modes up to 25 by the R2189 projection. The same projection is used for every candidate below.

Split each of the three physical R2118 time slabs into one, two or four equal parts. Write $v=(t-a)/(b-a)$ on one such part. Its positive degree-25 denominator $W(t)$ is inherited from the original containing slab. For each degree $d$ in $\{5,9,13\}$ the trial numerator for the material correction is

$$
N(v)=(1-v)W(a)Z_a+vW(b)Z_b+
v(1-v)\sum_{j=0}^{d-2}C_j T_j(2v-1).
$$

The endpoint fields $Z_a,Z_b$ are the source fields at the recorded partition boundaries. Fit $N(v)$ to $W(t)Z(t)$ at the interior recorded phases by least squares with diagonal penalty $10^{-6}(1+j)^2$ on $C_j$. Divide by $W(t)$ during evaluation. All fits share the same start and finish. Evaluate the full quadratic metric of the damped map on the R2189 independent spatial grid at all $k/256$ and $(k+0.4381)/256$ in the time interval. The complete output contains one measurement for each of five damping fractions at each of 513 phases.

| Time slabs | Degree | 1/8 | 1/4 | 1/2 | 3/4 | 1 |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 5 | 8.084970 | 15.799866 | 31.229568 | 46.659152 | 62.088616 |
| 3 | 9 | 9.759915 | 19.220359 | 38.141113 | 57.061689 | 75.982085 |
| 3 | 13 | 9.787249 | 19.275026 | 38.250447 | 57.225687 | 76.200748 |
| 6 | 5 | 9.694998 | 19.118137 | 37.964281 | 56.810247 | 75.656035 |
| 6 | 9 | 9.768057 | 19.236644 | 38.173683 | 57.110542 | 76.047223 |
| 6 | 13 | 9.733330 | 19.167190 | 38.034776 | 56.902184 | 75.769413 |
| 12 | 5 | 9.768071 | 19.236671 | 38.173737 | 57.110624 | 76.047331 |
| 12 | 9 | 9.764637 | 19.229804 | 38.160003 | 57.090022 | 76.019863 |
| 12 | 13 | 10.892830 | 22.025254 | 44.292671 | 66.560336 | 88.828248 |

Values are sampled peak metric strains in ppm relative to the same material $g_0$. With full damping the common terminal field itself attains 25.1012437875 ppm on this grid, independent of the chosen time degree and partition. This identifies a spatial error that any time fit preserving these terminal data necessarily retains at full damping. The continuous R2161 angular spline field, angular representations obtained by solving the metric problem directly in the native basis, and strictly smaller damping fractions require separate assessment.

## Reproduction

Run [workflow 48862460837](https://github.com/Rogerhu12/math-research-public/actions/runs/48862460837), job 150256766498, archive `spatial-meridians-177` (ID 16563141840, ZIP SHA-256 `45bc80b4397fe00fb1684f7ff7d3a5cf141da0b562e8f1697128ea9d27af6888`). This contains the fitted coefficients, phases, metrics and worst cases for all partitions. The immutable [source descriptor](../notes/r2193-177.json) identifies the fit script. The [R2189 descriptor](../notes/r2189-176.json) identifies the imported projection and metric evaluator.
