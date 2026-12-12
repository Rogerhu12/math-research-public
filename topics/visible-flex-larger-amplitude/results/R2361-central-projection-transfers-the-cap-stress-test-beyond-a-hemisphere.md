# R2361. Central projection transfers the full cap stress test to caps larger than a hemisphere

**Proved.** The single-plane graph charts used in [R2353](R2353-uniform-density-of-physical-variations-and-signed-waves-across-weakly-elliptic-graph-disks.md) and [R2357](R2357-nonnegative-physical-wave-loads-on-complete-saddle-bands-and-at-convex-projected-ends.md) may instead be central-projection charts, with a different eye and plane on each end. The physical surface and its ordinary Euclidean metric variations remain the ones being tested. The new planar stress is the original stress in central coordinates multiplied by a positive scalar. Consequently the measure proof, the nonnegative cone, the uniform-in-time density assertions, and the treatment of a parabolic boundary all still apply.

### A check on the actual three-dimensional positions

After translating the eye $O$ to zero and rotating the plane, set $s=F\cdot e_3$. Require $s>0$ on the cap neighborhood and use coordinates
$$
 (u,v)=(F_1/s,F_2/s),\qquad P=(u,v,1),\qquad F=sP,\qquad h=1/s .
$$
For oriented material coordinates $(r,q)$ the planar Jacobian is exactly
$$
 \det D_{r,q}(u,v)=\frac{F\cdot(F_r\times F_q)}{s^3}.
$$
It suffices on a closed material disk to check that $s>0$, that the physical support $(F-O)\cdot n$ never vanishes (in untranslated positions), and that the projected boundary is a simple Jordan curve. Indeed the interior Jacobian has fixed nonzero sign. For a point off the projected boundary the count of its interior preimages, with that sign, equals the winding number of the projected boundary. It is zero outside the Jordan curve and has absolute value one inside. An interior preimage of the boundary is impossible by local openness and the absence of exterior preimages. This proves single coverage of the disk. Local inverses at the boundary extend it to a graph neighborhood when these data hold on a surface neighborhood: if injectivity failed arbitrarily close to the compact disk, a pair of coincident projections would have limits on the disk, contrary either to its injectivity or to local invertibility at their common limit.

### Exact equilibrium in the central coordinates

Write $\sigma^{ij}$ for the contravariant measure components including density in $(u,v)$. Equilibrium of the original physical immersion is
$$
 \partial_j(\sigma^{ij}\partial_i F)=0.
$$
Its vertical component is $\partial_j(\sigma^{ij}s_i)=0$. Substituting $F_i=s_iP+sP_i$ in the two horizontal components and subtracting the corresponding multiple of the vertical component gives
$$
 \partial_j(s\sigma^{ij})+s_j\sigma^{ij}=0,\qquad
 \tau^{ij}=s^2\sigma^{ij},\qquad \partial_j\tau^{ij}=0 .
$$
The product rules are valid in distributions for $C^2$ geometry and finite measures. Since $s_i=-s^2h_i$, vertical equilibrium now reads $\partial_j(\tau^{ij}h_i)=0$, hence
$$
 \tau:D^2h=0 .
$$
These are exactly the planar divergence and scalar equilibrium identities used for a graph. Multiplication by $s^2>0$ preserves polar semidefiniteness and measure support, including boundary-supported stress.

The second derivative identity
$$
 F_{ij}=\frac{s_i F_j+s_j F_i}{s}-s^2 h_{ij} P
$$
gives $B_{ij}=-s(F\cdot n)h_{ij}$. Thus weak ellipticity and almost-everywhere definiteness of the actual second form on an end disk give the same fixed-sign Hessian hypothesis for $h$. If stress has been shown to vanish off that disk, R2353 applied to $\tau,h$ eliminates it on the disk as well. For the additional convex-end argument of R2357 it suffices that the **central projection** of the nonnegative-curvature set is the required convex disk. Once the complete height-band tests have localized the stress to that end, $\tau$ is compactly supported in the chart. Its planar divergence equation gives $\int D^2\Phi:\tau=0$ for the convex cutoff function in R2357. The squared factor in $\tau$ preserves the saddle sign, so this eliminates the remaining saddle stress before the disk energy test. No Euclidean metric or wave amplitude is transported through an asserted isometry of the two graph surfaces; the identities follow directly from the physical equilibrium.

### Why the viewing point matters on a sphere

A convex orthographic graph disk with a semidefinite Hessian of one sign has total positive curvature at most $2\pi$. Its ordinary Gauss image lies in a hemisphere. At each interior point where the Hessian is definite the gradient has no second preimage: equality of two gradients of a differentiable convex function on a convex domain forces affinity on their joining segment, contradicting definiteness at that point. Apply the area formula to the Gauss map on the positive-curvature locus. Hence a sphere with a nonempty open saddle set cannot have all its nonnegative curvature in just two such orthographic convex graph disks, by Gauss–Bonnet.

In contrast take the cap of the unit sphere given by $F_3\ge-1/2$. Its total curvature is $3\pi$. Use $O=(0,0,-3/4)$ and $e_3$ upwards. On this cap the central height is at least $1/4$ and the support is $(F-O)\cdot F=1+3F_3/4\ge5/8$. Its projected boundary is the circle of radius $2\sqrt3$. It is therefore a single central chart on a cap strictly larger than a hemisphere and its image disk is convex. This example illustrates the projection criterion, without asserting it for the full R2151 nonnegative-curvature set. The actual complete bands, material signs, cap projections, physical correction sizes and curvature still require their own tests.
