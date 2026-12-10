# A complete chiral cap with two intrinsic curvature jets at its parabolic orbit

On the [new normalized Frenet rim](R940-the-frozen-chiral-rim-has-varying-geodesic-curvature-and-is-replaced-by-one-exactly-constant-curvature-orbit.md) with member SHA256 26962c54494a9d0d1f18f6474791db6914d731a40fab1c61ec488c180b72917c, a single frozen support function defines a complete embedded \(C^2\) positive cap. Its boundary is marked by true arclength and has \(k_g\) equal to the exact binary value of \(-.13\). From the positive side \(K=0\), \(K_\ell=\gamma\) and \(K_{\ell\ell}=0\) at every boundary point, for the inward unit geodesic coordinate \(\ell\) and the exact binary value \(\gamma=.49\). Its entire convex auxiliary continuation has rolling radius greater than **.29999584**, the cap lies in the ball of centered radius **1.409475041**, and the complete upper-domain \(n\cdot P(X-.286n)\) exceeds **.00000451978**, \(P=\operatorname{diag}(1,1,1/100)\).

The third condition at the boundary is a genuine angular physical correction. Before that correction, the slope of \(|\nabla K|^2\) against \(K\) was below \(-209\) and above \(119\) on different true portions of this same boundary. Constancy of curvature profiles throughout the interior, a matching negative belt and the complete common-metric movie remain open.

## The new rolling body

