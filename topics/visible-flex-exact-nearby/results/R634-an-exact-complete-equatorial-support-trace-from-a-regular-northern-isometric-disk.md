# Exact complete equatorial support data of a regular northern isometric disk

Let $C$ be the full horizontal projection of the true northern rim of the spatially closed R634 body, and $h_C(\psi)$ its support in horizontal normal angle. Fix a horizontal plane at height zero in these coordinates. For every sufficiently large $H$, one can choose a **complete regular isometric northern disk** through the actual maximum circumference so that the tangent planes at that entire latitude, intersected with the fixed horizontal plane, are exactly the oriented supporting lines
$$
              y\cdot e(\psi)=h_C(\psi)+\lambda_H,\qquad
              \lambda_H\longrightarrow w_m-L_C/(2\pi)>0 .
$$
Here $e$ is the horizontal unit normal, $L_C$ is the true projected perimeter, and $w_m$ is the original maximum circumferential radius. Every azimuth occurs exactly once. This is a function identity for the genuine isometry from its regular pole, with $h_C$ the actual spatial output of the given body. The isometric disk may be placed together with the actual body, its two true positive collars and the southern core on one closed embedded curvature-area-exact sphere. The full shoulder Cauchy matching remains to be imposed. The [separate crossing construction](R634-one-complete-nonrotational-isometric-northern-disk-through-maximum-circumference.md) obtains a regular isometry past the maximum using strict support inequalities.

## A marked scalar disk chart when the translation mode vanishes at the boundary

Work first on the fixed original northern metric disk $D=\{0\le r\le r_m\}$. Register its rotating development $X_0=w e(\theta)+z(r)p$ with $z(r_m)=0$, identifying the center of its equatorial plane with $O=0$. The rotating cap is strictly convex and its outward support is strictly positive on this disk. Use $v=|X|^2/2$, $E(v)=\det_g(g-\nabla^2v)-K_g(2v-|\nabla v|^2)$ and the same shape reconstruction as in the crossing theorem. The linearization
$$
 Ld=-\operatorname{cof}_g(g-\nabla^2v_0):\nabla^2d
           +2K_g\nabla v_0\cdot\nabla d-2K_g d
$$
is uniformly elliptic up to sign. Axial translation gives the homogeneous solution $Z=z(r)>0$ inside with $Z|_{\partial D}=0,\ Z_r(r_m)=-1$. Hence zero is the simple principal Dirichlet eigenvalue, its kernel is spanned by $Z$, and the adjoint principal Dirichlet eigenfunction $\omega$ can be chosen positive. In particular the one-dimensional cokernel on zero-boundary functions does not annihilate $L1=-2K_g$.

Write $\Pi d=d-\overline d$ for subtraction of angular mean on the boundary. The map
$$
        d\longmapsto (Ld,\ \Pi d|_{\partial D},\ d(0))
$$
is an isomorphism between $C^{k,\alpha}(D)$ and the product of $C^{k-2,\alpha}(D)$, the mean-free $C^{k,\alpha}$ boundary traces and $\mathbb R$ for $k\ge5$. Indeed first lift the given mean-free boundary trace. Add a unique constant to the lift so the residual forcing annihilates the adjoint principal eigenfunction. Solve the resulting ordinary Dirichlet problem modulo $Z$; $Z(0)>0$ then fixes its coefficient by the pole value. These statements restrict to threefold modes, with or without the reflection. Use little Hölder spaces if desired. The implicit function theorem gives an exact scalar solution $v_f$ for every sufficiently small mean-free boundary function $f=\Pi v_f|_{\partial D}$, with the original pole scalar fixed. Its spatial isometry $X_f$ is registered by the fixed polar tangent frame, its pole on the positive axis. Threefold symmetry forces zero pole gradient. The equations and registration commute with joint intrinsic and spatial axial rotations, and with the marked reflections.

The boundary position depends smoothly on $f$ in $C^{k,\alpha}$, and its normal in $C^{k-1,\alpha}$. One may integrate the smooth radial frame on one fixed meridian and then the angular skew equation on the boundary. The second form is $C^{k-2,\alpha}$; one angular integration for the frame and another for the position give the stated orders and smooth dependence. This uses the complete scalar solution and keeps $O$ fixed.

