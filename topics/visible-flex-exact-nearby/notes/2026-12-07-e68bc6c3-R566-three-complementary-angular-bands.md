# A three-band matching inverse at the nonlinear four-mode lock

Use the same R556 field, full two-cap R557 graphs, northern adjoint, signed R560 phase and complete R564 crossing as in [the complex collar calculation](2026-12-07-e68bc6c3-R566-million-mode-border.md). Let \(J=2^{60}\). Write \(E_T\) for \(j\,\mathrm{dist}(j\alpha+b/j,\mathbb Z+1/2)<T\). Retain \(H=E_{320}\cap[J,\infty)\), and the three nonexceptional sets \(G_1,G_2,G_3\) beginning at \(L_i=2^{21},2^{20},2^{19}\) with respective thresholds \(320,2048,6144\). The latter two sets end at the next larger power of two. With the constant Cayley normalization the complete matching row on their union has inverse norm **below 18**. Its wave includes every intermediate angular order. The complementary finite boundary contains \(0\le j<524288\) and 28,690 further possible magnitudes.

## The whole repeated wave in the nine rectangles

For a material insertion from \(j\), keep
\[
 k(j,m)=\min(\lfloor.376j\rfloor-m,\lfloor(j-m)/3.12\rfloor).
\]
The omitted block below this cutoff costs \(e(m)=30000(6\,10^{14})\exp(-.00155m)\) after time integration, by the true complex collar proof. For each of the three exterior powers \(21,20,19\), use successive margins \((45900,36400),(44500,34600),(42500,33000)\). Put \(s=1/[3k(j,m_1)]\), \(t=1/[3k(k(j,m_1),m_2)]\). The two-chain retained vector is \((1,Xs,X^2st)\). Its error vector is \((0,e(m_1),Xe(m_1)+Xs\,e(m_2))\), distinguishing which edge was first discarded. In a rectangular interaction put the longer retained chain on the higher exterior frequency. The ordered estimates through order five and the exact retarded remainder from order six onward are then exactly those in the previous proof. With the \(2/3\) raw-row normalization, the six upper bounds, in \(11,12,13,22,23,33\) order, are \(17,52,331,224,1546,11258\). The [Q160 source](2026-12-07-e68bc6c3-R566-complex-collar-prices.mjs) computes them with a 160-term positive lower series for each exponential denominator. The full two-component perturbation in rectangle \(i,j\) thus costs \(V_{ij}=8900+2.01\,R_{ij}\), with \(R\) the symmetric table just given. This uses the uncut first variation \(1.89^2(1847.842)\) and the exterior normalization \(2.312\sqrt3/3\). In any rectangle with one \(H\) end the full higher-order two-component error is below \(3\,10^{-11}\) by the unrestricted-other-end argument. The whole first insertion to \(j<J/4\) from \(H\) costs below \(10^{-99}\). For the remaining opposite frequencies its two-component norm is below 8900.

Normalize only by \(L=(I-i\pi bD^{-1})^{-1}\), a diagonal contraction. The two nonconstant directional terms, before or after this multiplication, cost at most 20 altogether, by the bounds for \(q-\bar q,p-\bar p\) separately. The constant diagonal differs from \(j(1+\exp(2\pi i(j\alpha+b/j)))\) by at most \(2(2.435)^3/(3L_3^2)\). In particular, no nonconstant preconditioner multiplies a large low-frequency error into an \(H,H\) entry. The two mean-zero polynomials through degree 75318 cost together \(<20.004\), with a remaining tail \(<.0032\) by the individual strip bound \(6\,10^{18}\) at .00075. Their nonzero frequencies from \(H\) reach diagonal modulus \(>8.18\,10^{-5}J\) by the finite R561 arithmetic (the change of threshold to 320 contributes \(O(320/J)\)). The direct exceptional compression of both multipliers costs \(<10^{-12}\): through degree 150000 every nonzero difference is absent. Indeed for \(0<k\le150000\), the nonzero quadratic norm gives \(\|k\alpha\|>1/(12k+1693)\), whereas two such exceptional inputs would require \(\|k\alpha\|\le2(320+.775)/J\). Reflected sums are at least \(2J\).

## The real two-cap products and the three-way complement

