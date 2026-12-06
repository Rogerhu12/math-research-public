# A short separating collar cannot be completed between two distant hard pieces under the required normal radius

The first certified side collar with circle radius \(a=.4721\) and normal tilt \(\gamma=.8\) cannot be the proposed separator of any complete \(C^2\) embedded surface containing the original upper and lower hard pieces and satisfying the required reach. This statement does not assume a rotational intrinsic metric. Its open collar rolling-ball, diameter and reflected-chord certificates remain valid; the obstruction concerns completing that collar as a separator.

## A general short-loop criterion

Let \(M\subset\mathbb R^3\) be a closed connected smooth embedded surface with \(|\kappa_i|\le 1/r\). Let a simple circle \(\Gamma(u)=C+aU(u)\), \(0\le u\le2\pi\), separate two material points \(P,Y\) on \(M\), where \(U\) is a unit circle in the plane orthogonal to a unit vector \(e\), and \(e\cdot C=c\). Suppose its actual unit normal is
\[
 N(u)=\cos\gamma\,U(u)+\sin\gamma\,e,\qquad 0<\gamma<\pi/2.
\]
There is no such surface if some \(0<t<\pi r\) satisfies
\[
 L(s):=a\cos(s/r)-r\sin\gamma\sin(s/r)>0
       \quad(0\le s\le t),
\tag{1}
\]
\[
 U_*(t):=a\cosh(t/r)-r\sin\gamma\sinh(t/r)<r,
\tag{2}
\]
and
\[
 c-t-\max(e\cdot P,e\cdot Y)>\pi r.
\tag{3}
\]

The principal-curvature bound alone suffices in this theorem. Reach at least \(r\) implies that bound and is therefore a stronger admissibility requirement.

### Proof

Choose the unit conormal \(V=-\sin\gamma\,U+\cos\gamma\,e\). Extend each initial point by its intrinsic unit geodesic with initial velocity \(V\). Compactness gives this map \(X(s,u)\) for all relevant \(s\). Its perpendicular Jacobi field is
\[
 X_u=J(s,u)E(s,u),\qquad
 J(0,u)=a,\quad J_s(0,u)=-\sin\gamma,\quad
 J_{ss}+K(X(s,u))J=0.
\]
Here \(E\) is the parallel unit tangent to the initial circle. The Gauss equation gives \(-1/r^2\le K\le1/r^2\). Scalar comparison up to the first zero of \(J\) gives
\[
 L(s)\le J(s,u)\le U_*(s)
 :=a\cosh(s/r)-r\sin\gamma\sinh(s/r).
\tag{4}
\]
For completeness, the lower difference solves an inhomogeneous equation with the nonnegative kernel \(r\sin((s-v)/r)\) for \(s<\pi r\); the upper difference uses \(r\sinh((s-v)/r)\). The source terms are respectively \((1/r^2-K)J\) and \((1/r^2+K)J\). Condition (1) excludes a first zero, so (4) holds through \(t\). Thus the closed loop \(X(t,\cdot)\) has length less than \(2\pi r\). It need not remain simple.

