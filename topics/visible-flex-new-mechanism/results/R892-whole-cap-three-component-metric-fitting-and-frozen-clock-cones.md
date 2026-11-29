# R892. Simultaneous angular Gram fitting on the whole marked cap and a two-function correction for a frozen metric

## 1. The material that the rotational construction needs

Use the R891 closed shell with an interior upper cap chart \(Y(u,\theta)\), \(0\le u\le1\), period \(2\pi\). The cylinder has half-height .62, the two marked disks have radius .30 and height \(\pm1.165\). On the entrance use its true marked arclength and at the stationary disks the hard polar angle. The other half is the reflected upper cap. More generally \(Y\) may be a new registered spatial deformation with the correct boundary two-jets and a positive rank-two differential. The family on its moving part is \(F_\alpha(u,\phi)=Q_\alpha Y(u,\phi-\alpha)\), \(0\le\alpha\le\pi\). On the marked disks keep their fixed physical material maps. All statements requiring embeddedness, true reach and unaligned displacement use the full R891 signed budgets on this actual world or a fresh complete check. The common phase registration has the same fixed transition charts at both boundaries.

Write \(G(u,\theta)=(dY)^T dY\) in the named \((u,\theta)\) basis. For *any* positive-definite symmetric field \(M(u)\), use all three entries as the metric on the physical cap. On the cylinder and stationary disks use their own actual metrics, with the two registered cap traces matching the prescribed pieces. The pullback error on either moving half, at any single phase, has exactly the same maximum over the entire cap as at phase zero. The argument change \(\phi\mapsto\phi-\alpha\) is onto and the world rotation is orthogonal. The static pieces have zero error for their own metric. Thus a common exact material on the whole sphere follows if \(G(u,\theta)\) is independent of \(\theta\), with the stated boundary traces. The crossed coefficient \(M_{12}\) can be nonzero. Every motion uses this same field without relabelling the marked disks. Conversely any exact common material for the displayed family has angularly constant coefficients on the moving pieces: \(G(u,\phi)=G(u,\phi-\alpha)\) for all \(\alpha\) in an interval of positive length starting at zero. Finite sums of such shifts generate the entire circle. This uses neither mirror symmetry of the angular perturbation nor freedom to rotate the grip.

R863 develops one meridian speed from an angle shear. R890 develops a specified diagonal radial material from the curvature density of a complete support cap. Here the fitted tensor has three components in the named chart, and the frozen-target calculation tests its angular variation directly.

At each end the reference geometry and the common angular mark give a single angularly independent \(G\) and \(\partial_uG\) on the cap in the smooth joining coordinates. Indeed the induced cylinder metric is angularly constant in its arclength mark, and the flat disk metric is angularly constant at the round rim, the true radial speed and acceleration are common, and \(Y,Y_u,Y_\theta,Y_{uu},Y_{u\theta},Y_{\theta\theta}\) agree with those traces. On a stationary disk the four different local markings remain material-dependent through its fixed map in their own support. They are separated from the hard rim. This gives a \(C^1\) positive global metric when the cap average below is extended by those pieces. No ellipticity hypothesis is imposed on the curvature.

## 2. An attained two-dimensional minimax problem and a differentiable fit

On any one latitude let \({\cal G}\) be either the complete compact family of \(G\) at all angles, or its specified finite sample. Uniform immersion gives \(0<mI\preceq G\preceq MI\). The best achievable relative spectral radius over all common constant \(2\times2\) metrics is
\[
 \eta_*={\kappa_*-1\over\kappa_*+1},\qquad
 \kappa_*=\min\{\kappa:G\preceq A\preceq\kappa G\text{ for every }G\in{\cal G}\}.
\]
The trial \(A=MI,\ \kappa=M/m\) proves finiteness. Restrict to no larger \(\kappa\): the constraints through any one \(G\) then bound \(A\) above and below. The remaining feasible set is closed and bounded, so a minimizer exists. For \(\eta<1\) set \(A=(1+\eta)M_*\) and \(\kappa=(1+\eta)/(1-\eta)\); these two Loewner inequalities are precisely \((1-\eta)M_*\preceq G\preceq(1+\eta)M_*\). Recover \(M_*=(1+\kappa_*)A/(2\kappa_*)\). This is valid for one circle even if many angles or both eigenvectors are simultaneously active. The pointwise optimal \(A(u)\) need not have differentiable eigenvalue branches or a unique value. No use of its radial differentiability is necessary.

