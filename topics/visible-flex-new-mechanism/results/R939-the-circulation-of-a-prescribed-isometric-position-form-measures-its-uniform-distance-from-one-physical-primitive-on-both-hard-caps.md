# A uniform position potential for a prescribed isometric coframe with two fixed caps

Let \(M\) be a compact connected smooth material surface, possibly with boundary, with one continuous positive metric \(g\). Let \(H\) be a nonempty compact subset, which in the application contains closed subcollars inside both actual hard caps. For a continuous real one-form \(\alpha\), define
\[
 c(\alpha;H)=\sup_\gamma \frac{|\int_\gamma\alpha|}{\operatorname{length}_g(\gamma)}.
\]
The supremum runs over all nonconstant piecewise smooth closed curves anywhere in \(M\), and over all nonconstant piecewise smooth paths whose endpoints both belong to \(H\). In particular the latter may join different hard caps or different points on the same cap. Self-intersections and all homotopy types are allowed. Curves in \(H\) also count. The norm of a covector below is its \(g\)-dual norm.

Then \(c\) equals the least number \(a\) for which an anchored Lipschitz potential \(v\) exists with \(v|_H=0\) and \(|dv-\alpha|\le a\) almost everywhere. Equivalently \(v(y)-v(x)\le \int_\gamma(\alpha+a\,ds_g)\) for every oriented rectifiable path from \(x\) to \(y\). The latter form of the inequality applies directly to exceptional curves as well. To see that the a.e. differential inequality implies it, work in a small smooth coordinate ball on which the metric and \(\alpha\) differ by at most a chosen tolerance from their center values. Subtract the corresponding linear potential for that center covector. The remaining Lipschitz function, whose a.e. gradient has the resulting uniform dual bound, has that Lipschitz bound on every straight segment inside a smaller coordinate ball. Cover any piecewise smooth path by such balls and let the tolerance and mesh tend to zero. This proves the path inequality; density of piecewise smooth paths also gives the rectifiable version. Integrating around the stated paths forces \(a\ge c\).

Conversely if \(a\ge c\), every closed curve and every hard-to-hard path has nonnegative cost \(\int(\alpha+a\,ds_g)\). Define
\[
 v(x)=\inf\left\{\int_\gamma(\alpha+a\,ds_g):\gamma(0)\in H,\ \gamma(1)=x\right\}.
\]
It is finite, since any fixed return path from \(x\) to \(H\) bounds all the candidate costs below. The zero path and the hard-to-hard tests give \(v=0\) on \(H\). Concatenation gives the oriented path inequality and reversal bounds the other sign. Thus \(v\) is locally Lipschitz, and at differentiability points testing short segments proves the asserted dual bound. This is the usual path-potential argument with cost linear in a one-form plus material arclength.

Now take a genuine reference immersion \(X_0\) inducing \(g\), and another regular map \(Y\) that already induces \(g\) on both open hard pieces. Let \(R\) be a proposed continuous proper rotation field, single-valued on the full domain, which agrees with the relative tangent-and-normal rotation on those pieces. Apply the scalar result to the three Cartesian components of
\[
 \alpha=R\,dX_0-dY .
\]
For \(c_j=c(\alpha^j;H)\), one anchored vector \(v=(v_1,v_2,v_3)\) gives a Lipschitz map \(Z=Y+v\) agreeing with \(Y\) on \(H\), and
\[
 \|dZ-R\,dX_0\|_{g\to\mathbb R^3}\le \eta=(c_1^2+c_2^2+c_3^2)^{1/2}\quad\text{a.e.}
\]
Each \(c_j\) is necessary for that component. The Euclidean sum is a sufficient bound for the full operator. It follows that the relative Gram error is bounded by \(2\eta+\eta^2\). A rigid rotation of the three measurement axes preserves the physical question and can change this sufficient estimate. Conversely a genuine smooth candidate \(Z=Y\) on the hard pieces, with relative Gram eigenvalues in \([1-\epsilon,1+\epsilon]\), supplies a single-valued proper tangent polar rotation \(R_Z\) for which every scalar path bound is at most \(1-\sqrt{1-\epsilon}\), by the two singular values of \(dZ\) in the reference orthonormal frame. Thus a large circulation for one prescribed \(R\) is an obstruction to using that particular coframe, not an obstruction after all rotations are freed. [The periodic rotation construction and its two cap sleeves](R939-the-two-material-frame-connections-and-one-radial-curvature-moment-control-a-developed-surface-on-the-fixed-spindle-metric.md)

