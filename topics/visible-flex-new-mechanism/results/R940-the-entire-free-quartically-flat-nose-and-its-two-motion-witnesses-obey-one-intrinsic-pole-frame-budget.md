# One proper placement encloses an entire moving positive nose

Consider an exact isometric family of the [initial eccentric sphere](R940-three-closed-rolling-spheres-with-a-clamped-oscillatory-opening-pass-the-whole-diameter-reach-and-both-motion-tests.md) with \(C^2\)-continuous spatial embeddings and with both principal curvatures of absolute value at most \(B=1/r\). The cap under consideration is the whole rounded end of the horizontal pipe. Its circular inlet and its quartically flat pole belong to its closure. Its interior away from the pole has strictly positive intrinsic curvature \(K\). Select the material orientation with positive original second form there. Its second form remains positive definite there throughout any such family, since \(K>0\) prevents either eigenvalue from crossing zero. The estimates below extend to the pole and the circular edge by continuity.

Write \(S_0,S_t\) for the shape operators on the same material tangent plane with the metric \(g\). Then
\[
 (K/B) I\preceq S_t\preceq BI .
\]
For any original unit principal vector \(T\) with curvature \(\kappa_m\),
\[
 |(S_t-S_0)T|\le w=\max(B-\kappa_m,\ \kappa_m-K/B).
\]
This follows by applying the spectral bound to the self-adjoint operator \(S_t-\kappa_m I\). The target principal directions can rotate. For any original tangent direction \(v\), another useful bound is \(\|S_t-S_0\|\le B-\kappa_{\min,0}\). Indeed its other possible upper bound for the absolute negative eigenvalue is \(\kappa_{\max,0}-K/B\); the difference of the displayed bounds is \((B-\kappa_{\max,0})(1-\kappa_{\min,0}/B)\ge0\).

For each time put the old and new oriented tangent planes and normals at the pole into correspondence by the differential isometry, and match the two polar points by a translation. This fixes **one proper Euclidean motion** \(A_t\) for the whole cap. Along any unit-speed meridian \(\gamma\) starting at this pole, extend a tangent frame by intrinsic parallel transport in the common metric. Let \(Q(s)\) match the two embedded copies of this oriented frame and normal at \(\gamma(s)\). The Gauss and Weingarten equations in the two frames have identical tangential connection. The skew generator \(Q^{-1}Q'\) has angular speed \(\lvert(S_t-S_0)\dot\gamma\rvert\). Every meridian is an original principal curve, and therefore
\[
 d_{SO(3)}(Q(s),Q(0))\le V(s)=\int_0^s w(l)\,dl,\qquad
 |F_t(\gamma(s))-A_tF_0(\gamma(s))|
 \le \int_0^s 2\sin\!\left(\tfrac12\min\{\pi,V(l)\}\right)\,dl .
\]
Any initial polar tangent direction gives the same \(Q(0)\), since the matching there uses the entire material differential. The bound holds for every bearing simultaneously. The angle also bounds the discrepancy in the transported normal or in any transported unit tangent.

For the actual circumferential bearing-independent rounded nose use the original parameter \(t\) increasing from 0 at the inlet to 1 at the pole. The meridian length element is \(r_n L\,dt\), where \(r_n\) is the exact binary parameter 1.025, \(e\) the original binary parameter .024, and \(L=\pi/[2(1-e)]\). Write \(\theta\) for the original tangent angle with \(\theta(0)=0,\theta(1)=\pi/2\). If \(P\) is the radius of the true section then
\[
 P(t)=r_n L\int_t^1\sin\theta(v)\,dv,\qquad
 \kappa_m(t)=\theta'(t)/(r_nL),\quad
 \kappa_\phi(t)=\cos\theta(t)/P(t),\quad K=\kappa_m\kappa_\phi .
\]
The radius is at least \(r_n\cos\theta\), since \(\theta'\le L\). On a meridian cell, monotonicity bounds the radius increment by its two endpoint sines. In the cell adjacent to the pole one may set the lower bound for \(\kappa_\phi\) equal to zero. The inward accumulation of the original \(\theta\) integrals and the outwardly rounded angular and spatial bounds use rational cells with both original smoothing breakpoints inserted. If \(w\le w_*\) on a cell of length \(\Delta\) entered with angular bound \(V\), its additional positional error is at most
\[
 \min\{2\Delta,\ 2\Delta\sin(\min(\pi,V)/2)+w_*\Delta^2/2\}.
\]
Here chord discrepancy of unit vectors is 1-Lipschitz as a function of the total rotation angle.

The radius .9669 gives a necessary consequence of the original diameter condition. The stationary roll reaches horizontal radius at least \(3.8+1.035\) with the two parameters read as their exact binary values: the integral of its horizontal unit tangent over its first quarter-turn is at least 1 in roll units because the angular derivative is at most 1. Opposite points of that circle give \(D_0/10>.9669\). The stronger radius .9854 is the working design target for the same initial body. A unit-radius run is conditional on that extra thickness. These pose budgets concern exact first forms on the specified cap and do not convert \(C^0\) first-form tolerances into second-form estimates.

The directed source is `ec7e2ad08cfdf0265d86fceaefeb8e356cba8b56`.
