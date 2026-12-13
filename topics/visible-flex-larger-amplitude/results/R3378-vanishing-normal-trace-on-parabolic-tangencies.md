# R3378. Remove arbitrary parabolic tangencies by a weighted flux trace

**Proved.** In R3370 drop the transversality hypothesis, with no replacement by a condition on the set of tangencies. Instead, near parabolic tangential null marks on the **open arcs**, assume that the second form of each limiting isometry is locally Lipschitz up to the arc on each side. There is no uniform Lipschitz constant over the limiting isometries in this assertion. At the finitely many vertices keep rank one when a null mark occurs. Keep R3370's other hypotheses, in particular local half-Hölder asymptotic lines on $k<0$, simple lines of each sign on their projections, orthogonality at double contacts, chamber support, symmetry, compactness and geometric margins. The conclusion is uniform small-error relative descent for the fixed R2151 and B metrics.

The new issue is that the total mass in a collar need not have the estimate (1) of R3370. We prove a weighted collar estimate and use a tangential integration by parts in comparing the two potentials. Throughout we argue by contradiction from a limiting equilibrium.

## Arc coordinates

Work off the exceptional points in R3374. Subdivide the finitely many analytic arcs also at isolated intersections with the mirrors, so that each local arc is either in a mirror or away from them. This is possible by analyticity up to the ends in each incident cell and the regular level test in R3326. Use a smooth coordinate $x$ along the arc and $y$ transverse, with $y=0$ on the arc. One can take ordinary round tubular coordinates. We use the intrinsic metric for Christoffel symbols and for the later curvature test. Write the material stress, with density included just once, as the symmetric matrix of measures
$$
 S=u\otimes u\,m-v\otimes v\,n=
 \begin{pmatrix} F&G\\G&H\end{pmatrix}.
$$
The flux in the two coordinate directions is $X_x F+X_y G,\ X_x G+X_y H$. We allow a simultaneous change of sign of $S$ and the flux in local estimates. Write $\mu=m+n$. Tangential and normal projection of the divergence equation yield
$$
 \partial_x F+\partial_y G=P,\qquad
 \partial_x G+\partial_y H=Q,\qquad
 aF+2bG+cH=0,                                                   \tag{1}
$$
where $P=-\Gamma^x_{ij}S^{ij}, Q=-\Gamma^y_{ij}S^{ij}$ and $a,b,c$ are the coordinate entries of the second form. In particular $|P|+|Q|\le C\mu$.

At a tangential null mark choose the sign so $F\ge c_1\mu$ on a small box, $c_1>0$. Indeed the mark has nonzero $x$ component, and the opposite mass, if present, is arbitrarily small relative to the first by the normal equation, rank one and orthogonality. Also $|c|$ is bounded below there. Put
$$
 t(x)=-b(x,0)/c(x,0),\qquad E=\{x:t(x)=0\}.
$$
The kernel on the arc is spanned by $(1,t)$. By the regularity assumption, $t$ is Lipschitz and
$$
 |H-2tG+t^2F|\le C|y|\mu.                                      \tag{2}
$$
In this box projection of $\mu$ onto $x$ after interior localization has bounded density. Apply the first equation of (1) with a cutoff as in R3370, using positivity of $F$. Thus bounded a.e. derivatives of Lipschitz functions of $x$ can be used against these measures by smooth approximation and dominated convergence.

## A flux with zero trace on the tangencies

Consider
$$
 j=(2tF-G,\ 2tG-H),\qquad
 \operatorname{div}j=2t'F+2tP-Q=:D,\qquad
 j^y=t^2F+O(|y|)\mu.                                          \tag{3}
$$
On either open side the measures $j^y$ have one-sided traces $\lambda_\pm$ at zero, locally finite and nonnegative. In detail, for a smooth compactly supported function $\phi(x)$, the projection onto $y$ of $\phi j^y$ has a BV density by (3). Use the one-sided limits of this density. Equivalently take its averages on $(0,h)$ or $(-h,0)$. In these averages the last error in (3) is $O(\mu\{0<|y|<h\})=o(1)$ on compact subboxes. Positivity gives the measure assertion. The same argument shows
$$
 \frac1h\int_{\alpha h<\pm y<\beta h}\phi(x)t^2\,dF
 \longrightarrow(\beta-\alpha)\lambda_\pm(\phi)
 \qquad(0<\alpha<\beta).                                       \tag{4}
$$

