# Nonlinear Gauss solutions crossing the two actual turning circles

At the locked R607 metric let $t_e$ be either true turning time. There is a real scalar $v_e$ on the closed cylinder $|t-t_e|\le10^{-5}$ with exactly the R607 scalar height and radial derivative at $t_e$, solving $XC-M^2-KW=0$ pointwise on the **two sides and the circle itself**. The scalar and its two radial derivatives are angularly holomorphic on physical width .00114. These bounds on $v_e-v_A$ hold on that whole complex strip, using the original physical frame.

| Circle | Height | Each orthonormal first derivative | $H_{ss}$ | $H_{s\theta}$ | $H_{\theta\theta}$ |
|---|---:|---:|---:|---:|---:|
| South | $1.500\,10^{-8}$ | $4.712\,10^{-9}$ | .000044497 | .000027653 | .000055406 |
| North | $8.187\,10^{-9}$ | $2.573\,10^{-9}$ | .000019565 | .000019834 | .000039765 |

The two extra first-derivative slots divided by $w$ cost these same gradient bounds divided by .993. In particular all eight slots remain within .000055406 of the original data on either side. These are two separate Cauchy solutions, each constructed around its own actual circle; gluing both to a common middle solution, the polar receivers and the original grip and lock constraints remains a global problem.

**Closed system and input.** Use $k=u'=-w^2K,\ c=m/q,\ d=1/q,\ D=2d$, as in the [exact curvature and scalar reconstruction](2026-12-10-e68bc6c3-R634-curvature-evolution-and-reconstruction-of-the-same-physical-scalar.md). For $v=(c,D)$ set
$$
 A(v)=\begin{pmatrix}c&-kD/4\\-D&c\end{pmatrix},\quad
 P=c^2-kD^2/4,\quad g(v)=-u((1+P)c,PD).
$$
The zero solves $v_t+A(v)v_\theta=g(v)$ even when $k$ changes sign. At R607 its extra right side is
$$
 f_c=-uc_AF_A/C_A^2-(F_A/C_A)_\theta/C_A,\qquad
 f_D=-D_AF_A[u/C_A^2+p_A/(C_AW_A)] .
