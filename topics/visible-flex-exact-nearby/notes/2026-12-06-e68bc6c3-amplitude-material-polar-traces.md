# Genuine polar graph errors for the full material traces in the focused checkpoints

The 25-mode and the 34-mode checkpoints use $Y=(\zeta-.43)/(1-.43\zeta)$ with $\zeta=e^{3i\theta}$, so finite angular polynomials in $Y$ have infinitely many physical harmonics. Read each stored integer coefficient in units of $10^{-12}$ and read the stated decimal amplitude as a rational number. For one endpoint form $f(\zeta)=\epsilon\sum a_jY^j$. Its nonconstant Taylor coefficients give the complete physical nonmean cosine trace. The same operation on the difference between the stored outward sine and cosine coefficients gives the full error of the stored rule against the identity graph. The material outward sign changes at the northern cut.

Multiply the polynomial by $(100-43\zeta)^n$ to obtain an integer numerator up to the one common input scale. Expand the inverse denominator with the negative binomial formula. The companion computes every coefficient through degree 244 by integer arithmetic with outward rounding to $10^{-32}$. On $|\zeta|=3/2$ the maximum of $|Y|$ is $(1.5-.43)/(1-.43\times1.5)<4$. Cauchy's inequality then bounds the entire remaining sum by $2(2/3)^{244}\epsilon\sum |a_j|4^j$. Apply the sharper nonlinear estimate of R478 to the resulting first coefficient and the sum of all higher physical coefficients. Since the datum is analytic and its unweighted norm is strictly inside the cap domain, it belongs to the same domain in a sufficiently small positive analytic weight.

| Physical relative Wiener bound | 25 south | 25 north | 34 south | 34 north |
|---|---:|---:|---:|---:|
| Complete nonconstant $A$ | .001187648 | .000140246 | .001182634 | .000139662 |
| Complete higher-than-first tail of $A$ | $6.00\,10^{-10}$ | $1.50\,10^{-12}$ | $5.91\,10^{-10}$ | $1.47\,10^{-12}$ |
| Exact cap $B$ minus stored outward mixed trace | $2.795\,10^{-9}$ | $3.430\,10^{-9}$ | $3.174\,10^{-9}$ | $4.935\,10^{-9}$ |

Each row is a strict upper bound. These are exact full relative polar comparisons for the specified data. The old numerical northern metric clock and any needed correction of the mean radial trace are separate quantities. [Full polar graph](../results/R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md) · [Scalar Dirichlet chart](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md) · [Integer calculation](2026-12-06-e68bc6c3-amplitude-material-polar-traces.mjs) · [Recorded output](2026-12-06-e68bc6c3-amplitude-material-polar-traces-receipt.json)
