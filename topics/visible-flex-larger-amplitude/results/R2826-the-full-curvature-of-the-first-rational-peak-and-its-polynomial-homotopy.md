# R2826. The full curvature of the first rational peak and its polynomial homotopy

On all of interval 8, $[1/3,5/12]$ with stored endpoints, **every continuous pointwise-in-time convex interpolation between $Y_{16}$ and $Y_R$** has reach $>.3307>.1D_0$. Here the scalar interpolation fraction is common to the sphere. R2742 and R2790 reduce this to bounding the two curvature signs with $k=3.02378$. The following argument controls the full spatial two-jet even near sharp variation of the rational denominator.

Use the R2778 test with global Chebyshev conversion on $Y_{16}$, time degree 40 including its background approximation. The interior correction has exact degree 16. The weighted retained and discarded spectral sums are below $6.841$ and $4\cdot10^{-51}$. Let $L_j$ be the degree-16 Lobatto cardinals, $w_j$ the R2682 weights and $D=\sum w_j L_j$. On each of twelve Lobatto subintervals in $u$ take Bernstein coefficients of degree 32 for
$$
 \left(D, ((w_j-D)L_j)_{1\le j\le15}\right).
$$
All 396 first entries exceed $.0009$. Divide the remaining entries of each row by its first. Their row one-norms are below 24.858. Apply each row to the fifteen interior correction jets. By positivity of the denominator coefficients the true difference jet lies in this convex hull. Bound the Frobenius norms of its tangent and Hessian by $a,b$ using coefficient absolute sums on the radial cell and doubling the mixed Hessian square. The computation uses 640-bit weights, checked conversion as in R2778, and inflates the result by $1+10^{-8}$ and adds $10^{-9}$. For each jet component the input coefficient one-norm per control is below 100. The row product has at most 15 terms, hence the absolute error summed over modes and powers is below $100(25) 2^{-47}+10^{-25}$. The norm and short nonnegative sums fit within the inflation.

For polynomial jet bounds $U,H$ and singular lower bound $s$ of R2778, subtract the additional amount
$$
 k(2U+a+10^{-8})a+b+(H+10^{-7})a/(s-a-10^{-7})
$$
from its margin on **that cell**. The Gram term follows by expansion. For the last term differentiate the unit normal along the straight jet segment. Its speed is at most the tangent change divided by the least singular value, which loses at most $a$. Equivalently apply the perturbation directly to the retained jet and use the R2778 $6\cdot10^{-6}$ arithmetic and tail allowance on the perturbed field, whose least singular value remains above .20.

Chart|Cells|Lower $s$|Upper $a$|Upper $b$|Upper extra cost|Lower remaining margin
---|---:|---:|---:|---:|---:|---:
Shoulder|965|.20840|.00002464|.000872|.001658|.00002857
Disk|634|.81763|.000000296|.00000687|.00003476|.37132

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d3fbb9365d353ed59d495f479c206b20767adc1c/.github/workflows/larger-6b811939-both-curvature-signs-on-the-true-rational-b-time-intervals-by-bernstein-comparison.yml) · [Public run 48977500255](https://github.com/Rogerhu12/math-research-public/actions/runs/48977500255) parts 0 and 1. The two coupled-report.json SHA-256 values in table order are

```
c3c90000a42a468473ae7ccb5a459f9bf214456b4db8285f535495a705b85290
17b03f2a13c7341773d9acb89e68733274d9883d0c3ea72f7dddb2e59ef410ff
```