The [R557 two-derivative bounds](2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.md) give the southern and northern caps at the three cuts as
\[
 e_S=(.172044,.246109,.491229),\qquad e_N=(.378647,.878801,5.942016).
\]
At \(2^{46},2^{48},2^{50}\), the full southern and northern upper pairs are
\[
 (.000453974448,.001026984707),\quad(.000285985862,.000646959769),\quad
 (.000180159774,.000407559102).
\]
These are new evaluations of [largerCurrentCapCuts](2026-12-07-e68bc6c3-R557-larger-current-cap-cuts.mjs) on its original complete Q160 receipt, blob fa4a79d270a63b390143c3681a30f7aa5dab038a. The angular principal price is recomputed at each new frequency. All six safe-integer cutoffs use their exact powers of two (three frequencies on each side).

Here are detailed bounds for coupling these cap graphs to the full waves. Write \(e_{ik}=e_{\max(i,k)}\) for either cap. For \(i,j\in\{1,2,3\}\) put
\[
 C_{ij}=\sum_k{\sqrt{2/3}\,[e^N_{ik}V_{kj}+V_{ik}e^S_{kj}]+(2/3)e^N_{ik}e^S_{kj}\over L_k}
 +\sum_{kl}{e^N_{ik}V_{kl}e^S_{lj}\over\sqrt3 L_k L_l}.
\]
The single and double sums run over all three complementary bands. Intermediate \(H\) terms add \(<.00001\) by \(D_H^{-1}\le1/J\). These are the exact factor order and the two cap adjoint conventions in the [matching identity](2026-12-07-e68bc6c3-R556-real-directional-sparse-budget.md). Each \(G_i,G_j\) block beyond its diagonal is bounded by
\[
 R_{ij}+1298.605+20.001+\nu_{\max(i,j)}+2(e^S_{ij}+e^N_{ij})/\sqrt3+C_{ij}+.00001,
 \quad \nu=(41.921,70.786,125.036).
\]
The \(\nu\) values follow from the integrated two-power nonplane bound in the R566 calculation. Taking the greater of the two directions and rounding upward gives
\[
 B=\begin{pmatrix}
1382&1446&1785\\1446&1620&3002\\1785&3002&12716
\end{pmatrix}.
\]

For a block with one \(H\) end, the mixed term with the wave at that end costs \(<.00001\): split the intermediate frequency at \(J/4\), using the \(3\,10^{-11}\) far-wave price below the split and \(4/J\) above. The other mixed term costs at most \(\sqrt{2/3}\sum_k e^A_kV_{kj}/L_k\). The reference double cap term costs \((2/3)\sum_ke^A_ke^B_{kj}/L_k\), and the full double cap-wave term \(\sum_{kl}e^A_k V_{kl} e^B_{lj}/(\sqrt3L_kL_l)\), with \((A,B)=(N,S)\) or \((S,N)\). Add .194 for the nondirectional one-wave term, .0032 for the directional tail, and \(2(e^S_j+e^N_j)/\sqrt3\) for the linear cap terms. The resulting cross bounds, besides the 75318-mode head, are \(h=(.94,1.63,7.95)\). On \(H,H\) both single mixed terms have the far-wave saving. Use \(e^N_k,e^S_l\) in the double sums, the old .052 first interaction, the negligible higher interactions, and the \(2^{50}\) direct cap sum times \(1/\sqrt3+\pi(320+.775)/J\). This gives \(c_H<.05245\).

Let \(d_j=2j|\cos\pi(j\alpha+b/j)|\), \(d_i^0=2L_i\sin(\pi T_i/L_i)\), \(w=(65,300,6000)\). The three successive diagonal pivots of the real matrix \(\mathrm{diag}(d_i^0-w_i)-B\) exceed \(563,7238,6284\), by ordinary symmetric elimination. Thus, after rotating by the unitary phase of the diagonal, the real part of the full complementary operator dominates \(W=\mathrm{diag}(d_j-d_i^0+w_i)\). This controls the full complement inverse between \(W^{1/2}\) on both sides. In each cross direction the required weighted bound is
\[
 t_*={20.004\over\sqrt{8.18\,10^{-5}J-500000}}+
        \sqrt{\sum_i h_i^2/w_i}<.18162 .
\]
The exceptional Schur inverse costs at most \(1/(.1464809701-c_H-t_*^2)\) and both reconstruction factors cost at most \(1+t_*/\sqrt{65}\). Their total is below 18. The common list of possible retained boundary indices has \(8516,2833,17341\) entries in the lowest, next, and remaining upper bands. Applying the exact R566 integer sieve at these respective thresholds, the increasing comma-separated list has SHA256 \(\mathtt{f02df4fce50d6f4133b7d326a24ae4674401b4fc6ea8518ab4e22972b703495d}\). The finite complete Schur complement is still required.
