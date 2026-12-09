# The complete physical northern two-temporal first insertion

For the original R607 field, the actual finite-depth northern first-insertion correction is strictly negative, with both temporal carriers, both spatial signs and every off-diagonal interaction retained. The physical coefficient includes its designated pure third radial derivative, actual density, actual two feet, label-pole difference, regular sine term and all material seams. On the common optical interval \(0<s\le s_0=.0000038249\), its negative margins in the original angular order-\(1/6\) form norm exceed
\[
 \boxed{\quad .1056,\quad 1.2547,\quad 1.6959
       \quad\hbox{at }J=2^{22},\,2^{24},\,2^{26},\ \hbox{respectively}.\quad}
\]
The [exact rational certificate](2026-12-09-e68bc6c3-R624-complete-physical-northern-first-insertion.mjs), source commit 81650d82207a876df04fcb48e206f214157ede63, checks 47 gates. The proof below passes from the actual root reference to the full physical coefficient throughout this collar. Later ordered insertions, other portions of the optical interval, original port maps and the full finite matching operator keep their separate accounts.

## 1. The operator and one common physical incident foot

Use normalized angular measure \(dx/(2\pi)\). For any Fourier mask \(P\) supported on \(|j|\ge J\), put
\[
 D=P|-i\partial_x|P,\qquad {\cal D}=\operatorname{diag}(D,D),\qquad
 H_a(s)f=\sum_{\rho=\pm1}e^{i\rho3Ds}a_{3D/\Omega,\rho}(s)f_\rho,
 \quad \Omega<4.59.
\]
These are the original finite-interval Jost amplitudes. The map \(H_1\) replaces them by one. The carrier convention is \(\rho|j|\); it does not replace the two spatial signs by one sign.

Let \(U_{\rm all}(s,x)\) be the original physical potential after subtraction of the finite-interval reference cosecant pole. Define first on finite Fourier vectors
\[
 {\cal R}_{N}^{\rm phys}
 =\int_0^{s_0}
   \{H_a(s)^*M_{U_{\rm all}(s,\cdot)}H_a(s)
       -H_1(s)^*M_{U_{\rm all}(s,\cdot)}H_1(s)\}\,ds.               \tag{1}
\]
The claimed inequality is
\({\cal D}^{1/6}{\cal R}_{N}^{\rm phys}{\cal D}^{1/6}<-m_J I\)
with the displayed \(m_J\). Compression occurs only at the input and output of the multiplications. The fixed original root phases are unitary diagonals commuting with \({\cal D}\); northern inward reversal conjugates the same two-carrier form.

Remove the fixed \(6S\) northern translation from the two endpoint labels and choose **the same** incident label \(u_i=x-3s\) in all four temporal entries. The other label is \(u_o=x+3s\); exchanging these two once throughout has the same estimates. This is a representation of one scalar physical potential \(U_{\rm all}(s,x)\), not a separate choice of potential for each carrier.

Let \(t\) be inward material depth from the actual northern root, \(q=t\mu\), and write \(r_i,r_o\) for the two true densities. The exact bare numerator \(N\) of [the signed second-moment calculation](2026-12-09-e68bc6c3-R624-northern-signed-second-moment.md) gives
\[
 U_{\rm all}
 =U_b+G_{\rm lab},\qquad U_b=\frac{N}{q r_i r_o},
\]
\[
 G_{\rm lab}(s,x)
 =5K_{\psi_N}(x+3s,x-3s)
   +\frac5{36}\{s^{-2}-\Omega^2\csc^2(\Omega s)\}.                 \tag{2}
\]
The exact endpoint-label identity produces (2), including its factor and measure \(ds\).

Put \(N_0(u_i)=N(0,u_i)\). The entire physical root function is
\[
 C(u_i)=(2/3)^{2/3}N_0(u_i)
        [r_0(u_i)\sqrt{\mu_0}]^{-4/3}.
\]
This is \(C_N^{\rm all}\) in the [complete two-temporal root reference](2026-12-09-e68bc6c3-R624-complete-two-temporal-root-reference.md), including the pure term. With
\[
 F(s,u_i)=U_b(t(s,u_i),u_i)-C(u_i)s^{-2/3}
\]
the full coefficient difference is exactly
\[
 U_{\rm all}(s,x)-C(x)s^{-2/3}
 =F(s,x-3s)+s^{-2/3}\{C(x-3s)-C(x)\}+G_{\rm lab}(s,x).            \tag{3}
\]
All three terms in (3) are charged below.

