# R940C. Eliminating both spherical coordinates on the full free disk at a prescribed physical radius

Let $g$ be the fixed R940C material metric. Keep the whole marked disk with its prescribed embedding $X_H$ and choose a smooth interior circle of its flat outer collar. The complementary closed material disk is $\Omega$. Fix a spatial point $c$ and a positive proposed function $R$ on the whole sphere, agreeing with $|X_H-c|$ on the protected side and on its collar wherever those data are prescribed. Assume $B=g-dR\otimes dR$ is positive definite. For the classical trace discussion take the coefficients and the data on each side sufficiently regular up to the common smooth circle, for example $g$ of class $C^{1,\alpha}$, $R$ of class $C^{2,\alpha}$, and boundary coordinates of class $C^{2,\alpha}$. The free disk includes the lower pole as an interior material point.

Choose a stereographic projection $\pi:S^2\setminus\{e\}\to\mathbb R^2$ from a direction strictly inside the known held disk of spherical directions. Its boundary image is a known simple Jordan curve. Orient the free disk and the projection plane compatibly, so the curve winds positively around its bounded interior of area $A_\partial$. These assumptions can be checked on the prescribed disk alone. Denote the two boundary coordinates by $(u_b,v_b)$. The projected round metric is $4(du^2+dv^2)/(1+u^2+v^2)^2$.

## The full fixed-boundary problem

Set
$$
Q=B/R^2,\qquad A=\sqrt{\det B}\,B^{-1}.
$$
In a material chart $A$ is the conductivity density of both $B$ and $Q$. Solve the two scalar Dirichlet problems with this same operator and the complete boundary data $(u_b,v_b)$, giving $(u_R,v_R)=W_R$. The result is independent of the computational chart. Define
$$
J(R)=\int_\Omega (du_R^{\!T}A\,du_R+dv_R^{\!T}A\,dv_R)-2A_\partial .
$$
The integral uses coordinate Lebesgue measure with the displayed density. The oriented area of *any* extension is fixed by its traces, by Stokes. Completing a square in an oriented $Q$-orthonormal coframe gives $J\ge0$. Equality holds exactly when $dv_R=*_{Q}du_R$. Dirichlet minimization can be applied to each coordinate separately, since the oriented area is constant throughout this class. The corresponding fixed-height planar construction appears in [R935, independent spatial annuli and compact planar corrections](R935-independent-spatial-annuli-and-compact-planar-corrections-at-fixed-heights.md).

Consequently an exact spherical solution of the fixed-radius problem must use precisely $W_R$ in this chart. Indeed $Y=c+RP$ gives $P^*\sigma=Q$, so $\pi(P)$ is conformal and its coordinates are $Q$-harmonic. On a positively transverse whole sphere $P$ is a local diffeomorphism and therefore covers $S^2$ once. The chosen pole has its only preimage in the held interior. Conversely, in addition to $J=0$ require the pointwise positive density equation
$$
 {4\,du_R\wedge dv_R\over(1+|W_R|^2)^2}=dA_Q .
$$
Conformality and this density imply the complete tensor equality $(\pi^{-1}W_R)^*\sigma=Q$. Hence $Y=c+R\pi^{-1}(W_R)$ has all three Gram components $g$. The positive density makes the spherical map a local diffeomorphism. Once glued to the known held disk, compactness and simple connectivity of $S^2$ give the global one-sheeted map. A positive radius over that map is an embedded sphere.

For a $C^2$ gluing, the common oriented Cauchy–Riemann equation along the seam determines the normal derivatives of both coordinates from their tangential derivative and the entries of $Q$. The tangential derivative of this equation determines the mixed second derivative. Its normal derivative then determines the second normal derivative, since the tangential second and mixed derivatives already agree. Thus if the held field is an exact spherical solution on its side, the full $Q$ and its first jet match, and the radius has a common two-jet, the physical six traces match. If an additional protected *open* collar is specified on the free side, take the Dirichlet boundary at its outer edge, or require agreement throughout that collar. Implementations can enforce this condition by compactly supported physical corrections. Each spatial phase still requires the prescribed held points and all the diameter, reach and displacement conditions.

## Quantitative radius-specific bound

Suppose there is a complete physical embedding with that same $R$ and the held trace, having induced metric $h$ between $(1-\eta)g$ and $(1+\eta)g$. Write $m=\inf(1-|dR|_g^2)>0$, including the known protected region. If $\delta=\eta/m<1$, then
$$
 (1-\delta)B\preceq h-dR\otimes dR\preceq(1+\delta)B .
