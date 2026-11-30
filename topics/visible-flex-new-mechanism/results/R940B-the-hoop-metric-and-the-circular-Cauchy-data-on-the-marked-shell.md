# R940B. Exact hoop metric on the moving cap, two-jet formulas and the condition on every circular rim

Use the R940B material, with meridian coefficient $m(t)>0$ and angular coefficient $D(t)^2$ on a regular moving chart. The original upper marked disk is separately fixed pointwise.

## A restriction on the Cauchy data

An exact R940B realization attaining the stationary-frame displacement cannot have the marked rotational position and rotational transverse derivative together on even one complete central latitude. Indeed $|D_t|/m\le4\pi/(512L)<1$ on the central tube. The reference $D,m$ extend real analytically from either side of each of finitely many transition points. The two superellipse caps have regular analytic meridians up to a separate analytic parameter at each end. In the interior their meridional tangent has both axial and radial components nonzero, so $|D_{\rm arclength}|<1$. Taking the outer parallel preserves the tangent direction. At their cylindrical joins the radial speed is zero. The actual metric and meridian parameter satisfy the two-jet and finite-partition assumptions of [R927, §1](R927-propagation-across-all-curvature-layers-of-the-two-rim-frozen-material.md). Apply its full periodic uniqueness statement toward both ends, up to the last flat circles by continuity. This also allows a rigid transform of the initial rotational Cauchy data and either consistent choice of axis orientation.

All circles and material angles are now those of the same surface of revolution, through both planar wing boundaries. In the lower planar disk every point is on a straight chord of its outer circle. In the upper planar annulus outside the stationary core, take the straight chord through the point perpendicular to its planar radius. This chord stays outside the inner disk. The length of its image equals the distance between the actual outer endpoints. Equality in the Euclidean length inequality fixes each point of its image by the arclength parameter. This anchors the axis and angular labels to the upper stationary plane and fills the lower circular disk. On this realization rotation of the remaining angular material and the opposite ambient rotation preserve the entire image, hence the stationary-frame Hausdorff displacement is zero. The theorem applies to a jointly circular complete Cauchy datum. Noncircular positions or nonrotational transverse derivatives release it. The result gives an exact obstruction with those data; it supplies no positive numerical lower bound for the metric error with approximate data.

## Exact circumference and angular speed

Let $X(t,u)$ be any regular $C^2$ moving surface with true periodic angle $u$. Define on each latitude
$$
 v=|X_u|,\quad T=X_u/v,\quad L=\int_0^{2\pi}v\,du,\quad C=L^{-1}\int_0^{2\pi}Xv\,du,\quad
 \lambda=2\pi D/L,\quad p=\frac{2\pi}{L}\int_0^u v\,du.
$$
The map to $p$ has degree one and derivative $2\pi v/L>0$. Writing $u(t,p)$ for its inverse, set
$$
 Z(t,p)=C(t)+\lambda(t)[X(t,u(t,p))-C(t)] .
$$
Then $|Z_p|=D$ identically and all curves close. This changes the spatial size when $\lambda\ne1$. A second center shift $c(t)$ and common angular shift $\beta(t)$ also preserve this exact angular metric. Both cap charts use their own actual $D(t)$ and the same operation. The normalization is intrinsic to each labelled curve with an agreed angle-zero ray. A common meridian-chart change gives the same construction and the corresponding chain rule at a join. On a planar wing obtained from an in-plane circular disk by an isometric developable bend, $v=D$ and $\lambda=1$ identically. There $Z=X$, including the planar overlap of the fixed upper disk. Near the moving lower pole the R940B curves are true circles in one plane, up to their common rigid pose; the apparent polar singularity is removed in Cartesian coordinates. These statements concern the new actual surface. Its diameter and both families of normal balls must be checked after changing its size or center.

No third spatial derivative is needed to define the full second jet. Put
$$
 b=T\cdot X_{tt},\qquad
 w=\frac{|X_{tu}|^2-(T\cdot X_{tu})^2}{v}-T_u\cdot X_{tt},
 \qquad T_u=(I-TT^\top)X_{uu}/v .
$$
For $P(t,u)=\int_0^u v$ one has $P_t=\int_0^u T\cdot X_{tu}$ and
$$
 P_{tt}=b(t,u)-b(t,0)+\int_0^u w .
$$
For smooth $X$ this is integration by parts. A $C^2$ periodic approximation in the $C^2$ norm, on each compact collar with $v>0$, gives uniform convergence of the right sides and of the lower derivatives. It proves the same classical derivative for $C^2$ data. In particular $L_{tt}=\int w$. For $J=\int Xv$,
$$
 J_{tt}=\int\{X_{tt}v+2X_t v_t+Xw-X_u b\}.
$$
These identities, the quotient rule for $C=J/L$, and ordinary implicit differentiation give both derivatives of the inverse angular map. They justify an all-latitude $C^2$ construction at the actual field level. Sampling these integrals is a numerical approximation.

## Center velocities and the remaining two metric entries

Write $Y=c(t)+Z(t,p+\beta(t))$ and $T=Z_p/D$ in the already normalized latitude. With $v_c=c'(t)$ and $\omega=\beta'(t)$, the exact zero mixed condition at every angle becomes
$$
 v_c\cdot T+D\omega=-Z_t\cdot T .
$$
When it holds, the radial metric equals $|v_c+Z_t|^2-D^2\omega^2$. Thus exact radial speed independent of angle gives another linear equation for every angle,
$$
 2v_c\cdot(Z_t-\langle Z_t\rangle)
   =-\bigl(|Z_t|^2-\langle |Z_t|^2\rangle\bigr),
$$
where one may take the uniform angular mean. The last scalar constraint is
$$
 \langle|v_c+Z_t|^2\rangle-D^2\omega^2=m^2 .
$$
Together these equations are necessary and sufficient on every regular ring for the three prescribed metric entries. The resulting velocities must still have the regularity, integrals and endpoint traces required for the marked closed surface. A least-squares fit of the two linear families, followed by evaluation of the exact square, is a real spatial and material trial. A finite rank defect concerns the chosen ring shapes.

In the special case $Z=D(\cos p,\sin p,0)$, let the whole ring additionally have a moving rotation. Its angular velocity in the moving frame is $\Omega$. From zero mixed metric, the in-plane center velocity vanishes and the axial rotation is canceled by $\omega$. The squared radial speed is then $D_t^2+(v_3+D(\Omega_1\sin p-\Omega_2\cos p))^2$. Independence of $p$ forces $\Omega_1=\Omega_2=0$. The centers therefore run along a fixed axis. A circular-ring model with an arbitrarily varying rigid placement at each radius still cannot produce the required bending while keeping all three entries. This gives a reason to vary the nonplanar shape of each ring in the genuine spatial solve.
