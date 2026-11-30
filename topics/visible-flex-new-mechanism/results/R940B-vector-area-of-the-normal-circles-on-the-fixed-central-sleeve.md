# R940B. A small budget for the vector area swept out by complete normal circles

Let $X$ be any regular $C^2$ isometric immersion of the oriented R940B central sleeve with the prescribed material labels and metric $m(t)^2dt^2+D(t)^2dp^2$. Write $N=(X_t\times X_p)/|X_t\times X_p|$ and define
$$
 A(t)=\frac12\int_0^{2\pi}N(t,p)\times N_p(t,p)\,dp .
$$
For every two material parallels $l<h$,
$$
 A(h)-A(l)=\int_l^h K_g(t)m(t)D(t)\int_0^{2\pi}N(t,p)\,dp\,dt,\qquad
 |A(h)-A(l)|\le2\pi\,\operatorname{Var}_{[l,h]}(D'/m).
$$
In particular the formula compares vectors in their actual common spatial frame. It includes direction as well as norm. A concentration of negative and positive Gauss curvature within a nonplanar latitude cannot supply arbitrary vector area.

For the proof integrate the three components of the one-form $N\times dN/2$ on the boundary of the true material annulus. The two periodic edges cancel. Its exterior derivative has coefficient $N_t\times N_p$. This Stokes calculation holds for a $C^1$ normal map by $C^1$ approximation on the compact parameter rectangle, with periodic extension. The Weingarten equation gives $N_t\times N_p=K_g(X_t\times X_p)$. Finally, meridional arclength satisfies $ds=m\,dt$ and the curvature of $ds^2+D^2dp^2$ is $K_g=-D_{ss}/D$. Thus $K_gmD=-(D'/m)'$. This proves both statements without a one-to-one Gauss image, a count of its sheets, planarity of its parallels or Frenet torsion.

Here the entire sleeve obeys the convenient strict bound
$$
                            2\pi\,\operatorname{Var}_{[0,6.5]}(D'/m)<.04 .
$$
Indeed $D=2.37-\sin^4(\pi t/6.5)/512$. Its derivative has exactly one negative extremum and one positive extremum and vanishes at both ends and the midpoint. Hence $\operatorname{Var}(D')=4A_*$, where
$$
 A_*=\max|D'|=\frac{3\sqrt3\,\pi}{4\cdot512\cdot6.5}<1/750 .
$$
Use $m^2=1+(2.37 k_0)^2+(D')^2$ with $k_0$ the nonnegative inclination rate in the *frozen material*. Its monotone rise, plateau and monotone fall give $\operatorname{Var}(k_0^2)=2\max k_0^2$, with $\max k_0<.182$. Also $\operatorname{Var}((D')^2)=4A_*^2$. Since $|(d/dx)(1+x)^{-1/2}|\le1/2$ for $x\ge0$,
$$
 \operatorname{Var}(D'/m)\le A_*(4+2.37^2\cdot.182^2+2A_*^2).
$$
The estimates $\pi<22/7$, $\sqrt3<7/4$ and $2.37^2\cdot.182^2<1/5$ give the stated bound. Physical changes to the curvature of the spine leave $k_0$ in this computation fixed.

At any latitude with $D'=0$ that is a regular strictly convex plane curve in the exact immersion, its surface normal is one of the two planar Frenet normals. In fact $U=X_t/m$ is perpendicular to both the unit tangent and its curvature vector; continuity makes $U$ a constant choice of unit plane normal all around the curve. The planar turning theorem gives $A=\pi e$, where $e$ is the oriented plane normal determined by the direction of travel. Consequently two such material parallels with plane normals $e_1,e_2$ must satisfy $\pi|e_1-e_2|<.04$. The general vector estimate applies equally to nonplanar parallels and to latitudes at which $D'\ne0$.

For a numerical candidate all entries of $A$ use only actual second jets. If $J=X_t\times X_p$ and $J_p=X_{tp}\times X_p+X_t\times X_{pp}$, the boundary integrand is $J\times J_p/|J|^2$. It and the normal on the right can be differentiated directly with respect to genuine Cartesian coefficients. Changing material labels can change the physical curves represented by the parallels; after such a change one must recompute the integrals. Finite angular quadrature is a diagnostic. A first-form error bound in $C^0$ does not identify the actual curvature with $K_g$ and does not transfer the exact budget to every near-isometric immersion.

## Varying the entire material parallel

A positive radial change of labels can move the individual interior parallels. Let $y=h(u,p)$ be its graph in the working cylindrical chart, with $h_u>0$, both boundary circles fixed, and $p$ increasing from $0$ to $2\pi$. The following calculation is valid on any fixed regular $C^2$ candidate $X$, using its *actual* Gauss curvature $K_X$. Orient by $J=X_y\times X_p$. For a smooth scalar variation $b(u,p)$ of $h$, write $A_h$ for the vector area of the normal along the physical ring. Then
$$
 A_h(u)=A_X(0)+\int_0^{2\pi}\int_0^{h(u,p)} K_X(y,p)J(y,p)\,dy\,dp,\qquad
 \delta A_h(u)=\int_0^{2\pi} b(u,p)K_X(h(u,p),p)J(h(u,p),p)\,dp .
$$
Indeed its two normals agree under composition because the Jacobian of the graph is positive. Stokes on the subannulus with upper boundary $h(u,p)$ gives the first equation; curvature times area is continuous, so the fundamental theorem of calculus gives the derivative without differentiating curvature. A subsequent orientation-preserving angular relabelling of this same ring changes neither boundary integral. In particular the difference of the two end vectors is invariant under every orientation-preserving diffeomorphism respecting the two boundary components. The complete $C^1$ Gauss map on a $C^2$ candidate suffices here as in the first calculation.

For a fixed diagonal target, set $w(u)=K_g(u)m(u)D(u)$. In the graph with angular label preserved the cumulative spatial residual at $u$ is
$$
 R_h(u)=A_h(u)-A_X(0)-\int_0^u w(v)\int_0^{2\pi}N_X(h(v,p),p)\,dp\,dv .
$$
Its differential subtracts $\int_0^u w(v)\int b(v,p)(N_X)_y(h(v,p),p)\,dp\,dv$ from the displayed boundary derivative. For a simultaneous azimuthal change, the angular argument and its variation must also be used in this *target-weighted* integral. All terms shown for the scalar graph use just the six Cartesian traces of $X$. They provide directions for changing the actual material foliation. Both fixed end vectors, every genuinely changed spatial surface, and the three metric components on the new charts must be assessed separately. No flow of material labels removes an incompatibility of the two fixed boundary vectors.
