# Exact weighted angular energy on both new receiving disks

Use the [two new constant-radius cuts](R634-two-actual-parallel-cuts-with-hemispherical-normal-data.md), or a positive rotational disk of the same kind with $u=w_r>0$ from the regular center to $r=L$, positive axial normal data and one-turn tangent projection. Let $F=p\cdot X$ be a genuine matching height. Write
$$
 v=F_\theta/w=p\cdot V,\quad A=F_r=p\cdot U,\quad z=p\cdot N,\quad
 Q=w\,II(V,V),\qquad q=\sqrt{1-u^2},\qquad c=K/u^4.
$$
Use $\langle\cdot\rangle$ for angular mean. With all right hand quantities evaluated on the incident circle, the **full angular energy** satisfies
$$
 3\int_0^L c_r(r)\langle F_\theta^2\rangle\,dr
  = u^{-3}\left\langle
     2Qz(A-q)-u(A-q)^2+
       (u+3K w^2/u)v^2
             \right\rangle=:E_b .                                      \tag{1}
$$
In the two round interiors $K=(1-u_b^2)/w_b^2$ is constant, hence $c_r=4K^2 w/u^5>0$ away from the pole. Formula (1) uses only the incident first and second spatial data on the rim. It also applies to any test of the [weak one-sided criterion](R634-a-one-sided-weak-darboux-test-on-both-actual-parallels.md), by its automatic regularity.

## Cancellation of the unknown meridional energy

For any scalar $h$ on the disk and any smooth radial weight $\eta$ write $b=h_r$ and $y=h_\theta/w$ at its edge. Twice integrating by parts gives
$$
\begin{aligned}
 2\int_D\eta(\det_g\nabla^2 h+K|dh|^2)\,dA
 &=\int_D(3K\eta\,g-\operatorname{cof}\nabla^2\eta)(\nabla h,\nabla h)\,dA\\
 &\quad+\oint[\eta(\kappa(b^2+y^2)+2b\,\partial_s y)
                       +\eta_r y^2]\,ds .
\end{aligned}
$$
Indeed $W=(\Delta h)\nabla h-\nabla^2 h\,\nabla h$ has divergence $2\det_g\nabla^2 h-K|dh|^2$. Integrate $-\nabla\eta\cdot W$ once by parts on each term, using $\nabla^2 h\,\nabla h=\nabla |dh|^2/2$. Its boundary contribution is $\eta_r(|dh|^2-b^2)$. The remaining edge term is $\eta W\cdot\nu$ integrated once along the circle, since $\eta$ is constant there.

Use $h=F-F_*$ with $(F_*)_r=q$, the height of the rotational comparison. The eigenvalues of its Hessian are $uKw/q,uq/w$. The linear part of the difference of the two exact Darboux equations, multiplied by $\eta=u^{-3}$, equals
$$
 \eta(\operatorname{cof}\nabla^2 F_*:\nabla^2h+2Kq h_r)
  =\operatorname{div}(\eta\,\operatorname{cof}\nabla^2 F_*\,\nabla h).
$$
This follows from $\operatorname{div}\operatorname{cof}\nabla^2 F_*=-K\nabla F_*$ and $\eta_r=3Kw/u^4$. In the previous quadratic formula the radial coefficient is $3K\eta-\eta_r u/w=0$, while the angular coefficient is $3K\eta-\eta_{rr}=-3w c_r$. The linear boundary contribution after multiplication by two is $2\eta uq b/w$. Use $b=A-q$, $y=v$, $\kappa=u/w$ and $w\partial_s v=Q z-u A$. The sum is exactly (1). Every step is valid also at the center by smoothness of the radial reference.

## Bounds in terms of the incident curve

Suppose $c_r\ge0$. For the threefold data the following prices require no solution of an interior PDE. Put
$$
 d=\langle |F_b-\langle F_b\rangle|^2\rangle^{1/2},
 \qquad V_*=\max |(F_b)_\theta|,\qquad D_0=\max F_b-\min F_b .
$$
Then
$$
 27\int_0^L c_r(d-(L-r)/2)_+^2\,dr
 \ \le\ E_b\ \le\
 3\int_0^L c_r\,\min\{V_*^2,\;D_0\,w u\}\,dr .                 \tag{2}
$$
To see the symmetry and the upper controls, the positive axial normal bound in the disk follows by total curvature as in the weak criterion. Hence $\nabla^2F=z\,II$ is positive definite. Any two such solutions with common height trace coincide by the maximum principle applied to their averaged cofactor equation with bounded drift. Threefold symmetry of the data therefore holds inside and $\nabla F(0)=0$. Radial convexity gives $0\le F_r<1$. Consequently $F_b-F(r,\cdot)$ lies in $[0,L-r]$ so its standard deviation is at most $(L-r)/2$. The triangle inequality and the frequency-three Poincaré inequality give the lower bound.

The same comparison applied to angular translates controls both $\max |F_\theta|$ and the height oscillation by their respective rim values. Angular Hessian positivity gives $F_{\theta\theta}+wu F_r>0$. Integrating against $F-\min_\theta F$ on the latitude yields $\langle F_\theta^2\rangle\le wu D_0$ by parts. This proves (2). In particular a nonconstant true height trace forces $E_b>0$ for each round cap. The identities do not establish existence from any finite set of angular observations.
