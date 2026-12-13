# Arbitrarily many narrow rigid framed rings cannot amplify a one-ppm motion into the required large displacement

Consider two-dimensional material joining successive closed rigid curves on a thick moving shell. Each specified curve carries its surface normal. The curves may tilt and translate in independently chosen ways at each pose, and their intervening material need not have planar sections or any symmetry. If the very narrow successive interfaces all have two well-spread marked diameters, their rigid motions cannot be concatenated to produce a macroscopic change merely by increasing the number of interfaces.

Normalize with the common lower bound \(R\) for the closed physical surfaces' reach. Initial and current intrinsic lengths differ by factors in \([\lambda^{-1},\lambda]\), with \(\lambda^2\le1.0000021\); a common one-ppm squared metric guarantees this. At a rigid curve \(C\) assume its initial space curvature is at most \(1/(1.8R)\) and retain enough length to walk the short distances used below. Let \(q\) be reached by an initially minimizing surface geodesic leaving \(p\in C\) orthogonally into the designated side, of length \(0<l\le .05R\). Normalize the current pose by the curve's proper rigid motion, restoring \(C\) and its assigned surface normals. Then at **every** pose of the continuous motion
\[
             |X_t(q)-X_0(q)| \ \le\ l\left(.00001+1.10\,l/R\right).          \tag{1}
\]
Only the rigid curve itself and its normals have been required. A rigid collar of positive width at \(p\) is unnecessary.

## Three marked points and the assigned normal

For any pair at initial intrinsic distance \(d\le 2l\), the change of its squared ambient chord is at most
\[
                  E(d)=.0000021\,d^2+d^4/(12R^2).
\]
In either pose the ambient chord is at most its intrinsic distance; the two-sided tube gives the lower chord \(2R\sin(d_t/(2R))\) on these short distances. This also follows by the tangent comparison along a minimizing geodesic of space curvature at most \(1/R\). Use \(\sin^2x\ge x^2-x^4/3\), the ratio bounds, and compare the upper of either pose to the lower of the other.

Set \(x=l/R\), \(\Delta_i=X_i(q)-X_i(p)\), and \(D=\Delta_t-\Delta_0\) after restoring the curve. Let \(T,N\) be the unit curve tangent and surface normal at \(p\), and \(W\) the initial unit direction of the orthogonal geodesic. Along the rigid curve walk arclength \(l\) from \(p\) to \(p'\), and write \(u=(p'-p)/|p'-p|\). The curvature bound gives \(|p'-p|/l\ge1-x^2/(24\cdot1.8^2)\), by the short-arc chord comparison, and \(|T-u|\le .28x\) by integration of the turning tangent and normalization of the chord. The squared chords from \(q\) to \(p,p'\) therefore give
\[
 |D\cdot T|/l\le .0000053+.709x^2+.28x\,|D|/l .
\]
Both surface normals at \(p\) are \(N\) in the restored frame. The two normal ball inequalities give \(|D\cdot N|/l\le(1+\lambda^2)x/2\).

For completeness, \(|\Delta_0\cdot T|/l\le x/2\) follows by integrating the initial space acceleration from the perpendicular starting direction. The crude bound \(|D|/l\le1+\lambda\) in the displayed estimate gives \(|\Delta_i\cdot T|/l\le1.10x+.0000054\) for both poses. Similarly \(|\Delta_i\cdot N|/l\le.500002x\), and \(|\Delta_i|^2/l^2\ge1-.0000021-x^2/12\). It follows that
\[
  |\Delta_i\cdot W|/l\ge \sqrt{1-.0000027-1.544x^2}>.998 .
\]
At the initial pose this component is positive by the initially forward tangent. It remains positive by continuity of the motion and the rigid alignment. Its upper bound is \(\lambda\), so the difference of the two forward components is at most \(l(.000004+.78x^2)\). Summing all three component bounds gives
\[
 (1-.28x)|D|/l
 \le .0000093+1.000002x+1.489x^2 .
\]
For \(0\le x\le.05\) this implies (1).

## Propagation across a chain

Let \(B_i(t)\) map the initial \(i\)-th rigid framed curve to its current position. Suppose the next one has two pairs of opposite labels at the same center with perpendicular initial half-chords of common length at least \(a\). Each of these four labels must be accessible by an initial orthogonal minimizing geodesic from the preceding curve of length at most \(l_i\le .05R\). Write \(\delta_i=l_i(.00001+1.10l_i/R)\). Equation (1) bounds the discrepancy between \(B_i\) and \(B_{i+1}\) at all four labels by \(\delta_i\), and at their average center by the same amount. The linear parts' difference on each of the two orthonormal marked axes is at most \(\delta_i/a\). The operator norm on all of three-space is at most \(\sqrt2\delta_i/a\): a difference of two proper rotations attains its norm on every unit vector perpendicular to their relative rotation axis, and this plane meets the marked plane in a line. Every original surface point is within \(D_0\) of the average center, since it is a convex combination of original points. Consequently the world discrepancy of these two rigid motions anywhere on the initial surface is at most \((1+\sqrt2D_0/a)\delta_i\).

With \(L=\sum_i l_i\) and \(h=\max_i l_i\), telescoping the rigid motions and taking one final step to any material point within such an orthogonal geodesic from a rigid curve gives the bound
\[
 \frac{\delta_{\rm mat}}{D_0}\le
  \left[\left(\frac1{D_0}+\frac{\sqrt2}{a}\right)L+\frac{h}{D_0}\right]
                         (.00001+1.10h/R).                              \tag{2}
\]
Here all remaining material is required either to follow one of these rigid motions, or to be reached in one last step of length at most \(h\) as specified. For comparing just the endpoint rigid motions that last condition and last term are unnecessary. Intermediate rigid alignments are not compounded as multiplicative distortion losses.

As a specific design scale relevant to the [long physical two-disk return](R940-a-true-initial-closed-metric-passes-all-hard-pair-distance-tests-with-over-eighty-percent-of-the-Airy-sphere.md), take \(D_0\ge9.3R,\ a\ge1.8R,\ L\le5.61R,\ h\le.05R\). Formula (2) is smaller than .277. The rotational reference annulus of that construction has meridian length below 5.61, large circular sections of radius greater than 1.8, and \(D_0>9.3\) in units \(R=1\). Imposing a mesh of rigid broad framed circles of this kind throughout a return of those dimensions cannot account for its opposite macroscopic disk motion, for any mesh cardinality. The actual open construction allows the intervening sections and their normals to change, and it needs that freedom unless some geometrically substantial module is left unpartitioned.
