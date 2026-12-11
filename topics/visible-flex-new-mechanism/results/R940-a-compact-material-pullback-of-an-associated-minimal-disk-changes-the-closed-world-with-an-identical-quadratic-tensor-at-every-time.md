# Compact material disks with different world orientations and the same quadratic metric increment

Let $F_t:M\to\mathbb R^3$ be a closed family of regular $C^2$ maps, continuous in the spatial $C^2$ topology. Choose a fixed $C^2$ map $z:M\to\mathbb C$ that vanishes off a material disk. Let $g$ and $a$ be holomorphic on a simply connected neighborhood containing the image and $0$. Set
$$
 W(z)=\int_0^z a(w)(1-g(w)^2,\,i(1+g(w)^2),\,2g(w))\,dw,\qquad
 V_t=R_t\operatorname{Re}(e^{i\theta_t}W(z)),
$$
where $R_t\in SO(3)$ and $\theta_t$ depend continuously only on time. The complex vector under the integral has complex bilinear square zero. Its real and imaginary parts are orthogonal with the same squared norm $|a|^2(1+|g|^2)^2$. Thus the physical loads have one material quadratic form
$$
 dV_t^\top dV_t=|a(z)|^2(1+|g(z)|^2)^2
 [\,d\operatorname{Re}z\otimes d\operatorname{Re}z+d\operatorname{Im}z\otimes d\operatorname{Im}z\,].
$$
This holds across the complete cutoff and across branch points. The cutoff belongs inside the argument $z$. The actual surface is $Y_t=F_t+V_t$, including the initial time.

Several kernels can have disjoint material supports and independent rotations and associated phases. Within each disk all variable holomorphic coefficients share its $g,R_t,\theta_t$. Any linear combination there is again one null curve of the same form. The quadratic increments of the whole world therefore agree between all phases. Write $G_t=dF_t^\top dF_t$ and $L_t=2\operatorname{sym}(dF_t^\top dV_t)$. For any $0<l<1<u$, the affine tensor inequalities
$$
 G_t+L_t-u(G_0+L_0)\preceq0,\qquad l(G_0+L_0)-(G_t+L_t)\preceq0
$$
imply $l\,dY_0^\top dY_0\preceq dY_t^\top dY_t\preceq u\,dY_0^\top dY_0$. The common quadratic contributes a negative semidefinite correction to both left sides. The finite comparison uses the first fundamental form of the new initial surface. Multiple independent coefficient sets at different times would lose this identity.

## Retaining the original initial diameter

Put $c=F_0(p)$ and choose $B(O,\rho)$ in the convex hull of the same initial image, with $O\ne c$. Choose $0<R<\rho$ and write $d=|O-c|$. Choose the first basis vector of the Weierstrass triple along $O-c$. Two initial unit tangent vectors at $c$ give an orthogonal complex projection $\xi$ of $(F_0-c)/R$. In the ball $|F_0-c|<R$, $|\xi|\le1$. Define $z=\chi(1+\sigma\xi)$ there and zero elsewhere, with a $C^2$ material cutoff $0\le\chi\le1$ equal to $1$ near $c$ and vanishing with both derivatives on its outer boundary. The implementation takes $g(z)=\sigma z$, scales $W$ by $d$, and uses the columns $a=1$ and $a=1+\eta z^k$ with $0\le k\le2$, $\eta\in\{\pm\sigma,\pm i\sigma\}$. The initial rotation and phase are the identity and zero respectively.

Write $s=1+\sigma$. For each initial column, after division by $\chi>0$ the real spatial vector differs from $O-c$ by at most
$$
 E=d\,\big[\sigma+\sigma s^2+\sigma^2s^3/3+
                 \sigma s^3(1+2\sigma s+\sigma^2s^2)\big].
$$
This follows by integrating each monomial and by $|z|\le\chi s$. For the two orthogonal real and imaginary components of $(1,i,0)$, the real-vector norm of the complex multiple is exactly the modulus of that multiple. The same estimates bound every rotated and phase-shifted column by $d+E$ in norm. Taking $\sigma=\min(.18,(\rho-R)/(24d))$ gives $E<\rho-R$. Accordingly $F_0+\operatorname{Re}W(z)$ is a convex mixture with weights $1-\chi,\chi$ of $F_0$ and a point in $B(O,\rho)$. Nonnegative coefficient weights totaling at most one at each disk preserve this property. The whole new initial image is inside the old convex hull. Since $c$ and the farthest point of $B(O,\rho)$ from $c$ belong to that same hull, $d+\rho\le D_0$. A per-disk coefficient budget $b$ bounds the displacement by $bD_0$ at every time. The initial support balls can avoid every protected material mark. The signed material witnesses then keep all their positions. An existing positive unmarked image lower bound loses at most $2bD_0$.

