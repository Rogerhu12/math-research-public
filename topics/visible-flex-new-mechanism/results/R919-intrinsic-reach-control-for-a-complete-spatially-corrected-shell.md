# R919. Intrinsic control of every ordered normal ball after a spatial change of the R912 closed world

The reference \(X_0:M\to{\mathbb R}^3\) in this note is the complete closed R912 spatial seed at the same phase, with both of its marked disks, its reflected half and its eccentric cylindrical waist. R912 proves its reach is strictly greater than \(\tau_0=.095\) uniformly in phase. Its reference diameter is below 2.98 and its fixed-waist point has directed separation greater than .900 from the entire opposite-phase image. These properties concern its geometric realization. The intervening annulus still has a metric equation. The following sufficient test makes geometric use of a second spatial two-jet on that annulus.

## 1. An intrinsic perturbation estimate on a whole closed manifold

Let \(X_0\) be a compact connected \(C^2\) embedding with reach at least \(\tau_0>0\), and \(X_1\) a \(C^2\) immersion on the same compact manifold without boundary. Suppose its actual first fundamental form has upper length ratio \(L\), its actual unsigned normal curvature in every unit tangent direction is bounded by \(K>0\), and, in this same registration, \(\sup|X_1-X_0|\le e\). For \(r>0\) suppose
\[
 rK\le1,\qquad r+e<\tau_0,\qquad
  2L\tau_0\arcsin((r+e)/\tau_0)<\pi/K. \tag{1}
\]
Then \(X_1\) is an embedding with reach at least \(r\).

