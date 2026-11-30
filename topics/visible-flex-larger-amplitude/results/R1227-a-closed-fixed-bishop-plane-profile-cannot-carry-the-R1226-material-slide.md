# R1227. A closed fixed Bishop-plane profile cannot carry the R1226 material slide

Consider a proposed torus obtained by completing the straight rulings of R1226 to a common closed plane profile in their Bishop planes. The question here is whether its *static* complete induced metric can extend the angular shift of that annulus by a one-parameter family of intrinsic isometries. The infinitesimal angular shift already fails the periodic Killing equations.

Use the actual width $L=3$, the positive parameter $0<t\le1$, and the R1226 notation. The angular unit vector is $Y$, the transverse unit vector is $X$, and the ruling direction is
$$
 E=(X+pY)/\sqrt{1+p^2},\qquad p=[tJ(u+\pi/2)-tJ(u)]/3 .
$$
The surface normal is $N$. The unit vectors $E,N$ have derivatives along their common perpendicular $D=E\times N$ only: $R'=p'Y$ for $R=X+pY$, and $N'=a(-Y+pX)$ is perpendicular to both $E$ and $N$. Thus the planes $\operatorname{span}(E,N)$ have a frame without in-plane spin. In these planes the lower boundary $\Gamma_0$ can be replaced by a transverse origin $\gamma=\Gamma_0+\lambda E$ with $\gamma'$ parallel to $D$: set $\lambda'=-\Gamma_0'\cdot E=-\rho_0p/\sqrt{1+p^2}$. This derivative is odd and periodic, so the origin closes. The arbitrary integration constant only changes the place from which a planar profile is measured.

In the proposed completion let $c(v)=(c_1(v),c_2(v))$ be a regular closed plane profile, parametrized by arclength of period $P>0$. The surface is
$$
 \gamma(u)+c_1(v)E(u)+c_2(v)N(u).
$$
Assume it is an immersion and one straight side of the profile contains the given band rulings. The $v$-derivative has length one and the $u$-derivative is parallel to $D$, hence the global metric in these periodic coordinates is $dv^2+H(v,u)^2du^2$ with $H>0$. On the straight side orient $v$ so its unit direction is $E$. The actual boundary of the annulus may be a graph in these coordinates; the argument uses its open straight-ruling region.

Write any differentiable infinitesimal isometry as $A\partial_v+B\partial_u$. The $vv$ and $vu$ entries of its Lie derivative of the metric give
$$
 A_v=0,\qquad A_u+H^2 B_v=0 .
$$
The first gives $A=A(u)$. Integrate the second after dividing by $H^2$ around the *physical closed* profile at fixed $u$. Since $B$ is single-valued and $\int_0^P H^{-2}\,dv>0$, it follows that $A_u=0$. Thus its speed in the profile direction must be one constant over the whole torus.

On the straight region the required physical material generator is $F_q=fY$. Its speed along $E$ is $fp(u)/\sqrt{1+p(u)^2}$. This vanishes on the axes and is strictly positive in the first open quadrant by R1226 (1). It cannot be that constant. Multiplying the clock by a nonzero speed or reversing the profile orientation leaves the contradiction. This excludes the static fixed-profile completion with the prescribed slide for every indicated $t$. The two actual flat sheets obtained by parallel displacement remain locally usable. A return that deforms in physical space with the phase, or lacks this common closed-profile metric, has a different compatibility problem. The argument gives no numerical tolerance floor.
