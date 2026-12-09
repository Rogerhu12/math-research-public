# R629 — The actual complete analytic regular parent and its returning-history buffer

At the same R607 field and actual R609 labels, fix either temporal sign \(\rho\). Let \(M_\rho(\tau)\) be the complete regular parent matrix of [the full material-time unitary evolution](../notes/2026-12-09-e68bc6c3-R617-complete-unitary-history-and-spectral-buffers.md). It includes both angular signs, their different-foot entries and the mean. Put \(K_j=|j|,\ D_j=W_j,\ a=.00028\). Both actual analytic parents satisfy
\[
 \int\|e^{aK}M_\rho e^{-aK}\|\,d\tau<2500000,\qquad
 \int\|e^{-aK}M_\rho e^{aK}\|\,d\tau<2500000.                 \tag{1}
\]
For its full regular temporal-block evolution \(U_\rho\), let \(V_\rho\) be the Galerkin evolution on \(|j|\ge27500\), and \(E=1_{\{|j|\ge131072\}}\). With both original endpoint Gamma maps included, [R627](R627-a-quadratic-spectral-buffer-with-every-returning-history.md) gives
\[
 \|\Gamma_ND^{1/2}E(U_\rho-V_\rho)ED^{1/2}\Gamma_S\|
 <.000010095093<.000011.                                    \tag{2}
\]
Every visit to lower orders and subsequent return is included. These assertions concern the complete regular block for a fixed temporal sign. The other temporal couplings, the designated pure radial third-derivative shear, true polar maps and finite matching feedback retain their places in the full problem.

## 1. The actual complex feet

