# Continuation with the actual terminal physical curvature ball and no terminal third-Wiener gate

2026-11-30, Astra-exact-e4c2051d-20261130. **Proved.** Use the real whole-even-root continuation, either pinned bridge, every selected cut, all ordinary jumps and both true terminal residuals of [R159](R159-charged-positive-continuation-through-both-pinned-bridges.md). For every \(s\in[0,1]\) its branch of zeros with input \(((1-t)g_s,(1-t)r_{B,b},(1-t)r_{C,b})\) continues to \(t=1\) or reaches equality in at least one of
\[
 L(T-Q_b)\le .0008,\qquad
 \|\gamma(T(c))\|_{A^0_\theta}\le10^{-9}/128,\qquad
 \|Z(T(R))\|_{A^0_\theta}\le9\,10^{-11}.
 \tag{1}
\]
Here \(L\) is R159's original body quantity and \(Z=P_{\perp,\theta}[(1/v)\circ\theta^{-1}-C_{\rm ref}]\) is the *actual terminal* input to the long curvature graph, with \(v=T_2(R),m=\Pi v,\theta=\phi+I[(v-m)/m]\). The center is the reference constant of that graph. No regularity threshold on \(T_1(R)\) or on terminal angular derivatives occurs in (1). The whole R159 terminal neighbourhood lies strictly inside (1). A sufficient directly testable condition for the last inequality, throughout the body cylinder, is
\[
             \|P_\perp\partial_\phi(T_2-(Q_b)_2)(R)\|_2\le 2.8\,10^{-9}.       \tag{2}
\]
This replaces the former simultaneous two-component \(A^3\) test by a purely even nonmean first derivative if one prefers a moving test; (1) itself only monitors a physical \(A^0\) value. The independent terminal mean still obeys its exact equation. Reaching \(t=1\) or coupling to a negative solution is open.

## True physical input, the scalar and the full signed secant

On the R159 body cylinder \(\|T-Q_b\|_{A^0}<8.96\,10^{-7}\), \(\|(T-Q_b)_\phi\|_{A^0}\le10^{-5}\) and \(|\Pi(T-Q_b)_2|<1.484\,10^{-7}\). At \(R\), the selected OHR estimates and the degree-384 support of \(Q_b\) consequently give, with \(y=v-m,\ j=v/m\),
\[
 5.8<|v|,|m|<7.002,\quad |m|<7.001,\quad
 \|y\|_\infty<8.97\,10^{-7},\quad \|y_\phi\|_\infty<1.001\,10^{-5},
 \quad \|j-1\|_\infty<1.55\,10^{-7}.
\]
The upper \(7.001\) on the mean follows also from the original global \(A^0\) bound. Real pullback/inverse-pullback \(L^2\) norms are \(<1.000001\). Since \(Z_\theta\circ\theta=-y_\phi/(jv^2)\), Cauchy--Schwarz on the nonzero fourfold modes gives
\[
 \|Z\|_{A^0_\theta}\le\frac{\pi}{\sqrt{48}}\|Z_\theta\|_2
 \le \frac{1.000001\pi}{5.8^2\sqrt{48}}\|y_\phi\|_2<.01350\|y_\phi\|_2.
\]
OHR gives \(384\|(Q_b)_{2,\perp}(R)\|_{A^0}<3.84\,10^{-9}\), proving (2). On the old \(9\,10^{-10}\) terminal \(A^3\) ball its contribution to the left of (2) is at most \(9\,10^{-10}(4/125)\). Hence the old gate lies strictly inside the new one. Arbitrary smooth high modes in the even trace can satisfy (2) while exceeding the old \(A^3\) radius; small odd-only endpoint variations have no effect on \(Z\). These comparisons describe the state domains and make no assertion that a particular forced solution crosses a former boundary.

The [zero-width true graph, QN.26--29](R144-supplement-actual-whole-positive-high-inverse-in-a-full-tail-neighbourhood.md), is holomorphic on \(\|Z\|_{A^0}<10^{-10},\ \|b\|_{A^0}<10^{-11}\) with both holonomy means, where \(b=|D_\theta|^2 f_B\). On (1) its actual \(b\) has the FHC \(H^{2961}\) bound. Insert \(z=9\,10^{-11},\ b=2^{-60}\) in QN.29. The four *raw \(L^2\)* module constants \(T,C,U,V\) are respectively below \(.0012,.00015,.000134,.00001675\). These use no bound on \(\|Z_\theta\|_{A^0}\). Fixed smaller Cauchy radii, for instance \(4\,10^{-12}\) in \(Z\) and \(4\,10^{-12}\) in \(b\), remain available for higher finite parameter derivatives.

