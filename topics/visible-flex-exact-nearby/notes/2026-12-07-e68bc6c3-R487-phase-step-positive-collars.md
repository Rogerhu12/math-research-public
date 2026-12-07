# Physical meridional, mixed and tangential Hessians on both positive collars

Treat the actual frozen-profile R517 weak operator and its R528 physical-rotation border at the R516 lock, for the northern compact profile with $h=a=1/256$. Retain every meridional test and material cosines $j=0,\ldots,m$. Write $s$ for time from the corresponding cut into the annulus. The following are upper bounds, in units of $10^{-6}$, for the three orthonormal Hessian entries of the actual phase-bordered Newton correction throughout each closed collar.

| Cut and depth | $m$ | normal-normal | normal-tangential | tangential-tangential |
|---|---:|---:|---:|---:|
| south, $0\le s\le1/16$ | 3 | 2.941 | 2.720 | 2.753 |
| south, $0\le s\le1/16$ | 7 | 4.301 | 3.957 | 3.991 |
| south, $0\le s\le1$ | 3 | 7.319 | 7.015 | 7.039 |
| south, $0\le s\le1$ | 7 | 8.694 | 8.258 | 8.283 |
| north, $0\le s\le1/16$ | 3 | .746 | .457 | .484 |
| north, $0\le s\le1/16$ | 7 | 2.275 | 1.784 | 1.813 |
| north, $0\le s\le2$ | 3 | .806 | .492 | .569 |
| north, $0\le s\le2$ | 7 | 2.275 | 1.784 | 1.813 |

Use the positive diagonal polar reference $d=.225620999$ south or $.143429934$ north from the [whole polar Green comparison](2026-12-07-e68bc6c3-R487-complete-polar-collars-on-the-two-full-projected-steps.md). The present input is the different response with a real phase border and two true raw DN derivatives. That reference and the cutoff estimates on the remote ends enter the proof separately. The radial material slabs have width $1/16$. There are 34 south slabs and 64 north slabs. The southern parameter $\nu_*$ and northern shell direction $\xi$ both vanish on these collars; the northern constant log scale per unit $\delta\eta$ is retained. The actual positive $u$ in the inward collar variable is at least $.9,.75$ respectively.

For physical frequency $n=3j>0$, let $y_j$ be the cosine coordinate, and $p_j$ the inward conormal divided by $d$. Propagate the two real polar characteristic variables $(n y_j\pm p_j)/2$. Divide their kernels by $w(s)^2$ at the evaluation point; changing to $w(t)^2$ at the integration point gives forward decay at rate $n+2u_{\min}$ and backward decay at rate $n-2$. Reflect the forward incoming variable at the outer end using the [true raw cap and trace estimates](2026-12-07-e68bc6c3-R487-transported-particular-traces.md), and at the far end use the material trace bound for $y_j$. The mean obeys a separate inward flux integral at rate $2u_{\min}$. The complete factor for a source slab at least $g$ slabs away, including a whole slab for an intersecting endpoint, is bounded by $n\exp(-g\Delta\lambda)(1-\exp(-\Delta\lambda))/\lambda$, $\Delta=1/16$. The actual angular coefficient matrices, retained projected physical source, $\eta$ column, KW column, and nonconstant-to-mean cap feedback enter these positive integral inequalities. A strictly positive supersolution is checked componentwise, with all raw signs removed only after the Fourier multiplication matrices are formed. The receipt reports the strict residual margin.

The unknown supersolution components bound $\lvert y'_0\rvert/w^2$ and $n\max(n\lvert y_j\rvert,\lvert p_j\rvert,\lvert y'_j\rvert)/w^2$. To retrieve the normal-normal Hessian, use the Codazzi strong reduction of the [negative-band certificate](2026-12-07-e68bc6c3-R487-negative-strong-phase-step.md) with actual polar $\chi$, $F$ and log-radius terms. In particular the $z_\tau$ coefficient after subtracting the Levi-Civita term is $ufX+pV/w^2$, where $X=B_{ss}$, $f=W^{-3/2}$. The finite physical radial matrix $D/d$ equals the identity plus an explicitly bounded error matrix. On each slab verify the componentwise positive inverse comparison for it; its infinity-norm error is below $.9$ in every successful case. No division by $k$ is required. The numerical source encloses the signed negative $C=B_{\theta\theta}$ by forming the inverse of $-C>0$ before bounding the size of $F/C$. An earlier attempt rejected a negative denominator before generating any collar estimates.

The remote end of each finite collar is deliberately estimated from the global trace norm. At south depth $1.5$ the maximum three-component bounds are $16.453\,10^{-6}$ and $19.829\,10^{-6}$; at north depth $4$ they are $13.835\,10^{-6}$ and $104.947\,10^{-6}$. The table does not extend the $10^{-5}$ gate to those latitudes. The first two reported depths in the receipt both bound the entire first slab.

[Closed time and all-angle physical coefficients](2026-12-07-e68bc6c3-R487-profiled-polar-green-coefficients.mjs) · [Finite positive Green comparison and inverse tests](2026-12-07-e68bc6c3-R487-profiled-polar-green-comparison.py) · [Complete short receipt of run 47731460286](2026-12-07-e68bc6c3-R487-phase-step-positive-collars-receipt.json)
