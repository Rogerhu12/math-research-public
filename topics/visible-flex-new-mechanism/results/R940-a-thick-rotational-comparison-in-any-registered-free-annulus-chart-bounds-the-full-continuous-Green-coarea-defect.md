# A registered comparison with a thick rotational metric controls the entire continuous Green coarea defect

The [levelwise speed bound](R940-the-worst-levelwise-radial-metric-error-is-bounded-below-by-the-complete-coarea-defect-in-the-registered-Green-chart.md) uses the natural coordinates of one given measured surface. Here the compared rotational metric may use a different material chart throughout the free annulus. Only its two true end registrations and energy forms are fixed, as in the [two-end variational criterion](R940-both-exact-hard-ends-of-the-wide-carrier-give-a-one-ppm-bound-on-the-entire-free-annulus.md).

Let $A$ be this free annulus. Write $u$ for the true hemisphere Green function, zero at the equatorial waist and of mass $2\pi$ at the pole, and $a=\int_A |du|_g^2\,dA_g$. Let $g_0$ be a rotational comparison with $(1-\epsilon)g_0\le g\le(1+\epsilon)g_0$ in any registration allowed above. Its registered Green function is $u_0$, and its conformal metric is $m(u_0)^2(du_0^2+dv_0^2)$, where $v_0$ has period $2\pi$. Let $B$ be the value of $u_0$ at the polar cut, so $0\le u_0\le B$ on the free annulus and the attached flat strip. On the free interval let $m_+=\max m$, and let $L$ be a Lipschitz bound for $m$. Use the constant extension of $m$ past each end of that interval. Put
$
 k=\sqrt{(1+\epsilon)/(1-\epsilon)},\quad \delta=k+k^{-1}-2,\quad
 c_\epsilon=(1-\epsilon)^{-1/2}-1.
$
Then the actual continuous coarea defect on $A$ satisfies
$
 \boxed{\ \sqrt{I/(2\pi)}
 \le (m_++2BL/\pi)\sqrt{k\delta a}
                  +c_\epsilon\sqrt{\mathrm{Area}_g(A)}.\ }
$

To see this, use $h=|du|_g$. At any regular level the full hemisphere flux is $2\pi$, by the Green mass and the divergence theorem. The part of that level in $A$ has flux $P=\int h\,dl\le2\pi$. The deficit at that level is $P^2$ times the variance of $1/h$ for probability $h\,dl/P$. Test this variance against the scalar $m(u)$, then apply coarea. This gives $I\le2\pi\int_A(1-m(u)h)^2dA_g$, including when only open level arcs belong to $A$.

For $w=u-u_0$, the cited variational criterion gives $b_0(w,w)\le\delta a$, where $b_0$ includes the energies of the actual harmonic extensions of the difference through both hard ends. Their common pole singularity cancels. First remove $dw$ from $du$. Its norm in the displayed integral is bounded by $m_+\sqrt{k\,b_0(w,w)}$. Next replace $m(u)$ by $m(u_0)$ in the term containing $du_0$. The two-dimensional energy comparison yields $|du_0|_g^2dA_g\le k\,du_0dv_0$. Thus this change costs at most $\sqrt{k}L\|w\|_{L^2(du_0dv_0;A)}$. On the extended conformal cylinder $0<u_0<B$ the function $w$ has zero trace at $u_0=0$. The one-sided Poincaré inequality along each meridian bounds the last norm by $2B\sqrt{b_0(w,w)}/\pi$. Finally $|1-m(u_0)|du_0|_g|\le c_\epsilon$, since $m(u_0)|du_0|_{g_0}=1$. The triangle inequality gives the result. The source energy itself has the a priori bound $a\le b_g(u,u)\le k b_0(u_0,u_0)=2\pi kB$, by comparison of the inverse positive forms against their common boundary source.

## A reference-independent budget within the thick, reflection-symmetric class

Assume in addition that $g_0$ is the exact metric of a closed embedded sphere with reach at least $r$, diameter at most $10r$, an equatorial reflection, and a $C^2$ intrinsic rotational profile $ds^2+f(s)^2d\theta^2$ running from one smooth pole to the other. This assumption puts curvature control on $g_0$ itself. A pointwise $1$ ppm comparison on its own gives no such control. The embedding need not be a surface of revolution in space.

Write $M=\max f$ and $Q=\mathrm{Area}_{g_0}(S^2)/(4\pi r^2)$. The full normal tube has volume $2r\,\mathrm{Area}_{g_0}+8\pi r^3/3$, by integration of the parallel Jacobian and Gauss--Bonnet. Its diameter is at most $12r$; isodiametry gives $Q\le107/3$. The Gauss equation gives $|f''|\le f/r^2$. On each maximal monotonicity interval integrate $d(f'^2)/df=2f''$ from the lower and upper endpoint respectively. At an ordinary extremum $f'=0$, at a smooth pole $|f'|=1$. Consequently
$
 |f'|\le\min\{\sqrt{1+(f/r)^2},\sqrt{(M^2-f^2)/r^2}\}.
$
The same inequalities hold on constant intervals by continuity. A latitude has constant intrinsic geodesic curvature in magnitude $|f'|/f$; its ambient normal curvature has magnitude at most $1/r$. Fenchel's inequality along this spatial closed curve gives $f'^2+(f/r)^2\ge1$. In particular $M\ge r$, and below $r$ the positive function $f$ has no critical point.

Each regular value between zero and $M$ occurs on both sides of a maximum. Using the upper speed bound and splitting the area integral at $f^2=(M^2-r^2)/2$ yields
$
 Q\ge \sqrt{2(1+(M/r)^2)}-1,\qquad
 M/r\le\sqrt{(1+Q)^2/2-1}.
$
The change $du_0=|ds|/f$ gives $m_+\le M$, $L\le M\sqrt{1+(M/r)^2}$. Let $f_p$ be the orbit radius $f$ at the true polar cut. Suppose the equatorial orbit radius is at least $r$. In $f\ge r$ the integral of $ds/f$ is bounded by the hemisphere area divided by $2\pi r^2$, which equals $Q$. If $f_p<r$, the remaining single monotone part is bounded by $\int_{f_p}^r df/[f\sqrt{1-(f/r)^2}]=\operatorname{arcosh}(r/f_p)$. Thus $B\le Q+\operatorname{arcosh}(\max(1,r/f_p))$.

For example take $\epsilon=10^{-6}$, $r\le.934$, and $f_p\ge.07$. One may use $Q\le107/3$, $M/r<25.91$, $L/r<672$, $B<38.951$, $\mathrm{Area}_g(A)\le(1+\epsilon)2\pi r^2 Q$, and the above bound on $a$. They give **$I<.38$**. This case includes a comparison of actual diameter at most 9.34 by taking $r=D_0/10$ when its reachable tube and end conditions hold. The measured Enneper cut is at material radius .07, inside the protected radius-.08 disk, with $f_p=.07(1+.12^2\cdot.07^2)$. The conclusion concerns the comparison and the full continuous physical Green integral. Values computed on straight triangles for the trial surfaces have no established continuum lower enclosure here. Surface families without this symmetry or these hard registrations remain outside the implication.
