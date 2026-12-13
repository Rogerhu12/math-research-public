# Rank-one relative shape change on a closed \(C^{1,1}\) surface forces a single rigid motion

Let \(X,Y:M\to\mathbb R^3\) be \(C^{1,1}\) isometric embeddings of the same compact connected oriented closed surface with the same marked metric. Take both normals from the material orientation. If
\[
                       \det(S_Y-S_X)=0\quad\text{a.e. on }M,
\]
then \(Y=OX+b\) pointwise for one \(O\in SO(3)\) and translation \(b\). This holds at any genus and does not require positive Gaussian curvature or a path joining the two maps. Applying a fixed reflection first gives the version with the opposite normal convention.

There is a local-to-global annular consequence. Suppose two isometric embeddings of an annulus have relative rotations whose values on the two boundary components are separated by a real linear observation of the rotation matrix. The difference of their two shape operators must have rank two on a set of positive area **in the annulus**. In particular this holds for an exact return with the [two opposite nearly planar quarter-turn boundary frames](R940-a-true-initial-closed-metric-passes-all-hard-pair-distance-tests-with-over-eighty-percent-of-the-Airy-sphere.md), even as the two hard boundary loops in the rotation group each shrink to a point.

## The translation of the relative frame

Let \(R(p)\in SO(3)\) be the rotor that maps \(dX\) to \(dY\) on the marked tangent plane and also matches the two normals. The map \(A=(R,b)\), \(b=Y-RX\), is Lipschitz. In any material coordinate chart,
\[
                         db=-dR\,X,\qquad
                  \operatorname{rank}dA=\operatorname{rank}dR
                            =\operatorname{rank}(S_Y-S_X)\quad\text{a.e.}
\]
For the last equality differentiate \(R\,dX=dY\) using the common Levi-Civita connection. The angular vector of \(dR(v)R^{-1}\) is tangent to the last surface and, up to sign, is the quarter turn of \(dY((S_Y-S_X)v)\). These identities use only weak first derivatives of Lipschitz frames. A nonzero derivative matrix of \(R\) in a single material direction has rank two as a three-by-three matrix: after rotation it is a nonzero skew matrix.

Assume \(dR\) has rank at most one almost everywhere. If \(R\) varies, choose a linear scalar \(h=h(R)\) taking two different values. In the annulus choose the stated separating linear observation. The next argument uses level curves of \(h\) and the actual translations \(b\).

## An entire level loop has a common relative rigid motion

For almost every intermediate \(t\), the sublevel set has finite perimeter. On the closed surface its boundary is a nonzero integral one-cycle, since both the sublevel and the superlevel contain a nonempty open set and \(M\) is connected. Decompose this cycle into simple Lipschitz closed loops with additive mass. The loops lie on the level \(h=t\) by continuity. In the annulus take \(t\) strictly between the two boundary ranges, and, if necessary, negate \(h\) so the sublevel includes the first boundary. The interior level cycle represents the nonzero boundary-circle class in the annulus. At least one loop in its decomposition has nonzero winding; this follows also by pairing with a closed angular one-form. The decomposition into loops is the degree-one case of the integral-current decomposition theorem, with zero boundary mass. [Bonicatto, Del Nin and Pasqualetto, *Decomposition of integral metric currents*](https://doi.org/10.1016/j.jfa.2021.109378)

The scalar coarea formula removes from almost every such level its length on which the full differentiability identities fail, and its length where \(dh=0\). Along a Lipschitz loop of the decomposition at almost every arclength point, its tangent lies in \(\ker dh\). Since \(dh\) is an observation of \(dA\) and \(\operatorname{rank}dA\le1\), the tangent lies in \(\ker dA\) too. Hence \(A\) is constant along the whole loop, including the exceptional points by absolute continuity. Call this value \(A_\Gamma\).

The derivative across the loop also has a common coefficient. Here it is important that the loop may go through many pieces where the same rigid motion occurs. In countably many material coordinate rectangles take a countable collection of line segments with a fixed rational horizontal or vertical coordinate and rational endpoints in the other coordinate. Every nonconstant loop meets one of these segments: on a subarc in some rectangle at least one coordinate varies over a nondegenerate interval. For an annulus and a nonzero-winding loop, one may instead use any fixed smooth arc between the two boundary components.

For each chosen segment \(\sigma\), \(h\circ\sigma\) is Lipschitz. The image of its nondifferentiability and zero-derivative sets has Lebesgue measure zero, by the one-dimensional area formula. Split the remaining domain into countably many sets on which \(h\circ\sigma\) is bi-Lipschitz. For example group points by sign and positive lower derivative bound and by a common radius on which difference quotients at that point satisfy half the bound, then partition into intervals shorter than that radius. On each inverse graph the vector \(A\circ\sigma\) is a Lipschitz function \(A_j(t)\). Extend its coordinates as Lipschitz functions to the real line. For almost every \(t\), **each** loop just constructed has \(A_\Gamma=A_j(t)\) for some \(j\). The same \(j\) now works on the entire individual loop.

Consider the fixed measurable sets \(E_j=\{p:A(p)=A_j(h(p))\}\). Two differentiable functions which agree on a set have the same derivative at almost every point of the set. Scalar coarea, the Lipschitz chain rule, and countability therefore give, on length-almost every point of \(E_j\cap\{h=t\}\) for almost every \(t\),
\[
                       dR=R'_j(t)\,dh,\qquad db=b'_j(t)\,dh,\qquad dh\ne0 .
\]
One can first discard the one-dimensional exceptional values at which some \(A_j\) lacks a derivative. On a loop with \(A_\Gamma=A_j(t)\) these identities and \(db=-dR\,X\) force
\[
                             R'_j(t)X(p)=-b'_j(t).
\]
The matrix \(R'_j(t)\) is nonzero, since applying the scalar observation to it gives one. It is a tangent matrix to \(SO(3)\), by evaluation of the identity for \(dR\) on any vector with \(dh(v)=1\). It therefore has rank two. This single affine equation puts the entire spatial loop, by continuity, in one straight line. An embedded simple closed curve cannot lie in a line. This contradiction makes \(R\) constant on the closed surface, and then \(db=0\). On the annulus it contradicts the assumed separation of its two boundary ranges.

## Compact families

In a \(C^1\)-compact family of such exact pairs with uniform material \(C^{1,1}\) bounds and uniformly regular embeddings in the closure, a fixed positive separation from all label-preserving rigid motions forces a common positive lower bound on \(\int_M|\det(S_Y-S_X)|\,dA\). On an annulus a uniform positive endpoint separation by the same scalar observation suffices instead. To see this, take a convergent subsequence. The relative frames converge uniformly and are uniformly Lipschitz. Every two-by-two first-derivative minor converges distributionally in a chart via \(dR_i\wedge dR_j=d(R_i\,dR_j)\), since \(R_i\) converges uniformly and \(dR_j\) weak-star. The rotation-area Jacobian is \(|\det(S_Y-S_X)|\) in the angle metric. If its integral tends to zero, all two-minors vanish in the limit, contradicting the result above. Fixed regular marked metric together with a uniform reach bound gives the required local second-derivative bounds by Gauss–Weingarten; one still needs the indicated compact, embedded closure or an independent compactness argument. The compactness lower bound does not assign a magnitude directly to a single boundary angle.