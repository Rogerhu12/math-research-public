# Complete material Gauss error at the two simultaneous locks

For the two points selected in [R540](../results/R540-two-moderate-physical-shells-lock-the-rotation-and-signed-phase-of-the-full-traces.md), take the full material $H^1(d\tau\,d\theta/(2\pi))$ dual with the two true R484 cut fluxes in the fixed R512 normalization and the two gauge rows. The strong body in the last two columns is $F/W^{3/2}$ and includes all angular modes. The strong bounds refer to the annulus between the two genuine filled caps.

| Candidate | Complete weak residual | Strong body on the support union | Strong body outside |
|---|---:|---:|---:|
| $m=3$ | $6.588\,10^{-10}$ | $3.032\,10^{-7}$ | $4.017\,10^{-8}$ |
| $m=7$ | $8.773\,10^{-10}$ | $4.946\,10^{-7}$ | $4.017\,10^{-8}$ |

In the interiors of the filled small caps the physical Gauss equation holds. Their slopes enter the full weak residual at the two cuts. The cap inputs and both gauge locations are unchanged along the shell rectangle.

## Variation in the entire material angle

Set $E=w^2W^{-3/2}F$, $K=k/w^2$, $p=v_\tau$, $a=v_\theta$, $X=B_{ss}$, $M=B_{s\theta}$, $C=B_{\theta\theta}$. Starting at $v_b+q_m,g_b$, follow the segment with logarithmic metric velocity $\Gamma$ and scalar velocity $\Gamma A$, $A=a_m(\theta)$. All coefficients in the following identity are evaluated at the current point of this segment:
\[
 \dot E=\alpha\Gamma_{\tau\tau}+\beta\Gamma_\tau+G\Gamma,\qquad \alpha=(W+AC)/W^{3/2},
\]
\[
 \beta=W^{-3/2}\{(Au+p)(X-C)-2M(A_\theta-a)+2KpA+3FpA/W\},
\]
\[
 G=W^{-3/2}\{XA_{\theta\theta}+2MuA_\theta+
 w^2[-2C(X+1)-2X(C+1)+4M^2+2KW-KW_\Gamma+F(2-3W_\Gamma/(2W))]\},
\quad W_\Gamma=2A-2A_\theta a/w^2+2(2v-W).
\]
Indeed the metric contributes $\dot k=-\Gamma_{\tau\tau}$ and $\dot u=\Gamma_\tau$. Differentiate $F=XC-M^2-KW$ and its full normalization; this also retains terms proportional to the nonzero original $F$. For the radial derivative of $\alpha$ use
\[
  C_\tau=(p_{\theta\theta}-kp+uv_{\tau\tau})/w^2-2u(C+1),\qquad
  W_\tau=2p-2(pv_{\tau\tau}+a p_\theta)/w^2+2u(p^2+a^2)/w^2 .
\]
All derivatives are piecewise classical, with continuous first-order traces. No internal jump enters the single integration by parts in $\Gamma_{\tau\tau}$.

The observer covers the entire support union of length $.01708984375$ with 813 closed radial intervals split at every scalar node and 512 closed angular intervals. It evaluates the true dyadic polynomial $A$ and its first two derivatives on the same angular cell as $C,W$. Inverting the exact Möbius map at its center and adding the angular derivative fee $j\pi/(N\inf(dy/d(3\theta)))$ encloses each entire cosine or sine. Both directions act throughout their finite rectangle. On this union the common bounds are $w>1.58162499$, $W>1.1492124$, $|X|<.038912$, $|C|<1.095497$, $|M|<.177081$, $|v|<1.550698$, $|p|<2.093929$, $|a|<.177458$.

| Candidate | $\sup|\alpha|$ | $\sup|\beta|$ | $\sup|\beta-\alpha_\tau|$ | $\sup|G|$ |
|---|---:|---:|---:|---:|
| $m=3$ | $.146218$ | $1.245978$ | $1.603547$ | $2.521089$ |
| $m=7$ | $.145451$ | $1.245833$ | $1.603236$ | $2.522983$ |

For either shell Jensen's inequality gives $\|d'\|_2^2\le4h^3\ell^3/3$, $\|d'\|_1\le2h^2\ell^2$ and $\|d\|_1\le2h^3\ell^3$. The material trace $\sup_\tau\|y(\tau)\|_2\le1.000000001\|y\|_{H^1}$ holds on this length-$11.97$ annulus, with the lower time length bound used in R536. Equivalently the squared evaluation norm for $-\partial_\tau^2+1$ with natural endpoint conditions is bounded by $\coth(T)$ at any point. One integration by parts and the selected parameter bounds now price the support contribution by
\[
  \|\alpha\|_\infty\|\Gamma_\tau\|_2+
 1.000000001\{\|\beta-\alpha_\tau\|_\infty\|\Gamma_\tau\|_1+
  \|G\|_\infty\|\Gamma\|_1\}.
\]
The actual maxima before rounding give $3.56333\,10^{-10}$ and $5.84928\,10^{-10}$. Pointwise the increments of $E$ are at most $7.51055\,10^{-7}$ and $1.229757\,10^{-6}$. [Complete support observer](r508_physical_material_integral/moderate_shell_residual.py) · [Directed receipts](2026-12-07-e68bc6c3-R540-moderate-shell-prices.json)

## Original field and two filled polar caps

At zero shell amplitude the weak proof for R536 applies to $v_b+q_m,g_b$. Each occurrence of the old shell amplitude in its triangle and quadratic budgets is an absolute upper bound multiplying a nonnegative price. Taking amplitude zero there gives bounds no larger than $3.023725\,10^{-10}$ and $2.922868\,10^{-10}$, including the full angular complementary tests, both gauge rows and the true small-cap slopes. These are upper bounds on the explicit proof formulas at zero, so they do not use the closeness of two residual values at different locks. The shell support is interior and leaves all four boundary and gauge evaluations fixed. Adding the support increments gives the first column. [R536 complete angular estimate](2026-12-07-e68bc6c3-R536-complete-angular-forcing.md)

For the strong price use the whole-annulus R497 bound $|F_b|<1.884827861\,10^{-9}$. Write $H=1.0061\,10^{-9}$ for a common bound on each orthonormal Hessian component of $q_m$. The change of $W$ from $v_b$ to $v_b+q_m$ is less than $7.014\,10^{-11}$ by the R536 physical first-derivative bounds and $|p_b|/w_b<1.512$, $|a_b|/w_b<.513$. With the original real $|K|<2.477$ the determinant identity adds at most
\[
     (|X_b|+|C_b|+2|M_b|)H+2H^2+2.477(7.014\,10^{-11})
\]
to $|F_b|$. Use $|X_b|<8.152$, $|C_b|<7.525$, $|M_b|<1.141$, $W>.631$ outside the support. Inside, the sharper common rows above enclose the base and the changed fields. There $|F(v_b+q_m,g_b)|/W^{3/2}<2.887\,10^{-9}$. Use $w_b<1.5928$ there and divide the *new* complete $E$ bound by $1.58162499^2$ to get the last two columns. These bounds also apply in $C_\tau L^2_\theta$ after any orthogonal angular projection. [Original full physical residual](../results/R497-a-continuous-complete-angular-residual-for-the-final-physical-scalar.md)
