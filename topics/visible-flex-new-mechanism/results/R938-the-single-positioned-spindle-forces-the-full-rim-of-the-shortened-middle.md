# The fixed single spindle forces the entire boundary of the shortened middle annulus

Use the material in [the two-axis compact design](R938-a-small-round-polar-metric-with-a-physical-two-axis-bridge-of-common-length.md), its returned single physically positioned spindle, and [the complete positive ramp and flat polar end](R938-the-actual-small-spindle-closes-the-entire-positive-ramp-and-outer-flat-annulus.md). For every fitted \(0.19\le\sigma\le0.23\), fix the pole height and the material registration on the open polar disk. Any \(C^2\) isometric immersion on the same metric containing this physical disk agrees with the constructed immersion throughout the positive component and the entire following flat annulus. In particular at the material circle \(t=\texttt{profile.starts[5]}\), its position, both first derivatives, and all three second derivatives are forced. For the compact numerical fit the frozen values are \(\sigma=.19\) and \(H=1.17\).

Fixing only the intrinsic spherical metric or a scalar pole-to-waist distance does not fix this input. Here the two maps have the same positions at every label of an open polar patch, after the one permitted overall Euclidean registration.

## Propagation on the positive component at spatial regularity C²

Let \(X_1,X_2\) denote the constructed and the competing immersions of \(g\). Follow the connected component of \(K>0\) containing the open disk. At a limit point of neighborhoods on which the maps agree, their two-jets agree by continuity. Orient a fixed unit vector \(e\) normal to the common tangent plane there. On a small connected coordinate disk take \(e\) or \(-e\) so the two covariant Hessians of \(z_i=e\cdot X_i\) are positive definite. Indeed,
\[
 \operatorname{Hess}_g z_i=(e\cdot N_i)\,\mathrm{II}_i,\qquad
 \det_g\operatorname{Hess}_g z_i=K(1-|\nabla_g z_i|_g^2).
\]
At the center the normal projection has absolute value one and the common second form is definite. Shrinking the disk supplies uniform positive lower and upper eigenvalue bounds for both Hessians and makes projection onto \(e^\perp\) a local diffeomorphism for both maps.

Set \(w=z_1-z_2\), \(h=(z_1+z_2)/2\), and \(A^{ij}=(\Delta_g h)g^{ij}-\nabla^i\nabla^j h\). The cofactor is linear in a two-by-two Hessian. Polarizing its determinant gives
\[
 A^{ij}\nabla_i\nabla_j w+
 K\langle\nabla(z_1+z_2),\nabla w\rangle_g=0 .
\]
The covariant divergence of \(A\) is \(\nabla_i A^{ij}=-\mathrm{Ric}^{j}{}_{k}\nabla^k h\). This is the contracted commutation identity for Hessians, valid in distributions for \(C^2\) heights by smoothing in a coordinate chart. The metric here is at least \(C^3\). Testing against compactly supported smooth functions gives a scalar divergence-form equation for \(w\) with continuous uniformly elliptic principal matrix and bounded drift. In a surface coordinate chart the matrix is \(\sqrt{\det g}\,A\). The derivative of the leading coefficient is used only through its distributional divergence just computed. After restriction to a smaller disk, the elliptic matrix can be extended by the identity and the bounded drift by zero off the disk. Thus the drift belongs to \(L^q\) for \(q>2\), as required by [Alessandrini, Theorem 1.1 and (1.2)–(1.4)](https://arxiv.org/pdf/1004.4527).

The function \(w\) vanishes on a nonempty open subdisk; strong unique continuation makes it zero throughout the connected coordinate disk. The horizontal projections now induce the same positive metric \(g-dz_1^2\) into \(e^\perp\). Their local composition is a Euclidean local isometry. Its derivative is an orthogonal frame, and the Euclidean connection has zero Christoffel symbols, so that the local isometry has zero second derivatives. It agrees with the identity on the open overlap and hence is the identity after possibly shrinking the neighborhood to a common invertible chart. This establishes openness at each limit point. Connectedness propagates equality throughout the positive component, including to its flat edge by continuity of the two-jets.

## Propagation along the actual cone rulings

On the flat side the constructed ring has \(\ell>0\), and its ruling direction in the material frame is transverse to the ring. At any point on the last common full ring the competing second form has the same nonzero circumferential entry. On a sufficiently small one-sided patch its shape has rank one because \(K=0\) and that entry remains nonzero. In particular \(N_u\ne0\). Choose a fixed vector \(a\) with \(\partial_u(a\cdot N)\ne0\) and use \((t,\nu)=(t,a\cdot N)\) for local \(C^1\) coordinates. The rank-one Gauss map is \(N=\Gamma(\nu)\): at fixed \(\nu\) its derivative lies in the line spanned by \(N_u\) and is annihilated by \(a\), hence is zero. The support \(d=\Gamma(\nu)\cdot X\) is also independent of \(t\). Differentiating with respect to \(\nu\) at fixed \(t\) gives a second plane equation for this curve,
\[
 \Gamma(\nu)\cdot X=d(\nu),\qquad
 \Gamma'(\nu)\cdot X=d'(\nu).
\]
Since \(a\cdot\Gamma'=1\) and \(\Gamma\cdot\Gamma'=0\), their common locus is one straight spatial line. The immersion makes each local ruling a regular segment. Parameterized by its length, it is an intrinsic geodesic. Indeed its ambient chord already equals its induced length, so every competing intrinsic path has at least that length; the usual smooth metric geodesic equation applies.

At the ring, the ruling foot and its oriented spatial tangent are given by the known null direction of the common shape operator, with the sign chosen into the flat interval. Their initial material coordinates and unit speed similarly agree. Uniqueness for the intrinsic geodesic initial value problem and uniqueness of the spatial straight line then identify the two maps on the same labelled neighborhood. The transverse rulings cover a collar of the ring by compactness. The explicit flat development has \(\ell>0\) and a positive ruling-map Jacobian on the entire closed interval. Reapplying the local argument at each limiting common ring proves equality up to its far boundary. This argument uses no third derivatives of the competing immersion and no assumption on rank away from the successively identified neighborhoods.

For the fixed spindle the remaining static problem can therefore impose the full polar ring as ordinary material boundary data. A \(C^2\) isometric middle matching the fixed positions, frame and second form at this ring glues spatially with two matching jets: the tangential parts of all second derivatives are already set by the common metric connection. Cross-piece embedding and global reach still require separate estimates. A finite numerical recovery of this ring tests a candidate quantitatively; the uniqueness argument applies to the exact solution of the ramp and the exact flat development.
