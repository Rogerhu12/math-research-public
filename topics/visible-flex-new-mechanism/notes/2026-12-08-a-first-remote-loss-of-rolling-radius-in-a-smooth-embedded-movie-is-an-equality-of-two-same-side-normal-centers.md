# First remote loss of a prescribed rolling radius in a compact motion

Let \(X_h\) be a family of compact, connected, embedded, two-sided, closed surfaces in Euclidean three-space. Assume continuity in the \(C^2\) topology on a compact time interval. Use consistent outward normals \(N_h\). Suppose initially the reach exceeds \(r\) and every principal curvature satisfies \(|\kappa|<1/r\) at every material point and time. Then any subsequent reach below \(r\) requires a time \(h\) and distinct labels \(p,q\) such that, with \(P=X_h(p)\), \(Q=X_h(q)\), one has

$$
 |P-Q|=2r,\qquad N_h(p)+N_h(q)=0,\qquad
 P+e rN_h(p)=Q+e rN_h(q)
$$

for one common sign \(e\in\{-1,1\}\). The connecting chord is perpendicular to both tangent planes. This test uses the same physical time for both feet. The statement also works with initial reach at least \(r\) if equality at the initial time is included in the search.

The reciprocal-reach quotient for two distinct labels on a smooth hypersurface is

$$
 J_h(p,q)=\frac{2|N_h(p)\cdot (X_h(q)-X_h(p))|}{|X_h(q)-X_h(p)|^2}.
$$

Replacing the diagonal by its circle of approaching tangent directions gives a continuous extension with boundary values \(|II_h(v,v)|\) for a unit tangent \(v\). This follows from the uniform second-order Taylor expansion in a finite regular atlas. The time dependence of the supremum is continuous because the extended parameter space is compact. The tangent-ball characterization of reach identifies this supremum with reciprocal reach. At the first time the reach attains \(r\), the strict focal bound puts the maximum away from the diagonal. An open ball with center \(C=P+e rN_h(p)\) touches the surface at both \(P\) and \(Q\), while its interior misses the whole surface. Both tangencies have the same choice of side because the open ball is connected and the closed surface separates space.

To see that the tangencies are antipodal, fix that time. Vary two labels and the common signed normal offset \(t\) in \(X(p)+e tN(p)=X(q)+e tN(q)\). At \(t=r\), both offset derivatives in the two labels are isomorphisms onto the original tangent planes by the strict bound on all curvatures. If the two planes differed, the derivative of their difference with respect to the four label coordinates would have rank three. The implicit function theorem would preserve the coincidence for a slightly smaller \(t\), with distinct feet in disjoint original neighborhoods. This contradicts injectivity of the normal map below the reach. Thus the tangent planes coincide. Equal normals would force \(P=Q\). The outward normals are opposite, hence the two points are antipodal on the ball and \(|P-Q|=2r\).

For the repaired torus choose \(r=237/250\), giving test distance \(237/125\). The initial reach needs its own lower bound. The [endpoint focal result](../results/R940-both-complete-endpoint-tori-of-the-geometry-repair-pass-the-focal-test-at-radius-0-948.md) prices the initial and terminal local curvature. The full-time focal test and this remote-contact test concern different factors in the reach. The geometric reduction above carries no numerical claim about the outstanding boxes.
