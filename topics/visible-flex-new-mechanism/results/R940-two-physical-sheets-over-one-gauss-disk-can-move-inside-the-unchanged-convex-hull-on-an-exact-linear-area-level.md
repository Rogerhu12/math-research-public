# Two physical sheets over one Gauss disk admit area-preserving changes inside the original convex hull

Let \(X:S^2\to\mathbb R^3\) be a smooth embedded sphere with outward unit normal \(N\). Suppose its Gaussian curvature is negative at some point. Fix any finite collection of marked material points. There exist two disjoint patches of the actual surface and an infinite-dimensional real vector space of smooth changes supported there. Each sufficiently small change preserves the original convex hull, the positions and derivatives at the marks, the total area, the total mean curvature and the signed Gauss measure \(K\,dA\) at every material point. The changes are affine in the chosen functions. They apply also to centrally symmetric spheres with negative curvature.

### Two interior patches with the same Gauss coordinates

A negative-curvature neighborhood maps onto an open subset of the unit sphere. Choose a direction \(n_0\) in that subset which is a regular value of the whole Gauss map and where the convex hull has a unique support point. Sard's theorem gives the first property almost everywhere. For the second, the support function of the compact convex hull is Lipschitz. Differentiability in a direction makes the tangential projection of its entire support face unique; its normal coordinate there is already fixed. The finitely many normals of the protected marks can also be avoided.

The Gauss map has degree one since its Jacobian is \(K\) and the integral of \(K\) is \(4\pi\). At the regular value all inverse points are isolated, hence finite. The signed count is one and a negative inverse is present. There are therefore at least two positive inverses. A point of the embedded surface on the boundary of its convex hull must have its own tangent plane as a supporting plane. Its supporting normal is its outward surface normal: the entire bounded body lies inside the same convex hull and its interior approaches the tangent plane from the inward side. At a regular Gauss point this forces nonnegative principal curvatures and both are strictly positive there. Thus the unique exposed point consumes at most one of the positive inverses. Another positive inverse and a negative inverse both lie in the interior of the convex hull.

Restrict to a common small open round disk \(\Omega\) about \(n_0\). The inverse branches are smooth disjoint material disks, and their compact restrictions have positive distance from the boundary of the old convex hull. All protected marks can be avoided. Write the two positions as functions \(x_\pm(n)\), use their support heights \(b_\pm=x_\pm\cdot n\), and set \(R_\pm=\nabla^2 b_\pm+b_\pm I\) in the round tangent planes. Then \(x_\pm=b_\pm n+\nabla b_\pm\) and \(dx_\pm=R_\pm\). The subscripts are the respective signs of \(\det R_\pm\).

### A physical modification with one linear condition

For \(h\in C_c^\infty(\Omega)\), change both inverse branches by precisely the same vector
\[
 x_\pm\longmapsto x_\pm+h(n)n+\nabla h(n).
\]
All other material points stay fixed. Write \(Q=\nabla^2h+hI\). For small \(h\) the two Gauss parametrizations have unchanged orientation signs and radii matrices \(R_\pm+Q\). Their outward normals are exactly the old normals. The pullback \(N^*d\sigma=K\,dA\) is unchanged on the complete material sphere. The same statement holds separately for the positive and negative material parts. The original embedding is stable under sufficiently small \(C^1\) perturbations of its position; compact support in the two disks gives a globally smooth embedded surface. Uniform smallness in \(C^2\) of \(h\) suffices here for embedded position and unchanged determinant signs. The support of \(h\) may be restricted to a fixed compact subdisk.

All moved points stay in the old convex hull's interior if \(\|h\|_{C^1}\) is small enough. Every previously extreme world point remains fixed since it was outside both supports. The new image consequently has exactly the old convex hull. Its widths and diameter are identical. Specific witness values formed from the finite marked positions survive as well.

With \(M=\frac12\int\operatorname{tr}S\,dA\), \(S=dN\), the densities of \(A,M\) on a Gauss branch of sign \(\eta\) are \(\eta\det R\) and \(\eta\operatorname{tr}R/2\). On adding \(Q\), the two mean-curvature changes cancel pointwise in \(n\). The quadratic changes \(\det Q\) in area also cancel pointwise. On the two patches together the material area change is exactly
\[
 \Delta A=\int_\Omega(\operatorname{cof}R_+-\operatorname{cof}R_-):Q\,d\sigma
          =\int_\Omega h\,(\operatorname{tr}R_+-\operatorname{tr}R_-)\,d\sigma .
\]
Indeed \(R_\pm\) are Codazzi tensors for the round connection, so their two-dimensional cofactors are divergence free. Compact support eliminates boundary terms in pairing a cofactor with \(\nabla^2h\). The remaining cofactor trace is \(\operatorname{tr}R_\pm\). The displayed single homogeneous condition on \(h\) has an infinite-dimensional kernel and enforces unchanged area for every sufficiently small real multiple. The same \(h\) changes the true spatial derivative by \(Q\,dN\) on each sheet. For nonzero \(h\) the changed position differs at some material point, since the normal component of the change is \(h\).

For a smoothly varying original movie one can use such a common compact disk on any time interval where its two disjoint inverse branches persist. The area row may depend on time. On an interval where its rank on a chosen finite trial basis is constant, project the coefficient functions onto its kernel and multiply by a smooth time cutoff. This produces a smooth change supported inside that interval. The full closed movie still requires its own normal-tube and comparison-metric estimates. In particular, the equal-area construction alone does not prove a common metric. A strict tube margin on a given compact family is stable for sufficiently small \(C^2\) world changes. A quantitative check can instead apply the two signed local radius inequalities and a positive support criterion to each changed patch at the requested radius.

This construction uses distinct physical branches of a noninjective Gauss map. For the formulas for a single augmentation on the complete Gauss sphere and the finite signed endpoint tests, see [the global support deformation](R940-an-odd-gauss-support-can-move-a-closed-spherical-world-on-its-exact-area-and-total-mean-curvature-level-while-keeping-every-width.md).

### Restoring the area of an arbitrary small odd global support

Suppose the smooth function \(w=\operatorname{tr}(R_+-R_-)\) is nonzero somewhere on the common interior Gauss disk. Choose \(f\in C_c^\infty(\Omega)\) with \(L=\int f w\,d\sigma\ne0\); a positive bump near a point of strict sign suffices. First apply any sufficiently small smooth odd support \(k\) to the entire sphere. Let \(E(k)\) be its actual change of total area as given by the global formula linked above. The total mean curvature and all widths already agree with the original ones. On the two selected interior sheets the radii matrices have both acquired exactly \(Q_k\), so their difference, and in particular \(w\), is entirely unchanged. Their compactly restricted images remain interior to the convex hull of the globally changed body for sufficiently small \(k\). For example, the support functions of the convex hulls converge uniformly, while each old compact patch has positive distance from every supporting plane.

