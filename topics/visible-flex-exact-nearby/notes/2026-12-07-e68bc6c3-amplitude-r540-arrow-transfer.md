# Full negative-band energy on both moderate-shell media

The two northern pulses and the physical low angular field in R540 preserve the following complete material Cauchy bounds. On the southern half every one-way subinterval in the original R500 propagation direction has norm gain $<58.237$. On the northern half the gain is $<141.472$. These are estimates on the full angular energy, including all intermediate angular orders. They apply on the full two parameter rectangles used in the [wave chart](2026-12-07-e68bc6c3-amplitude-r540-mixed-material-polynomials.md), for each of $m=3,7$. The endpoint data of the two different closed trials can be chosen separately. The estimates do not give invertibility of their two-sided boundary matching matrix.

Use the original [arrow proof](2026-12-06-e68bc6c3-R500-negative-arrow-prices.mjs). Write $J=w^2$, $p=v_\tau$, $X=B_{11}$, $Y=B_{12}$, $b=-B_{22}$, $\kappa=-k$ and $\mu=.65$. A subscript zero indicates the original physical field and metric. The direction of propagation is the same as for R500. Only the two diagonal densities, their signed logarithmic curvature derivative, and the two cross entries of the real symmetric arrow need transfer. In terms of the pointwise Gauss defect $F$ they are built from
$$
 G={p\over Jb},\qquad H={Fp\over Wb},\qquad
 g=-u+2\kappa G-2H,\qquad h=-uX/b-H,
$$
$$
 L={\sqrt\mu W^{3/4}+2/(\sqrt\mu W^{3/4})\over\sqrt b},
 \qquad |V_{XZ}|\le\sqrt\kappa L+
 {3J|F|\over W^{7/4}\sqrt{\mu b}\sqrt\kappa},\qquad
 |V_{YZ}|\le {\sqrt\mu\,wW^{1/4}|Y|\over\sqrt b}.
$$
The old optional nonnegative drift in the arrow majorant can be retained. The target is the type-fixed self-adjoint central equation. R500 also majorized each rate by zero when necessary. A comparison with its rate therefore bounds the gain on every oriented subinterval of its half. The largest eigenvalue increases by at most the maximum absolute row sum of the symmetric perturbation.

## Contributions of the two pulses

Set $\Sigma=8.215\,10^{-6}$. On their union $|\Gamma|<9.598\,10^{-11}$, $|\Gamma'|<2.808\,10^{-8}$ and $|\Delta\kappa|=|\Gamma''|\le\Sigma$. The support length is $<.018$. R540 puts it in one northern quadratic chart $\kappa_0=t(\kappa_1-\kappa_2t)$, with $\kappa_1\in(2.2735,2.2736)$ and $\kappa_2\in(47.859,47.860)$. This polynomial increases throughout the support in inward time $t$ and $.0021<\kappa_0<.03$. The three-step second derivatives have total variation six each before convolution. Convolution with the probability density does not increase total variation. Consequently
$$
 \int_{\mathrm{pulses}}|(\log\kappa-\log\kappa_0)'|
 \le {\Sigma\over .0021-\Sigma}
       [6+\log(.03/.0021)] <.035346 .
$$
This bound uses the physical derivative of the curvature, including the smoothing windows. Also $|\sqrt\kappa-\sqrt{\kappa_0}|\le\Sigma/.09$. On the union the integrals of $\kappa_0,\sqrt{\kappa_0},\kappa^{-1/2}$ are respectively below $.00054,.00324,.395$. The real R500 whole-band bounds for the unaltered curvature outside these supports are $.346,.662,5.14$.

## Transfer of the other arrow entries

Use the complete R536 physical bounds for $z=q_m+\Gamma a_m$ given in the wave chart, now on the real circle. The only additional Hessian term in $X$ is $(\Gamma''-u_0\Gamma')a_m/J_0$ beyond the Hessian of $q_m$. The corresponding mixed term is $(\Gamma'-u_0\Gamma)(a_m)_\theta/J_0$. In each entry also include the true slope change and the factor $e^{-2\Gamma}$. The directed calculation uses
$$
 F= -X b-Y^2+\kappa W/J,\quad
 |\Delta F|\le b_{\max}|\Delta X|+X_{\max}|\Delta b|
  +|\Delta X\Delta b|+2Y_{\max}|\Delta Y|+|\Delta Y|^2
  +|\Delta(\kappa W/J)|.
