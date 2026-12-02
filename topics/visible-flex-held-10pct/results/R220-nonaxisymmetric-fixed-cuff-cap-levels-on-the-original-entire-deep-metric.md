# R220. A strict nonaxisymmetric refinement from the true flat cuff on the complete fixed deep metric

Use the R212 target 8cbc474e, with its unmodified metric c9ab1417 outside the four material marker disks. Fix the domain once. Put $R=0.295_{\rm binary64}$, $B=6651308478187641903/10^{17}$, $r_i=10^{-5}\exp(-B)$ and
$$
\rho_*=(0.295_{\rm binary64}-0.245_{\rm binary64})r_i/R .
$$
The true fixed cuff radius lies between $2.2023294850975586\times10^{-35}$ and $2.2023294850975589\times10^{-35}$. The active cap domain is $[\rho_*,R]$ on both levels. Its physical metric includes the original microscopic template, all 59 Bernstein logarithmic windows and the original macro profile. The flat disk and its four fixed markings remain in place. The deformations begin at every radius strictly above the true cuff, including the positive-curvature region below $10^{-5}$.

Let $r_0=1.0000000000000003\times10^{-5}$ denote the first binary macro radius and $r_b$ the thirteenth subsequent knot of R209. The following are actual operator-norm comparisons against the one fixed target.

| Region or quantity | Vertical quadratic field | Field with the horizontal cubic correction |
|---|---:|---:|
| One material point on $r_0$ | at least $5.057638346883824\times10^{-12}$ | |
| Entire $[\rho_*,r_0]$ and all angles | at most $5.908809916705825\times10^{-12}$ | at most $2.7327791924340576\times10^{-12}$ |
| Entire $[r_0,r_b]$ | | at most $4.821799526419285\times10^{-9}$ |
| Entire cap, including the finite outer R214 field | | at most $3.829658481075572\times10^{-8}$ |

The first two rows strictly separate the actual uniform defects on the same complete deep domain; no domain or metric changes between levels. The remaining macro region still sets the known whole-cap bound. On the corrected unmarked cap the principal curvatures have absolute value at most 3.1298898378196767 through $r_0$, and at most 1.7269724460817426 on the next thirteen spans. R214 bounds the remaining macro cap by 3.2. The new inner support bound is 1.2312483453535774 and the inner radius bound is 1.2312483467815618.

## Two explicit fields

Use the R209 rotational chart and its thirteen-span join, with R214's c23db53d finite cap beyond it. Write $u=r\cos\theta$, $v=r\sin\theta$ for the material coordinates and let $\kappa$ be the signed original macro constant from the physical geometry. Set $\lambda=7/8$, $(\lambda_x,\lambda_y)=(\lambda,\lambda^{-1})$ and
$$
 \beta_j=\kappa(1-\lambda_j)/2,\qquad a_j=\kappa^2(1-\lambda_j^2)/6 .
$$
Let $S(t)=10t^3-15t^4+6t^5$, extended by its constant end values outside $[0,1]$. On the disk through $r_0$ put $H=S(\log(r/\rho_*)/6)$ with $H=0$ on the cuff and its interior. Set $H=1-S((r-r_0)/(r_b-r_0))$ on $[r_0,r_b]$, then set $H=0$ above $r_b$. The common values and first two derivatives make $H$ a $C^2$ radial function.

Add $H(0,0,\beta_xu^2+\beta_yv^2)$ to the unmarked base immersion on the first level. On the second level also add $H(a_xu^3,a_yv^3,0)$. The two-quadratic heights differ between the material axes for every $\rho_*<r\le r_0$. Both changes vanish with their complete two-jets at the flat cuff and the outer end of their support. The inner radius $r_0$ is an internal representation interface. No zero transverse or angular datum is imposed there. The terminal spatial two-jet remains the R211 finite common jet; the R212 marked metric is realized exactly on the unchanged marker supports.

## Verification

In the rotational region the reference horizontal projection is $(u,v)$, and its height gradient is $-\omega (u,v)$ with $\omega=w(r)/r$. The identities
$$
(-\kappa+2\beta_x)(-\kappa+2\beta_y)=\kappa^2,\qquad
6a_j+(-\kappa+2\beta_j)^2=\kappa^2
$$
cancel all leading tensor entries at $\omega=\kappa$ where $H=1$. For general $\omega$ there, the operator error relative to the physical metric is bounded by
$$
4\max_j|\beta_j|\,|\omega-\kappa|\,r^2+9\max_j|a_j|^2r^4 .
$$
Indeed the horizontal cubic square leaves a nonnegative diagonal remainder, while the residual quadratic form is $-2(\omega-\kappa)(v_0 b^T+b v_0^T)$ with $v_0=(u,v)$ and $b=(\beta_xu,\beta_yv)$. The original Cartesian polar target dominates the Euclidean metric. The vertical-only radial point values on the two reflection axes have absolute defects $r_0^2|(-\omega+2\beta_j)^2-\omega^2|/(1+w^2)$, giving the stated lower witness.

Where $H$ varies along the microscopic/log ramp, use $|H_{\log r}|\le15/48$ and $|H_{\log r,\log r}|\le15/36$. The horizontal derivative change is bounded by $U=\max|a_j|r^2(3+15/48)$ and the height derivative change by $V=\max|\beta_j|r(2+15/48)$. Thus $2U+U^2+2|w|V+V^2$ bounds the relative error. The program binds the original 1,153 signed computational circles, template certificate and complete R193 physical deep proof. It uses that proof on the microscopic region and evaluates the genuine $\omega$ Bernstein coefficient ranges and outward exponential radii separately on all 59 log windows. The short macro interval from the exact $10^{-5}$ cut to $r_0$ uses the original rational macro polynomial. Nothing in this verification replaces the template's native positive curvature by a flat approximation.

The inner curvature follows from the Cartesian Hessian of $H(\beta_xu^2+\beta_yv^2)$, bounded by $\max|\beta_j|(2+5(15/48)+15/36)$ (the product rule gives $2+4d_1+\max(d_2+d_1,d_1)\le2+5d_1+d_2$), the original rotational Hessian bound, and the bounded horizontal first/second derivatives. The horizontal differential has least singular value at least $1-U$. On the thirteen joining spans the quadratic and cubic additions are exact radial polynomials times laboratory modes 0, 1, 2 and 3. The verifier adds them to the original signed Hermite coefficients before bounding the two polar gradients and three polar Hessian components on each span. Outside the join the c23db53d field is unchanged.

Run `scripts/resume_980f70e5/fixed_cuff_modes.py` against the R214 cap and its full physical certificate, the R205 core base, R209 core proof, original keep field/geometry, and R193 `continuous.json`, `circles/computational-circles.npz` and original template `true-integrals/certificate.json`. The circles are in artifact 15605992383 and hash to 281eb036940f17c8c03913820557958d93e51afefab38a088db34a3dc55b2bce. The verifier and its generated report hash to d64571827896dba2637bee2fa94740c8f4973ba07f4451b63e611a7d58cd023b and 64a7963fc865c61be43706f10785778fa9cc943f3be0e9ae2d1c10de0ea5efb1. This proves a finite fixed-domain refinement. It does not give convergence of the complete closed family.
