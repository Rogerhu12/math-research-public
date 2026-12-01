# Four subintervals per angular cubic in the R395 signed Gram bound

For each fixed radius and fixed unit Rayleigh vector, write $a_i$ for its value at angular node $i$ and $D_i=a_{i-1}-2a_i+a_{i+1}$. On the rescaled interval $0\le t\le1$, the four-node Lagrange interpolant is

$$
 L(t)=(1-t)a_i+t a_{i+1}-{t(1-t)\over6}
           [(2-t)D_i+(1+t)D_{i+1}].
$$

Consequently $L''(t)=(1-t)D_i+tD_{i+1}$. Evaluate the matrix version of $L$ at $t=0,1/4,1/2,3/4,1$ with outward rounding. On each of the four subintervals the upper bound is its larger endpoint maximum eigenvalue plus $\max(0,\lambda_{\max}(-D_i),\lambda_{\max}(-D_{i+1}))/128$. This follows by subtracting the endpoint chord and integrating the lower bound on the second derivative for a fixed Rayleigh vector. The global fourth-order interpolation remainder is the existing directed bound for the difference between the true finite Fourier polynomial and $L$. The result also takes the minimum with the previous complete bound. At a reflected angular index the off-diagonal entry changes sign before the matrix second difference is formed.

Let $k_x,k_y,k_z$ be the actual angular orders in a native radial span, $m$ the largest order of a physical correction and $b$ the order of the material change. Where the quadratic height graph is active, the three physical columns have angular order at most $p=\max(k_x,k_y,k_z,2k_x,2k_y,m)$. Where its window vanishes identically on the entire radial interval, $p=\max(k_x,k_y,k_z,m)$. One radial derivative leaves all these orders unchanged. The two signed comparison matrices have degree at most $\max(2p,3b)$. The term with three material factors arises from the linear Taylor polynomial for $g(q+\Delta q)$ multiplied by two angular Jacobian factors. The separately bounded translation Taylor remainder and the stationary marker contributions retain their full earlier budgets.

The independent source is `scripts/3f95_short_waist_d2_local_angular_cubic.cjs` at 797b9cf98a61cc19f02e50b51f571180c14e3a8c. The actual original position had coefficient SHA-256 `6de70ee5f0ceebfa209c343b6b94de59555401157f38ad51261e62be81ac99a1` and material SHA-256 `f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1`. On each displayed subinterval $[t,t+2^{-17}]$, both computations used 1024 angular nodes, 256 reference panels and the same comparison budget of 0.1.

| Chart | Lower material parameter | Verified order | Prior score | Updated score |
|---|---:|---:|---:|---:|
| 3 | 0.28 | 80 | 0.07814438129658854 | 0.07732707866869962 |
| 3 | 0.655 | 160 | 0.10096495353732854 | 0.1009422343342038 |
| 4 | 0.4 | 160 | 0.09938012572964063 | 0.09936955127324691 |
| 5 | 0.549 | 80 | 0.014812179052098662 | 0.014551935136660617 |
| 5 | 0.555 | 80 | 0.00146740668782302 | 0.0014374134038914476 |

Reproduce these five comparisons with `node "$S/3f95_short_waist_d2_local_angular_cubic.cjs" "$F"`. To apply the bound to an identified temporal vertex, preload this file with `R395_SUBCELL_ANGLE=1` before the existing compact temporal vertex consumer. Its source belongs to the new leaf provenance. The five comparisons establish scores only on their stated cells of the 6de7 field. The full three-time 9b4b conclusion still requires the unpaid cells of its own remaining two vertices.

On the first cell, recomputing the signed comparison itself with budget 0.0778 gave 0.07814610088505532 by the previous method and 0.07732879507560968 by the new method. This cell therefore satisfies the stricter budget 0.0778. The full-field conclusion still requires the other cells.