$$
In particular the actual spherical map is nonsingular on the whole sphere and, as above, is one-to-one. On $\Omega$ its plane projection has singular-value ratio at most $k=\sqrt{(1+\delta)/(1-\delta)}$ relative to $Q$. At every point its Dirichlet density is at most $(k+k^{-1})$ times its oriented Jacobian. Integration and minimality of $W_R$ therefore give
$$
 0\le {J(R)\over2A_\partial}\le {1\over\sqrt{1-\delta^2}}-1,
 \qquad
 \eta\ge m\sqrt{1-\bigl(1+J(R)/(2A_\partial)\bigr)^{-2}} .
$$
When $\eta\ge m$ the last inequality holds directly. This is a bound at the prescribed physical $R$ and center. In particular a computed conforming primal energy of an approximate pair is an *upper* estimate of the minimum. A rigorous positive lower estimate needs a certified energy or dual bound.

## A physical radius correction

For a variation $R+\epsilon f$ supported off the held collar, the boundary data and $A_\partial$ are fixed. Let $z_i=B^{-1}dw_i$ for the two minimizing fields, and $e_B=\sum_i dw_i\cdot z_i$. Differentiating their stationary Dirichlet energies gives
$$
 DJ(R)[f]=\int_\Omega
   \left[2\sum_i(z_i\cdot dR)(z_i\cdot df)-e_B\,dR^{\!T}B^{-1}df\right]dA_B .
$$
This comes from $\delta B=-df\otimes dR-dR\otimes df$ and the derivative of $\sqrt{\det B}B^{-1}$. The variations of the minimizing functions have zero trace and contribute zero by their Euler equations. This derivative supplies a common radius direction. At a proposed new radius the two harmonic fields, their spherical area density, the actual position and both spatial derivatives still have to be evaluated. A finite physical construction may fit smooth corrections to the two harmonic fields in the free disk, return to the sphere through the inverse projection, and measure the resulting physical metric and geometric conditions directly. Such corrections do not earn an exact conclusion from the sampled energy.

## Real implementations of the angular and radius corrections

On a material disk mesh the same positive stiffness matrix $L$ determines both coordinates. For a radius increment $f$, the derivative of the prescribed two-coordinate response with fixed Dirichlet data satisfies
$$
 L\,\delta W=-(\delta L)W,
 \qquad \delta W|_{\partial\Omega}=0 .
$$
One factorization computes these responses to every retained physical radius column. If $j=\det DW$, then
$$
 \delta\!\left({4j\over(1+|W|^2)^2}\right)
 ={4\operatorname{cof}(DW):D\delta W\over(1+|W|^2)^2}
 -{16j\,W\cdot\delta W\over(1+|W|^2)^3}.
$$
The derivative of the prescribed density satisfies
$\delta\log\sqrt{\det Q}=-dR^T B^{-1}df-2f/R$.
Together these give a radius direction that accounts for the changes of both harmonic coordinates. A material realization uses the Cartesian polynomials $(1-|z|^2)^3|z|^{|j|}L_k(2|z|^2-1)\cos(j\arg z)$ and their sine partners on the standard coordinate disk, where $L_k$ is a Legendre polynomial. Positions and their first two derivatives come from the same map $c+R\pi^{-1}(W)$. The polynomial factors are smooth at the central pole and vanish with two derivatives at the protected circle. Trial steps still require the actual material metric and the physical tests.

There is also a construction that preserves global embeddedness whenever the source is embedded. In the projection plane choose finitely many closed Euclidean disks of centers $b_j$ and radii $r_j$, whose spherical inverse images miss the entire rotation sweep of the held cap as seen from $c$. Write
$$
 K_j(w)=(1-|w-b_j|^2/r_j^2)_+^4,\quad
 v=\sum_j a_j K_j,\quad b=\sum_j b'_j K_j .
$$
Since $\max_{0\le t\le1}8t(1-t^2)^3<2$, every $K_j$ has gradient bounded by $2/r_j$. At a point in a support disk $j$, all active disks meet disk $j$. Thus
$$
 L_* = \max_j\sum_{i:\,|b_i-b_j|\le r_i+r_j}{2|a_i|\over r_i}<1
$$
implies that $w\mapsto w+v(w)$ is globally bi-Lipschitz. For any proposed image point the inverse solves a contraction with factor $L_*$. The map is smooth through second order, agrees with the identity near the projection pole, and defines a diffeomorphism $S$ of the round sphere. The physical map
$$
 \Psi(c+rP)=c+r\exp[b(\pi P)]S(P),\qquad r>0
$$
is a diffeomorphism away from $c$. Its inverse first recovers $P$ and then divides by the same positive factor. It extends homeomorphically over $c$, and is $C^2$ on a surface staying away from $c$. For the R940C law with moving part rotated by $Q_{-\beta}$ and the held part fixed, the complete new phase equals the image of the complete old phase under $Q_{-\beta}\Psi Q_\beta$, because $\Psi$ fixes the rotation sweep of every held point. Global embeddedness therefore carries over. Quantitative reach, diameter, held displacement, and relative metric errors depend on the new realized surface.

