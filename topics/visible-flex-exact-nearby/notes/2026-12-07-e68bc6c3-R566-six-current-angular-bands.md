# Six angular bands and the time-ordered causal feedback

At the nonlinear four-mode solution of R556, add one more lower band to the [complete five-band matching operator](2026-12-07-e68bc6c3-R566-five-current-angular-bands.md). At cutoffs \(L=2^{21},2^{20},2^{19},2^{18},2^{17},2^{16}\) use thresholds \(384,2400,2600,2600,3600,17000\), respectively. The entire mixed compression, including its exceptional part above \(2^{60}\), has inverse norm **below 13**. The finite boundary retains \(0\le j<65536\) and at most **59839** larger magnitudes.

## The two phase heights on the same contour

Retain the finite labels \(u_0,v_0=g(u_0)\), the midpoint \(w_0=(u_0+v_0)/2\), and the true reparameterization \(h\) of the five-band proof. Now \(|\Im w_0|=.00377\). Uniformly on the real circle the actual ratio \(h'(g(x))g'(x)/h'(x)\) lies between \(p=.80624/1.38518\) and \(1/p\), by the northern density estimate. On \(|\Im z|\le.038\) the finite derivative has norm below 2.883. Put \(d=.00494,\ q=d/.038\). Integrating the even and odd Taylor coefficients of \(g'\) on a vertical line gives
\[
 \left|\frac{\Im g(x+it)}t-g'(x)\right|\le2.883(\operatorname{arctanh}(q)/q-1)<.01641,\qquad
 |\Re g(x+it)-g(x)|\le 2.883d[-\log(1-q^2)]/(2q)<.000934
\]
for \(|t|\le d\). Since \(.9744<h'<1.0258\) on the real line, the integrated finite ratio lies between \(p(.9744)/1.0258-.01641\) and \(1.0258/(p(.9744))+.01641\). The image of the \(.00494\) input strip under the midpoint covers the desired line. In fact both finite heights on that line have the same sign and lie below .004908 by their sum and ratio. Univalence follows from the positive real derivative on this convex strip, as in the five-band proof.

The [four R561 schedules](2026-12-07-e68bc6c3-R556-analytic-labels-receipt.json) give \(|h'-1|<.06821\) on .00691, \(<.04425\) on .005748, and \(|h''|<7.56\) on the real axis. At either finite ordinate the vertical average \(\Im h(z)/\Im z\) differs from \(h'(\Re z)\) by less than .01739, using the even Taylor sum on .00691. At the second ordinate also charge \(7.56(.000934)\) for its real shift. In particular, with \(q_*=\Im h(g(x+it))/\Im h(x+it)\), the lower bound is
\[
 q_*\ge p
 \left(1-\frac{.01739+7.56(.000934)}{.9744}\right)
 \left(1-\frac{.01641}{p(.9744)/1.0258}\right)
 \big/(1+.01739/.9744) > .5408.
\]
For the upper bound replace the real numerator ratio by \(1/p\), and use
\((1+(.01739+7.56(.000934))/.9744)
 [1/p+(1.0258/.9744)(.01641)]/(1-.01739/.9744)<1.812\).
Thus the smaller and larger of the two true phase heights have ratio at least .54. Their sum is at least \(2(.00377)(.9744-.01739)\). For larger index \(j\) and smaller \(k\le.54j\) the resulting exponential is bounded by \(\exp[-.00468(.54j-k)]\), since \((rj-k)/(1+r)\) increases with \(r\).

The true opposite-end ordinate fits the .005748 strip, even on the .00003 short-collar disks, since \((1+.04425)(.004908+.00003/.95575)<(1-.04425)(.005748)\). The material tube is still narrower than .020 by the R561 factor \(3.426294/.86\). For the opposite finite density the even/odd Cauchy sums on .038 give \(\Re b_-^0>.57,\ |\Im b_-^0|<.29\); the sharper lower bound .579 follows from \(.617-2.168(.00494/.038)^2/(1-(.00494/.038)^2)>.5796\). Thus \(\Re s_e>(.579-.04425(2.168))\int z\), \(|\Im s_e|<(.29+.04425(2.168))\int z\), and still \(\Re s_e>.44t^{3/2}\) in either root collar. The vertical Sonin factor is below 1.61. The density satisfying \(r_-=h'b_-^0\) is below 2.27 in modulus; \(1/|r_+|<1/.13,\ |r_\pm|<10\) remain valid. All majorants for the small-collar polynomial recurrence and the .020 jet enclosure therefore retain their inputs. The Fourier geometric multiplier is below 50000, including both signs and components. With the full \(2\,10^{16}\) contour mass this prices each edge from \(j\ge a\) to below \(k(a,m)=\lfloor.54a\rfloor-m\) by \(10^{21}e^{-.00468 m}\) in both orientations.

## Causality inside the complete remainder

Let \(H(\tau)=\|M_\tau\|/\sqrt{z(\tau)}\) and \(A_0(\tau)=\int_{\tau_S}^{\tau} z\). The actual retarded kernel is bounded by \(62/\sqrt{z(s)z(t)}\) in ordinary optical-length measure by R564. Along any future causal path the optical time gain per unit material time is at most \(z/.80624\); this follows first on each true null leg and then on the cone between the two characteristic speeds. At either fixed end of the kernel its support in the other optical spatial coordinate has length at most \(2(A_0(t)-A_0(s))/.80624\), including periodization. The \(L^2\) Schur bound uses the same length in both directions. In the central pair of potential insertions the scalar integration after pricing the two exterior chains is
\[
 \int_{s<t}H(s)H(t)(A_0(t)-A_0(s))\,ds\,dt
 =\int z(v)\left(\int_{s<v} H(s)ds\right)
                 \left(\int_{v<t} H(t)dt\right)dv
 \le \frac{.669}{4}\left(\int H\right)^2 .
\]
All six-and-higher terms therefore use \(124(.669)/(4(.80624))<25.73\) in place of 130. The ordered good edge factors and every restored failed edge are bounded uniformly up to their adjacent middle insertion, so this argument covers the product of their full bounds. All intermediate modes, including the zero mode, remain in the final retarded kernel.

## Quantitative Schur complement

Use \(X<2669.3,\ Y<1.21582(9350)\) as in the five-band proof. At the five older cuts take \((m_1,m_2,n_1,n_2)=(10000,9800,15900,14400)\). At \(2^{16}\) take \((10200,9600,13900,11500)\); its five internal thresholds are \(25189,21489,4002,2102,104\). The powers, order factorials and telescope through the first failed step are unchanged. The repeated matching term at the lowest square is below 47847.242. The [whole and unequal cap prices](2026-12-07-e68bc6c3-R557-two-lower-cap-cuts.md) at \(2^{16}\) are \(2.011520,733.667098\) and \(.015324261,.505141545\), respectively, in southern/northern order. The full nonplane first-wave integral at this cutoff is below 829. With the northern adjoint the complete comparison matrix is bounded entrywise by
\[
\begin{pmatrix}
974&1003&1060&1187&1600&3501\\
1003&1004&1061&1187&1602&3521\\
1060&1061&1063&1190&1609&3607\\
1187&1187&1190&1198&1637&4013\\
1600&1602&1609&1637&1804&6479\\
3501&3521&3607&4013&6479&51437
\end{pmatrix}.
\]
Use weights \((65,70,90,120,225,750)\). The six exceptional cross costs beyond the previous finite directional head are bounded by \((.288,.292,.307,.365,.591,1.484)\). Their weighted quadratic sum has square root below .096. The finite directional head adds less than .0001 by the R566 arithmetic since it lands far above all the small-cut bands. The full exceptional square costs below .05236. The real-part complement pivots from the directed lower sine prices exceed \(1373,13273,14111,13267,16180,5228\). Consequently
\[
 \frac1{65}+\frac{(1+.0961/\sqrt{65})^2}
 {.1464809701-.0526-.0961^2}<13
\]
bounds the reconstructed projected inverse. The [Q160 source](2026-12-07-e68bc6c3-R566-centered-contour-prices.mjs) uses **--current-six-bands**. The exhaustive integer sieve at the six thresholds gives \(23566,4999,3604,3600,3322,20748\) magnitudes in increasing frequency ranges; the comma-separated SHA256 is `a55665a071f4dfad66cbc651a14f9662356f22d19c2fe593a1f7ce1f4c416fbe`. The remaining finite coupling and the nonlinear zero still have to be established.