$$
The following are upper bounds on full real cells, rounded outward.

| Region | $\lvert\Delta b\rvert$ | $\lvert\Delta X\rvert$ | $\lvert\Delta Y\rvert$ | $\lvert\Delta W\rvert$ | $\lvert\Delta F\rvert$ |
|---|---:|---:|---:|---:|---:|
| Outside the union | $1.007\,10^{-9}$ | $1.007\,10^{-9}$ | $1.007\,10^{-9}$ | $7.203\,10^{-11}$ | $1.879\,10^{-8}$ |
| Pulse union | $1.121\,10^{-7}$ | $.000019363$ | $3.813\,10^{-8}$ | $1.990\,10^{-7}$ | $.00020517$ |

In particular the shared lower bounds $W>.63$, $b>.387$, $w>.995$ apply. The upper bounds $W<7.01$, $b<7.54$, $w<1.723$, $|X|<8.153$, $|Y|<1.143$, $|p|<3.64$ hold on the same rectangle. In the diagonal rows use
$$
 |\Delta g|+|\Delta h|\le|\Delta u|+2|\Delta\kappa|\max|G|+
 2\kappa_0|\Delta G|+3|\Delta H|+|\Delta(uX/b)|.
$$
For the two terms with $F$ one may charge both absolute defects. In the unordered off-diagonal majorant one may drop the old, nonnegative $F$ contribution from the subtraction and charge only the whole new one. The function $L$ has size below 12 and its partial derivatives in $W,b$ have size below 16 on these boxes. The multiplier of $|F|/\sqrt\kappa$ is below 45. The four partial derivatives of the $YZ$ entry in $w,W,|Y|,b$ have size below 6.

Integrating these row sums increases either half's squared-energy exponent by less than $.000006496$ outside the pulse union. The new nonlogarithmic contribution on the pulse union is $<.003835935$, all on the northern half. Adding the logarithmic price yields total increases below $.000006496$ and $.039188$, respectively. The original exponents are below $8.129,9.865$. The switch is outside the support, so the factor between norm energies stays below $.395$. Pointwise $\sqrt A=\sqrt{b/W^{3/2}}<3.89$. The original northern integral of $\kappa_0^{-1/2}$ was $<3.661$; on the pulse the relative change factor is below $(.0021/(.0021-\Sigma))^{1/2}$, so the new integral is $<3.67$. Substitution in the [northern displacement estimate](2026-12-07-e68bc6c3-amplitude-material-dual-wronskian.md) gives the constant $<27.45$, plus the direct $\int_N\|s\|_2$ for a position-equation source. The old time-local dual estimate now applies with these reported constants. The true Cauchy residuals and the endpoint data must be taken on the chosen medium.

## Using fixed physical wave trials

The displacement $h$ and **physical** momentum $p_{\rm w}$ of a wave trial can be kept the same as in the original field. Write $a=A^{-1}$, $c=c_0$, $d=\kappa D$ for its Hamiltonian coefficients, with $\Delta$ indicating the change of medium. The exact two source changes are
$$
 \Delta s=\Delta c\,h_\theta-\Delta a\,p_{\rm w},\qquad
 \Delta r=\partial_\theta(\Delta c\,p_{\rm w}-\Delta d\,h_\theta)+\Delta Vh .
$$
No radial derivative of the pulse or of the change in momentum normalization is needed in this representation. In the signed first integral against an opposite trial, integrating the angular divergence once leaves just the four coefficient changes and first physical derivatives of the two heights. The two-source product still requires the complete strong residual norm from the changed medium.

[Directed Q210 calculator](2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer.mjs) · [Receipt](2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer-receipt.json)
