# Material wave defects on the two physical R540 media

Use the actual degree-96 state `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` and the two [R540](../results/R540-two-moderate-physical-shells-lock-the-rotation-and-signed-phase-of-the-full-traces.md) candidates on the closed interval between the two true turning circles. In each case the field is $v=v_b+q_m+\Gamma a_m$ and the radius is $w=w_b e^\Gamma$, where $m=3$ or $7$. Use the exact R536 particular field and angular profile at its own $m$. All estimates below also hold on the entire corresponding closed parameter rectangle. They concern the coefficients and full angular norms of wave defects. Solving the new wave equation or transferring its boundary frames still costs a separate estimate.

## The strip at the changed scalar and metric

Let $J=w^2$, $p=v_\tau$, $C_b=(v_{b,\theta\theta}+u_b p_b)/w_b^2-1$. Each profile $d_i$ is the scaled unit-mass convolution in R540. The primitive of its three successive steps of lengths $\ell,2\ell,\ell$ has derivative bounded by $\ell$ and value bounded by $\ell^2$, as is seen by integrating the three straight pieces. Convolution preserves both bounds. Thus for $h=1/64$, $\ell=7/32$,
$$
 |\Gamma|\le (8.215\,10^{-6})h^2\ell^2,\qquad
 |\Gamma'|\le(8.215\,10^{-6})h\ell.
$$
This uses $|x|\le7.76\,10^{-7}$ and $|y_{\rm parameter}|\le7.439\,10^{-6}$ for the larger of the two boxes. The latter $y$ is a scalar parameter. Below, $y$ denotes the angular Möbius coordinate.

Put $a=.43$ and $\varphi=3\theta$. The circle change is $e^{i\varphi}=(e^{iy}+a)/(1+ae^{iy})$. On $|\Im y|\le.045$ its two radial extremes satisfy
$$
 e^{|\Im\varphi|}\le (e^{.045}-a)/(1-ae^{.045})<1.120.
$$
Any real-circle trigonometric polynomial of degree $d$ and sup norm $B$ has modulus at most $B e^{d|\Im z|}$ there in its own coordinate $z$. Multiply the Laurent polynomial by $e^{idz}$ and apply the maximum principle in the disk, and use the opposite sign on the other half. The physical angular degrees of $q_m$, $a_m$ and their differentiated numerators are at most seven in $\varphi$. As polynomials in $y$, the original $p_b/w_b$, $v_{b,\theta}/w_b$ and $C_b$ all have degree at most $98$. Consequently their strip bounds can be taken to be $P=1.511e^{.045(98)}$, $A=.512e^{.045(98)}$, $C=7.525e^{.045(98)}$, using just the real bounds from R496.

