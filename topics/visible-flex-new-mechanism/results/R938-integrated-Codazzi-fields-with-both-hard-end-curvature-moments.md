# R938. Exact integration of both Codazzi equations with both hard end traces on the entire periodic bridge

## One scalar field and the two radial integrals

On the same R924 first bridge use $g=ds^2+D(s)^2d\phi^2$ and write the orthonormal second fundamental form as $S=(k,\omega;\omega,A)$. The two linear Codazzi equations from the full-period Darboux formulation take the divergence form
$$
 (D^2\omega)_s=D k_\phi,\qquad (DA)_s=D'k+\omega_\phi.             \tag{1}
$$
Thus the real periodic scalar $k(s,\phi)$ can be used as the only unknown field. The left Enneper germ gives the two initial data. Determine $\omega$ and $A$ by ordinary radial integration, with no division by $k$ and no assumption on the sign of $K$. If $e=\operatorname{ax}(F_\phi F^T)-F(DA,-D\omega,D')$, $N=T\times b$, and $Z=X_\phi-Db$, the preceding angular-defect identity now reduces to
$$
 e_s=D(K-kA+\omega^2)N,\qquad Z_s=e\times T.                       \tag{2}
$$
In particular an enclosure of the scalar Gauss residual yields
$$
 \frac{|Z(s,\phi)|}{D(s)}\le
 \frac{1}{D(s)}\int_0^s(s-u)D(u)|K-kA+\omega^2|(u,\phi)\,du .
$$
It is also possible to exploit the vector sign cancellations in the exact two integrations in (2). Neither estimate replaces the actual terminal position and frame boundary equations or the all-pair physical measurement of the resulting embedded surface.

## Matching the complete right-end curvature trace

Use complex Fourier coefficients $f_n$, with $f_{-n}=\overline{f_n}$, and put $H(s)=\int_s^L D^{-2}$. For every $n\ne0$ put $v_n=D'/D-n^2H$. With subscript $0$ or $L$ denoting actual hard end values, the following two moments of the scalar mode imply the prescribed $\omega_n,A_n$ at the right end:
$$
 \int_0^L D k_n = \frac{D_L^2\omega_{n,L}-D_0^2\omega_{n,0}}{in},
 \quad
 \int_0^L Dv_n k_n =
 D_L A_{n,L}-D_0 A_{n,0}-inD_0^2\omega_{n,0}H(0).                 \tag{3}
$$
Indeed, write $I(s)=\int_0^sDk_n$ and $J(s)=\int_0^sDv_n k_n$. Integrating (1), including the changing $\omega_n$ in the second equation, gives
$$
 D^2\omega_n=D_0^2\omega_{n,0}+inI,\qquad
 DA_n=D_0A_{n,0}+inD_0^2\omega_{n,0}(H(0)-H(s))+J+n^2H(s)I.
$$
Here $H(L)=0$. For $n=0$, $\omega_0$ vanishes identically since it vanishes on the original hard germs. The only moment is $\int D'k_0=D_L A_{0,L}-D_0 A_{0,0}$. The held Enneper second form has $k=p\cos2\phi,\omega=-p\sin2\phi,A=-p\cos2\phi$, $p=2/(a(1+r^2)^2)$, on each hard collar. The fixed tilt and displacement of the second collar are rigid and leave those intrinsic-frame coefficients unchanged.

Choose a smooth weight $w$ that vanishes with its first two derivatives on both hard collars and is strictly positive between them. For example use the product of the prescribed quintic rising cutoff after the left collar and its falling counterpart before the right collar; it is $C^2$ and piecewise analytic. Put $M=\int w,\ \mu_n=M^{-1}\int wv_n,\ \sigma_n^2=M^{-1}\int w(v_n-\mu_n)^2$. These real numbers have $\sigma_n>0$ for every positive integer mode. In fact
$$
 v_n'=(DD''-(D')^2+n^2)/D^2.
$$
At the exact end of the left hard collar, $DD''-(D')^2=-1-8r^4/(1+r^2)^2$ lies strictly between $-3$ and $-1$ since $0<r<1$. No positive integral square cancels it. Continuity of the fixed second radius trace gives a one-sided interior interval where $v_n$ varies and $w>0$. The mean-mode integral $\int w(D')^2$ is positive by the same open germ, where $D'>0$.

