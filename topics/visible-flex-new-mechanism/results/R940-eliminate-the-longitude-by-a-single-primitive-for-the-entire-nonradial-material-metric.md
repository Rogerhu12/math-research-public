# Eliminate the entire longitude for a family of moving material rings, including nonradial target metrics

On the [geometrically complete oval sphere](./R940-a-closed-moving-sphere-with-the-required-reach-and-both-displacements-at-all-times-before-metric-matching.md) there are two unknown inverse material coordinates. One can **eliminate longitude exactly in the common metric problem**, once the physical shapes and the material foliation into rings have been chosen. In particular this permits a search with only one scalar foliation on each physical cap. No comparison tensor or angular shift in the interior need be optimized. Matching can be evaluated by arclength integration and one scalar primitive. The construction gives a genuine chosen registration also when the match is approximate, with a precise spectral error for that registration. In the approximate problem its error is an upper bound on the optimal error, not a necessary bound for all approximate registrations.

## Local data on the rings

Let $Y_t(v,a)$ be smooth regular physical annuli, periodic in $a$ with period $2\pi$. The material value of $v$ is fixed, but the parameter $a$ is arbitrary on each ring at each time. Use positive orientation around every ring. In the horizontal representation one can take $u=u_t(v,a)$ with $u_v>0$ and evaluate $X$ on it. Suppress $t$ temporarily. Write
$$
 \lambda=|Y_a|,\quad T=Y_a/\lambda,\quad
 f(v)=\frac1{2\pi}\int_0^{2\pi}\lambda\,da,\qquad
 \alpha(v,a)=f^{-1}\int_0^a\lambda\,db.
$$
Let $Z(v,\alpha)=Y(v,a(v,\alpha))$. Define
$$
 U=|\Pi_{T^\perp}Y_v|>0,\qquad
 S=T\cdot Z_v=T\cdot Y_v-f\alpha_v,\qquad
 \bar S(v)=\frac1{2\pi}\int_0^{2\pi} S(v,\alpha)\,d\alpha.
$$
Here $\alpha_v$ holds $a$ fixed, and $Z_v$ holds $\alpha$ fixed. Evaluate the right sides at the same physical point. These give the full coframe
$$
 U\,dv,\qquad f\,d\alpha+S\,dv.
