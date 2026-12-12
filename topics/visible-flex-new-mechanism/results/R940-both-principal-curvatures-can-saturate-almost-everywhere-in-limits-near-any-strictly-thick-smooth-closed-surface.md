# Both principal curvatures can saturate almost everywhere near a strictly thick surface

Fix \(R>0\) and a smooth compact embedded oriented surface \(X^0\) with reach strictly greater than \(R\). Every \(C^1\) neighborhood of \(X^0\) contains a \(C^{1,1}\) normal graph \(Y\) with reach at least \(R\) and
\[
                    S_Y^2=R^{-2}I \qquad\text{almost everywhere}.
\]
Thus both absolute principal curvatures equal \(1/R\). The construction respects a prescribed finite reflection group acting on the reference, and can leave finitely many material marks fixed. Arbitrarily small changes of the complete induced metric are sufficient. It does not keep that tensor exactly fixed.

The result applies in particular to a smooth sphere with three material mirrors. The [explicit meridian construction](R940-a-three-mirror-sphere-with-dense-changes-of-meridian-curvature-has-a-complete-normal-tube-and-no-smooth-patch.md) gives stronger information about the lack of a regular patch in its own example. The present construction allows a prescribed reference and closes the potential gap in the *second* principal curvature at almost every point.

### Space of graphs and continuity points

Write a graph as \(X_f=X^0+fN^0\). Take a small open \(C^1\) ball of scalar functions for which the normal projections are uniformly transverse, all graphs are embedded, and their material charts have uniform metric upper and lower bounds. Take the closure, in the complete \(C^1\) space, of the smooth graphs in this ball whose reach is strictly greater than \(R\). The ball can be slightly smaller than the original requested neighborhood. Denote the resulting complete space by \(\mathcal X\). If reflections or marks are required, impose equivariance and the indicated values of \(f\) on the smooth graphs before closing. Results about generic points below are relative to this precise space.

All graph functions in the closure have a uniform \(C^{1,1}\) bound. In each fixed chart the normal projection of \(D^2X_f\) has a uniformly bounded contribution from the reference and lower derivatives and a scalar multiple of \(D^2 f\) with coefficient \(N_f\cdot N^0\) uniformly away from zero. The curvature bound supplies the required bound on the normal projection. In the \(C^1\) limit embeddedness persists by the graph chart, and the two signed normal-chord inequalities at radius \(R\) pass to the limit for each distinct pair. They imply reach at least \(R\).

The map \(f\mapsto D^2 f\), measured as the fixed covariant Hessian in \(L^2\) on the reference surface, is Baire class one on \(\mathcal X\). Indeed the Hessians of the positive-time smoothings are continuous maps in the \(C^1\) topology and converge in \(L^2\) for each individual \(C^{1,1}\) graph. Its continuity points form a dense residual subset. At any such point \(f\), every sequence of smooth admissible \(f_j\to f\) converges also in \(W^{2,2}\). The coefficients expressing \(S_{f_j}\) in orthonormal frames depend continuously on the first jet and linearly on the Hessian, so the ordered principal curvatures converge in \(L^2\) as well.

### Perturb one eigenvalue while protecting the other

Suppose some principal curvature of \(f\) lies at distance greater than \(4\eta>0\) from both endpoints of \([-R^{-1},R^{-1}]\) on a set of positive area. At a continuity point the smooth approximants then each have an open set of area at least \(m>0\) where one principal curvature is at distance greater than \(3\eta\) from both endpoints. Discard mirrors and finitely many marks. For an equivariant construction select one open fundamental sector and copy its perturbations around the finite orbit. For a three-mirror sphere its interior covers all but a set of area zero after reflection.

At each point of this open set choose a unit covector for the slack principal direction in an orthonormal material frame of the particular smooth graph. Freeze that covector and the nonzero coefficient of the normal projection in a small coordinate ball. With a cutoff \(\chi\) in this ball, equal to one on the concentric ball of half the radius and between zero and one elsewhere, perturb the scalar graph by
\[
 a\,\lambda^{-2}\chi(x)\cos(\lambda\,\xi\cdot x).
\]
Choose \(a\) so its leading normal second form has amplitude \(\eta\) in the chosen eigenvalue. In the frozen frame the leading update has only this diagonal component. The other principal curvature at the center is unchanged and both endpoint matrices are strictly inside the curvature bounds. The whole intervening segment is strictly inside them as well. The chosen smooth approximant has a positive minimum curvature slack on the compact surface, possibly very small and dependent on \(j\). First shrink each ball until frame, reference, and old second-form variations are small compared with these strict margins. Next take \(\lambda\) arbitrarily large to control cutoff derivatives and all first-jet effects. This gives a positive curvature gap on the entire changed ball. These choices do not require the other principal curvature to have any uniform gap as \(j\) varies.

The allowable balls form a fine Vitali cover. In a finite chart system one can retain finitely many disjoint balls of total area at least a fixed multiple of \(m\). Their half-radius cores have area at least a fixed fraction of that amount. Smooth geometry of an individual approximant determines the *radii*, while all area comparisons use the fixed reference volume. Frequencies on this finite collection may be taken independently large. On the cores the integral of the squared oscillating term tends to half the integral of its squared amplitude. The coefficient of the graph Hessian is uniformly comparable to \(\eta\) by the fixed chart bounds. Thus the \(L^2\) change in the Hessian is bounded below by \(c\eta\sqrt m\) with \(c>0\) independent of \(j\). Contributions from different cores have disjoint interiors.

