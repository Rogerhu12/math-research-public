# A linear rotation-matrix certificate on the original fixed target, with a sharp spherical curl repair

A prescribed positive material metric \(W\) need not be the metric of the initial physical sphere. One can still encode the all-direction accuracy requirement by pointwise \(4\times4\) positive matrices and linear closure of a spatial one-form. The orientation used to guide the convex solve is a field on the actual material sphere and can vary through arbitrarily large rotations throughout the movie.

For the [154-ppm closed sphere](R940-the-entire-sixty-four-piece-path-at-154-ppm-by-a-degree-nine-time-test.md), an exact lift of its known differentials exists at the old tolerance on its own static \(W\). With the orientation fixed at a candidate polar frame, the matrix mass allowed outside the dominant quaternion line must fall from about 77 ppm to about half a ppm to certify the requested 1 ppm. This is a sufficient convex feasibility problem on the same prescribed target, not a new numerical bound for the old sphere.

## Frames on a non-realized target

Take any regular reference embedding \(X\) of the oriented material surface and let
\[
 E=dX\,\big(G_X^{-1}[(1+e)W]\big)^{1/2}.
\]
The positive square root is taken in \(G_X\). Thus \(E^TE=(1+e)W\); the \(\mathbb R^3\)-valued one-form \(E\) can be nonclosed. For \(Q\succeq0,\ \operatorname{tr}Q=1\) define \({\cal R}(Q)\) linearly by polarization of the ordinary unit quaternion rotation: \({\cal R}(qq^T)v=qv\bar q\) on imaginary quaternions. Equivalently if \(q=(q_0,w)\), the elementary formula is \((q_0^2-|w|^2)v+2w(w\cdot v)+2q_0w\times v\), linear in the entries of \(qq^T\). Its entire range is the convex hull of proper rotations; this is the dimension-three case of [Saunderson, Parrilo and Willsky](https://arxiv.org/abs/1403.4914).

Let \(P\) be a prescribed unit-trace rank-one quaternion projector, and impose
\[
 Q\succeq0,\qquad \operatorname{tr}Q=1,\qquad
 \operatorname{tr}(PQ)\ge1-\tau,\qquad
 dY={\cal R}(Q)E,\qquad
 \tau=\tfrac12\big(1-\sqrt{(1-e)/(1+e)}\big).                        \tag{1}
\]
With prescribed \(P,W\), all constraints are convex in \(Q,Y\); the equalities involving the actual material and time parameters are linear. A field \(P\) is enough, so no global signs for its unit quaternions have to be chosen. One may replace the last equality by closure, and on positive genus also zero periods, then integrate with an anchor. Specified world positions and differences of hard marked positions are linear constraints on \(Y\). On the sphere there are no period conditions.

Indeed \(m=\lambda_{\max}(Q)\ge1-\tau\). The rotation matrix average is \(mR+(1-m)B\) with \(R\) a rotation and \(\|B\|\le1\). It has operator norm at most one and least singular value at least \(2m-1\). Restricting to the material tangent plane and using \(E^TE\) proves \((1-e)W\le G_Y\le(1+e)W\) in all directions.

## Optimal rank-one mass and the converse

For a regular \(Y\) in the stated metric window take its partial differential \(dY E^{-1}\) from the two-plane \(E(TM)\). Its singular values satisfy \(1\ge s_1\ge s_2\ge\sqrt{(1-e)/(1+e)}\). Extend its polar isometry to a proper rotation \(R\) by matching the oriented normals. In the source principal frame the differential sends the two tangent coordinates by factors \(s_1,s_2\) and then by \(R\).

Use three rotations with the indicated probabilities:
\[
 \begin{array}{c|ccc}
 &R & R\text{ after a half-turn about the first material axis}
     & R\text{ after a half-turn about the material normal}\\ \hline
 {\rm weight} &(1+s_2)/2 &(s_1-s_2)/2 &(1-s_1)/2 .
 \end{array}
\]
Their average on the tangent plane is exactly the given differential. The quaternion lines of the three rotations are mutually orthogonal, so their weighted projector \(Q\) has largest eigenvalue precisely \((1+s_2)/2\) with projector the polar \(P\). This is the largest mass possible in any linear rotation average representing the same tangent differential, by the least-singular-value inequality above. Where the two singular values coincide the principal-axis term has zero weight. The weighted term is continuous across a crossing; in a tangent frame its axis projector times \(s_1-s_2\) is the positive stretch matrix minus \(s_2 I\). Thus a continuous input gives continuous lifted matrices, also across eigenvalue crossings. Conversely (1) for some guiding projectors characterizes the metric window for regular differentials. Fixing an inaccurate guide can of course exclude an otherwise attainable solution. Physical embedding, macros and the global tube still require their checks on the reconstructed \(Y\).

For \(e=.000154\) the admissible \(\tau\) is between .00007699 and .00007700. For \(e=.000001\) it is between .0000004999997 and .0000005. The existing known movie supplies a guide and an exact lift at the first value. It does not provide a feasible point at the second.

## Exact repair for a small spherical closure residual

On the round unit material sphere let \(\alpha={\cal R}(Q)E\), and express \(d\alpha=F\,dA_{\rm rd}\) componentwise in fixed world coordinates. For smooth inputs each component of \(F\) has mean zero. Solve \(d(*du)=F\,dA_{\rm rd}\) with mean zero and put \(dY=\alpha-*du\). This is a globally exact one-form. For every unit tangent vector \(v\), every component of the directional Green gradient has signed kernel proportional to \(\cot(\theta/2)\cos\phi\) in polar coordinates around the evaluation point. In particular
\[
  \int_{\mathbb S^2} |\partial_v G|\,dA
      =\frac1{4\pi}\int_0^{2\pi}|\cos\phi|\,d\phi
                  \int_0^\pi(1+\cos\theta)\,d\theta=1 .
\]
Taking the Euclidean norm after integrating the **vector** \(F\) gives \(\|dY-\alpha\|_{\rm op,rd}\le\|F\|_\infty\). The directional constant is sharp, using smooth mean-zero approximations to the sign of the kernel, times a fixed world unit vector. With \(c_*=\inf_{|v|_{\rm rd}=1}|Ev|\), set \(\eta=\|F\|_\infty/c_*\). The resulting singular values relative to \(E\) lie between \(l=1-2\tau-\eta\) and \(u=1+\eta\). When \(l>0\), a uniform centering relative to \(E^TE\) gives squared-metric error \((u^2-l^2)/(u^2+l^2)\) with target \((u^2+l^2)E^TE/2\); for a fixed final target one can incorporate that centering into the chosen scalar size of \(E\). The correction is global and may change hard values, which require their own comparison unless exact closure and exact hard data were imposed from the outset. This curl estimate controls the first differential, not by itself the second fundamental form or distant normal pairs.

## A whole-motion check on the paired-cylinder sphere

For the [actual paired cylinders](R940-both-marked-coordinate-line-elements-three-physical-moments-and-the-annular-modulus-are-constant-in-one-large-thick-sphere-motion.md), the two eigenaxes \(ds\pm a\,d\theta\) are fixed throughout. There the best possible whole-movie, all-material error on the prescribed labels is
\[
 e_*=\frac{\sin(.49)+\sqrt{1-(2\cos(.49)-1)^2}}
                 {2-\sqrt{1-(2\cos(.49)-1)^2}+\sin(.49)}
            \in(.61058,.61060).
\]
For a fixed amplitude \(A\), put \(p=\sin A,\ q=\sqrt{1-(2\cos A-1)^2}\). On the first sheet \(\sin\alpha_1\in[-p,q]\); its lower endpoint occurs at the initial time. The value \(q\) occurs when \(\alpha_2=0\), i.e. \(\gamma=\tfrac12\arccos(2\cos A-1)\). It occurs on the \(A=.49\) plateau before the established terminal \(h_*>.93\). The second sheet lies in the reflected range \([-q,p]\). Indeed \(\alpha_1\ge\gamma\ge-A,\ \alpha_2\le\gamma\le A\), and both cosines are \(\ge2\cos A-1\). A static target with unit normalized diagonals and mixed entry \((q-p)/2\) on the first sheet, its negative on the second, centers both eigenvalue intervals. Each interval for \(A\le.49\) lies within the corresponding worst interval at .49; equivalently \((q+p)/(2-q+p)\) is increasing in both \(p,q\in[0,1)\). The worst eigenvalue gives the displayed error, and the two actual attained extremes at .49 force that lower bound for every target, even allowing off-diagonal terms in the eigenbasis. The static target is smooth when \(A\) vanishes because \(q=2\sqrt{\cos A(1-\cos A)}\) has a smooth one-sided expansion for nonnegative smooth \(A\). On the rigid parts retain the true material metric. Equations (1) thus apply to a verified full large motion at its exact directionwise optimum.