On these two sheets only apply the common second support
\[
 h=-\frac{E(k)}{L}f .
\]
It changes area by precisely \(-E(k)\), preserves the mean curvature, and preserves the entire convex hull of the intermediate shape. Thus the final total area and mean curvature are exactly the original ones, and all directional widths are exactly those of the original sphere. The angular supports of \(k\) and \(f\) may overlap. If the two local sheets avoid the finite marked positions, the complete marked positions after both changes equal those after \(k\) alone. Consequently the endpoint linear conditions in the linked reference are available without the additional odd-support area-sphere constraint. The argument applies even if the linear area variation of every global odd support happens to vanish. The required amplitude and admissible tube slack depend on the actual \(L\) and the physical inverse sheets; their size is not specified by the qualitative result.

### Twelve pairs on a single sixth-degree physical sphere family

At each of \(t=0,1/4,1/2,3/4,15/16,1\), two separate positive/negative inverse pairs were found on the six-step reciprocal sphere. The selected Gauss disks had spherical angular radii 0.027 or 0.05. The two local Gauss maps were actually inverted at the quadrature nodes. Maximum spherical-direction residual was \(3.47\,10^{-12}\). The new positions had at least \(0.04803\) sampled clearance from the facets of a polytope inscribed in the original convex hull. The minimum sampled absolute principal radius after the change was \(0.77270\), compared to the candidate's radius \(0.709976457\).

A common compact bump on each pair used four physical support directions and the one area row. The old and new embedded position formulas gave maximum displacements between \(0.0005752\) and \(0.0010733\) on the twelve paired patches. The maximum relative metric changes of the positive branch ranged from \(0.04383\) to \(0.17063\). On an independent quadrature of each full chosen disk the largest directly computed absolute area and total mean-curvature differences on the two sheets together were \(4.32\,10^{-15}\) and \(1.06\,10^{-19}\). These six separately measured sections do not by themselves constitute a changed continuous-time movie or certify the normal maps between the tested points. The angular centers, both true physical-ray initial guesses, measured radii and area rows are in run 48903938257, artifact 16584049866, ZIP SHA-256 `e5e467f22a5da3572574c88d2d1c928fd931ef532a1eb7cb6d087c436ad4e310`. [Actual inverse-branch calculation](../scripts/r940_locate_two_unexposed_physical_gauss_sheets_on_the_sixth_degree_sphere_and_move_them_on_the_same_linear_area_level.py).

### Certified inverse sheets on the terminal physical sphere

For the terminal section the normalized ray field is \(x\mapsto n(x)\). In a tangent chart about each physical input ray, the two equations
\[
     (T^{\mathsf T}-v n_0^{\mathsf T})A(x)=0,\qquad A(x)=u(x)x+\nabla_{S^2}u(x)
\]
prescribe the normal with gnomonic coordinate \(v\). The scale and regular parallel offset leave this normal fixed. For each \(v\) in the indicated closed square, interval evaluation sends a physical coordinate box into its strict interior under \(x\mapsto x-YF(x,v)\). The derivative row sums are less than one. The two resulting inverse branches have opposite signs of Gaussian curvature. Each lies strictly inside a tetrahedron with three actual surface vertices and the origin, which lies inside the original star-shaped solid. The coordinate boxes are disjoint. Thus both entire patches lie in the interior of the unchanged convex hull.

| Center normal, rounded for identification | Gnomonic half-width | Largest contraction factor | Lower bound on the absolute principal radii | Lower bound on \(X\cdot N\) | Lower bound on \(\left|\int f\,\mathrm{tr}(R_+-R_-)\,d\sigma\right|\) |
|---|---:|---:|---:|---:|---:|
| \((.804418,.145098,.576072)\) | \(2^{-15}\) | .392900 | .87544213 | 1.10658480 | \(4.03987\,10^{-10}\) |
| \((.910456,.170178,.376973)\) | \(2^{-19}\) | .018896 | .81989128 | 1.20249923 | \(1.82237\,10^{-12}\) |

Here \(f(v)=(1-|v|^2/\delta^2)_+^6\), where \(\delta\) is the listed half-width. The trace difference has one strict sign on each whole disk. Restricting the integral to \(|v|\leq\delta/2\) supplies the stated lower bounds. All four patches have strictly positive tetrahedral barycentric coordinates. The smallest lower bounds across the two sheets are .01058458 and .00008780 for the first and second pair, respectively. The strict inequalities persist on a time neighborhood of the terminal section by the parameter-dependent implicit function theorem. Its temporal width and the size of a permitted finite support change require further bounds. The directed boxes, both material roots and actual hull witnesses are in run 48905473703, artifact 16586346572, ZIP SHA-256 `e322b5b974b68137f3e82e1d25e1f45f2b6babe5b429ba4a9c44244d3b91935e`.

### Finite two-sided area capacity

At the terminal section the two pairs admit larger, continuous inverse maps. In a stereographic chart \(b\) on each physical ray sheet the reciprocal radius is \(u=P(b)/(1+|b|^2)^6\), where \(P\) is a polynomial of degree at most twelve. Multiplying \(ux+\nabla u\) by the positive denominator \((1+|b|^2)^7\) gives a polynomial normal field. On the square of prescribed gnomonic normal coordinates, bilinearly interpolate the physical inverse guesses at shared corners. Interval contraction about this continuous interpolant supplies a unique zero for every normal. At neighboring cell edges the two admissible balls have the same interpolated center. Their intersection contains the zero from the smaller ball, which is unique in the larger one. Thus the actual inverse is continuous across the whole square and smooth by its nonsingular derivative.