For the actual R940C cap, its swept set is contained in the ball centered at $h=(0,0,1.24)$ of radius $a=1.14$. If $d=|h-c|>a$, choose projection pole $(h-c)/d$. Every direction toward that ball has planar stereographic radius at least $(d+\sqrt{d^2-a^2})/a$. Disks strictly inside the circle of this radius protect the full swept cap. Individual radii and angular coefficients can now be fitted to the same angular Dirichlet targets. The Lipschitz inequality above concerns this class of physical trial maps.

## Angular distortion from the one hard boundary

Suppose the disk has a conformal coordinate onto the round disk that extends regularly to its boundary, and that the harmonic solution is $C^1$ on the closed disk. These conditions hold, for example, for smooth positive metrics and a smooth disk with smooth boundary data. Choose the orientation of the plane so the prescribed regular Jordan curve is traversed positively. Denote multiplication by $i$ in that plane by $J_0$. For an increasing boundary parameter $\theta$, let $T=\partial_\theta W_b$ and let $F$ be the outward conormal flux of the solution per unit $d\theta$. Its invariant definition is
$$
 \int_{\partial\Omega}\varphi F\,d\theta
       =\int_\Omega \langle d\varphi,dW\rangle_Q\,dA_Q .
$$
Thus $F$ and $T$ are respectively the outgoing normal derivative and the positively oriented unit tangential derivative, both multiplied by $ds_Q/d\theta$. They can be obtained in the original material coordinates. Suppose $F-J_0 T$ never vanishes on the complete boundary and put
$$
 k_b=\sup_{\partial\Omega}{|F+J_0T|\over|F-J_0T|}.
$$
If $k_b<1$, the harmonic map $W$ is a diffeomorphism of the closed disk onto the closed bounded Jordan domain. At every interior point its larger to smaller singular value ratio with respect to $Q$ is at most $K_b=(1+k_b)/(1-k_b)$. Positive boundary Jacobian for a regular Jordan trace is the criterion of Alessandrini and Nesi, *Invertible harmonic mappings, beyond Kneser*, Theorem 1.3. [Original article](https://www.numdam.org/item/ASNSP_2009_5_8_3_451_0/)

To see also the distortion estimate, use the conformal disk coordinate $\zeta$ and write $W=f(\zeta)+\overline{h(\zeta)}$ with $f,h$ holomorphic. Along the unit circle the two combinations in the ratio are common positive multiples of $2\bar\zeta\,\overline{h'}$ and $2\zeta f'$, respectively. The tangent $i\zeta f'-i\bar\zeta\overline{h'}$ is homotopic through nonvanishing vectors to $i\zeta f'$. The tangent of the positively oriented regular Jordan curve makes one turn. Hence $f'$ has zero winding on the circle and no zeros in the disk by the argument principle. The maximum modulus principle now bounds $|h'/f'|$ by $k_b$ everywhere. The Jacobian is positive everywhere and the winding of the boundary gives degree one in the Jordan interior and zero outside its closure, so local invertibility gives global injectivity. In conformal coordinates the singular values are proportional to $|f'|+|h'|$ and $|f'|-|h'|$, proving the estimate. This argument permits a nonconvex projected boundary.

For the actual physical map $Y=c+R\pi^{-1}(W)$, let $a>0$ be the ratio of the pulled back spherical area density to $dA_Q$. The eigenvalues of $R^2(\pi^{-1}W)^*\sigma$ relative to $B$ have product $a^2$ and their ratio is at most $K_b^2$. Consequently if $a_-\le a\le a_+$ on the entire free disk, then
$$
 \min(1,a_-/K_b)\,g\preceq Y^*e
       \preceq \max(1,a_+K_b)\,g .
$$
Indeed the remaining common radial summand is $dR\otimes dR$. In particular exact conormal agreement $F=-J_0 T$ and exact spherical area density suffice for the full metric. The preceding seam conditions apply when joining the held patch. The global bound uses the true conormal on the entire boundary and the area density throughout the disk.

On a conforming piecewise-linear mesh with fixed polygonal trace $W_j$, the stiffness matrix gives the nodal boundary flux $F_j=(LW)_j$. Put $T_j=(W_{j+1}-W_{j-1})/2$ in cyclic order. The two discrete harmonic equations and the shoelace identity give
$$
 E_{\rm FEM}-2A_{\partial,\rm poly}
      =\sum_j W_j\cdot(F_j+J_0T_j).
$$
Under a varying physical radius the trace stays fixed and $\delta F_j=((\delta L)W+L\delta W)_j$. This supplies two boundary rows per node from the same two differentiated Dirichlet solutions used for the interior density and metric. The finite nodal flux is an integrated nodal functional. Its ratio with the discrete tangent is a diagnostic and a spatial direction until an error bound for the continuous conormal has been supplied.
