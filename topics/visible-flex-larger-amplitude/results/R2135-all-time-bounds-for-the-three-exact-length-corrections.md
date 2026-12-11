# R2135. All-time bounds for the three exact length corrections of the physical sphere

**Computer-assisted proof on the R2118 input.** Throughout the entire motion the positive diagonal map of R2131 that exactly fixes both pole-to-waist arc lengths and the full waist length has coordinate logarithms bounded by
$$
 |z_x|\le8.32\,10^{-8},\qquad |z_y|\le4.85\,10^{-8},\qquad |z_z|\le9.15\,10^{-8}.
$$
An explicit rational-in-time proxy for the three squared scales has log-scale distance at most $6.45\,10^{-13}$ from the exact map. The two represented motions therefore have nearly identical Gram matrices at every material point and every time. This gives a direct route to checking the exact motion using rational time data. The current global tolerance obtained from these numbers and R2118 is $1.184$ ppm.

## Computing the quadratic proxy from the physical curves

The domain, initial metric $g_0=P_0^* e$, time interval and exact dyadic R2118 coefficients are fixed. Denote the actual mirror curves by $X,Y,L$ as in R2127, with initial lengths $\ell_{c,0}$. The active coordinate pairs are $xz,yz,xy$. For a fixed material parametrization $u$ of each piece set
$$
 T_{ci}(t)=\ell_{c,0}^{-1}\int_c
       \frac{(\partial_u P_{t,i})^2}{|\partial_u P_0|}\,du .
$$
Its row sum is the mean squared tangential stretch with respect to initial arclength. Solve $Tq=\mathbf1$ for the three positive squared scales. To retain the small strain, evaluate $d=q-\mathbf1$ by $Td=-(T\mathbf1-\mathbf1)$ using separately accumulated signed numerators for the right hand side. The proxy log scale is $p_i=\tfrac12\log(1+d_i)$.

If $\eta=.99999\,10^{-6}$ is the R2118 uniform spectral bound, the squared stretch of the proxy on each curve lies in $[1-r,1+r]$, where $r=\eta+(1+\eta)\max_i|d_i|$. Its mean on each curve is exactly one. Taylor's formula for the square root thus puts each proxy relative length in $[1-B,1]$, where $B=r^2/[8(1-r)^{3/2}]$. In particular the log length needs a correction of magnitude at most $B/(1-B)$.

For $|z|_\infty\le b=.00008$, the log-length Jacobian $J(z)$ from R2131 has the same positive entries as $T$ in the same six slots. The ratio of the corresponding entries lies between $l=e^{-4b}/(1+\eta)$ and $h=e^{4b}/(1-\eta)$. Indeed one Jacobian entry integrates $e^{2z_i}(\partial_uP_{t,i})^2/|\partial_u(e^zP_t)|$ divided by the current total length. Current speed and length each differ from initial ones by factors in $[e^{-b}\sqrt{1-\eta},e^b\sqrt{1+\eta}]$. The two terms of the absolute determinant are positive. Thus $\|J^{-1}\|_\infty$ is bounded by $h^2/l^3$ times the maximum absolute adjugate row sum of $T$ divided by $|\det T|$. If the bound on a time cell is $K$, lift the straight line of log lengths from the proxy to the target as in R2131. Its total distance in log-scale space is at most $KB/(1-B)$. Each cell test verifies this distance plus the starting proxy lies strictly inside the proven box, completing the lift. R2131 gives uniqueness.

## Whole-time interval certificate

Each meridian piece has a degree-four derivative in its local normalized radial variable. The code encloses nine moments $\int_0^1u^j/|\partial_uP_0|\,du$, $0\le j\le8$, on every one of the original 352 shoulder and 224 disk cells, with the exact R2118 seam convention. On the waist the horizontal derivative uses only odd harmonics through 25. Products reduce to cosine moments of orders $0,2,\ldots,50$ against the reciprocal initial speed. Four quadrants agree, and every integrated quadrant is divided in 32. The initial densities are strictly positive on the relevant curves; the angular waist and the regular one-sided meridian parameters at the pole are used separately. Complex Arb integration encloses the reciprocal square root with branch checking.

These moments give all homogeneous Bernstein product coefficients of the six entries. Each has time degree 50 in the numerator and the same positive squared degree-25 time denominator on each of the three R2118 slabs. Form the three row-sum residual numerators before taking any time interval hulls, and subdivide the complete homogeneous array seven times per slab. Positivity of the denominator weights encloses each rational control combination by the hull of the ratios of its controls. Cramer's rule on each resulting box encloses $d$, the log scales and the inverse. The original actual length ratios are also enclosed by applying the same square-root bound with $r=\eta$, retaining the signed linear row-sum term.

| All-time quantity | Upper bound |
|---|---:|
| Original $|X_t/X_0-1|$ | $3.96\,10^{-8}$ |
| Original $|Y_t/Y_0-1|$ | $6.14\,10^{-8}$ |
| Original $|L_t/L_0-1|$ | $6.11\,10^{-9}$ |
| $\|J^{-1}\|_\infty$ in the R2131 box | $3.70$ |
| Exact versus proxy $\max_i|z_i-p_i|$ | $6.45\,10^{-13}$ |

All $3\cdot128=384$ intervals passed. At $t=0$ the proxy and exact map are both the identity. With $a=9.15\,10^{-8}$, the true corrected Gram matrix satisfies
$$
 (1-\eta)e^{-2a}g_0\le (e^zP_t)^*e\le(1+\eta)e^{2a}g_0 .
$$
Thus the true all-time relative error is $<1.184$ ppm. Its reach is at least $.3308e^{-3a}>.3307999$ and R2131's displacement bounds still apply. More precisely the exact and proxy Gram matrices bound each other by the factors $e^{\pm 1.29\,10^{-12}}$, in every direction and over the full surface. A tighter whole-surface bound on the rational proxy would transfer to the actual exactly normalized movie with that multiplicative allowance. Convergence for physical refinements at fixed $g_0$ and the solver tolerance remains open.

## Reproduction

The complete [public workflow at the generating commit](https://github.com/Rogerhu12/math-research-public/blob/4b39ea122d561a184447d94c21691e189b2ce2b7/.github/workflows/larger-6b811939-whole-time-three-length-calibration.yml) uses the R2083 checksum reader, NumPy 2.2.6 and python-flint 0.8.0 at 184 bits. [Actions run 48863366442](https://github.com/Rogerhu12/math-research-public/actions/runs/48863366442), job 150259996889, artifact 16564063070. Archive SHA-256 63d6cb206d235c25e35746839ed954893ef4f8f341407cbec94d3803728cc990. The JSON with all 384 cells has SHA-256 66ee97e6e7b4742c3d70552d15a7d05b642a0ed55da0e1937986d46229d73ccc.