With strict metric slack one can realize the sufficient bound to within any positive additive tolerance by a smooth potential on the free region, vanishing on smaller hard open pieces whose closures lie in the interior of \(H\). For clarity, mollify the Lipschitz potential in finitely many local charts. On each sufficiently small chart the gradient constraint, a translated convex ball, changes only by a chosen error by uniform continuity. The differential of a partition-of-unity mixture of the local approximants contains terms \(d\chi_i(v_i-v)\) that tend uniformly to zero. On a smaller hard region the original potential and all nearby local mollifications are identically zero. Thus no new join is needed there. One may work on the closed surface including both hard caps; a boundary version uses charts after extension across any rigid hard boundary collar. For continuous time dependence of the material data on a compact interval and a uniform strict slack, choose finitely many such smooth potentials for overlapping time intervals; continuity of the forms implies the same differential bounds there up to an arbitrarily small additive error. A time partition of unity produces a single continuous family with smooth spatial corrections and fixed smaller caps. A \(C^2\) given \(Y\) retains \(C^2\) regularity. Immersion follows from a strict operator error below one. Embeddedness, curvature, reach and the required endpoint motions still need separate verification for the actual maps. If the error levels can be driven to zero with a common fixed \(g\), varying \(R\) between trials is allowed; existence of such a sequence is an additional requirement.

On a finite graph, use the actual prescribed edge integrals \(\alpha_e\), reverse them on reversed edges, and choose positive edge lengths \(l_e\). Contract all hard vertices to a single vertex, retaining loop edges. For a scalar measurement the exact finite counterpart is the linear program
\[
 \min_{v|_H=0,\ t\ge0}t\quad\text{subject to}\quad
 |v_j-v_i-\alpha_{ij}|\le t\,l_{ij}.
\]
The same path proof makes its optimum the largest absolute circulation divided by total length on the contracted graph. The dual is a signed edge flow with zero divergence at each free vertex and weighted absolute mass at most one. Edges limited to nearest radial and angular neighbors generally miss other curves; a finite calculation supplies a finite graph result. Certified continuum conclusions require the complete path bounds or a separate cover, derivative control and interpolation argument. The three graph potentials need not be the restrictions of a smooth physical deformation with the required bending budget. Such a deformation should be fitted and its own actual derivatives, curvature, rolling and endpoints read again.

## A vector-valued criterion without a choice of Cartesian axes

For the smooth marked reference and hard collars above set \(\alpha=R\,dX_0-dY\), and let \(H\) be their union. Equip continuous sections of \(\operatorname{Hom}(TM,\mathbb R^3)\) with the uniform operator norm from \(g\). Then
\[
 \inf_{\substack{V\in C^2(M;\mathbb R^3)\\V|_H=0}}
       \|dV-\alpha\|_{\infty,\mathrm{op}}
 =
 \sup_{\substack{\|T\|_{*,\mathrm{TV}}\le1\\
       \langle T,dV\rangle=0\ (V|_H=0)}}\langle T,\alpha\rangle .       \tag{4}
\]
Here \(T\) is a tensor-valued finite Radon measure with total mass measured in the nuclear norm dual to the operator norm in each fiber. The annihilation condition is relative to the actual admissible gradients, including variations reaching both components of \(H\). Take the closure of their linear span in the continuous-section norm. Hahn–Banach gives the distance to that closed subspace as the norm-one annihilator supremum. The Riesz representation for vector-bundle sections on compact \(M\) identifies this annihilator with the displayed measures and norm. Taking the closure leaves the infimum unchanged. A strict upper threshold admits a genuine \(C^2\) test map by the definition of infimum. The second derivatives of such test maps can grow without bound.

On a finite anchored graph use the incidence divided by edge length, \(D\), with the anchored node variables fixed. The corresponding primal is \(\min_V\max_e |(DV)_e-a_e|_{\mathbb R^3}\). Its dual maximizes \(\sum_e b_e\cdot a_e\) subject to \(\sum_e|b_e|\le1\) and \(D_{\rm free}^{\mathsf T}b=0\) in each coordinate. The finite-dimensional distance formula proves strong duality, and both optima are attained. This gives an axis-independent network test. The maximum of the three scalar optima in the preceding section is a lower bound and their Euclidean norm an upper bound. Adding the endpoint differences of any physical correction vanishing on \(H\) changes neither the dual constraints nor any circulation value. For \(R_\sigma=\exp(\sigma[w]_\times)R\), the directional change of a fixed smooth test stress pairs it with \(w\times R\,dX_0\). A maximizer at a fixed field gives an active supporting functional on the space of forms, even when the maximizing stress is not unique.

