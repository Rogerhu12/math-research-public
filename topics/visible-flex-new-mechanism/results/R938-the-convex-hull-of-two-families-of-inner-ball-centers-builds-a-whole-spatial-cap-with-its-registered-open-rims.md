# A convex cap with two prescribed open collars and a uniform rolling radius

Let two compact pieces of an oriented smooth surface have outward unit normal \(n\). On each of the pieces to be fixed, assume its Gauss map is a one-to-one positive chart extending to a larger open neighborhood. Use compact neighborhoods \(E_i\) in those larger Gauss charts and smaller open neighborhoods \(V_i\) with \(\overline{V_i}\subset\operatorname{int}E_i\). Write \(Y_i(n)\) for the given position, \(h_i(n)=n\cdot Y_i(n)\), and \(C_i(n)=Y_i(n)-r n\), where \(r>0\) is the desired interior ball radius. In these charts \(Y_i=h_i n+\nabla h_i\) and \(A_i=\nabla^2h_i+h_i I\) is the positive radius-of-curvature tensor. Spherical derivatives use the unit sphere.

Suppose the following conditions hold on the actual spatial pieces in their common pose.

1. \(A_i-rI\) is positive definite on a neighborhood of \(\overline{V_i}\).
2. At every \(n\) in a neighborhood of \(\overline{V_i}\), every retained center obeys
   \[
      n\cdot C_j(m)\le n\cdot C_i(n),\qquad m\in E_j.                 \tag{1}
   \]
   Self-comparisons include all of \(E_i\). One can verify strict separation away from the source diagonal and use a local radius margin on it. In a small geodesic ball, integrate \( (h_i-r)''+(h_i-r)\ge \gamma>0\) along the shorter great circle from \(m\) to \(n\). This gives a lower margin \(\gamma(1-\cos d(n,m))\) in (1).
3. For a two-rim annulus, the two desired fixed Gauss circles are disjoint simple curves and their orientations and prescribed collar identifications bound the intervening spherical annulus. One can retain an entire polar piece by including its full center set and by requiring (1) on the full portion to be fixed.

There is then a smooth strictly convex closed spatial surface whose prescribed open collars agree with the original positions, including the original material parameterization on smaller collars, and whose entire boundary has reach at least \(r\). Taking the annular part between the two curves gives a single compatibility-preserving world position. The assertion requires no prescription of the metric between them.

## Direct construction

Form the compact convex set \(C=\operatorname{conv}\bigcup_i C_i(E_i)\) in the original Euclidean coordinates. Define, on the full sphere,
\[
 h_*(n)=r+\max_{c\in C}n\cdot c .
\]
The body with this support is the parallel body \(C+r\overline B\). Condition (1), including the available center \(C_i(n)\), gives \(h_*=h_i\) on the prescribed larger neighborhoods. This is equality of functions on open sets. It determines the full position and its derivatives there.

For a smooth positive approximate identity on \(SO(3)\), average \(h_*(O n)\) against nearby rotations \(O\); call the result \(h_\eta\). The average of support functions is a support function. The constant term \(r\) persists, so \(\nabla^2h_\eta+h_\eta I\ge rI\). Where \(h_*\) agrees with \(h_i\) on an open neighborhood of a compact set, these smoothings converge to \(h_i\) with every available derivative there. Take disjoint cutoff functions \(\chi_i\) which equal one on the desired smaller collars and taper within neighborhoods where \(h_*=h_i\) and \(A_i-rI\) has a uniform positive margin. Set
\[
 h=h_\eta+\sum_i\chi_i(h_i-h_\eta).
\]
On the taper, the full \(C^2\) difference from \(h_i\) tends uniformly to zero. Off the taper the desired lower radius bound already holds. Hence a sufficiently small positive \(\eta\) gives \(\nabla^2h+hI\ge rI\) on all of \(S^2\). This argument retains arbitrarily prescribed smaller open collars and needs no differentiability of \(h_*\) at the joins of the two center families. With \(C^3\) hard support data and a smooth cutoff the resulting position is \(C^2\).

