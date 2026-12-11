# A whole northern disk on the original metric at the actual first mixed harmonic

Fix the actual R607 metric and take a strictly positive latitude sufficiently close to its northern turning circle on the pole side. In the positive polar convention let $B$ be the mixed second-form coefficient and write $f'=w_b^2B_b$. There is a unique regular positive threefold mirror-symmetric Gauss–Codazzi tensor on the **entire original northern polar disk** if either row in the following table holds. The odd prescribed mixed coefficient has zero period and $f$ is its even primitive. The upper bound on $T_u$ below holds throughout the homotopy $\lambda f,\ 0\le\lambda\le1$.

| $\|f'\|_\infty$ | lower bound on $f''$ | $\operatorname{osc} f$ | verified available capacity |
|---:|---:|---:|---:|
| .498 | $-1.50$ | $\le .332$ | $>.9064$ |
| .391 | $-2.50$ | $\le .409$ | $>.5048$ |

In particular prescribe the first physical sine harmonic of the measured northern mixed coefficient with its **actual full amplitude**. At the original turn, $|w_b^2B_b|<1.728(.22564)$ by the [real relative tensor estimate](R634-three-turns-of-the-true-relative-tensor-at-both-ends.md). Its sine coefficient has magnitude at most $(4/\pi)1.728(.22564)<.497$. The primitive of this single harmonic has $\inf f''\ge-3(.497)>-1.50$ and oscillation below $2(.497)/3<.332$. Strictness persists on sufficiently close regular cuts. For the **unprojected** physical row the first and third inequalities in the second line already hold, with strict inequalities at the turn. Thus the single test $\inf f''>-2.50$ at the actual northern turn suffices for that entire unrotated row on close positive cuts. The interval calculation also gives a weaker directly physical sufficient condition. Write $p_b=f'/w_b$ with the positive-polar sign. Then $\|p_b\|<m=.22564$ is measured, and it suffices that $p_b'>-1.85$ on the original turning rim. Indeed on each mirror half-sector of length $l=\pi/3$, $p_b(0)=p_b(l)=0,\ p_b'\ge-C,\ C=1.85$. Its positive part is bounded above by $\min(m,C(l-\theta))$, its negative part in absolute value by $\min(m,C\theta)$. Hence the integral over any subinterval has absolute value at most $ml-m^2/(2C)$. All sectors repeat the same primitive range. With upper radius $W_0$ in each of the 20 bins below, use $M_1=m W_0,\ M_2=C W_0,\ \operatorname{osc} f\le W_0(ml-m^2/(2C))$; $v>0$ between the close cut and the common initial mesh point ensures $w_b\le W_0$. The minimum of the capacity less this actual-bin demand exceeds .01182. The physical derivative test for the full unprojected trace remains to be established. The angular normal curvature of these receivers is an output.

## Exact comparison on the frozen meridian

Use $x=\int d\ell/w^2$, $\ell$ arclength from the north pole, $W=w'/w,\ a=Kw^4$. The primitive $T$ of $II(w\partial_\ell,\cdot)$ increases in $x$. Its equation and the whole-disk comparison estimate are given in the [scalar Dirichlet argument](R634-a-scalar-dirichlet-potential-and-rim-barriers-for-the-actual-mixed-data.md). The rotational radial derivative is $p_*=a/\sqrt{1-w'^2}$. For any two latitudes $x_0<x_b$ and the same angle,
$$
 T(x_b,\theta)-T(x_0,\theta)\ \le\ \int_{x_0}^{x_b}p_*\,dx+\operatorname{osc}f .                 \tag{1}
$$

Write $\sigma=\tau-\tau_S,\ \tau_S=\log[(e^4+\sqrt{e^8-.998^2})/(1+\sqrt{1-.998^2})]\simeq4.631767316312726$, increasing from the northern turn into the positive cap, $v=(\log w)_\sigma=-w'$, $k=-v_\sigma=Kw^2$. Thus $dx/d\sigma=-1/w,\ W=-v/w,\ a=kw^2$. Use the lower comparison
$$
 T^{\mathrm{test}}=T_b(\theta)-\int_x^{x_b} 1/R\,dx,\qquad R>0.