Use \(X=3\theta,\ q=-w^2K_{\rm geom},\ z=\sqrt q,\ Q=-wC/\sqrt W\), and \(r_\sigma=u_{\sigma,X}/Q\). The actual northern endpoint formula is
\[
 r_\sigma=\frac{\exp(\pm\int H)}{q_N\psi_N'(u_\sigma)},\qquad
 .919527<q_N<.919528 .
\]
Real endpoint translations do not change these estimates. The [one-foot contour](../notes/2026-12-08-e68bc6c3-R617-jost-and-three-ordinary-bands.md) and the harmonic comparison in the [exact label-pole proof](../notes/2026-12-09-e68bc6c3-R627-complex-endpoint-jets-and-the-exact-label-pole.md) put, for \(|\Im u_\sigma|\le a\), the other foot in width .00056 and the whole physical trajectory in \(|\Im\theta|\le.00114\).

The [actual northern real jets](../notes/2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md) satisfy
\[
 .9015611125<\psi_N'<1.139416560,\quad
 |\psi_N''|<3.364,\quad |\psi_N'''|<5582 .
\]
The same wide-chart proof already gives \(|\psi_N'''|<9000000\) at height .00070. Its new northern finite sum uses \(C_0=5582,\ q_*=1.447,\ \Delta=.000035,\ N=16\). The exact inequality \(C_0q_*^{20}>9000000\) and vertical Taylor integration give remainder \(E_N<.021966266517\). Thus on width .00056,
\[
 \Re\psi_N'>.87959,\qquad |\psi_N'|<1.16163,\qquad
 |\Im\psi_N'|<.023851.                                      \tag{3}
\]
The verifier checks the squared modulus directly.

The [signed physical exponents](../notes/2026-12-08-e68bc6c3-R617-effective-matching.md) give individual signed integrals at most .259 and integrated real-part oscillation below .267336 on physical width .002352. For a real analytic function whose real-part interval has width \(d\) on a strip of width \(R\), the strip-to-disk estimate bounds its imaginary part at height \(y\) by
\((d/\pi)\log\cot(\pi(1-y/R)/4)\).
Apply it on each original time cell and integrate. At \(y=.00114\), let
\[
 x_*=\frac4{\pi(1-.00114/.002352)},\qquad
 z_*=\frac{x_*-1}{x_*+1},\qquad
 \log x_*\le2\left(z_*+\frac{z_*^3}{3(1-z_*^2)}\right).
\]
Using \(\cot t<1/t\), (3), and \(e^{.259}<1.296\), the argument of either \(r_\sigma\) is below .104501. Consequently, on both one-foot contours,
\[
 \Re r_\sigma>.718,\qquad |r_\sigma|<1.603,\qquad
 |\Im r_\sigma|<.106\Re r_\sigma.                           \tag{4}
\]
The modulus lower bound is \(1/(1.296\cdot.919528\cdot1.16163)\); its real part is at least this bound times \(1-(.104501)^2/2\). For the other-foot lift \(u_{\rm opp}=\Phi(u_\sigma)\), the verifier also checks
\[
       \Re\Phi'>.44,\qquad |\Phi'|<2.233,                    \tag{5}
\]
using \(\Phi'=r_{\rm opp}/r_\sigma\) and twice the argument bound. Both directions have the same estimates.

At fixed material time put \(A_e=\int_{\tau_e}^\tau z\,|d\tau|\) in the respective inward direction. Integrating \(\partial_\tau s=\pm zr_{\rm opp}\) from both actual turns gives
\[
 \begin{split}
 .718A_S&\le\Re s\le1.603A_S,\\
 .718A_N&\le S-\Re s\le1.603A_N,\\
 |\Im s|&\le.106\min(\Re s,S-\Re s).                         \tag{6}
 \end{split}
\]
The real distances to either end therefore vary on one leaf by a factor below 2.233.

The short mixed paths needed in section 4 also stay in the measured strip. The [common varying curvature angle](../notes/2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.md) has \(|\theta_x|<2.353704\) on \(|\Im x|\le.000759\). Each monotone time passage, allowing switches of characteristic sign, costs at most \(e^{.267335669}\) in ordinate. At an inward endpoint \(x_e=\psi_e(u)/3\), while both true endpoint labels have \(|\psi_e'|<1.531\) on width .00028. A forward passage on one leg followed by the backward passage on the other stays below
\[
 2.353704\,\frac{.00028(1.531)}3 e^{2(.267335669)}<.00114
\]
in physical ordinate. Continuation by first exit proves this for every intermediate point, in either inward orientation.

## 2. Exact beta amplitudes, including the mean

Write \(\nu=1/6,\ \Omega=\pi/S,\ \kappa=3|j|/\Omega\). The true reference amplitude is
\[
 a_{\kappa,\rho}(s)=\mathbb E F_s(V_\kappa),\qquad
 F_s(v)=\left(\frac{1-w_s}{1-vw_s}\right)^\nu,\quad
 w_s=e^{2i\rho\Omega s},\quad
 V_\kappa\sim{\rm Beta}(\kappa+\nu,1-\nu).                    \tag{7}
\]
This is the [exact reference solution](../notes/2026-12-08-e68bc6c3-R617-jost-and-three-ordinary-bands.md), with its actual phase and branch continued from the real interval. The beta law remains positive at \(\kappa=0\).

Set \(\zeta_s=1-w_s,\ r=|\zeta_s|\). The wedge (6) gives
\[
 |\arg\zeta_s|\le\pi/2+\arctan(.106),\quad
 r<2.4,\quad \max_{\rm leaf}r/\min_{\rm leaf}r<3.18.          \tag{8}
\]
For the first inequality reflect to the nearer endpoint and differentiate \(e^{\eta x}(\cos x-\eta\sin x)\), with \(\eta=.106\). Its derivative is \(-(1+\eta^2)e^{\eta x}\sin x\le0\) on \([0,\pi]\). For the other bounds use
\[
 |\zeta_s|=2e^{-\rho\Omega\Im s}
 \sqrt{\sin^2(\Omega\Re s)+\sinh^2(\Omega\Im s)}.
\]
For \(d=\min(\Omega\Re s,\pi-\Omega\Re s)\le\pi/2\), the function \(\sinh(\eta d)/\sin d\) increases. The square-root factor divided by \(\sin d\) is therefore at most \(\cosh(\eta\pi/2)\). The last ratio in (8) is at most \(2.233e^{\eta\pi}\cosh(\eta\pi/2)<3.18\), and \(r\le1+e^{\eta\pi}<2.4\). Vector addition yields
\[
 |1-v+v\zeta_s|\ge.668(1-v+vr),\qquad 0\le v\le1,            \tag{9}
\]
since \(.668^2<(1-\eta)/2\).

As \(F_s(1)=1\), exact integration by parts gives
\[
 a_{\kappa,\rho}(s)=
 1-\int_0^1F_s'(v)\,{\mathbb P}(V_\kappa\le v)\,dv.           \tag{10}
\]
For each \(v\), this CDF is a Fourier diagonal contraction on every subset of orders, including zero. Thus for any current complex-height function \(s=s(u)\), the complete one-group height operator has norm at most \(1+\int_0^1\sup_u|F_{s(u)}'(v)|\,dv\).

Define
\[
 A_r=\frac{\nu r^\nu}{(1-v+vr)^{1+\nu}},\qquad B_r=rA_r.
\]
Equation (9) bounds \(|F_s'|\) by \(.668^{-7/6}(A_r+B_r)\).
For \(r\in[r_0,r_1]\), \(R=r_1/r_0\le3.18\),
\(\partial_{\log r}\log A_r\in[-1,\nu]\).
At \(r_c=r_0R^{1/7}\), this gives \(\sup_r A_r\le R^{1/7}A_{r_c}\), and
\[
 \int_0^1A_{r_c}\,dv=\frac{r_c^\nu-1}{r_c-1}\le1,\qquad
 \int_0^1\sup_rB_r\,dv
 \le\frac{2.4(2.4^{1/6}-1)}{1.4}<\frac{2.4(.158)}{1.4}.
\]
The second inequality uses monotonicity of \(B_r\). Integer powers verify \(3.18^{1/7}<1.18,\ 2.4^{1/6}<1.158,\ .668^{-7/6}<1.603\).
Each complete height factor therefore costs at most
\[
 {\cal L}=1+1.603\left(1.18+\frac{2.4(.158)}{1.4}\right)
 =3.325724<3.326.                                          \tag{11}
\]
The reflected analytic amplitude \(a^\#(s)=\overline{a(\bar s)}\) has the identical bound. Endpoint limits follow first for finite Fourier sums, then by this uniform estimate and density.

## 3. Both different-foot entries of the analytic parent

The exact regular height form on a material leaf is
\(\langle E_\tau f,\ell U_{\rm reg}E_\tau g\rangle\).
For a given angular sign its phase is its true \(u_\sigma\), and
\(\ell\,dx=zr_{\rm opp}\,du_\sigma\).
Every quadrant of the original fixed-\(\rho\) matrix has the single density \(c_\sigma=zr_{\rm opp}U_{\rm reg}\) and its two actual amplitudes. Put
\[
 F(\tau)=\max_\sigma\sup_{|\Im u_\sigma|\le a}|c_\sigma(\tau,u_\sigma)|.
\]

For \(e^{aK}Me^{-aK}\), shift \(u_\sigma\) down by \(ia\) for positive output order and up for negative output order. For equal angular signs the exponential weights cancel. The two factors (10) give at most \({\cal L}^2F(\tau)\).

For the cross entry \(m>0,n<0\), after the downward shift the input phase becomes \(e^{in[\Phi(u-ia)-ia]}\).
Let \(x=\Re\Phi(u-ia),\ b=a-\Im\Phi(u-ia)\). Integrating (5) vertically gives \(x'>.44,\ 1.44a\le b\le3.233a\).
This is a negative-Hardy Poisson evaluation at a variable positive height, followed by a monotone coordinate change.

Let \(P_b\) denote the Hardy Poisson semigroup. At \(b_0=\sqrt{b_{\min}b_{\max}}\), integrate \(\partial_bP_b\), whose norm is at most \(1/(eb)\), to each of the two variable endpoints. The two corrections have disjoint output supports. Cauchy–Schwarz in their two norms gives
\[
 \|f\mapsto P_{b(x)}f(x)\|
 \le1+\frac{\log(b_{\max}/b_{\min})}{\sqrt2e}.
\]
The coordinate change therefore costs altogether
\[
 .44^{-1/2}\left(1+\frac{\log(3.233/1.44)}{\sqrt2e}\right)
 <1.827.                                                   \tag{12}
\]
In (10) the CDF contractions belong to the input and output Fourier diagonals. Multiplication by the actual \(F_s'\) factors and density precedes the common Poisson estimate. The cross norm is thus at most \(1.827{\cal L}^2F(\tau)\). The other cross entry uses the opposite contour. Assign the mean to one angular group: its carrier is constant and its true amplitude is covered by (10).

The \(2\times2\) matrix of these norm bounds proves
\[
 \|e^{aK}Me^{-aK}\|
 \le(1+1.827)(3.326)^2F(\tau)<31.28F(\tau).                 \tag{13}
\]
The real parent is self-adjoint, so the other similarity is the adjoint on finite Fourier cores with the same bound. Bounded continuation and density give both full parent operators. No orthogonality of their physical outputs is assumed.

## 4. Integrate the true core before taking a derivative maximum

The [direct complex table](../notes/2026-12-09-e68bc6c3-R627-direct-complex-material-coefficients.md) covers the entire original negative clock on physical width .00114. Take inward depth \(h=.0008,\ q=t\mu,\ l=\mu'/(2\mu)\), absorbing orientation into \(H\). On a fixed plus foot put
\[
 b=k_-\sqrt\mu,\quad
 \bar b=\tfrac32\int_0^1\sqrt v\,b(tv)\,dv,\quad
 u=\bar b/b-1,\quad c=l-H,\quad Z=\tfrac23t^{3/2}\bar b .
\]
The original exact bare-core identity is
\[
 \begin{split}
 N:=q\left(\widehat P-\tfrac5{36}k_+k_-/Z^2\right)
 ={}&\tfrac5{16t^2}[1-(k_+/k_-)(1+u)^{-2}]+\tfrac c{4t}\\
 &+l^2/4-l'/2-Hl/2+\widehat B .                            \tag{14}
 \end{split}
\]
The one designated additional pure third-radial slot has its original separate convention.

Write \(b'/b=c+\Delta\). The continuity equation gives the backward opposite-leg Jacobian
\[
 \frac{\partial\theta_\xi}{\partial\theta_t}
 =\frac{Q(t)}{Q(\xi)}\exp\!\left(-\int_\xi^tH\right).
\]
Differentiate \(\log k_-=-\int_0^tH(\xi,\theta_\xi)d\xi\) and use
\(D_+-D_-=\pm(2z/Q(t))\partial_\theta\); \(Q(t)\) cancels exactly.
Section 1 admits the whole mixed path. Consequently
\[
 |\Delta(t)|\le Rt^{3/2},\qquad
 R=\frac{2\sqrt{30}}{.0805}e^{H_{\max}h}H_{\theta,\max}.       \tag{15}
\]
The actual independent physical bounds \(w>.898,-\Re C>.242,|W|<7.278\) imply \(|Q|>.0805\); the metric slope gives \(\mu\le30\).

Set
\[
 b_1=l_{\max}+H_{\max}+Rh^{3/2},\quad K_1=e^{b_1h},\quad
 S_1=\tfrac25K_1b_1,\quad i_1=(1-S_1h)^{-1},\quad
 d_1=\tfrac25Rh^{5/2}.
\]
Both sides pass \(S_1h<1\). The first two moments of \(1-v\) in density \(3\sqrt v/2\) are \(2/5\) and \(8/35\). The exact exponential remainder gives
\[
 |u+\tfrac25tc(t)|\le R_c(t)+Rt^{5/2}/4+\tfrac4{35}K_1b_1^2t^2,\quad
 R_c(t)=\tfrac25t^{-3/2}\int_0^t\xi^{5/2}|c'(\xi)|\,d\xi .
\]
Also \(|u|\le S_1t\), and
\(|\log(k_+/k_-)|\le(2/5)Rt^{5/2}\).
Expanding the inverse square in (14) cancels its complete \(c/(4t)\):
\[
 \begin{split}
 |N|\le{}&\tfrac58t^{-2}R_c+
 K_1b_1^2/14+\tfrac5{16}S_1^2(3+2S_1h)i_1^2\\
 &+R\sqrt t[5/32+e^{d_1}i_1^2/8]
 +l_{\max}^2/4+l'_{\max}/2+H_{\max}l_{\max}/2+|\widehat B(t)| .
                                                               \tag{16}
 \end{split}
\]
Fubini supplies the integrable estimate
\[
 \int_0^h\tfrac58t^{-5/2}R_c(t)\,dt
 \le\tfrac1{12}\int_0^h|c'(\xi)|\,\frac{d\xi}{\sqrt\xi}
 \le\tfrac1{12}\left(2\sqrt h\,l'_{\max}
              +\int_0^h|D_+H|\,\frac{dt}{\sqrt t}\right).     \tag{17}
\]
Its exact kernel before the inequality is
\((\xi^{-1/2}-\xi^{5/2}/h^3)/12\).
The original \(C^2\) joins make \(H\) continuous; finitely many one-sided derivative bounds make its characteristic composition absolutely continuous. No interface atom is omitted. The table bounds both complete \(D_\pm H\), including their velocities, rather than merely \(\partial_\tau H\). No material-time analytic continuation is used.

The new weighted reader of the existing 13364-piece table gives the following outward bounds, with the original \(3.011\,10^{-12}\) root uncertainty retained.

| Core datum | South | North |
|---|---:|---:|
|\(\mu_{\min}\)|20.35|2.1964|
|\(\mu_{\max}\)|20.539|2.274|
|\(\sup|q''|\)|231.543857|95.719262|
|\(\sup|q'''|\)|86.250207|.000001|
|\(H_{\max}\)|.044352370|.037796969|
|\(H_{\theta,\max}\)|.998182880|.157697888|
|\(\int_0^h|\widehat B|dt/\sqrt t\)|2.537447097|.215379718|
|\(\int_0^h\max_\pm|D_\pm H|dt/\sqrt t\)|.395737604|1.250534031|

The original metric on these cores is smooth; the compact metric pulse ends outside them. From \(q=t\mu\),
\[
 l_{\max}\le\frac{\sup|q''|}{4\mu_{\min}},\qquad
 l'_{\max}\le\frac{\sup|q'''|}{6\mu_{\min}}
       +\frac{(\sup|q''|)^2}{8\mu_{\min}^2}.
\]
Integrate the constant terms of (16) by \(2\sqrt h\), its \(R\sqrt t\) term by \(Rh\), and divide by \(.718\sqrt{\mu_{\min}}\), since
\(zr_{\rm opp}N/(qr_+r_-)=N/(r_\sigma\sqrt q)\).
The two complete bare-core charges are below
**1.044084999349** and **10.693007831223**.

## 5. Restore the label pole and the entire middle

The exact label identity is
\[
 \tfrac5{36}\left(\frac{k_+k_-}{Z^2r_+r_-}-s_e^{-2}\right)
 =5K_{\psi_e}(u_+,u_-).
\]
Its bound at the admitted .00028/.00056 pair is 4980000.
The core density price is at most
\(4980000(1.603)(2/3)\sqrt{\mu_{\max}}h^{3/2}\).
The sum of both ends is below **727.489304**.

The regular sine remainder costs less than 1000 before this same density integration, and less than **.146083** in total.
Indeed \(2\Omega|s_e|<1,\ \Omega<4.59\); the sine-series estimate in the label-pole proof bounds the remainder by \(4\Omega^2<1000\).

Outside both cores the exact uncombined coefficient is
\[
 \widehat P=\frac1q\left[\widehat B+\frac{Hq'}{4q}
                 -\frac{q''}{4q}+\frac{5(q')^2}{16q^2}\right].
\]
The same table bounds the integral of \(q^{-1/2}\) times the sum of these three absolute terms by **2345.452945** south and **8755.014641** north. Division by .718 gives a total below **15460.261262**.

Retain the entire reference cosecant pole on this exterior. Equation (6) and \(|\sin(x+iy)|\ge\sin x\) give the density integral at most
\[
 (1.603)\frac5{36}\frac{\pi^2}{4(.718)^2}
 \left(\frac1{A_S(h)}+\frac1{A_N(h)}\right)<63325.055917,      \tag{18}
\]
where \(A_e(h)\ge(2/3)\sqrt{\mu_{\min}}h^{3/2}\).
This is an integral of angular suprema: use both positive action denominators at each time, then integrate \(z/A_e^2\).
A primitive at a single angle has not replaced that supremum.

The five complete charges add to
\[
 \int F(\tau)d\tau<79524.689657<79600,\qquad
 31.28\int F<2487532.293<2500000.                            \tag{19}
\]
Together with (13), this proves both actual hypotheses (1).

## 6. Full returns and exact receipts

R627's middle factor is the full \(QU_\rho Q\), of norm at most one. It allows any number of intermediate high or low visits.
Its double Duhamel estimate, the actual
\(6j\le W_j<6.012j\) for \(j\ge355\), and \(W_0>.63\), give
\[
 \sqrt3\,6.012J\,\frac{B^2}{2(.63)6L}
 \exp\!\left(2a(L-1)-2aJ+\frac B{6L}\right)
\]
for the left side of (2). With \(B=2500000,L=27500,J=131072,a=.00028\), the remaining decay exceeds 42.849364848484. A positive 180-term exponential partial sum in the denominator and \(\sqrt3<1.733\) prove (2). The earlier conditional example \(J=80000,B=250000\) has not been declared to pass.

The [exact rational verifier](../notes/2026-12-09-e68bc6c3-R629-complete-complex-parent.mjs), source commit 77da8194515e7c44552782b660b0644388ebfd7e, checks (3)–(5), every beta and Poisson constant, the mixed-path width, metric square roots, both core integrals, complete scalar mass and final buffer. It uses integer fractions and outward decimal rounding only in positive exponential upper bounds. Final outward outputs are 79524.689656062356 for scalar mass, 2487532.292441630465 for the parent, and .000010095093 for the two-Gamma buffer.

The new [scalar marginal reader](../notes/r508_physical_material_integral/r627_complex_material_marginals.py), commit 5a68f2e240084555c8dcaeac55d2d20c7a937818, reads the existing complex coefficient NPZ and original clock. It covers every one of the 13364 pieces and all 3483 clock rows without regenerating either physical input. On clipped rows it integrates \(t^{-1/2}\) with outward endpoint measures and uses the original metric floors for \(q^{-1/2}\).
Workflow a11d8216925d26807d438cd30f0cb943861cdb8b ran as
[48246742007](https://github.com/Rogerhu12/math-research-public/actions/runs/48246742007), job 148106999486, producing artifact 16256856562.

| Input or output | SHA-256 |
|---|---|
| Original clock |c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599|
| Complete complex coefficient NPZ |8eff30c0f8f71a7a37424a6f9888e450f0ad4340ca2bb6a7efb0f6d71c939854|
| New marginal artifact ZIP |7ef1eb6e061ad9c6163b8e5fa9fefecbca0ab7ca8f22b46f67cc8497e433c6a8|
| Complete scalar JSON |41e9c2792cc97d987b40c5a4c99641c00136c28cb9b3a029e937e60309a8ac8a|

The actual pull at 2026-12-09 06:49:06.466185521 UTC was a11d8216925d26807d438cd30f0cb943861cdb8b. The two instruction blobs were checked and remain b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. The integrated core cancellation and the full beta/Poisson factorization were independently checked. The finite saddle and nonlinear raw zero still require their own complete arguments.
