# Angular isometry and positive projected area on a complete buffered bridge

Keep the R938 material $dx^2+D(x)^2d\phi^2$, $0\le x\le L=47/40$, and both actual hard Enneper germs of the first bridge. The construction below changes the physical height and the horizontal radial mixture. The tilted ring, the two subsequent shoulders, the cone and the stationary part can be taken from the same constant-$\gamma=.08$ shell. They join along their original open germs. The construction addresses the angular metric and the regularity of this entire first bridge. Its radial and mixed Gram components, ambient normal balls, closure with other pieces and macroscopic displacement remain independent requirements.

## A horizontal annulus with height capacity

Use the exact horizontal charts and lifted polar azimuths $\theta_l(x,\alpha),\theta_r(x,\alpha)$ from *A uniformly regular horizontal projection on the first buffered bridge*. Here $\alpha$ is a material angle in radians before the new angular registration. Given $0<h\le1/8$, set $e=1/2048$, $\delta=e+h/2$,
$$
 a(x)=\int_0^x[1-S_5((t-e)/h)]\,dt,\qquad
 v(x)=\frac{x-a(x)+a(L-x)-\delta}{L-2\delta}.
$$
The left and right continuations have physical arclengths $a(x)$ and $-a(L-x)$. At common physical azimuth $\psi$ write $p_l(x,\psi),p_r(x,\psi)$ for their polar radii. For $0<\epsilon\le1$ and integer $n\ge1$, take
$$
 w=\epsilon v+(1-\epsilon)v^n,\quad
 \psi=(1-w)\theta_l(x,\alpha)+w\theta_r(x,\alpha),\quad
 P=[(1-w)p_l(x,\psi)+w p_r(x,\psi)]e^{i\psi}.
$$
All lifts have degree one. The cited horizontal estimates hold on the narrower continuation widths as well. They give $p_r-p_l>1/8$, positive arclength derivatives of both radii at fixed $\psi$, and $\psi_\alpha>.29$. At fixed $\psi$ the radial derivative of the mixed radius is the sum of $(1-w)a'(x)\partial_u p_l$, $w a'(L-x)\partial_u p_r$ and $w'(p_r-p_l)$. At every point at least one summand is positive. Indeed $dw/dv\ge\epsilon$ and $(L-2\delta)v'=1-a'(x)-a'(L-x)$. On the two open end germs the corresponding continuation has derivative one. The horizontal projection embeds the whole annulus, has positive area on its compact domain and places it strictly between the two nested boundary circles. The attached disk and tilted annulus have the same orientation. [Original projected-chart bounds](R938-a-uniformly-regular-horizontal-projection-on-the-first-buffered-bridge.md)

Write $\overline\ell_P$ for the horizontal perimeter divided by $2\pi$. The derivative of the horizontal position at **fixed physical azimuth coordinate** $\psi$, along the circle, is the convex combination of the derivatives of the two true polar curves. Integration of the norm gives $\overline\ell_P\le(1-w)J_l+wJ_r$, where one may use
$$
 J_l=r_l\sqrt{1+r_l^4},\qquad
 J_r^2=\lambda^2 r_r^2(1+r_r^2)^2
       -\tfrac12\lambda^2[d^2(r_r^2+r_r^6)+4c^2 r_r^4].
$$
The first expression is the RMS of the left projected tangent. The right total tangent length in material angle is $\lambda r_r(1+r_r^2)$. The vertical derivative is $\lambda[d r_r\sin\alpha-d r_r^3\sin3\alpha-2c r_r^2\sin2\alpha]$. Orthogonality of the three harmonics gives the displayed projected RMS. Perimeter is unchanged by the positive angle maps used to compute these RMS bounds. The two radii are the actual arclength roots and $(c,d,\lambda)$ are the prescribed tilted-ring constants.

The accompanying directed program compares this explicit sufficient upper bound with the **actual** $D(x)$ of the two-buffer metric on closed radial intervals. It includes all original material knots and both ends of each continuation window. It uses the existing enclosure of the radial change of $D$ on every interval. A positive cover supplies
$$
 \Delta=\inf_{[0,L]}\bigl(D-(1-w)J_l-wJ_r\bigr)>0.