Take two different material points with new chord length at most \(2r\). Their original chord is at most \(2(r+e)\). The intrinsic distance on \(X_0(M)\) is at most \(2\tau_0\arcsin((r+e)/\tau_0)\) by Boissonnat, Lieutier and Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, J. Appl. Comput. Topol. 3 (2019), 29–58, §2, Theorem 1 and Lemma 3 (proof in §2.2), [doi:10.1007/s41468-019-00029-8](https://doi.org/10.1007/s41468-019-00029-8). The direct statement in Lemma 3 is for a closed Euclidean set of positive reach \(R\), intrinsic path distance, and a strict Euclidean chord \(c<2R\). For \(R\ge\tau_0\) the circle length \(2R\arcsin(c/(2R))\) decreases as \(R\) increases, yielding the bound at \(\tau_0\). In the new pullback metric there is a minimizing unit-speed geodesic between the two material points of length \(0<d<\pi/K\). This construction takes place on \(M\), so global injectivity of \(X_1\) has not been used. For the \(C^1\) positive metric its minimizing path is \(C^2\), by the weak Euler–Lagrange equation and continuous Christoffel coefficients. The spatial unit tangent \(T\) changes at speed at most \(K\).

Put \(\alpha=Kd/2\). For any unit \(m\perp T(0)\) the unit vector \(n=\cos\alpha\,m-\sin\alpha\,T(0)\) makes angle \(\pi/2+\alpha\) with \(T(0)\). At arclength \(v\in[0,d]\), spherical distance gives \(T(v)\cdot n\le\sin(Kv-\alpha)\), since \(Kv\le2\alpha<\pi/2+\alpha\). Integration gives \(\Delta X_1\cdot n\le0\). Varying \(m\) proves that the angle of a nonzero chord with the initial tangent is at most \(\alpha\). In fact the chord is nonzero, since
\[
 |\Delta X_1|^2
 \ge \int_0^d\!\!\int_0^d\cos(K|u-v|)\,du\,dv
 ={4\sin^2\alpha\over K^2}>0 .
\]
Consequently every unit surface normal \(N\) at the first point satisfies \( |N\cdot\Delta X_1|\le |\Delta X_1|\sin\alpha\le K|\Delta X_1|^2/2\). This holds for either normal and either order. For chord length \(>2r\), the bound \(2r|N\cdot\Delta X_1|\le|\Delta X_1|^2\) follows directly. We have proved injectivity and the two normal-ball inequalities simultaneously across the entire manifold, including points on opposite pieces. To verify reach explicitly, any nearest material foot of an ambient point at distance \(t<r\) has normal displacement \(tN\). Every other material foot candidate has excess squared distance at least \((1-t/r)|\Delta X_1|^2>0\). Compactness supplies nearest feet.

One usable certificate for \(K\) is the actual maximum absolute eigenvalue of the second fundamental form relative to \(h_1=(dX_1)^TdX_1\). For a parametric cell, interval positivity of \(h_1\), the two matrix inequalities \(-Kh_1\preceq II_1\preceq Kh_1\), the comparison \(h_1\preceq L^2 h_0\) and the three-component displacement bound suffice. Rigid coordinate changes on both maps and a common positive re-registration preserve these tests. In particular the final shared radial arclength inverse used by the R912 solver need not be included when comparing the actual spatial images. A genuine material change performed before a spatial displacement still belongs in the common point identification.

## 2. Concrete R912 global constants

Set \(r=.09\). The three sufficient bounds \(e\le.0035,\ L\le1.05,\ K\le11.1\) satisfy (1). Indeed \(r+e\le.0935\), \(\sin(1.4)>(.0935/.095)\) by the alternating Taylor lower polynomial through degree seven, and \(2(1.05)(.095)(1.4)(11.1)<3.11<\pi\). Hence such a corrected closed shell has reach at least .09 throughout every phase on which these bounds hold. If the two unchanged original hard wings and fixed cylindrical waist are retained, its reference diameter is below \(2.987\), its reference grip still has diameter at least .61, and its opposite-phase directed separation from the same unchanged waist point is greater than \(.900-.0035=.8965>.30(2.987)\). This uses the genuine whole opposite-phase image. Uniform bounds for a phase-conjugate shape follow by the actual rotation and inverse material re-registration. For other movements every phase requires its bounds.

Here is a nonzero, globally checked spatial row on the unresolved part, independent of the numerical root finding. With the clamped quintic \(S(x)=10x^3-15x^4+6x^5\) on \([0,1]\), take
\[
 W(z)=S((|z|-.375)/.35)\,S((1.155-|z|)/.35),\qquad
 X_\lambda=X_0+\lambda W((X_0)_z)e_x,\qquad |\lambda|\le.0025 .
\]
In the two disjoint transition slabs only one factor varies; \(W=1\) over \(.725\le|z|\le.805\). It is a global \(C^2\) function. The exact displaced hard meridian lies at \(|z|<.365\), and the folded terminal disk has \(|z|\ge1.175-.80(.004)>1.171\). The full six hard traces and fixed marked areas therefore remain identical. This displaces a complete intermediate height band by the full amplitude. At any chosen phase apply the spatially rotated version of this horizontal vector to the actual base image. The ambient displacement has first norm \(c\le .0025(15/8)/.35<.0134\) and second norm \(b\le .0025(10/\sqrt3)/.35^2<.118\). Thus \(L\le1+c\). On an old unit-speed geodesic the new ambient acceleration is at most \((1+c)/.095+b\), while the new speed is at least \(1-c\). Projecting onto the true new normal gives
\[
 K\le {(1+c)/.095+b\over (1-c)^2}<11.10 .
\]
It follows that the full interval of this new spatial degree of freedom, including both signs, meets the preceding closed-shell geometry tests. Its new three Gram rows are determined exactly by the first derivatives
\[
 dX_\lambda=dX_0+\lambda W'(z)e_x\,dz,\quad
 h_\lambda=h_0+\lambda W'(z)(d(X_0)_x\otimes dz+dz\otimes d(X_0)_x)
                     +\lambda^2 W'(z)^2 dz\otimes dz .
\]
The single R912 target does not change. The formula is a concrete admissible search column and a two-sided geometric reserve. It makes no assertion that either signed endpoint solves the metric equation. For other R912 spatial columns the actual field may be much farther from the seed, in which case (1) can fail while separate direct normal-ball enclosures still apply.