For two smooth zeros of the new shooting problem (specified below), initially use their unprojected true terminal graphs \((U_i,v_i)\). Write \(\mathcal B_i= (U_i/v_i)\circ\theta_i^{-1}\) and \(\mathcal C_i=(1/v_i)\circ\theta_i^{-1}\). The real physical secant [NS.(2)](R150-nonlinear-true-positive-secant-energy-and-selected-height-uniqueness.md) holds with precisely the original coefficients, by the raw \(L^2\) constants and convexity in the *physical* pair \(Z,b\). Put \(Y=\|\Delta y\|_2,z_0=|\Delta m|,V_0=Y+z_0,U_0=\|\Delta U\|_2\). The exact inverse-angle derivative QN.23 on the linear moving \(v\)-segment, which requires only \(j,|v|\) and \(v_\phi\) here, costs
\[
 \|\Delta Z\|_2\le
 \frac{1.000001}{5.8^2}\left(1+\frac{1.001\,10^{-5}(1+1.000001)}{4(5.8)}\right)V_0<.03V_0 .
\]
This segment is used only to compare the real reciprocal, without evaluating the long graph on intermediate moving profiles. It gives the same separate scalar inequality NS.(3).

To compare physical angles we only need the *\(L^2\)* slopes of the unprojected graph. We have \(\|(\mathcal C_i)_\theta\|_2<3.0\,10^{-7}\). The relation \(J_\theta\mathcal B=-Q_\theta Z+d(Z,b)+r_B\), differentiated once by real translation, gives
\(\|\mathcal B_\theta\|_2<5\,10^{-7}\). Indeed \(Q_\theta\) has norm \(<1.501\), the two module estimates above apply, the selected \(b_\theta\) has the FHC bound, and \(\|(1-t)r_{B,b}\|_{H^1}<2.01\,10^{-10}\). For this last bound use [OHR](R149-supplement-strong-physical-outer-residuals-and-complete-independent-right-hand-sides.md) at zero height, then integrate the original \(H^1\) height derivative on the *fixed original* \(Z_b\) chord \(s b_b\) using QN.25--31 and FHC. The needed first translation identity for \(d\) on smooth trial data follows in \(L^2\) at smooth \(Z,b\) by differentiating their actual translates; uniformity of the resulting bound uses only \(L^2\) on \(Z_\theta\). The odd physical \(\mathcal B\) is nonmean, so \(\|\mathcal B\|_\infty<2.27\,10^{-7}\) and \(\|U\|_\infty<1.60\,10^{-6}\).

The exact mean-zero primitive satisfies \(\|I\|_{2\to\infty}\le\pi/\sqrt{48}\). Hence \(\|\theta_1-\theta_0\|_\infty<.079V_0\). For \(G=\mathcal B_1,\mathcal C_1\), integrate \(G'\) along the linear interpolation of the two angle maps; their convex Jacobians remain \(>1-1.55\,10^{-7}\). This bounds the pullback difference by \(1.000001\|G'\|_2(.079 V_0)\). Using also \(\|1/v_0-1/m_0\|_\infty<2.67\,10^{-8}\), the exact product identities in NS.(4) give
\[
 \|C_0^\sharp\Delta\mathcal B-\Delta U/m_0\|_2\le2\,10^{-7}(U_0+V_0),
 \qquad
 \|C_0^\sharp\Delta Z+\Delta y/(m_0m_1)\|_2\le2\,10^{-7}V_0 .
 \tag{3}
\]
For the second use \(|1/(v_0v_1)-1/(m_0m_1)|\le2(8.97\,10^{-7})/5.8^3\) and subtract the *exact* two inverse means. The fourfold kernel in [N.15--18](R133-supplement-final-regular-negative-window-and-height-ports.md) has raw conjugation cost \(K_0=\|j_x\|_\infty/\min j+(1+\pi)\|j-1\|_\infty<3\,10^{-6}\) with \(x=4\phi\). This uses no higher angular derivative. Substituting (3) and the physical secant into the same once-pulled-back row gives
\[
 \|J_\phi\Delta U+p_1\Delta y\|_2
 \le10^{-5}U_0+.0003V_0+.001F_B+7.1D_B,\qquad p_1=q_*/(-m_1).
\]
For instance the \(U_0\) coefficient is bounded by
\(7.001(2\,10^{-7})+3\,10^{-6}(1+7.001\,2\,10^{-7})\).
The \(V_0\) coefficient is at most
\(7.001[1.000001(.0012+2^{-512})(.03)+(1+1.5+3\,10^{-6})2\,10^{-7}]\).
Keep the unprojected \(U_0\) until absorption. Writing \(P=\|J_\phi\Delta U+p_1\Delta y\|_2\), the odd Hilbert isometry gives \(U_0\le P+.2Y\). Thus \((1-10^{-5})P\le .000002Y+.0003V_0+.001F_B+7.1D_B\). The independent scalar inequality NS.(3) gives NS.(5) for the *whole* graph before any projection. The actual charged coefficient \(q(R)<.216288\), \(1/8<p_1<1/5\) by the original strict margin and the above bound on \(m-m_b\); therefore the signed flux and height absorption of R159 remain valid with their original constants. For a projected terminal problem use \(J_\phi P_N=P_NJ_\phi\) and \(P_N\Delta y=\Delta y\) to bound the finite left side by this already absorbed full \(P\). The even and scalar slots are already the full retained values. This also proves uniqueness of strong genuine zeros throughout (1), with no use of an independent bound on either true third angular derivative.

