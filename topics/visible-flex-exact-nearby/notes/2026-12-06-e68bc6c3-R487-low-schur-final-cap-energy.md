# Full true polar Dirichlet-to-Neumann prices at the final physical scalar state

Take the physical 7232-node, degree-96 state with SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, amplitude $\eta=4.061398403453756\,10^{-6}$ and compact metric parameter $\lambda=6.581255954053919\,10^{-7}$. At both artificial cuts its entire physical scalar trace determines a genuine cap in R484 on the negative center branch. Write $H=Y\cdot N$, $d_0=\langle H\rangle$ at the cut, and $a_*=H_0/d_0^2$, with $H_0$ the southern spherical curvature $.998$ or the northern polar curvature $\sqrt{.835}/W_N$, where $w=W_N x$. The following bounds hold throughout the corresponding caps; the DN errors are for the true cap conormal, with its sign chosen to have positive principal symbol.

| Bound | South | North |
| --- | ---: | ---: |
| Complete R484 trace norm $\|T\|$ | $<.001181174$ | $<.000139510$ |
| Margin below $.00296745$ | $>.00178627$ | $>.00282794$ |
| $|d_0|$ at the cut | $(2.10317548,2.10317550)$ | $(2.10326932,2.10326933)$ |
| Complete cap $Q/\rho$ | $(.9975,1.0025)$ | $(.9997,1.0003)$ |
| Complete cap shape operator norm | $<1.000502$ | $<.634689$ |
| Complete cap $|H|$ | $(2.1021155,2.1042355)$ | $(2.1031487,2.1033900)$ |
| Normalized DN energy error | $<.003984$ | $<.000551$ |
| Absolute DN energy error | $<.000899$ | $<.000079$ |

**The complete cut and center.** The directed final trace from run 47659093298 bounds the physical mean and $S=\sum_{j\ge1}(3j)(3j-.9997)1.01^j|v_j|$, including the output tail of the Möbius transform. Its two upper bounds are $8.316947703700631\,10^{-7}$ and $1.763766764812326\,10^{-8}$. The means both lie in $(2.211876217925568,2.211876217925588)$. At either cut let $u>0$ denote the outward slope, $\rho=\sqrt{1-u^2}$. The true southern radius is $e^{-4}$ and the full northern metric gives $.0097332741<w<.0097333034$ at $x=x(5.2)$. In the R484 coordinates $T_j=(3j)(u-3j)v_j/(w\rho d_0)$. On $2.09\le |d_0|\le2.12$, $\|T\|\le S/(w\rho\,2.09)<.00296745$ and $w/|d_0|<.02$. The R484 mean ratio lies between $1$ and $1.001604$, so the two endpoint output means strictly bracket the specified mean. R484's monotonicity selects a unique negative center. It first belongs to the absolute interval $[\sqrt{2\langle v\rangle/1.001604},\sqrt{2\langle v\rangle}]$. This uses the whole physical trace.

Put $x_*=\|T\|/.989153$. R484 gives $\|A\|\le x_*$, $d=\|D\|\le.000343201x_*$, $\|B\|\le1.0315x_*$ and $|a_0|\le.013x_*$. In its frame write $Y/d_0=hU+\rho\phi' V+(1+D)N$. Then
$$
 h_0={w/d_0+\rho(1+a_0+\langle AD\rangle)\over u},\qquad
 \|h^\circ\|\le u\rho\|\phi\|+\rho\|B\|(1+d)/3 .
$$
Here $\|\phi'\|\le S/[2.0003 w\rho |d_0|]$ and $\|\phi\|\le\|\phi'\|/3$ in the same weighted norm. Intersect the center box five times using $1+h_0^2\le2\langle v\rangle/d_0^2\le1+h_0^2+\|h^\circ\|^2+\rho^2\|\phi'\|^2+d^2$. The upper endpoints of $x_*$ are $.001194127$ and $.000141040$.

**The complete meridional histories.** R478's invariant-ball map and contraction on the norms of angular coefficient histories have the bounds
$$
 2x_*+6.42\{r^2/(1-r)+e r\},\qquad
 6.42\{2r/(1-r)+r^2/(1-r)^2+e\},