For the actual curve \(X(u)\) of unit parameter period and its prescribed Frenet normal \(N\), put \(Y=X-r_0N\), \(r_0\) the stored binary value of .30. The fresh exact-period check verifies all dyadic knots and nine periodic repeated controls. The normalized normal uses \(X'\), \(X''\) and the prescribed \(k_g\), through an exact algebraic formula. All space derivatives are taken from that one curve.

At 02e97c459975e26b61006e03b12e70a42e2ffeae, run 48471368583/job 148896135164 certified one winding of the horizontal normal, a numerator above 1.12178662 in the unit parameter, and upper rim normal \(N_z<-.04415868\). On 16,384 local cells and up to 128 adjacent cells the intermediate products \(Y'(u)\cdot N'(v)\) exceed 3.41105224. Since \(Y'(u)\cdot N(u)=0\), two integrations give strict exposure on the local diagonal. On all 1,035,264 ordered distant original cells, \((Y(u)-Y(v))\cdot N(u)>8.62039\,10^{-5}\). This new trace genuinely exposes its rolling centers. The exact upper bound on \(r_0+\max|Y|\) is 1.409475025. The job saved these complete results before its separate thermal coefficient estimate encountered a wide denominator. Artifact 16365054634, 757 bytes, ZIP SHA256 fc4d82ae732bcd0a518f7e37dc4d445b37b8bb0b9998d6be8f087ef4d8d6011c.

Run 48471926638/job 148898023451 at 70c3756b087a78bf3d40768d3454c16d4ff24bda restored that complete exposure file and used centered Taylor ranges for the new Frenet jets. In \(y=v-b(\phi)>0\), it built the continuous thermal support of the [previous construction](R940-one-explicit-continuum-thermal-cap-matches-the-entire-chiral-parabolic-rim-and-has-a-directed-complete-rolling-radius.md) with this changed \(Y\), cutoff width .15, temperature \(2^{-36}\,I_{\min(y/.8,1)}(8,8)\), and cusp width \(\delta=2^{-145}\); below the rim use the continuous support \(r_0+\max Y\cdot n\). All decimal program parameters in this paragraph are their stored binary values. True bounds include \(C>.60757814\), \(|b_\phi|<1.364293,\ |b_{\phi\phi}|<680.917,\ |C_{\phi\phi}|<38,082,870\). The thermal tensor loss is below .00000414477, and the nonsingular cusp loss below \(2.44\,10^{-15}\). The raw result gives full rolling radius above .29999585523, centered radius below 1.409475032 and upper \(P\) flow above .0000045197907. Artifact 16366582833, 1,542 bytes, ZIP SHA256 c3b0cf9611c29f071f1e8ab0f03a118ff6f3c1fe1239434d1c7cfbf9860cdafe.

## The intrinsic coefficient controlled by a physical support change

Use true spherical distance \(t\) inward from the curve of normals and arclength \(x\) on that normal curve. Its metric is \(dt^2+H(x,t)^2dx^2\), \(H(x,0)=1\), and \(\chi=H_t(x,0)\). Let \(\tau,\nu\) be its positively oriented tangential and inward unit frame. Write \(a(x)t^{3/2}\) for the leading singular support term, \(d=3a/4\), \(s=\sqrt t\). For \(Q=\nabla^2_\sigma h+h\sigma\),
\[
 Q_{\tau\tau}=A+2\chi d s+O(s^2),\quad
 Q_{\tau\nu}=B+2d_xs+O(s^2),\quad
 Q_{\nu\nu}=d/s+D+O(s).
\]
Indeed the first spherical Hessian has \(H_t h_t/H\), and the second has \(h_{xt}/H-H_t h_x/H^2\). The smooth part is the exposed support with \(Q^0=r_0 I+Y'\otimes Y'/(Y'\cdot N')\) on the tangent plane. The uniform nondegenerate contact yields a normal-parameter Morse coordinate near the maximizing center. The thermal remainder is \(T(\tfrac12\log T+\log c(n,\sqrt T))\) there, apart from an exponentially flat tail, with regular positive amplitude. \(T=O(y^8)\) makes this remainder invisible to the displayed coefficients and to the differentiated expansion for \(K\). The dyadic degree-nine position has \(C^8\) traces, and the Frenet normal has \(C^6\) traces, sufficient for these derivatives.

Put \(e^2=A^2+B^2\). Then
\[
 k_1=(Ad)^{-1},\qquad
 k_2=-(AD+2\chi d^2-B^2)k_1^2,\qquad
 K=k_1s+k_2s^2+O(s^3).
\]
Here \(k_1,k_2\) denote expansion coefficients, not principal curvatures. The inward physical derivative at the edge is \(\gamma=e k_1^2/2\), fixed by the leading cusp. Calculate the physical gradient as \(Q^{-1}(\tau K,\partial_t K)\). Its constant term is \(k_1^2(-B,A)/2\). Its first-order tangential component is \(k_1d(k_1)_x-\tfrac32 B k_1k_2-d_xk_1^2\), and the inward component is \(\tfrac32 A k_1k_2+\chi d k_1^2\). Consequently the coefficient
\[
 \zeta=\lim_{K\downarrow0}\frac{|\nabla K|^2-\gamma^2}{K}
\]
changes by **\(-12 A\gamma^2\beta\)** if the support changes by \(\beta(x)t^2+O(t^{5/2})\): only \(D\) changes at the relevant order, by \(2\beta\). The limit is intrinsic, and equals \(2K_{\ell\ell}\) at the boundary because \(\nabla K=\gamma\,\partial_\ell\) there.

For the raw thermal support let \(k=N_u\cdot T/|X_u|\), \(m=N_u\cdot V/|X_u|\), \(q=m/k\), \(M=1+q^2\), \(A=1/(kM)\), \(B=-qA\), \(e=A\sqrt M\). Since \(e k_1^2=2\gamma\) everywhere, the explicit angular load simplifies to
\[
 \zeta_0=-6\gamma^2\det Q^0+
 \frac{2\gamma}{e}\left[(1-3M)\chi-\frac{q^2}{M}q_x\right].
\]
Here \(\chi=-N_{uu}\cdot\nu/|N_u|^2\); \(q_x=q_u/|N_u|\); and \(\det Q^0=r_0^2+r_0|Y_u|^2/(Y_u\cdot N_u)\). All are true boundary functions. In the convenient implementation coordinate \(y=v-b(\phi)\) one has \(y=G t+O(t^2)\), \(G=|N_u|/(\phi_u\cos v)\).

Run 48472172601/job 148898863070, source 1ce30dc4ef12ef30854129b5f863076740d6008c, enclosed the complete load on 16,384 cells with zero unresolved. Raw midpoint values at cells 74 and 217 belong to \((-209.684,-209.682)\) and \((119.345,119.347)\). Set \(B_*(\phi)=\zeta_0/(12A\gamma^2G^2)\). Directed whole-circle bounds on \(B_*, (B_*)_\phi,(B_*)_{\phi\phi}\) are respectively 600, 9,700,000 and 254,000,000, in absolute value. Artifact 16366632659, 499 bytes, ZIP SHA256 818785ac18f32ef5176546f7e1009a009023e3b3ee8c2af8b8c376f7f279fc6f.

## The signed correction is an actual thick cap

Use \(W=3/20\), \(\epsilon=2^{-160}\) and \(\psi(0)=\psi'(0)=0,\ \psi''(y)=2(1-y/\epsilon)^4_+\). Add
\[
 \delta h=B_*(\phi)(1-y/W)^5_+\,\psi(y)
\]
on \(y>0\), zero below. Its value begins with \(B_* y^2\); thus \(\zeta=0\) identically at the entire real boundary. The far derivative is at most \(2\epsilon/5\). The change of physical position at \(s_y=\sqrt y\) begins with \(2B_*s_y^2\nabla y\). Use \(s_y'=s_y-4B_*s_y^2(1-s_y/\sqrt\epsilon)^5_+/(3C)\) as the material depth at fixed \(\phi\). The previously proved cancellation of \(X_{s_ys_y}\), together with the common position and first derivative along the whole curve, preserves both mixed and tangential position traces. The global chart derivative loss is below \(7.632\,10^{-21}\).

On \(y\le\epsilon\) the positive rank-one term from the actual original cusp is at least \(5.503\,10^{23}\,dy\otimes dy\), covering the full signed \(2 B_*\,dy\otimes dy\) contribution. For \(y>\epsilon\) the latter is zero. The remaining global spherical tensor and position losses are below \(1.46\,10^{-38}\) and \(4.72\,10^{-43}\), including all derivatives of the far cutoff and the angular coefficient. Run 48472461978/job 148899821231 at e0584cd3fc1002b04baa735568229e59e3c04fa8 checked these bounds directly against the two attained source reports. Artifact 16366483209, 645 bytes, ZIP SHA256 2b7c679b5a41d06b2109e2833c2c04e7f3a79b591a021fb94e9e18e1534e1f6e. This is a fixed mathematical shape change; its size and the checked intrinsic jet describe different orders of derivative. No machine-scale metric claim on the interior follows from it.