$$
With the sign convention of the cited scalar argument its residual is
$$
 -w\{a_\sigma R+(a+f'^2)R_\sigma\}-f''+v/(wR).                                         \tag{2}
$$
Put $M_1=\|f'\|_\infty,\ M_2\ge-\inf f''$ and $m^2=0$ on intervals with $R_\sigma\ge0,\ m^2=M_1^2$ otherwise. It suffices to have
$$
 a_\sigma R+(a+m^2)R_\sigma > M_2/w+v/(w^2R)                                            \tag{3}
$$
and, at some inner cut,
$$
 \int_{\sigma_b}^{\sigma_0}\left\{\frac1{wR}-\frac{a}{w\sqrt{1-v^2}}\right\}d\sigma >
                   \operatorname{osc}f .                                                \tag{4}
$$
Equation (1) supplies the inner inequality. At the outer edge the two functions agree and comparison gives $T_x(x_b,\theta)\le1/R(\sigma_b)$. All the barriers are piecewise linear in $R$ with strictly positive continuous $R$; their integrated potentials are $C^{1,1}$ and the pointwise elliptic inequality on each open piece gives the weak comparison across joins. Equivalently one may smooth the finitely many corners, using the strict margins in (3) and the affine dependence on $R_\sigma$.

The whole-disk inequality $T_{*,b}>.451>\operatorname{osc}f$ and the positive upper test from the scalar Dirichlet argument bound $T_x$ away from zero on each fixed positive cut. Thus both rim curvature eigenvalues stay bounded for every $\lambda f$. The [positive trace maximum, elliptic boundary chart, and uniqueness](R634-complete-threefold-positive-disks-for-the-nonlinear-middle-traces.md) now give closedness and openness on each fixed original disk. These bounds need not stay uniform as $K_b\downarrow0$.

## Certificate of (3)–(4)

The [reproduction script](../notes/2026-12-10-e68bc6c3-R634-north-mixed-curvature-barrier.mjs) uses the [frozen two-turn source](../notes/2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json) and the metric convention of the [R487 turning certificate](../notes/2026-12-06-e68bc6c3-amplitude-two-control-conformal-turning-certificate.mjs). On this entire interval the amplitude window is one, the meridian-slope control has ended by $\sigma=1.568$, and the R607 pulse is inside the negative band. The radial slope here is exactly
$$
 v=v_{\rm base}+16384\eta(v_+-v_-),\qquad |\eta|\le10^{-5}.
$$
The actual turning time lies between $1.59913$ and $52403/32768$ in this relative clock. The [R607 pulse estimate](../notes/2026-12-08-e68bc6c3-R607-explicit-rotation-faces.mjs) gives $w>1.5814$ inside the negative band. There $v$ increases from a positive southern value so $w$ increases up to the northern rim. The upper $w_b<1.728$, the local bound $|v|<.4$, and the uncertainty in the cut put the radius at $52403/32768$ inside $[202/128,222/128]$.

On the short initial interval from the positive cut to $52403/32768$ the script verifies (3) with constant $R$ and positive capacity integrand. It splits the possible radius at that mesh point into 20 intervals of width $1/128$. Thereafter every mesh cell has width $1/32768$, ending at $63890/32768$. For each radius bin and row it constructs binary64 nodal $R$'s and verifies (3) throughout each cell, using the **exact secant of the stored endpoints**, an outward interval for $R$, and intervals for all coefficients. The node proposal need not solve any ODE. It sums a lower enclosure of (4) and retains the greatest verified lower partial sum in each bin. Taking the minimum over bins gives the last table column. The script checks continuity, positivity, and both published margins.

The interval jets include the Hermite pieces, both sides of each flat blend, the special one-sided turning transition, and the late meridian bump with the minus sign in the [directed metric source](../notes/2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs). Its shape in unit affine support coordinate $s$ is $\exp(4-1/[s(1-s)])$. At a blended knot the two cubic differences and their derivatives are formed about the common cell midpoint before multiplication by the derivatives of the gate. The radius advances using $w_1=w_0\exp(\int v\,d\sigma)$. The code bounds $\exp$ by a range-reduced series with its geometric tail, and moves binary64 arithmetic bounds outward. Thus (3) and (4) use enclosures of the smooth radius and its derivatives rather than slopes of sampled curvatures.

## Regular angular price for the remaining physical test

The angular derivative in the second row can be measured without division by the vanishing characteristic speed. In the notation of the [physical slope comparison](../notes/2026-12-10-e68bc6c3-R634-one-physical-zero-gauss-graph-between-the-two-actual-turns.md), set $D_i=\partial_t+s_j\partial_\theta$ for $j\ne i,\ J=d\partial_\theta,\ p=s_+s_-,\ L_i=Js_i,\ M_i=J^2s_i,\ H=Jd$. Write $L_0=(L_++L_-)/2$, similarly $M_0$, and $D_c=\partial_t+c\partial_\theta$. Since $D_i d=d\,\partial_\theta s_j-upd$, we have $[D_i,J]=-upJ$, also $[D_c,J]=-upJ$. Differentiating the two transported slope equations gives
$$
\begin{split}
 D_iL_i&=-u(1+3p)L_i-us_i^2L_j+A(L_i-L_j),\\
 D_iM_i&=-u(1+4p)M_i-us_i^2M_j+A(M_i-M_j)
         -u(3s_jL_i^2+5s_iL_iL_j),\\
 D_c H&=M_0-ud(s_-L_++s_+L_-)-2upH.
\end{split}
$$
The last row follows by applying $J$ to $D_c d=L_0-upd$. For a comparison trace having slope defects $g_i$, put $h=(g_+-g_-)/(2\sqrt k\,d)$. The apparent quotient extends regularly by the displayed physical defect formula, giving $h=-F_A[u/C_A^2+p_A/(C_AW_A)]$ in that paper's reference notation. On the three right sides add respectively $Jg_i+hL_i,\ J^2g_i+(Jh)L_i+2hM_i,\ d(Jh)+2hH$, with all quantities from that comparison trace. This follows by replacing $-up$ by $-up+h$ in the commutator and adding $g_i$ to each slope equation. At the root the physical mixed derivative in the original increasing-time convention is
$$
 \partial_\theta(-c/d)=-L_0/d^2+cH/d^3 .
$$
The sign of the mixed row changes when converting to reversed radial orientation. All terms in this last formula have finite physical denominators. The highest differentiated reference forcing enters $H$ only after a further time integration of $M_0$. These identities specify an actual real-root test; no numerical value for this derivative is asserted here.
