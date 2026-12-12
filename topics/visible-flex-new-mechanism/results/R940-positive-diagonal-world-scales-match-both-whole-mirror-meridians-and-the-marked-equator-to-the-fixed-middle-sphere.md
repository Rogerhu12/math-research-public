# Three full marked arcs can be matched while the middle sphere stays fixed

**Proved.** Let a mirror sphere have regular arcs in the \(xz,yz,xy\) planes. Use the full pole-to-waist arc on each vertical mirror and the full first-quadrant waist arc. Assume that neither coordinate derivative on any arc vanishes identically. Prescribe three positive lengths from one fixed reference. The following computable test produces a unique positive diagonal change of the physical sphere, arbitrarily refinable from its original position data, making all three lengths exact.

Write \(D_x=\operatorname{diag}(e^{x_1},e^{x_2},e^{x_3})\). For each arc evaluate \(f_i(x)=\log(\operatorname{len}(D_x\gamma_i)/L_i)\). At zero let \(J=Df(0)\), \(N=\|J^{-1}\|_\infty\), \(y=-J^{-1}f(0)\). If a positive number \(d\) satisfies
\[
 N(\|y\|_\infty+d)^2<d,
\]
then the solution lies in the closed cube of radius \(d\) about \(y\). In the reference pose the solution is zero. Exchanging both horizontal axes exchanges the two horizontal scale parameters when the reference has equal meridians. The construction preserves all three mirrors and the marked arc endpoints as material labels.

## The Jacobian and a quantitative existence test

At a material point of an arc, put \(p_j=(e^{x_j}\gamma_j')^2/|D_x\gamma'|^2\). Give the arc probability measure \(E=|D_x\gamma'|\,ds/\operatorname{len}(D_x\gamma)\). Its row of \(Df\) is \(E(p_j)\). With the stated ordering the rows are
\[
 (a,0,1-a),\qquad(0,b,1-b),\qquad(c,1-c,0)
\]
with \(0<a,b,c<1\). The determinant is \(-a(1-b)(1-c)-(1-a)bc<0\). In any direction \(v\),
\[
 D^2 f_i(x)[v,v]=2E\operatorname{Var}_p(v)+\operatorname{Var}_E(E_pv)
 \le 2\operatorname{Var}_{E,p}(v)\le(\max v-\min v)^2/2 .
\]
The formula follows by differentiating the pointwise log speed and then the log of its integral. Taylor's integral remainder from zero consequently satisfies
\(0\le f_i(x)-f_i(0)-(Jx)_i\le\|x\|_\infty^2\).
Writing this remainder as \(R_i(x)\), the map \(y-J^{-1}R(x)\) sends the given cube strictly inside itself. Brouwer supplies a root. On a fixed vertical scale, each prescribed meridian determines at most one horizontal scale. Both horizontal scales decrease strictly as the vertical scale increases wherever they exist. Their common domain is an interval since a meridian can be solved exactly when its target exceeds the vertical scale times the total vertical variation. The horizontal waist length decreases strictly on that interval. This proves global uniqueness; the quantitative cube already proves existence. The invertible Jacobian gives smooth dependence locally. Vertical bisection with nested horizontal bisection, or validated Newton iteration within the certified neighborhood, evaluates the same root to higher precision.

The result also applies to a smooth full family whenever the input inequalities and labels hold throughout. A uniform cube at each time and uniqueness give a single continuous branch. Three exact lengths leave the shear, the pointwise arc speeds and the interior metric to be determined.

## Transfer of the stated geometric margins

If the old reach is at least \(r\) and \(\|x\|_\infty\le s\), the new reach is at least \(r e^{-3s}\). Indeed the distance of a transformed chord from the transformed tangent plane is at most \(e^s\) times its old value, and its squared length is at least \(e^{-2s}\) times its old squared length. Apply Federer's two-point reach criterion. Initial diameter grows by at most \(e^s\). When both endpoint marked configurations lie in a common origin-centered ball of radius \(B\), their minimax displacement for each rigid sign decreases by at most \(2B(e^s-1)\), by the triangle inequality uniformly over that sign and translations. Against the same middle metric, the two global spectral bounds acquire factors \(e^{-2s}\) and \(e^{2s}\).

For the [five actual embedded spheres](./R940-five-entire-thick-spheres-at-9-6-ppm-by-two-levels-of-physical-position-cubics.md), use their original two dyadic coefficient members and their unchanged center. The quarter relation places the two marked endpoint configurations in the same ball. The three arc lengths, their horizontal derivatives and the cube test use true positions, including the cubic increments on the waist. Along a degree-five physical meridian the local velocity is polynomial. Integrate \(\sqrt{S}\) and \(V_i^2/\sqrt{S}\) for \(S=\sum V_j^2\) by binomial expansion around a positive dyadic midpoint with a bound for the entire geometric tail. On the equator include the original trigonometric tangent and both differentiated cubics. The discarded velocity remainder costs at most its norm for speed and twice its norm for \(V_i^2/|V|\), since this last homogeneous function is globally 2-Lipschitz. The [interval evaluator](../scripts/r940_directed_meridian_and_equatorial_lengths_of_the_five_thick_fixed_middle_spheres.py) implements both integrals.

### Comparison with geodesic registration

On the original five positions, integrate the true geodesic and normal Jacobi equations on 640 triangles up to material latitude \(v=.972\). The fixed central metric is the one used in the 9.6 ppm theorem. The two independent noncentral positions represent the remaining four by quarter exchange. At 1,440 angular panels and 64 radial integration steps per shot, the largest two-sided fan eigenvalue deviations in ppm are \(57.42,75.19\) at the initial position and \(156.05,152.97\) at the intermediate position. Adjusting admissible mesh vertices by at most \(6\cdot10^{-7}\) gives \(57.85,80.62\) and \(161.21,149.90\). The worst side-length error changes from \(3.1970\) to \(3.2131\) ppm at the initial position and from \(2.8587\) to \(2.8011\) ppm at the intermediate position. Endpoint shooting residuals are below \(3.0\cdot10^{-12}\). The maximum side-length-ratio change from 32 to 64 steps is still \(0.8480\) and \(0.7679\) ppm, respectively. These values evaluate the specific fan registration at finite resolution. Directly comparing the original material labels gives the rigorously smaller 9.6 ppm bound over the whole sphere. The [shooting calculation](../scripts/r940_shoot_actual_shared_material_geodesics_and_price_the_fixed_nine_ppm_middle_disk.py) uses the same two physical coefficient members.