Start with any $k_n$ equal to the hard germ on both end collars. Write $d_1,d_2$ for the two deficits in (3). The correction
$$
 \delta k_n=\frac{w}{D}\left(\frac{d_1}{M}+
                 \frac{d_2-\mu_n d_1}{M\sigma_n}\frac{v_n-\mu_n}{\sigma_n}\right)
$$
has exactly the two missing moments. For $n=0$ add $wD'd_2/\int w(D')^2$. The negative Fourier coefficients take the corresponding conjugates. The corrections preserve the complete hard $k$ germs. Equation (1), integrated forward on the left and backward on the right, consequently reproduces **all three components** of the old shape tensor on both open Enneper collars. This imposes the true terminal curvature and its full angular dependence before any nonlinear fit. It leaves a real boundary-value problem for the finite displacement and the spatial endpoint frame. Preserving the two curvature moments alone does not enforce the six-dimensional endpoint pose.

## The same full registered shell

The numerical option uses 36 real radial/Fourier directions including modes zero through six. Tensor-product positive Gaussian quadrature evaluates the moment projections and their partial integrals. The complete array of terminal moment discrepancies, the one scalar Gauss residual, the two differentiated Codazzi samples, and the two raw terminal pose errors have separate meanings. The analytic moment identities hold for the exact integrals. Floating-point projections and integration on a fixed finite mesh require their own stored debits. The numerical basis makes the original Enneper values exact at each marked hard endpoint independently of those integration debits.

This option uses the same rigid pose closure, exact hard endpoint jets, fixed periodic surface representation, second and third shoulders, moving material amplitudes, and marked stationary body as the preceding Darboux calculation. Its physical surface after pose closure is measured directly. Restricted signed steps compare the three actual metric entries on two sets of true labels and the actual ordered normal contacts. A full-shell step must also pass the original two-by-two observations. The fixed target and all stationary and mixed pair requirements are retained. The scalar equation in (2), the full terminal pose and the nonlinear physical requirements are still simultaneous unknowns of the construction.

## A six-number anchor closes the entire terminal circle for an exact solution

The exact terminal curvature moments yield $c_L=(D_L A_L,-D_L\omega_L,D'_L)$ equal to the prescribed right hard value at **every angle**. Put $Q=F_1F_L^T,\ d=P_1-X_L$. Then
$$
 Q_\phi=-Q[e_L]_\times,\qquad d_\phi=(Q-I)D_Lb_L-Z_L.              \tag{4}
$$
To verify the signs, use $F_{1,\phi}=F_1[c_L]_\times$, $F_{L,\phi}=F_L[c_L]_\times+[e_L]_\times F_L$, and $P_{1,\phi}=D_LQb_L$. Thus if the scalar Gauss residual vanishes throughout the bridge, the initial hard germ implies $e=Z=0$. Matching the frame and position at **one** right material point now forces equality of both complete right boundary functions. The collars and (1) extend this equality through the entire right open germ. In particular the exact bridge isometry reduces to one scalar equation for one periodic field plus six scalar right-pose conditions, after the linear terminal curvature moments have been discharged. This equivalence of boundary problems does not assert existence of a root or an embedded solution.

For explicit stability, let $I_0(s)$ and $I_1(s)$ be the angular suprema of $\int_0^s D|g|$ and $\int_0^s(s-u)D|g|$, where $g=K-kA+\omega^2$. Fix an angle $\phi_*$, $q_*=\|Q(\phi_*)-I\|_{\rm op}$ and $p_*=|d(\phi_*)|$. Every angle is at angular distance at most $\pi$ along the material circle. Equation (4) gives
$$
 \|Q-I\|_\infty\le q_*+\pi I_0(L)=:q,\quad
 \|d\|_\infty\le p_*+\pi[D_Lq+I_1(L)]=:p.
$$
The aligned world uses $\Delta=d+(Q-I)(X-X_L)$. In particular $|\Delta|\le p+q(L-s)$, and
$$
 |\Delta_\phi|\le D_Lq+I_1(L)+(L-s)I_0(L)+q\!\int_s^L (|D'|+D|\omega|+I_0(u))\,du .
$$
The last term follows by differentiating $T$ in angle and using $|T_\phi|\le|D'|+D|\omega|+|e|$. Substitution into the previous section's alignment estimate gives a complete angular/radial fixed-metric error bound from the one scalar residual and the single anchor. Numerical descendants retain the angular supremum over the evaluated mesh and the actual unknown integration remainders separately.
