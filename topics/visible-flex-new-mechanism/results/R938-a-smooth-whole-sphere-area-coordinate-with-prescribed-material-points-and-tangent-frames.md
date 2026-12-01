# A smooth whole-sphere area coordinate with prescribed material points and tangent frames

Consider smooth embedded material spheres $X_t:S^2\to\mathbb R^3$ with their true metrics $h_t$, a fixed smooth comparison metric $g$, and $h_0=g$. A material diffeomorphism can give **constant relative area across the whole sphere at every time**, preserve the positions of an arbitrary finite collection of marked material points, and make the two relative squared stretches equal at each of those points. After this change the larger squared stretch controls the smaller one throughout the sphere. This construction applies to the material correspondence and leaves the physical image of each $X_t$ intact. It supplements the collar and disk hypotheses of [the area registration on a free disk](R940C-prescribed-spherical-area-and-positive-angular-coordinates-on-the-free-disk.md) and the complementary [whole-sphere conformal registration](R940B11-whole-sphere-material-registration-by-conformal-transport-and-area-centering.md).

## One positive area form in coordinates smooth at both poles

Identify the oriented material sphere smoothly with the unit round sphere, with area form $\omega$ and north axis $e_3$. Let $dA=\rho\,\omega$, $\rho>0$ smooth. Write $\bar\rho(z)$ for the longitude average and $m=\frac12\int_{-1}^1\bar\rho(z)\,dz$. The axisymmetric average is a smooth function of $z$ on the closed interval. Indeed a smooth rotationally invariant function near a pole is a smooth function of $x^2+y^2$, by the even Taylor expansion in a signed radius with smooth remainder; there $z=\pm\sqrt{1-x^2-y^2}$.

Let $R_\theta$ rotate about the axis and put
$$
Z(z)=-1+m^{-1}\int_{-1}^z\bar\rho(v)\,dv,\qquad
q(p)=\frac{\rho(p)}{\bar\rho(z)}-1,\qquad u(p)=\frac1{2\pi}\int_0^{2\pi}(\theta-\pi)q(R_\theta p)\,d\theta .
$$
The last expression is smooth on the sphere, also at both poles. Its derivative along rotation is $q$: integrate by parts around the circle and use the zero mean of $q$. It has zero mean and vanishes at the two poles. Since $Z(\pm1)=\pm1$ and $Z'=\bar\rho/m>0$, the function
$$
k(z)=\sqrt{\frac{1-Z(z)}{1-z}\,\frac{1+Z(z)}{1+z}}
$$
extends smoothly and positively across both endpoints by division of first-order zeros. With $p_h=(p_1,p_2)$ define
$$
A_\rho(p)=\big(k(z)R_{u(p)}p_h,\,Z(z)\big).
$$
Its values lie on the unit sphere. In longitude and $z$ the derivative determinant is $Z'(1+\partial_\phi u)=\rho/m$. Hence $A_\rho^*\omega=(\rho/m)\omega$ across both poles by continuity. The increasing $Z$ maps the full interval onto itself, and the angle $\phi+u$ gives a degree-one strictly positive circle map on every open latitude. The pole derivatives are nondegenerate by the area identity. This proves global smooth invertibility and smooth dependence on a smooth positive family.

For a finite construction take a strictly positive spherical polynomial $S=\epsilon+P^2$. In $w=x+iy$ write its terms as $c_{j\ell d}w^j\bar w^\ell z^d$. The average keeps only $j=\ell$ and substitutes $(1-z^2)^j$. The zero-mean primitive of $S-\bar S$ divides each term with $j\ne\ell$ by $i(j-\ell)$. Dividing the resulting real polynomial by $\bar S(z)$ gives $u$. The formulas for $Z$ and $k^2$ use univariate polynomial integration and exact endpoint division. To invert $A_S$ at $(y_h,\zeta)$, solve $Z(z)=\zeta$ on $[-1,1]$, set $v=y_h/k(z)$ and solve
$$
s-u(R_{-s}v,z)=0.
$$
The derivative is $1+\partial_\phi u=S/\bar S>0$ because $(v,z)$ lies on the unit sphere. A bound $|u|<2\pi$ follows from zero mean and $\partial_\phi u>-1$ on a $2\pi$ circle. The result is $(R_{-s}v,z)$. The two solves remain defined at the poles, where $s=0$. For an ambient extension of the displayed expression the derivative determinant on the unit sphere is $k^2 Z'(1+\partial_\phi u)>0$. First and second jets of its local inverse therefore follow by differentiating this same position expression twice, including at the poles.

## Prescribing every marked point and its two-dimensional frame

Let $\rho_t=dA_{h_t}/\omega$, $m_t=\operatorname{area}(h_t)/(4\pi)$, $A_t=A_{\rho_t}$ and $a_t=m_t/m_0$. We seek
$$
\Phi_t=A_t^{-1}H_t A_0
$$
where $H_t$ preserves round area. This always gives $\Phi_t^*dA_{h_t}=a_t\,dA_g$. For distinct marks $p_j$, set $b_j(t)=A_t(p_j)$. At $p_j$ take the positive $h_t$-self-adjoint tangent map
$$
J_j(t)=\sqrt{a_t}\,(h_t^{-1}g)^{1/2}.
$$
It satisfies $J_j^*h_t=a_t g$ and $J_j(0)=I$. The desired first jets on the round sphere are $H_t(b_j(0))=b_j(t)$ and
$$
dH_t|_{b_j(0)}=L_j(t)=dA_t|_{p_j}\,J_j(t)\,(dA_0|_{p_j})^{-1}.
$$
The area identities give $\det_\omega L_j(t)=1$ between the oriented round tangent planes. It remains to realize these finitely many first jets along the full path.