## The equatorial normal map has an invertible differential on the full mean-free spectrum

For an infinitesimal physical boundary mode $f_n\cos(n\theta)$, $n\in3\mathbb N$, write $A=wG$ for the radial horizontal displacement coefficient. At the equator, since its base height is zero, the scalar variation is $w_m A_m$. The formulas of the crossing proof imply that the corresponding outward normal slope $d=n\cdot p/|n_h|$ has variation $A'_m=w_mG'_m$. The interior angular equation is
$$
 G_{rr}+(2u/w-\rho'/\rho)G_r+(K_g/\rho^2)G_{\theta\theta}=0,\qquad
 G|_{\partial D}=f/w_m^2,\qquad \rho=\sqrt{1-u^2}.
$$
The same holds for sine modes. The equation has divergence factors $w^2/\rho$ and $K_g w^2/\rho^3$, respectively, in polar coordinates $dr\,d\theta$. In Cartesian coordinates it is a smooth uniformly elliptic divergence equation: relative to the Euclidean polar orthonormal frame the two principal coefficients are $w^2/(r\rho)$ and $rK_gw^2/\rho^3$, both with common strictly positive pole limit $1/\kappa_0$ and even smooth expansions differing by $O(r^2)$. The homogeneous Neumann compatibility condition is precisely zero boundary angular mean, since the radial divergence factor is constant on the equator. The Neumann kernel consists of constants, by integration by parts. The outward unit derivative in these original arclength coordinates is $\partial_r$.

Let $\Lambda$ take full Dirichlet trace to $\partial_rG|_{\partial D}$ for this elliptic equation. Standard Neumann existence, uniqueness modulo constants and boundary Schauder estimates imply
$$
 \Lambda:C^{k,\alpha}_\circ(\partial D)\ \longrightarrow\
          C^{k-1,\alpha}_\circ(\partial D)
$$
is an isomorphism, also on the reflection-symmetric threefold subspaces. Consequently the derivative of $f\mapsto\Pi d_f$ is $\Lambda/w_m$. The computation for trigonometric polynomials gives the complete operator by continuity in little Hölder spaces. In particular the mean of the first variation of $d_f$ is zero for every mean-free datum. Equivalently this last statement follows by rotational invariance. This determination imposes the actual disk regularity at the pole.

## Exact angular interpolation of the physical projected rim

For the unshifted disk let $\psi_f$ be the continuous horizontal normal azimuth along the maximum circle, and put $T_f=(n_f\cdot X_f)/|n_{f,h}|$ there. For small $f$, $\psi_f$ is an oriented circle diffeomorphism close to $\theta$. After lifting the disk by $Hp$ its tangent plane intersects the reference horizontal plane with outward line support $T_f+H d_f$. Both $d_f,T_f$ are $C^{k-1,\alpha}$. With $\epsilon=1/H$, solve in the very same regular disk chart the entire boundary equation
$$
       \Pi\{d_f+\epsilon[T_f-h_C(\psi_f)]\}=0 .
$$
At $(f,\epsilon)=(0,0)$ the differential in $f$ is the isomorphism just proved. The actual projected oval is strictly convex and angularly analytic in normal angle, so composition with the fixed $h_C$ incurs no loss at this order (two spare derivatives of $h_C$ suffice for $C^1$). The implicit function theorem gives $f(\epsilon)=O(\epsilon)$, exact equality of the displayed functions, and the physical support identity in the theorem with a constant $\lambda_H$. The inverse can be taken on the full threefold subspace; uniqueness gives reflection symmetry. For smooth $h_C$, smoothness in angle follows as well by rotating the prescribed profile through a parameter: the solution depends smoothly on this translated profile in the fixed Banach spaces, and rotational covariance translates its boundary datum. Elliptic regularity then gives full smoothness on the disk to the order of the metric.

Taking mean in the *material* angle shows $\lambda_H\to w_m-\overline{h_C}$. Indeed $T_0=w_m,\ \psi_0=\theta$, and $\overline{d_f}=O(\|f\|^2)$ since its entire first variation has zero mean. The limiting scalar is positive by the actual true perimeter comparison $L_C<2\pi w_m$. Thus all the displayed line supports belong to one genuine positive parallel curve to the true projected oval for large $H$. Since $n_f\cdot p=O(H^{-1})$ on that equator, restoring each true rim point's real bounded height costs $O(H^{-1})$ in its support inequality. The other true-rim supports gain at least $.185H$. For inner points of the disk the same strict two-directional tests hold: close to the equator $\partial_r(n_f\cdot p)<-c$ so the support separation against a fixed true rim point increases inward for large $H$; farther in its polar component is strictly positive uniformly. The donor normals remain in the region strictly bounded by all true northern rim normal latitudes. At its last circle the disk has the original enclosed Gauss area by its complete isometry. The [relative convex filling](R634-two-embedded-convex-crowns-with-the-actual-collars-and-the-original-curvature-form.md) performs the spatial gluing, retaining the original closed body and genuine collars, and relative Moser gives the stated common marked curvature area.

## Exactly constant clearance against the entire three-dimensional true rim

A second choice of the regular disk can use the whole spatial rim directly. Write $Y(\eta)$ for its fixed true spatial position and define
$$
 H_Y(\psi,d)=\max_\eta\{e(\psi)\cdot Y_h(\eta)+dY_p(\eta)\}.
$$
For $d=0$ the maximizer is unique, smooth in $\psi$ and strictly nondegenerate, since the true horizontal projection is a regular strictly convex oval with curvature bounded away from zero. Compactness gives a uniform gap away from a neighborhood of that maximizer and a uniform negative second derivative nearby. Hence for sufficiently small $|d|$ the maximizer remains unique and smooth in $(\psi,d)$, and so does $H_Y$. In particular $H_Y(\psi,0)=h_C(\psi)$.

The actual northern gates even give a uniform interval of tilted spatial support and a quadratic error there. Use $|d|\le.10$. In the true frame $V_\eta=-uU+QN$, $D=b\cdot(V\times V_\eta)=u(b\cdot N)+Q(b\cdot U)>.43$, $|V_\eta|<2.491,\ |V_h|>.867,\ |p\cdot V|<.499$. These follow from $Q>.7283,\ Q<2.46,\ |u|<.391,\ b\cdot U>.75168/(\sqrt3/2)$. At a critical point for the tilted height put $v=p\cdot V$, $T_h=V_h/|V_h|$, $m_h=T_h\times p$. Then
$$
 e=\pm\sqrt{1-d^2v^2/|V_h|^2}\ m_h-\frac{dv}{|V_h|}T_h .
$$
The $m_h$-component of $V_\eta$ is $-D/|V_h|$ and $|p-vT_h/|V_h||=1/|V_h|$. Therefore on the plus branch $(e+dp)\cdot V_\eta<-.14$, and on the minus branch it exceeds .14; indeed the adverse term is $<.10(2.491)/.867$, and the leading magnitude is $>.43\sqrt{1-(.10(.499)/.867)^2}$. No critical point can merge or be created in this whole interval. At zero tilt the strictly convex projected rim has just one maximum and one minimum; their uniqueness thus persists up to $|d|=.10$. Since $Y_\eta=wV,\ w>1.586,\ w<1.726$, the exact envelope derivative obeys at the maximum
$$
 0\le \partial_{dd}H_Y
   =\frac{(\partial_\eta Y_p)^2}{-(e+dp)\cdot Y_{\eta\eta}}
   < \frac{(1.726\cdot .499)^2}{1.586\cdot .14}<3.35 .
$$
In particular the actual linear-in-tilt approximation $h_C(\psi)+dY_p(\eta_{\max}(\psi,0))$ has nonnegative error below $1.675d^2$ throughout that range. The upper bound for the true $Q$ uses the [reference root bound](R634-two-macroscopic-registered-polar-normal-domains-on-the-same-exact-curvature-sphere.md) below 2.44 and the [true northern error](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md) below .007641. All estimates here are on the original marked closed-angle body.

In the same implicit equation replace $h_C(\psi_f)$ by $H_Y(\psi_f,d_f)$. The derivative at $\epsilon=0$ in the unknown trace is again exactly $\Lambda/w_m$. For all sufficiently large $H$ the resulting complete isometric disk therefore obeys at every point $\theta$ of its maximum circle
$$
 \frac{n_f(\theta)\cdot(X_f(\theta)+Hp)-
             \max_\eta n_f(\theta)\cdot Y(\eta)}
      {|n_{f,h}(\theta)|}
        =\lambda_H,\qquad
 \lambda_H\longrightarrow w_m-L_C/(2\pi)>0 .
$$
The value on the left is the worst true-rim support clearance over all independent physical rim angles, in the horizontal line-support normalization. Its true maximizing contact parameter varies smoothly over the entire corresponding circle. One may also prescribe a small or fixed smooth mean-free angular addition $\sigma(\psi_f)$ to that clearance, by including it with $H_Y$ in the equation; the actual constant tends to the same value when $\overline{\sigma}=0$. The uniform true-rim support and the preceding positive collar attachment follow as before for $\sigma=0$, or whenever $\lambda_H+\sigma>0$. This version includes the actual varying axial height inside the nonlinear function being prescribed.

## One disk retains the exact spatial support prescription and crosses the maximum

For the original analytic closed-angle body its true rim $Y$ is analytic in its angular parameter. Both $h_C$ and $H_Y(\psi,d)$ are real analytic on a neighborhood of the real azimuth circle at $d=0$, by the nondegenerate maximum just proved. Consequently each of the two complete isometric disk choices above extends across its same prescribed maximum circle to an open two-sided isometric collar. In particular the strongest constant three-dimensional clearance identity holds on the very disk whose first fundamental form is continued past the original maximum.

Here are the analytic and uniformity details. Work on the full threefold Fourier subspace including both parities, and rotate the prescribed spatial rim profile in azimuth by a real parameter $t$, so for the spatial test the new function is $H_Y(\psi+t,d)$. The map in $(f,\epsilon,t)$ is analytic in fixed Hölder spaces near $f=\epsilon=t=0$. The scalar equation and analytic Dirichlet inverse are analytic Banach maps; reconstruction uses algebraic operations on positive square roots and linear frame ODEs, analytic in their coefficients. Finally evaluation of the analytic compact-angle function at $(\psi_f+t,d_f)$ is analytic on a Banach neighborhood, by its uniformly convergent local power series. The analytic implicit function theorem gives a solution jointly analytic in $(\epsilon,t)$. For real $t$, rotating the intrinsic argument and counter-rotating the ambient disk about its marked polar axis restores the same pole frame. Uniqueness therefore identifies this parameter family with the angular translates of the unrotated solution. The scalar solutions, normals and boundary shapes have the same covariance, with the explicit ambient rotation undone for the moving vectors. Analyticity in $t$ supplies a uniform positive angular strip for their maximum-circle Cauchy data when $|\epsilon|$ is small. The differences from the rotating data are $O(|\epsilon|)$ on a slightly smaller fixed strip by the joint analytic expansion.

The analytic-in-angle Codazzi evolution used in [the exact equatorial annulus proof](R634-a-noncircular-exact-equatorial-annulus-across-the-northern-maximum-circumference.md) now develops the actual Cauchy data outward on one common short radial interval. Its angular entry stays away from zero on a smaller complex strip. The shrinking-strip existence and difference bounds are uniform for these data near the rotating ones; restricting farther inside the strip gives $C^2$ convergence of the spatial disks there. The continuation is the same disk with its prescribed equatorial support. For any fixed $s<(w_m-\overline{h_C})/[K_g(r_m)w_m]$, lifting it by $H$ retains global two-way support through $r_m+s/H$ for all sufficiently large $H$: at the maximum its worst gap tends uniformly to $w_m-\overline{h_C}$; on this rescaled outgoing interval its tilt contributes $-K_g(r_m)w_m s+o(1)$ at the endpoint. The compact inward and true-collar inequalities are those of the crossing theorem. This gives a single regular physical disk, its exact all-angle equatorial clearance condition, a true outgoing isometric collar and the common spatial gluing.

The axial placement matters for a further isometric attachment. Any full isometric northern wing has $|P_{\rm pole}-Y(\theta)|\le l_N\le2.74$ at each physical rim angle, by the length of its original marked meridian. The [actual length enclosure](R634-common-spatial-poles-for-all-reflection-meridians-of-the-two-true-fillings.md) is independent of the immersion. A placement violating this necessary bound would have to move the retained polar piece to complete the original isometry. The support construction here allows the stated axial placement freedom.
