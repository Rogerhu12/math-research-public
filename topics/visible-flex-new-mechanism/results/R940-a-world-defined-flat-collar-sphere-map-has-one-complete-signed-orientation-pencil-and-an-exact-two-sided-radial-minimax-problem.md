# A world-defined flat-collar chart and its complete signed orientation pencil

This construction preserves the entire prescribed flat cylinder with its actual arclength clock. It gives a genuine \(C^2\) ambient formula for the sphere coordinates, including regular polar neighborhoods. Its remaining orientation condition is an explicit scalar inequality. It does not assert that an arbitrary closed carrier satisfies that condition, or that the resulting metric is rotational.

## Two actual planar diffeomorphisms

Let \(\Gamma(s)\) be the centrally symmetric, strictly convex, arclength waist of period \(P\), with its two coordinate reflection symmetries. Put \(\sigma=2\pi/P\). Write its positive radial coordinate as \(R(s)\) and a positively increasing lift of its polar angle as \(\Theta(s)\). The angular map \(f(\Theta(s))=\sigma s\) is a circle diffeomorphism. Each quarter of the curve stays in its corresponding quadrant. Thus the periodic difference \(f(\theta)-\theta\) has its unambiguous lift in \((-\pi/2,\pi/2)\).

Choose \(0<r_0<r_1<\min R\), a constant \(c>0\), and the clipped quintic \(w(\ell)=S((\ell-\log r_0)/\log(r_1/r_0))\). Here \(S(t)=t^3(10-15t+6t^2)\) for \(0\le t\le1\), zero below and one above. First apply
\[
 (\ell,\theta)\longmapsto(\ell,\phi),\qquad
 \phi=\theta+w(\ell)(f(\theta)-\theta).
\]
At each fixed \(\ell\), its angular derivative is \((1-w)+wf'>0\). Then apply, keeping this new \(\phi\) fixed,
\[
 \ell'=\ell-\log c+
 w(\ell)\{\log c-\log R(\phi/\sigma)\}.
\]
The second map is a proper radial diffeomorphism provided
\[
 1+w'(\ell)\{\log c-\log R(\phi/\sigma)\}>0.
\]
A sufficient, purely one-dimensional condition is
\[
 \log(r_1/r_0)>\frac{15}{8}\max_s|\log(c/R(s))|.
\]
These two maps are composed in the stated order. The resulting \(B:\mathbb R^2\to\mathbb R^2\) is exactly linear, \(B(\xi)=\xi/c\), on \(|\xi|\le r_0\), so no polar-coordinate singularity remains at the origin. The clipped quintic has matching derivatives through order two. Consequently \(B\) is a global \(C^2\) diffeomorphism. On the entire waist,
\[
 B(\Gamma(s))=(\cos\sigma s,\sin\sigma s).
\]
Inverting \(\Theta\) numerically is only a way to evaluate this specified exact map. Its derivatives follow from the original waist, not from the interpolation seed used by the root finder.

## The whole hard cylinder and regular poles

For an odd increasing \(C^2\) function \(F\), define in world coordinates
\[
 Y(X)=\bigl(B_1(X_x,X_z),F(X_y),B_2(X_x,X_z)\bigr),
 \qquad q(X)=Y(X)/|Y(X)|.
\]
On the hard cylinder choose \(F(y)=\sinh(\sigma y)\). Then
\[
 q(s,y)=(\operatorname{sech}(\sigma y)\cos\sigma s,\,
 \tanh(\sigma y),\,
 \operatorname{sech}(\sigma y)\sin\sigma s).
\]
Its round pullback is \(\sigma^2\operatorname{sech}^2(\sigma y)(ds^2+dy^2)\). The fixed radial density \(\lambda=1/[\sigma^2(1-q_y^2)]\) therefore gives precisely the required flat metric on the whole collar, with all matching two-jets. Where \(X_x=X_z=0\) but \(F(X_y)\ne0\), the linear planar formula proves regularity in the actual Cartesian polar chart.

This is an ambient formula, not a latitude copied from the strong-axis material row. It follows a small physical row separation even when another meridian has a much larger separation.

## Exact orientation pencil

Use any one oriented material chart \((s,v)\) on the actual physical carrier. Let \(p=(B_1,0,B_2)\), and set
\[
 u=(\partial_sB_1,y_s,\partial_sB_2),\quad
 v_*=(\partial_vB_1,y_v,\partial_vB_2),\quad
 A=p\cdot(u\times v_*),\quad
 B_0=(\partial_sB_2)(\partial_vB_1)-(\partial_sB_1)(\partial_vB_2).
\]
A direct determinant expansion, followed by differentiation of normalization, gives
\[
 q\cdot(q_s\times q_v)
 =\frac{F'(y)}{|Y|^3}\left(A+\frac{F(y)}{F'(y)}B_0\right).                 \tag{1}
\]
Thus all the actual orientation conditions for a chosen height function are signed scalar inequalities. A positive degree obtained by summing triangle areas alone does not imply them. If (1) is strictly positive everywhere on a closed material sphere and \(Y\ne0\), then \(q\) is a local diffeomorphism. Compactness makes it a covering of the entire sphere, and simple connectivity makes that covering one-sheeted. This last conclusion needs an everywhere bound; sampled positivity does not supply it.