Let $\nabla$ be the round connection, $v_j=\dot b_j$ and $B_j=(\nabla_t L_j)L_j^{-1}$. Since the connection preserves area, $\operatorname{tr} B_j=0$. Let $\mathcal J$ denote positive rotation through $\pi/2$ in a round tangent plane. The Hamiltonian convention $V=\mathcal J\nabla f$ gives the required value and derivative if $\nabla f=-\mathcal J v_j$ and $\operatorname{Hess} f=-\mathcal J B_j$ at $b_j$. The second matrix is symmetric because $B_j$ has zero trace. In exponential coordinates at each $b_j(t)$ use the linear and quadratic polynomial with exactly these derivatives, multiplied by a smooth cutoff identically one near its center. The distinct curves at each time have a uniform positive simultaneous separation on a compact time interval. Their cutoff disks can be disjoint and vary smoothly, using fiberwise inner products so no tangent-frame discontinuity is introduced. The sum of the Hamiltonians generates a global area-preserving flow from the identity. Uniqueness of the trajectory and then of its variational equation gives the prescribed $b_j$ and $L_j$ for every time. Thus $\Phi_t$ fixes all the marked material points, and $(\Phi_t^*h_t)(p_j)=a_t g(p_j)$. If only marked positions matter, any smooth area-preserving choice of $L_j$ starting at the identity suffices.

One also has local finite building blocks. For a fixed unit axis $v$ the round twist $p\mapsto R_{v,\alpha(v\cdot p)}p$ has exact area determinant one in height and angle around $v$, and a smooth inverse obtained by changing the sign of $\alpha$. In a disk about a mark choose an axis close to the mark and support $\alpha$ on a small cap about that axis. Two axes whose tangent projections at the mark are independent give two independent infinitesimal displacements there. The actual displacements depend smoothly on both angle parameters, hence realize nearby prescribed positions by the inverse function theorem. To adjust first derivatives while fixing the point $p$, take $\alpha(s)=c(s-v\cdot p)$ near its latitude, with a cutoff equal to one there. The tangent derivative is $I+c(v\times p)\otimes v_T$, where $v_T$ is the tangent projection of $v$. The three directions $v_T$ along $e_1,e_2,e_1+e_2$ give three independent trace-zero endomorphisms and each shear has determinant one. Compositions realize any nearby element of $SL_2(\mathbb R)$ at that mark. Cap supports can avoid the other marks. Each map is a single explicit smooth position from which its two jets follow.

## What a one-sided metric bound now implies

Let the relative metric eigenvalues of $g^{-1}\Phi_t^*h_t$ be $0<\lambda_-\le\lambda_+$. Their product is $a_t^2$ at each material point. Therefore, at each time, with $U_t=\sup_p\lambda_+(p)$ the **exact whole-sphere relative operator error** is
$$
\max\{U_t-1,\ 1-a_t^2/U_t\}.
$$
At all prescribed marks both eigenvalues equal $a_t$. Given target tolerance $\eta<1$, a whole-sphere upper estimate $U_t\le\min(1+\eta,a_t^2/(1-\eta))$ suffices. If the total areas agree, $U_t\le1+\eta$ suffices. The construction can be performed for whole families of true spatial trials, and then every material-support comparison uses the original marked positions while $D$, reach and unlabelled image separation are those of the actual trial geometry.

There is a separate exact identity for approximate input densities. Use strictly positive $S_0,S_t$ in the area-coordinate maps, and $H_t$ with true round-area determinant one. The actual area ratio at $p$ is
$$
\frac{\Phi_t^*dA_{h_t}}{dA_g}(p)=
\frac{\int S_t\,\omega}{\int S_0\,\omega}
\frac{\rho_t(\Phi_t(p))}{S_t(\Phi_t(p))}
\frac{S_0(p)}{\rho_0(p)} .
$$
If this has a rigorous lower bound $a_*>0$ and $\lambda_+\le U$ everywhere then $\lambda_-\ge a_*^2/U$. Matching first jets with the exact scalar $a_t$ in the preceding section uses the true densities. A finite polynomial fit, numerical roots or finite samples of the larger stretch require corresponding error estimates or direct evaluation of both eigenvalues on the actual registered position. The global area correction solves one component of the metric problem. Changes of the scalar total area and the remaining maximal stretch have to be addressed by the spatial shape and by the area-preserving freedom of $H_t$.

For a general $C^2$ spatial immersion the induced area density is only guaranteed to be $C^1$. The exact smooth-coordinate theorem above assumes smooth input. A strictly positive polynomial $S$ always defines a smooth material diffeomorphism, while the actual residual for a $C^2$ input follows from the density-ratio identity and the two jets of that same registered spatial position.
