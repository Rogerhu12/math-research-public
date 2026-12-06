# R482. The northern scalar mean follows from spherical holonomy near a regular threefold pole

Let $g=w^2(d\tau^2+d\theta^2)$ on a cylindrical neighbourhood of a polar cut of a rotational sphere, and let $u=w_\tau/w$. Consider two actual threefold centered scalar solutions defined up to this cut from opposite poles. Both filling domains are disks, including the one that may contain a mixed-curvature band. Assume $v>0$, $W=2v-|\nabla_g v|^2>0$, and
$$
 F=\det_g(\nabla_g^2v-g)-K_gW=0.
$$
The solutions have a common boundary value $v(\theta)$ and a common mean-free boundary derivative $P_{\ne0}p$, with $p=\partial_\tau v$ in the same material direction on both sides. All scalar quantities here are smooth enough for ordinary spherical development. The holonomy argument also applies directly to the radial projection of a given $C^2$ isometric immersion transverse to its radial lines.

**Conclusion.** In the explicit near-pole window below the two means of $p$ coincide. Thus this row can be omitted from the true nonlinear two-pole matching problem and an axial-center gauge can be imposed. The finite Galerkin or approximate-cap equations do not automatically satisfy the omitted row.

## The unit spherical metric of a centered solution

Set $r=\sqrt{2v}$, $\widetilde g=g-dr\otimes dr$, $s=1-|\nabla_g r|^2=W/r^2$, and
$$
 \bar g=r^{-2}\widetilde g=\frac g{2v}-\frac{dv\otimes dv}{(2v)^2}.
$$
Writing $H=\nabla_g^2r$, the Gauss equation for the spacelike graph of $r$ in $(M,g)\times(\mathbb R,-dt^2)$ yields $K_{\widetilde g}=K_g/s-\det_g H/s^2$. Also $\nabla_{\widetilde g}^2r=H/s$. This follows by subtracting the two Christoffel symbols for $\widetilde g=g-dr^2$. In particular $|\nabla_{\widetilde g}r|^2=(1-s)/s$. The conformal curvature formula gives
$$
 K_{\bar g}-1
 ={r^2K_g\over s}-{r^2\det_g H\over s^2}
        + {r\,\operatorname{tr}_{\widetilde g}H\over s}-{1\over s}
 =-{F\over s^2}.
$$
The last equality uses $\nabla_g^2v-g=rH-\widetilde g$ and $\det_g\widetilde g=s$. Therefore each true disk develops by a local isometry to the unit sphere, including through any changes of type of its original centered equation. For a realized immersion the developing map can be chosen to be $Y=(X-O)/|X-O|$.

## The cut-frame equation

On the common cut write $R=2v$, $h=v_\theta$, $D_0=Rw^2-h^2$, and $T=D_0-p^2>0$. A developed boundary curve has spherical speed
$$
 \lambda=\sqrt{D_0}/R .
$$
Choose its conormal towards increasing material $\tau$, on both sides. A target-space reflection if necessary allows the direct frame $(Y,t,\nu)$ with $t$ its unit tangent and $\nu=Y\times t$. Its equations are
$$
 Y'=\lambda t,\qquad t'=-\lambda Y+\Gamma\nu,\qquad
 \nu'=-\Gamma t.
$$
In any cut coordinates the signed turn rate towards that conormal is
$$
 {\partial_\theta\bar g_{\tau\theta}
  -\frac12\partial_\tau\bar g_{\theta\theta}
  -\frac{\bar g_{\tau\theta}}{2\bar g_{\theta\theta}}\partial_\theta\bar g_{\theta\theta}
   \over\sqrt{\det\bar g}}.
$$
The entries here are $\bar g_{\theta\theta}=D_0/R^2$, $\bar g_{\tau\theta}=-ph/R^2$ and $\sqrt{\det\bar g}=w\sqrt T/R^{3/2}$. Substitution cancels $p_\theta$ and gives the exact formulas
$$
 \Gamma(p)={w\sqrt R\over\sqrt T}
       \left({p(w^2-v_{\theta\theta})\over D_0}-u\right),\qquad
 {d\Gamma\over dp}={-w\sqrt R\,(v_{\theta\theta}+up-w^2)\over T^{3/2}}.
