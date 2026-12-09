# The true northern label pole and sine term in the two-carrier root correction

On the original northern collar \(0<s\le s_0=.0000038249\) of R607, add the exact label-pole difference and the regular cosecant term to the full signed leading coefficient of the [two-temporal root reference](2026-12-09-e68bc6c3-R624-complete-two-temporal-root-reference.md). Both temporal carriers, both angular signs and their off-diagonal entries are included. In the original \(\mathcal D^{1/6}\) form norm the resulting true-Jost-to-plane correction is strictly below minus the last column times the identity.

| Minimum angular order \(J\) | Entire leading margin, including the pure radial third derivative | Maximum additional charge | Retained negative margin |
|---:|---:|---:|---:|
| \(2^{22}\) | .4704 | .189191 | .281209 |
| \(2^{24}\) | 1.4253 | .087344 | 1.337956 |
| \(2^{26}\) | 1.7747 | .039683 | 1.735017 |

The remaining physical bare numerator and the variation of its density away from the root, subsequent insertions, transforms to the original ports and the full finite matching problem have their separate accounts. The estimates here concern the difference of the two one-insertion forms on this specified collar.

## 1. The two actual feet on the common circle

Use \(L^2(dx/(2\pi))\) on the actual root circle. Let \(P\) be any Fourier mask supported on \(|j|\ge J\), \(D=P|-i\partial_x|P\), and \(\mathcal D=\operatorname{diag}(D,D)\). For \(\kappa=3D/\Omega\), \(\Omega=\pi/S<4.59\), put
\[
 H_a(s)(f_+,f_-)=\sum_{\rho=\pm1}e^{i3\rho Ds}a_{\kappa,\rho}(s)f_\rho .
\]
The plane map \(H_1\) has both amplitudes equal to one. Inward reversal at the north conjugates the two carriers. The fixed root phases are unitary diagonals commuting with \(\mathcal D\).

Remove the fixed translations of the endpoints in the original true labels \(u_+,u_-\), including their known difference \(6S\) at the north. In inward coordinates their separation has magnitude \(6s\). With their midpoint \(x\), the two arguments are \(x+3s\) and \(x-3s\), up to interchanging them. This is the exact optical coordinate change. The plane factors acting on a given angular mode use \(\rho|j|\), as in the [actual Jost dictionary](2026-12-09-e68bc6c3-R617-equal-foot-jost-dictionary.md). The physical feet enter the same multiplication at \((s,x)\), including when two modes belong to different feet. No similarity of an opposite-temporal material-time propagator is used.

Let \(\psi=\psi_N\) denote the measured northern inverse label. Define
\[
 K_\psi(u,v)=\frac{\psi'(u)\psi'(v)}{(\psi(v)-\psi(u))^2}
             -\frac1{(v-u)^2},\qquad
 G_s(x)=5K_\psi(x+3s,x-3s)
 +\frac5{36}\big[s^{-2}-\Omega^2\csc^2(\Omega s)\big].
\]
The pole cancellation in [the endpoint-label identity](2026-12-09-e68bc6c3-R627-complex-endpoint-jets-and-the-exact-label-pole.md), equations (3) and (5), gives exactly this extra coefficient in the optical \(ds\) potential once its bare pole has been removed. The factors \(k_+,k_-,q_N\) in the material formula cancel there. In particular \(G_s\) is integrated against \(ds\); the leading coefficient separately carries \(s^{-2/3}\). Its additional operator is
\[
 {\cal E}=\int_0^{s_0}\big(H_a(s)^*M_{G_s}H_a(s)
                    -H_1(s)^*M_{G_s}H_1(s)\big)\,ds.                  \tag{1}
\]

## 2. Real and angular derivative bounds