For a gnomonic half-width \(\delta\), \(f=(1-|v|^2/\delta^2)_+^6\) has
\[
 \|\nabla^2_{S^2}f+f I\|\leq 12(1+\delta^2)^2/\delta^2+24(1+\delta^2)+1,
 \qquad |fn+\nabla f|\leq 1+12(1+\delta^2)/\delta .
\]
Indeed the two Euclidean Hessian eigenvalues lie between \(-12/\delta^2\) and \(12/\delta^2\). Along a unit-speed spherical geodesic, gnomonic coordinates satisfy \(|v'|\leq1+\delta^2\) and \(|v''|\leq2\delta(1+\delta^2)\) on the support. Inside each tetrahedron the distance to the boundary is the minimum of its four barycentric coordinates divided by their respective constant gradient norms. These bounds price the signed support amplitude at which every perturbed patch still lies in the old convex hull, retains both signed focal margins, and has \(X\cdot N>0.709976457\).

On the first pair the square with \(\delta=2^{-9}\) certifies area changes of either sign through magnitude \(6.8776\,10^{-14}\). On the second pair the \(32\times32\) subdivision of the \(\delta=2^{-7}\) square gives both signed radii in absolute value above .80212953, \(X\cdot N>1.19375712\), and an inscribed-hull clearance above \(9.4128\,10^{-6}\). The signed weight is throughout between \(-4.21348\) and \(-3.12626\). Adding either sign of the common support with amplitude up to \(3.0618\,10^{-9}\) realizes an interval of area differences containing \([-8.165\,10^{-14},8.165\,10^{-14}]\), with the total mean curvature and the complete original convex hull preserved. These are certified lower bounds on actual capacity. The tetrahedral clearance and the global derivative estimates can limit them substantially. Run 48908680917, artifact 16587525922, ZIP SHA-256 `b93288a1ebef42fd89fb8a20f9d31fc6d97c46009a70eb2caede67826cf2f4c2`.

### Prescribing the metric derivative at a selected material point of each sheet

Suppose \(w=\operatorname{tr}(R_+-R_-)\) has one strict sign on the compact normal disk above. Use its gnomonic coordinate \(v\) centered at \(n_0\), let \(s=|v|^2/\delta^2\) and \(\chi=(1-s)_+^6\). Given any real symmetric matrix \(Q\), set
\[
 h(v)=\tfrac12 v^\top Qv\,\chi-b\,\delta^2 s^2\chi,\qquad
 b=\frac{\int_\Omega \tfrac12 v^\top Qv\,\chi w\,d\sigma}
         {\int_\Omega\delta^2s^2\chi w\,d\sigma}.
\]
The denominator is nonzero. The two-sheet area formula gives exactly zero change; the two sheets' contributions to total mean curvature still cancel. At the central normal \(h=\nabla h=0\) and \(\nabla^2h=Q\), because the center chart is isometric to first order and the correcting term starts in degree four. Both central material points keep the same positions and outward normals. Their actual differentials in the normal tangent frame change from \(J_\pm\) to \(J_\pm+QJ_{N,\pm}\). The two complete first forms, including the cross term, therefore become
\[
      (J_\pm+QJ_{N,\pm})^\top(J_\pm+QJ_{N,\pm}).
\]
On the positive sheet \(R_+\) is definite. In Gauss coordinates the linear change is \(R_+Q+QR_+\); in an eigenbasis its three component multipliers are \(2r_1,r_1+r_2,2r_2\), all nonzero. Hence every sufficiently small prescribed positive-sheet first form at the center is attained exactly by the inverse function theorem. This simultaneously fixes the change on the other sheet. Scaling toward zero preserves the previously established strict patch margins. Matching a common tensor across all material points and times requires more than this local control.

### Independent physical jets at the two actual feet

Write the separate support perturbations as \(h_+=s+d\) and \(h_-=s-d\) on the same normal disk. Put \(Q_h=\nabla^2h+hI\), \(w=\operatorname{tr}(R_+-R_-)\), and \(v=\operatorname{tr}(R_++R_-)\). The complete integral changes, with the stated outward convention, are
\[
 \Delta M=2\int d\,d\sigma,\qquad
 \Delta A=\int(sw+dv)\,d\sigma+2\int\operatorname{cof}(Q_s):Q_d\,d\sigma.
\]
The cross term follows by expanding the two determinants. These equalities hold at finite amplitude as long as the two branches retain their orientations.

Take three mutually disjoint open subdisks in the certified region. The first contains the central normal. The other two provide corrections. In the first, select compact cutoffs of quadratic functions for \(s,d\) so that their zero and first jets vanish and \(Q_{s+d}(n_0)\), \(Q_{s-d}(n_0)\) are any two prescribed small symmetric matrices. Add a multiple of a fixed nonnegative bump in the second subdisk to \(d\) to make its integral zero. In the third subdisk take a nonnegative bump \(\psi\) with \(\int\psi w\,d\sigma\ne0\), as guaranteed by either certified weight interval. The entire corrected \(d\) vanishes there. Adding
\[
              -\frac{\Delta A(s,d)}{\int\psi w\,d\sigma}\,\psi
\]
to \(s\) restores the area exactly and leaves the other terms fixed. All corrections tend to zero in every required norm with the two prescribed matrices. Consequently the hull, signed material Gauss measure and total mean curvature remain fixed, while the two centers have independent prescribed changes of their Gauss-coordinate signed-radius matrices. Their positions and normals remain fixed.

On either sheet the linearization of \(R\mapsto R^2\) is invertible precisely when its two eigenvalues and their sum are nonzero. This always holds on the positive branch. On a negative branch it holds away from zero mean curvature. Under these hypotheses the two entire first forms at the central material points are independently prescribable near their original values. A common support on both sheets is the special case \(d=0\). Exact integral control at finitely many points can likewise use fixed correction disks away from these points; it does not supply the tensor field between them.

### An actual changed spherical movie with the complete normal tube

Take the second normal near \((.910456,.170178,.376973)\). The two physical inverse sheets exist on the complete gnomonic square \(|v_i|\leq1/64\) throughout \(1023/1024=t_0\leq t\leq1\). With \(\delta=1/64\), \(f_j=(1-|v|^2/\delta^2)_+^j\), and \(w_t=\operatorname{tr}(R_+-R_-)\), put
\[
 b(t)=\frac{\int f_6w_t\,d\sigma}{\int f_7w_t\,d\sigma},\qquad
 h_t=2^{-25}\eta\!\left(\frac{t-t_0}{1-t_0}\right)(f_6-b(t)f_7),
 \quad \eta(s)=10s^3-15s^4+6s^5.
\]
Below \(t_0\) use \(h=0\). Add \(h_t n+\nabla h_t\) on the two preimages and keep the rest of the sphere fixed relative to its original motion. Opposite signs of the Gauss Jacobians cancel the quadratic area and total mean-curvature changes. The exact integral ratio removes the remaining linear area change. The cutoff gives a \(C^2\) physical join in space and in time.

A \(32\times32\) interval subdivision over the full time strip gives contraction below .111006, absolute principal radii above .74944723 and support \(X\cdot N>1.16126711\) on both original sheets. The original convex hull also contains a ball of radius .05291628 around every physical point in both enclosures. For this last bound the normal sphere is partitioned into cube-face cones. On each cone one actual anchor bounds support at the four corner directions; convex combinations and convexity of the norm extend the ball inclusion to every intervening direction. Thus the unchanged exposed points still generate the full hull after the correction.

Over the strip \(1.03650<b(t)<4.47286\). The displacement is below .000142525, and the complete support Hessian bound leaves both signed radii and radial support above .709976457. At the remaining points the [six-step full-radius calculation](R940-a-smooth-positive-comparison-tensor-approximates-the-optimal-log-strain-on-every-material-fiber-with-a-relative-bound.md#full-requested-tube-for-the-six-step-physical-sphere) uses the identical jets. Every parallel with \(|s|<D_0/10\) has positive radial projection of degree one, and on each ray the radius increases strictly with \(s\). This gives **all-time embeddedness and reach at least \(D_0/10\)** for the changed movie. Its initial diameter is below 7.09976457, the two signed displacements at its terminal time exceed **2.13436291** and **2.61250718**, and its unmarked endpoint separation exceeds **.21624** by the unchanged hull diameters.

The change in the terminal material first form is nonzero. At the central normal the position moves by \(2^{-25}(1-b(1))n_0\), of magnitude greater than \(1.0878\,10^{-9}\). The two signed radius matrices acquire \(qI\), where
\[
 q=2^{-25}\left[1-b(1)+\frac{14b(1)-12}{\delta^2}\right]\geq2^{-24}/\delta^2 .
\]
The positive sheet's trace bound and \(|q/r_i|<1/2\) give a relative first-form change exceeding **0.00010245898** from its parent at the terminal foot. Independent numerical evaluation of the same two first forms gave relative eigenvalues .99881179 and .99947072. A uniform decrease against the fixed common tensor remains to be established. The physical changes and directed spacetime enclosures are in run 48909710239, artifact 16588643329, ZIP SHA-256 `7350c51662f91ece55e6659c36280a76e2c284bab1006d87e80130b5e8579539`.

### A fixed comparison tensor on the two corrected physical sheets

At six clocks of the six-step sphere, invert the actual material map at both normal preimages and evaluate the two full pullback metrics against the same smooth comparison tensor used for the original family. A compactly supported quadratic support prescribes a common central Hessian. An additional scalar bump removes its area variation. An independent radial and angular quadrature checks the corrected positions and both principal logarithmic strains across each patch.

Of sixteen priced patch changes, two lowered the largest sampled absolute log strain on their own two patches while retaining positive sampled curvature and hull margins. At time zero the local maximum went from .257599723322 to .257599715719. At time .25 the change was .230015443574 to .230013964590, with sampled absolute principal radii above 2.31412 and hull clearance above .12218. The unaltered spatial price elsewhere at that time was .24775308. At the terminal time the highest priced patch instead rose from .259289474871 to .259341450883. The samples therefore establish neither a uniform spatial decrease nor a smaller all-time comparison error. The exact integral correction uses the continuous integral ratio; the independent numerical area-row discrepancy for the second accepted patch was below 2.66e-10. Run 48910203834, artifact 16588237364, ZIP SHA-256 `0c42bfb3d2737bd7fef8ff909fd7d3200760da7622b88803daebb82b9a7bf5d4` contains the positions, target prices, changed Hessians and rejected trials.

### A hidden parabolic fold can change the positive Gauss mass independently

Let an outward-oriented smooth embedded sphere have an ordinary Gauss fold at a point \(p\): the shape operator \(S=dN\) has rank one and \(dK(v)\ne0\) for a unit vector \(v\in\ker S(p)\). A true neighborhood of this point lies inside the convex hull. Indeed, along the intrinsic geodesic through \(p\) with initial velocity \(v\), the height above the tangent plane has zero first and second derivatives at zero. Its third derivative is \(-(\nabla_v\mathrm{II})(v,v)\), which is nonzero since \(dK(v)\) is this curvature derivative times the other nonzero principal curvature (with the consistent second-form sign). The tangent plane cannot support the surface. At a regular point of an embedded surface any supporting plane would be its tangent plane. Compactness then gives a smaller closed patch with strictly positive hull clearance.

Use a compact normal displacement \(X_\lambda=X+\lambda fN\) inside this patch. For \(G_+(X)=\int_{\{K>0\}}K\,dA\), the first variation at zero is
\[
 G_+'(0)=-\int_{\partial\{K>0\}}\!
          \langle \operatorname{cof}S\,\nabla f,\nu\rangle\,ds,
\]
where \(\nu\) points outward from the positive region and the integral is confined to the support. In fact the variation of \(K\,dA\) is \(-\operatorname{div}(\operatorname{cof}S\,\nabla f)dA\) by the normal variation and Codazzi. Motion of the regular zero curve contributes zero at its boundary. For \(f=\chi K\) with a nonnegative bump on a sufficiently short arc containing \(p\), the right side becomes
\[
 \int_{\{K=0\}}
 \chi\,\frac{\langle\operatorname{cof}S\,\nabla K,\nabla K\rangle}{|\nabla K|}\,ds.
\]
Here the cofactor has the other principal curvature on the null line and zero on its orthogonal line. The integrand thus has a strict fixed sign on a smaller arc. For sufficiently small \(\lambda\) the zero set stays regular in the moving patch, and \(G_+(X_\lambda)\) is continuously differentiable with nonzero derivative. This gives finite local control of the actual positive curvature integral.

Both area and total mean curvature can be restored **without altering the resulting value of \(G_+\)**. On the two-sheet side of the fold choose one small disk of regular Gauss values, disjoint in material from the deformation. Its two local inverses have opposite signs and lie inside the hull. Their signed-radius trace difference \(w=\operatorname{tr}(R_+-R_-)\) is nonzero sufficiently near the fold: the two principal curvatures tending to zero have opposite signs, while the other two stay close to the same nonzero curvature. This also allows the two previously certified donor patches whenever they are disjoint from the new change. Choose two disjoint normal subdisks with compact nonnegative bumps \(\psi_1,\psi_2\), positive on open sets, such that \(\int\psi_2 w\ne0\). Denote the actual finite area and mean-curvature changes of the fold alone by \(a,m\). Apply supports \(s+d,s-d\) as above, with
\[
 d=-\frac{m}{2\int\psi_1}\psi_1,\qquad
 s=-\frac{a+\int d\,\operatorname{tr}(R_++R_-)}{\int\psi_2 w}\psi_2.
\]
There is no mixed determinant term because the two bumps have disjoint closed supports. These coefficients restore the exact two integrals at finite amplitude. Each regular donor retains its material normal and hence its entire signed Gauss measure. All changes lie strictly inside the old hull and may avoid any fixed finite marks away from the chosen arc. No exposed point is removed or added. This releases \(G_+\) as a third independent physical scalar at fixed hull and fixed first two integrals. Extending the adjustment across a whole movie requires uniform patch, tube, and attainable-range estimates on the selected actual world.

### A finite metric error test on any closed curve with a prescribed physical normal

Take a material closed curve in a positive Gauss patch. Assume the outward normal map \(N\) on this patch is prescribed and \(dN\) is nonsingular. In the normal sphere's tangent frame write the target first form as \(B=(dN)^{-T}g(dN)^{-1}\). The derivative of an actual candidate position in these coordinates is \(R'\,dn\), with self-adjoint signed-radius matrix \(R'\). Its first form is \((R')^2\). The sign of the definite \(R'\) is constant on the curve. Therefore positional closure on the curve requires
\[
                  \oint |R'|\,dn=0
\]
as an ordinary three-dimensional vector. Here the tangent planes of the unit sphere are included in the same ambient space throughout the integral.

Suppose \(\ell B\preceq(R')^2\preceq uB\), where \(0<\ell\le1\le u\). Put \(T=B^{1/2}\), \(\delta=\max(1-\sqrt\ell,\sqrt u-1)\). Operator monotonicity of the positive square root gives \(-\delta T\preceq |R'|-T\preceq\delta T\). For every constant world unit vector \(e\), with tangential projection \(e_T=e-(e\cdot n)n\), the mixed bilinear estimate gives the finite necessary condition
\[
 \left|e\cdot\oint T\,dn\right|
 \le \delta\int
     \sqrt{(e_T^T T e_T)(\dot n^T T\dot n)}\,ds .
\]
The derivative is with respect to any common parameter \(s\). This argument differentiates no metric error. Each measured curve excludes all support changes with the same material normal field whenever it violates this inequality. If the fixed metric is unknown and the given initial surface is retained, take \(g=G_0,\ u=(1+\varepsilon)/(1-\varepsilon),\ell=1/u\). A ratio \(b\) of left side to integral then requires
\[
 \varepsilon\ge\frac{(1+b)^2-1}{(1+b)^2+1}.
\]
For a specified fixed target one instead takes \(\ell=1-\varepsilon,u=1+\varepsilon\). Sufficiently accurate numerical loop integrals can direct a correction of the actual normal field. An exclusion needs directed enclosures of both integrals and of the curvature sign along the complete curve.

### Independent physical changes at refined material maxima and parabolic folds

Searching between vertices found maximum absolute log strains .26152485158, .24961847602, .25110662039 and .26152409513 at times 0, 1/2, 15/16 and 1, respectively. The former .25864015 was a mesh value. In the second-largest terminal basin, at material direction (.3187417,−.8319550,−.4541525), two independently varied support Hessians reduced the separate 8-by-32 disk audit from .259301149406 to .259158208782. The perimeter was included and its original peak was .257920307150. Sampled absolute signed radii exceeded 1.195886 and hull clearance .207568. The maximum position change was .000031726. Recomputing the compensator on the audit grid changed one coefficient by .001939. The small integral residuals are numerical; the largest terminal basin remained elsewhere. Other tested disks lacked an accepted decrease or failed the inverse-sheet or hull checks. Run 48911270112, artifact 16589560880, ZIP SHA-256 `a7863d2a6dd6c8afd3250d43a590b25963b1322dd5348d7c63fbf9b3e09d4569`.

The positive Gauss masses of the original physical sphere at times 0, 1/4, 1/2, 3/4, 15/16 and 1 were 15.08166074, 14.07902240, 13.99047280, 14.25434399, 14.37748891 and 14.41265034 on the finest of three quadratures (orders 96, 175 and 296). The area was 95.23569979, total mean curvature 36.90218668, and signed Gauss mass agreed with four times pi within 5e−13. Analytically the parent preserves area and total mean curvature. The six positive masses and their spread 1.09119 are numerical.

On a small radial disk surrounding a genuine numerically located fold of each section, alter the reciprocal radius in its null-principal direction and use two separate Gauss-sheet compensators. The resulting positive-mass changes were −.00003440, +.00008428, +.00023199, +.00010453, +.00006755 and +.00002947, each toward the midpoint 14.53606677 of the original sampled range. At time 1/2 two quadratures gave +.00023199 and +.00023249. On these modified patches the sampled support exceeded 1.61528, absolute principal radii 1.24201, and hull clearance .04720 at that time. Over the six sections the independent area and mean discrepancies were below 5.5e−18. A single continuous physical correction closing the full mass spread remains to be found. Run 48912058015, artifact 16589286606, ZIP SHA-256 `b46f29ba089e58500cfb0f20d540bf2f1bbc5e039f3a4f191c266f99a5d737a0`.

### A simultaneous physical reduction of the closed-loop and initial-tensor errors

Using the unchanged initial metric in the closed-loop test gave directional ratios .06788521, .09612368, .09360307 and .13242234 on the parent at times 1/4, 1/2, 3/4 and 1. The last number would correspond to an error floor near .12372 for a common metric, with the initial surface and the terminal material normal held fixed. A strict inequality requires continuous integration on the chosen curve.

Two accepted updates changed the actual degree-two through degree-four physical reciprocal-radius coefficients with time profiles t and 4t(1−t). They change the physical normals and keep the initial surface fixed. The scale and parallel offset continue to be determined by the two exact Steiner integral equations. On the independent 147-angle loop grid and the 2,562-site material grid the largest four-time ratio decreased from .132422338819 to .132090010516. The largest four-time absolute log strain against the same initial metric decreased from .518903359052 to .518584364743. Sampled terminal position changes were at most .00299464, maximum absolute principal curvature 1.395874, and minimum radial support .992452. The new coefficients require their own full-time tube and marked-displacement bounds. Run 48912831469, artifact 16589516055, ZIP SHA-256 `2b9a07011ccd83402a7c1836f96d085a04b24a67e5e14df0f5920652d209bc3b`.

### A common normal speed moves all ordinary curvature folds in the same direction

Write \(S=dN\) for the outward shape operator of a smooth closed embedded surface. Assume zero is a regular value of \(K\). On \(K=0\) take a unit null-principal direction \(v\), locally up to sign. For a smooth nonnegative cutoff \(\chi\) prescribe the world normal speed \(f=\chi K\operatorname{tr}S\). The preceding variation of \(P=\int K_+dA\) gives the exact first derivative
\[
 P'=\int_{K=0}\chi(\operatorname{tr}S)^2
             \frac{(\nabla_v K)^2}{|\nabla K|}\,ds .
\]
Indeed, in an orthonormal principal frame at the parabolic curve, \(\operatorname{cof}S=(\operatorname{tr}S)v\otimes v\). Also \(\nabla f=\chi (\operatorname{tr}S)\nabla K\) there. No consistent choice of the sign of \(v\) is required. Every arc contributes nonnegatively. The derivative is positive if \(\chi>0\) at one ordinary fold. A cutoff supported in the interior of the convex hull can be chosen near such an arc by the cubic test above.

There is an explicit physical input for the reciprocal radial sphere \(X=s n/u+dN\), with \(u>0\), positive scale \(s\) and a regular oriented parallel. At fixed radial label the outward normal component contributed by \(\delta u\) is \(-s\,\delta u/(u\sqrt{u^2+|\nabla u|^2})\), because \(N\cdot\delta N=0\). Hence prescribe
\[
 \delta u=-u\sqrt{u^2+|\nabla u|^2}\,\chi K\operatorname{tr}S/s .
\]
Choosing the scale and parallel from the two Steiner integral equations retains this first derivative of \(P\). In fact the oriented Gauss map of the regular parallel is that of the raw radial sphere, independently of its scale and offset. The extra tangential velocity does not contribute to an integral on a closed surface. Finite harmonic approximations require their own checks of the sign and the achieved mass change.

For a smooth family on a compact time interval with regular parabolic curves, a genuine ordinary fold at each time and nonsingular Steiner roots, this construction gives a uniform local inverse for the mass. One may use \(\chi=1\); alternatively, finitely many time-local fold neighborhoods and a nonnegative partition in time suffice. The integral on the right is continuous by the regular-level implicit function theorem and has a positive minimum. The exact mass of the finite perturbation with coefficient \(\lambda\) is smooth near this compact family: in a neighborhood of each parabolic curve use \(K\) as a transverse coordinate so its positive domain has fixed integration limits locally. Away from those neighborhoods the sign is constant. A sufficiently small common interval about \(\lambda=0\) therefore has a uniform positive lower derivative. Any smooth desired change of mass smaller than the resulting two-sided range has a unique small smooth coefficient at each time. Strict open tube, sign and marked-displacement margins persist after a sufficiently small change in two spatial derivatives. For example, with the same strict star-center and two focal margins one can reuse the radial projection criterion on the perturbed positions. These local statements give neither a range of one unit of mass nor a common metric for the six-step sphere. A finite harmonic implementation is in script `r940_move_the_entire_sphere_by_a_spectrally_resolved_normal_speed_at_every_parabolic_fold.py`.

### Two further physical steps moving both the intrinsic mass and the registered tensor

From the saved two-step normal field, vary degree-two through degree-five reciprocal profiles with three time weights. Keep the initial position and material map fixed and recompute the global Steiner scale and parallel. Two accepted physical updates reduced the maximum difference of positive Gauss mass from its initial value from 1.1081969237 to 1.0132602901 on a separate order-175 quadrature and 33 time sections. On the same interstitial clocks and a rotated 2,562-site material net, the largest absolute logarithmic strain against the same frozen initial tensor decreased from .5191658025 to .5161214254. The sampled normal-radius ratio increased from .99140440 to .99405163, and the least radial support changed from .99441833 to .99383316. On the working closed normal curves the largest ratio decreased from .1320900105 to .1290613558. The two weighted terminal displacement witnesses were 2.1328308934 and 2.6143045254. These are numerical prices of the new physical movie, with its own full tube and metric still to be certified. Run 48914156962, artifact 16590861178, ZIP SHA-256 `36255a6c96637e5d4be3122cf582ce26b12042a8912f5edd887c3e9e7d603876`.

### Whole-section positive masses and a higher-degree correction of the actual folds

The initial material and physical sphere is identical in the six-step sphere, its two global normal updates, and its two further joint updates. On 320 by 640 whole-sphere cells its positive Gauss mass lies in [15.05676709,15.10626896]. At half time the respective intervals are [13.97691500,14.00405211], [13.97883710,14.00603573] and [14.06635378,14.09495381]. At the endpoint they are [14.37737930,14.44789176], [14.38025457,14.45081778] and [14.42054945,14.49200854]. The signed density and its positive part use the actual unscaled normal field; positive scale and regular parallel preserve that Gauss map. The same cells bound the physical area factors and radial support strictly above zero in every section.

The integral of the shape derivative along the actual coefficient segments bounds the change more tightly. The first two physical changes increase the positive mass by [0.00121262,0.00268421] at half time and [0.00181121,0.00401685] at the endpoint. The next joint changes increase it by [0.06744871,0.10986987] and [0.02520164,0.05721216]. For each of these three fixed movies the discrepancy between the physical initial and half time excludes exact isometry under arbitrary smooth registration. A single finite one-ppm strain bound does not follow from this curvature integral alone. Run 48915772996, artifact 16591146746, ZIP SHA-256 `b9d2992fe28adaaa08bd9a6643221060db706f907c3679b394388751581f8b0c`.

For the two-step normal world by itself, new directed position tests give the two terminal signed witnesses above 2.13421624 and 2.61282249 and half the diameter difference above .21568750. The recomputed initial-diameter upper endpoint plus the stated reach margin sets the test radius to .70997655669546. On 57 final time leaves, 161558 addresses remain for contact subdivision. The unchanged material map retains its previous positive Jacobian. Run 48914910148, artifact 16590769419, ZIP SHA-256 `44e4c9a52434472816acf034c31847598d8b3524373fea564160e4bc4c7ae23a`.

A different C² movie starts from the joint coefficients and adds true reciprocal-radius fields of degrees two through ten driven by the preceding fold variation. The onset at each of nine time knots has a quintic interpolation flat through two derivatives. Each physical section again has its two Steiner normalizations. On the eight changed sections, the working positive-mass discrepancy fell from .925066 to .019029 at one quarter and from 1.001371 to .007375 at one half. On 33 interstitial clocks and the independent 2,562-point grid the maximum discrepancy from the initial positive mass decreased from 1.013246 to .646024. The largest absolute log strain against the frozen initial metric increased from .518371 to .522600, and the largest sampled radius times absolute principal curvature increased from .991963 to .996574. The terminal weighted witnesses were 2.13308423 and 2.61427150. The strict degree-six mass and endpoint bounds above belong to their own fields; this higher-degree movie needs new continuum enclosures. Run 48915781164, artifact 16591361147, ZIP SHA-256 `dc0f7d972bb058ced5cca76dd2b58afe3253315e40038f78c82fc2120862b9ff`.

### Both physical endpoints and the reference diameter can move

Add to the nine-knot degree-ten reciprocal field the three spherical functions with time weights \((1-t)^3,t^3,4t(1-t)\). The first and second functions change the initial and final spheres independently. At each section use the same two Steiner equations for the prescribed area and total mean curvature. Recompute both terminal weighted material displacements, the full initial metric, and the initial diameter from the changed coefficients. The diameter search retained the previous directional pairs and added five newly optimized pairs before accepting a step.

One quarter of the first joint step was accepted. On the independent 33-section test, the maximum positive-Gauss-mass discrepancy from the actual initial value decreased from .64676405 to .56380719. The maximum absolute log eigenvalue against the actual initial metric decreased from .52276785 to .52220836. The maximum of \(D_0|\kappa_i|/10\) decreased from .99890124 to .99232363. The smallest sampled radial support above \(D_0/10\) was .28036500. The numerical diameter search including its .0007 padding gave 7.10383331, and the two signed terminal witnesses were 2.13350039 and 2.61450177. That padding is an optimization guard. A whole-domain diameter enclosure, the full normal tube and the common metric still need their own checks on these coefficients. Run 48917246426, artifact 16592290430, ZIP SHA-256 `91cb93c61fb7033b5509d1379b608f4451ea93b877c33e8af5b039ee07381e97`.

### The complete normal tube of the two-step normal-field sphere

The original cover of the two-step physical normal change retained 161,558 contact addresses. Refining only those addresses left 519 at the full radius. The next run checked that the input ranges contained exactly 519 addresses and treated only that single remaining parent group, with ten new endpoint moment evaluations. No contact addresses remained. Both refinements use the same physical coefficient polynomial as the first cover. The downward-rounded binary radius in the last tests still exceeds the independently rounded upper bound on \(D_0/10\).

This physical movie is therefore embedded and has reach at least \(D_0/10\) at all times. Its two signed terminal witnesses exceed 2.13421624 and 2.61282249, and its unmarked image distance exceeds .21568750. Its area and total mean curvature retain their prescribed values. The strictly different positive Gauss masses at the initial and half-time sections of this same sphere still exclude an exact common metric. The joint mass changes and the tenth-degree physical changes have their own tube tests. First refinement 48916493195, artifact 16591113359, ZIP SHA-256 `33930f662469e6dcd66331acc0a575367974376b27d52c5eee9cf4ca0fc5f4d2`. Last refinement 48920736513, artifact 16592709128, ZIP SHA-256 `c80451c866d1b932b3c2a747bb35730397b199e922ac2df35df3b15226b64802`.

### A sphere registration with an independently changeable area density

Let \(A\) be a fixed unit axis, \(z=A\cdot p\), \(v=p-zA\), and take real smooth \(f,b\) of \(z\). Write \(Z=z+(1-z^2)f(z)\). The formula
\[
 p\longmapsto Z A+
 \sqrt{1-2zf(z)-(1-z^2)f(z)^2}\,\mathcal R_{A,b(z)}v
\]
has solid-angle Jacobian \(Z'(z)=1-2zf(z)+(1-z^2)f'(z)\). In cylindrical coordinates the two variables become \(Z\) and the old longitude plus \(b(z)\), and the round area form is longitude differential times \(dz\). If \(Z'>0\), \(Z\) maps \([-1,1]\) onto itself. In the open interval the expression under the square root is \((1-Z^2)/(1-z^2)>0\). Its two pole values are \(Z'(\pm1)>0\), so the displayed Cartesian map is smooth and is a diffeomorphism on the whole sphere. Its inverse first solves the one-dimensional increasing equation for \(z\) and then reverses the axial rotation.

For \(f=(c_0t+4c_1t(1-t))P_l(z)\), each layer has area derivative at least \(1-(2+l(l+1)/2)(|c_0|+|c_1|)\) at every material point and time. This follows from the bounds \(|P_l|\le1\), \(|P_l'|\le l(l+1)/2\). Products of the individual positive lower bounds apply to arbitrary sequential axes. An axial twist and its associated area derivative can therefore be varied separately in the same full material and physical optimization while preserving the initial registration. A new positive density changes the material strain and the two signed terminal witnesses. A positive material registration preserves the spatial image of each stage; when a physical reciprocal-radius row also changes, its tube requires a new geometric check.

On the saved tenth-degree sphere, keep its new initial physical field and add two physical time profiles that vanish initially. Compose the existing material map with six such layers about different axes. The physical coefficients, both signed witnesses and all three metric components entered the same step. The new layer coefficients, as binary rationals, give a strictly positive solid-angle Jacobian above .76486414 for their whole composition over all times. They change both the material area density and the longitude.

One physical and material step was accepted. On a separately rotated 2,562-point sphere and 33 time sections the largest discrepancy from the actual initial positive Gauss mass decreased from .56380719 to .45293988. Using the optimization diameter allowance 7.1058, the two signed witnesses exceeded its 30 percent threshold by .00354718 and .48268521. On that same independent grid the maximum absolute log strain against the frozen initial metric increased from .51944245 to .52443153, and the largest sampled product \((7.1058/10)|\kappa|\) increased from .99267449 to 1.01729919. The new composition is a genuine positive material map, but this section exceeds its focal work allowance and has no continuous tube certificate. The sharp contact addresses must be reevaluated on this changed physical field. Run 48920899328, artifact 16592624822, ZIP SHA-256 `53ed8f0a2d1c1c49ee8f895926876bbd60af4442d17f4f3a0f462b666faa1ce6`.

### Directed initial and terminal diameters after both physical endpoints change

The new tenth-degree field is fixed by the dyadic mode axes and basis matrix archived with this computation. The lower-degree coefficients, knot rows and extra endpoint directions are summed with directed arithmetic. The six reciprocal-radius jet entries have degree at most ten in each of the two spherical angles. Exact trigonometric interpolation from their 32-by-32 directed grid bounds the field over each cell. The real and complex denominator bounds for the two Steiner integrals choose 1,408 and 1,984 angular quadrature nodes for the initial and final sections, respectively. The resulting signed area factor is everywhere above 1.87293080 initially and 1.92353062 finally; the two radial supports are above 1.14058980 and .97074367. Each endpoint is a single embedded radial surface.

The maximum and minimum of each directional supporting height of the parallel surface occur at actual normal feet. Positive radial support fixes the outward orientation; the directional width of the parallel equals that of the scaled raw surface plus twice the parallel offset. The real second derivatives of the raw radial position along every unit great circle have norm below 63.707110 and 107.420379 at the two endpoints. At a farthest pair the supporting heights are stationary. These second-derivative bounds enclose the loss between the true diameter and the largest sampled raw chord using the half-cell angular distance before the exact parallel correction. The signed witnesses evaluate the two different endpoint coefficients at the literal marked angular maps. The enclosures give
\[
 7.10311966416<D_0<7.10337418995,\qquad
 7.51634916183<D_1<7.51693301125.
\]
The same final material points yield signed witnesses greater than 2.13349217083 and 2.61449289145 against the true threshold \(0.3D_0<2.13101225699\). Half the diameter difference gives an unmarked Euclidean-orbit Hausdorff distance above .20648748594. This replaces the preceding padded numerical initial diameter for this world. Its all-time tube remains open. The later fold-and-latitude experiment has the same initial sphere because both added time profiles vanish there; its independently changed terminal positions require their own witness evaluation. Run 48921691399, artifact 16594097424, ZIP SHA-256 `872f8f857b471b16220202ebe82ac350ac878018e18275177219f5901a93a833`.

### Four further accepted physical and material corrections restore the focal window in an independent extrema search

The input is the returned degree-ten sphere with six changing latitude registrations described above. The continuation uses both independent temporal coefficients of its seven physical shape directions and the 24 latitude/longitude coefficients. At every iteration, the initial-value tensor is evaluated at exactly the same material point as the moving tensor. The stationary point search moves the material position in a spherical tangent coordinate chart and moves time in an interval containing the active sample. The accepted material and physical coefficients are saved together. The fixed initial surface and its directed diameter bound \(D_0<7.10337418995\) apply because the new controls vanish at \(t=0\).

Four accepted steps increased the retained contact count from 65 to 175. A second search on a rotated spherical grid and 49 times, with its own starting points and continuous optimization, returned the following values. The radius in the curvature and support columns is the larger budget \(R=.71058\).

| Actual field | Largest absolute log metric eigenvalue relative to its initial tensor | Largest \(R|\kappa_i|\) | Minimum radial support minus \(R\) | Largest positive-Gauss-mass difference from the initial section |
|---|---:|---:|---:|---:|
| Input | .526012371 | 1.026012235 | .276160118 | .452596657 |
| Four-step output | .525795959 | .993608793 | .274492640 | .379464388 |

The two signed terminal witnesses in this search exceed \(3R\) by .0032272679 and .4829017154. Each latitude update is an actual diffeomorphism. For level \(l\) and latitude coefficients \(c_{jp}\), its all-time derivative is at least \(1-(2+l(l+1)/2)\sum_j|c_{j0}|\), since the two time profiles have modulus at most one. For the literal output these bounds have minimum above .91300182 and product above .70958538; the fixed angular map is composed separately. The focal search locates off-grid points and provides no interval upper bound for the full curvature field. A certificate for the whole time interval, the two continued terminal witnesses, and the remaining common-metric error are separate questions.

Run 48921731513, artifact 16593878611, ZIP SHA-256 `5664b0448eb1284f63dbd4a5679168b6d9e525b459546afa09440243316c88ab`. The saved position is `actual-repaired-focal-and-material-spherical-contact-position.npz`; `retained-real-spherical-space-time-contacts.npz` records the transferred contact bank.

### Signed material motion and the unmarked gap on the four-step sphere

The terminal radial coefficients include all 117 entries obtained by applying the stored seven-column fold basis to the actual final physical parameters. The true material angles apply all six terminal latitude and longitude changes, followed by the frozen spherical map. Both newly added temporal profiles vanish identically at the initial endpoint. Its existing certified coefficients, Steiner moment intervals, marks and diameter therefore apply literally. The final section uses its own 2,048-node angular integral and the same directed marked-distance calculation on the new terminal coordinates.

\[
\begin{gathered}
 7.10311966416<D_0<7.10337418995,\qquad
 7.50184686609<D_1<7.50245871845,\\
 W_+>2.13495863405,\qquad W_->2.61463232849,\qquad
 0.3D_0<2.13101225699,\qquad \delta_E>.19923633807 .
\end{gathered}
\]
The terminal area factor exceeds 1.87596973 and its radial support exceeds .96230451. Its scale lies in [.82936073932,.82936282364] and its normal offset lies in [−.08328151279,−.08327315509]. This endpoint and the independent focal search above use the same arrays. The six new latitude layers have a strictly positive all-time area Jacobian, bounded below by .70958538321 by the product of six exact rational lower bounds. The full physical tube and the common-metric estimate still require verification through intermediate times.

Run 48923046465, artifact 16593398472, ZIP SHA-256 `e45e694e8b6f57d317c61a7b258a4278015ec30a71149431d3e4f1af00d6648c`.


## Continuous Steiner integrals for the four-step sphere and three further physical steps

The four-step degree-ten sphere with the endpoint estimates above now has enclosures for both the area and the integral of mean curvature before the parallel normalization at every physical time. Fifth-degree Bernstein differences centered at the nearest real time bound the continuation of the complete radial jet on each complex ellipse. The previously enclosed prefix through 27/64 is retained. The final enclosure has 123 time intervals and 3785 nodes. On the last interval [15/16,1] the degree is 40, the ellipse parameter is 2.5, and the analytic remainder of the moment enclosure is below 0.00004607. The independent test for the two parallel matrices uses radius 0.710338, compared with the certified initial diameter below 7.10337419. [Continuous enclosure source](../scripts/r940_bound_the_physical_time_moments_of_the_repaired_degree_ten_sphere_with_piecewise_analytic_continuation.py). The saved input for the angular calculation is in run `48926475400`, artifact `16596565390`, ZIP SHA-256 `e50db8836987d508ed4bc333dd6d957ea6fec71f515b6658fdf6d1c2bb787270`.

A subsequent physical sphere changes the four-step position coefficients and adds six disjoint local material strains. Their spherical radii range from 0.0739441 to 0.518409. Every one of the 203 displacement witness labels lies at a cap center or outside the supports. Three accepted steps changed an actual position coefficient by 0.00021. The local homogeneous differential bound for the added maps is below 0.072542. At independent extrema the positive Gauss mass difference fell from 0.37946439 to 0.35783774. The maximum absolute log eigenvalue relative to the fixed initial field **increased from 0.52579596 to 0.53802061**. On the second step the renewed search found a larger peak than the active points used for accepting the preceding step. The normalized focal peak changed from 0.99360880 to 0.99406929. The two terminal signed displacement surpluses over three times the working radius were 0.00199329 and 0.48336988. These are independent numerical measurements on the changed world. Its continuous tube and endpoint witness enclosures require that same physical position and material map. [Physical update and contact search](../scripts/r940_move_the_repaired_sphere_with_mark_fixed_local_material_strains_and_real_physical_contact_profiles.py). The arrays are in run `48926639078`, artifact `16595584033`, ZIP SHA-256 `f63437da65e6e650797d2fe4a953152dace1f068920b8f6d92e4a90aaf6cb713`, member `actual-mark-fixed-local-strain-and-physical-contact-corrected-sphere.npz`.


### The complete normal tube of the four-step degree-ten sphere

The continuous-time matrix cover for this same physical coefficient field first tested 211,809,704 time and angular cells. It retained 1,835,129 addresses in 244 time groups. For the subsequent calculation each retained integer range had to agree with its saved parent count, with uninterrupted coverage of \([0,1]\) in the original time partition. Subdividing only these retained addresses gave **7,826,190 further interval tests and zero unresolved cells**. The radius used throughout was \(R=0.710338\), strictly above \(D_0/10\) since \(7.1031196641620<D_0<7.1033741899482\).

Both endpoint matrices for the normal offset are positive definite throughout the entire material sphere and time interval. The matrix before testing positivity is affine in the offset, so all offsets in between are regular. The signed radial support stays positive throughout as well. Each parallel has everywhere positive local radial projection and is a one-sheeted cover of the unit sphere. Along a fixed spatial ray its radius increases strictly as the normal offset increases; its derivative is \(1/(N\cdot e)\) for the outward normal \(N\) and ray direction \(e\). Thus the entire spacetime family consists of embeddings and each surface has reach at least \(R\).

Together with its own endpoint certificate this gives, for the **same** four-step sphere, full-time reach at least \(0.710338>D_0/10\), two terminal signed material displacements above \(2.13495863405\) and \(2.61463232849\), and unmarked endpoint separation above \(0.19923633807\). The independent fixed-initial-tensor log strain for this sphere was about \(0.525796\). A full common metric and fixed-input refinement to one ppm remain open. The later three-step sphere has different physical coefficients.

[Initial full-time matrix cover](../scripts/r940_cover_every_physical_time_and_all_spherical_angles_of_the_four_fold_repair_sphere_by_parallel_matrix_tests.py) · [Retained-cell refinement](../scripts/r940_close_only_the_retained_spacetime_parallel_cells_of_the_four_step_sphere.py). The retained ranges are in run 48927473578, artifact 16596955226, ZIP SHA-256 a45c437beebcd640c6156db127dc046ff6fbbc1024f44e62a136b9f7d89b92de. The zero-remainder result is in run 48928428504, artifact 16597097141, ZIP SHA-256 d2f3f4a6c8dfc77bdc5e00aa63fb64297c813f0fb8fe7a412253f530c197787e.