## 2. Actual material and density bounds

Use \(h=.0002544\). The [114-piece original fourth-jet certificate](2026-12-09-e68bc6c3-R624-original-physical-root-fourth-jets.md) and the complete signed-moment certificate cover the larger .0003 core with its original root uncertainty. In particular
\[
 \mu>2.25915337,\quad \mu_0>2.273511263,\quad \mu<2.274,
 \quad |H|<.036717406,\quad |l|+|H|<10.629124=:C_1,
 \quad l=\mu'/(2\mu).
\]
The actual northern endpoint bounds from [R629](../results/R629-the-complete-analytic-regular-parent-and-its-returning-history-buffer.md) are
\[
 .919527<\bar Q_N<.919528,\quad
 .9015611125<\psi_N'<1.139416560,\quad |\psi_N''|<3.364.
\]
Define
\[
 d_* = r_0(u_i)\sqrt{\mu_0},\quad
 d_i=r_i\sqrt\mu,\quad d_o=r_o\sqrt\mu,\quad
 \bar d_o=\frac32\int_0^1\sqrt v\,d_o(tv)\,dv .
\]
The exact optical change of variables is
\[
 s'=\sqrt t\,d_o,\qquad s=\frac23t^{3/2}\bar d_o.
\]
The rational checks give
\[
 1.43913<d_*<1.819013,\qquad
 1.43455<d_i,d_o<1.81904.                                      \tag{4}
\]
In particular \(s(h)>(2/3)(1.43455)h^{3/2}>s_0\) for every real incident foot. Thus the whole common optical interval in (1) lies in the certified material core.

