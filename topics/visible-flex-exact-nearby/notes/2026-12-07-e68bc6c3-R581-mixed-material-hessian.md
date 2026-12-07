# Mixed second variations of the fixed physical Gauss row

Use material coordinates \(t,\theta\), \(g=w(t)^2(dt^2+d\theta^2)\), \(u=w'/w\), \(J=W^{-3/2}\). The conormal at each end has the original outward orientation. Write the three entries of the covariant Hessian before division by \(w^2\) as
\[
 H_{tt}(a)=a_{tt}-u a_t,\quad H_{t\theta}(a)=a_{t\theta}-u a_\theta,\quad H_{\theta\theta}(a)=a_{\theta\theta}+u a_t .
\]
Define \(M(a,b)=(H_{\theta\theta}(a)b_t-H_{t\theta}(a)b_\theta,\ H_{tt}(a)b_\theta-H_{t\theta}(a)b_t)\) and \(\omega=a_\theta b_t-a_t b_\theta\). Direct differentiation gives
\[
 M(a,b)-M(b,a)=(\omega_\theta,-\omega_t+2u\omega).
\]
It follows for every piecewise \(C^1\) radial cutoff \(\chi\) continuous across the knots and every material test \(\phi\) that
\[
 \int{\chi J\over w^2}(M(a,b)-M(b,a))\cdot\nabla\phi
 =\int{\omega\over w^2}
 [\,(\chi J_t+\chi'J)\phi_\theta-\chi J_\theta\phi_t\,]
 -\left[\langle\chi J \omega\phi_\theta/w^2\rangle\right]_S^N .
\]
The volume measure is \(dt\,d\theta/(2\pi)\). Both angular derivatives of the test that occur in integration by parts cancel. The connection term cancels the differentiated factor \(w^{-2}\). The identity extends to material \(H^1\) tests with finitely many angular modes by density, with the end trace taken before angular differentiation. For a cutoff vanishing at the two cuts the displayed end term vanishes. On a common polar interface with \(\chi=1\) it must be paired with the actual conormal or bounded.

For \(a=e\), an unknown correction, and \(b=h\), a selected smooth signed trial, let \(G_h=\|\nabla h/w\|_\infty\). The body commutation cost is at most
\[
 G_h\ \sup_{t,\theta}{\sqrt{(\chi J_t+\chi'J)^2+(\chi J_\theta)^2}\over w}
 \|\nabla e\|_2\|\nabla\phi\|_2 .
\]
Thus each mixed cofactor can place its Hessian on the explicit trial while retaining only first derivatives of the correction. Along a path of radial metrics the formula uses the actual \(u,w,J\) at each path parameter, with \(|\nabla J|/w=3W^{-5/2}|(\operatorname{Hess}_g v-g)\nabla_g v|_g\). The first trial in run 47925084955 has \(G_h<1.775\,10^{-11}\), before applying any control. This is an identity for the fixed weak equation; it changes neither the frozen exterior profile, the output coordinate, the base metric, nor its rotation. Terms depending on the metric parameter or the frozen profile, the full primitive and the pure \(e,e\) coefficient each retain their own Taylor estimates.