$$
In particular $S$ can be computed without differentiating a numerical inverse. Put $C=Y_v\cdot T_a$. Differentiating the length density gives
$$
 \lambda_v=\partial_a(T\cdot Y_v)-C,\qquad
 f'=-\frac1{2\pi}\int_0^{2\pi} C\,da,\qquad
 S(v,\alpha(v,a))=T(v,0)\cdot Y_v(v,0)
       +\int_0^a (C+f'\lambda/f)\,db.
$$
An equivalent formula uses $\lambda_v=T\cdot Y_{va}$ directly in the derivative of the normalized integral. Both have zero total increment around the circle. In the first formula the normal part of $T_a$ can be discarded since $Y_v$ is tangent to the surface. Thus the variation of $S$ records the nonconstant part of the product of signed geodesic curvature and transverse speed on a ring.

## Exact test and reconstruction

Prescribe a phase $\gamma_t$ at $v=0$ in normalized arclength, so that the common material angle $\theta$ gives $\alpha_t=\theta+\gamma_t$ there. A necessary first condition is equality of the boundary lengths. Set
$$
 \chi_t(v)=\gamma_t-\int_0^v\frac{\bar S_t(w)}{f_t(w)}\,dw,\qquad
 F_t(v,\theta)=Z_t(v,\theta+\chi_t(v)).
$$
Define two functions on the common cylinder
$$
 A_t(v,\theta)=U_t(v,\theta+\chi_t),\qquad
 B_t(v,\theta)=S_t(v,\theta+\chi_t)-\bar S_t(v).
$$
Then the rings admit an exact common metric with the prescribed boundary comparison and material $v$ **if and only if** all three $f_t,A_t,B_t$ are independent of $t$. The reconstructed metric is
$$
 A_t^2\,dv^2+(f_t\,d\theta+B_t\,dv)^2.
$$

Indeed, assuming any exact solution, use the initial placement to make a single common change of coordinates. First normalize arclength on each ring, with the prescribed origin at the boundary. The restriction of each map to each ring is an oriented circle isometry, so all $f_t$ agree and in normalized arclength each comparison is a rotation depending on $v$. Now rotate the common coordinate by a function of $v$ vanishing at the boundary so the mean cross coefficient of the initial placement is zero. This is possible by the displayed scalar integral. Equality of the metrics forces the same mean to vanish at every time. The rotated second coframe has coefficient $S_t(v,\theta+\chi_t)+f_t\chi'_t$ on $dv$, with angular mean $\bar S_t+f_t\chi'_t$. Thus the specified $\chi_t$ is forced, including the integration constant. The two remaining equalities follow by the cross and meridional entries and positivity of $A_t$. Conversely the displayed reconstruction directly realizes the required maps. This argument is unchanged by first reparametrizing the physical $a$ in any smooth oriented manner, with the boundary phase transformed to mark the same point.

For a computed family use any reference coframe $A_*\,dv,f_*\,d\theta+B_*\,dv$ with positive diagonal. In those orthonormal coordinates the physical coframe matrix is
$$
 Q_t=\begin{pmatrix}
 A_t/A_*&0\\
 (B_t-(f_t/f_*)B_*)/A_*&f_t/f_*
 \end{pmatrix}.
$$
If the entries in order are $p,q,r$ (upper left, lower left, lower right), the relative Gram error is
$$
 \left|\frac{p^2+q^2+r^2}2-1\right|
 +\frac12\sqrt{(p^2+q^2-r^2)^2+4q^2r^2}.
$$
A natural nonradial target is furnished by $t=0$. This formula does not confuse subtracting angular shifts with removing an ambient rotation.

## Two ends and a special consequence for the oval

For a reflected waist use the signed extension $Y(-v,a)=\mathcal R Y(v,a)$ where $\mathcal R$ is height reflection. Then $\lambda,\alpha$ are even and $S$ odd, so the rotation correction is even. This preserves the regular reflection jets. At a pole write $r=1-v$. Sufficient regularity is
$$
 Y=P+rL n(a)+r^2 q(n(a))Z_0+O(r^3),\qquad L>0,
$$
where $n$ is the usual unit circle in the tangent plane, $Z_0$ its fixed normal and $q$ a quadratic form. Assume smooth polar remainders with uniform differentiated estimates, continuous in time. Then $\lambda=rL+O(r^3)$, $\alpha=a+O(r^2)$, $S=O(r^2)$ and $\chi=\chi(1)+O(r^2)$. Consequently the reconstructed horizontal term is a rotation and dilation on the material tangent plane plus $O(r^3)$, and the normal term remains quadratic to second order. The derivatives of the remainders in Cartesian coordinates have orders two and one. The longitude reconstruction therefore preserves $C^2$ closure and continuity into $C^2$. The angle at the pole is free, so the primitive need not vanish there. These hypotheses hold for the polar jets in the [horizontal support representation](./R940-horizontal-support-and-one-extra-shape-bound-suffice-for-the-full-closed-normal-tube.md) after passing to its material $v$. In lower regularity or without such pole behavior, smooth extension of the reconstructed maps must be checked separately.

If every **chosen ring** is symmetric under a fixed vertical reflection at its own time, with a continuous branch of fixed points at $a=0$ and $a\mapsto-a$ the reflection, then $U$ is even, $S$ odd and $\bar S=0$. For the moving oval choose $\gamma_t=\pi t/2$. In any exact solution of this kind, the common $A$ is even and the common $B$ odd about every angle $-\gamma_t$. Composing reflections gives invariance under an interval of rotations, hence $A$ is independent of $\theta$ and $B=0$. Conversely for a target of revolution these conditions reduce to matching just a common $f$, a common transverse speed depending on $v$ alone and vanishing $S$. In particular a nonradial search in this gauge must release the symmetry of the **foliation** or of the physical disk. The conclusion does not impose radial symmetry on the physical surface.

For the common radial search one can avoid all angular inverse solves: work at physical $a$, impose $S=0$ by the primitive, $U=L(v)$ and $f=f_*(v)$. These three residuals from an entire physical family have no free longitude terms. Preserving only ring lengths misses two of the three equations.