For the entire shell choose positive weights \(w_j\) summing to one and a specified fixed collection of angular nodes \(\theta_j\). Define
\[
 M_*(u)=\sum_j w_j (dY_*)^T dY_*(u,\theta_j).
\]
This finite expression, with all source coefficients, both charts, nodes and weights fixed, specifies the target at *every real* \(u\). It inherits positivity, continuous first derivatives and the hard end jets directly. There is no interpolation between new radial sample values, and the number of donor angular nodes never silently increases during a fixed-material refinement. If a continuous angular integral is preferred in a different search, it is another possible definition with its own source identity. At an exact angularly independent solution every such average equals the true metric. At a general world for which the minimax radius on the full circle is \(\eta<1\), each sampled \(G\) and its positive average lie in the same interval \([(1-\eta)M_{\rm opt},(1+\eta)M_{\rm opt}]\). Consequently
\[
 \sup_\theta\|M_*^{-1/2}G(u,\theta)M_*^{-1/2}-I\|_{\rm op}
 \le 2\eta/(1-\eta).
\]
One may compute a finite conic optimum to assess the angular variation. A bound on a sampled set alone does not certify the supremum on the complete circle.

Let \(C\) be the positive-diagonal lower Cholesky factor of \(M_*\), \(L=C^{-1}G C^{-T}\). On a shape or a registration variation, let \(J=C^{-1}\dot M_* C^{-T}\) and let \(B\) consist of the strict lower triangle of \(J\) with half its diagonal. Differentiate \(M_*=CC^T\) to obtain
\[
 \dot L=C^{-1}\dot G C^{-T}-B L-LB^T,\qquad
 \dot G_{ij}=Y_i\cdot \dot Y_j+\dot Y_i\cdot Y_j .
\]
In the design phase \(\dot M_*=\sum_jw_j\dot G(u,\theta_j)\); at an exact world the derivative removes exactly the average of all three rows. After freezing the donor set \(\dot M_*=0\). All three residual rows, with their unmodified zero angular modes, return to the fixed-target Jacobian. A perturbation independent of angle can be a design gauge and still have a nonzero derivative after freezing.

A useful rigorous residual upgrade uses material derivatives of the actual numerical representation. On a chart cell with positive lower bound \(m\) on \(G_*\), \(\|M_*^{-1}\|\le1/m\). If a box proves \(\|G-M_*\|\le e\), it certifies a relative bound \(e/m\). More sharply, choose a cell-centre Cholesky \(C_0\), bound \(\|C_0^{-1}(M_*-M_0)C_0^{-T}\|\le k<1\) and \(\|C_0^{-1}(G-M_*)C_0^{-T}\|\le h\). The full box bound is \(h/(1-k)\). Every raw derivative in \(\partial_uG,\partial_\theta G\) uses only the actual two-jets and the registered angle. The radial derivative of this donor target is the same positive sum of actual \(\partial_uG_*\). This applies across finite source joins by subdividing there. The finite solver records its sampled value separately from any completed interval cover.

## 3. A genuine material correction for a specified diagonal target

This part concerns a previously frozen \(ds^2+D(s)^2d\phi^2\), on \(0\le s\le\ell\). Only here require the prescribed absolute angular relation at both hard ends. Write \(a=G_{uu},b=G_{u\theta},c=G_{\theta\theta},p=a-b^2/c>0,\omega=b/c\). Let \(s=s(u),\ \phi=\theta+\beta(u)\), \(v=s'>0,w=\beta'\), \(d=D(s)^2\). For \(0<\eta<1\), put \(l=1-\eta,\ h=1+\eta\). At every angle the complete spectral error is at most \(\eta\) precisely when
\[
 ld\le c\le hd,\qquad
 {p\over h}+{dc\over hd-c}(w-\omega)^2
 \ \le\ v^2\ \le\
 {p\over l}-{dc\over c-ld}(w-\omega)^2 .                       \tag{1}
\]
At \(c=hd\) or \(c=ld\) enforce \(w=\omega\) and retain the finite limit \(p/h\) or \(p/l\) respectively. To prove (1), pull the target back as \(\begin{psmallmatrix}v^2+dw^2&dw\\dw&d\end{psmallmatrix}\) and take Schur complements in the two positive-semidefinite differences. Positivity of the first term gives \(v>0\) bounded away from zero on a compact uniformly immersed source. For a fixed \((u,s)\) the common set of \((v,w)\) is convex: the lower constraint is a second-order cone and the upper one an ellipse. When \(\eta=0\) the angular identities give \(c=d,\ w=\omega,\ v=\sqrt p\). All statements concern simultaneous intersection over angles, with the same two scalar velocities.

