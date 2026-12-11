# R1980. A curvature interval along each material ray of the balanced shoulder

Fix the R1808 metric and a R1976 circle flow on the real shoulder. All tensors below use the original marked coordinates. Write the metric as $(E,F,G)$, $D=EG-F^2$, and $\Delta=KD$. Let $f=Q_x\circ Q^{-1}$, $J=Q_\theta>0$, $u=-n>0$, and $m=fu$. For a desired principal curvature bound $c>0$ set
$$
S=E+2Ff+Gf^2,\qquad Y=D(c+K/c),\qquad d_*=Y^2-4SG\Delta .
$$
When $|K|\le c^2$, the allowed pointwise interval for $u$ is empty if $d_*<0$, and otherwise has endpoints
$$
u_-={|Y-\sqrt{d_*}|\over2S},\qquad u_+={Y+\sqrt{d_*}\over2S}.
$$
Only positive $u$ are admissible. Indeed, the two real principal curvatures have product $K$ and both lie in $[-c,c]$ precisely when $|K|\le c^2$ and their trace has absolute value at most $c+K/c$. Substituting $h=(\Delta+m^2)/n$ gives $|Su^2+G\Delta|\le Yu$, whose two quadratic inequalities give the interval. A violation of $|K|\le c^2$ already precludes the bound.

Along a labelled ray let $I$ be the R1976 integral, $w=J^2 e^{-2I}$, and
$$H(x)=\int_0^x2\Gamma^x_{qq}\Delta\,w\,ds.$$
The prescribed waist magnitude $p=-n_w$ gives $w u^2=p^2-H$. Thus on the **entire** ray the curvature constraints are the intersection
$$\sup_x(H+w u_-^2)\ \le\ p^2\ \le\ \inf_x(H+w u_+^2),\qquad p^2>\max_x H.$$
This criterion is exact for the Gauss and first-Codazzi tensor. The remaining Codazzi equation and the cap conormal are independent requirements for an immersion. A waist tangent heading of speed $p/v_w$, $v_w=|(X_q)_{xy}(0,\theta)|$, must also integrate to $2\pi$ and close its physical curve. In the half-turn symmetric case intersect the heading intervals at $\theta$ and $\theta+\pi$ and impose the waist curvature bound $p/v_w\le v_w/.33143$ used in the run.

### Four finite calculations on the actual endpoint data

For endpoint tensors labelled $0,1$, put $f_i=-m_i/n_i$ and take
$$f=(1-\lambda)f_0+\lambda f_1,\qquad \lambda={t(n_1/n_0)^\rho\over 1-t+t(n_1/n_0)^\rho}.$$
Both tensor coefficients are strictly negative by R1972. At $\rho=1$ this is exactly the direction of the affine interpolation of the two angular rows, evaluated at the current material position. The imposed waist heading speed is the affine endpoint value at every phase. The run used $c=3.014$, integrated both complete radial endpoint shoulders via their central symmetry, and screened the pulled-back interval at 120/240 radial steps, 256/512 material angles and 25/49 cosine phases. The following fine-grid minima are in units of waist heading speed after the half-turn intersection and waist cut.

| $\rho$ | Upper minus lower | Prescribed minus lower | Upper minus prescribed |
|---:|---:|---:|---:|
| 0 | .00693094 | −.29449109 | −.75032689 |
| .5 | .00693094 | −.04664195 | −.07801305 |
| 1 | .00693094 | .00018145 | .00674949 |
| 2 | .00693094 | −.32216553 | .00674949 |

The $\rho=1$ direction preserves the sampled curvature interval **with the actual waist** on both grids. Its coarse lower and upper margins were .00018144 and .00674949. The minimum discriminant was .03742918, and the least sampled angular flow derivative was .00286630. The endpoint squared-curvature transport discrepancies, scaled by $10^{-5}+n_i^2$, were at most $2.90\,10^{-7}$ and $8.60\,10^{-7}$ on the fine grid. The run did not enclose the continuous extrema or separately certify $|K|\le c^2$ throughout; the table concerns its measured interval tests. Positive width alone says nothing about the prescribed waist. No tube bound for a developed physical intermediate surface follows from these tests.

Reproduction uses [run 48844833183](https://github.com/Rogerhu12/math-research-public/actions/runs/48844833183) and the workflow `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at `5f45f2c1c4a5565fe314ad23b562ad1e5dbad07c`. The out-of-tree ZIP SHA256 values, in table order, are `47c0824be1b2c56651aaef4a169413bd1a6f20f5abe56b9c278d0a60f25f3601`, `f7daa6d019b83493eb9fa08cdcc88be292e758b7a1907821c7a377c408f40e0f`, `3d09393a137169511e3149d2f71d40aa8feb7a5514deff590187361bcb92375d`, and `4b7cd6739242bb4488934b8bd466e84f6e872df06ab1253344f51189f97e992f`.