$$
where $e=0$ and $.000022$ in the south and north respectively. For $r=.0025$ and $.00030$ the image norms are below $.002429$ and $.000283$, and the Lipschitz constants below $.032221$ and $.003995$. Consequently at every point $|a|+|b|<r$ for $Q=\rho(1+a), P=\rho b$. In the orthonormal tangent frame the shape operator is $\rho/w$ times a symmetric matrix with diagonal $1+a,(c+b^2)/(1+a)$ and off diagonal $b$, where $c=k/\rho^2\le1$. The first absolute row sum is at most $1+r$. The other one is bounded by $(1+s^2)/(1-r+s)+s\le1/(1-r)$ for $0\le s=|b|\le r$. Indeed the last inequality reduces for $s>0$ to $2(1-r)s+(1-r)^2\le1$. Thus its norm is at most $H_0/(1-r)$. The full meridian length $L$ is at most $w_{\rm cut}/c_0$ for $c_0=.9997$. The Gauss normal along it turns by at most $t=H_0 L/(1-r)$. At any point of the meridian, take the scalar product of the above cut decomposition of $Y$ with the current normal. Its change under the integral of the meridian tangent adds at most $Lt/|d_0|$, because the tangent is normal-orthogonal at its own point. This proves
$$
 |H/d_0-1|\le d+(1+d)t^2/2+(|h_0|+\|h^\circ\|+\rho\|\phi'\|)t+Lt/|d_0|=:\epsilon .
$$
The resulting values are below $.000503955$ and $.000057319$ on the whole two caps.

**Energy including the mean.** On a genuine cap the principal coefficient of the positive-sign energy is the cofactor of its shape operator divided by $H^2$. Its eigenvalues divided by $a_*$ lie between
$$
 L_*={k_g(1-r)\over(1+\epsilon)^2},\qquad
 U_*={1\over(1-r)(1-\epsilon)^2}.
$$
Here $k_g=1$ in the south and $.99995$ in the north bound $K/H_0^2$ from below, and $\rho/w\le H_0$. These follow from $K/H_0^2=1+2\beta x^2/\alpha$ in the north. The subtracted zeroth-order term in the positive-sign conformal energy obeys $0\le w^2 V/a_*\le P e^{2c_0\tau}$, where $P=2H_0 w_{\rm cut}^2/[|d_0|(1-\epsilon)^3]$ and $\tau\le0$ is outward time measured from the cut. For an arbitrary extension $z$ of trace $f$, Cauchy--Schwarz from the cut gives
$$
 \int_{-\infty}^0 e^{2c_0\tau}\|z(\tau)\|^2d\tau
 \le c_0^{-1}\|f\|^2+(2c_0^2)^{-1}\int_{-\infty}^0\|z_\tau\|^2d\tau .
$$
The lower coefficient $L_*-P/(2c_0^2)$ is positive. The zero-trace variational problem is coercive in the Dirichlet norm, and the infimum of the flat Dirichlet energy at fixed trace is $\langle f,|D|f\rangle$, including constant extensions. Minimizing the true energy and using the flat harmonic extension for its upper bound give
$$
 \|\langle D\rangle^{-1/2}(\Lambda/a_*-|D|)\langle D\rangle^{-1/2}\|
 \le \max\{U_*-1,\,1-L_*+P/(2c_0^2)+P/c_0\}.
$$
Here $\langle D\rangle=(1+|D|^2)^{1/2}$, so the estimate includes the constant mode and all physical threefold modes. The cut conormal on the *annular trial* also involves its own normal derivative. Its conversion is the separate full-interface estimate below; it has no bearing on the existence or the values of the cap graph just proved.

[R478](../results/R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md) · [R484](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md) · [Directed final scalar traces](2026-12-06-e68bc6c3-amplitude-R489-C4-directed-geometry-receipt.json) · [Signed final radius](2026-12-06-e68bc6c3-R487-low-schur-physical-radius.md) · [Integer calculation](2026-12-06-e68bc6c3-R487-low-schur-final-cap-energy.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-final-cap-energy-receipt.json) · [Annular trial conormal](2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.md)
