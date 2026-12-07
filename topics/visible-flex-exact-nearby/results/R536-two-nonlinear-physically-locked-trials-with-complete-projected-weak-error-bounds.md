# Two nonlinear physical candidates with their actual irrational rotation and a small two-ended weak residual

The table includes the corrected weak-load sign for the fixed positive-quintic trials. The extra full body, cap and gauge cost is $4.503275\,10^{-11}$. [Source sign and corrected shooting coordinates](../notes/2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md)

For each $m=3,7$ there is a genuine conformal metric $g_m$, a scalar on its full meridional annulus, and two nonlinear Dirichlet-filled caps with the following properties. The physical return has **exactly the R516 irrational rotation** $\alpha_{1693}$. The auxiliary multiplier is zero. The complete physical weak error on material cosines $0\le j\le m$ is bounded as follows.

| Highest material $j$ | Absolute shell parameter | Complete projected weak error |
|---:|---:|---:|
| 3 | $4.346666\,10^{-7}$ | $4.839147\,10^{-11}$ |
| 7 | $7.301401\,10^{-7}$ | $4.827149\,10^{-11}$ |

The error includes arbitrary radial $H^1$ tests, the two true cap conormal mismatches and both material gauges. Its body is $w_m^2 F(v_m,g_m)/W(v_m,g_m)^{3/2}$, tested in $d\tau\,d\theta/(2\pi)$. Its boundary uses the fixed R512 positive bridge normalizations on the actual slope differences, with their original outward signs. The norm is the dual of the R512 material $H^1$ product with the two Euclidean gauge rows. The two candidates differ by their finite correction and the shell parameter. The reported weak residuals are upper bounds. Neither their vanishing, the unprojected Gauss equation, preservation of the older individually zero weak rows, a value of the subprincipal coefficient $b$, nor nonlinear matching on all angles has been deduced.

## The exact candidates and the two physical shooting tests

