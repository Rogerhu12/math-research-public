# The signed source on the actual low material grid after exact meridional elimination

Fix the terminal 7232-node degree-96 scalar **27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203**, its two actual cuts and its original nonconstant annular field. Let $m=3$ or $7$. Use the physical low nodal grid in run 47676467939, with density $2600$ between $4.65$ and $6.60$ and $1450$ elsewhere. The result applies either to the actual angular Galerkin problem of that run, retaining every radial mode, or to the low tests on a full angular Schur where higher radial grids include all these low knots and also have their own maximal width $(4000+12000|j|)^{-1}$. Normalize physical angular measure to one. Both cuts and the physical anchor are common nodes.

For the genuine R499 scalar differential at this base, the change from the *signed bare Gauss and polar source* on either low space to its exactly meridionally reduced value has the following prices. They also cover the R501 first normalization, where the Gauss drift cancels.

| Actual angular tests | Gauss meridional correction | Additional bare plus reduced frozen KW force at the stored multiplier | Total extra over certified signed bare Gauss and polar moments |
| --- | ---: | ---: | ---: |
| $j\le3$ | $<4.539\,10^{-12}$ | $<6.384\,10^{-12}$ | $<1.093\,10^{-11}$ |
| $j\le7$ | $<8.243\,10^{-12}$ | $<6.387\,10^{-12}$ | $<1.463\,10^{-11}$ |

The Gauss column alone applies if the auxiliary variable is initially set to zero. These inequalities bound the change in the material $H^1$ dual of the nodal tests. They do not add the residuals of the gauge or transported phase. They contain the full continuum between the meridional nodes and remain valid even if all omitted angular modes are present in the eliminated meridional space.

**The realized grids.** In any of the finitely many subranges the actual knot formula is $l+(r-l)j/n$ with $n=\lceil(r-l)d\rceil$, $d=1450$ or $2600$, and all coordinates below $12$. Its binary64 operations differ from the exact affine knots by less than $10^{-13}$; the upward width error caused by the rounded product before the ceiling is below $10^{-14}$. These follow from the four elementary operations with relative unit roundoff less than $2^{-52}$ and $|j/n|\le1$. Thus every actual low step is less than $1/1449$. For the radial zero-nodal space $Z$, set $\beta=1/(1449\pi)$ and $\alpha=3m\beta$. The interval Poincaré inequalities imply $\|y\|\le\beta\|y_\tau\|$ and $\|y_\theta\|\le\alpha\|y_\tau\|$. For any additional high frequencies their own finer grids give even smaller constants.

Let $f=w^2F/W^{3/2}$ and use the symmetric type-fixed real form of R496 for the moment. Write $D=-B_{\theta\theta}/W^{3/2}$, $s=-B_{s\theta}/B_{\theta\theta}$ and let $z=.38823342$, $W_0=.63157593$. The coefficient of the remaining angular square is at most
$$
 G_0=9.582/(z\sqrt{W_0})+(1.885\,10^{-9})/(zW_0^{3/2}),
$$
by the exact principal determinant $KW+(1-\chi)F$. The absolute conformal potential is at most $V=(19.086+3\cdot2.966(1.885\,10^{-9})/W_0)/W_0^{3/2}$. The full scalar form on $Z$ costs at most $2.452\,10^{-6}\beta\sqrt{1+\alpha^2+\beta^2}$ beyond the symmetric form from the true R499 drift and the actual frozen-KW derivative. This is the bound on the non-gradient test term. Consequently its real coercivity constant is at least
$$
 \frac{z}{7.000362^{3/2}}\big(1-\alpha(1.140087)/z\big)^2-
 G_0\alpha^2-V\beta^2-2.452\,10^{-6}\beta\sqrt{1+\alpha^2+\beta^2}.
$$
This gives $a_3>.02059508$, $a_7>.01973417$.

**The low output after solving all zero-nodal equations.** A low nodal test $x$ is affine in material time on every common panel. Since $y\in Z$ vanishes there at both ends in **every** Fourier coefficient, the jumps in $x_\tau$ make zero boundary terms after integration by parts. On the interior the strong panel identity for the symmetric form is the R496 common-knot identity, with $x_{\tau\tau}=0$. It gives $\|L x\|_{L^2}\le C_m\|x\|_{H^1}$ (sum in squares over the open panels) with $C_3<254.564$, $C_7<443.029$. The indicated integer kernel uses $\|x_{\tau\theta}\|\le3m\|x_\tau\|$, $\|x_{\theta\theta}\|\le3m\|x_\theta\|$, $|\partial_\theta(\chi F/(W^{3/2}B_{\theta\theta}))|<2.451\,10^{-6}$, and the actual R496 principal and potential prices; it uses $2|K|<19.164$ for the intrinsic and $2|k|<19.086$ for the conformal potential. The nonsymmetric remainder with trial $y$ and test $x$ has norm at most $2.452\,10^{-6}\sqrt{1+\alpha^2+\beta^2}$ in $\|y_\tau\|\|x\|_{H^1}$. Thus the mixed norms $C_{NZ}\le\beta C_m+2.452\,10^{-6}\sqrt{1+\alpha^2+\beta^2}$ are less than $.055924,.097325$.

R497 on the actual whole annulus gives $\|f\|_{L^2}<7.608\,10^{-9}$. Therefore $\|f_Z\|\le\beta\|f\|$, and the low feedback costs at most $C_{NZ}\beta\|f\|/a_m$. The raw polar pair acts only at the cuts, hence its restriction to $Z$ vanishes exactly, whatever its sign. Treat the finite frozen source at the stored auxiliary multiplier by the same estimate and also add its bare norm: its $L^2$ bound is $\sqrt{12}(42.218)(4.362\,10^{-14})$. These are the prices in the table; all existing signed polar and area signs pass to the exact reduced equations without a separate absolute polar fee.

[Real material operator](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) · [Normalized equation](../results/R499-a-nonlinear-normalization-with-the-exact-type-fixed-principal-symbol.md) · [Self-adjoint output version](../results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) · [Physical full forcing](2026-12-06-e68bc6c3-R497-complete-physical-forcing-norms.md) · [Signed moment and polar convention](2026-12-06-e68bc6c3-R487-low-schur-signed-material-forcing.md) · [Directed grid calculation](2026-12-06-e68bc6c3-R487-low-schur-actual-head-forcing.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-actual-head-forcing-receipt.json)
