# Transferring finite material wave tests to both physically locked moderate-shell candidates

Fix the two order-ten dyadic wave polynomials with SHA256s `461332b68a8f4a54e270d755a93f0ae21a27661353653348c5428dc9849ccc98` and `3f280ea1474ab1146ea7c5c1903acdc7a5abf0ab67be7d0899b84704bedc6f10`. Their 18,113 meridional panels and 268 angular harmonics are determined by the recorded material-wave generator. Their first and last cubics extend to the exact southern and northern turning circles. The [whole-wave geometry receipt](2026-12-07-e68bc6c3-amplitude-material-wave-geometry-receipt.json) concerns these exact arrays. Another run of a floating wave design may yield a different dyadic array. Its residual and endpoint bounds require an explicit identity or a transfer before they can be substituted here.

Keep each trial's displacement and *physical momentum* fixed across the two moderate-shell candidates: if its dyadic polynomial rows are $h,P$, set $p=P/(J_bW_b^{3/2})$ throughout. Here $W_b$ uses $v_b$ with zero additive shift. Prescribe the actual data $(h,p)$ at the trial's own incoming root. Let $B_L,B_R$ be upper bounds on the suprema of the two trial residual norms $[R^2+T^2]^{1/2}$ in the unperturbed material equation. The old full-band certificate may be uniform in the larger $c$-interval, since that interval contains zero. Suppose the old endpoint was enclosed for these traces, with the opposite-trial testing factor at most $87.09$. Then the absolute difference between the new *true* material Wronskian and the old signed trial endpoint is bounded as follows, uniformly in the full parameter rectangles of both physically locked R540 candidates.

| Assumed $B_L,B_R$ | Total signed-antiderivative and test fee | Two-error product fee | Sum |
|---|---:|---:|---:|
| Each at most $.0001$ | $.013792$ | $.153393$ | $.167184$ |
| Each at most $.0005$ | $.068171$ | $.306612$ | $.374782$ |

With other certified $B_L,B_R$, the rational calculator returns the corresponding bound. Its optional integral data are, in order, $\int_S (1+\kappa_b^{-1/2})B_L$, $\int_N (1+\sqrt{\kappa_b})B_L$, $\int_S (1+\sqrt{\kappa_b})B_R$, $\int_N (1+\kappa_b^{-1/2})B_R$ and $\int B_L$. The argument keys are `southL,northL,southR,northR,plainL`. A northern old-metric integral is first multiplied by $1.002$, since on the pulse $|\Delta\kappa|/\kappa_b<.000008215/.0021$ and outside it $\Delta\kappa=0$. One takes the smaller of this price and the already certified new-metric supremum estimate. The optional fourth argument is the complete opposite-trial testing bound. For other wave polynomials, their own complete norm certificate and endpoint are required. The table specifies a test on the complete physical propagation operator at these two fixed material traces. The true incoming Frobenius clock lines and the full polar boundary Schur complement have additional trace comparison terms.

## Angular derivative costs

Use the [complete chart and arrow bounds](2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer.md). On the complement of the pulse support the only new field is $q_m$. Improve its angular and mixed Hessian bounds by differentiating its finite *physical* modes:
$$
 C_q\le(21a+|u|p_0)/w,\qquad M_q\le(21p_0+|u|a)/w,
 \qquad a=2.437\,10^{-12},\quad p_0=2.048\,10^{-11}.
$$
These follow directly from the R536 bounds on Fourier absolute sums of $(q_m)_\theta/w$ and $(q_m)_\tau/w$. On the pulse add the respective terms $\Gamma(a_m)_{\theta\theta}+u\Gamma'a_m$ and $(\Gamma'-u\Gamma)(a_m)_\theta$, divided by $w_b^2$. These entire finite expressions and their normalized physical derivatives have angle index at most 21. The additional terms containing $\Gamma'$ times the old field are differentiated using
$$
 (v_b)_{\tau\theta}=J_bY_b+u_b(v_b)_\theta,\qquad
 (v_b)_{\theta\theta}=J_b(C_b+1)-u_b(v_b)_\tau .
$$
The old and new charts satisfy $W_\theta=-2(v_\tau Y+v_\theta C)$. This gives $\Delta W_\theta$ from the already bounded second jets.