Write $z=q_m+\Gamma a_m$, $L=.995$, $g=\sup|\Gamma|$, $g'=\sup|\Gamma'|$, and $b=[(e^{.045}-a)/(1-ae^{.045})]^7$. By the full R536 particular and held profile bounds,
$$
 Z=b(3\,10^{-12}+2.32 g),\quad
 T=b(2.1\,10^{-11}+2.32g'/L),\quad
 U=b(2.5\,10^{-12}+.789g/L)
$$
bound $|z|,|z_\tau|/w_b,|z_\theta|/w_b$ respectively. The bound for $|(z_{\theta\theta}+u_b z_\tau)/w_b^2|$ is
$$
 D=b\left[1.006\,10^{-9}+(3.132g+1.01\cdot2.32g')/L^2\right].
$$
Here $a_m$ is the radially constant held profile, including throughout both compact pulse supports. The complete base negative band has $w_b>L$, $|u_b|<1.01$. With $E=e^{2g}$, the exact formulas for $W$ and $B_{22}$ yield
$$
 |\Delta W|\le2Z+E(2PT+T^2+2AU+U^2)+(E-1)(P^2+A^2)<.000039246,
$$
$$
 |\Delta B_{22}|\le E[D+g'(P+T)/L]+(E-1)(C+1)<.000003778 .
$$
In particular $\Re W>.56886$ and $-\Re B_{22}>.24325$ on the full strip for both new candidates. All constants use the original physical metric parameters already built into $v_b,w_b$. The auxiliary parameters of R540 are zero. The Gauss curvature derivative is absent from these two chart conditions.

## Exact finite angular numerators

Set $L_a=(1+ae^{iy})(1+ae^{-iy})$. A mode $e^{ij\varphi}$ with $0\le j\le m$ becomes, after multiplication by $L_a^m$, the Laurent polynomial $L_a^{m-j}e^{-ijy}(e^{iy}+a)^{2j}$ of degree at most $m$ on each side. Use conjugation for negative $j$. Thus $L_a^m v$ has degree at most $e=96+m$. Since $\partial_\theta=3L_a\partial_y/(1-a^2)$ and $\partial_\theta\log L_a=-6a\sin y/(1-a^2)$, a physical angular derivative leaves the denominator power unchanged and increases numerator degree by at most one. Radial differentiation preserves both.

For a material trial $(h,P)$ of degree $M$ in $y$, take the three [cleared Hamiltonian residuals](2026-12-07-e68bc6c3-amplitude-material-hamilton-numerators.md). Their full degrees and clearing powers on either new medium are as follows.

| Quantity | Bound on Laurent degree | Clearing factor |
|---|---:|---:|
| $E_1$ | $M+e+2$ | $L_a^m$ |
| $E_2$ | $M+5e+8$ | $L_a^{5m}$ |
| $E_3$ | $M+2e+5$ | $L_a^{2m}$ |

For example $J W$ has denominator $L_a^{2m}$ and numerator degree at most $2e+2$. The flux $G$ has the same denominator and degree at most $M+2e+3$. In the term $C(JW)G_\theta$ of $E_2$, the degrees add to at most $M+5e+8$. The terms originally carrying four denominator factors gain only $m$ degrees when padded to five. These bounds apply on every closed meridional interval on which the corresponding scalar derivatives exist.

## Relative quadrature error on the complete angular norm

For each of the three original positive weights $\omega$ in the material residual sum, $\sup_{|\Im y|\le.045}|\omega|<20000$ and $\min_{\mathbb R}\omega>10^{-13}$. For the upper bounds use $|d\varphi/dy|<3$, $J>.989$, $|J B_{22}|>.240$, $|JW|>.562$ and $|W|>.5688$ in the three displayed weights in the [full-angle integral](r508_physical_material_integral/verified_material_wave_panels.py). For the lower bounds on the real axis use $d\varphi/dy>.39$, $|J B_{22}|<23$, $0<JW<21$, $J<3$ and $W<7.01$. The real upper bounds use the real R496 data and the same perturbation bounds proved above. One has $\inf_{|\Im y|\le.045}|L_a|>.30$ and $\max_{\mathbb R}L_a<2.05$.

If $P_d=L_a^s E$ is a cleared numerator and $N>2d$, the discrete mean of $|P_d|^2$ is exact at every fixed time. Each Laurent coefficient of $P_d^2$ is bounded by that flat mean. For the weight $\omega/L_a^{2s}$ sum its two-sided geometric Fourier tail beyond $N-2d$ at each alias. The absolute integration error divided by the original discrete weighted square mean is at most
$$
 2(4d+1)(20000/10^{-13})(2.05/.30)^{2s}
 {e^{-.04499(N-2d)}\over1-e^{-.04499N}} .
$$
If the square mean is zero, the polynomial vanishes and the error is zero. For $M=268$, $m\le7$, and $N=8192$, the three relative error bounds are $5.17\,10^{-113}$, $9.06\,10^{-50}$ and $4.05\,10^{-97}$. Thus the same continuous radial defect calculation can be used with exact physical angular corrections, without projecting $q_m$ or $a_m$ onto 96 Möbius modes. These prices certify angular integration at each time. They do not certify that a chosen wave trial has small residual there.

[Directed rational arithmetic](2026-12-07-e68bc6c3-amplitude-r540-mixed-material-polynomials.mjs) · [Short receipt](2026-12-07-e68bc6c3-amplitude-r540-mixed-material-polynomials-receipt.json)