## Uniform high compactness on the enlarged value domain

We give details because an \(A^0\) input ball alone would not give a high response by a linear Moser estimate. Work first on one smooth finite shooting zero. There is no derivative restriction on its terminal state beyond the uniform first-slope body bound above. Put \(M=1+\|v(R)\|_{H^6}\). For multiplication by a derivative of a moving smooth coefficient \(v,j,j^{-1},v^{-1}\), or by a derivative of the physical \(Z\), we may use the following list. Each basic coefficient has uniformly bounded \(H^1\), and \(H^6\) norm \(\le C M\). For reciprocals in the moving angle this follows by differentiating the rational functions through order six under \(|v|,|m|>5.8\). For \(Z\) in its own physical angle, apply \((j^{-1}\partial_\phi)^i\) to \(v^{-1}\), \(i\le6\), then change the bounded measure. In these expansions the only single order-six factor is linear in \(\partial^6 v\) with uniformly bounded coefficient. For a product of at least two positive derivatives of total order at most six, put one factor in \(L^2\) and the others in \(L^\infty\). Interpolation of the original moving \(v\) between \(H^1\) and \(H^6\), putting \(3/4\) derivative into the one-dimensional embedding for each \(L^\infty\) factor, bounds such a product by \(CM^{19/20}\). Indeed an order \(i\ge1\) factor has exponent \((i-1)/5\) in \(L^2\) and \((i-1/4)/5\) in \(A^0\) or \(L^\infty\). With \(\ell\ge2\) positive orders \(\sum i\le6\), their sum of exponents is at most \((6-1-(\ell-1)/4)/5\le19/20\). A single factor of order at most five costs at most \(M^{19/20}\) even in \(A^0\). This also proves the claimed \(H^6\) bound for the reciprocals and \(Z\) from the original \(v\) without assuming it for intermediate unknowns. The list and its exponents then apply to \(Z\) by interpolation in physical angle. The fixed \(r_B\) and selected \(b\) have uniform \(H^8,H^9\) (in fact much more) throughout.

Differentiate \(U=v(C\mathcal B)\), \(J_\theta\mathcal B=-Q_\theta Z+d(Z,b)+r_B\), six times. Use the true translation rule for \(d(Z,b)\) in its own physical angle, with Cauchy differentiation of the bounded one-\(L^2\)-direction module on the uniform smaller function-parameter disks above. Each multilinear term with several differentiated \(Z\)'s uses one in \(L^2\) and the others in \(A^0\). Differentiating \(C\) supplies only powers of \(j\) and its ordinary derivatives; differentiating \(C^{-1}\) uses the preceding \(j^{-1}\partial_\phi\) rule. All outside moving multiplier factors with positive derivatives may use \(L^\infty\) when a physical input carries the \(L^2\) factor. If every physical input is undifferentiated, \(\mathcal B\) is known in \(L^\infty\), or is a bounded operator applied to fixed smooth data; for a term with only differentiated fixed \(b,r_B\) inside and moving factors outside, put the physical output in \(L^2\). In this last case the total number of positive derivatives left on the moving factors is at most five. Thus, except for terms with all six derivatives on a *single* variable, the bounds just proved give \(C M^{19/20}\). For a single positive factor of order at most five the same estimate applies, including terms produced by differentiating an angle Jacobian.

