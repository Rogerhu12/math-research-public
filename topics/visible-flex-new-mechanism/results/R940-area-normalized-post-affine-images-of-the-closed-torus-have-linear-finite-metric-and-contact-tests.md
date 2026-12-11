# Physical post-affinities of a thick closed torus under a fixed metric comparison

Let $X_t$ be the [all-knot physical torus](R940-a-saved-world-and-material-direction-lowers-both-extreme-registered-strains-on-the-ninth-torus.md#complete-normal-tube-for-the-changed-all-knot-world). Its area is constant and its entire closed movie satisfies the required normal tube and both motion bounds.

## A lower bound for the positive world matrices

Suppose $Y_t=P_t^{1/2}X_t$, with $P_0=bI$ and $(b+d_t)I\preceq P_t\preceq(b+2d_t)I$, $d_t\ge0$. These conditions preserve the tube relative to the actual new initial diameter. If a common metric is within relative error $\epsilon<1$ in every phase, write $u=(1+\epsilon)/(1-\epsilon)$. Surface area gives $1+d_t/b\le u$. The restriction of $P_t^{1/2}$ to a tangent plane has singular-value ratio at most $\sqrt{(b+2d_t)/(b+d_t)}$. The Dirichlet energy matrix of the transformed phase therefore differs from that of the original phase by factors between the inverse of this number and the number itself. This follows by applying the two-dimensional singular-value bound to each trial one-form and taking the infimum in its marked class. The initial similarity preserves its marked energy exactly. Every identity-homotopic registration preserves the same marked classes. Consequently each original initial-to-time marked-energy ratio $\rho$ satisfies
$$
\rho\le u\sqrt{(2u-1)/u},\qquad
u\ge\frac{1+\sqrt{1+8\rho^2}}4 .
$$
The directed $0$ to $315$ energy ratio exceeds $1.1072979804923$, so **every such positive-matrix movie requires $\epsilon>0.03471230$**, even after choosing its best fixed metric and registrations in this mapping class. The [physical affine optimization](../scripts/r940_change_the_certified_torus_with_a_free_initial_similarity_and_positive_time_dependent_physical_matrices.py) also prices the three registered Gram entries on the selected fixed tensor. It uses a free initial similarity.

## Equal-area affine images with both signs of anisotropy

For one old phase let $P$ be positive definite. Write $n$ for the original unit normal, $\Pi=I-nn^\top$, and $\langle\cdot\rangle$ for its surface-area average. The area multiplier before normalization is
$$
\theta(P)=\left\langle\sqrt{\det(P)\,n^\top P^{-1}n}\right\rangle .
$$
This is concave and positively homogeneous in $P$, since its integrand is the determinant square root of the compression of $P$ to the tangent plane. If $P=\sum w_jP_j$ with $w_j\ge0$, then
$$
m(P)=\sum w_j\theta(P_j)\;\le\;\theta(P)\;\le\;M(P)=\tfrac12\langle\operatorname{tr}(\Pi P)\rangle .
$$
Both endpoints are linear in the weights. The map $Y_t=\sqrt{b/\theta_t(P_t)}P_t^{1/2}X_t$ has constant area $b A(X_0)$. With $P_0=I$ its initial diameter is $\sqrt bD_0(X)$. At a material point let $T$ contain the two old tangent rows. For fixed $b$, target $g$ and $\epsilon$, the two affine matrix inequalities
$$
bTPT^\top\succeq (1-\epsilon)M(P)g,\qquad bTPT^\top\preceq(1+\epsilon)m(P)g
$$
suffice for both true metric inequalities. For a single initial dictionary element $I$ they are exact at the identity.

There is a compatible contact constraint. For a nonzero oriented old chord $d$ from a material point with normal $n$, let $v=d/|d|$ and $c=2r|n\cdot d|/|d|^2$. For a unit tangent direction $v$ instead let $c=r|\mathrm{II}(v,v)|$. Under the normalized affinity the corresponding dimensionless ratio at the new radius $\sqrt b\,r$ is exactly
$$
c\,\frac{\sqrt{\theta(P)}}{(v^\top Pv)\sqrt{n^\top P^{-1}n}} .
$$
Cauchy–Schwarz gives $1/(n^\top P^{-1}n)\le n^\top Pn$. The arithmetic-geometric mean inequality proves that
$$
v^\top Pv\ \ge\ \tfrac12 c\,[M(P)+n^\top P n]
$$
suffices at a finite step. It is linear in the same coefficients and is exact at $P=I$. Testing every oriented chord proves the normal-tube condition by the chord characterization of reach. A finite set of normals and chords gives only a finite test. Directed full-surface averages, or stated outward bounds for them, are needed for a quantitative continuum certificate. The transformed endpoint marks and the actual unmarked displacement also require their own estimates.

## Adding physical directions on both independently covered tori

The three secant fields from the two retained closed worlds and two local spatial fields oriented by the measured extremal strains gave a new accepted quarter step. The physical and registered metric at 698 comparison times now gives $(0.32100628923,0.32165256324)$ against the same static tensor. Its preceding all-knot world gave $(0.32155833692,0.32192910434)$. The new initial diameter is less than $2.588620650831$; the signed motions exceed $0.30756764D_0$ and $0.57587438D_0$, and unmarked motion exceeds $0.18861186$. The largest measured geometry ratio at 450 times is $0.99603751$. The first marked coordinate span grew from approximately $0.10219$ to $0.10460$. Its held complete metric improved, while its marked modulus still requires a physical correction.

The [independent full comparison](../scripts/r940_preserve_and_certify_the_joint_two_world_quarter_step_against_its_actual_initial_diameter_and_the_same_frozen_material_metric.py) reopens the true quarter step with the original material chart, evaluates both registered spectra against its parent on the same new grid, and computes five directed period matrices and a continuous geometric cover. The [equal-area post-affine calculation](../scripts/r940_optimize_equal_area_physical_affinities_on_the_covered_torus_against_one_tensor_and_its_actual_curvature_and_chords.py) takes this accepted quarter step as its physical base. Its normalization is applied after the actual conformal pole map. The retained integer world and material controls for the quarter step reside in artifact 16502885774 with ZIP SHA-256 `bcc53ab880cd584a65b54abcb1a10d85c355dda8f0f3a1d2e9c38eb123e576ee`.

## Recentring the contact tests at a finite affine deformation

A feasible affine deformation can serve as the exact point of tangency for the next inner test. Fix $P_*>0$, let $J_*(n)=\sqrt{\det(P_*)n^\top P_*^{-1}n}$ and set
$$
w_n=\frac{P_*^{-1}n}{n^\top P_*^{-1}n},\qquad
C_n=P_*^{-1}-\frac{P_*^{-1}nn^\top P_*^{-1}}{n^\top P_*^{-1}n}.
$$
The concave area multiplier has the linear upper support $M_*(P)=\tfrac12\langle J_*(n)\operatorname{tr}(C_n P)\rangle$. To verify it, take any orthonormal tangent frame $U$ at the point. The derivative of $\sqrt{\det(U^\top P U)}$ at $P_*$ involves $U(U^\top P_*U)^{-1}U^\top=C_n$. Concavity and positive homogeneity then give the stated global linear upper support. The normal factor $h_n(P)=1/(n^\top P^{-1}n)$ has the linear upper support $w_n^\top P w_n$, by minimization over $w\cdot n=1$. Both supports agree with their functions at $P_*$.

With $\tau_n=\sqrt{h_n(P_*)/\theta(P_*)}$, the single linear expression
$$
\tfrac12\big[\tau_n M_*(P)+\tau_n^{-1} w_n^\top P w_n\big]
$$
majorizes $\sqrt{\theta(P)h_n(P)}$ for all positive $P$ and agrees with it at $P_*$. Multiplying by each true $c$ from the preceding section and comparing with $v^\top P v$ preserves both signs of the contact test. Including $P_*$ itself among the area dictionary vertices also makes the lower area interpolation exact at the chosen phase. These supports permit finite updates about a physically changed world.
