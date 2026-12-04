# One registered Gauss field gives one clamped Cartesian annulus and an explicit bound on its actual metric

**Proved construction.** For the [complete family of registered normal directions on the repaired smaller-core material](R938-a-complete-family-of-Gauss-directions-joins-both-true-rims-on-the-repaired-smaller-core-metric.md), an interior angular phase fixes the actual tangent frames on both ends. The remaining vector curl supplies one Neumann problem. Its Fourier coefficients control the metric of an explicit Cartesian position with *all six true end jets*. The construction applies to an arbitrary smooth rotational annulus meeting the same hypotheses. A curvature sign corrected in a Gauss map does not by itself make this metric bound small.

## Fixing the full receiving frame with one interior phase

Use $g=P(y)^2(du^2+dy^2)$, ordered positive coordinates $(u,y)$ and the outward normal as in the [complete Gauss chart](R938-a-complete-family-of-Gauss-directions-joins-both-true-rims-on-the-repaired-smaller-core-metric.md). Put $t=-P_s$, where $ds=P\,dy$. Write $u=c(y)+J(y,\Theta)$, $J=\int_0^\Theta j(y,\sigma)d\sigma$, with $Z_y|_\Theta=t_yj$, $\langle Z\rangle_\Theta=t$. Let $b=(1-Z^2)^{1/2}$ and use the positive orthonormal sphere frame $e_\Theta,e_Z$ in increasing longitude and increasing height. If $U$ denotes the parallel identification of the material tangent plane with $N^\perp$ fixed by the true left frame, then writing
$$
 e=U(P^{-1}\partial_u)=\cos\phi\,e_\Theta+\sin\phi\,e_Z,\qquad
 T_1=U(P^{-1}\partial_y)=-\sin\phi\,e_\Theta+\cos\phi\,e_Z
$$
gives $d\phi=t\,du-Z\,d\Theta$. This follows either by projecting the two frame derivatives or directly from the spin connections $-P_s\,du$ and $Z\,d\Theta$. With $W_0(y,\Theta)=\int_0^\Theta Z(y,\sigma)d\sigma$ its primitive is
$$
 \phi=tJ-W_0+\phi_0(y),\qquad \phi_0'=t c'.
$$
The angular mean identity cancels its period. All data here are from the direction field and the metric. No spatial frame ODE in both variables is needed.

At the right rim $U$ and the genuine tangent identification differ by just a constant rotation in their oriented planes: both are parallel along that circle. Replace $c$ by $c+\lambda h$ with a smooth compactly supported $h$ and $\int t_y h\ne0$. This preserves the whole registered normal and its derivatives on both hard collars; the latitude labels in the interior change. The receiving phase changes by $-\lambda\int t_y h$. Choosing $\lambda$ once therefore registers both full tangent frames. Such an $h$ exists on the smaller-core annulus since $K_g$ is nonzero on an open region. A large required phase adjustment can impose a geometric cost inside the annulus, which the construction below measures.

## One actual spatial position and the full endpoint adjustment

In the original $(y,u)$ labels set $a=P T_1,\ b_1=P e$, two Cartesian columns. Let
$$
 F=\partial_y b_1-\partial_u a,\qquad S=\partial_y a+\partial_u b_1.
$$
Parallelism cancels both tangential parts. In particular $F$ is the world-vector torsion residual and $P^{-2}S=-\operatorname{tr}(U^{-1}dN)N$ is a signed normal force. Its matrix $A=U^{-1}dN$ has $\det A=K_g$. For singular values $s_1\ge s_2$, with $\tau=A_{12}-A_{21}$ in any positive orthonormal frame,
$$
  (\operatorname{tr}A)^2+\tau^2=\|A\|_{\rm F}^2+2K_g
       =(s_1+\operatorname{sgn}(K_g)s_2)^2 .
$$
If $s_1\le B$, this is at most $(B+K_g/B)^2$; for $K_g>0$ it is at least $4K_g$. No symmetry of $A$ is assumed before solving for the position. The sign choice of $\tau$ does not enter the following world-vector estimates.

Solve the single periodic Dirichlet problem $\Delta X=S$, $\Delta=\partial_y^2+\partial_u^2$, with the two true end positions $X_L,X_R$. This position minimizes $\int(|X_y-a|^2+|X_u-b_1|^2)$ among all positions with those end values. The already registered frames give $b_1(i,\cdot)=\partial_u X_i$ at each end $i=0,T$, hence $\int F\,dy\,du=0$. Let $W$ solve $\Delta W=F$ with $W_y=0$ at both rims and mean zero, and put
$$
 c_*=\frac{\langle X_R-X_L\rangle_u-\int_0^T\langle a\rangle_u\,dy}{T}.
$$
The exact error fields are
$$
 X_y-a=c_*+W_u,\qquad X_u-b_1=-W_y.                                      \tag{1}
