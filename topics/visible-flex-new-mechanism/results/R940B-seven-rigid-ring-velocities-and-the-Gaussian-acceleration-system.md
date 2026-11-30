# R940B. Seven velocities for the three metric entries and an undivided Gaussian acceleration equation

This applies the finite hoop construction to nonplanar latitudes. On a regular labelled ring write $P=Z_p$, $T=P/|P|$, $\zeta=|P|/D$ and form a physical change
$$
 Y(t,p)=C(t)+O(t)Z(t,p+\beta(t)),\qquad
 O^\top O'=[\omega]_\times,\quad O^\top C'=v,\quad\beta'=\gamma.
$$
The quantities on the right are read at the shifted angle. With $U=Z_t+v+\omega\times Z$ and $S=U+\gamma P$, one has $Y_t=OS$ and $Y_p=OP$. Thus the full set of normalized Gram matrices at a fixed latitude depends only on its three translation rates, three angular rates and scalar twist rate. The integrated rigid pose does not enter these matrices. The angle shift still matters on a finite material grid.

Put $a=1-\eta$, $b=1+\eta$, with $0<\eta<1$. A necessary angular gate is $a\le\zeta^2\le b$. At an interior value the upper Gram inequality is exactly
$$
 |S_\perp|^2+\frac{b}{b-\zeta^2}(S\cdot T)^2\le b m^2 .
$$
For any fixed unit $n_\perp\perp T$ the following convex lower gate is sufficient:
$$
 n_\perp\cdot S\ge \sqrt{a m^2+\frac{a}{\zeta^2-a}(S\cdot T)^2}.
$$
Indeed the two Schur complements of the angular entry yield the upper formula and $|S_\perp|^2-a(S\cdot T)^2/(\zeta^2-a)\ge a m^2$. At a limiting angular endpoint one requires $S\cdot T=0$ and checks the remaining radial interval. All quantities inside the two norms are affine in the seven rates for a fixed input ring. The old projected normalized radial direction gives equality in the lower supporting direction at the old tangent. A finite collection of supporting planes gives a necessary outer approximation to the stated cones. A finite trial is tested against the true norm inequalities and then at the integrated poses and actual material labels.

Nonoverlapping speed windows give an explicit all-radius lift from these coordinates. For a cell $[l,h]$ set $x=(t-l)/(h-l)$ and $w=64x^3(1-x)^3$ inside, zero outside. Prescribe $(v,\omega,\gamma)=w(v_j,\omega_j,\gamma_j)$ in its interior, absorbing a fixed pivot by replacing $v_j$ by $v_j-\omega_j\times x_j$. The rigid pose is the ordered product of ordinary $4\times4$ matrix exponentials, one per cell, with respective exponents $\int_l^t w$ times the constant screw matrix. The phase uses the same scalar primitive. The prescribed pose and its two derivatives agree at the cell interfaces. Unit initial pose and constant final pose extend over the upper and lower caps respectively. Rigid transforms preserve each individual ring's complete length. The enclosing diameter, curvature, both ordered ball families and support displacement concern the actual joined surface and must be checked again.

There is a second constraint on the true shape which does not involve the freely chosen angular speed. In the body frame put
$$
 n=\frac{U\times P}{|U\times P|},\quad b_{pp}=n\cdot Z_{pp},\quad
 b_{tp}=n\cdot(Z_{tp}+\omega\times P),\quad
 A_0=Z_{tt}+2\omega\times Z_t+\omega\times(\omega\times Z+v).
$$
At an exact match to the fixed material the full Gaussian equation is
$$
 b_{pp}[n,\ Z\times n]\cdot(v',\omega')
   =K_g|U\times P|^2+b_{tp}^2-b_{pp}\,n\cdot A_0 .
$$
To verify it, first hold the material angle fixed before the common shift. The second radial vector inside $O$ is $A_0+v'+\omega'\times Z$, and the angular and mixed vectors are the two defining $b_{pp},b_{tp}$. Subtract their squared mixed coefficient from the product of the other two. Restoring the common twist changes the rows by a triangular transformation of determinant one. Its additional tangential acceleration has zero normal component. Therefore the displayed Gaussian equation is unchanged. For given instantaneous rates it is linear in six accelerations across the whole circle. This expression remains valid at $b_{pp}=0$. When $K_g$ is small it tests the approximate rank-one condition of the full second form. A finite incompatibility can indicate how to alter the nonplanar input ring or its velocities. Pointwise curvature data alone do not exclude a small $C^0$ metric error.