Set \(A=d_i/d_*, B=d_o/d_*,\bar B=\bar d_o/d_*\).
Because \(r_j=k_j/(\bar Q_N\psi_N'(u_j))\) and \(|u_o-u_i|=6s\),
\[
 |\log A|\le C_1t,\quad
 |\log B|\le C_1t+\kappa s,\quad
 |\log\bar B|\le C_1t+\kappa s,\qquad \kappa=22.388.              \tag{5}
\]
The latter bound holds by the positive average and the monotonicity of \(s(t)\).
With \(b=C_1h+\kappa s_0\), (5) yields
\[
 AB>.99452,\qquad A\bar B>.99452,\qquad
 s\le1.2161\,t^{3/2}.                                        \tag{6}
\]
Both product inequalities are retained; the average and final density are not interchanged.

There is just one northern material seam, at inward depth \(t_k>.00015109\), within the root allowance of .000151100308747. The signed-moment result gives
\[
 \begin{split}
 |N-N_0|&\le1.84794\sqrt t+8162.74t+
       J_B{\bf1}_{t\ge t_k}
       +(J_H/14)[1-(t_k/t)^{7/2}]_+,\\
 J_B&=.00000193137,\qquad J_H=.00000112584,\\
 |\partial_tN|_{u_i}
 &\le11.644/\sqrt t+14294+
      (J_H/4)(t_k/t)^{7/2}{\bf1}_{t\ge t_k}/t .                 \tag{7}
 \end{split}
\]
The last inequality is on smooth pieces and their one-sided traces.
The sole jump of \(N\) itself is \([B_{\rm all}]\), bounded by \(J_B\); the moment term is continuous. The complete actual root satisfies \(|N_0|<118.071\): use the signed regular root bound 118.0705964 and the measured pure root contribution below \(7.761\,10^{-7}\). Therefore \(|N|<121\) on this core.

## 3. A scaled remainder with a fixed angular strip

Work at fixed material time first. Define
\[
 {\cal G}(t,u_i)=tF(s(t,u_i),u_i)
 =\frac{N}{d_i d_o}
       -C(u_i)(3/2)^{2/3}\bar d_o^{-2/3}.                      \tag{8}
\]
It is important that the root value is subtracted before estimating derivatives. Equivalently
\[
 {\cal G}=
 \frac{N-N_0}{d_*^2 AB}
 +\frac{N_0}{d_*^2}\{(AB)^{-1}-\bar B^{-2/3}\}.                \tag{9}
\]
From (5),
\[
 |(AB)^{-1}-\bar B^{-2/3}|
 \le e^{2b/3}e^{\ell}
      \left(\frac83 C_1t+\frac53\kappa s\right),\quad
 \ell=\frac83 C_1h+\frac53\kappa s_0 .
\]
Insert (6) and (7) into (9). The directed constants give the convenient bound
\[
 |{\cal G}(t,u_i)|\le
 \delta(t):=.9\sqrt t+5650t+10^{-6}{\bf1}_{t\ge t_k}<1.452.     \tag{10}
\]
The last \(10^{-6}\) pays both seam envelopes in (7), including their density factor. It is not present before the seam.

For every fixed real material time the same function is analytic on
\(|\Im u_i|\le a=.00028\).
The complete complex input is the whole .0003-core table of
[the direct physical observation](2026-12-09-e68bc6c3-R627-direct-complex-material-coefficients.md), with 13364 original pieces and 1024 closed arcs per piece. These are not just root values.
The signed-moment certificate, §5, uses that table and the entire pure jet to prove
\(|N|<185.671\) on this fixed-time strip.
R629 gives \(\Re r_i,\Re r_o>.718\) and
\(\Re s\ge(2/3)(.718)\sqrt{2.25915337}\,t^{3/2}\).
The physical root reference has \(|C|<125\) on the larger label strip .00056.
The positive-real branch of \(s^{-2/3}\) therefore gives
\[
 |{\cal G}|
 \le \frac{185.671}{2.25915337(.718)^2}
 +\frac{125}{[(2/3)(.718)\sqrt{2.25915337}]^{2/3}}
 <320.                                                       \tag{11}
\]
The same bounds hold for either one-sided trace at the original seam. No analytic extension in material time is invoked.

Three lines in each half strip, followed by Cauchy's estimate on radius
\(a/\log(320/\delta(t))\), gives
\[
 |\partial_{u_i}{\cal G}|_t
 \le\frac e a\,\delta(t)\log\frac{320}{\delta(t)}.                \tag{12}
\]
The radius is admissible since \(\delta<1.452<320/e\).
For positive \(x,y\), the function \(\phi(x)=x\log(320/x)\) satisfies
\(\phi(x+y)\le\phi(x)+\phi(y)\).
Apply this to the three terms in (10), retaining the support of the seam term when estimating \(1/t\).

There is one additional chain derivative when the optical time is fixed.
The same physical proof gives
\[
 |\partial_{u_i}t|_s<2.502t,\qquad
 |\partial_{u_i}s|_t\le3.73181s.                              \tag{13}
\]
For completeness let \(L_i=\partial_t\log d_i\),
\(L_o=\partial_t\log d_o\), and
\(\bar L_o=\partial_t\log\bar d_o\), on the chosen foot.
Then \(L_i=l-H\), and
\[
 L_o=l-H+\Delta-(\psi_N''/\psi_N')(u_o)\,\partial_tu_o,\quad
 |\Delta|\le5.90826t^{3/2},\quad |\partial_tu_o|=6\sqrt t\,d_o.
\]
Consequently \(|L_o|<11.281\), \(|L_i|+|L_o|<22\).
Differentiation under the positive average gives
\[
 \bar L_o
 =\frac{\int v\,d_o(tv)L_o(tv)\,d\nu(v)}{\bar d_o},
 \qquad d\nu(v)=3\sqrt v\,dv/2,
\]
so that \(|\bar L_o|\le(3/5)e^{2b}(11.281)<6.81\).
Differentiate (8), use (4), (7), (10), and \(|N|<121\):
\[
 \begin{split}
 \partial_t{\cal G}
 &=\frac{N_t-(L_i+L_o)N}{d_i d_o}
   +\frac23C(3/2)^{2/3}\bar d_o^{-2/3}\bar L_o,\\
 |t_{u_i}F_t|
 &\le2.502\{|\partial_t{\cal G}|+|{\cal G}|/t\}
 <18s^{-1/3}+40000.                                         \tag{14}
 \end{split}
\]
The possible \(J_H/(4t)\) in (7) is used only at \(t\ge t_k>.00015109\).
This calculation uses the real one-sided fourth jets and the exact moment derivative; it requires no fifth derivative.

Combining (6), (10), (12) and (14), the actual optical coefficient satisfies
\[
 |F|<.962s^{-1/3}+5650.007,                                   \tag{15}
\]
and on each smooth angular piece at fixed \(s\), with \(L(s)=\log(s_0/s)\),
\[
 \begin{split}
 |\partial_{u_i}F|_{\rm ac}
 \le{}&\frac{2.718282}{a}
 \left\{.962s^{-1/3}\left(10.11+\frac13L(s)\right)
 +5650\left(5.59+\frac23L(s)\right)+.131\right\}\\
 &+18s^{-1/3}+40000.                                         \tag{16}
 \end{split}
\]
Here \(10.11,5.59,19.59\) bound the exact positive logarithms obtained from
\(s\le1.2161t^{3/2}\) and (12);
\((10^{-6}/t_k)19.59<.131\).
The first \(s^{-1/3}\) term uses
\(.9(1.2161)^{1/3}<.962\).
All fixed-\(s\) angular derivatives in (16) are also derivatives with respect to \(x\), because \(u_i=x-3s\) is a translation on that slice.

## 4. The angular jumps in the fractional multiplier

For a real periodic piecewise \(C^1\) function \(f\), with jumps \(a_\ell\), put
\(T=PM_fP\), \(\gamma=1/6\).
The smooth signed-mask estimate in R624 (8), together with the following explicit jump calculation, gives
\[
 \|D^\gamma T D^{-\gamma}\|
 \le\|f\|_\infty
 +\frac{17}{60J}\left(\|f'_{\rm ac}\|_\infty+
                       \frac{\sum_\ell|a_\ell|}{2\pi}\right)
 +\frac5\pi\sum_\ell|a_\ell|.                                \tag{17}
\]
Its reverse similarity has the same bound by adjunction.

Here is the jump argument, including the compensation in the smooth term.
Choose a zero-mean periodic sawtooth \(S_\ell\) with
\(S_\ell'=\delta_\ell-1/(2\pi)\).
Its nonzero Fourier coefficients have modulus \(1/(2\pi|k|)\).
The continuous remainder \(f_c=f-\sum a_\ell S_\ell\) is Lipschitz with
\(\|f_c'\|_\infty\le\|f'_{\rm ac}\|_\infty+\sum|a_\ell|/(2\pi)\).
Split only the commutator
\(D^\gamma T D^{-\gamma}-T\); the first term in (17) remains
\(\|f\|_\infty\), not separate norms of the split functions.

For one sawtooth, use weighted Schur with weights \(|n|^{-1/2}\).
For absolute orders \(b\le a\),
\[
 \frac{|(a/b)^\gamma-1|}{|m-n|}
       \le a^{\gamma-1}b^{-\gamma},
\]
and for \(b>a\) the bound is \(1/b\).
The row sums in one spatial sign cost at most
\(1/(1/2-\gamma)+2=5\);
the column sums cost at most \(2+1/(1/2-\gamma)=5\).
Both spatial signs cost at most ten, including every cross-sign entry.
Multiplication by \(1/(2\pi)\) proves the jump-commutator bound \(5/\pi\).
The inequalities follow from \(1-r^\gamma\le1-r\) for \(0\le r\le1\);
the sums are bounded by their elementary integrals.
This proves (17) on finite Fourier cores and then by continuation.

At fixed material time there is no angular jump: each one-sided trace is analytic. At fixed optical time the only jumps of \(F\) occur on the graph
\(s=s_k(u_i)\) of the original single northern seam. Their size is
\[
 |[F]|=\frac{|[B_{\rm all}]|}{d_*^2t_k A B}
       \le\frac{J_B}{(1.43913)^2(.99452)t_k}.                  \tag{18}
\]
There is no jump from the density, root function or signed second moment.
For almost every angular slice the seam graph gives the usual piecewise function; the one-dimensional area formula accounts for every crossing. A constant seam graph contributes no angular jump variation.

For any nonnegative weight \(v(s)\), using unnormalized angular measure for the total variation,
\[
 \int v(s)\sum_{\text{angular jumps}}|[F]|\,ds
 =\int_0^{2\pi}v(s_k(u_i))\,|s_k'(u_i)|\,|[F]_k(u_i)|\,du_i.  \tag{19}
\]
Translation from \(u_i\) to \(x\) on each fixed-\(s\) slice preserves this sum.
By (13),
\[
 |s_k'|\le3.73181s_k<\tfrac32(2.502)s_k.                      \tag{20}
\]
Thus a per-piece fourth-derivative bound has not silently suppressed a distributional atom.

## 5. All temporal entries and the integrable moments

The [actual finite-interval amplitude calculation](2026-12-09-e68bc6c3-R624-true-northern-label-and-sine-charge.md) gives
\[
 |a_{\kappa,\rho}|<1.000001,\qquad
 |a_{\kappa,\rho}-1|\le\min(1,d/(|j|s)),\qquad d=.02315.
\]
For
\[
 A_J(s)=\sup_{n\ge J}n^{1/3}\min(1,d/(ns)),
\]
one has \(A_J(s)\le(d/s)^{1/3}\) at \(s\le d/J\) and
\(A_J(s)\le dJ^{-2/3}/s\) at \(s\ge d/J\).
For a real coefficient \(f(s,x)\), the two-channel row norms give
\[
 \left\|{\cal D}^\gamma
 \{H_a^*M_fH_a-H_1^*M_fH_1\}{\cal D}^\gamma\right\|
 \le4.000002\,A_J(s)\,\|D^\gamma PM_fPD^{-\gamma}\|.           \tag{21}
\]
To see this, use
\(H_a^*M_fH_a-H_1^*M_fH_1=H_\delta^*M_fH_a+H_1^*M_fH_\delta\)
and place both order-\(\gamma\) weights on \(H_\delta\) in each term.
The row bounds are \(\sqrt2A_J,\sqrt2(1.000001),\sqrt2\).
Plancherel already includes both signed angular sectors. There is no additional spatial-sign factor and no diagonal-temporal restriction.

Let \(\Lambda=\log(s_0J/d)>0\). The following scalar moments follow by splitting at \(d/J\):
\[
 \begin{split}
 I_0&=dJ^{-2/3}(3/2+\Lambda),\\
 I_{1/3}&\le6d^{2/3}J^{-1/3},\\
 L_0&=dJ^{-2/3}(9/4+(3/2)\Lambda+\Lambda^2/2),\\
 L_{1/3}&=6d^{2/3}J^{-1/3}\Lambda+
                 9dJ^{-2/3}s_0^{-1/3}.
 \end{split}                                                \tag{22}
\]
Here \(I_p\) bounds \(\int A_J(s)s^{-p}ds\), and \(L_p\) bounds the same integral with \(\log(s_0/s)\).
Only the negative term \(-3dJ^{-2/3}s_0^{-1/3}\) of \(I_{1/3}\) is discarded. Both positive terms of \(L_{1/3}\) are retained.

Insert (15)–(16) and the absolutely continuous part of (17) into (21).
Writing \(c_J=17/(60J)\), the entire continuous-coefficient charge is at most \(4.000002\) times
\[
 \begin{split}
 .962I_{1/3}+5650.007I_0
 +c_J\bigg[&
 \frac{2.718282}{.00028}
 \left\{.962(10.11I_{1/3}+L_{1/3}/3)
       +5650(5.59I_0+2L_0/3)+.131I_0\right\}\\
 &+18I_{1/3}+40000I_0\bigg].
 \end{split}                                                \tag{23}
\]
These moments are integrable at zero. This is why the physical remainder can be added in operator norm even though the frozen leading term itself required its full signed Mellin argument.

For the seam contribution, \(s_k\ge(2/3)(1.43455)t_k^{3/2}>d/J\) at all three listed \(J\). Equations (18)–(21), including the sawtooth compensation \(17/(120\pi J)\), give the entire jump charge
\[
 \frac{4.000002(2.502)J_Bd}
 {J^{2/3}(1.43913)^2(.99452)(.00015109)}
 \left(15+\frac{17}{40J}\right).                             \tag{24}
\]
The \(2\pi\) in (19) cancels the \(\pi\)'s from (17). Formula (24) retains the full material atom on its actual optical graph; it is not a sampled or single-crossing estimate.

## 6. The actual foot, exact label and final sign

The complete physical root proof gives
\(\|C'\|_\infty<2364\) and \(|C|<125\) on the label strip .00056.
Consequently \(\|C''\|_\infty\le250/(.00056)^2\). For the second term of (3),
\[
 \|s^{-2/3}[C(x-3s)-C(x)]\|_\infty
       \le3(2364)s^{1/3},
\]
and its angular derivative is at most \(3[250/(.00056)^2]s^{1/3}\).
The shift is the same fixed-\(s\) translation for all four temporal entries.
Using
\(\int A_J(s)s^{1/3}ds\le3dJ^{-2/3}s_0^{1/3}\),
the whole foot charge is bounded by
\[
 4.000002\cdot3
 \left(2364+\frac{17}{60J}\frac{250}{(.00056)^2}\right)
 \,3dJ^{-2/3}s_0^{1/3}.                                    \tag{25}
\]
The final term of (3), the exact true-label and sine coefficient, has already been charged with these same two carriers and the common midpoint in the cited label calculation.

The exact rational gates produce this complete account:

| \(J\) | Entire root negative margin | Bare time/density, including angular AC derivative | Actual foot shift | All angular seam jumps | Exact label and sine | Retained physical negative margin |
|---:|---:|---:|---:|---:|---:|---:|
| \(2^{22}\) | .4704 | <.174368 | <.001212 | <.000000830 | <.189191 | >.1056 |
| \(2^{24}\) | 1.4253 | <.082711 | <.000473 | <.000000330 | <.087344 | >1.2547 |
| \(2^{26}\) | 1.7747 | <.038890 | <.000187 | <.000000131 | <.039683 | >1.6959 |

Subtracting the four positive charge columns from the proved whole-root form bound proves (1). The root term extends by its original signed Mellin proof. Equations (21)–(25) extend the remainder in operator norm. Thus the statement holds on the whole specified Fourier mask, not just a finite sample of orders.

## 7. Inputs, independent checks and scope

The root reference is proof 908f6fd7a81e9521edc43d3c06b76a119d5bf959 and source 47b87746ca0c6b7cdea66247503d5d4eedc82a99; its 41 directed gates had already been independently checked. The true-label charge is d096bd510a8e9174be762917737c368e372e21ba with source c493653baac54f7f8c405e9c8083b396a47a8a2e; its 20 gates were likewise checked. Those original wave and root calculations were not rerun to manufacture new inputs.

The actual fourth-jet certificate is 1c7b0aafb7c9e0138595e3bfb85b95e3b81ac781, from the unchanged original scalar and perturbation arrays. Its successful run 48286110268 contains all 114 real common pieces and both original seams. The fixed-time moment and fixed-optical-time derivative proof is 89122eaac40b72e41aff7766d5ba34a340e054eb, with source 4cea5296b15ab48a4b7e7e061ed8995e1e9a0b74. Its final source blob is fa9d030aa935e18c16a1b49418df8cedc6ef1f83. The whole .0003 complex table is the original direct observation, not an estimate copied from one endpoint row.

The new source 81650d82207a876df04fcb48e206f214157ede63, blob 69943d4e19658014d7856f96ad374fccc5e2f1c6, uses exact integer fractions; square and cube roots are enclosed by integer-power comparisons on a \(10^{-45}\) grid. Positive exponential series certify all logarithmic bounds. Root and an independent collaborator both ran its 47 gates successfully and separately checked the signed-mask BV extension, single shared incident label, area formula and logarithmic moments.

The independent Actions audit [48293592909](https://github.com/Rogerhu12/math-research-public/actions/runs/48293592909), job 148267104894, checked these two exact source blobs and passed every step: the 47 new rational gates and all 29 moment/derivative gates. Its actual partial checkout and pull completed at **2026-12-09 11:39:35.337675 UTC**, HEAD **0d3006b6d6bbc2d16d8a71dc3412278f6f0f8baa**. Root personally read the two unchanged rule blobs: root README b9484a599d60e395cafa7258690df32bca330fc2 and topic README 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. The measured topic tree was 0232a40ebc2d31416c450ebc67cfdb8b7422627d, 18482 blobs and 199798712 bytes before this proof and later small additions.

The first audit attempt 48292798097 completed its actual pull at 11:34:51.000090 UTC, HEAD a951d0c59397b6f091f741ee96ad23afced435ac, with those same rule blobs, but remained in a capacity enumeration using blob sizes in a partial clone. It did not reach either arithmetic step. Workflow fix fef469ed026767f1c5aa4792b6b2c8aab70b1156 obtains sizes from the complete topic-tree metadata and cancels only that stalled audit attempt. Both scientific source blobs are unchanged. Root also personally read the subsequent matching-CAS recovery pull 11:40:06.725534 UTC, HEAD 4d452b39b42d0cb791317213f4207bdcc342b3f3, pure job148267412881, and the same two rule blobs.

This completes the actual northern first-insertion comparison on the stated common optical core. It does not assert a sign for the entire optical interval or all ordered histories, replace the original symplectic boundary matching by a height form, or solve the nonlinear Gauss equation. Those remaining terms continue in the original complete matching problem.
