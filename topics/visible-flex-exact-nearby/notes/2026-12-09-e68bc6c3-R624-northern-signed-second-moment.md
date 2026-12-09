# The signed second moment and the full northern material turning numerator

Use the [R629 bare pole](../results/R629-the-complete-analytic-regular-parent-and-its-returning-history-buffer.md), the actual endpoint root functions of [R625](../results/R625-the-signed-turning-profiles-and-both-finite-core-corrections.md), and the complete physical coefficient, including the designated pure third-radial derivative. On the real northern core, for every signed incident foot and every inward material depth $0<t\le .0002544$, the complete numerator differs from its actual turning value by at most $1.84794\sqrt t+8162.74t$ plus the two measured seam contributions in (6). The bound at the outermost depth is below 2.107. The following identities evaluate the finite-depth error on the original true characteristic. They preserve the signs of the radial joins before taking an error norm.

## 1. The second moment on one actual characteristic

Let \(t\) be inward material time, \(q=t\mu,\ z=\sqrt q,\ l=\mu'/(2\mu)\); absorb the inward orientation into \(H\). On a fixed incident foot set \(c=l-H,\ b=k_{\rm opp}\sqrt\mu\), and let \(d\nu(v)=3\sqrt{v}\,dv/2\) on \([0,1]\). Write
\[
 u=\int_0^1 b(tv)/b(t)\,d\nu(v)-1,\qquad b'/b=c+\Delta,\qquad
 |\Delta(t)|\le R t^{3/2},\qquad
 D_2(t)=\frac{u+(2/5)t c(t)}{t^2}.
\]
The mixed-trajectory estimate for \(R\) is R629 (15) with the exact physical \(Q(t)\) cancellation. All quantities are on the same incoming foot. Let \(v_0=c(0)\) and \(d_0=c'(0)=l'_0-D_0H_0\) denote the one-sided values at that root (below \(d_0\) is used only for this derivative). Write \(b_1=\sup|c|+R h^{3/2}\) on \(0\le t\le h\), \(\eta(t)=\sup_{0\le\xi\le t}|c(\xi)-v_0|+Rt^{3/2}\). At every \(t>0\) one has
\[
 \left|D_2(t)-\frac4{35}(d_0+v_0^2)\right|
 \le \frac25 t^{-7/2}\int_0^t \xi^{5/2}|c'(\xi)-d_0|\,d\xi
 +\frac14 R\sqrt t+\frac4{35}\eta(2|v_0|+\eta)
 +\frac8{315}e^{b_1t}b_1^3t.                                      \tag{1}
\]
One may keep the first integral signed and apply the inequality to the other three terms alone.

Indeed \(b(tv)/b(t)=e^{-A_v}\) with \(A_v=\int_{vt}^t(c+\Delta)\). Integrating \(-\int_{vt}^t c\) by parts against \(\nu\) gives
\[
 -\frac25t c(t)+\frac25t^{-3/2}\int_0^t\xi^{5/2}c'(\xi)\,d\xi.
\]
This is valid through a radial join because \(c\) is continuous and piecewise absolutely continuous on the characteristic. After division by \(t^2\), \(\Delta\)'s linear cost is at most
\(\frac25R\sqrt t\,(1-\int v^{5/2}d\nu)=R\sqrt t/4\).
For the quadratic term subtract \(v_0^2(1-v)^2t^2/2\); use
\(|A_v-(1-v)tv_0|\le(1-v)t\eta\) and
\(\int(1-v)^2d\nu=8/35\).
For the remainder use
\(|e^{-A_v}-1+A_v-A_v^2/2|\le e^{b_1t}|A_v|^3/6\)
and \(\int(1-v)^3d\nu=16/105\). These give (1), including its root limit.

## 2. Physical numerator and genuinely signed jumps

Put \(i_1=(1-S_1 h)^{-1}\) where \(S_1=(2/5)e^{b_1h}b_1\), on collars with \(S_1h<1\). Set
\(N=q(\widehat P_{\rm all}-(5/36)k_+k_-/Z^2)\).
The exact identity R629 (14), with the extra pure derivative restored in \(B_{\rm all}\), becomes
\[
 \begin{split}
 N={}&\frac58D_2-\frac{15}{16}(u/t)^2
       +l^2/4-l'/2-Hl/2+B_{\rm all}\\
 &+\frac5{16}\frac{(4+3u)u^3}{t^2(1+u)^2}
  -\frac5{16}\frac{k_+/k_--1}{t^2(1+u)^2}.
 \end{split}                                                       \tag{2}
\]
This follows by exact division of \(1-(1+u)^{-2}\). The two terms on the second line have moduli bounded by
\((5/16)(4+3S_1h)S_1^3 i_1^2 t\) and
\((R/8)e^{(2/5)Rh^{5/2}}i_1^2\sqrt t\), respectively. The first line can be compared with its root value without separately bounding its singular precursors:
\[
 N_0=\frac{d_0+v_0^2}{14}-\frac3{20}v_0^2
   +l_0^2/4-l'_0/2-H_0l_0/2+B_{{\rm all},0}.
\]
In particular \( |u/t+2v_0/5|\le (2/5)|c(t)-v_0|+t|D_2(t)|\). Substitution for \(c,d_0,l\) gives precisely the full signed coefficient of R625 with its additional pure term as in the [complete physical leading profile](2026-12-09-e68bc6c3-R624-complete-two-temporal-root-reference.md).

For estimating continuous pieces of the first moment in (1) write \(D_\sigma=D_0\pm(z/Q)\partial_\theta\) in physical inward variables with consistent signs. Along a smooth piece,
\[
 |D_\sigma(D_0H)|\le |D_0^2H|+(z/|Q|)|\partial_\theta D_0H|.
\]
At time \(t\), \(c'=l'-D_0H\mp(z/Q)H_\theta\). Thus one can bound \(c'-d_0\) using the current change in \(l'\), the integral of the displayed derivative from the root, seam jumps of \(D_0H\), and the single current drift term \(zH_\theta/Q\). No derivative of the square-root velocity at the turning time is required.

For a seam at time \(t_k\), a step \([c']_k{\bf1}_{t\ge t_k}\) in the integrand of (1) contributes the signed amount
\[
 \frac1{14}\left(1-(t_k/t)^{7/2}\right)[c']_k
\]
to (2) for \(t\ge t_k\), including the factor \(5/8\). The separate direct jump contributes \([B_{\rm all}]_k\). Both are evaluated at the crossing point of **that** foot and remain constant in the signed variation decomposition along that foot. The smooth variation after crossing is still integrated separately. In the metric-smooth cores all other third derivatives involving at least one \(\theta\) derivative have continuous traces across a material time seam: the traces of the two-jet agree as functions on the entire circle and may be differentiated in \(\theta\). Consequently, with \([\,]_\mathrm{in}\) taken in the chosen inward sense and physical \(\tau\) derivatives on the right,
\[
 [D_0H]_\mathrm{in}=w^{-2}(u_g/C+p/W)[v_{\tau\tau\tau}]_\mathrm{in},
 \qquad [B_{\rm all}]_\mathrm{in}=-p[v_{\tau\tau\tau}]_\mathrm{in}/(w^2W).
\]
Here \(u_g=w'/w\) is the original outward coordinate's metric logarithmic derivative. These identities follow by differentiating
\(H=u_g S/C+pF/(CW),\ g=2p(S-M^2/C)/W-u_g\) and the full term \(-D_0g/2\); all coefficients multiplying the jump have a common trace. Inward reversal changes the signs of both \(H\) and the material derivative in \(D_0H\). Thus \([c']_\mathrm{in}=-[D_0H]_\mathrm{in}\). For a weighted absolute sum the exact positive integral of the \(D_2\) step factor against \(dt/\sqrt t\) from \(t_k\) to \(h\) is
\[
 2(\sqrt h-\sqrt {t_k})-\frac{\sqrt {t_k}}3\bigl(1-(t_k/h)^3\bigr).
\]
This permits either the paired signed jump or separate outward bounds to be used. A piece table for \(D_0^2H\) alone does not pay the jumps.

## 3. Convert the remainder to the actual optical density

Let \(d_i(t)=r_\sigma\sqrt\mu\), \(d_o(t)=r_{\rm opp}\sqrt\mu\),
\(d_*=r_0(u_\sigma)\sqrt{\mu_0}\),
\(\bar d_o=\int d_o(tv)\,d\nu(v)\).
R629's exact one-foot identity \(ds/dt=\sqrt t\,d_o\) gives \(s=(2/3)t^{3/2}\bar d_o\). Set \(A=d_i/d_*,\,B=d_o/d_*,\,\bar B=\bar d_o/d_*\). On the real inward branch,
\[
 \sqrt t \left[\frac{N}{r_\sigma\sqrt q}
      - C_{\rm all}(u_\sigma)s^{-2/3}\frac{ds}{dt}\right]
 =\frac{(N-N_0)A^{-1}+N_0(A^{-1}-B\bar B^{-2/3})}{d_*},
 \qquad C_{\rm all}(u_\sigma)=(2/3)^{2/3}N_0/d_*^{4/3}.             \tag{3}
\]
For the opposite density ratio use
\(r_{\rm opp}=k_{\rm opp}/(q_e\psi_e'(u_{\rm opp}))\);
at a northern endpoint first remove the known \(6S\) translation. Then \(|u_\mathrm{opp}-u_\sigma|=6s\), so the real logarithmic derivative ratio differs by at most \(6s\sup|\psi_e''/\psi_e'|\). For comparison on the common midpoint circle \(x=(u_\sigma+u_\mathrm{opp})/2\), retain the extra change from \(C_{\rm all}(u_\sigma)\) to \(C_{\rm all}(x)\), at most \(3s\|C_{\rm all}'\|_\infty\). Use a common \(s_0\), or separately charge the difference between it and the material stopping curve \(s(h,u_\sigma)\). Formula (3) is pointwise; the full two-carrier insertion still needs an angular multiplication bound for its variable coefficient. The separate exact label-pole and regular cosecant contribution on the common northern collar is already priced in the [two-carrier label calculation](2026-12-09-e68bc6c3-R624-true-northern-label-and-sine-charge.md).

## 4. The actual northern material enclosure

Use the [original fourth-jet and seam receipt](2026-12-09-e68bc6c3-R624-original-physical-root-fourth-jets.md), the [whole signed directional derivatives](2026-12-09-e68bc6c3-R617-signed-turning-density.md), and R629 (14)–(17). These measure the same R607 scalar and clock. In the following \(h=.0002544\), which lies inside both measured collars. On the larger .0003 collar the [directed north root slope](../results/R624-signed-root-resolvents-and-the-true-jost-core.md) \(\mu(0)>2.273511263\), together with \(|\mu'|\le 95.719262/2\), gives \(\mu>2.25915337\); the old uniform upper bound is 2.274. Equation (15) of R629 gives \(|Q|>.0805\) throughout every requisite mixed trajectory. Consequently set \(V=\sqrt{2.274}/.0805\) so that \(z/|Q|\le V\sqrt t\). Retain \(|H|\le.036717406,\ |H_\theta|\le.157697888\) and put \(R=2V e^{.036717406 h}.157697888<5.90826\). The original opposite-foot comparison is a mixed-path inequality in physical angles; it does not require the two characteristic legs to coincide.

From \(\mu(t)=\int_0^1q'(vt)\,dv\) its first three derivative bounds are \(95.719262/2, 10^{-6}/3,3.285\,10^{-47}/4\). For \(l=\mu'/(2\mu)\), differentiating the quotient therefore gives \(|l|<10.59239,\ |l'|<224.39712,\ |l''|<9507.600\). Denote the full absolute bounds on \(l,H,l',H_\theta,D_0H,D_0^2H,\partial_\theta D_0H\) by \(l_m,H_m,l_1,H_x,H_1,H_2,H_{1x}\). On each continuous piece of a real incident foot,
\[
 C=l_m+H_m,\quad k_c=l_1+H_1+V\sqrt h H_x,\qquad
 k_{cc}=l_2+H_2+V\sqrt h H_{1x}.
\]
Here \(l_2\) bounds \(|l''|\). Then \(|c-c(0)|\le k_ct\), and, after removal of its directed seam step, \(|c'-d_0|\le k_{cc}t+V H_x\sqrt t\). This follows by integrating the smooth one-sided derivative of \(D_0H\) along the actual foot and charging only the current \(zH_\theta/Q\). In particular \(k_c<226.27253,\ k_{cc}<9583.68611\).

Let \(E=k_c+R\sqrt h,\ b_1=C+Rh^{3/2}\) and take \(S_1,i_1\) from §2. The smooth coefficients on the right of (1) are
\[
 d_s=VH_x/10+R/4,\qquad
 d_t=4k_{cc}/45+(4/35)E(2C+Eh)+(8/315)e^{b_1h}b_1^3.
\]
They give \(d_s<1.77248,\ d_t<1433.914\). The only join along either northern foot occurs at the fixed physical time \(6.230769230769231\), at inward distance \(t_k\) within \(1.9\,10^{-12}\) of .000151100308747. Let \(s_k=[c']_k\) in the signed inward direction and \(J_H=1.12584\,10^{-6}>|s_k|\). Thus the exact moment has the representation
\[
 D_2(t)=\tfrac4{35}\left(d_0+v_0^2+s_k[1-(t_k/t)^{7/2}]_+\right)
              +e(t),\qquad |e(t)|\le d_s\sqrt t+d_t t.                \tag{4}
\]
The resulting full \(|D_2|\) bound is 39.15914. Relation (4) retains the actual crossing point of the foot in \(s_k\).

There is a derivative bound for the moment which requires no fifth derivative of the field. Since \(\bar b'=3(b-\bar b)/(2t)\),
\[
 tD_2'=-\tfrac72D_2+\tfrac25(c'+c^2)-tcD_2-(1+u)\Delta/t.
\]
Insert (4), then subtract the constant term and the explicit derivative of the step. This gives, away from the single join and as a one-sided bound on either side,
\[
 |D_2'|\le 13.3000/\sqrt t+11197.667+
  \tfrac25 J_H(t_k/t)^{7/2}{\bf1}_{t\ge t_k}/t.                     \tag{5}
\]
For the first two coefficients the directed verifier uses
\(7d_s/2+2VH_x/5+R(1+S_1h)\) and
\(7d_t/2+(2/5)(k_{cc}+k_c(2C+k_ch))+C\sup|D_2|\).
There is no atom in \(D_2\) itself.

To put (4) into (2) use
\(\big|(u/t)^2-4v_0^2/25\big|\le (2k_c/5+\sup|D_2|)(S_1+2C/5)t\).
The changes of \(l^2/4-l'/2-Hl/2\) contribute at most
\((l_m l_1+l_2+H_m l_1+l_m(H_1+V\sqrt h H_x))t/2\).
Together with both terms on the second line of (2), the resulting two smooth coefficients before \(B_{\rm all}\) are \(1.84794\) and \(7984.74\). The R617 table gives \(\sup |D_\pm B_{\rm reg}|<177.271\). For the extra pure term \(B_3=a_0 h_3\), the new original fourth-jet table gives \(|D_0B_3|\le.031862285,\ |h_3|<.000002106781,\ |h_{3\theta}|<.000256105,\ |a_0|<.728048\). The original physical .005 strip bound \(|a_0|<2.82\) in the complete R630 physical impulse gives \(|a_{0\theta}|\le564\) at real points. Restoring \((z/Q)\partial_\theta B_3\) costs at most \(V\sqrt h(564\cdot.000002106781+.728048\cdot.000256105)\). Hence the full pure derivative on smooth pieces is less than .03228. With \(J_B=1.93137\,10^{-6}\) bounding the sole measured jump of \(B_{\rm all}\), the result is
\[
 \boxed{\quad |N(t)-N_0|\le 1.84794\sqrt t+8162.74t
       +J_B{\bf1}_{t\ge t_k}
       +\tfrac1{14}J_H[1-(t_k/t)^{7/2}]_+ .\quad}                   \tag{6}
\]
No jump is charged before the material foot reaches the actual joining time. The two jumps come from the same third-radial trace. Their signed values in §2 may replace the independent absolute values in (6). The [standalone integer certificate](2026-12-09-e68bc6c3-R624-northern-signed-second-moment.mjs) checks 18 outward gates, including (5), the full pure derivative and the complete outermost envelope. All denominators use directional rounding on a \(2^{-192}\) grid.

Formula (6) bounds the material numerator in (3). Converting it to a full fractional operator on a common optical interval requires the actual two densities, the shift to the midpoint angular label and the chosen physical cutoff. The finite matching and complete nonlinear problem retain the other terms of their original operators.

## 5. Actual angular and time derivatives of the numerator

The complex input for fixed real material time is the **whole .0003 core table** in the [direct complex physical observation](2026-12-09-e68bc6c3-R627-direct-complex-material-coefficients.md). The .00030001 selection includes the root uncertainty. Its northern row on physical width .00114 gives
\[
 |\widehat B|<3.852408,\qquad |H|<.036445105,\qquad
 |D_\pm H|<1.823234824 .
\]
At fixed material time take the input-label strip \(|\Im u_i|\le.00028\). Section 1 of R629 includes both the continuation down the incoming foot and the backward continuation along the opposite foot in that single physical strip. The complete pure term costs less than \(2.82\,e^{1062(.00114)}.000002106781\): the angular polynomial \(h_3\) has physical degree at most 1062 and its real modulus bound is the measured one on this entire core. The maximum principle for \(z^{1062}h_3(z)\) on the unit disk and its exterior counterpart give the stated exponential strip bound. In R629 (16) use \(t^{-2}R_c\le(4/35)(l_1+1.823234824)\), by its exact kernel. The remaining terms use \(|H|\le.037796969,\ |H_\theta|\le.157697888,\ |Q|>.0805\) and the above \(\widehat B,B_3\). Their sum gives the uniform complex fixed-time bound \(|N|<185.671\), also valid for its root limit \(N_0\). Each choice of one-sided trace at the material join has this bound. Thus for \(d(t)\) equal to the right side of (6),
\[
 |\partial_{u_i}(N-N_0)|_{t}
 \le \frac{e\,d(t)}{.00028}\log\frac{372}{d(t)} .                     \tag{7}
\]
Indeed the real supremum is at most \(d(t)\), while the full strip bound for the difference is 372. Apply three lines in both half strips, then Cauchy's formula on radius \(.00028/\log(372/d(t))\). This radius lies in the strip throughout the stated material interval.

For the actual derivative along the incident foot put \(D=u/t\) in the scalar moment notation of §§1–4. From \(D=-2c/5+tD_2\) and (5) it follows that \(|D'|<132.73,\ |u'|\le S_1+t|D'|<4.297\). The cubic term in (2) is \((5/16)tD^3 f(u)\) with \(f(u)=(4+3u)/(1+u)^2,\ f'(u)=-(5+3u)/(1+u)^3\). If \(k_i,k_o\) are the two actual densities then \((\log(k_i/k_o))'=-\Delta\): here \(k_i'/k_i=-H\) and \(k_o'/k_o=-H+\Delta\) along this same foot. The final ratio term of (2) consequently contributes at most
\[
 \frac9{16}\,\frac{e^{m} R i_1^2}{\sqrt t}
       +\frac14 e^m R i_1^3 |u'|\sqrt t,\qquad m=(2/5)Rh^{5/2}.
\]
Differentiate the first four smooth terms of (2) directly with the derivative bounds in §4, and include (5) and the displayed cubic and ratio costs. On every smooth piece the full result is
\[
 |\partial_t N|_{u_i}\le 11.644/\sqrt t+14294+
       \tfrac14 J_H (t_k/t)^{7/2}{\bf1}_{t\ge t_k}/t.                \tag{8}
\]
The jump of \(N\) itself is \([B_{\rm all}]_k\), with modulus bounded by \(J_B\).

For the inverse time change restrict to real points of this same core with optical distance to the north \(0<s\le s_0=.0000038249\). Use \(u_i\) for the incoming endpoint label, \(u_o\) for the other endpoint label, removing its fixed translation. Then \(|u_o-u_i|=6s\) and \(r_j=k_j/(\bar Q_N\psi_N'(u_j))\). R629 and the actual northern real endpoint jets give
\[
 r_i>.95443,\qquad |\partial_{u_i}u_o|_t=r_o/r_i
    \le e^{m+\kappa s_0}<1.000086,\qquad
 \kappa=6(3.364)/.9015611125 .
\]
The first inequality uses \(\bar Q_N<.919528,\ \psi_N'<1.139416560\) and \(k_i\ge e^{-H_m h}\). In physical coordinates \(X=3\theta\), the input inverse has \(\partial_{u_i}\theta_t=1/(3r_i Q(t))\). Composing with R629's exact backward Jacobian cancels \(Q(t)\) before taking the modulus, so
\[
 |\partial_{u_i}\log k_o(t)|\le h H_x e^{H_mh}/(3\cdot.95443\cdot.0805)<.000175 .
\]
The other-label factor and the real \(\psi_N''/\psi_N'\) bound give
\(|\partial_{u_i}\log d_o(t)|<3.73181\); this applies to all preceding material times on the same real ray because the inward optical distance increases. The root-normalized ratio from (3) yields
\(\bar d_o/d_o\le \exp(2(l_m+H_m)h+2\kappa s_0)<1.00560\).
At fixed \(t\), integrate the logarithmic angular derivative under \(s=(2/3)t^{3/2}\bar d_o\) to obtain \(|\partial_{u_i}s|_t\le 3.73181\,s\). Dividing by \(\partial_t s=\sqrt t\,d_o>0\) proves
\[
                    |\partial_{u_i}t|_s<2.502\,t .                    \tag{9}
\]
The fixed midpoint label at fixed \(s\) differs from \(u_i\) by the fixed translation \(\pm3s\). On each smooth patch (7) plus \(2.502t\) times (8) therefore bounds its angular derivative of \(N-N_0\). Across the seam the additional jump is \(J_B\); the original \(N_0\) is continuous. With normalized angular measure, its contribution to the integrated angular total variation against any nonnegative weight \(v(s)\) is at most
\[
 J_B\int v(s_k(u))\, |s'_k(u)|\,du/(2\pi),\qquad
             |s'_k(u)|\le3.73181\,s_k(u).
\]
This is the one-dimensional area formula on the analytic material-time seam graph. Only seam values inside the observed optical interval enter the integral. Translation by \(\pm3s\) on each angular slice preserves its total variation. The new 11 directed checks in the same integer source cover (7)–(9) and their numerical constants. The remaining density factors in (3) have their own variation, and the complete two-carrier first insertion must use them.
