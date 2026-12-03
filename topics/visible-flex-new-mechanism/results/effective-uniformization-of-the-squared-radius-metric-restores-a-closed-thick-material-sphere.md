# Effective uniformization turns the squared-radius residual into a closed embedded position

Work on a smooth oriented sphere with a smooth positive material metric \(g\). Let \(w\) be smooth, \(r=\sqrt{2w}\), \(s^2=r^2-|dw|_g^2>0\), \(A=g-\nabla_g^2w\), and \(E=\det(g^{-1}A)-K_gs^2\). Define a second metric on the **same material** by
\[
 h=r^{-2}(g-dr\otimes dr).
\]
All curvature identities below use the outward convention \(d\nu=dX\circ B^\sharp\). They apply to the smooth unmarked carrier before inserting any transported \(C^2\) markers. Smoothness here is sufficient; no extension to arbitrary rough cone or PL metrics is being invoked.

### Exact identity

On the three-dimensional metric bundle \(TM\oplus\mathbb R\) take the connection \(D\) defined by \(B=A/s\) in the [squared-radius Darboux theorem](an-intrinsic-squared-radius-Darboux-equation-with-convex-thickness-bounds-and-a-registered-cap-correction.md). Set \(V=\nabla w+s\nu\) and \(U=V/r\). Then \(D_iV=e_i\) for every trial and
\[
 \lambda(Y)=D_YU=(Y-U\,dr(Y))/r,\qquad
 \langle\lambda Y,\lambda Z\rangle=h(Y,Z),\qquad
 dA_h=(s/r^3)dA_g.
\]
Here \(dr(Y)=\langle Y,U\rangle\). In particular \(\lambda:TM\to U^\perp\) is an isomorphism. Since \(D_iV=e_i\) and \(B\) is symmetric, \(\mathcal R^D_{ij}V=0\). Projection of \(D\) to \(U^\perp\) gives the Levi-Civita connection of \(h\) through \(\lambda\): the torsion is \(\mathcal R^D_{ij}U=0\). Orient \(TM\oplus\mathbb R\) with the original positive tangent basis followed by \(\nu\). For a positively oriented \(g\)-orthonormal pair \((e_1,e_2)\), the skew curvature \(\mathcal R^D_{12}\) is cross product with a vector along \(U\). Its component along \(\nu\) is \(\det(g^{-1}B)-K_g=E/s^2\); because \(U\cdot\nu=s/r\), that vector is \(ErU/s^3\).

In a local oriented orthonormal frame of \(U^\perp\), put \(JY=U\times Y\). The curvature of its projected connection minus that of \(D\) on this plane acts by \(-dA_h J\): indeed \(D_iZ=\nabla^\perp_iZ-\langle Z,\lambda_i\rangle U\) and the two off-diagonal terms give this sign. Equivalently,
\(-K_h dA_h J=(Er/s^3)dA_g J-dA_h J\).
Thus on the whole sphere
\[
 \boxed{K_h=1-(r/s)^4E},\qquad
 \int_M (r/s)^4E\,dA_h=\operatorname{area}(h)-4\pi .
\]
For constant \(w\), \(h=g/r^2\) and the formula gives \(K_h=r^2K_g\).

### An actual globally defined graph from a uniform residual