Global solution in this class requires one continuous path \(s'=v,\beta'=w\) through these actual sets, the genuine integral \(\int v=\ell\), the named angular integral \(\int w=2\pi k\), and the hard value, slope and acceleration traces. They do not follow from nonempty local intersections. Conversely any such \(C^2\) path is globally invertible in the cylinder and meets the full prescribed metric tolerance. With \(Y\) evaluated at \((u,\theta)=(s^{-1}(s),\phi-\beta(u))\), its full traces obey
\[
 F_s=(Y_u-wY_\theta)/v,\quad F_\phi=Y_\theta,\qquad
 F_{ss}=(Y_{uu}-2wY_{u\theta}+w^2Y_{\theta\theta}-w'Y_\theta)/v^2
        -v'(Y_u-wY_\theta)/v^3,
\]
\[
 F_{s\phi}=(Y_{u\theta}-wY_{\theta\theta})/v,\qquad F_{\phi\phi}=Y_{\theta\theta}.
\]
These are genuine reassignments of an unchanged world. They cannot repair a failed ordered normal ball or create the required unaligned Hausdorff displacement.

In a new unrestricted metric design, a smooth candidate \(M=\begin{psmallmatrix}x&z\\z&d\end{psmallmatrix}>0\) could be diagonally developed using \(v=\sqrt{x-z^2/d},w=z/d,\ D(s(u))=\sqrt d\). If its angular integral misses a fixed integer by \(\Delta\), retaining \(v,d\) and modifying \(w\) in the interior must cost at least \(|\Delta|/\int v/\sqrt d\) in the sup norm \(\|\sqrt d\,\delta w/v\|_\infty\). Integration proves the bound, and smooth cutoffs equal to one away from the ends give an arbitrarily close upper bound, preserving the two end jets. A shear of that sup magnitude \(t\) has largest singular value \((\sqrt{4+t^2}+t)/2\) and reciprocal smallest singular value. These give both spectral error conversion factors. Direct freezing of the three-component material in §1 leaves all physical disk labels fixed and needs no such change.

## 4. Physical registration and use of complete prior results

Allow two successive material maps, first \(U=u+f(u,\phi)\) and then \(\Theta=\phi+j(U,\phi)\). Here \(u,\phi\) first denote the already registered cylinder. At both ends the perturbation values and all partial derivatives through total order two vanish. If \(1+f_u>0\) and \(1+j_\phi>0\) on the whole annulus, the two triangular maps are each global homeomorphisms with \(C^2\) inverse. Their composition covers the whole physical cap exactly once. The common finite-angle displacements can change latitude as well as longitude. Every original support coefficient and any additional registered thermal entrance supplied by its own source remains an independent real spatial variable. All such changes pay both the full three-Gram system and the original spatial acceptance budgets. Rotating a fixed chart alone leaves the shape unchanged.

For a new search first evaluate the complete unaltered inherited shape and its original metrics under their genuine source identities. The new mean design uses its own fixed angle list on both work and independent spatial grids. At freezing retain the donor world, charts, all coefficients, actual identity and the immutable averaging rule. Subsequent finer reads evaluate the donor formula at any requested new radius and cache these new reads. Every evaluation of a trial and every phase uses the same donor and the same material. The original R885/R888/R890/R891 physical data, old spectra and original scientific fees keep their own identities. A changed shape or a new mean or a new angular rule is never reported as a refinement of the original fixed target.

The all-phase geometry theorem of R891 applies inside its four stated open coefficient bounds. An additional thermal entrance has to pay its own entire jets, global regularity, effect on the separator and both normal-ball directions. The numerical material residual, the presence or absence of a continuous cover, the true displacement/diameter and reach, and the rigidly registered small displacement are reported separately. The existence of a joint solution with the required error and geometric bounds still requires an actual full solve.