A complete surface in Euclidean space with this extrinsic curvature bound has intrinsic injectivity radius at least \(\pi r\). This is the Euclidean specialization of Alexander–Bishop, Theorem 3 and Corollary 4(1), in [Gauss equation and injectivity radii for subspaces in spaces of curvature bounded above](https://arxiv.org/pdf/math/0511570). In the smooth closed case it also follows from the global injectivity-radius formula, the conjugate-radius comparison, and Fenchel's lower bound for the length of a closed geodesic whose Euclidean curvature is at most \(1/r\).

Fix any point \(p\) on \(X(t,\cdot)\). A loop of length \(\ell<2\pi r\) lies in the intrinsic ball centered at \(p\) of any radius \(\rho\) with \(\ell/2<\rho<\pi r\), by taking the shorter of its two arcs. This ball is a normal coordinate ball and is contractible there.

Every point \(X(s,u)\), \(s\le t\), has Euclidean distance at most \(s\) from \(\Gamma(u)\), hence \(e\cdot X(s,u)\ge c-t\). By (3), the original geodesic homotopy avoids \(P,Y\), and both punctures have intrinsic distance greater than \(\pi r\) from \(p\). The contraction within the normal coordinate ball therefore also avoids them. It contracts \(\Gamma\) in \(M\setminus\{P,Y\}\).

An embedded closed surface is orientable. A simple circle separating exactly these two punctures is nonzero in \(H_1(M\setminus\{P,Y\};\mathbb Z)\): the boundary of its side, with a small disk about its puncture removed, identifies its class with one puncture loop. This contradicts that contraction. \(\square\)

For the \(C^2\) use below, the prescribed circle has an open smooth conical collar. Approximate a hypothetical \(C^2\) embedding in \(C^2\) by smooth embeddings, preserving a smaller open neighborhood of that collar. Strict principal-curvature slack, strict inequalities (1)–(3), and separation of the two fixed marked points persist. Apply the smooth result to such an approximation. This avoids imposing a smooth geodesic-flow assertion directly on a merely \(C^1\) induced metric.

## Application to the first actual side collar

The literal data of the previously certified collar are
\[
 e=(\cos22^\circ\cos36^\circ,\ \cos22^\circ\sin36^\circ,\ \sin22^\circ),
 \quad c=2.678,\quad a=.4721,\quad\gamma=.8.
\]
Its open strip is \(C+(a+\sigma\sin\gamma)U-\sigma\cos\gamma\,e\), \(|\sigma|\le.01\), with the above normal; the initial conormal in the proof is the negative \(\sigma\) direction. The geodesics beyond that available strip would be supplied by any hypothetical closed completion.

Use the actual upper weak mark and the matching lower opening mark
\[
 P=(0,q-q^3/3,H-q^2),\qquad Y=(0,a_h,0),
 \quad q=.8352,\ H=2.0048,\ a_h=.9416.
\]
The two-hard-interior-ball result already forces the required radius \(D_0/10>.46351754736798\); see [the necessary-radius certificate](R940-two-interior-balls-in-the-initial-sphere-increase-the-required-radius-and-test-the-wide-goursat-disk-on-independent-material-points.md). In particular any admissible completion has \(|\kappa_i|<1/.463\), with strict slack. Set \(r=.463\) and \(t=.02\).

Elementary rational estimates suffice; no new sampled surface or floating-point feasibility claim is used. We have \(0<t/r<.044\), \(\cosh(t/r)<1.001\), \(\cos(t/r)>.999\), \(\sinh x\ge x\), \(\sin x\le x\), and
\[
 .8-.8^3/6<\sin .8<.8.
\]
These estimates follow from the alternating sine and cosine series and
\(\cosh x\le(1-x^2/2)^{-1}\) for \(|x|<.044\). Uniformly for \(0\le s\le t\),
\[
 L(s)>.4721(.999)-.02(.8)=.4556279>0,
\]
whereas
\[
 U_*(t)<.4721(1.001)-.02(.8-.8^3/6)
        =.4582787666\ldots <.459<.463.
\]
Also \(e_y<.546,\ e_z<.376\), so \(e\cdot P<.85\) and \(e\cdot Y<.52\). Consequently
\[
 c-t-\max(e\cdot P,e\cdot Y)>1.808
             >\pi(.463),
 \qquad \pi(.463)<1.456.
\]
All three hypotheses hold strictly. No completion preserving the two hard pieces can use this circle as their separating material collar while meeting the prescribed reach.

## A separate rotational-metric necessary inequality

For a metric \(ds^2+p(s)^2du^2\), suppose the displayed circle is an orbit with \(p=a\), \(|p'|=\sin\gamma\), and both endpoint orbit radii of the surrounding annulus exceed \(a\). Follow the direction in which \(p'=-\sin\gamma\) until its first minimum. Since \(K=-p''/p\ge-1/r^2\),
\[
 \left(p'^2-p^2/r^2\right)'
    =2p'(p''-p/r^2)\ge0
\]
on that decreasing segment. At the first minimum,
\[
 p_{\min}^2\le a^2-r^2\sin^2\gamma.
\]
The minimum orbit is an intrinsic closed geodesic; Fenchel and the principal-curvature bound give its length \(2\pi p_{\min}\ge2\pi r\). Hence
\[
                  a^2\ge r^2(1+\sin^2\gamma).
\tag{5}
\]
This last test requires the stated orbit structure; the short-loop theorem above does not.

## Consequences for continuing inputs

The four revised literal collars \((a,\gamma)=(.60,.65),(.63,.55),(.59,.45),(.62,.72)\) have separate full open-strip hard-ball and diameter certificates and satisfy (5), including their smallest strip radius. They are not ruled out by the argument used for the first collar. Their complete connecting surfaces and common metric remain to be constructed. See [the four changed receiving collars](R940-four-off-axis-conical-receiving-collars-satisfy-the-whole-hard-ball-and-diameter-budgets-and-lengthen-all-cross-material-chords.md).

This conclusion excludes one specific proposed separating collar. It does not establish a general obstruction to the topic, to the four larger collars, or to the new non-Enneper initial disks.