Write $v_b,g_b$ for the [R497](R497-a-continuous-complete-angular-residual-for-the-final-physical-scalar.md) trial with state SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` and time SHA256 `86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8`. Keep its original physical amplitude and metric parameters. Put the additional southern parameter $\nu$ and auxiliary multiplier $\kappa$ to zero. For $q_m$ use **only the scalar component** of the certified actual [quintic particular trial](../notes/2026-12-07-e68bc6c3-R487-specific-material-newton.md), with its actual derivatives and the input/frame identifications of run 47704121479. Its two small parameter components are explicitly discarded and charged below. Let $a_m$ be the dyadic cosine polynomial from the $h=a=1/256$ row of [R528](R528-two-full-radial-borders-with-the-actual-physical-rotation-row.md). Use its $d=h^2\psi((R-\tau)/h)$ with $\ell=7/32$ and smoothing support $[0,1/1024]$. Fix, for example, the unit-mass rescaling to that interval of $\exp(4-1/[x(1-x)])$ on $(0,1)$, extended by zero. Define the whole path
$$
        v(x)=v_b+q_m+x d a_m,\qquad w(x)=w_b e^{x d},\qquad |x|\le 10^{-6}.
$$
Both full Dirichlet traces are those of $v_b+q_m$ for every $x$. The root circles and their open metric germs are exactly unchanged by $x$; on the shell $-k_b>.00003360192$ and $|x d''|\le10^{-6}$. The two cap graphs are in the original genuine charts, with their means recovered as below. Smoothness of the shell profile, the $C^2$ trial scalar, and rotation of its true characteristics are separate facts.

The quintic certificate gives $|q_m|<2.849424\,10^{-12},2.650316\,10^{-12}$; its physical Fourier absolute sums for $|(q_m)_\tau|/w_b$ cost $p_m=2.047814\,10^{-11},1.857430\,10^{-11}$, and for $|(q_m)_\theta|/w_b$ cost $a=2.436718\,10^{-12}$. Each orthonormal Hessian component is below $1.006\,10^{-9}$. The derivative entries are sums of coefficient moduli in the cited validator. Thus one more angular derivative costs at most $3m$. With $w_b>.9987$ on the negative band, increments of $C=B_{\theta\theta},M=B_{s\theta}$ along $v_b+tq_m$ are at most $(3ma+p_m)/.9987$ and $(3mp_m+a)/.9987$. The change of $W$ per unit $t$ is bounded by $2(\sup|q_m|+1.512p_m+.513a)$.

Use $Q=-wC/\sqrt W$, $P=-wM/\sqrt W$, $k=-u_\tau$, and the positive physical speed $c=(-P+\sqrt{-k})/Q$. For every family considered here the turning times are fixed. On any individual characteristic the terminal variation is
$$
 \partial_t f(\theta)=Q_N^{-1}\int e^{\int_\tau^N A_0} Q\partial_t c\,d\tau,
 \qquad A_0=uB_{ss}/C+Fp/(CW),\quad p=v_\tau .
$$
This is the off-shell identity of [R505](R505-a-uniform-one-foot-twist-and-robust-physical-phase-shooting.md). In particular, for any scalar and log-radius variation $(z,d)$,
$$
 Q\dot c=\frac{w}{\sqrt W}\left(\dot M-\frac MC\dot C\right)
       +\frac{d''}{2\sqrt{-k}}
       +\sqrt{-k}\left(-d-\dot C/C+\dot W/(2W)\right).
$$
First compare the original locked foot to that of $v_b$ using [R516](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md); the price is $(2.032375/3)|c_*|$ in physical radians. The southern metric of the lock vanishes on the entire negative band. Then integrate the displayed formula with $(z,d)=(q_m,0)$. The two quoted trial bounds and $|w|<1.723$, $\sqrt W>.7946$, $-C>.3879$, $|M|<1.142$, $Q_N>.69023238$ hold throughout this segment. Use the R505 terminal exponential upper $1.016$, band length $<1.561$ and $\sqrt{-k}<3.091$. The total pointwise deviations of the **whole** positive feet at $x=0$ are at most $2.787072\,10^{-9},4.681640\,10^{-9}$ respectively.

Next take $(z,d)=(d a_m,d)$, with the fixed angular coefficient on the whole shell. The maximum absolute Fourier sums for $a_m,\partial_\theta a_m,\partial^2_\theta a_m$ are $2.319474,.788363,3.131725$. The shape bounds are $|d|\le h^2\ell^2$, $|d'|\le h\ell$, and $|d''|\le1$. Throughout the interval $|x|\le10^{-6}$ the added full jet is below the local R505 neighborhood; on the shell $w>1.59065$, $|u|<1$, $|B_{ss}|<.060$ by the original [closed angular shell boxes](../notes/2026-12-07-e68bc6c3-R487-negative-strong-phase-step-receipt.json) and the displayed physical increments. The whole-shell $|F|<.0023$ follows directly from the real determinant variation bounds of R505. Hence $|A_0|<.19$ there and up to the northern turn; in the smaller unmodified gap the original R528 bound $.022667$ plus the $q_m$-jet error suffices. The total width is less than $.003438$, so every exponential in the shell integral is between $.999$ and $1/.999$.

For the singular part split each of the three original step intervals into 256 cells and enlarge the right integration limit by $1/1024$ in the dimensionless variable. On a positive step use the upper enclosure of $-k_b+10^{-6}$ for its denominator squared, and on the negative step the lower enclosure of $-k_b-10^{-6}$. This is valid under every translation occurring in the fixed unit convolution, including points where two translated signs overlap. The exact two integrals before the factor $1/2$ give positive mass $>.0439035086359$ and negative mass $<.0287853731097$. The signed leading term after the exponential weights is $>.0075227089$. The [Q128 kernel and the three exact integer endpoints](../notes/2026-12-07-e68bc6c3-R536-locked-particular-shell-receipt.json) use the original physical metric, not a linearization of its root.

For the other terms of $Q\dot c$, use
$$
 \dot C=-2d(C+1)+(z_{\theta\theta}+u z_\tau+d'p)/w^2,\quad
 \dot M=-2dM+(z_{\tau\theta}-uz_\theta-d'v_\theta)/w^2,
$$
$$
 \dot W=2z-2(pz_\tau+v_\theta z_\theta)/w^2+2d(2v-W).
$$
Their total pointwise contribution has modulus below $.034534$. After integration over $.003438$ and division by $Q_N<1.154693$, the full physical positive-foot derivative exceeds $.0064119753$ uniformly. The latter terminal bound uses R505 on the unchanged northern germ and the small $q_m$ correction. With the opposite convention for the positive square-root speed all signs interchange. The two endpoints with the absolute values in the table bracket the original locked positive foot pointwise on the full circle. Reflection determines the negative foot. The two monotone return lifts then bracket the original irrational displacement. Continuity gives a parameter, and strict order separates irrational displacements by the integer-iterate argument in R505. This proves uniqueness for this actual family without differentiating the rotation number at other parameters.

## The weak error of the same nonlinear candidates

Write $H_m$ for the material field test space of [R512](R512-two-finite-angular-material-borders-have-genuine-inverses-on-every-radial-mode.md). The originally validated quintics with both selected parameter coordinates have linear residuals below $1.220455\,10^{-12},1.223650\,10^{-12}$. Dropping their $\delta\eta,\delta\kappa$ coordinates costs $2.47|\delta\eta|+.40|\delta\kappa|$. Indeed the bare nodal column norm is bounded by its nominal bound plus the bare-matrix price in the [complete material receipt](../notes/2026-12-06-e68bc6c3-R487-low-schur-complete-material-receipt.json). These sums are $<2.405,.387$. For a full test $y=P y+z$, with $P$ the linear nodal interpolant, $\|Py\|_{H^1}\le(1+\sqrt{1+9m^2}/(1449\cdot3.14))\|y\|_{H^1}$ and $\|z_\tau\|\le\|y_\tau\|$. R512's zero-nodal column inequality $\beta<.004601$, $a_Z<.101$ adds at most $16(.004601)(.101)$ for the physical amplitude and $(.004601)(.101)$ for the auxiliary; the $4.282\,10^{-8}$ normalization allowance still fits. With the two actual trial coordinates, the errors after both deletions are $<3.289281\,10^{-12},3.101631\,10^{-12}$. The two gauge residuals were included at the outset. The added shell vanishes around both gauge locations.

The compact linear field $x d a_m$ and the actual metric $x d$ together cost at most $|x|[E_m+5.694558\,10^{-7}(.000060294)+3\,10^{-12}]$ with $E_m=1.538362\,10^{-7},1.795445\,10^{-7}$ from R528. To apply that locked-anchor selection at $v_b,g_b$, the [R517 to R512 operator transfer](../notes/2026-12-07-e68bc6c3-R487-analytic-label-locked-border.md) prices its scalar trial. The metric column is supported where both reference metrics agree, and their scalars differ by $c_*$. On the entire complex constant disk $|c|\le.04$, the weak $d'$ derivative-test coefficient is below $1.36$ in modulus, the $d',d$ value coefficients are below $420,1700$. These follow by inserting $\Re(W_b+2c)>.551$, $|F_b-2Kc|<.199$, $|C|>.3879$, $w^2<2.966$ into the explicit R528 expressions. The true column norm on the disk is below $.001$ by the three shape-integral bounds there. Cauchy's inequality gives the displayed $3\,10^{-12}$ per unit $x$. There are no exterior or gauge components of this column.

For the nonlinear body set $h=q_m+x d a_m$, $\gamma=xd$ and use the exact [R510 determinant identity](R510-a-material-weak-remainder-for-the-annular-self-adjoint-newton-step.md) with auxiliary zero. If $\delta=e^{2\gamma}-1$, $e_2=\delta-2\gamma$, $W_1=2h-2\nabla v_b\cdot\nabla h$, $W_2=-|\nabla h|^2$, $q=\gamma''/w_b^2$, put
$$
 T_1=\operatorname{Hess}h+D(v_b)-2\gamma I,\quad
 T_2=D(h)-e_2I,\qquad
 D(f)=\frac{\gamma'}{w_b^2}
 \begin{pmatrix}-f_\tau&-f_\theta\\-f_\theta&f_\tau\end{pmatrix}.
$$
The nonlinear part of $e^{4\gamma}F'$ is exactly
$$
 R_2=\operatorname{cof}B:T_2+\det(T_1+T_2)-K(W_2+2v_b e_2+2h\delta)
       +q[W_1+W_2+2(v_b+h)\delta].
$$
Apply the original smooth scalar bounds outside the shell, and inside it add the displayed individual $\theta,\tau$ derivatives of $x d a_m$. In particular one adds at most $|x|\|a_m\|_\infty(1+h\ell)/1.59065^2$ to the normal-normal Hessian and $|x|\|a_m'\|_\infty(h\ell+h^2\ell^2)/1.59065^2$ to the mixed entry, with $h=1/256$ in these last two shape constants. The tangential entry receives $|x|(h^2\ell^2\|a_m''\|_\infty+h\ell\|a_m\|_\infty)/1.59065^2$. On this support use $|B_{ss}|<.059$, $|C|<1.087$, $|M|<.218$ for the reference coefficients. Bound the determinant by the product of the two diagonal bounds plus the square of the mixed bound. For the old-$F$ terms use equation (2) and the following metric term of R510; the one angular divergence is paired with $\varphi_\theta$. All budgets are integrated on their true support.

For the final normalized density the multiplier is $\rho=e^{-2\gamma}(W_b/W')^{3/2}$. The projected tests need not stay in their original subspace after multiplication. Bound the **full-angle** $L^2$ norm of $(\rho-1)w_b^2 e^{4\gamma} F'/W_b^{3/2}$ before projection. The exact determinant identity bounds the second factor by expanding its constant, linear and quadratic terms. For the first factor use $|\log\rho|\le 2|\gamma|+1.5|\Delta W|/(W_b-|\Delta W|)$. The total reset error is below $1.763\,10^{-15},4.747\,10^{-15}$. The [rational calculation](../notes/2026-12-07-e68bc6c3-R536-locked-particular-prices.py) gives the old-$F$, quadratic and reset terms separately.

**Actual cap graphs.** The shell vanishes in neighborhoods of the cuts, and each new boundary value is the exact trace $v_b+q_m$. Along the complex line $v_b+tq_m$, $|t|\le 50000$, solve the full R484 Dirichlet chart including the mean. On either cap $\rho_{\rm cut}>.005$ (south $\rho_{\rm cut}=.998e^{-4}$, north $\rho_{\rm cut}^2=X(.835-.3975X)$ with $X^{-1}=.4175+.5825\cosh(10.4)+.75\sinh(10.4)$). The normalized nonconstant increment per unit $t$ at $|d_0|>2.07$ is below $1.01^7\cdot21\cdot2.436718\,10^{-12}/(.005\cdot2.07)$. This uses the *sum* of angular derivative coefficients of the actual trial at the cut. Throughout the disk the normalized trace including its reference is therefore below $.0013+.00027$. The mean inversion in the [R514 complex cap proof](R514-two-complete-radial-borders-at-the-physically-locked-point.md) still maps the $.03$ center disk strictly inside itself. The target mean changes by at most $50000\,(2.849424\,10^{-12})$, and at fixed center the new normalized nonlinear mean costs at most $2.14^2(.000426)(.00027)$ by R484; the same $.016$ contraction bound applies. This proves holomorphic dependence along the entire parameter disk for the genuine branch.

The true input $\|q_m|_{\rm cut}\|_{H^{1/2}}$ is below $2.9\,10^{-12}$ by its mean bound and the Fourier derivative sum, since $w_{\rm cut}<.0184$. On the complex disk the complete finite-input to all-output raw derivative has norm below $3$ for the fixed R512 radial normalization alone: the normal derivative costs at most $\sqrt{21}+5.846$ by the two R484 inequalities, and the fixed radial multiplier is below $.227$. The tangential term and internal bridge derivative are linear and require no nonlinear remainder. Cauchy on the derivative at $|t|=50000$ and the two-cut material trace bound $1.000008$ yield combined additional cap cost $<4\,10^{-16}$. The gauges are linear and unchanged by $x$.

Adding all errors proves the table for the actual irrational parameters. In particular, this construction gives two nonlinear physical candidates at exactly the requested phase, with a quantitative error for their respective finite angular tests. Their metrics have independent shell amplitudes determined by these two scalar trials.

[Q128 shell integration](../notes/2026-12-07-e68bc6c3-R536-locked-particular-shell.mjs) · [Physical and weak error prices](../notes/2026-12-07-e68bc6c3-R536-locked-particular-prices-receipt.json)

[Radial regularity of the particular corrections, both turning intervals and the fixed smoothing kernel](../notes/2026-12-07-e68bc6c3-R536-quintic-turn-germs.md)

[Complete nonlinear residual on all material angle and radial modes, both actual caps and both gauges](../notes/2026-12-07-e68bc6c3-R536-complete-angular-forcing.md)

[Full radial inverses of the current nonlinear Jacobians at the two exact physical locks](../notes/2026-12-07-e68bc6c3-R536-recentered-radial-inverses.md)