$$
The numerator in the last formula uses the conformal $\theta\theta$ component of $\nabla_g^2v-g$. In particular the angular speed $\lambda$ stays fixed on the entire affine line $p_c=p_*+c$ selected by the matching of $p^\circ$.

## The same principal angle and an explicit uniqueness window

Let $L=2\pi/3$. Each disk is simply connected and its oriented developing map intertwines $\theta\mapsto\theta+L$ with a proper rotation of the target sphere. This rotation fixes the developed pole. Its derivative at the pole is conjugate to the $120^\circ$ material action on the tangent plane, since the developing differential is an isometry there. Its principal angle is therefore exactly $2\pi/3$ for either filling. The sector frame transfer $M$ has this same principal angle, including when the two disks use different initial target frames.

Let $p_*$ be the cut derivative of either genuine filling. The other has $p_*+c_1$. On the closed interval between $0$ and $c_1$, assume
$$
 D_0-p_c^2>0,\qquad v_{\theta\theta}+up_c-w^2<0,\qquad
 \int_0^L\lambda\,d\theta\le\tfrac12,\qquad
 \sup_c\int_0^L|\Gamma(p_c)-\Gamma(p_*)|\,d\theta<\pi/6 .
$$
The last assumption follows, for example, from a bound on $|c_1|\int_0^L\sup_c|\partial_p\Gamma(p_c)|\,d\theta$. These are local conditions on actual cut traces. The spherical length tends to zero at a regular pole with $r$ bounded below. For a fixed cut with strict $T>0$ and negative $\theta\theta$ component, the remaining conditions on $c_1$ hold in a neighbourhood of zero.

Choose a common initial frame, and integrate the frame equations with $p_c$. Write $\alpha_c$ for the principal angle of $M_c$. The bi-invariant rotation-angle distance from $M_c$ to $M_0$ is at most $\int|\Gamma(p_c)-\Gamma(p_*)|$. This follows by differentiating the product of the two frame paths with one inverse and integrating its angular velocity. Thus $\pi/2<\alpha_c<5\pi/6$. Let $e_c$ be the continuous unit axis in the oriented principal-angle representation. Variation of the frame equation gives
$$
 {d\alpha_c\over dc}=\int_0^L(e_c\cdot Y_c(\theta))\,
                       \partial_p\Gamma(p_c(\theta))\,d\theta .
$$
Indeed the variation of the generator is rotation about the moving vector $Y_c$ by $\partial_p\Gamma\,dc$. Its transported integral is the angular-vector representation of $(\partial_cM_c)M_c^{-1}$. The derivative of the principal angle is its component along $e_c$.

Put $l=\int_0^L\lambda\,d\theta$. Since $|M_cY_c(0)-Y_c(0)|\le l$,
$$
 |e_c\times Y_c(0)|\le l/(2\sin(\alpha_c/2))\le l/\sqrt2 .
$$
Every point of the small sector curve lies within Euclidean distance $l$ of $Y_c(0)$. Hence $|e_c\cdot Y_c(\theta)|\ge\sqrt{1-l^2/2}-l>2/5$. The sign is constant on the parameter interval and along the sector. As $\partial_p\Gamma>0$, the sector angle is strictly monotone in $c$. Both genuine endpoints have angle $2\pi/3$, so $c_1=0$. Equality of the two full scalar Cauchy traces follows. Where $v_{\theta\theta}+up-w^2\ne0$, the centered equation recovers $v_{\tau\tau}$ from these traces, also matching the normal second derivative.

## The axial gauge

At a realized threefold star-shaped sphere the pole positions lie on the common symmetry axis. Varying $O_z$ changes $v=(1/2)|X-O|^2$ by $\partial_{O_z}v=O_z-X_z$. Thus the derivative of the difference of its two polar values is the signed separation of the pole heights. It is nonzero for distinct points on this axis. At two sufficiently small cuts the corresponding derivative of the difference of the angular means is the signed difference of their mean heights, which remains nonzero. This removes the axial translation at a genuine solution. The result alone neither constructs the positive-cap scalar Dirichlet maps nor proves that a finite solver has vanishing residual in the complete equations.
