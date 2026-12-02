# A marked harmonic chart for comparing the full metrics of changing embedded tori

Let \(S_0,S_1\) be smooth closed connected oriented Riemannian surfaces of genus one. Identify their oriented integral cohomology lattices by a material marking. On each choose the corresponding ordered classes \(Z,B\), with \(\int Z\wedge B=-1\), and their unique harmonic representatives \(z,b\). Choose one base point on each. The following criterion tests the existence of an orientation-preserving isometry in the marked identity class. A prescribed material identification must itself agree with the indicated translation in these charts.

## Exact full metric criterion

Define \(\lambda=|b|_g^2\), \(P=\int|b|^2dA\), \(Q=-\int\langle z,b\rangle dA\) and
\[
 \chi(p)=\left(\int_{p_*}^p z,\int_{p_*}^p b\right)\pmod{\mathbb Z^2}.
\]
These coordinates define a global diffeomorphism. With \(x,y\) the unit-period coordinates, set
\[
 G(P,Q)=(P\,dx+Q\,dy)^2+dy^2,\qquad L=\lambda\circ\chi^{-1}.
\]
Then \(g=\chi^*(G/L)\). There exists an isometry preserving the marking if and only if \(P_1=P_0,\ Q_1=Q_0\) and there is a translation \(\theta\in\mathbb R^2/\mathbb Z^2\) for which \(L_1(w+\theta)=L_0(w)\) at every \(w\). All such isometries are \(\chi_1^{-1}\circ T_\theta\circ\chi_0\). For an arbitrary chart translation the eigenvalues of the full pulled-back metric relative to \(g_0\) are exactly
\[
 \frac{L_0(w)}{L_1(w+\theta)}\operatorname{eig}(G_0^{-1}G_1).
\]
This statement allows the scalar pattern to change in physical coordinates. It also retains both real parameters in the marked conformal structure. For families, the choices of translations and charts must give a continuous material family with the prescribed regularity. The criterion itself covers two specified times.

Indeed the period classes are integral so \(\chi\) is well-defined. In the isothermal complex structure \(b+i*b\) or its conjugate, according to star convention, is a nonzero holomorphic differential. A nonzero holomorphic differential on a compact genus-one Riemann surface has no zeros, since its zero divisor has degree \(2g-2=0\). Thus \(b,*b\) are a pointwise basis. Both are harmonic and the harmonic space has dimension two. Write \(*b=Az+Cb\). Wedging on the left with \(b\) and integrating yields \(A=P>0\). Wedging on the left with \(z\) gives \(C=Q\). This also shows \(z\wedge b=-\lambda dA/P\). Consequently the compact local diffeomorphism \(\chi\) is a covering of absolute degree one by the integral pairing. The identity \(\lambda g=(*b)^2+b^2\) proves the formula. An orientation-preserving isometry carrying the chosen classes to their counterparts must pull the harmonic representatives back exactly by uniqueness. The two chart coordinates therefore differ by one constant translation on a connected surface. Conversely the displayed formula for \(g\) verifies the isometry. The last eigenvalue identity follows by multiplying both constant matrices by their scalar conformal factors.

The energy matrix of \((z,b)\) has determinant one: substituting \(z=(*b-Qb)/P\) gives entries \(((1+Q^2)/P,-Q; -Q,P)\). This is a useful independent check on a finite approximation. Changing the integral marking of \(z\) by \(k b\) changes \(Q\) by \(-kP\). The same marking must be transported between shapes before a change in \(Q\) can be interpreted.

## An explicit material derivative

Work on a fixed differentiable parameter surface with a smooth path of metrics induced by physical embeddings \(F_h\). Pin additive potentials at one material point. Let \(k=\dot g\), \(\mathcal C=(\operatorname{tr}_g k/2)I-k^\sharp\). For a cohomology class with harmonic representative \(a\), \(\dot a=d\dot\phi_a\); its periods are fixed. Differentiating the weak harmonic equation gives
\[
 \int\langle d\dot\phi_a,dv\rangle dA
   =-\int\langle \mathcal C a,dv\rangle dA.
\]
The differentiated energy \(E_{ab}=\int\langle a,b\rangle dA\) obeys
\(\dot E_{ab}=\int\langle a,\mathcal C b\rangle dA\), since both terms with exact variations vanish by harmonicity. In particular \(\dot P=\dot E_{bb}\), \(\dot Q=-\dot E_{zb}\). The material derivative of \(\lambda\) at a point is \(2\langle b,d\dot\phi_b\rangle-k(b^\sharp,b^\sharp)\). For a physical velocity \(W\), \(k_{ij}=\langle\partial_i W,\partial_jF\rangle+\langle\partial_iF,\partial_jW\rangle\). This formula includes tangential and normal velocities and has no choice of shape-operator sign.