The support \(h-r\) is that of a convex compact set \(C'\). Indeed its degree-one homogeneous extension is convex: the tangential Hessian away from zero is \(|x|^{-1}(\nabla^2(h-r)+(h-r)I)\ge0\), and the line restrictions through the origin follow by limits of parallel lines. The smooth position \(Y(n)=hn+\nabla h\) has a positive definite differential and is the once-covered boundary of \(C'+r\overline B\). At each \(Y(n)\) there is an inside ball of radius \(r\) centered at \(Y(n)-rn\); the supporting tangent plane excludes intrusion into the outside ball. Every point with distance less than \(r\) has a unique foot. For an interior point on the normal from \(Y\) at distance \(t<r\), use the triangle inequality from its distance \(r-t\) to that interior center. A second equally near boundary point could only be the same point on the same ray. Exterior projection is unique by convexity. The whole closed body therefore pays both orders of every normal-ball comparison. If only its annulus is retained and it is glued to other pieces, new crossing and reversed pairs with those pieces must be paid on the actual closed union.

For an explicit starting field from finitely many sampled centers \(c_m\), the support
\[
 h_b(n)=r+b\log\Big(\sum_m e^{n\cdot c_m/b}\Big),\qquad b>0,
\]
has \(Y_b=\sum_m w_m c_m+(r+bH(w))n\), where \(w_m\) are the normalized exponentials and \(H(w)=-\sum_m w_m\log w_m\). Its radius tensor is \((r+bH(w))I+b^{-1}\operatorname{Cov}_w(c_m)|_{T_nS^2}\). This smooth field has the full radius floor even for a coarse finite center set. It approximates the maximum over these centers with scalar error at most \(b\log(\#m)\). The preceding open-collar construction uses the entire prescribed pieces and controls derivatives on their collars; a scalar error on a point sample does not establish the exact matching condition.

## Including an original negative rim in an auxiliary construction

Suppose the actual entrance has a positive outward circumferential curvature but its Gauss curvature is negative. Take a smooth embedded collar and a smooth spatial tube around its boundary curve, disjoint from the other hard piece. In the tube use a transverse coordinate \(v\) which vanishes on the curve, has \(dv(e)=0\), \(dv(T)=1\) on the surface, where \(e\) is the arclength tangent to the rim and \(T\) its oriented perpendicular surface tangent. Such coordinates follow by using the frame \(T,N\) in a tube around the embedded curve. Extend \(N\) by its value on the foot on this curve. For a constant \(A\), set
\[
 \Phi(X)=X-\tfrac12 A v(X)^2\chi(X) N_{\rm rim}(X).
\]
Use a smooth cutoff that equals one near the curve and is supported in a tube of radius \(\delta\) with gradient bounded by \(c/\delta\). For fixed \(A\) and sufficiently small \(\delta\), \(\|D\Phi-I\|_\infty<1\); the compactly supported perturbation is a global diffeomorphism. It fixes the actual rim pointwise and to first order.

In the \((T,e)\) basis write the original \(dN\) shape matrix as \(\left(\begin{smallmatrix}n&m\\m&\ell\end{smallmatrix}\right)\), with \(\ell>0\) on the compact curve. As \(dN\cdot dX=-N\cdot d^2X\), the transformed shape there replaces \(n\) by \(n+A\) and keeps \(m,\ell\). Thus \(A>\max(m^2/\ell-n)\) makes the transformed surface strictly convex throughout some true open collar, including the transversely negative points of the original surface. A design floor on an auxiliary principal **radius** also requires an upper bound on its transformed curvatures. Positive definiteness alone is insufficient for this stronger condition. For a prescribed \(\widehat B=1/\widehat r\), a constant \(A\) works if the two open intervals are compatible:
\[
 0<\ell<\widehat B,\qquad
  \max_u\{m^2/\ell-n\}<A<
  \min_u\{\widehat B-n-m^2/(\widehat B-\ell)\}.
\]
If the pointwise intervals have a common strict gap locally but their global intersection is empty, \(A\) may instead be a smooth function of the foot on the rim, e.g. the midpoint of the smooth bounds. Its derivatives do not enter the two-jet at \(v=0\). The corresponding pointwise feasibility is \(m^2<\ell(\widehat B-\ell)\).

Use **transformed** open collars and their actual positions and normals in (1), then undo \(\Phi\) on the resulting entire surface. This restores the original open hard pieces exactly. The inverse image remains embedded; original-world curvature, diameter and normal balls have to be checked there. A trace satisfying the local positivity inequalities may still fail (1) for a distant center. For the wide construction the target rotational metric, the global common angular motion, and the requested curvature budget refer to the original world. This support construction supplies a complete spatial candidate when its true hard support data pass; it does not assert that an arbitrary resulting metric is rotational or realizes the material motion.