We claim $\lambda_\pm(E)=0$. Localize to a compact subset of $E$ and take a smooth $\chi$ equal to one on it, supported in its $2\delta$ neighborhood, between zero and one, with derivatives bounded by $C/\delta,C/\delta^2$. Then $|t|\le C\delta$ throughout this support. Put $w=\delta^2$ and on the upper side choose $\psi(y)=\psi_0(y/w)$ with $\psi_0(0)=1$, smooth, vanishing near and above 1, with integral zero on the positive half-line. Thus $\Psi(y)=\int_0^y\psi$ is supported in $[0,w]$, vanishes at zero and is bounded by $Cw$.

The absolute trace on $\chi$ is bounded by the absolute value of
$$
 \int_{y>0}\big(\chi\psi\,dD+\chi'\psi\,dj^x+
                                  \chi\psi'\,dj^y\big).
$$
This formula follows by applying (3) with an increasing ramp from zero to one on $(0,\epsilon)$ and passing to the limit. All terms except the one with $\chi'\psi\,G$ cost $O(\mu\{0<y<w\})$ by (3) and $\delta^2=w$. For the exceptional term test the first equation of (1) with $\chi'\Psi$. There is no boundary contribution since $\Psi(0)=0$, as also follows by the same ramp and finiteness on the open side. This gives
$$
 \int_{y>0}\chi'\psi\,dG
 =-\int_{y>0}\big(\chi''\Psi\,dF+\chi'\Psi\,dP\big).
$$
The right side again costs $O(\mu\{0<y<w\})$, which tends to zero even if the arc has mass. Reflect the test for the other side. This proves the claim.

## No mass on the arc

On $y=0$ both $G,H$ vanish as measures. Test (1) with $y\rho(y/\epsilon)\phi(x)$ for a smooth compactly supported $\rho$ equal to one near zero, then use dominated convergence. Now (2) and positivity force the arc part $F_0$ of $F$ to be supported on $E$. It is absolutely continuous in $x$, so $t'=0$ almost everywhere for $F_0$. Also $j$ has zero arc part. Splitting its divergence on the two open sides gives
$$
 D|_{y=0}=\lambda_+-\lambda_-,
 \qquad D|_{y=0}=\Gamma^y_{xx}F_0 .
$$
The first identity follows by testing separately up to the arc as above, the second by (1) and (3). The first difference gives zero on $E$.

At each accumulation point of $E$ on this arc, the intrinsic geodesic curvature $\kappa$ of the arc is nonzero. Indeed take the incident simple side of R3374. The intrinsic mixed entry $B$ in that proof vanishes along $E$, so its derivative there at an accumulation point is zero. R3374 gives $\kappa=-d/C^2\ne0$, with $d$ the one-sided inward derivative of Gaussian curvature and $C$ the intrinsic transverse entry of the second form. Thus $\Gamma^y_{xx}\ne0$ there, since vanishing would mean the acceleration of the coordinate curve is tangent. The isolated points carry no mass either. This proves $F_0=0$ and hence $\mu\{y=0\}=0$. Together with R3370 in the transverse boxes and linear growth at vertices it gives $\mu(Z)=0$ for the entire parabolic set $Z$.

## Comparison at the collar boundary

Take a compact subbox as above. Use $\chi_h=\eta(y/h)$ with $\eta$ smooth, one for $|y/h|\le1$, zero for $|y/h|\ge2$, between zero and one. Allow a fixed nonnegative smooth localization $\zeta$ in this box. Compare the R3370 potentials at radii $s\le r=\epsilon h$ and $r$, choosing $\epsilon>0$ fixed so small that the averaging balls on the transition annuli, even enlarged by a fixed translation factor, lie in
$$
 A_h=\{h/2<|y|<3h\}.
$$
Write $D_1=Y_s-Y_r$, $D_2=Y_s+Y_r$. Both are uniformly bounded on the subbox by (3) of R3370, also for $D_2$ by using the mean on a fixed larger box. The bounds (2) there apply with distances $O(h)$ from $Z$ by exactly the same sequential argument. In particular all terms where the exterior derivative hits $\zeta$ or $X-p_C$ in comparing $\int_C\zeta\chi_h(J_s-J_r)$ are $o(1)$. The mirror boundary vanishes as in R3370. We must bound terms of the form
$$
 \int \zeta\,h^{-1}\eta'(y/h)(X-p_C)\cdot
                         (D_1\times\partial_xD_2)\,dx\,dy.       \tag{5}
$$
If the arc lies in a mirror the two transition annuli do not meet it.

Let $\Pi$ project away from the world line $X_x(x,0)+2t(x)X_y(x,0)$. It is Lipschitz in $x$. For $j=s,r$, in the transition annuli,
$$
 |\Pi\partial_xY_j|\le C\big((t^2+h)\mu\big)_j.                  \tag{6}
$$
Indeed the unsmoothed derivative is up to sign $X_xG+X_yH$. Use (2), change the frame and $t$ by $O(h)$ and average. The averaging of a one-form under rotations differs in these coordinates from componentwise averaging by $O(j)\mu_j$, since the coordinate Jacobians are identity plus $O(j)$ and we may use a smooth positive round density to express all the measures. This also explains the harmless chart density factors in the displayed bounds.

Insert a fixed cutoff $\rho$ in $x$, supported near $E$ and one on a smaller neighborhood of $E$ in the subbox. Outside this cutoff, use the transverse estimate of R3370 on compact subarcs, giving $o(1)$ in (5) with $\rho$ fixed. Inside it, bound the part with $\Pi\partial_xD_2$ by (6). In the remaining part only $\Pi D_1$ contributes to the cross product. Integrate the $x$ derivative by parts off $D_2$. The factor $\eta'(y/h)$ is independent of $x$. The derivative on $D_1$ is then projected by $\Pi$, and costs (6) again. Derivatives on the frame and the fixed coefficients cost at most
$$
 \frac{C_\rho}{h}\int_{\{h<|y|<2h\}} |D_1|\,dx\,dy
 \le C_\rho\mu(A_h)=o(1).                                      \tag{7}
$$
Here and below enlarge the compact interval in $x$ slightly inside the box. The last inequality is local BV translation: for a rotation of size $j$, integrate the derivative along its rotation path of length $O(j)$, use bounded Jacobians and $|dY|\le C\mu$, then average. Approximation by smooth local convolution proves the same inequality for BV, with room in $A_h$ for the approximation. Apply it to each difference from $Y$.

The remaining upper bound is a constant, independent of $\rho$ between zero and one, times
$$
 \mu(A_h)+h^{-1}\int_{A_h}\widetilde\rho(x)t^2\,dF
$$
using $F\ge c_1\mu$ and any smooth cutoff $\widetilde\rho$ equal to one on a neighborhood of the support of $\rho$. By (4) and the zero trace on $E$, its upper limit tends to zero as the fixed neighborhoods shrink after $h\downarrow0$. This proves that (5) tends to zero uniformly in $s\le r$.

## Coarse scale sign and conclusion

At radius $r$ within this collar, up to a common smooth positive density factor, the two flux columns are given by $[X_x,X_y]$ times the symmetric matrix of componentwise averages $F_r,G_r,H_r$, with error $O(h)\mu_r$ in each column. Use the same coordinate observation as for (6). By (2),
$$
 F_r H_r-G_r^2=-(G_r-t(x)F_r)^2+O(h)\mu_r^2 .
$$
Thus $J_r$ is bounded above by $Ch\mu_r^2$ near any double contact, by the strict chamber support there and the orientation in R3190. Indeed the change from flux columns to the two potential derivatives has determinant one. In boxes with just one sign present the averaged matrix is semidefinite, so its determinant is also nonnegative and the absolute bound follows without support. The integrated upper bound vanishes by $\mu_r\le C/r$ and $\mu(Z)=0$.

Use the finite-point cutoffs of R3374 first, with radius fixed. Away from their plateaux use a partition of unity along the remaining arcs and the preceding local strip cutoffs with those fixed multipliers. On the other boxes use R3370 directly. The sum is one near the remaining zero set, with the fixed point cutoffs included by multiplying the partition by their complement. The coarse radii can differ since every comparison ends at the same $s$ below them all. We have therefore recovered the upper bound (4) of R3370 with vanishing errors, first for $h\downarrow0$ and then for the point radii tending to zero. Apply its weighted complementary argument at dyadic $s\downarrow0$ before those limits. We have already proved zero parabolic mass. The same contradiction to a nonzero equilibrium and the R3242 descent conclusion follow.

This removes all angle, isolation and curvature-ratio tests at the price of local Lipschitz second forms near the tangencies. It gives no quantitative onset and does not prove that the numerical refinements maintain the limiting hypotheses.