Fix uniform bounds \(r\le R\), \(s\ge s_0>0\), \(\|g^{-1}B\|_{\rm op}\le k_0\). Write \(\delta=\|(r/s)^4 E\|_\infty\). For sufficiently small \(\delta\), there is an orientation-preserving diffeomorphism \(\omega:(M,e^{2q}h)\to(\mathbb S^2,\sigma)\) and
\[
 \|q\|_\infty+\|dq\|_h\le C\delta .
\]
The constant is universal. To see this, put \(a^2=\operatorname{area}(h)/(4\pi)\); Gauss–Bonnet gives \(1/(1+\delta)\le a^2\le1/(1-\delta)\). The area-normalized metric therefore has curvature deviation at most \(2\delta/(1-\delta)\). Effective uniformization gives \(\Phi:\mathbb S^2\to M\) with \(\Phi^*h=a^2e^{2u}\sigma\), with the centered Möbius normalization and \(\|u\|_\infty\le C\delta\). The curvature formula gives \(-\Delta_\sigma u=a^2(K_h\circ\Phi)e^{2u}-1\), whose right-hand side is \(O(\delta)\) in \(L^\infty\). The round Poisson estimate in any fixed \(W^{2,p}\), \(p>2\), applied after subtracting the mean gives \(\|du\|_{\infty}\le C_p\delta\). Take \(\omega=\Phi^{-1}\), \(q=-\log a-u\circ\omega\). These estimates require no derivative of \(E\). The scale \(a\) and all three conformal translation modes have been accounted for. [Klainerman–Szeftel, *Effective results on uniformization and intrinsic GCM spheres*, Thm. 3.1 and Cor. 3.8](https://arxiv.org/pdf/1912.12195)

Now \(X=r\omega\) is an actual globally embedded radial graph through both regular poles. Its induced metric is
\[
 g_X=dr^2+r^2 e^{2q}h=g+(e^{2q}-1)(g-dr^2),\qquad
 \|g_X-g\|_{g,\rm op}\le e^{2\|q\|_\infty}-1 .
\]
Here \(dr^2=dr\otimes dr\). Also
\[
 \|\nabla^g(g_X-g)\|_g=O_{R,s_0,k_0}(\delta),\qquad
 \big|X\cdot\nu_X-s\big|+
 \|B_X^\sharp-g^{-1}B\|_g=O_{R,s_0,k_0}(\delta).
\]
Indeed \(r\ge s_0\), \(|dr|_g\le1\) and \(\nabla_g^2 w=g-sB\) bound \(\nabla_g^2r\) uniformly. Both metrics \(h\) and \(g\) are uniformly equivalent under the stated bounds: the extreme eigenvalues of \(g^{-1}h\) lie in \([s^2/r^4,1/r^2]\). Differentiate the metric formula to obtain the first estimate. The difference of the two Levi-Civita connections is a contraction of \(g_X^{-1}\) with the first derivative of \(g_X-g\). Positive support for the radial graph gives
\(s_X=X\cdot\nu_X=(2w-|dw|^2_{g_X})^{1/2}\); the radicand differs from \(s^2\) by \(O(\delta)\). Finally \(B_X=(g_X-\nabla_{g_X}^2w)/s_X\). This gives the second estimate. In particular continuous strict slack \(s>\rho+\eta,\ \|g^{-1}B\|<1/\rho-\eta,\ r<R_*\) gives actual \(D\le2\max r<2R_*\) and reach at least \(\rho\) once the errors are below those slacks. Every parallel out to \(\rho\) is radially regular, its projection a single cover, and its radial distance increases at fixed direction, as in the linked theorem.

### Protecting the actual waist and polar donors

Assume the retained smooth donor regions are finitely many connected pieces with a fixed open transition collar outside each portion that must stay rigid. On each whole enlarged piece a given map \(X_D\) realizes \(g\), has \(|X_D|=r\) and positive support. Allow one orthogonal pose about the common origin per connected piece. If a particular relative pose is required, it must be verified separately. Fix bounds for intrinsic path lengths inside each piece to one base point and for the first and second derivatives of the chosen smooth cutoffs there, measured in \(h\). These conditions hold for fixed compact regular donors with open collars. The constants in what follows can depend on these bounds.

Write \(\omega_D=X_D/r\); it is a local isometry from \(h\) into the unit sphere. At a base point choose a rotation \(Q\) matching \(\omega\) with \(Q\omega_D\) and the positively scaled oriented differentials. If an individual donor convention has the opposite orientation, use the corresponding component of \(O(3)\). The base differential difference in \(h\)-norm is \(|e^q-1|\). The extrinsic maps satisfy
\[
 \nabla_h^2\omega=(\nabla^{e^{2q}h}-\nabla^h)\mathbin{\lrcorner}d\omega
                          -e^{2q}h\,\omega,\qquad
 \nabla_h^2(Q\omega_D)=-h\,Q\omega_D .
\]
The conformal connection difference is linear in \(dq\), and \(|d\omega|_{h,\rm op}=e^q\). For \(v=\omega-Q\omega_D\) this yields \(|\nabla_h^2v|\le C\delta+C|v|\). Integrate \(v\) and its full first derivative in an \(h\)-parallel frame along a path of bounded length from the base point. Gronwall then gives a uniform \(O(\delta)\) estimate for \(v,dv\), and the displayed Hessian inequality gives the same for \(\nabla_h^2v\). This works on a closed annular donor as well as a disk; a pre-existing function and both of its differentials are compared, not integrated around a potentially nontrivial cycle.

Use a fixed cutoff equal to one throughout the required donor and zero outside its enlarged collar. Interpolate \(\omega\) with \(Q\omega_D\) with that cutoff and normalize the result to length one. The denominator stays bounded away from zero; the new map \(\widetilde\omega\) stays \(O(\delta)\)-close in two derivatives and is identical to \(Q\omega_D\) on the protected portion. Take disjoint transition regions. For sufficiently small \(\delta\), this is still a local diffeomorphism, hence a single covering of the sphere. In comparing two derivatives in \(g\) and \(h\), \(\nabla^g h\) is bounded by \(R,s_0,k_0\) from the explicit expression for \(h\). The induced metric of \(r\widetilde\omega\) and its first derivative thus differ from \(g_X\) by \(O(\delta)\). Its radius is exactly \(r\). The same support, shape and normal-tube estimates apply, including across every cutoff. A single common global rotation may return one selected donor exactly to its prescribed pose.

Consequently a sequence on one **fixed** smooth rotational \(g\) with the same donors and transition collars, common strict slack in these pointwise bounds, and \(\|(r/s)^4 E\|_\infty\to0\) gives actual closed embedded positions with full metric error tending to zero, and with uniform control of their principal curvatures and normal fibers. A prescribed rigidly transported proper marker patch can then be used on the true plateau waist as in the earlier theorem, using its strict margins. If desired a fixed small correction confined to that patch changes the common target there by its own fixed induced tensor, because the preceding embeddings agree there exactly up to a single chosen rigid pose. These estimates do not assert compactness in \(C^2\) of a sequence of arbitrary Hessians. A separate common \(C^{2,\alpha}\) scalar bound gives an exact limit via the preceding Darboux theorem. No such sequence or numerical threshold for the unknown universal constant is supplied here. The bridge data and its sup residual must still be obtained on the chosen single material.