$$
On the *two-sided* original .00015 collars the physical .0018 integrals of $\sup |F_A|$ are below $1.12586\,10^{-11}$ south and $8.0811\,10^{-12}$ north. The corresponding full peaks are below $7.782\,10^{-6}$ and $3.858\,10^{-8}$. These use the original $\mathrm{south\!-\!both},\mathrm{north\!-\!both}$ rows at $3|\Im\theta|=.0054$: add the reference integral to the difference integral, and the reference point bound (its integral divided by its interval length) to the printed difference peak. Both true root boxes and the present closed collars lie strictly inside these original windows. [Physical source and input tape](2026-12-08-e68bc6c3-R607-time-integrated-negative-gauss-residual.md) · [Two-sided rows](https://github.com/Rogerhu12/math-research-public/actions/runs/48066353946/job/147477276166)

On the two windows the actual R549 clock gives $|u|<.4,\ |k|<.006$; its compact pulse vanishes there. On the narrower collars $.993<w<1.613$. At angular width $R=.0022$, one has $|C_A|>.45,\ |q_A|<5.30,\ |d_A|<2.01$. Indeed $-\Re C_A>.456$ at the roots by R609, and the R607 transfers of the 2952 original complex rows give $5.224934(1.000230)$ and $1.975133(1.000230)$ for $q_A,d_A$. Extend by $10^{-5}$ on either side using
$$
 C_t=M_\theta+u(X-C)-Kp,\quad W_t=-2(pX+v_\theta M),\quad
 q_t/q=u+C_t/C-W_t/(2W).
$$
On the R608 physical .005 strip, $|M|<1.476,\ |C|<12.252,\ |X|<8.217,\ |W|<7.278,\ \Re W>.612$. Cauchy at width $R$ gives $|C_t|<535.35,\ |W_t|<53.74$, including the positive side. The two logarithmic prices use these estimates only after obtaining the lower bound on $|C|$. [R609 state](../results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) · [Complex density transfer](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md) · [Physical annulus](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md)

**A convergent nonlinear construction.** For each real angular center use the absolute Taylor norm $\|b\|_r=\sum_{j\ge0}r^j|\partial_\theta^j b|/j!$, summing both components for a vector. A bound $B$ on radius $R$ gives $\|b\|_r\le BR/(R-r)$, $\|b_\theta\|_r\le BR/(R-r)^2$. The norm is an algebra and $\partial_r\|b\|_r=\|b_\theta\|_r$. Put $r_0=.00136,\ e=v-v_A,\ E=\|e\|_r,\ E_*=10^{-5}$, and let $r=r_0-19.12|t-t_e|$. On $E\le E_*$ the column-sum price of $A(v)$ is below 19.120. Thus the term $A(v)e_\theta$ is absorbed by the decrease of radius in both time directions. The exact difference equation uses the other three terms $-A(e)(v_A)_\theta,\ g(v)-g(v_A),-f$. Its upper derivative satisfies
$$
 \frac{d^+E}{d|t-t_e|}\le 22904E+120489\sup_{|\Im\theta|\le.0018}|F_A|.
$$
For the first coefficient, write $n=R/(R-r_0),\ a=1.476/.45,\ b=4.02,\ \nu=.006/4$. The reference derivative costs $(a+b)R/(R-r_0)^2$; the reaction costs at most
$$
 .4[1+n(a^2+\nu b^2)+(n(a+b)+E_*)(2na+E_*)].
$$
For the differentiated force apply the Taylor derivative bound to $F_A/C_A$ at .0018 and multiply by $n/.45$ for the outer reciprocal. The other two products have no differentiated force. The [directed calculation](r508_physical_material_integral/r634_nonlinear_cauchy_collars_at_the_two_physical_turns.mjs) includes all three, with their actual component sum. Starting at zero this gives $E<1.706\,10^{-6}$ south and $E<1.225\,10^{-6}$ north, inside the proposed ball, still at radius greater than .0011687.

For existence, truncate the local Taylor equation for $e$ after order $J$, retaining all coefficients of every reference term in the retained powers and taking the absent top derivative coefficient as zero. Projection to those powers is contractive in this norm. The finite ODEs with zero initial data satisfy the same estimate, uniformly in $J$. On strictly smaller disks, spatial derivatives are bounded by the remaining radius and time derivatives by the equation. Subsequences therefore converge on compact subdisks to a solution of the integral equation, coefficient by coefficient. For uniqueness subtract two such solutions; on a slightly smaller decreasing disk the bounded derivative of the second solution enters only in the zeroth-order Gronwall coefficient. Translation of a Taylor series by distance $\delta$ costs at most $\delta$ of radius in the absolute norm. This proves agreement on overlapping disks by a further arbitrarily small reserve; nearby centers give the complete real periodic solution and the .00114 strip. Reflection and reality follow from the same uniqueness. The metric and field need only be continuous in time in these integral equations.

**Return to the scalar.** With $x=5.30E/2$, the new $q=q_A/(1+q_Ae_D/2)$ stays finite and nonzero. Put $m=qc,\ a_*=qc^2-kd$. At the original $\rho_A=\sqrt{W_A}$, the three physical coefficient errors have upper bounds
$$
 C_0={12.252x\over1-x},\qquad
 M_0={1.476x+12.252E\over1-x},\qquad
 X_0={1.476\,a x+2(1.476)E+12.252E^2\over1-x}
       +{\sqrt{7.278}\over.993}{.006E\over2}+ {|F_A|\over.45}.
$$
Here the last term retains the change from the actual $X_A$ to its zero-Gauss value. The physical frame starts at the same three values $(p_A/w,(v_A)_\theta/w,\rho_A)$ and has the same angular connection at $t_e$, because $q,m$ there agree exactly. The time-connection change has norm at most $1.613(M_0+X_0)/\sqrt{.612}$. Propagate the affine frame on the whole strip and include $|\delta\rho|\le|\delta z|$ in each of the three displayed physical slots. Flatness supplies the angular equation as well, so $v_e=z\cdot z/2$ has exactly these Hessians in the original metric. The square root stays on its original branch. The calculation uses the full complex Gronwall factor for this last short frame propagation.
