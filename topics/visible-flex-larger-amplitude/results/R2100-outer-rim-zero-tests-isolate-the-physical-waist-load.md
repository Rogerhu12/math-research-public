# R2100. A signed waist test independent of the entire polar cap

**Exact reduction.** Let $\zeta$ be the standard affine coordinate from $-1$ to $1$ on $27/16\le x\le16/5$. Taking radial factors $P_j(\zeta)-1$ for $j=1,2,3$ in the 104-dimensional material test space of R2092 gives a 78-dimensional space of fields vanishing pointwise on the whole polar rim. The boundary term in the Codazzi integral uses only the value of the test field. Consequently the signed inequality for each such test involves the incoming waist traction and the fixed annulus, for every choice of the polar boundary shape tensor, height and conormal. The factors $P_j(\zeta)-(-1)^j$ instead remove the entire waist contribution.

**Numerical evidence.** With the R2016 input at the waist and ceiling 3.014, the first space gives two independently tested ratios above 1.0996. This is a different constraint from the two-boundary ratios in R2092. Changing the polar data cannot alter this particular inequality. The following are attained ratios in selected directions, evaluated at 65 independent Gauss radii and 512 angular points.

| Vanishing rim | Clock | Ratio after 27 × 144 training | Ratio after 49 × 288 training | Fine field's independent centered load | Fine field's independent signed capacity |
| --- | ---: | ---: | ---: | ---: | ---: |
| Polar | 30 | 1.099636 | 1.099918 | 2.508062 | 2.280226 |
| Polar | 32 | 1.099626 | 1.099658 | 2.658193 | 2.417290 |
| Waist | 30 | .716231 | .717926 | 1.481746 | 2.063927 |
| Waist | 32 | .696631 | .698688 | 1.166333 | 1.669319 |

Each 78-coordinate vector specifies its field by the displayed radial factors. For the numerical optimization the restriction is applied before whitening its quadratic Gram matrix. The two fine polar-zero solves terminated by relative function tolerance after 82 and 134 iterations. The fine waist-zero solves stopped at the 160-iteration cap. In the full basis floating-point evaluations of the vanishing values were within $3.5\cdot10^{-16}$ in all eight solves. The exact constrained representation fixes those values identically even after the 78 independent coefficients are rounded to binary64.

The upper bound for the continuum signed support and lower bound for the continuum waist load are needed to convert the numerical polar-zero tests into a proof concerning a specified waist trace. Identifying a given finite Fourier trace with a solution of the original continuous waist problem requires its own error control. The two attained waist-zero ratios below one provide no upper bound for the optimum on their test space.

Reproduce using [run 48896451250](https://github.com/Rogerhu12/math-research-public/actions/runs/48896451250) and [workflow efa8f3dd82c0edc7edf35437269c46379f67293b](https://github.com/Rogerhu12/math-research-public/blob/efa8f3dd82c0edc7edf35437269c46379f67293b/.github/workflows/larger-6b811939-osc-frozen-metric.yml). Artifact 16581375347 records the hexadecimal free coefficients of each test and its held-out audit. Its SHA-256 is `76dee3f0d7d131b97c4b9cc3629974fbc85351b3cfb47e509b17fdf0f7d5d957`.