The particular height family used after the first rejected candidates is
\[
 F_a(y)=\sinh\left(\sigma\left[y+
 a\,\operatorname{sgn}(y)(|y|-1.08)_+^3\right]\right),\qquad a\ge0.
\]
It is increasing and \(C^2\), and it agrees with the literal hard clock. For \(x=|y|>0\), put \(u=(x-1.08)_+\). The positive ratio is
\[
 r_a(x)=\frac{\tanh(\sigma(x+au^3))}
              {\sigma(1+3au^2)},\qquad
 \frac{F_a(y)}{F_a'(y)}=\operatorname{sgn}(y)r_a(x).
\]
For \(u>0\), \(r_a\) is strictly decreasing in \(a\). Indeed \(z\operatorname{sech}^2z\le\tanh z\); differentiating the displayed ratio leaves an upper bound proportional to \(u-3x<0\). For \(u=0\) the ratio is unchanged, as required by the hard cylinder.

Write \(B=\operatorname{sgn}(y)B_0\). To impose a relative pencil margin \(0<\epsilon<1\), require
\[
 A+r_aB\ \ge\ \epsilon(|A|+r_a|B|).
\]
If \(B<0\), this requires \(A>0\) and
\[
 r_a\le \frac{(1-\epsilon)A}{(1+\epsilon)(-B)}.
\]
If \(A<0\), it requires \(B>0\) and
\[
 r_a\ge\frac{(1+\epsilon)(-A)}{(1-\epsilon)B}.
\]
When \(A,B\ge0\) there is no further restriction; when both are nonpositive there is no positive-height solution. Monotonicity therefore finds the smallest coefficient satisfying all upper restrictions and then tests all lower restrictions there. This is a single full constraint problem, not a trial grid of previously rejected charts. The argument also identifies precisely when this height family must be changed. In the implementation these inequalities are evaluated over the entire saved physical mesh; continuous coefficient selection remains a separate enclosure problem.

## Balancing both metric extremes is a linear problem for a fixed chart

For a chosen \(q\), let \(H_0\) be its pullback with the fixed baseline radial density. Denote the two logarithms of the generalized eigenvalues of the actual physical \(G\) relative to \(H_0\) by \(\ell_-\le\ell_+\). Write the construction density as
\[
 \lambda(q_y)=\lambda_0(q_y)\exp\!\left(\sum_j a_j b_j(q_y)\right).
\]
Then the two new log eigenvalues are exactly \(\ell_\pm-b(q_y)a\), without a linearization error. Minimizing their full absolute peak is the linear program
\[
 \min\tau,\qquad
 b_i a-\tau\le\ell_{-,i},\quad
 -b_i a-\tau\le-\ell_{+,i}\quad\hbox{at every actual site}.
\]
The basis vanishes identically on the hard flat collar. All-site constraint generation in the chosen coefficient box returns a finite numerical exchange gap by comparing the restricted LP value with the full measured peak. A floating-point optimizer's value is not a directed lower certificate, and this finite LP says nothing about unsampled material points. It also does not establish a rotational metric when the final error is large.

## What was actually computed before the orientation solve

Run **47862468455**, job **146779908572**, evaluated the new planar map and exactly three original height coefficients \(0,.1,.3\) in 5.746294489 seconds. The waist inverse error was below \(1.78\,10^{-15}\). The measured angular and radial planar factors were .3402442184 and .6342475475. All hard-collar six-jets differed from the saved actual collar by at most \(7.01\,10^{-16}\).

Nevertheless the minimum true material sphere Jacobians were, respectively, \(-.0284097631,-.0205107397,-.0055516947\). The corresponding nonpositive face counts were 254704, 197632 and 54788, despite degree one in each case. None was passed to metric fitting; no physical update was made. Artifact **16079726089**, 995 bytes, SHA-256 **5499b96570d31e404120535baff9bbdc2b577bd76044ac64f25a89ca64938fc0**, retains that complete result and native receipt.

The [original world map source](../scripts/r940_build_a_true_world_defined_flat_collar_sphere_chart_and_balance_its_full_spectral_metric.py), blob **7a3224834b6ffb14930a041cc86908628d37ea79**, specifies the exact map. The [full orientation-pencil continuation](../scripts/r940_choose_the_world_height_from_all_actual_orientation_pencil_inequalities_before_fitting_the_two_metric_extremes.py), blob **82068c7a9a256333caeb7c109b47228a060f0983**, builds only the newly selected coefficient, independently compares (1) with its normalized six-jet Jacobian, and retains the full new field. The physical input is the unchanged complete carrier from artifact **16070184255**. The earlier 59 coordinate updates and the old geometry solves are not repeated.
