# Directed bounds for the analytic meridian underneath the original resonant sphere

**Status.** The bounds below hold for the explicitly specified ODE and the actual stored DOP853 interpolation polynomials used on the two charts of R2106. They control the finite analytic meridian and the polar tail. A certificate on a composed Cartesian Gram tensor additionally needs its spectral and coordinate computations.

The two chart implementations carry different state variables. With $P=P(\tanh x)$ as in the exact endpoint source, $V=P^2-P'/2$, $B=0.5704$, and the value of $L$ formed as in the directed script, the shoulder solves
$$
G''=VG,\qquad (\log h)'=-2P,\qquad G(0)=1,\quad G'(0)=\log h(0)=0.
$$
On the cap let $(u,\ell,z,k)$ have zero initial values and solve
$$
u'=V-u^2,\qquad \ell'=-u,\qquad z'=L e^{2\ell},\qquad k'=2u-2P.
$$
Here $\ell=\log r$. The scalar $k$ is a logarithmic state. The chart switches at $x=3.2$. Decimal and binary coefficients are read exactly according to the source, including $L=(2415/10000)(1+\mathrm{PARAMETERS}[0][3])$ with the supplied binary64 value of the latter parameter. The bounds compare each chart to its own stated physical equations. Agreement of two independently rounded Cartesian formulas at a seam requires its own argument.

## Residuals on complete intervals

On each DOP853 interval, form the stored degree-seven polynomial exactly from its dyadic coefficients in the scaled centered coordinate $s\in[-1,1]$. Arithmetic uses directed 192-bit Arb balls. For halfwidth $h$, compute 26 Taylor coefficients of $\tanh(x_0+hs)$ using $T'=h(1-T^2)$. Composition with the exact polynomials specifying $P,V$ gives their degree-26 Taylor truncations. On $|x-x_0|\le1/2$ the identity
$$
|\tanh(a+ib)|^2=\frac{\cosh(2a)-\cos(2b)}{\cosh(2a)+\cos(2b)}
$$
bounds $|\tanh(a+ib)|\le1$. Thus the omitted Taylor tails on the real interval are at most the sum of the moduli of the coefficients of the respective polynomial times $(2h)^{27}/(1-2h)$. For $e^{2\ell_{\rm poly}}$ use the actual polynomial coefficient sum on $|s|\le4$ as a complex majorant, then its exponential times $4^{-27}/(1-1/4)$. Take the sum of absolute coefficients to bound each resulting polynomial residual on $[-1,1]$. Each jump between consecutive binary interpolation polynomials enters the error at the left endpoint.

For the shoulder the infinity-norm Lipschitz bound on $(G,G')$ is $\max(1,\sup |V|)$. Integrating the two linear defects and the separate scalar $\log h$ defect bounds the entire interval. For the cap, writing $u=u_{\rm poly}+e$ in the Riccati equation bounds growth of $|e|$ by $\max(0,-2\inf u_{\rm poly}+10^{-8})$ under the bootstrap $|e|<10^{-8}$. Every interval closes this bootstrap. Integrate the three remaining triangular error equations with the resulting bound on $e$. Inverting a stored log-radius on the finite cap uses the strictly positive lower bound on $u$. An unverified floating root requires an additional residual bound divided by the same lower bound.

Beyond $x=64$, $|1-\tanh x|\le2e^{-2x}$ controls the forcing by the derivatives of the polynomials. The endpoint values $P(1)=B$, $V(1)=B^2$ in the polynomial variable give the damped equation for $u-B$. Its integrated absolute value is bounded by the initial error plus the integrated forcing, divided by $2B-10^{-8}$. The same bootstrap bounds the remaining $z$ integral using exponential decay of $r^2$, and bounds the polar logarithmic state through the integrability of $u-B$ and $P-B$.

## Original numerical budgets

| Domain and quantity | Directed bound |
|---|---:|
| Shoulder, 81 intervals ending beyond $3.2$, $\max(|\Delta G|,|\Delta G'|)$ | $<2.985\,10^{-10}$ |
| Shoulder, $|\Delta\log h|$ and lower bound for $G$ | $<8.182\,10^{-12}$ and $G>0.81595$ |
| Cap, 816 intervals, state errors $(u,\ell,z,k)$ | $<(2.411\,10^{-10},1.519\,10^{-8},1.608\,10^{-9},3.037\,10^{-8})$ componentwise |
| Cut log-radius error | $<6.249\,10^{-10}$ |
| Finite cap, lower bound for $u$ and dense-polynomial inverse-coordinate error | $u>0.13349$, $|\Delta x|<1.185\,10^{-7}$ |
| Polar end, $|\Delta k|$ and $|\Delta z|$ | $<3.080\,10^{-8}$ and $<1.608\,10^{-9}$ |
| Tail integral of $|u-B|$ | $<2.114\,10^{-10}$ |

Run 48827428356 used `.github/workflows/larger-6b811939-directed-meridian-defects-of-the-original-whole-sphere.yml`, `LEVEL=0,1`. It restores the original chart sources and the directed residual program `meridian_defect.py` (6797 bytes, SHA-256 `3eb1afb1dab6d87e175424ed2a664017027f2bf34ace1b6fdacd8c621bdcf824`). The original two `meridian-errors.json` files are 187 and 675 bytes, SHA-256 `4f6b3630a47076627e178ffdb07105d9ef3f54a0fa1df3ee5393f5ccdc6cde1b` and `04fa4e7ad467c1a4d27af15d0ba914728bb53fb783bfe5c4821e68ee8b100821`. These data belong to the analytic R2106 trajectory. R2118 instead defines a different surface directly from finite rational and quintic data.