At \(p=\chi^{-1}(w)\) one has \(\dot\chi(p)=(\dot\phi_z,\dot\phi_b)\). Differentiating the inverse chart gives
\[
 \frac{d}{dh}\log L_h(w+h\xi)\big|_0
 =\dot{\log\lambda}(p)+D_w\log L(w)\,[\xi-\dot\chi(p)].
\]
The infinitesimal marked-isometry equations are \(\dot P=0,\dot Q=0\) and vanishing of this advected scalar everywhere for a single constant \(\xi\). A desired physical tangent velocity \(U\) on a material band further requires
\(\xi=\dot\chi+d\chi(U-W)\), where \(U-W\) is tangent under the chosen physical transport. These are linear equations at a fixed shape. Integrating a path of solutions additionally requires regular embeddings, continuation and verification of the full finite-time metric. A pointwise infinitesimal solution alone gives no such continuation.

## Constructive discrete marking and safeguards

Orient every edge of a closed genus-one triangular mesh. Use the integer intersection cochain with a pushed-off strip about the marked core to obtain a closed primitive \(B\). A primal spanning tree and a dual spanning tree disjoint from it leave two edges \(u,v\). A closed cochain modulo a vertex coboundary has a unique representative zero on the primal tree and determined by its entries on \(u,v\): subtract its primal-tree potential, prescribe the two remaining entries, and solve face closure by leaf elimination in the dual tree. The last face equation is redundant because the surface has no boundary. These two coordinates identify integral cohomology with \(\mathbb Z^2\). If \(B\) has coordinates \(b_u,b_v\), choose integers \(a,d\) with \(a b_u+d b_v=1\). The class with coordinates \((d,-a)\) is complementary. Choose its sign by the integrated wedge. The integrated wedge of closed Whitney forms equals the cohomological pairing, as also follows by pulling back unit-square area under the associated piecewise-affine map. Keep both cochains unchanged on all subsequent shapes using the same labelled triangles.

On each mesh solve for both periodic vertex potentials with a pinned cotangent stiffness matrix. The periods give consistent lifts of all three vertices in each local chart triangle. Its Jacobian has signed density \(n\cdot(z\times b)\). If every triangle has strictly negative Jacobian and the total signed degree is \(-1\), the full piecewise-affine chart is a homeomorphism: on the interior of any face choose a regular value outside all edge images. Every preimage contributes the same sign, hence it has exactly one preimage. At edges the coherent adjacent orientations give local glueing; around a vertex all nondegenerate consecutive angular sweeps have the same sign, giving a positive integral winding in absolute value. A winding larger than one would give multiple nearby regular preimages. Compactness then gives the asserted homeomorphism. In floating point, signs and the nominal degree are diagnostics until directed bounds have been established.

The exact finite physical metric on an invertible flat chart face is the inverse of the two-by-two Gram matrix of the discrete covectors \((z,b)\). At a chart translation between two finite meshes it can be compared directly on overlapping faces. The exact smooth scalar formula need not hold for these finite elements. Missing chart coverage, folds, weak residuals, period errors, scalar errors, full pullback-metric errors and the actual material displacement have separate meanings. A finite mesh or successful radius inequality alone does not produce the target closed isometric family.

The genus-one differential fact and Abel map are treated in A. I. Bobenko, *Introduction to Compact Riemann Surfaces*, sections 4–6. For convergence results under specified discrete geometric hypotheses see A. I. Bobenko and M. Skopenkov, *Discrete Riemann surfaces: linear discretization and its convergence*. Neither reference supplies quantitative curvature, reach or error bounds for a particular mesh used here.

https://www2.physik.lmu.de/lehre/vorlesungen/wise_19_20/TD1_-String-Theory-I/bobenko_riemann_surfaces.pdf

https://arxiv.org/abs/1210.0561
