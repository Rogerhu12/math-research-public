# A one-dimensional current bounds the true harmonic area mode of the initial torus

The initial metric in physical spine arclength $s$ and meridian normal angle $u$ is $g=f^2ds^2+\rho(u)^2du^2$, where $f=1+\kappa(s)x(u)$. The lengths of the spine and meridian are $S$ and $L$. The turning number of the spine is one, and it is centrally symmetric. The cosine mode below concerns the true harmonic coordinate on this metric, including both insertions and all of its short curvature ramps.

Set $k=2\pi/S$ and let the periodic lift of the trial meridional coordinate $H$ satisfy
$$
 H(0)=0,\qquad H'(u)=\frac{\rho(u)}{L_e(1+kx(u))},
 \qquad L_e=\int_0^{2\pi}\frac{\rho}{1+kx}\,du .
$$
Let $h$ be the true harmonic coordinate of the same marked degree with the same choice of additive constant on the equatorial mirror. Reflection and the period condition give $h=H=0$ at $u=0$ and $h=H=1/2$ at $u=\pi$.

The conductivity in $(s,u)$ is $C=\operatorname{diag}(\rho/f,f/\rho)$. A periodic primitive $A'=\kappa-k$ exists on each spine half. Its oscillation is at most $(1/B-k)S/2$ by the upper curvature bound and the zero half-period integral. Choose its constant so that $|A|\le (1/B-k)S/4=:A_*$.

The trial flux is $(0,(1+\kappa x)/(L_e(1+kx)))$. Its divergence is $(\kappa-k)x'/[L_e(1+kx)^2]$. Adding the longitudinal component $-A(s)x'/[L_e(1+kx)^2]$ gives a genuine divergence-free periodic current. Since $H-h$ is periodic, subtracting this current in the energy identity and using Cauchy–Schwarz yields
$$
 \int|d(H-h)|_g^2\,dA
 \le \frac{A_*^2S}{L_e^2}\int_0^{2\pi}
             \frac{\rho\sin^2u}{(1+kx)^3}\,du .
$$
Here $x'=-\rho\sin u$ and $\int f\,ds=S(1+kx)$.

On each true half-meridian the error vanishes at both ends. The one-dimensional Dirichlet Poincaré inequality in meridian arclength gives a valid whole-surface lower constant
$$
 \lambda_D=\frac{1-X/B}{1+X/B}(2\pi/L)^2,\qquad X=\max|x|.
$$
The absolute error in the normalized $(0,2)$ area coefficient is at most $4\pi\sqrt{\mathrm{energy}/(SL\lambda_D)}$. Its real trial coefficient itself is the one-dimensional integral
$$
 \frac1{SL}\int_0^{2\pi}\rho(S+2\pi x)\cos(4\pi H(u))\,du .
$$

For a putative one-ppm common metric, let $d$ be the mean translation in the normalized harmonic charts of degree-one registration. Use the [uniform energy estimate](R940-a-common-metric-at-finite-tolerance-constrains-the-area-fourier-coefficients-of-a-marked-torus-under-every-isotopic-registration.md). Both initial marked flat-metric eigenvalues are between $1/3$ and $3$. Indeed the two scalar trials $s/S$ and meridian arclength divided by $L$ bound the diagonal period energies above by $L/[S(1-X/B)]$ and $S(1+X/B)/L$, while reflection gives diagonal form and its determinant is one. With $K=(1+10^{-6})/(1-10^{-6})$, the same necessary energy test on the target gives $\|Q_1^{1/2}Q_0^{-1/2}\|_{\mathrm{op}}\le\sqrt K$ and the target frequency $(0,2)$ has flat norm at most $2\sqrt{3K}$. Thus one can bound its Fourier error without any upper bound for a pointwise harmonic area density.

Whenever the target physical symmetries keep its $(0,2)$ coefficient real in the continuously normalized charts, the coefficient difference is at least $|Z_{02}(0)\sin(4\pi d_2)|$. A continuous material registration starting at $d_2=0$ stays in the zero component of this inequality. The complete interval verification integrates true one-dimensional quantities and bounds the difference from the harmonic solution by the argument above.

## Directed numerical result

With the real bend radius $2.148$, both transition lengths $10^{-4}$ and side length $0.36$, 64 interval boxes cover all initial raw insert lengths $0\le\ell\le1/4$. The length $S$ includes both true side ripples, both half-turns with their transitions and both insertions. The upper bound $\ell(0)<0.04595735$ in the original strict common-conformal-class family lies inside this cover. On every angle panel the program encloses $\rho$, $x$, the unnormalized cumulative trial phase, and its full oscillation before evaluating the cosine. It uses 8192 genuine panels on the upper meridian and reflection for the other half. The resulting lower bound for the real initial harmonic coefficient, uniformly across this initial length interval, is $Z_{02}(0)>0.10365305$. For the separate fixed initial length $0.03$ it increases to $0.19436621$.

At one ppm the chart displacement away from its mean translation is less than $0.000011057$ in flat target norm, and the actual coefficient comparison allows less than $0.0002426530$. It follows that every continuous same-marking registration under the target reflection satisfies $|d_2(t)|<0.000186292$ on the lift beginning at zero, uniformly throughout the full initial length interval. For the initial length $0.03$ the bound is $0.000099348$. Thus meridional phases near $0.1973$ and $-0.2002$ cannot occur in a continuous one-ppm common-metric solution on the symmetric physical inputs. Actual physical material displacement at all remaining translations still has to be measured or bounded separately.

[One-dimensional interval verification](../scripts/r940_certify_the_initial_meridional_area_harmonic_and_the_whole_continuous_material_phase_with_a_one_dimensional_flux_corrector.py) is blob `8e20c4be4146c2520dd936fef94f267c54675c66`. Trigger `39906ba28cab9501a0e3af709d5c4ff5caa2bc0e`, run 47924507169, job 146996106131. Artifact 16105694051 has 6777 bytes and SHA-256 `922d741aaa3cbab39fb9e02a4aa1bd29b820ac1ff2c0924a5d3fdd97a4be22d3`.
