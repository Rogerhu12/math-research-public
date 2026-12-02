# Two fixed physical seams constrain every interpolation

Let \(M\) be any compact embedded \(C^2\) surface containing the true protected ribbon \(P(s,u)=\gamma(s)+uB(s)\), \(|u|\le i\), and matching the unchanged analytic parent outside the outer seams \(u=\pm w\), \(w>i\). The assumed matches include the physical points and tangent planes. Label the outer seam at sign \(\sigma\) by
\[
 y(s)=P(s,\sigma w)+z_\tau(s,\sigma w)N(s)
\]
with the actual zero of \(S_\tau\) on the Frenet column. For arbitrary two distinct fixed seam points \(x,y\), the reach of every such interpolation satisfies
\[
 \operatorname{reach}(M)\le \frac{|y-x|^2}{2|\nu_x\cdot(y-x)|}
\]
whenever the denominator is positive. Indeed for each \(r<\operatorname{reach}(M)\) both tangent balls with centers \(x\pm r\nu_x\) and open radius \(r\) omit the surface. Expand their inequalities, take the stronger sign, and send \(r\) to the reach. The orientation of \(\nu_x\) is immaterial. The reversed pair is independent and can be stronger. This applies also to two other points both on the same fixed seam.

At the same true longitudinal label with \(x=P(s,\sigma i)\),
\[
 y-x=\sigma(w-i)B+z_\tau N,\qquad
 \nu_x=(N+\sigma iT)/\sqrt{1+i^2}.
\]
This gives the explicit upper \(((w-i)^2+z_\tau^2)\sqrt{1+i^2}/(2|z_\tau|)\) for \(z_\tau\ne0\). A rigorous upper \(U\) and independent lower \(D_0\) for the true protected points' diameter with \(10U<D_0\) exclude **every** interpolation of the specified fixed seams at the required thickness even if its physical diameter is optimized. Adjusting the outer physical seam, the protected width, or the analytic parent defines a new input. The returned spline samples and floating entropy roots nominate fixed addresses. They become geometric upper bounds only after validation on the genuine surface. The independent protected chord lower can already be obtained by dyadic interval arithmetic on the certified cloud \(C+r n\), using the fact that \(P\) is affine in \(u\) and subtracting the propagated two-position error.
