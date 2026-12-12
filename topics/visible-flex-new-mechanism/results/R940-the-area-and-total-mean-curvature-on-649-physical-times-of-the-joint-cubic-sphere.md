# The complete integral profiles of two physical sphere motions

We evaluated the actual eighteenth-degree motion and the motion using piecewise cubics on 54 intervals of half the physical time. The latter uses four **positions** of the former at fractions \(0,1/3,2/3,1\) in each physical-time interval, then adds its saved not-a-knot Cartesian spline. The position increment at the initial time is retained. The other half of each movie follows by the quarter-turn exchange of the two vertical mirrors. The frozen target is the same tensor used by the physical position code.

| Quantity on 649 physical times | Eighteenth degree | Joint cubic |
|---|---:|---:|
| Initial area | 23.54864609832 | 23.54882266054 |
| Area range | 23.54850634732 to 23.54926292113 | 23.54858529920 to 23.54901372368 |
| Total mean curvature range | 18.10615438908 to 18.10746800908 | 18.10609213174 to 18.10746460321 |
| Either vertical mirror perimeter range | 9.16691304375 to 9.16799941863 | 9.16697758623 to 9.16803397816 |
| Horizontal mirror perimeter range | 6.29086920268 to 6.29128944193 | 6.29090627013 to 6.29130590695 |
| Registered eigenvalue range on these grids | .9994789080 to 1.0005193446 | .9996418528 to 1.0003558748 |
| Area price in ppm | 16.0638991 | 9.0965248 |

The area price is \((A_{\max}-A_{\min})/(A_{\max}+A_{\min})\). A relative eigenvalue error \(\varepsilon\) against any common metric requires this quantity to be at most \(\varepsilon\), including after independent material re-registration. These prices use numerical quadrature. Rigorous enclosures of two actual physical areas would certify the corresponding lower bound.

## Simultaneous area and total mean-curvature correction

For a homothety \(d\) and an additive outward normal offset \(z\) on the positive parallel branch, the corrected integrals are \(d^2 A+2dzM+4\pi z^2\) and \(dM+4\pi z\). Here \(M\) is the integral of half the trace of the shape operator. At every sampled time we used the positive solution
\[
 d^2=\frac{A_0-M_0^2/(4\pi)}{A-M^2/(4\pi)},\qquad z=\frac{M_0-dM}{4\pi}.
\]
For the actual registered metric \(G\), physical second form \(b\), and Gaussian curvature \(K\), the corrected form is exactly
\[
 (d^2-z^2 K)G+(2dz+z^2\operatorname{tr}_G b)b.
\]
The field calculation therefore assesses the actual physical change, including its directional strain.

| Fine-grid values | Eighteenth degree | Joint cubic |
|---|---:|---:|
| Positive scale \(d\) | .9997200654 to 1.0004133902 | .9999469921 to 1.0007173933 |
| Additive normal offset \(z\) | −.00054401991 to .00035799765 | −.00093544212 to .00006806324 |
| Eigenvalues after both corrections | .9967234736 to 1.0046905162 | .9949687366 to 1.0078342373 |

The cubic reduces the area variation. Forcing both integral corrections through these two physical parameters increases its largest sampled error against the frozen tensor to about 7,834 ppm. A correction that takes advantage of position-dependent normal responses may distribute this cost differently. Applying the [five-integral calibration](R940-a-physical-change-on-six-planar-vertices-and-twelve-cylindrical-edges-gives-a-common-flat-neighborhood-throughout-a-closed-thick-motion.md) on the same time samples, including reflection before fitting the unequal initial vertical periods, gives a smallest initial triple of half-widths \((.00011746473,.00007970263,0)\) for the cubic. Its best inherited diameter allowance using the *assumed* unmodified radius .298832 is 2.98087972. Inherited global tube bounds for a physically different movie still require that movie's own lower radius.

The fine level used Gauss quadrature of order 7 on each of the 53 radial spans and composite Simpson quadrature on 240 intervals in the angular quadrant. A separate level used order 4 and 120 angular intervals. Their cubic area ranges were [23.54859075737, 23.54901923442] and [23.54858529920, 23.54901372368]. Both used six subdivisions on every physical-time interval in the half-movie. The archive contains both complete time tables, including the per-time physical corrections and metric prices. Run 48981513858, job 150655239398, artifact 16620757427, ZIP SHA-256 83bf1a74bcda3b858c572d53b4334ac548dbd7c7133f1a327c5cc7664666bd18. The original [610 ppm proof](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md) applies to its own eighteenth-degree object.

## Uniform polynomial prices on the whole time interval

This part uses only the proved 610 ppm bounds on the eighteenth-degree movie. Fix the full reference metric \(W\) and write \(D=\det W\), \(n=X_1\times X_2\), \(s=|n|^2/D-1\) in an oriented chart. The two principal relative stretches of the metric lie between \(1-e\) and \(1+e\). Consequently \(|s|\le\eta=2e+e^2\). For outward-positive mean curvature use
\[
 Q=-\bigl(G_{22}n\cdot X_{11}-2G_{12}n\cdot X_{12}
                       +G_{11}n\cdot X_{22}\bigr)
\]
with \(n\) outward. Thus \(2M=\int Q/|n|^2\,dx\). Define
\[
 A_k=\int \sqrt D\sum_{j=0}^k {1/2\choose j}s^j\,dx,\qquad
 M_k=\frac12\int \frac{Q}{D}\sum_{j=0}^k(-s)^j\,dx .
\]
The formulas agree on overlaps, with the oriented density and a fixed partition of unity if necessary. At a polar coordinate singularity one can work in a regular chart or use the normalized polar derivatives and their area factor. The finite Taylor remainder gives, uniformly in time,
\[
 |A-A_k|\le A_W\,|{1/2\choose k+1}|\frac{\eta^{k+1}}{(1-\eta)^{k+1/2}},
 \qquad |M-M_k|\le (A/r)\eta^{k+1}.
\]
For the second estimate the remainder is precisely the signed mean-curvature density multiplied by \((-s)^{k+1}\). Both principal curvatures have absolute value at most \(1/r\).

