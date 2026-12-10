# A rigid copy of a material disk in a moving closed torus

Let $c_t=F_t(p)$ at a fixed material point. The rows of $E_t=G_t(p)^{-1/2}T_t(p)$ and the oriented unit normal $a_t$ give an orthonormal world frame. Coordinates relative to this frame are $(z,w)$, defined by $z=E_t(x-c_t)$ and $w=a_t\cdot(x-c_t)$. Write the initial surface near $c_0$ as a graph of height $h_0(z)$ and denote its original material label by $q_0(z)$ in the local lift at $p$. The initial surface on this branch has certified reach at least $r=2.58503851148/10$, using the directed lower diameter and the initial reach proof. The construction uses $|z|\le .72r_{\rm work}<.73r$, where the working radius uses the larger directed upper diameter $2.586415029$.

To see why this initial graph exists on the indicated disk, take the intrinsic ball of radius $\pi r/3$ at $p$. Its geodesic polar coordinates are regular up to that radius: the curvature bound and the closed-geodesic-loop injectivity estimate on a closed Euclidean surface of reach $r$ give injectivity radius at least $\pi r$. Along each radial geodesic of length $s\le\pi r/3$ the initial tangent projection of the displacement is at least $r\sin(s/r)$ in its own starting direction. This follows by integrating the tangent angle bound $u/r$ along the geodesic. The normals have positive scalar product at least $1/2$ with $a_0$, so projection is locally invertible throughout. Its boundary avoids the planar disk of radius $\sqrt3r/2$. Its degree on that disk is one since the origin has only the preimage $p$ and the projection preserves orientation. Thus the chosen sheet has a unique inverse over the required disk.

On the moving surface use the world cutoff $\chi(x)$ supported in $|x-c_t|<R_t$ and equal to one on a smaller concentric ball. Let $S$ be an odd $C^2$ function, equal to the identity for $|u|\le a/2$ and bounded by $a$. Set
$$
 \Phi_t(x)=x+a_t\chi(x) S(h_0(z)-w),\qquad
 Q_t(q)=q+\chi(F_t(q))D(q_0(z)-q).
$$
Here $D$ is a smooth periodic vector function, equal to its argument in a fixed small box about zero and vanishing before a cut of the torus lift. The candidate surface at material $Q_t(q)$ is $\Phi_t(F_t(q))$. On an open neighborhood of $p$ the cutoff equals one and both truncations equal the identity. The projection of the original moving surface is regular there since $E_t$ came from its own tangent plane. Therefore $Q_t=q_0(z)$ there, and the candidate is the **entire initial material patch in a rigid pose** on this open neighborhood. Its registered metric, all intrinsic distances within the patch, and its second form in the transported orientation are the initial ones. At $t=0$ the identity of the whole initial surface follows when the support ball lies on the single initial graph. This holds at the above radii: any point within Euclidean distance $.73r$ of $p$ has intrinsic distance at most $2r\arcsin(.73/2)<\pi r/3$ by the reach chord-arc bound.

The joining ring admits a two-jet evaluation without numerical differentiation of the old material Christoffel symbols. At $q_0(z)$ write $A=T_0E_0^T$ in row-derivative convention. Then
$$
 D_zq_0=A^{-1},\qquad \nabla h_0=A^{-1}T_0a_0,\qquad
 D_z^2h_0=\frac{A^{-1}b_0A^{-T}}{n_0\cdot a_0}.
$$
Let $U_i=d\Phi_t(T_i)$ and choose the normal $m$ from the oriented cross product of $U_1,U_2$. In the old parameter $q$, the actual second form of the new physical surface is
$$
 b'_{ij}=m\cdot\left(D^2\Phi_t(T_i,T_j)+b_{ij}d\Phi_t(n_t)\right).
$$
The omitted original tangential acceleration is a linear combination of $U_1,U_2$, hence has zero scalar product with $m$. This remains valid if the **ambient** derivative has zero normal eigenvalue on the rigid core. The registered Gram test compares $UU^T$ to $D Q_t\,g_0(Q_t)\,D Q_t^T$ in the old parameter. The globally periodic additive registration has degree one; a positive determinant on the whole torus makes it a global diffeomorphism.

At the terminal time choose $R_1$ smaller than half the distances from its center to the other signed material witness positions. If the center coincides with a signed label it is fixed there, including by $Q_1$. All signed witnesses then retain their positions. If the parent unmarked distance has lower bound $E>0$, choose $a<E/4$. The physical displacement everywhere is at most $a$, so the new unmarked distance is at least $E-a$. At intermediate times the true Jacobian of $Q_t$, the immersion, both local focal signs, and all potential nonlocal contacts of the joining rings still need verification. The cutoff can be reduced to a proper fraction in a trial; only the full cutoff transplants the exact open material patch.

[Initial graph and physical second form](../scripts/r940_transplant_a_positive_width_initial_material_disk_using_the_true_two_jet_of_its_tangent_graph.py) · [Closed-torus comparison on the actual returned parent](../scripts/r940_join_a_true_rigid_initial_disk_to_the_returned_closed_torus_and_measure_the_actual_fixed_metric_and_both_focal_signs.py).
