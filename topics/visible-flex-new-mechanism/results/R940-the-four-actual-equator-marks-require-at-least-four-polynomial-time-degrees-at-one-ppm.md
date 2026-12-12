# The four actual equator marks require time degree at least four at one ppm

On the degree-eighteen [full-sphere movie](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md), the initial positive horizontal intercepts are \(a>1.35840902826624\) and \(b<.46129378719323\). Their difference exceeds .897115241073. The initial length of a material quarter waist is \(L=(\pi/2)\,1.0477\,s<1.572768920\), with actual physical scale \(s<.95567031716051\). These are enclosures from native run 48973155897, job 150628395424, original physical member SHA-256 `9f21c3441e6174a1c6d46c9ae5f32be4f1de24abe23c791445a54b2edb08e0b8`.

Consider every competing movie that keeps the four registered axis vertices at these endpoint coordinates up to independent endpoint rigid motions, with the lengths of their initial four connecting material arcs at most \(L\). Free the rest of the physical surfaces and the smooth fixed material tensor \(g\). If all physical positions are polynomials of degree at most three in one common real time parameter, such a movie must have complete relative metric error **greater than 2.44 ppm**. A single degree-four or higher segment is therefore necessary to reach one ppm under these endpoint conditions. A fixed number of pieces of fixed degree also has a positive error floor, generally much smaller. The lower bound 2.44 ppm concerns a single cubic segment.

## From the four points to one genuine material direction

Take the initial ordered pairs \(\sigma a e_x,\tau b e_y\) with \(\sigma,\tau=\pm1\). The corresponding terminal points are \(\sigma b Qe_x,\tau a Qe_y\) up to a common translation and some orthogonal \(Q\). Averaging the squared changes of these four directed chords cancels the cross term. The result is
\[
 |a e_x-bQe_x|^2+|b e_y-aQe_y|^2\ge 2(a-b)^2 .
\]
At least one chord changes by \(\sqrt2(a-b)\). Parametrize its initial connecting material arc by \(g\)-arclength. If \((1-\varepsilon)g\le G_t\le(1+\varepsilon)g\), that arc has \(g\)-length at most \(L/\sqrt{1-\varepsilon}\). Integrating the difference between its initial and terminal physical tangent vectors gives a point and a \(g\)-unit tangent \(v\) for which the vector polynomial \(p(x)=dF_x(v)\), in time \(-1\le x\le1\), obeys
\[
 \left||p(x)|^2-1\right|\le\varepsilon,\qquad
 |p(1)-p(-1)|=2h\ge\sqrt2(a-b)\sqrt{1-\varepsilon}/L.
\]
The same conclusion holds after a common monotone reparametrization of time if the resulting physical movie has the prescribed polynomial degree.

## An explicit bound for cubics

Write \(p=A+Bx+Cx^2+Dx^3\), \(h=|B+D|\). Write \(q=|p|^2-1=\sum_{j=0}^6 c_j T_j(x)\) in Chebyshev polynomials. Then \(c_6=|D|^2/32\le\varepsilon\). Indeed a polynomial with larger leading Chebyshev coefficient would, upon subtracting \(c_6T_6\), have six sign changes between its seven alternating extrema despite having degree at most five. Also \(|c_4|\le2\varepsilon\) by integration against \(\cos4\theta\) on \(0\le\theta\le\pi\). Equating the ordinary fourth-power coefficients gives
\[
 |C|^2=8c_4+\tfrac12|D|^2-2(B+D)\cdot D
       \le32\varepsilon+2h\sqrt{32\varepsilon}.
\]
Averaging the endpoint squared norms instead gives \(|A+C|^2+h^2\le1+\varepsilon\), while \(|A|\ge\sqrt{1-\varepsilon}\). Hence
\[
 \sqrt{1-\varepsilon}-\sqrt{1+\varepsilon-h^2}
 \le \sqrt{32\varepsilon+2h\sqrt{32\varepsilon}} .
\]
For \(h^2>2\varepsilon\) the left-hand side divided by \(h^2\) is increasing, as seen by rationalizing the difference. The right-hand side divided by \(h^2\) is decreasing. At \(\varepsilon=.00000244\) the actual four-point bound gives \(h>.40333\). At \(h=.40333\) the left side exceeds .08494285 and the right side is below .08488794. All roundings here can be verified by squaring positive rational endpoints. Decreasing \(\varepsilon\) only strengthens the contradiction.

## Every fixed finite time degree has a uniform refinement floor

Let the real vector polynomial \(p\) have time degree at most \(n\ge1\). Put \(\lambda=\operatorname{arcosh}(1/\varepsilon)/(2n)\) and \(T=\cosh\lambda\). Chebyshev extrapolation of its degree-\(2n\) squared-norm defect gives \(|q(x)|\le\varepsilon T_{2n}(T)=1\) on \([-T,T]\). The extrapolation inequality follows by subtracting a suitable multiple of \(T_{2n}\): a violation beyond the endpoint would give \(2n\) roots between the alternating extrema and one more at the external point. Thus \(|p(x)|\le\sqrt2\) on this larger interval. For each unit world direction \(e\), the scalar \(e\cdot p(T\cos\theta)\) is a trigonometric polynomial of degree \(n\). Its derivative is bounded by \(n\sqrt2\). One proof compares it at a proposed point of larger positive slope to a translated cosine of slightly larger amplitude, matching its value with positive slope there. The interval between the adjacent extrema of that cosine must then have at least three intersections, in addition to an intersection in each of the other \(2n-1\) intervals. Apply the same argument to its negative.

Integration on the original interval and \(\arcsin(\operatorname{sech}\lambda)=2\arctan(e^{-\lambda})\) give
\[
 |p(1)-p(-1)|\le2\sqrt2 n\arcsin(1/T)
                =4\sqrt2 n\arctan(e^{-\lambda}).
\]
In particular, if the left side is at least \(m>0\), then with \(y=\tan(m/(4\sqrt2 n))^{2n}\) one has \(\varepsilon\ge2y/(1+y^2)\). For the actual four marks above, any \(\varepsilon\le2.44\) ppm forces \(m>.80666\). Time degree five then requires \(\varepsilon>3.54\,10^{-16}\), so even binary64 roundoff scale \(2^{-52}\) requires degree at least six. The corresponding lower bound for degree eighteen is \(2.23\,10^{-76}\). The latter shows the effect of keeping the degree fixed through arbitrary refinement and leaves one ppm well inside the range needing an actual construction. The numerical lower bounds follow already using \(2y/(1+y^2)\ge y\), \(\tan u\ge u\), and \(\sqrt2<1.415\). For a movie with at most \(k\) polynomial intervals the triangle inequality yields the same bound on some interval with \(m/k\) in place of \(m\).

For the general normalized thickness problem a fixed endpoint material arc is optional. A minimizing intrinsic diameter arc of the initial image can be marked every \(\pi r\), where \(r=D_0/10\). Its marked points have mutual Euclidean distance at least \(2r\) by the positive-reach chord-arc inequality. Their disjoint open radius-\(r\) balls all lie in a radius-\((D_0+r)\) ball. Hence the initial intrinsic diameter is at most \(\pi r(1+D_0/r)^3\). Aligning one basepoint by translation and integrating along the resulting bounded material paths turns any uniform positive normalized registered-amplitude margin into a uniform lower bound on a single tangent-vector change. Thus keeping both the number of pieces and the time degree bounded precludes convergence of the full metric error to zero. This argument allows different spatial functions, material tensors and surface topologies at successive approximation levels on closed connected surfaces.
