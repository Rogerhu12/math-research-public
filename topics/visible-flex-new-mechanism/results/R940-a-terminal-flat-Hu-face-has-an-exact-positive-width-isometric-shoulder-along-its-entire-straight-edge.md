# An exact shoulder born from the complete straight terminal edge of the Hu face

Let \(s\in[-L,L]\) be longitudinal material arclength on a flat face, and let \(v\) be outward transverse arclength from a straight edge. Suppose the prescribed shoulder metric for \(v\ge0\) is \(g=dv^2+J(v)^2ds^2\), where \(J(0)=1\), \(J'(0)=0\), and \(J''(v)=v^{2m}a(v)\) with \(a\) real analytic from the right and \(a(0)>0\). For an integer \(m\ge2\), there is a positive width over the entire closed edge on which a genuine isometric immersion joins the plane with its full two-jet. The distance may depend on the data and the finite length. The changed and original Hu shoulders satisfy the hypothesis with \(m=4\).

### Resolving the zero second form at the edge

Use a world coordinate normal to the flat face as a height \(H=v^{m+1}f\). Let \(E=v\partial_v\), \(A=(E+m+1)f\) and \(B=(E+m)(E+m+1)f\). Write \(H_v=v^mA\) and \(H_{vv}=v^{m-1}B\). The Darboux equation \(\det\nabla^2H=K\det(g)(1-|dH|_g^2)\) becomes the following analytic Cauchy equation along \(s\):
\[
 f_{ss}=\frac{(A_s-vJ'f_s/J)^2-Ja(v)(1-v^{2m+2}f_s^2/J^2-v^{2m}A^2)}{B}-\frac{JJ'}{v}A .
\]
Indeed the \(ss,sv,vv\) entries of the Hessian carry respectively \(v^{m+1},v^m,v^{m-1}\). After division the three entries are \(f_{ss}+(JJ'/v)A\), \(A_s-vJ'f_s/J\) and \(B\). The last coefficient in the equation is analytic because \(J'(0)=0\).

Extend the one-sided analytic germs across zero for the Cauchy argument. Take \(f(0,v)=b\) and \(f_s(0,v)=\alpha=\sqrt{a(0)}/(m+1)\), with \(b>\alpha(L+1)\). At \(v=0\) the trace equation is
\[
 m(m+1)f f_{ss}=(m+1)^2 f_s^2-a(0).
\]
Its solution with those data is \(b+\alpha s\). Thus the denominator at the entire intended edge is \(m(m+1)(b+\alpha s)>0\). The analytic Cauchy–Kowalevski theorem first produces an actual local solution, including its two material variables.

### Keeping a positive width along a finite edge

At every already reached \(s_0\), the two analytic data are germs of \(v\). Rescale by \(v=\eta w\), taking \(\eta>0\) sufficiently small. On \(|w|<2\) these data can be made uniformly as close as desired to their constant values \(b+\alpha s_0\) and \(\alpha\); Cauchy estimates give the same for the needed derivatives on \(|w|<1\). The Euler operator in the equation becomes \(w\partial_w\). The coefficients \(J(\eta w),a(\eta w), (JJ'/v)(\eta w)\) are uniformly bounded and holomorphic there for all sufficiently small \(\eta\); \(J\) stays bounded away from zero.

In the normalized variable the right hand side is analytic on a common neighborhood of the compact range of constant data and their jets. Its denominator is separated from zero there. The usual majorant-series proof of Cauchy–Kowalevski consequently gives one positive step in \(s\) and one positive radius in \(w\) for all the normalized Cauchy problems with these bounds. Concretely the bounds for the right hand side and all of its Taylor coefficients can be taken from a single smaller polydisk around this compact set. The data admit a common geometric-series majorant on the unit disk. These are the inputs determining the Cauchy majorant, independently of the chosen \(\eta\). Each step reaches the next longitudinal point, although its unscaled transverse radius can shrink. Analytic uniqueness identifies the continued solution on overlaps. Finitely many such steps in both directions cover a neighborhood of \([-L,L]\); shrinking the finitely many transverse radii gives a strictly positive common width. This argument uses a finite interval with two distinct endpoints. The affine height trace has no periodicity assertion.

### Realizing the position and the actual Hu metric

On a sufficiently thin common strip, \(|dH|_g<1\). The Darboux equation gives zero curvature of \(g-dH\otimes dH\). Develop this flat metric into the plane on a slightly larger simply connected rectangle and choose the developing frame to agree with the original face at \(s=v=0\). On the edge the metric is the identity and all its first derivatives vanish; hence the developed edge is the same straight line, its transverse tangent is constant, and the two-jet of the developed position agrees with the plane. Adding \(H\) gives the required real immersion into \(\mathbb R^3\). The height and both of its jets vanish on the seam. By continuity on the compact edge the projected developing map can be taken uniformly close in first derivative to the identity, so this local shoulder is embedded. Its principal curvatures tend uniformly to zero at the seam. The two edges of a positive-width flat face can be treated independently in their own outward coordinates.

The original balanced profile has \(J''=v^8 a(v)\) with positive leading coefficient. In the [convex-averaged initial meridian](./R940-the-half-opened-Hu-cylinder-forces-a-curvature-excess-on-a-causal-sector-for-every-C2-exact-isometric-ramp.md#the-changed-initial-shoulder-with-its-original-exponential-face) the two substituted coordinates are \(v\pm O(v^2)\). They preserve the leading coefficient of the horizontal tangent of order nine and of its derivative of order eight. The transverse speed is one at the seam, so the analytic inverse to its arclength also preserves this order and positivity. The terminal near face is planar with a finite longitudinal edge of length .8. The result gives an exact terminal collar on both sides for this actual induced metric. Its full-width connection to the prescribed far shell, its assembly with the other times and the thickness of the whole closed surface remain open.

### An optimal nonvanishing initial height trace

The seam equation also gives a smaller transverse height coefficient on the actual edge. For a positive trace \(f_0(s)=f(s,0)\), put \(p=2(m+1)/m\). A first integral is \((f_0')^2=\alpha^2+C f_0^p\). If the trace has a maximum \(F\) at the center, choose the constant Cauchy data \(f(0,v)=F,\ f_s(0,v)=0\). Its positive trace extends to either side for distance
\[
 (F/\alpha)I_p,\qquad I_p=\int_0^1(1-x^p)^{-1/2}\,dx.
\]
On every strictly shorter closed interval the CK continuation above still has its uniform denominator bound. Conversely, a one-sided monotone part of any positive trace with maximum \(M\) has length at most \(MI_p/\alpha\). For \(C\ge0\) this follows from \(|f_0'|\ge\alpha\); for \(C<0\), the positive root of the energy function is at least \(M\), and integrating the inverse speed gives the displayed upper bound. The trace contains at most two monotone parts, since for \(C<0\) it is strictly concave. Hence the infimum of \(\max f_0\) on a length-\(2L\) nonvanishing positive trace is \(\alpha L/I_p\). This optimizes the dominant transverse height term of this construction.

For the actual Hu data, \(a(0)=k\binom{15}{8}/(.28 L_0^8)\), \(L_0=.12\pi\). The new convex meridian has the same leading coefficient. Take \(m=4\), \(p=5/2\) and \(F=.31\alpha\). Integrating just the first seven nonnegative binomial terms gives the rational bound
\[
 .31\sum_{j=0}^6\frac{\binom{2j}{j}}{4^j(1+5j/2)}>.40278550>.4 .
\]
Thus this symmetric trace stays strictly positive on the entire edge with room at each end. Its largest leading coefficient is approximately 834.505507. A positive affine trace with slopes of magnitude \(\alpha\) would require a maximum greater than \(.8\alpha\), approximately 2153.5626.
