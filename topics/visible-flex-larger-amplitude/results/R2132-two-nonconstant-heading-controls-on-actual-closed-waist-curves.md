# R2132. Two nonconstant heading controls on actual closed waist curves

**Proved.** At stored clocks 30 and 32 there are explicit closed analytic waist curves for the original metric with the same vertical velocity and horizontal speed as the R2012 waist. Their horizontal turning rates differ from the original interpolation on a set of positive measure. At both clocks the new rate is positive at every material angle. The following bounds concern the incoming waist itself.

| Clock | Pointwise blend | Horizontal turning rate | Lower bound on squared rate change integrated over the waist angle |
| --- | --- | --- | ---: |
| 30 | $(.06526,.83672)$ | $(.19600,1.43370)$ | $.73523$ |
| 32 | $(.07235,.92765)$ | $(.21686,1.42098)$ | $.90370$ |

Let $\rho_0,\rho_1$ be the two endpoint horizontal heading rates and $\Delta=\rho_1-\rho_0$. They are $\pi$-periodic with common mean one. Let $B$ be the even-frequency trigonometric polynomial with the exact dyadic weights and normalizers in the 768-angle output of [the physical control search](https://github.com/Rogerhu12/math-research-public/actions/runs/48903877964). With angular averages denoted by brackets, set
$$
 \beta=\langle \Delta B\rangle/\langle\Delta^2\rangle,\qquad
 \alpha=(\langle\Delta^2B\rangle-\beta\langle\Delta^3\rangle)/\langle\Delta^2\rangle,\qquad
 h=B-\alpha-\beta\Delta .
$$
Since $\langle\Delta\rangle=0$, one has $\langle\Delta h\rangle=\langle\Delta^2h\rangle=0$. Thus $\rho=\rho_0+(t+h)\Delta$ integrates to $\pi$ on each half-period. Integrate this rate from the original heading at zero and multiply the resulting horizontal unit tangent by the original $\pi$-periodic horizontal speed. Opposite half-periods cancel. The vertical derivative is the derivative of the original periodic height. This constructs a closed curve and preserves the full angular metric. The two positive lower bounds on $\int(\Delta h)^2\,dq$ distinguish the new rate from the old one.

For the table the [interval script](https://github.com/Rogerhu12/math-research-public/blob/2106c42402f816c5260a1f2481fda2a4b6b4db8d/.github/workflows/larger-6b811939-osc-frozen-metric.yml) encloses the original balanced waist jets on 65,536 closed angular cells. Its first pass encloses the four integrals in the formulas for $\alpha,\beta$ and gives $\int\Delta^2\,dq>11.15082$. Its second pass encloses $t+h$, $\rho$ and the integral of $(\Delta h)^2$ with those same interval constants. [Directed run 48904678917](https://github.com/Rogerhu12/math-research-public/actions/runs/48904678917).

**Numerical continuation.** The [Cartesian development](https://github.com/Rogerhu12/math-research-public/actions/runs/48904683910) integrates the moving position and orthonormal frame from these two redesigned waists to $x=27/16$. At 768 angles the endpoint cross-sections have sampled curvature peaks 1.610805 and 1.635948 (rounded upward), with spectral relative Gram peaks below $5.25\cdot10^{-10}$. A separate [joint waist and Dirichlet search](https://github.com/Rogerhu12/math-research-public/actions/runs/48905604395) then changed both sets of controls. On the independent $(768,65,512)$ grid its two-boundary load/capacity ratios were 1.358063 and 1.657783, while the polar-zero ratios were .881599 and .874727. These last data are grid diagnostics on two different controls. Existence of an intermediate annulus matching either joint datum is open.
