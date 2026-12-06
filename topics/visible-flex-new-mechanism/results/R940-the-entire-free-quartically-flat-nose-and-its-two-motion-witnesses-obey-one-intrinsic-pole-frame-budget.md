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

The corrected directed source is `d76896cf3dce48adcfbb66441fc9bbfbf96f8ecc`. The first run stopped at the outward hull of zero speed and contributed no numerical result. The corrected evaluator intersects the speed hull with its analytically proved nonnegative range.


Run [47620920781](https://github.com/Rogerhu12/math-research-public/actions/runs/47620920781), job 145991565949, verified every meridian slab and bearing. The bounds below are rounded upwards. Every column refers to the same proper pole placement within each row.

| assumed reach | angle at 45/52 | position at 45/52 | angle at 34/52 | position at 34/52 | angle at rim | position at rim |
| --- | --- | --- | --- | --- | --- | --- |
| .9669 | .069942 | .010332 | .107209 | .041697 | .209558 | .203734 |
| .9854 | .066821 | .010002 | .098286 | .039277 | .182018 | .181771 |
| 1 | .064371 | .009744 | .091258 | .037374 | .160316 | .164450 |

The three complete directed radial tables and the marked summary occupy 332310 bytes in Actions artifact 15975133576, SHA256 `3ef8e1bc91d29508534712093d6c16f9e2ecfccad5766d53b462c05296fcbaeb`. They give a necessary same-metric pose budget for every realization under the stated focal and orientation assumptions.

## Allowing the nose to bend while fixing its two motion witnesses

Let \(P_1,P_2\) be the two original nose points and prescribe \(T_i=A_*P_i\) for a known proper placement \(A_*\). Write \(d=|P_1-P_2|>0\). Let \(e_i\) bound the actual positional error at \(P_i\) about the common proper pole placement \(A\) of the first section. Put \(\rho=(e_1+e_2)/d\). The chord unit vectors of \(A(P_2-P_1)\) and \(T_2-T_1\) differ in norm by at most \(\rho\). Match them by their shortest rotation. The operator norm of this rotation minus identity is at most \(\min(2,\rho)\), and its angle is at most \(2\arcsin(\min(1,\rho/2))\). After translating the image of \(P_1\) to \(T_1\), the resulting proper motion \(A_\beta\) carries \(P_2\) to \(T_2\) as well. Matching at \(P_2\) would give the same motion. These motions are parametrized by one world rotation about the line \(T_1T_2\) after \(A_*\).

For every true cap point with original position \(P\), original normal \(N_0\), and individual directional and positional bounds \(V(P),e(P)\), this single value of \(\beta\) must satisfy
\[
 |Y(P)-A_\beta P|\le
 e(P)+\min_i\big(e_i+\min(2,\rho)|P-P_i|\big),
 \qquad \angle(N_Y,R_\beta N_0)\le
 V(P)+2\arcsin(\min(1,\rho/2)).
\]
Here \(R_\beta\) is the entire linear part of \(A_\beta\). Neither the cap interior nor either tangent plane at the prescribed points is fixed by this hypothesis.

Recover directed upper bounds \(U\) for actual initial paths from the fixed planar entrance circle to the selected cap points, using the original induced metric on each piece. A graph edge follows a straight material interpolation through one native meridian slab. Its length is bounded by Euclidean combination of the upper radial and angular speeds on that slab. The nonaxisymmetric elbow uses its full \(1-a\kappa(s)\cos u\) in the radial speed, with the complete angular interpolation interval. Round each upper length upwards to units \(2^{-22}\). The shortest-path predecessor chain gives a concrete upper bound; this does not assert attainment of a minimizing smooth geodesic by the graph.

For a unit direction \(w\) and a candidate periodic interval of twists, let \(E\) denote the full point discrepancy above. Let \(\alpha_0=\arcsin|w_z|\), since the entrance sits in the flat plane. At the actual terminal cap use the lower inclination
\[
 \alpha_1=\left(\arcsin|w\cdot R_\beta N_0|
         -V(P)-2\arcsin(\min(1,\rho/2))\right)_+ .
\]
A minimizing geodesic on the closed terminal surface has unit tangent turning speed at most \(1/r\). The projection of a half of length \(L/2\) onto \(w\) loses at least \(r[f(\alpha)-f((\alpha-L/(2r))_+)]\), where \(f(z)=z-\sin z\). The resulting upper bound for the full projected displacement is nondecreasing in \(L\). Thus one may substitute the actual initial path upper bound \(U\). For \(U\ge\pi r\), a cell is impossible if any pair and any unit direction has
\[
 w\cdot(A_\beta P-P_{\rm base})-E+
 r[f(\alpha_0)+f(\alpha_1)]>U
\]
over the entire cell. The same necessary inequality holds when \(w\) is shorter than a unit vector and both inclinations are computed from its unrescaled scalar products: for positive projection use the unit direction and monotonicity of the angle losses, while nonpositive projection cannot violate the test since \(U\ge\pi r\). This test concerns the fixed exact metric and its continuously oriented positive cap. Only a separating cell inequality rules a twist out.


## Terminal window for the actual prescribed pair

For the prescribed terminal yaw \(2.38\) and vertical shift \(-0.96\), with the original binary parameters and necessary radius \(r=.9669\), there are **226 excluded complete twist cells out of 256**. Numbering the cells by \(j=0,\ldots,255\) and the angle intervals by \(2\pi[j,j+1]/256\), the remaining cells are \(0,\ldots,13\) and \(240,\ldots,255\). Any exact family in this class must have a pole comparison pose in
\[
 \boxed{-\pi/8\ \le\ \beta\ \le\ 7\pi/64\pmod{2\pi}.}
\]
This interval includes the prescribed rigid orientation. Its necessity places no existence guarantee on any angle within it. The comparison allowed the full positive cap to bend and used 36 planar entrance marks and 972 true cap sites. The marked chord length exceeds .708075185957 and the shared extra normal angle is below .073494467. The proof of each removed cell uses outward arithmetic on the whole cell after selecting a candidate source, target and projection direction.

Run 47623048526 stopped at a name collision during the first scalar direction conversion and wrote no artifact. Run 47628336959, job 146014837346, persisted the original directed integer graph and all predecessor checks in Actions artifact 15977589911, 1673114 bytes, SHA256 9db7eca2b09cd9dcd1108cfae2679c4d931b71646ac96ae342200621d22717b2. Its finite angle selector encountered a nonfinite norm at a coincident anchor and returned no usable separation. Run 47628567899, job 146015568578, reused the saved graph. Source af8a4981548b51a34b6237fda8a5ffde09d5108a encloses each componentwise norm between two separately evaluated nonnegative square roots and checks the complete numerical selector is finite before verifying the selected inequalities. Its 256 cell results occupy artifact 15978961704, 3235 bytes, SHA256 5d85508183e5044607bd6b6b83abd149d1f5d5d3dd3f9218a6f588423bea611c. The earlier 630 rigid-pose trials and the polar meridian integrations were not repeated.

For two freely chosen terminal mark positions \(T_1,T_2\), even their separation \(d'=|T_2-T_1|>0\) may change. Write \(d=|P_2-P_1|\) and \(E=e(P_1)+e(P_2)\). Necessarily \(|d'-d|\le E\). In the initial polar proper frame the difference of the two chord vectors has norm at most \(E\). With \(\lambda=d'/d\), choose the shortest proper rotation \(Q\) carrying the initial chord direction to the terminal chord direction. If its angle is \(\theta\), then \(2dd'\cos\theta\ge d^2+d'^2-E^2\). On the rotation plane the norm of \(\lambda Q-I\) equals \(\sqrt{1+\lambda^2-2\lambda\cos\theta}\), while on its axis the norm is \(|1-\lambda|\). Thus \(\|\lambda Q-I\|\le E/d\). After choosing a translation to match either marked point, the resulting single orientation-preserving similarity \(S_\beta\) matches both marks. Every cap point then satisfies
\[
  |Y(P)-S_\beta(P)|
   \le e(P)+\min_i \{e(P_i)+(E/d)|P-P_i|\}.
\]
The discrepancy between the target normal and the proper-rotation part of \(S_\beta\) is at most \(V(P)+\arccos(\max(-1,(d^2+d'^2-E^2)/(2dd')))\). The similarity is a comparison of positions. Its scale is determined by the marks and describes none of the unknown material metric. Once the two terminal positions have been chosen the remaining rotation freedom is again a single twist about their line.
