# A complete latitude of the parabolic cap has a strict integral metric cost at positive thickness

The [area-calibrated raw initial cap](R940-the-entire-marked-rear-geodesic-and-the-area-select-a-physical-initial-spindle-cap.md) has a complete round material annulus at latitude \(v=.99\). It cannot be used unchanged as the initial tensor for the terminal spindle, even if the terminal free disk can change its shape arbitrarily. This obstruction persists for the **integral** error on that annulus, with no assumed uniform condition number for the competing material metrics.

In detail, let \(A=S^1\times(.985,.995)\), \(g=dv^2+\cos^2v\,ds^2\). Prescribe on a nonempty open portion around \(s=0\) the terminal physical germ
\[
 X_a(s,v)=\bigl(a\cos v\cos(s/a),a\cos v\sin(s/a),Z_a(v)\bigr),
 \qquad Z_a'(v)=\sqrt{1-a^2\sin^2v},\quad a=.66 .
\]
For any fixed \(r>0\), there is \(\epsilon(A,r)>0\) such that every spatially \(C^2\) immersion \(Y\) on \(A\) with this germ and \(\|S_Y\|_{\rm op}\le 1/r\) satisfies
\[
 \int_A |Y^*e-g|_g\,dA_g\ \ge\ \epsilon(A,r).
\]
Here the prescribed open portion is fixed. The same positive lower bound holds, after reducing it if necessary, for data converging to this germ in \(L^2\) there up to one Euclidean rigid motion. No extrinsic hypothesis outside \(A\) is used. This is a qualitative strictly positive bound, with no numerical comparison to one ppm.

To locate the annulus in the true initial cap, write \(b=.796\). Its spherical normal foot has \(x=b\cos v\cos s,\ z=b\sin v\). Throughout the given latitude interval,
\[
 -b\cos v>q-c b^2\sin^2v,\qquad
 q=-.13813581555497\ldots,\quad 1.075<c<1.095 .
\]
For example the left side exceeds \(-.441\) while the right side is less than \(-.60\). Thus the cut misses the full annulus with room, and the .204 outer parallel is precisely the unit sphere there. The prescribed central open portion is contained in the actual large hard disk.

An exact isometric immersion splits from this round annulus after one material turn. To see the contradiction, on a local lift of its latitude the given spindle is an analytic realization of \(g\). A \(C^{1,\alpha}\) isometric realization with \(\alpha>2/3\) of the smooth positively curved metric is a locally uniformly convex \(C^{2,\beta}\) surface. Its world graph of Gaussian curvature one is then analytic, by interior elliptic regularity for the analytic graph equation \(\det D^2f=(1+|Df|^2)^2\) on the definite branch. Equivalently one can bootstrap the elliptic graph and use analytic regularity. The induced chart and the graph permit arclength, the normal and signed geodesic curvature to be taken smoothly. A material latitude in this surface has constant signed geodesic curvature, of magnitude \(\tan(.99)\). Its arclength-parametrized image solves the analytic ordinary differential equation for a curve of this prescribed geodesic curvature on the analytic surface. Its physical position along the lifted latitude is therefore a real analytic function of \(s\). It agrees with \(X_a(s,.99)\) on the initial angular interval. Continuation all the way around the true material circle forces two positions for the same marked foot, with discrepancy
\[
 2a\cos(.99)|\sin(\pi/a)|>.72345 .
\]
The local convex regularity used here is the **local** Corollary 4 of [Conti, De Lellis and Székelyhidi, *h-principle and rigidity for \(C^{1,\alpha}\) isometric embeddings*](https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/iso60.pdf). To compute the geodesic curvature after obtaining the regular world graph, the local metric isometry from the smooth round chart to that smooth graph is smooth, for example by smooth geodesic normal coordinates.

The integral compactness step avoids differentiating an approximating metric. Suppose \(G_j=Y_j^*e\to g\) in \(L^1\). Work in the usual angular and latitude charts, choosing the unit normals \(N_j\) by the common material orientation. The squared first derivatives are uniformly integrable, and
\[
 |dN_j|\le r^{-1}|dY_j|.
\]
Poincaré's inequality after fixing the motions, compactness of \(W^{1,2}\) into \(L^2\) on bounded charts, and the known germ give \(Y_j\to Y\) and \(N_j\to N\) strongly in \(L^2\) after extraction, locally or on a slightly smaller complete annulus. The derivatives converge weakly in \(L^2\). In particular \(|N|=1\) almost everywhere. The Euclidean area factors \(J_j=\sqrt{\det G_j}\) converge in measure to \(J=\sqrt{\det g}\). Uniform integrability follows from \(J_j\le\operatorname{tr}G_j/2\), so \(J_jN_j\to JN\) in \(L^1\).

Each component of the cross product is a Jacobian determinant, which is distributionally weakly continuous by integrating one derivative by parts and using the strong \(L^2\) convergence of positions. Thus
\[
 Y_1\times Y_2=JN .
\]
Weak lower semicontinuity with arbitrary nonnegative local weights applied to each constant material vector gives \(dY^\top dY\le g\) almost everywhere. Its area agrees with \(J\), forcing equality of the two quadratic forms and in particular a locally Lipschitz limit. One also obtains strong \(L^2\) convergence of first derivatives from convergence of their squared norms.

For regularity, the two material flux columns in the smooth mean-curvature identity are \(Y_{j,2}\times N_j\) and \(N_j\times Y_{j,1}\). These converge in distributions to the corresponding columns of the limit. The divergence has magnitude at most \(2J_j/r\). Its distributional limit is bounded in magnitude by \(2J/r\) as a density. Using the exact almost-everywhere metric just proved, this gives \(\Delta_gY\in L^\infty_{\rm loc}\). Interior elliptic estimates on the smooth round annulus put \(Y\) in \(W^{2,p}_{\rm loc}\) for every finite \(p\), hence \(C^{1,\alpha}_{\rm loc}\) for every \(\alpha<1\). The preceding latitude argument now applies. The positive cost follows by contradiction.

Two consequences matter for full-disk calculations. First, if both area forms on \(A\) equal \(dA_g\), the integral of \(\operatorname{tr}_gG-2\) has a strictly positive lower bound under the same hard germ and focal cap. Indeed the two eigenvalues have product one and their difference squared equals \((\operatorname{tr}_gG-2)(\operatorname{tr}_gG+2)\); Cauchy–Schwarz would otherwise imply \(L^1\) tensor convergence. Second, in a sequence of genuine initial surfaces and moving targets the integrated initial metric change on this annulus and the terminal integrated tensor error cannot both tend to zero. A target change on a narrowing set with bounded spectrum has vanishing integrated cost. A finite modification of the initial metric, or a change of the imposed germ, remains available. In particular this result leaves open the actual two-parameter family with a fixed nonzero saddle collar and any broader change of its complementary disk. It explains why a raw round-bulk fit cannot support a convergent calculation just by adding successively thinner seams while keeping a uniform focal bound.
