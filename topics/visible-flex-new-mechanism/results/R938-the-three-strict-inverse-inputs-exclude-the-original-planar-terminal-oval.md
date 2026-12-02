# The three strictly thick zero-control inverse materials cannot reach the specified R938 planar oval

Consider precisely the [three directed normal-tube inputs](R938-three-strictly-thick-inverse-inputs-from-the-whole-normal-tube.md): zero signed controls, row 2336 at cylinder half-width \(47/400\) or \(1/200\), and row 2326 at \(1/200\). On each of these fixed metrics the marked terminal R938 planar oval with its straight vertical belt has no \(C^2\) isometric cap extension of reach at least \(D/10\), where \(D\) is that material's initial diameter. The obstruction is on the first curved shoulder. It requires no time differentiability and is independent of the pole conditions.

## Applying the complete weak angular window on the actual physical shoulder

Use the [weak two-Codazzi window and flat-collar propagation](R938-a-weak-positive-curvature-window-at-the-true-straight-oval.md), with the same true terminal oval, material arclength \(u\), meridional arclength \(t\), and circumferential, mixed and meridional signed curvatures \(l,m,n\). The waist circle of the reference gives \(D\ge2\), so target reach implies both principal curvatures in absolute value at most \(B=5\). The planar positive-curvature belt propagates unchanged through the initial flat canonical segment of length .006 by that theorem. Reset \(s=t=0\) at its end. For a triangle \(\varphi=(1-|u-u_0|/\omega)_+\) centered at the short-axis point, \(\omega=.60\), the true terminal oval has \(\int\varphi\kappa/\omega<.040625\). This uses the original support radius .24, aspect parameter .035 and horizontal semi-axis factor exceeding 1.10.

Write \(S(r)=10r^3-15r^4+6r^5\). In both archived rows the first varying canonical segment is \(w=aS(s/i)\). The exact input dyadics satisfy
\[
 3.88<-a<4,\qquad .089<i<.102 .
\]
Both 112-bit tail enclosures give \(2.9<\chi<3.1\); the numerators of their lower and upper endpoints, in units \(2^{-112}\), are
\[
 [15821938838444968410501702095482115,\ 15821939003083493241118761388225074],
 \quad
 [15201386269654038161605370573679948,\ 15201386711115299965590558826807598].
\]
These bounds and the dyadic profiles are from the [official directed geometry job](https://github.com/Rogerhu12/math-research-public/actions/runs/46964156527/job/143760223072). Half-width only translates the caps.

At \(s_e=i/5<.0204\), \(S'(1/5)=.768\). On \([0,1/5]\), \(0\le S<.06\) and \(S'\) increases from zero. Hence
\[
 0\le q=w^2-aS'/(2i)<(.24)^2+4(.768)/(2\cdot.089)<18,\qquad
 q(s_e)>3.88(.768)/(2\cdot.102)>14.6 .
\]
This is the genuine inverse potential. Its reference column \(Y''=qY\) starts with \(Y=1,Y'=0\). The integral equation bounds \(1\le Y\le\cosh(\sqrt{18}s_e)<1.004\) and \(0\le Y'<18(.0204)(1.004)<.37\). For example \(\cosh z\le1/(1-z^2/2)\) for \(z^2<2\), by comparison of coefficients. From the [exact inverse meridian](R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md),
\[
 p=1/Y,\quad {dt\over ds}={\sqrt{\chi^2+Y'^2}\over Y^2},
 \qquad {pK\over B}={\chi^2 qY^3\over B(\chi^2+Y'^2)^2}.
\]
Thus \(p>.996,\ t_e<.0204\sqrt{3.1^2+.37^2}<.064\), and
\[
 (pK/B)_e>{2.9^2(14.6)\over5(3.1^2+.37^2)^2}>.25 .
\]
This whole open initial portion has \(K>0\), \(p_t\le0\). The exact weak window gives
\[
 {pK\over B}\le{\int\varphi\kappa\over\omega}
      +{2B\over\omega^2}\int_0^{t}p(v)\int_v^t{dz\over p(z)^2}\,dv .
\]
At \(t_e\) its right side is less than
\[
 .040625+{5(.064)^2\over(.60)^2(.996)^2}<.099 .
\]
The two bounds contradict each other before the first canonical ramp is one fifth complete. Neither its early sign change in a numerical Cauchy chart nor any high-order temporal projection is needed.

## A quantitative mixed-sign test for new shoulders

Suppose instead a changed canonical profile has the same flat inlet, \(2.9<\chi<3.1\), and at some \(0<s_e\le.0204\) has \(|q|\le20\) on \([0,s_e]\) and \(q(s_e)\ge11\). For a hypothetical path from its rotational reference, assume the second forms vary continuously along the path and the terminal state meets the thickness bound. The same terminal oval is excluded even if parts of that short interval now have negative intrinsic curvature. At \(s_e\) the intrinsic curvature is strictly positive, so the two principal curvatures there remain positive by continuity from the initial reference. Therefore \(l(t_e,u)\ge K(t_e)/B\) for all \(u\).

Use the two integrated Codazzi equations of the same weak window before discarding signs. Bound the meridional term in absolute value by \(B\,\operatorname{TV}(p)\) after normalization by \(\int\varphi\); bound the two integrations against \(\varphi''\) by \(4B\Xi/\omega^2\), using its total variation \(4/\omega\), \(\Xi=\int p\int p^{-2}\). These bounds need no sign of \(K,n,p_t\) before the endpoint. Comparison of the absolute Volterra series with the constant potential 20 gives \(|Y-1|\le\cosh(\sqrt{20}\,s)-1<.005\), \(|Y'(s)|\le20(1.005)s<.411\). Thus
\[
  p>.995,\quad p<1.006,\quad
  \operatorname{TV}(p)< {20(1.005)(.0204)^2\over2(.995)^2}<.0044,\quad
 t_e<.065,\qquad \Xi< {1.006(.065)^2\over2(.995)^2}<.00216 .
\]
The right side of the mixed-sign estimate is less than
\(.040625+5(.0044)+20(.00216)/(.60)^2<.183\). The left side exceeds
\(2.9^2(11)(.995)^3/[5(3.1^2+.411^2)^2]>.189\).
This second conclusion applies to new inputs only after their actual potential and tail scale meet these displayed hypotheses. It also explains why merely inserting a tiny negative patch inside an otherwise unchanged short positive shoulder need not repair this cap.

The directed full tubes of the three initial surfaces remain valid. The exclusion concerns this specific terminal oval, its straight clamped belt, its fixed material and its target reach. It leaves other closed flexes, other terminal waists and genuinely different reference metrics open.