$$
An unresolved interval only limits this sufficient test. The output identifies the first fully covered triple $(h,n,\epsilon)$, if one exists, with all its leaves. [Fixed material](R938-two-curvature-buffers-and-the-fixed-material-on-all-three-shoulders.md)

## A real height giving the required perimeter at every radius

In the raw material angle let $z_l(x,\alpha)=r_l^2\cos2\alpha$. Let $z_r$ be the actual tilted Enneper height at $(r_r,\alpha)$, including its vertical translation $H=4/25$. Define
$$
 W=(1-w)z_l+w(z_r-H),\qquad
 Y_b(x,\alpha)=\bigl(P(x,\alpha),wH+bW(x,\alpha)\bigr).
$$
Both profiles entering $W$ have mean zero. Its second cosine coefficient is $A=(1-w)r_l^2+w\lambda c r_r^2>0$. The first and third harmonics from the tilt leave that coefficient unchanged. Integration against $-\sin2\alpha$ gives $\langle |W_\alpha|\rangle\ge A$, where angle brackets denote a circle mean.

For each $x$ satisfying the positive capacity bound, let $b(x)$ be the positive solution of
$$
 M(x,b)=\left\langle\sqrt{|P_\alpha|^2+b^2 W_\alpha^2}\right\rangle=D(x).
$$
Here $M(x,0)\le D(x)-\Delta$, $M(x,b)\ge bA$, and $M_b=\langle bW_\alpha^2/|(Y_b)_\alpha|\rangle>0$ for $b>0$. Existence and uniqueness follow on the whole interval. At the root $b\le D/A$, $b\ge\Delta/\langle |W_\alpha|\rangle$, and Cauchy–Schwarz gives $M_b\ge b A^2/D$. Compactness thus bounds the root and separates its implicit denominator from zero. Twice differentiating the implicit equation supplies its radial derivatives. In these explicit charts the angular derivatives are smooth and the radial continuations have the required matched derivatives. For a merely $C^2$ implementation the integrated partial-arclength derivative formula gives the same $C^2$ conclusion. [Partial arclength at $C^2$ regularity](R938-C2-circumference-normalization-and-dense-raw-angular-fields.md)

Take the increasing lift
$$
 \phi=p(x,\alpha)=D(x)^{-1}\int_0^\alpha |(Y_{b(x)})_\theta(x,\theta)|\,d\theta,
 \qquad X(x,\phi)=Y_{b(x)}(x,p^{-1}(x,\phi)).
$$
It has period increment $2\pi$ and fixes the zero ray. The R921 arclength registration now gives $|X_\phi|=D$ exactly; no global Cartesian scaling enters here. Varying $b$ changes the actual height of a nonconstant profile over a fixed horizontal curve. Inverting $p$ changes the material labels on that curve. The horizontal Jacobian of $X$ equals that of $P$ divided by $p_\alpha>0$, so the whole first bridge is still an embedded graph with a positive least stretch on every compact material chart. [Angular registration](R921-circumferential-arclength-and-global-mixed-metric-correction.md)

For $x\le e$ the raw pair $(P,z_l)$ is the original hard disk continuation at the actual material angle. For $x\ge L-e$ the raw pair $(P,z_r)$ is the tilted continuation. In both open regions $M(x,1)=D(x)$ by their induced metrics. Hence $b=1$, $p=\alpha$ and all six position jets agree on both complete end germs. Common physical yaw and the matching material-angle shift preserve the identities at every time. The remaining components have the practical raw-coordinate expressions $E=|Y_x-Y_\alpha p_x/p_\alpha|^2$ and $F=(Y_x-Y_\alpha p_x/p_\alpha)\cdot Y_\alpha/p_\alpha$. These depend on this actual height, its derived radial speed and the new positive clock. Earlier four-grid comparisons and ball observations for different shapes do not evaluate them.
