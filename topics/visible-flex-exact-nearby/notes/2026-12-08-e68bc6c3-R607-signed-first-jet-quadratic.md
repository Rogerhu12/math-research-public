# Signed first-jet quadratic moments on all retained physical angles

This new consumer computes the quadratic term of the original known quintic scalar/log-metric path on \(|\xi|\le\operatorname{binary64}(1.715474\,10^{-7})\). It retains physical angular orders \(0,\ldots,354\) and all seven P6 test shapes. The [source](r508_physical_material_integral/r607_signed_weak_cartan.py) consumes the existing input bundle from run 48045497802; no old determinant calculation is repeated.

## Exact weak expression

Use the [proved Cartan identity](2026-12-08-e68bc6c3-R596-first-angular-jet-weak-gauss.md), with positive material shooting sign. Set \(R=2v,\ p=v_\tau,\ a=v_\theta,\ i=w^{-2},\ u=w_\tau/w,\ S=R-ia^2,\ W=S-ip^2\). Its densities are
\[
 P=W^{-1/2}\{p(1-i a_\theta)/S-u\},\quad
 A=W^{-1/2}pi(p_\theta-ua)/S+a\sqrt W/(RS),\quad
 V=w^2\sqrt W/R^2-(pP+aA)/R.
\]
The body is \(\int(P\phi_\tau+A\phi_\theta+V\phi)-[P\phi]\), before adding the original polar primitive. For \(v_\epsilon=v+\epsilon h,\ w_\epsilon=w e^{\epsilon\gamma}\), ordinary power coefficients satisfy
\[
 S_1=2h-2i(a h_\theta-\gamma a^2),\quad
 S_2=i(-h_\theta^2+4\gamma a h_\theta-2\gamma^2a^2),
\]
\[
 W_1=2h-2i(p h_\tau+a h_\theta-\gamma(p^2+a^2)),\quad
 W_2=i(-h_\tau^2-h_\theta^2+4\gamma(p h_\tau+a h_\theta)-2\gamma^2(p^2+a^2)).
\]
Also \(R_\epsilon=R+2\epsilon h,\ u_\epsilon=u+\epsilon\gamma_\tau\). Order-two multiplication, reciprocal and square-root identities give the three implemented quadratic coefficients; no \(h_{\tau\tau}\) or \(\gamma_{\tau\tau}\) enters. Three quadratic Bernstein controls polarize to five quartic controls, restricted by interval de Casteljau.

Only the original two cuts contribute brackets. Internal traces cancel for the actual C2 scalar and radial metric; no subinterval indicator is differentiated. The output cut arrays are \(+P_2\) south and \(-P_2\) north. The original complete polar remainder, including scale and mean, remains separately payable. These cut arrays must accompany the new weak body when replacing the old strong quadratic moments.

## Complete analytic strip and Fourier errors

The [R567 receipt](2026-12-07-e68bc6c3-R567-balanced-angular-strip-receipt.json) gives on \(|\Im X|\le\sigma=.07158,\ X=3\theta\):
\[
 \Re W>.37684810217,\ |p/w|<1.564,\ |a/w|<1.325,\quad
 |C|<36.019,\ |M|<2.815,\ |W|<8.661.
\]
The smaller strip proves real \(W>.61310\). The original radial clock has \(w<1.726,\ |u|<2.4\). With \(y=\sigma/3=.02386\), the identity \(\partial_\theta(p/w)=wM+u(a/w)\) bounds the imaginary part by \(y(2.815\cdot1.726+2.4\cdot1.325)\). Since \(S=W+(p/w)^2\), directed Q160 arithmetic gives
\[
 \Re S>.3400515541818789,\qquad |S^{-1}|<2.940730568<3.
\]
Also \(|a_\theta|=|w^2(C+1)-up|<116.761128044\). Vertical Taylor integration has a purely imaginary linear term, whence
\[
 \Re R>.61310-y^2(116.761128044)>.5466279365090018,\quad
 |R^{-1}|<1.829397902<1.83.
\]
All reciprocals and square roots therefore retain their original branches on the full strip. Use also \(|W^{-1}|<2.654,\ |\sqrt W|<2.945,\ |W^{-1/2}|<1.63\). A physical polynomial of degree 46 costs at most \(e^{46\sigma}<27\); radial metric controls gain no angular factor.

For a true quadratic density with strip bound \(M\), the normalized 1024-point average at \(|j|\le354\) differs from its exact Fourier coefficient by less than
\[
 2e^{-(1024-354)\sigma}M/(1-e^{-1024\sigma})<3\,10^{-21}M.
\]
The full retained angular \(L^2\) error is below \(8\,10^{-20}M\). The entire omitted \(|j|\ge355\) tail is below
\[
 \sqrt{2/(1-e^{-2\sigma})}\,e^{-355\sigma}M<3.566\,10^{-11}M .
\]
The genuine cut flux has its own high-tail entry.

## Exact moments, model radii and remaining obligations

Each elementary factor has its original validated cubic time model and an independent uniform remainder. The three center expressions have degrees 45, 48 and 54; multiplication by a P6 test needs degree at most 60. A 31-node Gauss rule integrates the centers exactly. The existing rational Legendre sign checks enclose every node; interval weights, evaluation and matrix-product roundoff are retained. Positive product majorants enclose the complete model error. Discrete Parseval on the retained test polynomials is exact, since their products have degree below 1024; the true analytic alias is charged separately. Time integration of the squared three-slot bounds gives model2. Independent high2 and highCutL2 arrays keep every omitted angular order.

The source checks the scalar, original clock, strong bound, mesh and parameter identities, and explicitly guards summation depth. The 32 common-clock pieces retain all subintervals, including the pulse. Each completed piece saves its centers, radii, bounds and hashes. In the first zero piece, a cut-local variable overwrote the slope-radius array before the second interval; commit 2e5c7690ba73f2779d4c744b0cfbad2e9dd4939c fixes only its name. Run 48099802092 resumes only that failed piece; completed pieces of 48098241614 are retained.

Continuous radial source components, cubic and higher terms, subtraction of the old response, mixed terms, actual coefficient changes, C2 sleeves and the exact final polar lift are separate obligations. These moments do not by themselves prove a raw Gauss zero or a full nonlinear inverse.
