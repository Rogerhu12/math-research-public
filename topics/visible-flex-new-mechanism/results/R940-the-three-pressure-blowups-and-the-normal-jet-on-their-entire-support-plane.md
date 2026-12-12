# The three pressure blowups and the normal jet on their entire support plane

**Proved.** Use the [saturated equilibrium](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md) with the [superlacunary functional](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md). Work off the mirrors and finite net. Write $\mu$ for the spatial projection of the positive focal measure $\rho$. In smooth material coordinates identify $G_p$ with the identity by a constant linear change at the point. Disintegrate over $\mu$, writing $\rho_p$ for the conditional probability of $(a,\epsilon)$. Set
$$
       A_p=\int\epsilon a\otimes a\,d\rho_p,\qquad
       L_p=\operatorname{span}\operatorname{supp}(\rho_p\text{ in the direction variable}).
$$
At $\mu$-almost every $p$ the trace norm of $A_p$ is one, its range is $L_p$, and **every** nonzero tangent measure $\omega$ of $\mu$ at $p$ has one of the following forms.

1. In rank one, in orthonormal coordinates $(s,t)$ with the $s$ axis in $L_p$, $\omega=ds\otimes\nu(dt)$ for a positive Radon measure $\nu$.
2. For definite $A_p$ the measure is constant times plane area.
3. For indefinite $A_p$, use linear coordinates $s,t$ whose independent covectors are the two null directions of $A_p$. Then
$$
                   \omega=ds\otimes\nu(dt)+\eta(ds)\otimes dt
$$
for positive Radon measures $\nu,\eta$, allowing either summand to vanish.

The directions here also prescribe the **surface** blowups. With $\epsilon$ the single contact sign in case 1 and $N_0=N(p)$, consider the normal displacement
$$
      u_r(z)=r^{-2}N_0\cdot\big(X(p+rz)-X(p)\big).
$$
Every local $C^1$ limit in case 1 is $\epsilon k s^2/2+q(t)$ with $q(0)=q'(0)=0$, $|q''|\le k$. In cases 2 and 3 there is an actual second jet of the immersion at $p$. In the eigenframe of $A_p$ the normal Hessian is $k\,\operatorname{sign}(A_p)$, the spectral sign. These assertions do not require classical differentiability of the Gauss map at a singular pressure point as a hypothesis.

## The directional jets

By [weighted directional calibration](./R940-more-than-half-a-derivative-of-mean-square-directional-control-at-charged-focal-points.md) and disintegration, for almost every $p$ and conditionally almost every tag,
$$
     \dashint_{B(p,r)}|dN_y(a)+\epsilon k\,dX_p(a)|^2\,dy=o(r^{2\beta}),
                       \qquad 0<\beta<5/8 .                         \tag{1}
$$
Indeed use its integrable singular weight, first for a countable sequence of exponents tending to $5/8$. The two signs are supported on orthogonal subspaces. For any two tags with (1), pair the first normal derivative with the second tangent and reverse them, using the a.e. symmetry of the second form. The two averages give $(\epsilon_1-\epsilon_2)G_p(a_1,a_2)=0$. Extend by continuity to the two conditional supports. This proves the trace norm and range assertions, including that an indefinite pair must be supported on two orthogonal lines.

The $u_r$ are locally bounded in $C^{1,1}$ by the tangent condition at zero. By the Gauss formula (1) gives
$$
       (D^2u_r)a\longrightarrow \epsilon k a
                        \quad\text{in }L^2_{\rm loc}
$$
for each of a basis of good directions. Here the connection part is $O(r)$ on compact sets after normal projection, and the change of the normal and tangent frame costs $O(r)$. The full Hessians have operator norm at most $k+o(1)$ there by the tube bound. This proves the displayed classifications of the limits by integrating the directional derivatives. In the rank-two cases the entire rescaled Hessian of the immersion converges in local $L^2$ to the tensor prescribed by the continuous connection and the stated normal Hessian. Local $C^1$ compactness of the full Taylor rescalings after subtracting their constant and linear parts now gives convergence to their unique quadratic primitive. This is differentiability of $dX$ at $p$.

## The equation under arbitrary tangent rescaling

Take any $r_j\downarrow0$, $c_j>0$ giving a locally weak limit $\omega\ne0$ of $c_j(z\mapsto(z-p)/r_j)_\#\mu$. Choose $p$ also to be a differentiation point for $A$ in a smooth frame and for the endpoint measure $\zeta$ of the diameter term relative to $\mu$. The same applies to chart area relative to $\mu$. In particular
$$
 c_j(\mu+\zeta+{\rm area})(B(p,C r_j))=O_C(1),
 \qquad c_j\int_{B(p,C r_j)}|A_z-A_p|\,d\mu(z)\to0 .             \tag{2}
$$
Use balls in the original chart for differentiation, enlarging a fixed factor as needed after the coordinate change. These bounds follow from differentiation of finite measures and local boundedness of the positive rescalings.

Test the balance with $r_j^2 f((z-p)/r_j)N_0$ and its mirror copies for arbitrary compactly supported smooth $f$. Multiply by $c_j$ and divide out the common number of copies. All terms of order at most one go to zero by (2). The net terms are bounded off the net by integrals of the value, the diameter terms use $\zeta$, and the shape series uses the $W^{1,1}$ estimate of the superlacunary proof. Freezing the remaining coefficient by (2) yields
$$
                         A_p:D^2\omega=0
$$
in distributions on the **whole** plane.

For rank one this is $\partial_s^2\omega=0$. After testing transversely with any nonnegative bump the resulting measure has an affine density on the full line, hence a constant nonnegative one. This proves the product formula. In the definite case a linear change gives the Laplace equation. Convolution with any positive compact smooth kernel gives a nonnegative entire harmonic function, hence a constant, giving the result on passage to the limit.

In the indefinite case the equation becomes $\partial_s\partial_t\omega=0$. For clarity, let $m$ be the infimum of $\omega(f\otimes g)$ over nonnegative smooth compactly supported probability densities $f,g$ on the line. Fix two such densities $f_0,g_0$ and denote the two partial evaluations by $B(f)=\omega(f\otimes g_0)$ and $C(g)=\omega(f_0\otimes g)$. Mixed differences on probability densities vanish, since differences have compactly supported primitives. Thus
$$
 \omega(f\otimes g)=B(f)+C(g)-\omega(f_0\otimes g_0),\qquad
 \inf B+\inf C-\omega(f_0\otimes g_0)=m\ge0 .
$$
Consequently use $\eta=B-(\inf B)\,ds$ and $\nu=C+(\inf B-\omega(f_0\otimes g_0))\,dt$, both positive. Bilinearity gives the formula on all tensor tests and hence on all compact supports. The statement for definite tangents alone makes no absolute continuity assertion about the original measure.