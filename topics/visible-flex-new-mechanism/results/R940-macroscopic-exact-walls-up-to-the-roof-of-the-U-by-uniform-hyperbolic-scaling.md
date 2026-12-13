# Macroscopic exact side walls between the complete transverse bands of a moving U

**Proved.** Change the [transverse annulus construction](./R940-a-rigid-transverse-annulus-and-a-plane-of-independent-end-translations-on-the-tall-U.md) to the following dimensions, in the same units:
$$
       A=.62,\quad H=.96,\quad B=1.10,\quad b=.55,\quad F=3.225 .
$$
For every fixed $0<\tau<H$ the two longitudinal passages can now cover **all transverse arclengths $|v|\le H-\tau$** from the respective inner and outer equators. The transverse height coordinate is uniformly as close to $v$ as desired. The whole inner passage between the rigid end neighborhoods has strictly negative Gauss curvature. The outer passage has zero Gauss curvature in its moving part. In particular at $\tau=.06$ both have width $1.80$. This statement gives actual fixed choices with positive curvature margins, which can depend on $\tau$.

The same connected exactly isometric material part contains both full caps and the whole stationary middle annulus. Its physical motion extends to smooth closed embedded spheres with
$$
       D_0<5.18,\qquad {\rm reach}>.53,\qquad
       \delta_{\rm mat}\ge1.6125,\qquad\delta_{\rm E}>.12 .
$$
As before one can have common area form, volume, total signed mean curvature and pole distance throughout, with the same two-dimensional small adjustment of the terminal translation. These assertions use actual fillings with metric error. The goal is to replace one remaining roof quarter, copied by the two reflections. We do not assert compatibility of the **present** roof metric with the prescribed endpoint distances or that maximizing the exact wall width is optimal for that purpose.

## Room for the new dimensions

The half-axis construction and the two angle controls work unchanged, with a longer common terminal portion. Keep $0<d<.002$ for the small extra total bar length. The initial axis diameter bound used there follows by comparing a leg point to a semicircle point, or two points of the same type. Adding height and offset gives the limiting upper bound
$$
       \sqrt{(B+\sqrt{B^2+(A+F/2)^2}+.002)^2+4H^2}+2b<5.172.
$$
The final pole separation is greater than $5.425$ and its increase is exactly $F$ for the specified path. The height and end changes below preserve the positions on the axis and the cap translations, proving both displacements. The end separation needed for the round tube is unchanged and the turning bound is the same. Fix the smooth axes with their common collars and small compact family of corrections first.

## A genuinely long constant stretch

Use the transverse stretch of the [tall U proof](./R940-two-isometric-corridors-join-both-complete-caps-of-a-tall-closed-moving-U-through-one-negative-and-one-flat-side.md), with its curvature and normal tube bounds. Use old transverse height $y$ and derivative $p=P'(y)$,
$$
 p^{-2}=1-(1-\Lambda^{-2})\chi(y),\qquad
                 \int_0^\eta (p-1)\,dy=H .
$$
We can arrange that $P(y)=\Lambda y$ up to a **new** height exceeding $H-\tau/4$. To see this, use a fixed smooth cutoff in $y/\eta$, identically one up to a small $u_0>0$, strictly below one thereafter, and zero above 1. Retain the small logarithmic derivative from the stretch proof by taking $u_0$ small. Solve the displayed integral for $\Lambda$. It tends to infinity as $\eta\downarrow0$. On $[(1+\rho)u_0\eta,\eta]$ the derivative is bounded in terms of $\rho>0$ only, since the scaled cutoff stays below one. Before that interval it is at most $\Lambda$. Thus $H\le(1+\rho)u_0\eta\Lambda+O_\rho(\eta)$. First choose $\rho$ small, then $\eta$ small. This proves the assertion without requiring a bound on high derivatives of the transition.

Set $\delta=\Lambda^{-1}$. In the constant portion write $\zeta=\delta v$ for scaled profile arclength measured from the inner equator. For the unscaled circular radius $b_*$ the stretched profile has inward radial increment
$$
  b_*-a(v)=f_\delta(\zeta)=b_*-\sqrt{b_*^2-y^2},\qquad
    \zeta=\int_0^y\sqrt{1+\delta^2 u^2/(b_*^2-u^2)}\,du .
$$
This defines a smooth family including $\delta=0$ on a fixed small $\zeta$ interval, with $f_\delta(0)=f_\delta'(0)=0,\ f_\delta''(0)=1/b_*$. The interval can be chosen with $f_\delta''$ bounded below. Only $|\zeta|\le\delta(H-\tau/3)$ is used on the actual profile. On the opposite side the same formula measures the increment towards the axis. In physical arclength, both profiles are within $O(\delta^2)$ in any fixed finite norm of their respective straight vertical generators on these intervals, including first-order agreement at zero.

## Uniform continuation after rescaling the shape equations

Use the same common longitudinal label $x=s-b_*\alpha$ and positive function $j(x)$ as in the transverse annulus construction, equal to $k_t(x)$ on fixed neighborhoods of both ends of the working interval and of the middle. The symbol $t$ can also include the two small translation adjustments. Use the metric
$$
           dv^2+J^2dx^2,\qquad J=1+j(x) f_\delta(\zeta).
