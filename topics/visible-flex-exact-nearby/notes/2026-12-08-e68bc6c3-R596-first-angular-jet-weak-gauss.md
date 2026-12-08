# A first-order meridional weak formula at two free polar cuts

Use the positive material shooting sign \(+w^2FJ\) of R590 and R596. Put \(r=\sqrt{2v}\), \(p=v_\tau\), \(a=v_\theta\), \(u=w_\tau/w\), \(W=r^2-(p^2+a^2)/w^2>0\), \(J=W^{-3/2}\), and \(Q=w^2r^2-a^2=w^2W+p^2\). The two cuts are ordered from south to north. All angular integrals use \(d\theta/(2\pi)\); brackets denote the north trace minus the south trace. Define
\[
 P=\frac{p(w^2-a_\theta)/Q-u}{\sqrt W},\qquad
 A=\frac{p(p_\theta-ua)}{Q\sqrt W}+\frac{w^2a\sqrt W}{r^2Q},\qquad
 V=\frac{w^2\sqrt W}{r^4}-\frac{pP+aA}{r^2}.
\]
For every material \(H^1\) test \(\varphi\) the exact bulk identity is
\[
 \int w^2FJ\,\varphi=\int(P\varphi_\tau+A\varphi_\theta+V\varphi)
             -\left[\int P\varphi\,\frac{d\theta}{2\pi}\right].
\]
Moreover \(\partial_pP=-CJ\), where \(C=(a_\theta+up)/w^2-1\). Adding the two original signed polar primitive rows therefore replaces \(P(p)\) in the displayed boundary bracket by \(P(p_{\rm cap})\). Here \(p_{\rm cap}\) is the actual polar response for the given Dirichlet trace, expressed in the increasing material \(\tau\) orientation. This equality includes the constant angular mode. A metric variation at the northern cut also varies its response. The original frozen exterior column and two scalar gauges retain their given actions.

To prove the identity use the metric \(\gamma=(w^2(d\tau^2+d\theta^2)-dr^2)/r^2\). Its coframe is \(e^1=f\,d\tau,\ e^2=b\,d\theta+c\,d\tau\), with
\[
 f=\frac{w^2\sqrt W}{r\sqrt Q},\quad b=\frac{\sqrt Q}{r^2},
 \quad c=-\frac{pa}{r^2\sqrt Q}.
\]
For the orientation \(d\tau\wedge d\theta\) the connection equations \(de^1=-\Omega\wedge e^2,\ de^2=\Omega\wedge e^1\) give
\(\Omega_\theta=(c_\theta-b_\tau)/f,\ \Omega_\tau=(f_\theta+c\Omega_\theta)/b\). Differentiating the coframe expressions with \(a_\tau=p_\theta\) gives \(\Omega_\theta=rP,\ \Omega_\tau=-rA\); the terms multiplying \(a_\theta\) in \(A\) cancel by \(Q=w^2W+p^2\). The curvature equation is \(d\Omega=K_\gamma fb\,d\tau\wedge d\theta\). Insert the original Gauss identity \(r w^2FJ=(1-K_\gamma)fb\) and integrate \(d\Omega\) against \(\varphi/r\). The derivative of \(1/r\) supplies the second term of \(V\). The only radial boundary flux is the displayed bracket. For piecewise smooth inputs with continuous \(p,a,a_\theta\) the interior traces of \(P\) agree. Approximation in \(H^1\) extends the test class to continuous, elementwise polynomial waves even when their radial derivative has jumps.

In particular there is an exact reverse Taylor formula along any admissible segment of scalars and radial log metrics with \(r,W>0\) whose end traces stay in the complete nonlinear polar graph domain. Differentiate the three displayed coefficients and the two response-dependent boundary brackets twice along the segment, and integrate with the reverse Taylor weight. The interior coefficients depend affinely on \(v_{\tau\theta},v_{\theta\theta}\); their other arguments are only \(v,p,a,w,u\). No second radial derivative of either the scalar or the log metric occurs. For a degree-138 low displacement \(y\) one has \(\|y_{\tau\theta}\|_2\le138\|y_\tau\|_2\) and \(\|y_{\theta\theta}\|_2\le138\|y_\theta\|_2\). With a bounded test and bounded first derivatives these estimates permit products of two first variations to be integrated by Cauchy–Schwarz. The two original response-dependent trace variations must still be included. A numerical enclosure of these directional Taylor integrals is a separate step.
