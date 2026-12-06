# Exact meridional elimination on the directly certified full material strip

Take the R497 final scalar and its two genuine caps, set the auxiliary multiplier to zero at this same field, and use R501's self-adjoint type-fixed Gauss Jacobian. Keep the common low knots $h_b\le(4000+12000\cdot46)^{-1}$ for $|j|\le46$ and include them in every higher-mode grid as in R496. Actual conormal-to-raw conversion at the mouths is included after zero-nodal elimination. The [full physical 11,906-cell receipt](2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json) gives on the physical boundary $|\Im(3\theta)|=.017$
$$
 d=\Re D>.1005324265,\qquad |D|/\sqrt{\Re D}<1.780000544,\qquad
 |S|/\sqrt{\Re D}<.435415165
$$
for $D=-B_{\theta\theta}/W^{3/2}$, $S$ its mixed coefficient up to sign. The entries are the same actual frozen scalar and include the complete angular coefficients of the time models. Harmonic positivity propagates the first inequality to the entire strip. The perspectives $|z|^2/x$ are convex in $(\Re z,\Im z,x)$ for $x>0$, so their composition with harmonic components is subharmonic. Applying the strip maximum principle to $z=D,S$ and $x=\Re D$ propagates the other two bounds as well. In particular $D_{\max}<1.780000544^2$ and $S_{\max}<1.780000544\cdot.435415165$.

Let $G_{\max}$ bound the absolute corrected angular diagonal and $V_{\max}$ the conformal potential, on the same outer strip. From the R496 full coefficient bounds take
$$
 G_{\max}=(8.152+2.7927\,10^{-8}/.24325)/.56890^{3/2},\quad
 V_{\max}=(19.086+3\cdot2.966\cdot2.7927\,10^{-8}/.56890)/.56890^{3/2}.
$$
Put $h=1/12000$ for the relative tangential and value bound on completely zero-nodal fields. Their true complex radial form relative to $\int\Re D\,|y_\tau|^2$ is coercive by
$$
 c=1-\{2h S_{\max}+h^2(G_{\max}+V_{\max})\}/d>.99871072 .
$$
Thus in unweighted meridional derivative norm the full complex lower bound is $>.1004028124$ and its inverse costs $<9.95989$ on this strip. For a free nodal trial the weighted mixed-block coefficients are
$$
 c_\tau=1.780000544+h S_{\max}/\sqrt d,\quad
 c_\theta=.435415165+h G_{\max}/\sqrt d,\quad c_0=h V_{\max}/\sqrt d.
$$
Set $M=(c_\tau^2+c_\theta^2+c_0^2)/c$. The complete angular norm from a zero-nodal **derivative-dual** source to the nodal field output is $\sqrt{M/(cd)}<5.79142$. This controls the same entire meridional function space that was eliminated in R496.

For the other mixed block use the strong open-cell identity of R496. Its angular cutoff-coefficient derivative costs at most $3(2.7927\,10^{-8})/[.24325\cdot.56890^{3/2}(.017-.016999)]$ by the Cauchy estimate. The entire common-low coefficient from $H^1$ to the zero-nodal source is $<.001610883$ on $|\Im(3\theta)|=.016999$, including both turns. Their product before separated-mode decay is $<.009329298$. The bare symmetric complex matrix has operator norm at most $\max(D_{\max},G_{\max})+S_{\max}$ by the row and column sums. Its value term on the high argument pays $V_{\max}/[3(n+1)]$. The appropriate decay is
$$
 e^{-s(n+1-46)}\sqrt{1+e^{-4\cdot46s}},
$$
at $s=.017$ for the bare form and $.016999$ for the exact zero-nodal correction. The opposite translations give the other direction. At the physical polar boundary use $s=.05$, since $1.01e^{.05}<1.065<1.10$. The earlier rational full-cap bounds on the wider strips permit multiplication on the translated $H^{\pm1/2}$ spaces with the retained $1.01$ reserve and multiplier cost eight. The full raw translated cap norm is bounded by the larger of $.227(1+8\cdot.046951)+8\cdot.031717$ and $.144(1+8\cdot5.596)+8\cdot2.405$. Use the joint trace square $1.000016$. No polar symmetry is assumed for these raw graphs.

| Last excluded index $n$ | Complete weak head–tail bound | With one angular loss | Product |
|---:|---:|---:|---:|
| 497 | $.009313758$ | $13.92407$ | $.129686$ |
| 781 | $.000074493$ | $.174835$ | $.000013024$ |
| 978 | $.000002615641$ | $.007684753$ | $2.010056\,10^{-8}$ |
| 1119 | $2.379757\,10^{-7}$ | $.000799837$ | $1.903415\,10^{-10}$ |
| 1574 | $1.040354\,10^{-10}$ | $4.916710\,10^{-7}$ | $5.115115\,10^{-17}$ |
| 2048 | $3.292974\,10^{-14}$ | $2.024520\,10^{-10}$ | $6.666690\,10^{-24}$ |
| 4096 | $2.495242\,10^{-29}$ | $3.067151\,10^{-25}$ | $6.843\,10^{-49}$ |

Here the high side consists of every $|j|>n$ in the $\cos(3j\theta)$ indexing. The single-loss multiplier is decreasing beyond the stated cutoff after including the exponential. These bounds quantify the coupling in either direction even if that high spectrum is resonant. They still need a compatible high inverse and control of the finite intermediate nodal band. The two lower-angle directed inertia calculations use a different stated grid and keep their own radial and angular response bounds. [R496 radial and nodal spaces](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) · [Full analytic raw caps](2026-12-06-e68bc6c3-R487-low-schur-rational-polar-strip.md) · [Directed prices](2026-12-06-e68bc6c3-R487-low-schur-correlated-radial-feedback.mjs) · [Receipt](2026-12-06-e68bc6c3-R487-low-schur-correlated-radial-feedback-receipt.json)