The full single-direction order-six part is exactly [RE.(2)](R150-nonlinear-tame-physical-angular-inverse-through-the-regular-endpoint.md), with \(U/v=C\mathcal B\) and with \(\partial^6 v\) as its input, as follows equally by differentiating the displayed reciprocal and graph formula. Its physical \(D_Zd\) costs \(<.0012\) once. Here the \(j^7,j^{-8}\) multipliers differ from one by \(<1.3\,10^{-6}\), both compositions have norm \(<1.000001\), \(K_0<3\,10^{-6}\), and \(\|U/v\|_\infty<2.27\,10^{-7}\). The comparison to \(-p_1J_\phi^*\) therefore still costs \(<.0004\), from \(.0012(1.00001)/5.8\) plus the errors of the two multipliers, Hilbert conjugation and \(U/v\). Subtracting the fixed smooth reference and projecting the odd output gives, with \(h=T-Q_b\),
\[
 \|J_\phi\partial^6 h_1(R)+p_1\partial^6h_2(R)\|_2
       \le .0004\|\partial^6h_2(R)\|_2+C(1+\|v(R)\|_{H^6}^{19/20}).
\]
The constants are uniform in \(N,t,s\). The fixed raw bound on \(v(R)\) and scalar Young make the right side \(\le .01\|\partial^6h_2(R)\|_2+C'\). This is exactly the separated regular-end sign required by R159's version of RE.(6). The bulk differentiated inequality PC.(3) needs only the original first angular body bounds, the fixed trial and a uniform \(H^6\) source. These hold throughout (1) by R159 for all \(s,t\). Its \(L^2H^6\) term is absorbed by the strict \(1/6\) subelliptic gain as in R159. Thus the uniform \(M_6\) compactness, including the closed terminal trace, holds on the enlarged closed value domain. The unprojected terminal graphs share the same \(H^6\) bound by their full even input and the displayed inequality before projection.

## The degree in the original square problem

At a finite flow endpoint use *its actual* \(m=\Pi v\) and \(y=v-m\) to evaluate \(Z(v)\). In place of an implicitly normalized scalar, take the explicit residual
\[
 1/m-(C_{\rm ref})_0-c_0(Z,b)-(1-t)r_{C,b}.
\]
Construct the true physical odd graph \(U=v C J_\theta^*[-Q_\theta Z+d(Z,b)+(1-t)r_{B,b}]\) with this same actual \(m\), then enforce the \(N\) odd rows \(u=P_N U\). At a zero this is exactly the previous nonlinear chart including its independent mean and the true finite-radial-length long graph. The square equations are defined on the open physical curvature ball, where \(b\) is the PC auxiliary true-height return. This permits testing the value of \(Z\) directly without any assumption that a moving \(v\)-segment stays in that physical domain. At the pinned \(T_s\) their differential is nonsingular: the mean derivative in the former chart is equivalent by a nonzero scalar factor (or apply the homogeneous signed energy directly), and the projected homogeneous odd and mean rows imply the zero field by the coercivity above. This supplies the initial local degree at the original exact starting zero.

The PC/R159 Galerkin degree argument now applies up to first contact in (1). Both cut admissions are paid there exactly as in R159 (the low cut value is monitored, the high cut bound uses the same body and supported volume). The compactness just proved gives sequential convergence in \(C_r H^\sigma\) for \(\sigma<11/2\) and in the terminal \(H^{\sigma'}\) for \(\sigma'<6\). The moving inverse-angle and its physical \(A^0\) output are continuous in these topologies, for example by strong \(H^2\) convergence followed by composition and \(H^1\hookrightarrow A^0\). Hence equality of the new terminal gate passes to a true contact. The old proof of uniqueness and of a joint neighbourhood at the pinned starts uses the surviving secant, uniform high compactness and strict room, and holds here as well. This proves (1) on the full genuine continuation interval. The newly permitted state domain measures the outer quantity used by the original cap; it does not supply its value at the unforced parameter.