## Convex tests for a genuine position with the required global tube

Let \(X_0\) be a closed \(C^2\) reference immersion of a connected oriented surface, \(g=X_0^*g_{\mathbb R^3}\), and let \(R\) be a prescribed rotation field. Fix \(0\le\eta<1\), \(r>0\), \(0<B\le1/r\), and define
\[
 L(B,r)=\frac{2\pi-2\arcsin(Br)}{B}.
\]
For ordered pairs with \(d_g(x,y)\ge L(B,r)/(1+\eta)\) prescribe unit spatial directions \(n_{xy}\). Consider the following constraints on one \(C^2\) position \(Z\) satisfying the prescribed cap registration:
\[
 \|dZ-RdX_0\|_{\infty,\mathrm{op}}\le\eta,\qquad
 |(\nabla^g dZ)(v,v)|\le B(1-\eta)^2 \quad (|v|_g=1),
 \qquad n_{xy}\cdot(Z(y)-Z(x))\ge2r.                                \tag{5}
\]
For these fixed fields each condition is convex in \(Z\) and its derivatives. Conditions (5) imply that \(Z\) is an embedding of reach at least \(r\) and that its induced metric lies between \((1-\eta)^2g\) and \((1+\eta)^2g\). The same conclusion applies to each member of a jointly \(C^2\)-continuous family that satisfies (5) with the same \(g,r,\eta,B\).

Indeed the first inequality controls both singular values and gives immersion. Subtracting the \(g\)-connection from the world second derivative changes only the actual tangential component. Dividing the normal acceleration by the true squared speed gives \(\max|\kappa_i|\le B\). On the compact abstract surface with the induced length metric take a shortest unit-speed geodesic from \(x\) to \(y\), of length \(s\le(1+\eta)d_g(x,y)\). Its spatial acceleration has norm at most \(B\). At \(C^2\) immersion regularity the induced metric is \(C^1\); a minimizing curve in a regular chart satisfies the Euler–Lagrange equation, has continuous acceleration, and therefore has the stated bound. Write \(\gamma\) for its spatial curve and \(C=\gamma(0)\pm rN(0)\). For \(f=(|\gamma-C|^2-r^2)/2\) one has \(f(0)=f'(0)=0\) and
\[
  f''+B^2 f\ \ge\ \tfrac12(1-B^2r^2).
\]
This follows from \(f''\ge1-B|\gamma-C|\) and completing the square. The sine kernel is nonnegative through \(s=\pi/B\). For \(\pi/B\le s\le L(B,r)\) the chord length is at least \(2\sin(Bs/2)/B\ge2r\) by projection onto the middle tangent. The middle-tangent estimate also makes every chord with \(0<s\le\pi/B\) strictly positive. For pairs beyond the fixed \(g\)-distance threshold, the last gate of (5) gives chord length at least \(2r\). These alternatives imply global injectivity and exclude every other point from both open radius-\(r\) normal balls at every point. Compactness gives an embedding and the two-point reach formula gives reach at least \(r\).

There is an exact converse at \(\eta=0,\ B=1/r\). Every genuine isometric embedding with reach at least \(r\) supplies the rotation taking its initial oriented tangent frame to its present frame. Its material covariant accelerations are precisely its second fundamental form and have norm at most \(1/r\). For \(d_g(x,y)\ge\pi r\), the tube intrinsic-distance estimate gives \(|Z(x)-Z(y)|\ge2r\): a chord shorter than \(2r\) would yield distance at most \(2r\arcsin(|Z(x)-Z(y)|/(2r))<\pi r\). Use that actual chord direction for \(n_{xy}\). Thus taking the union of these convex feasibility problems over the unknown rotations and separating directions loses no exact isometric thick embedding. Requiring a bound on the full material Hessian at positive tolerance is a sufficient restriction and may exclude approximate maps with rapidly varying tangential accelerations. Searching these unknown fields, ensuring a single full-time metric and controlling all pairs remain substantive parts of the construction.
