# Frequency commutators of the actual beta amplitudes and Wronskians

Use the same R607 lock, actual R609 foot, and exact cosecant Jost amplitudes. On one angular Hardy group, compressed to absolute orders at least \(L\ge1\), let \(K\) be the positive order diagonal and \(T_f=P_LM_fP_L\). The actual beta cumulative-probability multiplier satisfies, for every \(0\le v\le1\),
\[
 \|[B_v(K),T_f]\|\le {2+4/\pi\over L}\|f'\|_\infty
 <{3.274\over L}\|f'\|_\infty.                         \tag{1}
\]
The derivative is in the normalized true foot angle. For the original Wronskian diagonal \(D_j=W_j\),
\[
 6j\le W_j<6j+2.55,\qquad
 \|[D^{-1},T_f]\|\le
 {\,\|f'\|_\infty/6+.142\|f\|_\infty\,\over L^2}.        \tag{2}
\]
These hold on any Fourier compression of this single sign with minimum absolute order \(L\). They do not say that two compressed Toeplitz multipliers commute.

For the true regular parent of one foot and angular group, the complete positive coefficient quantities defined below satisfy
\[
 \Phi_{\rm tot}<23400,\qquad \Psi_{\rm tot}<1920000000. \tag{3}
\]
They give an explicit \(L^{-2}\) weighted commutator remainder after retaining the exact Fourier-complement term. The other foot, temporal sign, mean, pure third derivative and polar/matching rows are not deleted. [R630](../results/R630-a-two-temporal-buffer-for-the-complete-physical-negative-wave.md) separately covers full physical returning histories.

## An analytic bound for the true cumulative probability

Put \(\nu=1/6,\ c=3/\Omega\). For \(\Re z>0\) define
\[
 B_v(z)={\Gamma(cz+1)\over\Gamma(cz+\nu)\Gamma(1-\nu)}
              \int_0^v t^{cz+\nu-1}(1-t)^{-\nu}\,dt.   \tag{4}
\]
On the real axis this is the cumulative distribution of
\(\operatorname{Beta}(cj+\nu,1-\nu)\), hence a positive diagonal contraction. All these multipliers commute with each other and with \(D\).

For \(x=\Re z\), the ordinary beta integral and
\(\Gamma(cz+1)=cz\Gamma(cz)\) give
\[
 \left|{\Gamma(cz+1)\over\Gamma(cz+\nu)}\right|
 \le |cz|{\Gamma(cx)\over\Gamma(cx+\nu)}.
\]
Take absolute values in the incomplete integral, then extend it to 1. The real gamma factors cancel exactly:
\[
                         |B_v(z)|\le |z|/x.           \tag{5}
\]
For each fixed \(v<1\), the incomplete integral is also bounded by
\(v^{cx+\nu}(1-v)^{-\nu}/(cx+\nu)\); the remaining real gamma ratio grows at most polynomially. Thus (4) decays along either of the rays below. At \(v=0,1\) its diagonal is zero or identity.

Use the two rays \(z=L/2+r e^{\pm i\pi/4}\), \(r\ge0\), oriented around \([L,\infty)\). Their bound (5) is \(\sqrt2\). On either ray,
\[
 \int_0^\infty {\!dr\over
 \operatorname{dist}(L/2+r e^{i\pi/4},[L,\infty))^2}
 ={\sqrt2(\pi+2)\over L}.                             \tag{6}
\]
Up to \(r=L/\sqrt2\) the squared distance is
\((r-L/(2\sqrt2))^2+L^2/8\), whose integral is
\(\pi\sqrt2/L\); the remainder is \(2/r^2\), integrating to
\(2\sqrt2/L\). On finite Fourier tests scalar Cauchy integration of the divided difference yields
\[
 [B_v(K),T_f]={1\over2\pi i}\int_{\mathcal C}
 B_v(z)(z-K)^{-1}[K,T_f](z-K)^{-1}\,dz.                 \tag{7}
\]
Close the contour beyond the finitely many scalar test indices; the decay for \(v<1\) removes that closing arc. Since
\([K,T_f]=-iT_{f'}\), (5)--(6) prove (1). The integral in (7) converges absolutely in operator norm with this bound, so density extends the identity without a contour crossing an unbounded spectrum. The negative angular sign reverses the derivative sign and has the same norm bound.

## The original Wronskian

The gamma reflection formula in the
[true signed first insertion](2026-12-09-e68bc6c3-R617-signed-first-insertion-on-the-finite-mask.md) gives
\[
 W_j=2\Omega{\Gamma(\kappa+1)^2\over
 \Gamma(\kappa+\nu)\Gamma(\kappa+1-\nu)},\qquad \kappa=3j/\Omega.
\]
Log convexity bounds each ratio
\(\Gamma(\kappa+1)/\Gamma(\kappa+s)\) from below by
\(\kappa^{1-s}\). Interpolating between \(\kappa+s\) and
\(\kappa+s+1\) bounds it from above by
\((\kappa+s)^{1-s}\). Thus their product is between \(\kappa\) and
\[
 (\kappa+\nu)^{1-\nu}(\kappa+1-\nu)^\nu
 \le\kappa+2\nu(1-\nu)=\kappa+5/18.
\]
The actual \(\Omega<4.59\) gives the first part of (2).
Write \(D^{-1}=(6K)^{-1}+R\), so
\(\|R\|\le2.55/(36L^2)\). The exact identity
\([K^{-1},T_f]=-K^{-1}[K,T_f]K^{-1}\), followed by
\(\|[R,T_f]\|\le2\|R\|\|f\|\), proves (2).
Here \(2(2.55)/36<.142\).

## The complete one-foot parent, with its true amplitudes

At fixed material time let \(u=x+3\sigma f_{\rm leaf}\) and
\(g_t(u)=zr_{\rm opp}U_{\rm reg}\). This is the actual density after changing the leaf measure to \(du/(2\pi)\):
\(\ell U_{\rm reg}/u'=zr_{\rm opp}U_{\rm reg}\).
For this temporal and angular sign put
\[
 F_t(u,v)=((1-w)/(1-vw))^\nu,\qquad
 w=e^{2i\rho\Omega s(t,u)}.
\]
Beta integration by parts, using \(F_t(u,1)=1\), is the exact identity
\[
 a_j(t,u)=1-\int_0^1\partial_vF_t(u,v) B_v(j)\,dv.
\]
Take an index measure consisting of one atom \(*\) and \(dv\) on \((0,1)\).
Set \(B_*=I,c_*=1,c_v=-\partial_vF_t(\cdot,v)\).
The height evaluation has full-circle output
\(\mathcal E_t=\int M_{c_\alpha}B_\alpha d\alpha\); therefore
\[
 M_t=\mathcal E_t^*M_{g_t}\mathcal E_t
     =\iint B_\alpha T_{g_{t,\alpha\beta}}B_\beta\,d\alpha d\beta,
 \quad g_{t,\alpha\beta}=\bar c_\alpha g_t c_\beta.     \tag{8}
\]
Its output was not truncated before forming this quadratic form.

Define
\[
 V_t=\int\|\partial_vF_t\|_\infty dv,\quad
 V'_t=\int\|\partial_u\partial_vF_t\|_\infty dv,
\]
\[
 \Phi_t=(1+V_t)^2\|g_t\|_\infty,\quad
 \Psi_t=(1+V_t)^2\|g'_t\|_\infty+
           2(1+V_t)V'_t\|g_t\|_\infty.                \tag{9}
\]
The integrated coefficient suprema and derivative suprema in (8) are at most \(\Phi_t,\Psi_t\).
Since every beta multiplier commutes with \(D\),
\[
 \|M_t\|\le\Phi_t,\qquad
 \|[D^{-1},M_t]\|\le(\Psi_t/6+.142\Phi_t)/L^2.          \tag{10}
\]

The completed real-slice beta variation calculation in the signed-first-insertion note gives \(V_t<1.487\).
The [complete unitary-history note](2026-12-09-e68bc6c3-R617-complete-unitary-history-and-spectral-buffers.md)
gives material mass 2811.284, and the true Jacobian ratio
\((r_\sigma+r_{\rm opp})/(2r_\sigma)<1.342\) gives
\(\int\|g_t\|_\infty<1.342(2811.284)\).
On the entire true-foot strip of width \(a=.00028\),
[R629](../results/R629-the-complete-analytic-regular-parent-and-its-returning-history-buffer.md)
gives \(\int\sup|g_t|<79600\) and
\(\int_0^1\sup|\partial_vF_t|\,dv<2.326\), uniformly in material time.
Cauchy's estimate on that foot disk gives
\(\int\|g'_t\|_\infty<79600/a\) and \(V'_t<2.326/a\).
Consequently
\[
 \Phi_{\rm tot}<(2.487)^2(1.342)(2811.284)<23400,
\]
\[
 \Psi_{\rm tot}<
 { (2.487)^2(79600)+2(2.487)(2.326)(1.342)(2811.284)\over.00028}
 <1920000000 .
\]
All derivatives here are at fixed material time, and these bounds cover the whole field, not selected Fourier orders.

## The exact compression term is retained

For four commuting beta contractions \(A,B,C,D\), let
\(X=AT_gB,Y=CT_hD\). Reordering only the diagonal factors gives
\[
 [X,Y]=ABCD[T_g,T_h]+\mathcal R,\quad
 \|\mathcal R\|\le {4(3.274)\over L}
 (\|g'\|_\infty\|h\|_\infty+\|g\|_\infty\|h'\|_\infty). \tag{11}
\]
For example the first product is
\(ABCDT_gT_h+ABC[T_gT_h,D]+A[T_g,BC]T_hD\);
subtract its interchanged counterpart and apply (1).
On the full circle, with \(Q_L=I-P_L\), the exact term is
\[
 [T_g,T_h]=P_LM_hQ_LM_gP_L-P_LM_gQ_LM_hP_L.             \tag{12}
\]
Let \(\mathcal B(t,s)\) be the four-index integral of
\(B_\alpha B_\beta B_\gamma B_\delta
[T_{g_{t,\alpha\beta}},T_{g_{s,\gamma\delta}}]\).
Then (8)--(12) give
\[
 \|[M_t,M_s]-\mathcal B(t,s)\|
 \le {4(3.274)\over L}(\Psi_t\Phi_s+\Phi_t\Psi_s).       \tag{13}
\]
Every order in the complement of (12), including negative orders and the low positive orders, remains present.

Set \(N_t=\int_0^tM_sds\) and
\(C_t=M_tD^{-1}N_t-N_tD^{-1}M_t\), in the convention of the
[signed weighted-commutator theorem](2026-12-09-e68bc6c3-R617-signed-primitives-and-weighted-commutators.md).
Using
\[
 C_t=[M_t,N_t]D^{-1}
       +M_t[D^{-1},N_t]-N_t[D^{-1},M_t]
\]
and \(1/6+4(3.274)/6<2.35\), we obtain
\[
 \int\left\|C_t-
    \left(\int_0^t\mathcal B(t,s)ds\right)D^{-1}\right\|dt
 \le {2.35\Phi_{\rm tot}\Psi_{\rm tot}+.142\Phi_{\rm tot}^2\over L^2}.
                                                               \tag{14}
\]
The two time triangles use
\(\int(\Psi_t\Phi_{\le t}+\Phi_t\Psi_{\le t})
=\Phi_{\rm tot}\Psi_{\rm tot}\) and
\(\int\Phi_t\Phi_{\le t}=\Phi_{\rm tot}^2/2\).
Also \(\int\|[D^{-1},M_t]\|dt
\le(\Psi_{\rm tot}/6+.142\Phi_{\rm tot})/L^2\).

This supplies a genuine two-power gain for the amplitude contribution in the actual field. A numerical propagation comparison must additionally price (12), including its conjugation by the true evolution, the other wave groups, and the terminal rows. The endpoint primitive here is the complete matrix \(\int M_tdt\); its true beta amplitudes are not replaced by the scalar signed ray primitive.

The half-plane contour and gamma normalization were independently checked. The decimal estimates are positive rational inequalities: \(2+4/\pi<3.274\) follows already from \(\pi>3.14\). The bounds in (3) were verified by exact integer cross multiplication. No physical field, characteristic, or wave producer was repeated.