$$
In the physical coordinates $(x,v)$ use covariant second form entries $(p,\delta q,\delta^2 r)$, now with the inward-pointing plane normal of the center curve chosen for the second form. At zero prescribe $p=k_t$, $q=0$. Gauss and Codazzi become
$$
 \begin{aligned}
 r&=(q^2-Jj f_\delta'')/p,\\
 p_\zeta&=q_x+(J_\zeta/J)p-(J_x/J)q+\delta^2 J J_\zeta r,\\
 q_\zeta&=r_x-(J_\zeta/J)q.
 \end{aligned}                                                       \tag{1}
$$
Indeed the three connection coefficients with an upper $x$ or $v$ index that enter are $J_x/J,J_v/J,-JJ_v$. In particular the last term of the first differential equation carries $\delta^2$. There is no negative power of $\delta$ left. The principal speeds are $(q\pm\sqrt{Jj f_\delta''})/p$, uniformly separated and bounded near the Cauchy data. The original strictly positive minimum of $k_t$ is fixed before decreasing $\delta$.

By the same differentiated two-speed characteristic construction as for the [negative strip](./R940-actual-nonlinear-control-of-continuous-pose-paths-on-the-moving-negative-belt.md), (1) has a uniform smooth solution on a fixed $\zeta$ interval, with bounds independent of $\delta$ including its limit. Here one can extend the smooth coefficients on the short fixed scaled interval by the circular formulas just given. No continuation through the actual end of the stretch plateau is required. Bounded characteristic speeds cost only $O(\delta H)$ in longitudinal length across the physical wall. Thus on strictly smaller common end and middle station intervals the solutions agree with the original stretched surface by uniqueness: where $j=k_t$ the first form of that surface is exactly the prescribed metric. Integrate the frame and position in the physical $v$ coordinate starting from the same frame and position as before. Gauss–Codazzi ensures the longitudinal equations. This constructs a common-metric wall through $|v|=H-\tau/3$ once $\delta$ is small. Its curvature is strictly negative since $K=-\delta^2 j f_\delta''/J$. One does not put $\delta=0$ in the final immersion.

For the exterior wall the exact flat immersion in the moving region is the original plane profile with longitudinal label $s+b_*\alpha$, extended by the straight generators $vW$. Use the same fixed longitudinal cutoffs in the rigid end germs as in the tall U proof. These preserve a fixed shape in the end regions. They commute with the reflections.

## Transition and physical bounds

In the inner wall write $P_t(x)$ for the plane equator, $N_t$ for its inward turning normal so $N_t'=-k_t T_t$. The second $v$ derivative of the new immersion is $\delta^2 r$ times its unit normal by the metric, and $r(x,0)=-j/(b_* k_t)$. Reflection in the middle height and (1) give, uniformly with the needed $x$ derivatives,
$$
     P_t+v W-\frac{\delta^2 v^2}{2b_*}\frac{j}{k_t}N_t
                              +O(\delta^4 v^4)_{xz}+O(\delta^4|v|^3)W.
$$
In detail $p,r$ are even in $\zeta$, $q$ is odd, so $r-r(x,0)=O(\delta^2 v^2)$, the physical mixed entry is $O(\delta^2 |v|)$, and the unit normal changes by $O(\delta^2|v|)$ across $v$. The latter can give a vertical remainder $O(\delta^4 |v|^3)$ instead of fourth order. Thus in the displayed expansion the fourth-order estimate is for the plane components, with this additional vertical remainder understood. For the plane components use the frame equations: the mixed entry is $O(\delta^2 |v|)$ in the longitudinal direction, and the transverse unit vector starts vertical and changes by $O(\delta^2|v|)$. The plane component of the normal therefore changes by $O(\delta^2 v^2)$. These bounds differentiate in $v$ through order two, reducing the corresponding powers, by (1) and the frame equations. The old immersion has the same expansion with $j/k_t$ replaced by one.

Use any fixed smooth even cutoff in $v$ equal to one through $H-\tau$ and zero from $H-\tau/2$ on, with values in $[0,1]$. Both new splices are now $O_\tau(\delta^2)$ changes in $C^2$ since one is using only the long constant-stretch portion. In the inner transition the ratio in the expansion becomes $Q=(1-\chi)+\chi j/k_t$, with a strictly positive minimum. Consequently
$$
 g_{xx}=1+\delta^2 v^2 k_tQ/b_*+O_\tau(\delta^4 v^4),\qquad
 g_{xv}=O_\tau(\delta^2 v^2),\qquad g_{vv}=1+O_\tau(\delta^4 v^2).
$$
These imply $|dx|\le1$ even at the join. At the outer wall there is strict slack on the support of the change, by the fixed positive longitudinal curvature. Thus the pole calibration remains valid. The curvature and distant normal inequalities hold by the same uniform graph estimates as for the tall U, since the change on both walls tends to zero in $C^2$ and the original tube has strict margins.

Finally use the same three independent integral controls in the common near-terminal geometry above the stretch, paired in all four reflected disks. Their differential remains uniformly invertible as the stretch transition shrinks, since the selected round portions are merely translated and the preliminary perturbation can be kept fixed. The splices cost $O_\tau(\delta^2)$ in the three integrals. The area-density adjustment supported in the four interiors and the common longitudinal labels are as in the transverse annulus proof. This gives the simultaneous assertions with fixed positive choices. The larger exact walls and all unaltered areas of the central and terminal belts are part of a single closed movie. The common metric on the four remaining roof quarters still has to be solved.