## Evaluating the actual shape

The derivative of $V$ at a station is available from the polynomial and from the fixed initial material map. If $n,b$ are the oriented normal and second fundamental form of the original time slice, and $U=dY$, its new normal is the unit cross product with the original orientation. Its exact second form is
$$
 b^Y_{ij}=b_{ij}(n\cdot n_Y)+(\nabla^2_{G_t}V)_{ij}\cdot n_Y,\qquad
 \partial_i n_Y=-b^Y_{ij}(U^\top U)^{jk}\partial_kY .
$$
For any complex scalar seed $z=z(F_0)$ the covariant Hessian in the moving metric equals its Hessian in $G_0$ plus $(\Gamma_0-\Gamma_t)dz$. This reduces the new geometric input to one connection difference on the active disks. The program evaluates that difference with a centered five-point derivative of the actual registered Gram, checks the resulting normal jet on a second spatial scale, and compares it to independent differences across the center and transition. These numerical checks must be distinguished from an interval proof for the new surface. The original tube certificate belongs to its original surface.

[Material null curves](../scripts/r940_pull_one_holomorphic_null_curve_back_to_several_material_disks_of_the_whole_torus_without_increasing_its_initial_diameter.py) · [Physical tensor and geometry directions](../scripts/r940_eliminate_the_full_quadratic_increment_from_all_time_pairs_of_a_registered_material_torus_null_curve.py) · [Actual closed-torus evaluation](../scripts/r940_change_a_complete_torus_by_an_associated_minimal_disk_family_and_compare_the_actual_same_initial_metric_across_time.py)


## Choosing a single physical orientation and associated phase

Write the homogeneous real quaternion rotation polynomial as $\mathcal R(qq^\top)=R(q)$ for real unit $q\in\mathbb R^4$. The map $\mathcal R$ is real-linear on symmetric matrices and extends complex-linearly. The exact convex hull of the joint atoms $e^{i\theta}qq^\top$ consists of the complex symmetric matrices $Z$ for which there is a real symmetric $Q$ satisfying
$$
 Q\succeq0,\quad \operatorname{tr}Q=1,\qquad
 \begin{pmatrix}Q&Z\\Z^*&Q\end{pmatrix}\succeq0.
$$
Necessity follows by summing the two-by-two scalar circle blocks tensored with $qq^\top$. For sufficiency, restrict to the support of $Q$. The off-diagonal block vanishes on its orthogonal complement, and $K=Q^{-1/2}ZQ^{-1/2}$ is a complex symmetric contraction. The unitary matrix
$$
 U=\begin{pmatrix}K&(I-KK^*)^{1/2}\\(I-K^*K)^{1/2}&-K^*\end{pmatrix}
$$
has dimension $2\operatorname{rank}Q$. Compress its spectral projections to the upper block to obtain positive matrices $E_j$ with $\sum E_j=I$ and $\sum e^{i\theta_j}E_j=K$. Replacing each $E_j$ by $(E_j+E_j^\top)/2$ keeps these two identities because $K=K^\top$, and makes all the weights real positive semidefinite. Conjugate by $Q^{1/2}$ and split each real positive matrix into rank-one real weights. The weights sum to one in trace and give the required actual atoms. Resolving the spectral projections into complex orthonormal eigenvectors makes each real part a sum of at most two real rank-one matrices. Thus at most $4\operatorname{rank}Q$ atoms suffice.

For the registered stress on a disk, the pressure of one real atom is $-\operatorname{Re}(e^{i\theta}\sum C_{ab} R(q)_{ab})$ with $C$ computed from the actual tangent and material loads. At a fixed angle its maximum is the largest eigenvalue of a real symmetric four-by-four matrix. On an equally spaced grid of $m>2$ angles the best value is at least $\cos(\pi/m)$ times the exact maximum: at an optimal $q$ keep that quaternion and take the nearest grid angle to its maximizing phase.

The [orientation selector](../scripts/r940_choose_the_true_associated_phase_and_spatial_rotation_from_the_whole_disk_metric_pressure_on_a_closed_torus.py) also uses one shared atom against up to six signed spectral contacts on a disk. A linear-programming exchange bounds the optimal worst improvement among mixtures. The real candidates are taken from the actual exchanged atoms and, when numerically resolved, from the unitary dilation of the resulting marginal. The implementation chooses one genuine rotation and one phase at each knot, aligns quaternion signs, lifts the circle phases, and interpolates continuously before the spatial and temporal checks. Feasibility of a mixture alone does not imply feasibility of a single physical orientation.