The [directed wave and scalar calculation](r508_physical_material_integral/moderate_wave_geometry.py) acts on actual angular coefficients. In $y$ coordinates the operator $\partial_\theta$ is tridiagonal from cosines to sines or conversely. Its coefficient is $3(1+a^2+2a\cos y)/(1-a^2)$, with $a=.43$ here. It is applied to the exact polynomial radial pieces of the original scalar. The full real bounds for $|(B_{22})_\theta|,|(B_{12})_\theta|$ are $148.343,20.298$ outside and $.931,.960$ on the pulse union. For the wave bounds use Parseval on every Bernstein control and $d\varphi/dy<2.509$ where $\varphi=3\theta$. Convexity then bounds all radial times in the covered cubics. The endpoint clock is the frozen metric6 design clock with SHA256 `a6292f8cf2d672bfa7e808b39af1051fb7bb45845143ce37d7ee753776fb047e`. Both adjacent end cells have width $1.0000000028043132\,10^{-7}$. The design CFL counts are one in both orientations (four speed values $2.26167,2.26760,1,1$ as upper bounds). Subtract the first and last dyadic times from the certified R497 turning-time boxes. The ratio of the absolute mismatch to the adjacent cell width is below $4.364\,10^{-9}$ at the south and $4.835\,10^{-9}$ at the north. The absolute Bernstein basis sum of a cubic at extrapolation fraction $e$ is $(1+2e)^3$. This bounds every Hilbert-valued angular derivative in the same polynomial by $1.000001$ times its maximum control norm. The calculator charges this factor on all complement wave norms. The same factor raises the old $87.08888$ testing price to less than $87.09$.

## Pointwise perturbation and testing

In the notation of the wave chart use $a_0=W^{3/2}/b$, $c_0=Y/b$, $D=1/(Jb\sqrt W)$, $d=\kappa D$ and $V=(-2\kappa+3JF/W)/W^{3/2}$; here $b=-B_{22}$. The source port is
$$
 s_1-s_0=\Delta c_0 h_\theta-\Delta a_0p,\qquad
 r_1-r_0=\partial_\theta(\Delta c_0p-\Delta d h_\theta)+\Delta Vh .
$$
For example $|\Delta(a_0)_\theta|$ is bounded by $|\Delta a_0|(\frac32|W_\theta|/W+|b_\theta|/b)+a_{0,\max}[\frac32|\Delta(W_\theta/W)|+|\Delta(b_\theta/b)|]$. The formula $D_\theta=-D(b_\theta/b+W_\theta/(2W))$ handles the angular flux. Products containing the perturbation of $\kappa$ are zero off the pulse. Use $W>1.1492$, $|Y|<.178$, $b<1.097$, $w>1.5816$, $|v_\tau|<2.095$, $|v_\theta|<.179$ and $W<3.104$ on that union, from the original 813-cell R540 shell receipt and the explicit coefficient perturbations. The full real-band bounds suffice elsewhere.

The source compares the $R,T$ norms defined in the [instantaneous product estimate](2026-12-07-e68bc6c3-amplitude-instantaneous-material-product.md). The base contributions change by a factor at most $1.000002$, by the log ratios of $A$ and $D$. For the added source, the respective columns below give $T$ and the two terms in $R\le R_0+\kappa_b R_1$, so the large upper bound on $\kappa_b$ never multiplies a full-time price.

| Location and trial | $T$ | $R_0$ | $R_1$ |
|---|---:|---:|---:|
| Old complement, south trial | $.001298$ | $.000367$ | $.000156$ |
| Old complement, north trial | $.002036$ | $.000578$ | $.000208$ |
| Pulse, south trial | $.000455$ | $.033282$ | $.000721$ |
| Pulse, north trial | $.000857$ | $.020932$ | $.000453$ |

Minkowski's inequality permits charging these nonnegative quantities in addition to the old trial defects. For the signed first integral, integrate the angular divergence once. Its change is bounded by the integral of
$$
 |\Delta a_0|\,\|p_L\|\,\|p_R\|
 +|\Delta c_0|(\|(h_L)_\theta\|\|p_R\|+\|p_L\|\|(h_R)_\theta\|)
 +|\Delta d|\|(h_L)_\theta\|\|(h_R)_\theta\|+|\Delta V|\|h_L\|\|h_R\|.
$$
It costs $<.000073238$ per unit time outside and $<.004554$ per unit time on the union. The unperturbed signed first integral costs at most $87.09(1.561)B_L$.

Finally apply the instantaneous material energy test. In the northern error product, separate the pulse-supported terms: their factor $\sup\sqrt A$ is below $.945$ and their inverse-square-root integral below $.176$. The old residual and the complement use the full northern bound $3.67$. All estimates allow every intermediate angular order. The numerical table above uses the unrounded directed entries.

[Full test calculator](2026-12-07-e68bc6c3-amplitude-moderate-wave-test.mjs) · [Directed summary](2026-12-07-e68bc6c3-amplitude-moderate-wave-test-receipt.json)
