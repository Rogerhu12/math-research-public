# An effective inverse for the complete high angular block at the nonlinear rotation root

Use the four-mode nonlinear meridian, physical rotation and optical coordinates of [R556](R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md), [R560](R560-an-all-frequency-signed-half-turn-gap-at-a-nonlinear-meridional-zero.md) and [R561](R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md). In the R518 matching row retain both polar lines, placing every slow and fast component with \(|j|<J=2^{108}\) in the border before eliminating either port. The remaining high matching row, with the two exterior weights \(\sqrt{|j|}\), has inverse norm **less than 20** in the fractional row normalization below. Its physical crossing includes all intermediate frequencies. The finite border and its return through this inverse still require a separate calculation.

## Whole-field inputs

Write \(q=-k,\ z=\sqrt q,\ u=3(x+s),\ v=3(x-s)=g_\tau(u),\ D=r_+r_-\). With \(H,g,L,V\) as in the [R564 material potentials](../notes/2026-12-07-e68bc6c3-R556-complete-riemann-kernel.md), the actual residual potential is
\[
 U=P/D-V_0(s),\quad P=-q''/(4q^2)+5(q')^2/(16q^3)-Hq'/(4q^2)+B/q,\quad
 B=-D_0g/2-g^2/4-Hg/2+qL+V .
\]
Here \(D_0=\partial_\tau-(M/C)\partial_\theta\). Write \(D_u=\partial_\tau|_u\). From R561/R564, \(D^{-1}<3.573,\ \Re g_\tau'>.31,\ |r_-|_{.0008}<3\). At fixed \(u\), \(s_\tau=zr_-\), \(v_\tau=-6zr_-\). Each own-leg derivative of \(\log r_\pm\) equals \(-H\). Taking the opposite leg for one factor adds a term of absolute size at most \(6zr_+|\partial_u r_-|/r_-\). Cauchy on the .0008 strip, \(r_+<1/.59,\ r_->1/1.89,\ z<1\) give \(|D_u\log D|<80060\).

On either side of every material knot the actual field satisfies
\[
 |B|<3.21\,10^9,\quad |D_u B|<3.75\,10^{16},\quad |H|<24,\quad |D_u H|<3.03\,10^9 .
\]
The [polynomial observer](../notes/r508_physical_material_integral/meridional_wave_derivative_bounds.py) encloses the balanced radial field on every negative-band panel, including both central bubbles. Each material harmonic of order \(m\) after \(l\) physical-angle derivatives costs at most another factor \(8(m+l)\), since the physical angle derivative is a degree-one trigonometric multiplier times the material angle derivative. The meta and jet file SHA256 are ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b and 55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5.

For the actual difference of angular bandwidth nine use the R556/R564 material bounds \(1.36\,10^{-8},6.7\,10^{-7},.0001\) at radial orders zero through two, then Bernstein's inequality. Set the next unknown low radial derivative to zero in the differentiated physical projected equation. Its omitted term is exactly the mass \(P_3(C/W^{3/2})P_3\) applied to that derivative. The inverse norm is below \(1/.020\), and the angular \(L^2\)-to-sup factor is \(\sqrt7\). First differentiation gives the missing third derivative below \(6.655\,10^6\); insert it before the second differentiation, which bounds the fourth by \(8.187\,10^{13}\). The [jet recurrence and interaction prices](../notes/2026-12-07-e68bc6c3-R566-counterpropagating-prices.mjs) carry normalized mixed derivatives and the frozen auxiliary source with the positive-quintic anchor. Both Hessians in the frozen ratio separately satisfy the input boxes. The raw profile and its first two derivatives cost \(2,2.238,4000\): the affine slope is bounded by 1.118255, its positive smoothing kernel of width .002 has derivative \(L^1\) cost at most \(2(109395/65536)/.002\), the final multiplier is below two, and the cutoff equals one. The positive recurrences are widened before the stated decimal ceilings. The actual total low projection solves its ODE in the total low unknown, so the total scalar is \(C^3\) across the bookkeeping quintic knots. Consequently \(U\) is continuous and the piecewise derivative needs no jump fee.

The [metric variation oracle](../notes/2026-12-07-e68bc6c3-R566-metric-variation.mjs) uses the Q160 spline charts for the whole amplitude box. For the fourth normalized logistic derivative use \(p'=p(1-p)e'\); on \(y\le1/64,\ s=1/y\), the degree-eight polynomial exponential bound is below \(10^{-6}\). At the flat bump use the fifth Taylor coefficient of \(\exp(1-1/(1-y^2))\); for \(|y|\ge.995\) the degree-ten exponential bound is below \(10^{-12}\) in the normalized jet. On the four possible pulse edges add \(2(3.251\,10^{-6})2048^3(40)(5.91)\) to \(|q'''|\), by the normalized smoothing-bump derivative prices. The two 4096-cell outer grids overlap the true .0008 collars. Their minima for \(q\) exceed .0146264 and .00175190, and their integrals of \(|q'''|/q^2\) are below \(2.670\,10^{12}\) and \(2.716\,10^{15}\). On the two .00081 root collars the same oracle with 80 intervals per end gives \(|q'''|<38\); the pulse vanishes there.

## Interaction of different characteristic feet

Put \(d=.0008,\ t_0=10^{-9}\), using actual inward material distance. On the two omitted \(t<t_0\) collars the complete density mass is below
\[
 (2.389211+10.643272)\sqrt{t_0/d}+
 (6.084563+.387734)(t_0/d)^{3/2}<.014571 .
\]
These are R564's pointwise powers \(t^{-1/2},t^{1/2}\) integrated from the moving roots. The exact waves enlarged by the midpoint gamma factor cost 1.89001, and the plane waves cost 1.452 on each material graph, by the lower Jacobian \(1-.525\) of \(x\mapsto x\pm s\). Thus the price of the omitted exact interactions and of restoring their same-foot planes is at most \((2/3)(1.89001^2+1.452^2)\) times this mass, below .055180. The two directed parts of each sine have exterior diagonal multipliers of modulus \(1/2\), including both Hardy signs.

On the retained region the minimum optical distance \(s_*\) to either end exceeds \(.49t_0^{3/2}\). In both collars \(q\ge2t,\ r_\pm>1/1.89\); outside, the action accumulated up to \(d\) and the opposite-end action give the bound with \(d\) in place of \(t_0\). From the midpoint, comparison of either normalized cosecant wave with its directed planes costs at most
\[
 10/J^2+1.453(1.00001)\,\frac5{54Js_*}.
\]
The first price is the R523 gamma amplitude discrepancy. In free Duhamel the variable endpoint graph gives composition norm at most 1.453 for either direction, with multiplier \(1/(3J)\). Integrate \(|V_0|\) on the union of both intervals from the midpoint, cost at most \(5/(18s_*)\), using the constant-time Sonin bound on each source. The indicator restricting a given spatial point to the intervening times has norm one. Multiplication by the total mass, both evaluation norms as in the code, and the factor \(2/3\) gives less than \(2\,10^{-16}\).

For a different-foot pairing use the volume \(zr_-d\tau\,du/(2\pi)\). Replace the high wave at \(v\) by its periodic primitive, cost \(1/J\), and integrate by parts at fixed \(u\). Composition with \(g_\tau\) costs \(1/\sqrt{.31}\), while \(v_\tau=-6zr_-\) cancels the volume factor before differentiation. Each such pairing costs at most
\[
 \frac{\sup|U_{\rm left}|+\sup|U_{\rm right}|+
        \int\sup|D_u U|\,d\tau}{6\sqrt{.31}\,J}.
\]
The adjoint exchanges which exterior wave is conjugated. The numerator is below \(1.692\,10^{30}\). Bound \(P\) and \(D_u P\) by the positive polynomials in \(1/q\) in the pricing source, retaining \(q'''/(4q^2)\) separately. Use \(q\ge2t,\ |q'|<22,\ |q''|<36000,\ |D_us|<11\sqrt t\) in the collars and \(q>.00175,\ |D_us|<2\) on the outer part. The optical derivative of \(V_0\) costs at most \((5/18)(\pi/2)^3\min(s,S-s)^{-3}\). The corresponding minimum is at least \(.49t^{3/2}\) on each collar, and \(.49d^{3/2}\) outside. The code integrates each power and both boundary terms, using the measured outer integral of \(|q'''|/q^2\).

Even charging two unit different-foot products before the matching factor \(2/3\) costs below .002081 after that factor. The combined collar, plane-comparison and different-foot costs are below .057260. This leaves the same-direction first variation on the complete legs in the normalization of the [R561 sparse row](../notes/2026-12-07-e68bc6c3-R556-real-directional-sparse-budget.md). Its same-foot opposite-Hardy Hankel terms sample indices at least \(2J\). The individual leg strip price \(6\,10^{18}\) at width .00075 bounds their total by \(10^{-12}\).

## Closing the actual polar graphs

If the actual cap column obeys \(f_e=(I+F_e)s_e\), initialize the northern Wronskian test with the adjoint graph \((I+F_N)^*\). Its Wronskian then tests the actual weak northern defect. Taking the adjoint preserves all bounds, including those for the nonsymmetric raw seam. Compress the enlarged system before eliminating its high cap variables. The [R557 whole-graph bounds at larger cutoffs](../notes/2026-12-07-e68bc6c3-R557-nonlinear-complete-frobenius.mjs) give \(e_S<.018324671,\ e_N<.041415290\) by compression from \(2^{30}\).

The good and discarded paths in [R564](R564-all-repeated-wave-interactions-between-the-two-actual-turning-circles.md) cost below \(10^{-12}\) at this \(J\) for all orders at least two. For mixed cap-wave terms, the entire first variation in midpoint Sonin coordinates costs \(1.89^2(1847.842)\), the complete higher orders less than one. Changing the two Wronskian-one exterior data to midpoint data costs at most \(2.312/3\) together after the two \(\sqrt{|j|}\) weights (sum the squared midpoint Sonin bounds for the two pure columns). Even the extra reference change \(\sqrt3\) leaves the norm below 10000. Each mixed cap-wave term in the sparse-row formula contains at least one intervening \(D^{-1}P_J\); those terms and the pure cap product together cost below \(10^{-12}\). Thus the raw cost beyond the principal directional term and the two pure linear cap terms is below \(c=.05727\).

Take the exceptional set \(j\,\mathrm{dist}(j\alpha+b/j,\mathbb Z+1/2)<32\), including both Hardy signs. Its complement has diagonal modulus above 201.06; its nonzero offsets through 75318 from an exceptional frequency have modulus above \(8.18\,10^{-5}J\). The mean-zero directional norm is below 7.8, its Fourier tail after that degree below .000015, and its direct exceptional compression below \(10^{-12}\). The R560 diagonal has modulus above .1464809701. The linear cap price is at most \((1/\sqrt3+\pi(32+.775)/J)(e_S+e_N)\) on the exceptional diagonal and \(2(e_S+e_N)/\sqrt3\) elsewhere. The fractional row normalization costs an additional \(2\,10^{-12}\). The [two-sided Schur estimate](../notes/2026-12-07-e68bc6c3-R556-real-directional-sparse-budget.md) gives total exceptional error below .091845 and margin above .05463. The complementary inverse norm is below \(1/(201.06-7.8-.126253)\). Reconstruction costs at most \([1+(7.8+.126253)/(201.06-7.8-.126253)]^2\) times the larger of the two inverse norms, yielding the stated 20.

All excursions into lower frequencies inside the actual wave and both physical caps have been included. The remaining finite matching system contains the lower slow and fast exterior traces, the gauges and metric columns, and their two-way coupling to this high inverse. Its invertibility and a sufficient nonlinear radius are separate requirements for a genuine geometric solution.

## Differentiated cancellation at the two moving circles

The same high row already has inverse norm **below 19 at \(J=2^{60}\)**, and below 88 at \(2^{59}\). The proof uses the cancellation in its actual counterpropagating derivative. Let \(t\) point inward and take curvature-normalized feet first. They have equal constant initial densities \(r_{\Phi,\pm}(0)=1/\bar Q\). Hold the same foot fixed throughout, which also fixes its true label. Write \(b=\sqrt\mu\,r_{\Phi,-}\), \(T=r_{\Phi,+}/r_{\Phi,-}\), \(l=(\log\sqrt\mu)'\), \(w=l-h\) for inward \(h=\pm H\), and \(s_\Phi'=t^{1/2}b\). The four derivative enclosures from the aligned root oracle give \(|w|<12,\ |w'|<270\), and \(|l''|/2+|ll'|/2+|(hl)'|/2<20000\). Explicitly the normalized mean derivatives \(|\mu^{(i)}|/i!\) for \(i=1,2,3\) are bounded by \(115.615,4.295,514.0\) south and \(47.861,10^{-12},10^{-12}\) north. Use the prior real root values \(|h_\theta|<.189,\ |D_0h|<5.505,\ .14<Q<17\).

Both own-leg log-density derivatives equal \(-h\). Differentiating their time integral in material angle costs \(t\|h_\theta\|_\infty(Q_{\max}/Q_{\min})e^{2\|h\|t}\) since the initial curvature density is constant. The additional opposite-leg velocity is \(2z/Q\). Consequently \(b'/b=w+\epsilon,\ |(\log T)'|,|\epsilon|\le1600t^{3/2}\). For \(d=3s_\Phi/(2t^{3/2}b)-1\), integration against the positive kernel \(3\sqrt y/2,\ 0<y<1\), gives
\[
 |d+.4tw|\le66.776t^2,\quad |d|\le4.854t,\qquad
 d'=-3d/(2t)-(1+d)(w+\epsilon).
\]
For the first inequality expand \(b(ty)/b(t)\) about \(t\) by integrating \(bw\) with its first derivative bounded, and the error \(b\epsilon\) directly. The moments of \(1-y,(1-y)^2/2\) are \(2/5,4/35\); the maximum ratio of \(b\)'s is below 1.02. Thus \(|d'+.4w|/t\le 1.5(66.776)+4.854(12)+(1+.0008(4.854))1600\sqrt{.0008}\). Also \(|T-1|\le .4(1600)(1.001)t^{5/2}\). For \(P_0=1-T(1+d)^{-2}+.8tw\) the resulting bounds are \(|P_0|<223.59t^2,\ |P_0'|<816.64t\). Hence
\[
 \left|(P_0/t^2)'\right|<1264/t .
\]
These are inward derivatives along the fixed characteristic, including variation of its Jacobian.

In the true coordinates \(U=N/(qD)+\Delta\), where
\[
 N=\tfrac5{16}P_0/t^2-l'/2+l^2/4-hl/2+B .
\]
The unchanged real bulk bound of R564 gives \(|N|<1100\): the prefactor multiplying the pointwise finite material numerator bound in its bulk observer exceeds .010 on each side, and the integral price is below 10.644. Here \(\Delta\) is the change of the pole under the true endpoint label followed by subtraction of the regular cosecant part. For \(\xi=x_\Phi+s_\Phi\) fixed, let \(A=a'(\xi),b_1=a'(\xi-2s_\Phi),c=\int_0^1a'(\xi-2ys_\Phi)\,dy\). The pole difference is \(5[(A b_1)^{-1}-c^{-2}]/(36s_\Phi^2)\). With \(m=.6395,\ B_2=42,\ B_3=50000\), the derivative of the square bracket is bounded by \(s_\Phi K,\ K=4B_3/(3m^3)+12B_2^2/m^4\). Indeed \(|2c'-b_1'|\le4B_3s_\Phi/3\) and \(|c^{-3}-(A b_1^2)^{-1}|\le 6B_2s_\Phi/m^4\). The bracket vanishes to second order and \(s_\Phi'/s_\Phi<1.52/t\). The resulting derivative of \(\Delta\) costs at most \((5/36)3.04K/t+2000\); the final term bounds the regular cosecant derivative on \(|\omega s|<.01\) by its convergent sine series.

Use the original \(B'\) bound \(3.75\,10^{16}\) on the gap \(.000019\le t\le.0008\). Both on \(t<.000019\) (R560 plus the first open quintic) and outside the .0008 collars (R564), the total low third derivative costs below 25. Substitution of 25 before the fourth-derivative solve in the jet recurrence gives \(|D_uB|<1.13\,10^{14},\ |B|<2.04\,10^8,\ |D_uH|<4.1\,10^6\) there. The outer metric code now also accumulates each term with its own \(q^{-i}\) on the same 8192 closed intervals. The summed bounds on the integrals of \(|P|\), the differentiated-polynomial price without \(q'''\), and \(|q'''|/(4q^2)\) are \(4.121\,10^9,\ 2.282\,10^{15},\ .680\,10^{15}\). The boundary values satisfy \(|U|<7000/t\) by R564's bound on \(zr_-U\).

Take \(t_0=3\,10^{-12}\). The new derivative numerator including both boundaries is below \(5.413\,10^{17}\). In the sine-sine variation the two different-foot products each carry a coefficient of norm \(1/4\), also when both Hardy signs are present. Their combined price after the \(2/3\) matching factor is at most one third of the unscaled primitive-pairing bound. For the nonplane correction integrate \(\min(3.344,c/(Jt^{3/2}))\), \(c=1.453(1.00001)5/(54\cdot.49)\), against each of the two R564 density powers; both halves and their exterior masses are included. This replaces the uniform trimmed estimate and avoids charging the full mass at the nearest time. At \(J=2^{60}\) the combined first-wave price is below .05200; at \(2^{59}\) it is below .09940. The other costs, including the genuine raw cap terms, use the same Schur formula above. Its respective total exceptional costs are below .08658 and .13405. The margins are therefore above .05990 and .01243; reconstruction gives the two claimed inverse bounds.

## A common inverse leaving a sparse finite border

Set \(L=2^{24}, J=2^{60}\). For \(j=|n|/3\), let \(E\) mean \(j\,\mathrm{dist}(j\alpha+b/j,\mathbb Z+1/2)<256\). Simultaneously retain
\[
 H=E\cap[J,\infty),\qquad G=E^c\cap[L,\infty).
\]
The complete matching row on \(P_H+P_G\) has inverse norm below **25**. Both cap graphs are compressed with this single projection before the elimination of the high variables. The smaller-frequency complement now contains only \(0\le j<L\) and at most **12,770** additional absolute angular indices. The count is an exact superset over the entire R560 coefficient interval. Neither the spectrum nor the coupling of that remaining finite border is inferred from the count.

For a direct proof, at \(L\) change the edge rule in R564 to \(k(j)=\lfloor.31j\rfloor-10^6\), giving \(k_1=4200936,\ k_2=302290\). Each discarded edge costs \(30000\,10^{41}e^{-160}\); multiplying by the same four-order/discard factor in R564 costs below .04566. Its positive rational ordered formula gives a complete second-and-higher raw row below 1.283, including this discarded part and both exterior gamma factors. The uniform nonplane first-order discrepancy is below 11.819 by the integrated two-power formula above. The two remaining different-foot plane products jointly cost at most \(1.452^2(1847.842)/3<1298.605\) without differentiating either wave. The R557 cap prices at \(L\) sum to less than .435. The complete two-component wave perturbation including the first variation still costs below 10000. Thus mixed cap products after the common projection cost below .00023 and the fractional normalization throughout this enlarged system below .001. Summing the mean-zero directional bound 7.8, the other wave prices, and the full linear cap terms gives a global nondiagonal bound below 1330. On \(G\), the chord is at least \(2L\sin(256\pi/L)>1608.48\).

On \(H,H\), use the \(J\) first-wave price .05200 and R564's smaller repeated-wave estimate at its two exterior ends. Keep the stronger .00023 and .001 fees for the enlarged projected mixed products and row normalization. The sparse directional compression, the direct linear cap cost from \(2^{30}\), and the remaining terms cost below .0878 together. For \(H,G\) and \(G,H\), separate the nonzero 75318-mode directional head. A connection through this head has modulus of the complementary diagonal above \(8.18\,10^{-5}J\). Its remaining directional tail costs at most .000015. If the complementary exterior mode is at least \(J/4\), the first non-directional error is below .194 by the same differentiated cancellation and integrated plane comparison at \(2^{58}\). If the mode is below \(J/4\), R564's analytic first-insertion bound for the true reference waves makes the whole first interaction smaller than \(10^{-99}\); the directional head cannot connect these two frequencies. Taking the common global price 1.283 for repeated propagation and the full cap bound for the mixed rectangles leaves at most 2.01 in each cross term besides the head. This uses the triangle inequality for the two complementary pieces, charging the far-block analytic tail and the near-block .194 independently.

Factoring the \(G\) diagonal by its two square roots, the total exceptional error is bounded by
\[
 .0878+\frac{[7.800015/\sqrt{8.18\,10^{-5}J}
                  +2.01/\sqrt{1608.48}]^2}{1-1330/1608.48}
 <.10231.
\]
Reconstruction costs at most \([1+9.811/(1608.48-1330)]^2\) times the larger inverse, giving the stated 25. This is one Schur calculation on the full physical crossing and both real ports; it retains mutual feedback through all angular orders in \(G\).

The [integer sieve](../notes/2026-12-07-e68bc6c3-R556-finite-angular-resonance-sieve.mjs), option **--mixed-border**, encloses exactly the possible inequalities \(|j(j\alpha-t/2)+b|<256\) for odd \(t\). It keeps arbitrary-precision integers in the continued fractions, residues, lifted indices and sorting. Between \(2^{24}\) and \(2^{60}\) it retains at most 357 per dyadic interval. The SHA256 of the 12,770 increasing decimal integers joined with commas is 09f16634567decd3d59b8ad10cc9c323f2975c2712c7dbfc9aaafa3a4988df50.

The [two lower material-frequency bands](../notes/2026-12-07-e68bc6c3-R566-two-lower-angular-bands.md) enlarge this very same compression to include all nonexceptional orders from $2^{22}$ through $2^{24}$ at threshold 384. Its complete inverse costs less than 53. The remaining finite boundary contains $0\le j<2^{22}$ and at most 13,836 additional angular magnitudes.

The [complex collar calculation](../notes/2026-12-07-e68bc6c3-R566-million-mode-border.md) includes all nonexceptional frequencies from $2^{21}$ at threshold 256, and from $2^{20}$ to $2^{21}$ at threshold 3072, jointly with the original exceptional tail. The inverse is below 55. The common finite border contains $0\le j<2^{20}$ and 18,091 further possible magnitudes.

The [three-band extension](../notes/2026-12-07-e68bc6c3-R566-three-complementary-angular-bands.md) includes the nonexceptional frequencies from \(2^{19}\) with thresholds \(6144,2048,320\) in the three successive bands and the complete upper exceptional tail. Its inverse norm is below 18. The complementary boundary contains \(0\le j<524288\) and at most 28,690 further magnitudes. The proof includes all interior angular modes and both actual cap graphs.

Centering the complex contours on both feet and pricing two ranges of discarded angular indices gives the [four-band matching estimate](../notes/2026-12-07-e68bc6c3-R566-four-complementary-angular-bands.md). On the nonexceptional orders from \(2^{18}\), with thresholds \(32768,7168,3072,384\) in the successive bands and the complete \(E_{384}\) tail above \(2^{60}\), the inverse is below **13**. The finite complement consists of \(0\le j<262144\) and at most 80,362 higher magnitudes.