$$
Indeed, their flat divergence is zero and their scalar curl is $-F$ componentwise. The proposed right sides have the same divergence, curl and zero angular component on both ends. The remaining periodic harmonic one-form is constant in its radial component and zero in its angular component; this follows by a Fourier expansion or by integrating its scalar potential with constant Dirichlet boundary values. Taking the angular mean and integrating in $y$ gives $c_*$. In particular when the receiving position is translated, $c_*$ changes by exactly that translation divided by $T$; neither $U$ nor $F$ changes. For a free pole, setting $c_*=0$ gives its preferred translation directly, and projection onto an allowed convex pole-position set minimizes $|c_*|$ there.

At either end the second radial derivative of $X$ is already the true one: $X_{uu}=\partial_u b_1$ there, so $X_{yy}=\partial_y a$ there. The latter equals the true radial second trace by the common metric connection, the matched tangent frames and the registered first derivatives of $N$. Its first radial error is $E_i=c_*+W_u(i,\cdot)$. Correct just this error. For each integer angular frequency $k$ use $w_k=\min(T/3,1/\max(1,|k|))$ and
$$
 h_{i,k}(y)=(y-i)\chi(|y-i|/w_k),
$$
where $0\le\chi\le1$ is a fixed smooth cutoff equal to one near zero and zero on $[1,\infty)$. Subtract $\sum_{i,k}h_{i,k}(y)(E_i)_k e^{iku}$ from $X$. The supports at the two ends are disjoint. At its own end the new term has radial jets $(0,(E_i)_k,0)$; at the other it is identically zero. Thus the corrected $\widehat X$ has all three primary radial traces, their actual angular derivatives, and the entire original boundary two-jets on both sides. It is a single Cartesian annulus. Equations (1) also allow evaluation by a radial integral from $X_L$ with the same unique choice of $c_*$.

## A bound calculated directly from the world curl

Use normalized Fourier coefficients in $u$, write $M_k=\sup_y|F_k(y)|$ and $C_\chi=1+\|\chi'\|_\infty$. Set $A_1=2\sum_{k\ge1}M_k/k$ and $p_-=\min P$. Then
$$
 \|\widehat X_y-a\|_\infty\le(1+C_\chi)(|c_*|+A_1),\qquad
 \|\widehat X_u-b_1\|_\infty\le TM_0/2+2A_1 .                            \tag{2}
$$
For $k>0$ the zero-Neumann kernel of $\partial_y^2-k^2$ is
$$
 -\frac{\cosh(k\min(y,z))\cosh(k(T-\max(y,z)))}{k\sinh(kT)} .
$$
Its absolute integral in $z$ is $1/k^2$. The corresponding first $y$ derivative has integral of its absolute value $2\sinh(ky)\sinh(k(T-y))/(k\sinh(kT))\le\tanh(kT/2)/k$. At $k=0$ the two Neumann conditions give $|W'_0(y)|\le\min(y,T-y)M_0$. These facts in (1) bound its radial error by $|c_*|+A_1$ and its angular error by $TM_0/2+A_1$. Each nonzero endpoint mode obeys $|(E_i)_k|\le M_k/k$ and the zero mode is exactly $c_*$. Since $|h'_{i,k}|\le C_\chi$ and $|k h_{i,k}|\le1$, the displayed clamp introduces no loss of an angular derivative in (2).

Let $\delta$ be the square root of the sum of squares of the two right sides of (2), divided by $p_-$. At every point the complete normalized Gram error of $\widehat X$ is at most $2\delta+\delta^2$, since $(a/P,b_1/P)$ is an orthonormal pair and the operator error of the two columns is at most $\delta$. With $\sum_{k\ge1}M_k<\infty$ the second-derivative terms of the corrections converge absolutely: $|h_{i,k}''|\le(2\|\chi'\|_\infty+\|\chi''\|_\infty)/w_k$, and the mixed and angular second terms have the same $O(M_k)$ scaling. The Neumann equation bounds $W''_k$ by $2M_k$. Smooth angular fields with uniformly bounded angular derivatives of the required orders satisfy these hypotheses. Radial piecewise smooth fields that match with the stated derivatives give the same formulas by integration across the joins.

For the actual repaired material, the true metric, both end frames and both end curves enter before computing $F$ and $c_*$. This provides a complete physical trial even when its metric error is large. If $F=0$ and the preferred translation is allowed, the construction gives the exact induced metric. In that case $A$ is symmetric and $s_1$ is the maximum absolute principal curvature. Spatial embedding, diameter, and the full ordered normal-ball inequalities still require the actual position. Uniform bounds for the true curl, two jets, geometry and fixed mark are needed for a completed family; no such global numerical bounds are claimed for either of the previously returned Poisson bodies.