For \(m<\Re\psi'\), \(|\psi'|<M,\ |\psi''|<B,\ |\psi'''|<C\) on a segment, the secant estimate gives
\[
 5|K_\psi|\le5(MC/6+B^2/4)/m^2 .
\]
It follows by writing \(\bar f=(\psi(v)-\psi(u))/(v-u)\), \(f=\psi'\), and subtracting \(\bar f^2\) from \(f(u)f(v)\) with the integral trapezoid remainder. It also holds in the limit at the diagonal. The true real northern constants from [the two complete analytic parents](../results/R629-the-complete-analytic-regular-parent-and-its-returning-history-buffer.md) are
\[
 (m,M,B,C)=(.9015611125,1.139416560,3.364,5582).
\]
They give \(5|K_\psi|<6539\). At fixed real \(s\), shifting \(x\) vertically moves **both** arguments by the same amount. Their whole connecting segment lies in \(|\Im u|\le.00028\) for \(|\Im x|\le.00028\). Using \((.809,1.531,28,144000)\) from the endpoint-label proof gives \(5|K_\psi|<282209\) on this strip. Cauchy's estimate on disks at real \(x\), with radii increasing to .00028, gives
\[
 |\partial_x(5K_\psi(x+3s,x-3s))|<1008000000 .
\]
Set \(\vartheta=\Omega s\le z=.000018\). From \(1-z^2/6\le\sin\vartheta/\vartheta\le1\) and \(1-(\sin\vartheta/\vartheta)^2\le\vartheta^2/3\), the regular cosecant contribution has absolute value below
\(\frac5{108}\Omega^2/(1-z^2/6)^2<1.1\).
Thus \(G_s\) is real, \(\|G_s\|_\infty<6540.1\), and
\(\|\partial_xG_s\|_\infty<1008000000\) for all \(0<s\le s_0\).

## 3. The finite-interval amplitude on this collar

Use the actual Euler law of R629, equation (7), with \(\nu=1/6\):
\[
 w=e^{2i\rho\vartheta},\qquad
 F(v)=\left(\frac{1-w}{1-vw}\right)^\nu,\qquad
 V\sim{\rm Beta}(\kappa+\nu,1-\nu),\qquad a_{\kappa,\rho}=\mathbb E F(V).
\]
The power uses the original continuation from the real interval. The segment \(1-vw\) runs from 1 to \(1-w\). Its arguments lie between 0 and \(\arg(1-w)\), whose magnitude is at most \(\pi/2\). Hence \(F\) lies in the sector \(|\arg F|\le\pi/12\), for either \(\rho\). The minimum of \(|1-vw|\) on the segment is \(\sin(2\vartheta)\), attained at \(v=\cos(2\vartheta)\). Since \(|1-w|=2\sin\vartheta\), this gives \(|F|\le\cos(\vartheta)^{-\nu}<1.000001\). The sector is convex and \(\Re a_{\kappa,\rho}\ge\cos(\pi/12)|a_{\kappa,\rho}|\). In view of \(1.000001<\sqrt2<2\cos(\pi/12)\), this also implies \(|a_{\kappa,\rho}-1|\le1\).

Moreover \(F(1)=1\), \(|F'(v)|\le\nu \cos(\vartheta)^{-\nu}/\sin(2\vartheta)\), and \(\mathbb E(1-V)=(1-\nu)/(\kappa+1)\). Substituting \(\kappa=3|j|/\Omega\) yields
\[
 |a_{\kappa,\rho}-1|
 \le\min\!\left(1,\ \frac{d}{|j|s}\right),\qquad d=.02315.           \tag{2}
\]
Indeed the factor in the second estimate is at most
\((5/216)(\vartheta/\sin\vartheta)\cos(\vartheta)^{-7/6}<d\).
Both amplitude estimates apply to the finite-interval function itself for every retained angular order.

## 4. Both weights and all four temporal entries

Write \(T_s=PM_{G_s}P\), \(\gamma=1/6\). Equation (8) of [R624](../results/R624-signed-root-resolvents-and-the-true-jost-core.md) gives, on this entire signed mask,
\[
 \|D^{\gamma}T_sD^{-\gamma}\|,\quad
 \|D^{-\gamma}T_sD^\gamma\|
 \le b_J:=6540.1+\frac{17}{60}\frac{1008000000}{J}.
\]
The second bound follows by adjunction. This signed-derivative commutator retains every cross term in \(PM_{G_s}P\).

Put \(H_\delta=H_a-H_1\). The integrand of (1) equals \(H_\delta^*T_sH_a+H_1^*T_sH_\delta\). The carrier maps intertwine \(D\) on the output with \(\mathcal D\) on the input. In the first term put both derivative weights on \(H_\delta^*\), leaving \(D^{-\gamma}T_sD^\gamma\) in the middle. In the second term put both on \(H_\delta\), leaving \(D^\gamma T_sD^{-\gamma}\). The two-channel row norms of \(H_a,H_1,H_\delta\mathcal D^{2\gamma}\) are at most \(\sqrt2(1.000001),\sqrt2,\sqrt2\,A_J(s)\), respectively, with
\[
 A_J(s)=\sup_{n\ge J}n^{1/3}\min(1,d/(ns)).
\]
These bounds follow from the two entries at each **signed** Fourier mode, followed by Plancherel. There is no further factor for the spatial signs. Thus the full weighted integrand has norm at most \(4.000002\,b_J A_J(s)\). For \(s\le d/J\) the supremum is at most \((d/s)^{1/3}\); for \(s\ge d/J\) it is at most \(dJ^{-2/3}/s\). Each listed order has \(s_0J>d\), so
\[
 \|\mathcal D^\gamma{\cal E}\mathcal D^\gamma\|
 \le4.000002\,b_J dJ^{-2/3}
              \left[\tfrac32+\log(s_0J/d)\right].                    \tag{3}
\]
One can first work on finite trigonometric polynomials; this integrable bound extends the form to the entire mask. The [standalone exact-rational verifier](2026-12-09-e68bc6c3-R624-true-northern-label-and-sine-charge.mjs) checks all constants in (2) and (3), and the three margins in the table. Each upper logarithm is certified by a positive degree-64 Taylor sum for its exponential. No material wave, endpoint data or previous root integral is recomputed.