If the Cartesian position is a polynomial of degree \(m\) in physical time, these two approximants are time polynomials of degrees at most \(4mk\) and \((5+4k)m\). All their coefficients are integrals against fixed spatial weights. This follows because \(|n|^2\) and \(Q\) have respective degrees at most \(4m\) and \(5m\). It applies separately on cubic physical-time spans as well. Those coefficients can be recovered from fixed weighted spatial quadrature with outward rounding and then bounded by time subdivision in Bernstein form. The uniform remainder qualification uses the particular movie's own spectrum and curvature bounds.

For the certified eighteenth-degree movie choose \(e=.000610,\ r=.298832,\ D_0<2.98824\). Its three mirrors imply central symmetry, hence its initial surface lies in the ball of radius \(D_0/2\). The two-sided open tube of radius \(r\) lies in the ball of radius \(D_0/2+r\) and its volume is \(2rA_0+8\pi r^3/3\), by the normal-coordinate Jacobian and Gauss–Bonnet (or integration to \(r'<r\) followed by a limit). Thus \(A_0<40.022\), \(A_W\le A_0/(1-e)\) and \(A_t\le(1+e)A_W\). At order \(k=3\) the entire real time interval has errors below \(3.49\cdot10^{-12}\) in area and \(2.98\cdot10^{-10}\) in total mean curvature. At \(k=4\) the bounds are \(2.99\cdot10^{-15}\) and \(3.64\cdot10^{-13}\). These are rigorous bounds on the truncation of the integral functionals. Numerical error in computing the finitely many spatial integrals remains to be budgeted. An intrinsic consequence is that the actual area oscillation differs from the oscillation of this time polynomial by at most twice the stated area bound.

## A directed initial disk and a spatially varying physical response

On the actual joint cubic at its initial time, Gauss order 6 and Arb bounds on the complete space, including the polar strip, give
\[
 A_0\in [23.548822658\ \mathord\pm8.98\,10^{-10}],\qquad
 M_0\in [18.107326\ \mathord\pm6.35\,10^{-7}].
\]
All 240 angular panels and 53 radial spans were covered, with 24,343 accepted leaves. Run 48982901058, job 150659665250, artifact 16621286670, ZIP SHA-256 42ef4abc0cf9ebbf120d96f4386843c9be9ec3c68ac492f28501de0870d9c7e8.

We also changed the actual maps in space. Take the odd vertical coordinate change \((x,y,z)\mapsto (x,y,z+\eta f(z))\), followed by a positive common scale \(d\). In the old orthonormal tangent metric set \(v=\nabla_\Sigma z,\ t=|v|^2,\ \beta=b(v,v),\ k=1+\eta f'(z),\ D=1+(k^2-1)t\). Before the final scale,
\[
 A_\eta=\int\sqrt D\,dA,\qquad
 2M_\eta=\int\left[k\operatorname{tr} S-
        \frac{k(k^2-1)}D\beta-\frac{\eta f''(z)N_z t}{D}\right]dA.
\]
Indeed \(G_\eta=G+(k^2-1)dz^2\), the linear part of the spatial map acts by \(\operatorname{diag}(1,1,k)\), and its second derivative adds the one normal-form correction proportional to \(f''N_z\,dz^2\). Apply the rank-one inverse formula to \(G_\eta\). Choose \(d=\sqrt{A_0/A_\eta}\) and solve the remaining scalar equation \(dM_\eta=M_0\). The six odd profiles have derivatives \(\cos(jz/.6)/(1+(j/.6)^2)\), \(0\le j\le5\), and zero value at zero. At each time their coefficients are the gradient of the remaining scalar at zero, divided by its squared Euclidean norm. This specifies a position-dependent physical map with no choice of a privileged time sample. An exact integral implementation would still need nonvanishing response and a small root over the entire time interval.

| Fine-grid quantity | Eighteenth degree | Joint cubic |
|---|---:|---:|
| Absolute value of zero-response gradient norm | .823695 to .854142 | .823261 to .854145 |
| New registered eigenvalue range | .99876201 to 1.00167909 | .99868445 to 1.00248612 |
| Lowest global monotone map slope bound, including scale, over tested times | .99880092 | .99792785 |
| Largest absolute total mean-curvature residual in this quadrature | \(2.95\,10^{-13}\) | \(2.88\,10^{-13}\) |

For the cubic the new peak is about 2,486 ppm, compared with 7,834 ppm for the global parallel change and 356 ppm for the unmodified sampled position. At both independent spatial levels, the smallest cubic area occurs at fraction \(1/6\) of physical-time interval 47 and the largest at \(4/6\) of interval 39, numbering intervals from zero. The corresponding eighteenth-degree clocks are \(3/6\) of interval 44 and \(2/6\) of interval 29. The positive slope bounds here come from the cosine coefficient sums on all real heights at each tested time. The strict all-time tube of the unmodified original motion is a different geometric statement. Run 48984098966, job 150663466132, artifact 16621801027, ZIP SHA-256 1f1958b962708fa355927918a64742f1cbee064a901d97e6b7be5e3ea89aab47.