The new graph can retain strict **global** reach. After the centers and cutoffs have been chosen, the entire curvature segment has a positive minimum margin for this approximant. Choose \(R'>R\) smaller than the old reach and the inverse of the resulting strict upper bound on the absolute new curvatures. For pairs with sufficiently small reference separation, express the new surface over its local tangent plane on a disk with sufficiently small slope. The relation between graph Hessian and normal curvature bounds the graph Hessian by \((1+\text{slope}^2)^{3/2}\sup\|S_{\rm new}\|<1/R'\). The same disk covers the projected segment between the two points. This proves both normal-chord inequalities on these pairs by Taylor integration. For a fixed smooth approximant these local projection disks exist uniformly for all sufficiently large frequencies: the first jets are arbitrarily close to that approximant and the curvature margin already fixes the required slope. All other ordered pairs form a compact set separated from the diagonal. Their old chords are bounded away from zero, and their radius-\(R'\) inequalities are strict. Increasing the frequencies again preserves these inequalities under the \(C^1\) perturbation. This establishes reach greater than \(R\) for the actual new embedded graph.

The modified graph can now be made within \(1/j\) in \(C^1\) of the \(j\)-th original approximant, while its Hessian remains separated from that approximant by \(c\eta\sqrt m\). Both sequences converge in \(C^1\) to \(f\). This contradicts continuity into \(L^2\). Therefore both principal curvatures have absolute value \(R^{-1}\) almost everywhere at every such continuity point.

### Time and fixed data

The same argument applies to a compact smooth movie whose reach is uniformly strictly greater than \(R\). Work in a common sufficiently small tube of scalar normal graphs about this movie, with topology \(C_tC^1_p\). Hessians smoothed only in the material variable converge in \(L^2(dt\,dp)\) by the uniform spatial bound and dominated convergence. Use small product neighborhoods in time and space to localize the same phase. One may use small ordinary balls in a chart for \((t,p)\), with phase linear only in \(p\). Both the full ball and its half-radius core have comparable spacetime measure. The time cutoff introduces no new material derivative except the already controlled cutoff terms. A compact time interval gives the same near-pair and far-pair estimates at each individual perturbation stage.

Consequently \(S^2=R^{-2}I\) almost everywhere in spacetime in a dense set of \(C_tC^1\) limits with reach at least \(R\) at every time. Continuity into \(L^2\) of the spatial Hessian at any fixed time is also a residual property by the same smoothing argument, so one may additionally impose the a.e. equality at a prescribed countable set of individual times. To see the contradiction for evaluation at one of these times, use a spatial perturbation at that time and a sufficiently narrow temporal cutoff about it. If the initial map is fixed, support the movable perturbations away from initial time and omit initial time from the extra evaluation constraints. Fixed marks and an original strict tolerance for the material metric or either displacement can be preserved in these approximations. This statement gives no \(C_tC^2\) regularity for the limit movie.

On a doubly saturated surface one has \(K=\pm R^{-2}\) almost everywhere, and the differential of \(RN\) preserves lengths almost everywhere. This Gauss map may fold. An open set on which \(K=-R^{-2}\) almost everywhere would have \(H=0\) there. Local isothermal coordinates turn the weak mean-curvature equation into \(\Delta X=0\), giving a smooth minimal surface with strictly negative constant curvature. This is impossible, for example by the minimal-surface identity \(\Delta_g\log(-K)=4K\) on the nonumbilic region. These observations concern the actual rough surfaces. A variational pressure balance at a particular limiting maximizer is an additional constraint and has not been established for them.

### Quantitative exclusion of a nearly maximally negative intrinsic disk in a rough saturated surface

Consider any \(C^{1,1}\) conformal immersion of the Euclidean unit disk \(D\) with \(g=e^{2u}|dz|^2\), two-sided curvature bound \(1/R\), and at least one principal curvature of absolute value \(1/R\) almost everywhere. Assume \(0<m\le e^u\le M\), \(\|\nabla u\|_\infty\le U\) in this chart. The norm below uses Euclidean area in \(D\). Put
\[
 b_*=\frac{m^2}{2R},\qquad L_*=\frac{M^2}{2R},\qquad V_*=M^2(1+2U),\qquad
 d_*=\min\{1/4,\ b_* /(128\sqrt2 L_*)\}.
\]
The actual mean curvature \(H\) obeys
\[
 \|H\|_{L^2(D)}\ \ge\
 B_*=\min\left\{\frac{\sqrt\pi d_* b_*}{4 V_*},
 \frac{\pi m^2/(6R^2)}{(32V_*/b_*)\sqrt{\pi/3}+(4M^2/R)\sqrt{\pi/20}}\right\}.
\]
Thus if \(-R^{-2}\le K\le-R^{-2}+\delta\) almost everywhere throughout this disk, one must have \(\delta\ge2B_*/(\sqrt\pi R)\). In the doubly saturated case the set \(K=+R^{-2}\) in the unit disk has physical area at least \(m^2R^2B_*^2\). The disk may be any smaller material disk rescaled into the displayed chart, with \(m,M,U\) recomputed in those coordinates.

Take \(Q=-N\cdot X_{zz}\) and the outward sign \(H=\operatorname{tr}(dN)/2\). The a.e. Gauss equation, saturation and the weak Codazzi equation give
\[
 K=2|H|/R-R^{-2},\qquad
 |Q|=\frac{e^{2u}}{2R}(1-R|H|),\qquad
 \bar\partial Q=\tfrac12 e^{2u}\partial H .
\]
The last identity is distributional, with \(e^{2u}\partial H=\partial(e^{2u}H)-H\,\partial(e^{2u})\). It follows by using the usual metric connection in the weak Codazzi identities for the \(L^\infty\) second form. Equivalently, mollify the conformal immersion locally in fixed coordinates in the Cartesian Gauss–Codazzi identities, pass in every finite \(W^{2,p}\), and then specialize the limiting Christoffel coefficients to the conformal metric. No derivatives of \(H\) as a function are required.

Let \(\mathcal C\) be the Cauchy transform, \(\bar\partial\mathcal C=I\), and let \(\mathcal S=\partial\mathcal C\) be the Beurling transform on the plane. Extend the two inputs below by zero outside the disk. The function
\[
 A=Q-\tfrac12\mathcal S({\bf1}_D e^{2u}H)
       +\tfrac12\mathcal C({\bf1}_D H\partial e^{2u})
\]
is holomorphic in \(D\) by the distributional identity. The Beurling transform is an \(L^2\) isometry by its unit-modulus Fourier multiplier. On pairs of points of \(D\) the Cauchy transform uses a kernel bounded in absolute value by \((\pi|z|)^{-1}{\bf1}_{|z|\le2}\), whose \(L^1\) norm is four. Since \(|\partial e^{2u}|\le M^2U\), it follows that
\[
 E=\left\|\,|A|-\frac{e^{2u}}{2R}\right\|_{L^2(D)}
       \le V_*\|H\|_{L^2(D)}.
\]
If \(E\ge\sqrt\pi d_* b_*/4\), the first alternative already yields the claim. Otherwise \(\|A\|_2\le 2\sqrt\pi L_*\). The Taylor series mean-square estimate on every interior disk of radius \(1/4\) gives \(|A'|\le32\sqrt2 L_*\) on \(|z|\le3/4\). A value \(|A(z)|<b_*/2\) on the half disk would give \(|A|\le3b_*/4\) on the disk of radius \(d_*\) about \(z\), contradicting the upper bound for \(E\). Thus \(\log|A|\) is harmonic on the half disk and
\[
 \|2u-\log(2R)-\log|A|\|_{L^2(D_{1/2})}\le 2E/b_* .
\]
Take \(\psi=(1-4|z|^2)_+^2\). It and its first derivatives vanish on the boundary of its support. Its integral, its \(L^2\) norm and the \(L^2\) norm of its Laplacian are \(\pi/12,\sqrt{\pi/20},16\sqrt{\pi/3}\), respectively. Test \(\Delta u=-Ke^{2u}\) against \(\psi\) and subtract the harmonic logarithm. This gives
\[
 \frac{2m^2}{R^2}\int\psi
 \le \frac{2V_*}{b_*}\|H\|_2\|\Delta\psi\|_2
      +\frac{4M^2}{R}\|H\|_2\|\psi\|_2,
\]
proving the second alternative and the stated consequences. No continuity of the intrinsic curvature or the active principal line enters this disk estimate.

The gradient input \(U\) can also be eliminated if the same bounds \(m,M\) on \(e^u\) are known on the concentric disk of radius two. Since \(|\Delta u|\le M^2/R^2\), use the disk of radius one centered at each point of the inner disk. The derivative at the center of the harmonic extension of the boundary values has norm at most \(2\log(M/m)/\pi\), by projecting the Poisson kernel derivative onto the gradient direction and subtracting the midpoint of the boundary range. The zero-boundary Green derivative kernel at the center has absolute value \((|w|^{-1}-|w|)/(2\pi)\), of integral \(2/3\). Thus in the preceding formulas one may take
\[
 U=\frac{2}{\pi}\log(M/m)+\frac{2 M^2}{3R^2}.
\]
This last estimate needs only two-sided bounds on the conformal factor of the *unknown* saturated surface in the larger disk, as supplied by a common comparison metric and a bound on its log error.


### A two-phase test for the intrinsic metric

Let an oriented connected \(C^{1,1}\) embedded sphere satisfy \(S^2=k^2 I\) almost everywhere for the fixed constant \(k=1/R>0\). The Gauss map takes both tangent lengths to \(k\) times their initial lengths almost everywhere. Its signed Jacobian is the intrinsic curvature \(K\), which takes the two values \(\pm k^2\). The meridian example cited above saturates its meridian curvature. The graph-space theorem at the start of this article saturates both curvatures and allows the induced metric to change.

An open material disk on which \(K=-k^2\) almost everywhere is impossible. There the mean curvature vanishes almost everywhere. In a small graph chart the vertical height therefore solves the minimal graph equation in divergence form, also weakly. Bounded slope gives interior regularity and hence a smooth minimal graph. Its two principal curvatures are the distinct constants \(k,-k\). In a local principal frame the two Codazzi equations set both connection coefficients to zero. Its metric would be flat, contradicting \(K=-k^2\).

On an open disk where \(K=k^2\) almost everywhere, write \(dN=\sigma k\,dX\) with \(\sigma\) taking values in \(\{-1,1\}\). Use the first two Cartesian coordinates of a graph chart as coordinates \(x,y\). Then \(dN_1=\sigma k\,dx\), \(dN_2=\sigma k\,dy\). Taking distributional exterior derivatives gives both partial derivatives of \(\sigma\) zero. On this disk \(N-\sigma kX\) is constant, so its image is a patch of a sphere of radius \(R\).

Two regularity criteria now force the entire closed sphere to be round.

1. Suppose \(K\) is locally of vanishing mean oscillation. On a compact coordinate disk, write \(u\) for the fraction of each small ball occupied by \(K=+k^2\), using coordinate area. Its mean absolute oscillation is exactly \(4k^2u(1-u)\). If the two phases had density points in this disk, balls of any sufficiently small common radius centered at those two points would have fractions on opposite sides of \(1/2\). The fraction varies continuously as the center moves along a fixed interior path between the points. A ball with mean absolute oscillation \(k^2\) would result at arbitrarily small radii. This excludes two phases on a connected open set with locally vanishing mean oscillation. A positive continuous area density gives the same argument and the same value on a half-filled ball. In the absence of the regularity hypothesis, every neighborhood of every negative-phase density point contains both phases in positive measure by the preceding minimal-graph argument. It therefore contains arbitrarily small balls with mean absolute curvature oscillation exactly \(k^2\).

2. Suppose \(K\in W_{\rm loc}^{s,p}\) for \(0<s<1\), \(1\le p<\infty\), and \(sp\ge1\). In a bounded coordinate disk the two-valued jump satisfies \(|K(x)-K(y)|^p=(2k^2)^{p-1}|K(x)-K(y)|\). The fractional seminorm therefore controls the integral of \(|K(x)-K(y)|/|x-y|^3\). Proposition 1 of Brézis makes \(K\) constant almost everywhere on each connected disk. This includes \(W^{1/2,2}_{\rm loc}\). The same argument applies to \(S\) with this regularity when represented in a Lipschitz orthonormal frame, since determinant is Lipschitz on bounded matrices. [Brézis, *How to recognize constant functions. Connections with Sobolev spaces*, Russian Math. Surveys 57 (2002), 693–708](https://doi.org/10.4213/rm533).

Under either hypothesis only the positive disk alternative survives. The connected sphere has a common center by overlap, hence is the entire round sphere. For an arbitrary doubly saturated sphere let \(A_+,A_-,A_s\) be the physical areas where respectively \(S=+kI,\ S=-kI,\ \det S=-k^2\). Writing \(A\) for total area and \(M=\int\mathrm{tr}(S)/2\,dA\), Gauss–Bonnet and the degree of the outward Gauss map give
\[
 A_s=(A-4\pi R^2)/2,\qquad
 A_\pm=(A+4\pi R^2\pm 2RM)/4 .
\]
These tests apply separately to each actual limit and its own intrinsic metric.

The orientation hypothesis in the Riemannian Liouville theorem is material here. Kupferman, Maor and Shachar prove rigidity for a differential which is an orientation-preserving isometry almost everywhere. The saddle phase reverses orientation. Equidimensional Lipschitz isometric extension results allow general maps. A graph with induced metric \(g\) and height \(f\) instead requires the orthogonality of the symmetric matrix \(R g^{-1/2}D^2 f\,g^{-1/2}/\sqrt{1+|\nabla f|^2}\). Dacorogna, Marcellini and Paolini classify piecewise smooth planar potentials with an a.e. orthogonal Euclidean Hessian under a locally finite partition. Their operator and partition hypotheses are different. [Kupferman, Maor and Shachar, *Reshetnyak rigidity for Riemannian manifolds*](https://arxiv.org/abs/1701.08892). [Kirchheim, Spadaro and Székelyhidi, *Equidimensional isometric maps*](https://arxiv.org/abs/1408.6737). [Dacorogna, Marcellini and Paolini, *Functions with orthogonal Hessian*](https://people.dimai.unifi.it/marcellini/lavori/DMP_Differential_Integral_Eq_2010.pdf).


### Six global geometric quantities can be kept exactly

The graph-space construction admits finite equality constraints with local corrections. In particular one can keep the true area \(A\), integrated mean curvature \(M\), enclosed volume \(V\), and the three lengths \(P_x,P_y,P_z\) of the mirror curves at their **prescribed reference values**. Assume the smooth reference has reach strictly greater than \(R\) and is regular for these six quantities under mirror-equivariant graph perturbations away from the protected marks. The following sufficient rank hypothesis has a geometric realization. In the interiors of the mirror chambers take three points where the triples \((2H,K,1)\) span \(\mathbb R^3\). Three small round patches with three distinct signed curvatures suffice by the Vandermonde determinant. On each mirror take a point off the other mirrors and off the marks at which the planar mirror curvature is nonzero. Choose disjoint support neighborhoods and copy around the symmetry group. Interior fields leave all three periods fixed, while the three curve fields give a diagonal period block of nonzero entries. All six columns can be supported in an arbitrarily small total area. Normal graph heights on the fixed smooth reference have a nowhere-zero normal projection on all sufficiently close graphs, so these conditions are also conditions for the scalar graph controls. The formula for the period derivative uses the planar normal along each actual mirror.

Use the \(C^1\) closure of the smooth strictly thick graphs satisfying the exact six constraints and admitting the pointwise rank witnesses just described. This space is nonempty whenever the reference has these witnesses. Its elements inherit the six quantities. The area, volume and curve lengths converge in \(C^1\). For \(M\) the density in a fixed graph chart is a continuous coefficient of the first jet contracted with the second jet. The uniform second-derivative bound, weak-star distributional convergence of those derivatives, and strong convergence of the coefficients pass its integral to the limit.

At a continuity point of the Hessian map, suppose the slack-curvature sets on smooth approximants have area at least \(m>0\) as in the main proof. On each individual approximant choose the six disjoint correcting neighborhoods and all their copies of total area less than \(m/4\), including their closures. Leave those regions unchanged during the first wave step, and avoid the three mirrors. Cover the remaining slack set by the disjoint balls of the original argument. Freeze that finite selection, including the individual approximant's strict curvature margin. The fast perturbations on these balls converge to zero in \(C^1\) with uniformly bounded second derivatives, while keeping the lower bound on their \(L^2\) Hessian change on the cores. The six discrepancies therefore tend to zero as frequency increases. All six functionals are integrals of local densities (for volume use the closed-surface divergence formula). Thus the increment from adding any combination of the six correcting fields is *exactly the same* with and without the waves: the closed supports of the two changes are disjoint. The ordinary inverse function theorem for that one smooth approximant supplies controls tending to zero, restoring all six values exactly. Their \(C^2\) cost tends to zero as well. With the frequency large enough, the corrected graphs keep their individual strict focal and distant-foot margins by the same close-pair and far-pair argument used above, and their local rank witnesses persist on the protected neighborhoods. No uniform inverse over the approximating sequence is used. The original \(L^2\) Hessian discrepancy on the wave cores survives, giving the same contradiction at a continuity point.

Consequently the resulting closed \(C^{1,1}\) sphere attains \(S^2=R^{-2}I\) almost everywhere, keeps the full original prescribed values of the six quantities, and can be arbitrarily close in \(C^1\) to such a strictly thick reference. Finite protected material marks can also stay fixed. The argument applies to a static reference. Requiring a fixed complete intrinsic tensor or a selected peak's variational equilibrium imposes additional conditions.

### A scale test for a smooth conformal comparison

Suppose the actual doubly saturated metric is \(g_*=e^{2v}g\), with \(\|v\|_\infty\le a\) and \(g=e^{2u}|dz|^2\) a fixed smooth comparison in the same chart. Write \(\chi\) for its saddle-phase indicator. The distributional conformal change formula reads
\[
 K_g-\Delta_g v=k^2(1-2\chi)e^{2v}.
\]
Test it against \(\psi=(1-|z|^2/h^2)_+^2\) on a disk of radius \(h\), with \(e^u\ge m>0\) there. The weight and its normal derivative vanish at the circle, its Euclidean Laplacian has \(L^1\) norm \(4\pi\), and \(\int\psi\,dA_g\ge\pi m^2h^2/3\). For averages with respect to \(\psi\,dA_g\) this gives
\[
 \left|\langle\chi\rangle-\frac{1-\langle K_g\rangle/k^2}{2}\right|
 \le\frac12\left(e^{2a}-1+\frac{12a}{k^2m^2h^2}\right).
\]
If \(|K_g|\le(1-\beta)k^2\) on the disk, both phases have positive area whenever \(\beta>e^{2a}-1\) and \(mh>R\sqrt{12a/(\beta-e^{2a}+1)}\). For \(a=5\cdot10^{-7},\ R=.299,\ \beta=.5\), \(mh>.00104\) suffices. This test uses a log-factor bound after actual conformal registration.

Finally, two doubly saturated isometric \(C^{1,1}\) spheres are rigidly congruent if their signed mean curvatures agree on the positive-curvature material set. Both mean curvatures vanish on the saddle set, so they agree everywhere almost everywhere. The difference of the second forms is a weak trace-free Codazzi tensor. In conformal coordinates its quadratic differential is holomorphic by the weak Cauchy–Riemann equation, and a sphere has no nonzero holomorphic quadratic differential. The first and second forms therefore agree almost everywhere; on each chart the two adapted frames obey the same weak Gauss–Weingarten equations, making their relative Euclidean rotation constant. This also applies after one global choice of the normal signs and uses a common oriented material sphere.


### The eroded body and the singular part of the convex hull

Here the full two-sided reach enters in addition to the pointwise curvatures. Let \(\Omega\) be the compact body bounded by the sphere, let signed distance \(d\) be negative in its interior, and set \(C=\{d\le -R\}\). Then
\[
 \Omega=C+\overline B_R,\qquad
 \operatorname{dist}(x,C)=\max(0,R+d(x)),\qquad
 \operatorname{reach}(C)\ge 2R .
\]
For every boundary point \(p\) the center \(p-RN(p)\) belongs to \(C\), by the limiting interior ball at \(p\). For an interior point with \(-R<d<0\), or an exterior point at any distance, choose a closest boundary point \(p\); the displacement lies on its signed normal. The center just given attains the distance \(R+d\) and the signed-distance Lipschitz bound proves optimality. Differentiability of \(d\) on the old open two-sided tube now gives uniqueness of the closest \(C\)-point whenever \(0<\operatorname{dist}(x,C)<2R\). This argument for erosion applies to any such thick sphere.

Write \(h\) for the support function of \(\operatorname{conv}C\) on the unit sphere. The support function of \(\operatorname{conv}\Omega\) is \(h+R\). For a doubly saturated sphere the positive measure
\[
                 \mu=\Delta_{\mathbb S^2}h+2h
\]
is singular with respect to spherical area. Its total mass satisfies
\[
                 \mu(\mathbb S^2)\ge 2\pi\bigl(\operatorname{diam}\Omega-2R\bigr).
\]
To see the singularity, omit the null set of directions where the convex support has multiple maximizers. Also omit the Gauss image of the surface null set where either the true graph is not twice differentiable, the Lipschitz normal is not differentiable, or double saturation fails. A Lipschitz map of two-dimensional charts takes such a null set to a spherical null set. At any remaining direction \(n\), its unique maximizer \(p\) is a point of the original surface and \(N(p)=n\). Its supporting tangent plane and the second-order graph expansion give \(S(p)\ge0\) with the outward convention. Thus \(S(p)=I/R\).

Take any nearby direction \(n'\) and choose any maximizer \(p'\) on the original boundary. Compactness and uniqueness at \(n\) imply \(p'\to p\). Differentiability of the graph and normal there implies
\[
 n'-n=R^{-1}\Pi_{T_p}(p'-p)+o(|p'-p|),\qquad
 p'-p=R(n'-n)+o(|n'-n|).
\]
This holds uniformly over these choices of maximizing points, in the sense of the displayed little-oh limit. The corresponding convex-core supporter is \(p'-Rn'\); conversely all supporters of the core's convex hull at \(n'\) belong to the convex hull of such points. Therefore its support-point map has zero derivative almost everywhere. More explicitly, at the Alexandrov twice-differentiability points of the convex degree-one homogeneous extension of \(h\), its gradient is the unique supporter. The displayed expansion gives zero for its tangential derivative, or equivalently \(\nabla^2_{\mathbb S^2}h+hI=0\) almost everywhere for the absolutely continuous part of the convex Hessian. That matrix measure is positive; taking its trace proves the assertion. Finally \(\int 2h=\int(h(n)+h(-n))\,d\sigma\). The integrand is at least \(D_C|e\cdot n|\) for any diameter direction \(e\) of \(C\), and \(D_C=\operatorname{diam}\Omega-2R\). The integral of \(|e\cdot n|\) is \(2\pi\). In particular a global \(W^{2,1}\) convex support function on a doubly saturated thick sphere forces \(C\) to be a point and the body to be round. A positive lower bound on the singular mass is compatible with weak convergence to a smooth reference hull.

There is an independent geometric verification in the mean-convex case. If \(H\ge0\) a.e., there is no negative-umbilic phase, and \(p\mapsto p-RN(p)\) has rank at most one a.e.; its image has zero two-dimensional measure. This image contains \(\partial C\), since boundary points of \(C\) have \(d=-R\). Hence \(C\) has no interior (a compact body containing a ball has boundary of positive two-dimensional measure, by radial projection from the ball center). As a result \(C=\partial C\) lies in that image. It is connected: the map taking \(x\in\Omega\setminus C\) to its unique nearest core point and fixing \(C\) is a continuous retraction onto \(C\), using the positive reach just proved. A compact, non-singleton connected set has topological dimension at least one; for positive-reach sets the topological and Hausdorff dimensions agree and are integers. Since \(\mathcal H^2(C)=0\), a non-singleton core in this case has dimension one. Theorem 8.8 of Rataj and Zajíček now gives a simple \(C^{1,1}\) curve (possibly closed), with a nonempty open arc. [Rataj and Zajíček, *On the structure of sets with positive reach*, Theorem 8.8 and equation (5)](https://arxiv.org/pdf/1604.08841).

On an interior arc the entire radius-\(R\) normal circle about each center belongs to the original surface, since \(R<\operatorname{reach}(C)\) and \(\Omega=C+\overline B_R\). Use an arc-length coordinate and an orthonormal normal frame with no normal rotation. At almost every center the curvature vector is defined and has norm at most \(1/(2R)\). In a unit radial direction \(n\) the offset surface has the circular principal curvature \(1/R\); its other curvature is
\[
 -\frac{\gamma''\cdot n}{1-R\gamma''\cdot n}.
\]
The coordinate Jacobian is positive. On a set of angles of positive length near a direction perpendicular to \(\gamma''\), its absolute value is strictly less than \(1/R\). Integrating over a positive-length subarc contradicts double saturation. Therefore in the mean-convex case the core is a singleton and the sphere is round. Equivalently, every nonround doubly saturated thick sphere has a negative-umbilic phase of positive area.


For quantitative comparison, let a second actual compact body have reach of its boundary at least \(R_0>R\) and Hausdorff distance at most \(d\) from \(\Omega\) (a boundary Hausdorff bound also bounds the support functions directly). The two support functions differ by at most \(d\). Erosion of the reference shows that its convex support measure, after subtraction of \(R\), dominates \(2(R_0-R)\,d\sigma\), even if that convex hull has singular curvature of its own. On a spherical cap about any \(n_0\), put \(s=1-\cos\alpha\) for its angular radius and \(t=(1-n\cdot n_0)/s\). The function \(\psi=(1-t)_+^2\) has zero normal derivative on the cap boundary, integral \(2\pi s/3\), and on the cap
\[
             (\Delta+2)\psi=(-4+8t)/s+2-4t^2 .
\]
Its last expression has \(L^1(d\sigma)\) norm at most \(2\pi[2+(4\sqrt2-2)s/3]\). Since \(0\le\psi\le1\), testing the difference of the two curvature measures gives
\[
 \mu(\operatorname{cap}_\alpha(n_0))\ge
  2\pi\left[\tfrac23(R_0-R)s-
  d\left(2+\tfrac{4\sqrt2-2}{3}s\right)\right].
\]
Whenever the right side is positive the cap must carry a genuinely singular portion of the convex-core curvature measure. The actual T18 reference has \(R_0=.29902\); the number \(d\) in this test is an extrinsic approximation error to that reference, not a relative metric error.


### The local phase fractions and saddle directions have fixed weak limits

Let \(X_j\to X\) in \(C^1\) on the same material surface, with uniform full reach at least \(R\), uniformly bounded coordinate second derivatives (as in the graph-space construction), and \(S_j^2=R^{-2}I\) almost everywhere. The limit \(X\) need not be saturated. Use outward normals and identify orthonormal material frames by Gram–Schmidt on the same local coordinate axes. If \(\chi_{j,+},\chi_{j,-},\chi_{j,s}\) are the positive-umbilic, negative-umbilic and saddle phase indicators, then their weak-star limits relative to the surface area of \(X\) are
\[
 \rho_\pm=\tfrac14\det(I\pm R S_X),\qquad
 \rho_s=\tfrac12(1-R^2K_X).
\]
Indeed the two real maps \(Z_{j,\pm}=X_j\pm R N_j\) converge uniformly to \(Z_\pm=X\pm RN\), and their first derivatives are uniformly bounded. The vector Jacobians converge weak-star to the actual limit vector Jacobians. For example, if \(D=Z_j-Z\), the difference of the oriented area vectors is the distribution
\[
 \tfrac12\partial_1\bigl[D\times\partial_2(Z_j+Z)\bigr]
 -\tfrac12\partial_2\bigl[D\times\partial_1(Z_j+Z)\bigr].
\]
After testing against smooth compactly supported functions the uniform norm of \(D\) makes it vanish. Uniform Jacobian bounds extend this to \(L^1\) tests. Dotting the area vectors with the strongly convergent normals turns the two densities on \(X_j\) into exactly \(4\chi_{j,\pm}\,dA_j\), and on \(X\) into \(\det(I\pm R S_X)\,dA\). The sum of the three indicators is one.

On the saddle phase let \(v_j\) be an unoriented unit eigenvector with eigenvalue \(+1/R\). Its projector is well-defined. The weak-star limit of \(\chi_{j,s}v_j\otimes v_j\,dA_j\), in the same frames, equals \(T\,dA\), where
\[
 T=\tfrac14(1-R^2K_X)I+\tfrac R2(S_X-H_XI).
\]
This follows by decomposing \(RS_j\) as \((\chi_{j,+}-\chi_{j,-})I+\chi_{j,s}(2v_j\otimes v_j-I)\) and using weak-star convergence of \(S_j\) from the fixed graph coordinates. In a principal frame of \(X\) the eigenvalue of \(T\) on direction \(i\) is \((1+R\kappa_i)(1-R\kappa_{3-i})/4\). On a material set where \(\kappa_1=1/R>\kappa_2\), the negative-umbilic phase tends to zero in area and the integral of \(\chi_{j,s}|v_j\cdot e_2|^2\) tends to zero there. On regions of strict curvature slack, both same-sign phases instead have strictly positive limiting densities. The identities are local and apply to approximations of every smooth strict reference in the six-constraint construction.


### The six prescribed quantities can be those of the actual T18 initial sphere

A test using only three certified physical integrals establishes the rank for this object. For any embedded \(C^2\) sphere put
\[
 c=M^2-4\pi A,\qquad 2b=12\pi V-AM,\qquad a=A^2-3MV .
\]
If \(b^2-ac<0\), the functions \(1,H,K\) are linearly independent. Indeed any coefficients of a dependence must annihilate both \((A,M,4\pi)\) and \((3V,A,M)\). The first row is obtained by integration and Gauss–Bonnet. For the second, multiply the dependence by \(X\cdot N\) and use the dilation variations of volume, area and total mean curvature. The cross product of these two rows is \((c,2b,a)\), which is nonzero under the proposed test. A \(C^2\) immersed sphere has an umbilic: otherwise its continuous principal line field lifts on the simply connected sphere to a nonvanishing tangent vector field. Evaluating the only possible relation at an umbilic of curvature \(\kappa\) gives \(a\kappa^2+2b\kappa+c=0\), contrary to the negative discriminant.

For the actual initial T18 sphere, the directed initial area interval is \([23.548645811,23.548646189]\), the corresponding half-trace integral at the zero node belongs to \([18.1068482,18.1069518]\), and its volume is \(8.21019154170138180\) with absolute error below \(10^{-17}\). These give \(a>108.5,\ c>31.9,\ |2b|<117\). In particular \(b^2-ac<-38.9\). [Directed area and integrated curvature of the actual knot](./R940-two-positive-mirror-widths-and-a-degree-45-schlafli-primitive-price-both-moments-on-the-whole-degree-eighteen-sphere.md). [Directed original volume](./R940-six-synchronized-meshes-and-two-simultaneous-witnesses-on-the-degree-eighteen-sphere-motion.md).

Linear independence allows three noncollinear value triples \((1,H,K)\) at ordinary distinct interior points of the mirror chambers. Indeed a relation valid off the mirrors would extend by continuity over them. Symmetry lets one take orbit representatives and use disjoint invariant copies. Each of the three actual planar mirror Jordan curves has total signed curvature \(2\pi\), and thus has a point of nonzero curvature away from crossings and protected marks. The six local rank witnesses from the graph theorem exist on the original T18 surface. Its finite smoothness at polar or mirror seams is harmless: approximate the original \(C^2\) initial immersion and its chosen control fields equivariantly in \(C^2\), fixing the axis labels by local corrections tending to zero. At this step one can take smooth transverse vector fields approximating the normal on the supports, so no \(C^2\) regularity of the normal field is required. The control derivatives converge to the same invertible matrix, and their low-dimensional second parameter derivatives remain bounded by the uniform spatial \(C^2\) bounds. Hence each sufficiently fine smooth approximation can be corrected to **exactly the six original numbers**, with controls tending to zero and with the rank witnesses intact. The strict initial tube budget .29902 allows any fixed \(R<.29902\), including .29901. In its graph chart the Baire result now yields actual compact \(C^{1,1}\) spheres arbitrarily \(C^1\)-close to the raw T18 initial position, with full reach at least \(R\), both absolute curvatures \(1/R\) almost everywhere, all six original values, and the protected axis marks. This is a static statement using the actual T18 data. It makes no assertion about preserving its full material metric.

The test also furnishes an unlocalized third corrective field when the baseline is smooth. Uniform normal motion and physical scaling supply the two integral columns just used, up to the fixed factors and row order in \((V,A,M)\). A normal speed \(c+2bH+aK\) then gives a transverse column with determinant proportional to \(\int(c+2bH+aK)^2\,dA>0\). Small supports can alternatively be chosen to retain individual mirror periods. Any all-time application to a particular movie must establish its own rank and uniform control budget over that whole movie.


### Every time of the actual T18 motion, with its own six integral values

On a closed embedded \(C^2\) sphere that is not round, \(1,H,K\) are linearly independent. Here \(S=dN\) and \(2H=\operatorname {tr} S\). Suppose \(aK+2bH+c=0\). If \(a=0\), the only relevant case is a constant-mean-curvature sphere, which is round by Hopf's theorem. A \(C^2\) constant-mean-curvature graph is smooth by its graph equation. For \(a\ne0\), a principal line field would have a singularity on the sphere, so there is an umbilic and \(\Delta=b^2-ac\ge0\).

If \(\Delta>0\), \((a\kappa_1+b)(a\kappa_2+b)=\Delta\). Both factors have a single common sign on the whole surface. Choose the root \(d\) of \(ad^2+2bd+c=0\) on the opposite branch, meaning that \(ad+b\) has the opposite sign. Then \(\kappa_i-d\) never vanishes and
\[
 {1\over\kappa_1-d}+{1\over\kappa_2-d}=-{1\over b/a+d}.
\]
For \(d\ne0\), the regular immersion \(N-dX\), with normal \(N\), has principal curvatures \(\kappa_i/(\kappa_i-d)\), whose sum is constant. Its regular local graph is \(C^2\), since the graph has a \(C^1\) normal after the \(C^1\) change of coordinates. Hopf's theorem makes it round and injectivity of \(x\mapsto x/(x-d)\) on the allowed real values gives \(\kappa_1=\kappa_2\). If \(d=0\), the Gauss map is a local diffeomorphism and hence a global diffeomorphism onto the unit sphere. The support \(h=X\cdot N\) in this chart has \(\Delta_{S^2}h+2h=1/\kappa_1+1/\kappa_2=\mathrm{constant}\). Spherical harmonics give \(h=\mathrm{constant}+\ell\), with \(\ell\) linear, again giving a round sphere. These are also elliptic Weingarten spheres. [Gálvez, Mira and Tassi, Corollary 2.1](https://doi.org/10.1007/s00526-022-02222-7).

For \(\Delta=0\), one principal curvature equals the fixed \(k=-b/a\) at every point. If \(k=0\), Gauss–Bonnet gives an immediate contradiction. For completeness the focal-circle proof works at the original \(C^2\) regularity. On the nonumbilic set \(X-N/k\) has constant rank one and locally takes values on a regular curve \(C\). Its tangent is perpendicular to the normals on each fiber. Those normals sweep a nontrivial arc in that perpendicular great circle because on the fiber \(dN=k\,dX\). Choose two nearby transverse sections with linearly independent normals. Their cross product gives a \(C^1\) tangent direction of the center curve, so in arclength \(C\) is \(C^2\). In a rotation-minimizing frame on it, write \(N=e_1\cos\theta+e_2\sin\theta\) and put \(F=1-C''\cdot N/k\). Then \(X=C+N/k\), \(X_s=FC'\) and the remaining curvature satisfies \(\kappa-k=-k/F\). Along a fiber the germ of the center curve is unchanged across overlapping rank-one charts. Thus the same two coefficients occur in \(F=1+A\cos\theta+B\sin\theta\) throughout its continuation. A zero of \(F\) would give unbounded curvature and an umbilic endpoint would require unbounded \(F\). Compactness and embeddedness give a unique material limit of each finite continuation endpoint, where a further rank-one chart continues the arc. The full circle is attained. Its mean value of \(F\) is one, so \(0<F<2\) everywhere, with the constant case \(F=1\) included. The uniform gap \(|\kappa-k|\ge |k|/2\) makes the nonumbilic set closed as well as open. A sphere has an umbilic, hence is totally umbilical. This recovers the genus-zero part of the Shiohama–Takagi constant-principal-curvature theorem. [Honda, introduction and Theorem A](https://doi.org/10.2206/kyushujm.70.217).

For the true eighteen-degree motion the horizontal mirror cuts the image into equal areas. Its circumference is \(<6.31\) all along the path by the material length comparison with the initial waist, while its total area is \(>23.54\) by the directed continuum bound. A round sphere would have \(P_z^2=\pi A\). Thus **the six local rank conditions hold at every time of the actual motion**, independently of a whole-time volume enclosure. The curved mirror stations used for the three length rows exist on each of the three simple planar mirror curves by signed turning. Finitely many time windows suffice: in each window the prescribed stations and smooth equivariant perturbing fields retain their rank. On overlaps combine local right inverses by a time partition of unity. For each requested discarded area, first choose the station windows using the strict pointwise determinants, then take all the finitely many correcting supports small enough in total area. The normalized bump derivatives converge uniformly on smaller closed time windows to their station values. Along strictly nearby smooth movies a finite-dimensional implicit correction, independently at each time and continuous in time, recovers the original six time functions exactly. The same procedure starts from the spatially \(C^2\) movie by equivariant \(C^2\) smoothing and correction, with the original protected axis points retained. [Area and mirror-width estimates for T18](./R940-two-positive-mirror-widths-and-a-degree-45-schlafli-primitive-price-both-moments-on-the-whole-degree-eighteen-sphere.md).

The spatial saturation can hold at **every** time of a single continuous movie. Here is the parameter argument. Work in the closed complete graph space specified above, with the six prescribed continuous functions of time. Write \(k=1/R\). For a graph movie \(Y\) set
\[
 D(Y,t)=2k^2 A(Y_t)-\int\operatorname {tr}(S_{Y_t}^2)\,dA_{Y_t}\ge0 .
\]
Under simultaneous \(C_t C^1\) convergence of the movies and convergence of the chosen times, the first jets converge uniformly and the spatial graph Hessians converge weakly in \(L^2\), by their uniform bounds and distributional identification. In fixed coordinates, whiten the covariant second form by the metric and multiply it by the square root of the area density relative to a fixed measure. Its squared \(L^2\) norm is the displayed integral and is lower semicontinuous. Hence \(D\) is upper semicontinuous jointly, and \(\{\max_t D(Y,t)<\eta\}\) is open for every \(\eta>0\).

To see density, start at any one smooth strictly thick movie in the defining class. Fix \(\eta\) and choose \(\delta>0\) small relative to \(\eta\) and to this movie's uniform focal margin. Outside the mirrors, protected marks, and the finite small union of correcting supports, tile fixed material charts by finitely many disjoint small cells. Their inner compact cores and chamber copies leave arbitrarily small area uniformly in time, by positivity and boundedness of the initial movie's area densities. Freeze the first jets and second forms at the cell centers, with uniform error much smaller than \(\delta\). At each center choose a smooth metric-orthonormal frame in time. The two independent coefficients of the traceless part of its symmetric shape matrix give a planar smooth path. Translate this path by a constant vector of arbitrarily small length to miss the origin, possible because the path has planar measure zero. The eigenframes can then be chosen smooth over the interval. One can alternatively approximate in time first. This gives two genuine covectors in the fixed material chart with uniformly bounded and uniformly independent coefficients. At the center the old shape matrix differs from a diagonal matrix \(\operatorname{diag}(\lambda_1,\lambda_2)\) in this frame by arbitrarily little.

Put \(c=k-2\delta\), choosing \(\delta\) so that each \(|\lambda_i|<c\). In each of the two linear material phases take a periodic second derivative of zero mean approaching the two values \(c-\lambda_i\) and \(-c-\lambda_i\). Their positive and negative plateau fractions are \((1+\lambda_i/c)/2\) and \((1-\lambda_i/c)/2\). Convolution in the periodic variable gives smooth profiles attaining these exact plateaus outside transition intervals of arbitrarily small total length. Twice integrate with the zero-mean periodic primitive. The graph perturbation is the sum of these two profiles in their respective fast phases, after multiplying each primitive by frequency to the power \(-2\), the fixed spatial cell cutoff, and the inverse signed normal factor for the chosen scalar graph chart at the center. On a core the two Hessians add as two diagonal rank-one matrices. Away from transition stripes the new eigenvalues are within an arbitrarily small multiple of \(\delta\) of \(\pm c\). On the cutoff region their leading diagonal terms interpolate between the old diagonal matrix and two entries in \([-c,c]\), keeping a strict gap to \(\pm k\). The order \(-1\) and \(-2\) cutoff errors, first-jet errors, and frozen-coefficient errors are made smaller than this gap, in this order after fixing the cells. In each fixed cell the fraction of a core lying in a transition stripe is bounded by a constant times its phase fraction plus a term tending to zero with the reciprocal frequency, uniformly over the rotating covectors: integrate parallel lines in their direction, using the positive lower bound on their length as covectors and the bounded perimeters of the cells. The union bound suffices for the two stripes. No estimate for a time derivative or an independent random choice of phases is used.

The resulting energy deficit is less than any prescribed \(\eta\) simultaneously at all times by choosing the focal margin parameter, discarded area and transition fractions sufficiently small. The one-jet change can still be made arbitrarily small. The close-pair and distant-pair reach proof applies uniformly in time to this one trial movie. Its six discrepancies tend uniformly to zero. For \(M\) one may integrate the difference in Hessians against the smooth baseline coefficient by parts once; the other coefficient difference tends uniformly to zero against uniformly bounded Hessians. The six exact correction maps on the reserved supports remain unchanged by the waves. Compact-time implicit correction restores all six functions, keeps reach strictly above \(R\), and changes the energy deficit by arbitrarily little. This proves density with a strict margin in \(\eta\). The countable intersection of the open dense sets gives \(\max_t D(Y,t)=0\): at each time both absolute principal curvatures equal \(1/R\) almost everywhere in material area. The exceptional material set may depend on time.

There is extra temporal regularity at these limiting films. In the fixed \(L^2\) description of the whitened shape tensor, weak continuity follows from distributional convergence and the uniform spatial bound. Its squared norm equals the continuous quantity \(2k^2 A(t)\) for all \(t\). Hence the tensor is strongly continuous in \(L^2\), and scalar graph Hessians are strongly continuous there as well. Uniform spatial bounds give continuity of the graph heights in \(W^{2,p}\) for every finite \(p\). 

Applied with \(R=.29901\), this gives whole closed three-mirror movies arbitrarily near the true T18 motion in \(C_tC^1\), with both principal curvatures saturated almost everywhere **at every time**, the **original six T18 time functions**, full reach \(\ge .29901\), and the protected axis marks. In particular one can take their own initial diameter \(<2.98825\), the same simultaneous marked and positive unmarked strict witnesses in the original late time window, and whole-material error below 611 ppm against the actual T18 static tensor. The resulting positions have spatial regularity \(C^{1,1}\); the smooth strictly thick approximating movies preserve the same six functions and approach the same first jets. This construction gives no equilibrium equation for the selected pressure measure. The fixed-tensor one-ppm movie remains open.


### Curvature in time for an exactly isometric, doubly saturated sphere

There is a temporal condition on the **same fixed material metric**. Suppose \(X_t\) is a \(C_tC^1\) family of spatially \(C^{1,1}\) isometric immersions of a sphere with a common positive metric \(g\) and \(|\kappa_1|=|\kappa_2|=k>0\) almost everywhere at each time. Choose normals by a fixed material orientation. Gauss's equation fixes the positive and negative material phases. On the negative phase \(H_t=0\); on the positive phase \(H_t\) takes the two values \(\pm k\). All \(L^p\) norms of \(H\) in this paragraph use \(dA_g\). Thus for every two times
\[
 \|H_t-H_s\|_2^2=2k\|H_t-H_s\|_1 .
\]
For any time partition the sum of squared \(L^2\) increments is at least the squared \(L^2\) increment between the endpoints. If the image motion is noncongruent then this lower bound is positive on some subinterval, by the trace-free Codazzi rigidity above. The weak-to-strong continuity argument gives \(C_t L^2\) without any assumption of a time derivative. Every nonconstant such path has infinite \(p\)-variation in material \(L^2\) for \(p<2\), since the largest increment on a fine partition tends to zero. A uniform little-\(1/2\) Hölder bound on \(H_t\) forces rigid motion. The same follows from \(H\in H^{1/2}_tL^2_p\). Indeed its double integral is \(2k\) times the integral of the \(L^1_{t,p}\) translation difference divided by the squared lag. Finite integral gives a sequence of lags decreasing to zero with the \(L^1\) difference divided by the lag tending to zero on each compact time interval. Testing against smooth functions forces \(\partial_t H=0\) as a distribution. Time continuity recovers every time. These conditions concern the signed mean curvature at fixed material points.

Here is a quantitative version using the normalized conformal coordinates of the common \(g=e^{2u}\bar g\), where \(\bar g\) is the unit round metric. Assume \(m\le e^u\le U\) with \(m>0\) and \(\|\bar\nabla u\|_\infty\le L\). Integrals over the round sphere here use its ordinary area \(4\pi\). Put
\[
 B^2=2+(U/m)^4(\sqrt3+\sqrt2 L)^2 .
\]
For two isometric positions write \(\Delta b=b_t-b_s,\ \Delta H=H_t-H_s\), and \(T=\Delta b-\Delta H\,g\). The weak Codazzi equations and the two-dimensional transformation law for a trace-free covariant tensor give
\[
 \operatorname{div}_{\bar g} T=e^{2u}\,d\Delta H .
\]
Solve \(Dv=T\) on the round sphere with \(D v=\operatorname{sym}\bar\nabla v-(\operatorname{div}_{\bar g}v)\bar g/2\), orthogonally to the conformal Killing vectors. This operator is elliptic between real rank-two bundles and has zero cokernel, since the sphere has no nonzero holomorphic quadratic differential. The complement of the vector harmonics of degree one has Hodge Laplace eigenvalues at least six. The identity \(2\|Dv\|_2^2=\|\bar\nabla v\|_2^2-\|v\|_2^2\) yields \(\|v\|_2\le\|T\|_2/\sqrt2\), and \(\|\operatorname{div}_{\bar g}v\|_2\le\sqrt3\|T\|_2\). Pairing the displayed divergence equation with \(v\), and integrating the derivative of \(\Delta H\) by parts, gives
\[
 \|T\|_{2,\bar g}\le U^2(\sqrt3+\sqrt2 L)\|\Delta H\|_{2,\bar g},\qquad
 \|\Delta b\|_{2,g}\le B\|\Delta H\|_{2,g}.
\]
The second step uses the trace contribution \(2\|\Delta H\|_{2,g}^2\) and one factor \(m^{-1}\) on each conversion between the round and material norms.

Let \(Q(x)\in SO(3)\) carry \(dX_s\) to \(dX_t\) and the chosen normal \(N_s\) to \(N_t\). The Gauss–Weingarten equations and the common Levi-Civita connection give \(\|dQ\|_{2,\bar g}=\sqrt2\|\Delta b\|_{2,g}\), using the Frobenius norm of matrix-valued differentials and conformal invariance of two-dimensional Dirichlet energy. Averaging \(|Q(x)-Q(y)|^2\) over both points and using the scalar round Poincaré gap two gives a constant rotation \(O=Q(y_*)\) such that \(\|Q-O\|_{2,\bar g}\le\|dQ\|_{2,\bar g}\). Choose the translation \(a\) to give \(w=X_t-OX_s-a\) zero round mean. Since \(dw=(Q-O)dX_s\), another Poincaré estimate gives
\[
 \|w\|_{2,\bar g}\le U B\|\Delta H\|_{2,g},\qquad \operatorname{Lip}_{\bar g}w\le2U.
\]
Suppose the two positions have rigidly aligned material displacement at least \(\delta>0\) in supremum norm. It suffices that any finite set of their true material marks has this property, or that the unmarked Hausdorff discrepancy is at least \(\delta\). Then \(\sup|w|\ge\delta\). With \(\rho=\min(\pi,\delta/(4U))\) an entire round cap of radius \(\rho\) has \(|w|\ge\delta/2\). In particular
\[
 \|\Delta H\|_{2,g}\ \ge\ E_\delta :=
 {\delta\sqrt{2\pi(1-\cos\rho)}\over 2UB}.
\]
Thus the material area that flips from positive to negative umbilic type, or conversely, is at least \(E_\delta^2/(4k^2)\). Every time partition of the two poses costs at least \(E_\delta^2\) in squared curvature increments. In a connected compact normalized family with these two poses the continuous scalar \(\|H-H_s\|_{2,g}^2\) covers \([0,E_\delta^2]\). The exact \(L^1\) identity makes the differences of this scalar bounded by squared pairwise \(L^2\) distances. At any resolution \(h>0\) the family therefore contains at least \(1+\lfloor E_\delta^2/h^2\rfloor\) signed-curvature fields mutually separated by \(h\). This last conclusion also applies to connected limits for which no continuous choice of time has been made. These are exact common-metric tests. Applying the numbers to a finite-error candidate would require a quantitative estimate for its metric and curvature errors through the Codazzi equation.
