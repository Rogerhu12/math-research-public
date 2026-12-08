# A low-mode test for the material Hessian on a complete matching direction

Let \(r,s\) be two real, continuous meridional trials with physical angular frequencies \(3j\), \(0\le j\le354\). They can be piecewise polynomial in time. Let \(z\) be the actual field correction of degree 24 at R580, excluding the prescribed shell \(\xi d_1A_3\). The joint material energy gives \(\|z\|_{H^1}<4.505093\,10^{-11}\). The following first-variation identity uses the original field and fixed original metric. It gives a signed test for this part of the operator change. The shell, metric, nonlinear remainder, residual potential and polar response are separate terms in a complete application.

Write \(p=v_\tau\), \(a=v_\theta\), \(W=2v-(p^2+a^2)/w^2\), \(J=W^{-3/2}\), and \(u=(\log w)'\). Let
\[
 T=r_\tau s_\tau,\quad U=r_\tau s_\theta+r_\theta s_\tau,\quad V=r_\theta s_\theta,\qquad
 H=-J(C T-M U+X V+2krs),\quad N=-3H/(2W).
\]
The field entries are \(C=(v_{\theta\theta}+up)/w^2-1\), \(M=(v_{\tau\theta}-ua)/w^2\), \(X=(v_{\tau\tau}-up)/w^2-1\). Put \(A=-JT/w^2\), \(B=JU/w^2\), \(D=-JV/w^2\). With the normalized angular pairing and \(d\tau\) in the meridian, the exact total first variation is
\[
 \int \delta_z H=
 [\langle D,z_\tau\rangle_\theta]_S^N+
 \int\big\langle L_0 z+L_t z_\tau+L_\theta z_\theta\big\rangle_\theta\,d\tau ,
\]
where
\[
 L_0=2N,\qquad
 L_t=-2pN/w^2+u(A-D)-B_\theta-D_\tau,\qquad
 L_\theta=-2aN/w^2-uB-A_\theta .
\]
Indeed the Hessian part before integration by parts is
\(Az_{\theta\theta}+Bz_{\tau\theta}+Dz_{\tau\tau}+u(A-D)z_\tau-uBz_\theta\).
Integrate the first two terms around the circle and the third in time. Only \(D\) needs continuity in time. Its two angular trial derivatives have the same trace from both sides of each finite meridional node, including the gauge anchor. Hence the internal traces cancel even when \(r_\tau\) or \(s_\tau\) jumps. The remaining density variation equals \(N(2z-2(pz_\tau+az_\theta)/w^2)\). In evaluating \(D_\tau\) one may use \(W_\tau=-2(pX+aM)\), which follows from the definitions above.

Project \(L_0,L_t\) onto the even modes through 24 and \(L_\theta\) onto the odd modes through 24. After subtracting the two cut terms, the absolute value is at most the *one* energy bound on \(z\) times the joint \(L^2(d\tau\,d\theta/2\pi)\) norm of these three projected rows. Differentiation in \(\theta\) commutes with projection. Consequently the derivatives of \(A,B\) in these rows need physical frequencies no larger than 72. The cut terms use the individual R580 trace bounds on \(z_\tau/w^2\). The inequality applies to off-diagonal pairings as well as to an individual quadratic form.

An optional tighter one-dimensional bound keeps the correlation of the first and third rows. Form the even cosine coefficients of \(f=L_0-\partial_\theta L_\theta\) and \(g=L_t\). For any chosen vector of real meridian functions \(b_j\in H_0^1\) the interior functional is unchanged on replacing \((f_j,g_j)\) by \((f_j+b'_j,g_j+b_j)\). Pair with the actual cosine coefficients of \(z,z_\tau\). The squared multiplier for the material energy is at most
\[
 \sum_{j=0}^{24}w_j\int\left(\frac{|f_j+b'_j|^2}{1+9j^2}+|g_j+b_j|^2\right)d\tau,
 \qquad w_0=1,\quad w_{j\ge1}=1/2 ,
\]
with the same normalization on \(z\) and its physical cosine coefficients.

For an eventual second-order enclosure put \(t_1=2z-2(pz_\tau+az_\theta)/w^2\), \(t_2=-(z_\tau^2+z_\theta^2)/w^2\), \(W_*>0\) below the full segment in \(W\), and \(K_0=H/J\). With \(K_1\) the (exactly linear) variation of \(K_0\), the absolute remainder before integration is at most
\[
 |K_0|\left[\tfrac32 W_*^{-5/2}|t_2|+\tfrac{15}{8}W_*^{-7/2}(|t_1|+|t_2|)^2\right]
 +\tfrac32 |K_1|W_*^{-5/2}(|t_1|+|t_2|).
\]
This follows by Taylor's formula for \(W^{-3/2}\). It contains no third derivatives of the unknown meridian.

For the independent metric component of a prescribed radial direction \(g\), hold \(v\) fixed and put \(w_s=w e^{sg}\), \(u_s=u+sg'\), \(k_s=-u_s'\). At \(s=0\) its signed integrand is
\[
 N\,2g(p^2+a^2)/w^2 -J\big(\dot C\,T-\dot M\,U+\dot X\,V-2g''rs\big),
\]
where \(\dot C=-2g(C+1)+g'p/w^2\), \(\dot M=-2gM-g'a/w^2\), \(\dot X=-2g(X+1)-g'p/w^2\). They follow by differentiating the three material entries at fixed \(p,a\). The R580 shell derivative adds the preceding field variation evaluated on the known \(z=d_1 A_3\) to this metric derivative with \(g=d_1\). The same single parameter multiplies their sum before taking an absolute value. The other physical metric column uses its own fixed radial integral.

[Locked field and cut jets](2026-12-07-e68bc6c3-R580-interior-physical-lock.mjs) · [Full meridian trial reconstruction](r508_physical_material_integral/material_terminal_small_traces.py)
