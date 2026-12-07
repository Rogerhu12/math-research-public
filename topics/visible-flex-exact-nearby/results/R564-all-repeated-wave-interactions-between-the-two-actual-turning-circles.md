# All repeated wave interactions between the two actual turning circles

Take the [R556](R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) four-mode nonlinear zero with rotation \(\alpha\), its [R560](R560-an-all-frequency-signed-half-turn-gap-at-a-nonlinear-meridional-zero.md) phase bound and its [R561](R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md) true optical coordinates. Let \(n=3j\) and \(P_J=1_{\{|j|\ge J\}}\) on the full angular circle. In the Wronskian variation at the two unperturbed cosecant polar lines, the following bounds apply to the sum of every interaction of order at least two between the true south and north turning circles. Both columns in the table are operator norms, with a high projection at the two exterior ends only.

| \(J\) | Complete two-component midpoint input and test, Sonin normalization | R518 reference polar matching row, weighted by \(\sqrt{|j|}\) at both ends |
| ---: | ---: | ---: |
| \(2^{25}\) | .889596 | .593065 |
| \(2^{26}\) | .388244 | .258831 |
| \(2^{27}\) | .183793 | .122530 |
| \(2^{28}\) | .089520 | .059681 |
| \(2^{29}\) | .044189 | .029460 |
| \(2^{30}\) | .021955 | .014637 |

The comparison is the full cosecant operator \(V_0=(5/36)\omega^2\csc^2(\omega s)\), \(\omega=3/|\alpha|\). The complete perturbation is \(U\). A material slice has optical volume density \(\ell=2zr_+r_-/(r_++r_-)\), with \(z=\sqrt{-k}\). Write \(M_t\) for multiplication by \(\ell U\) on that slice with its optical spatial coordinate \(x\). Let \(B_t\) evaluate the two reference waves with midpoint data normalized by \((Y,Y_s/\lambda_n)\), \(\lambda_n^2=n^2+5\omega^2/36\). The [full material kernel and analytic potential estimates](../notes/2026-12-07-e68bc6c3-R556-complete-riemann-kernel.md) give
\[
 D=\sup_t\|B_t\|<1.89,\quad A=\int\|M_t\|\,dt<1847.842,\quad
 H=\int\|M_t\|z(t)^{-1/2}\,dt<9350 .
\]
For \(H\), the exterior factor \(q^{-1/4}<5\) multiplies the exterior mass. On each complete .0008 collar the pointwise prices are a sum of positive multiples of \(t_e^{-1/2}\) and \(t_e^{1/2}\). Multiplication by \(q^{-1/4}\le(2.1964 t_e)^{-1/4}\) increases their respective integrals by factors at most \(2/(2.1964\cdot.0008)^{1/4}<10\). Using the two root prices separately gives the stated 9350. The full causal kernel between any ordered material slices has normalized \(L^2(dx)\) operator norm at most \(130/\sqrt{z(t)z(s)}\) since its pointwise kernel in ordinary physical-length measure is bounded by \(62/\sqrt{z(t)z(s)}\) and \(62(2\pi/3)<130\).

Put \(V_t=B_t^*M_tB_t,\ X=D^2A\), and \(S_0=\mathcal J\lambda^{-1}\), where \(\mathcal J\) is the fixed skew Wronskian matrix. The reference Green operator between ordered material slices factors as \(B_tS_0 B_s^*\), by finite propagation. In this description \(V_t\) includes the complete material-slice volume. Also \(\|S_0\|<1\) on the entire space, including zero, and \(\|S_0P_k\|\le1/(3k)\).

## Frequency separation at a single insertion

For \(\eta=.00016\) put \(u=3(x+s)\) and \(g(u)=3(x-s)\). On the shifted contour \(v=|\Im g|/\eta\) belongs to \([.31,3.12]\). At the very same point the normalized large-frequency exponent has coefficient \(\min(1,v)\), while the small-frequency exponent has coefficient \(\max(1,v)\). Thus a matrix entry from angular magnitude \(j\) to scope \(k\le j\) decays at least as
\[
 \exp[-\eta\min(.31j-k,\ j-3.12k)] .
\]
This follows by considering \(v\le1\) and \(v\ge1\) separately. Apply the contour estimate to both terms in the maximum of exponentials. Summing their squares may be bounded by the sum of their Hilbert–Schmidt norms. The geometric prefactor for each term is \(2(1.145)^2/\sqrt{(1-e^{-2a\eta})(1-e^{-2b\eta})}\) with \((a,b)=(.31,1),(1,3.12)\); their sum is below 30000. This includes the reflected signs and two reference components. The integrated analytic norm on this strip is below \(10^{41}\).

For \(k=\lfloor31j/100\rfloor-2^{21}>0\), the exponents at the cutoff are at least \(\eta 2^{21}\). In particular
\[
 \int\|P_jV_t(I-P_k)\|\,dt<10^{-99}.
\]
The reverse block has the same bound by real self-adjointness. Use \(K_1=\lfloor31J/100\rfloor-2^{21}\), \(K_2=\lfloor31K_1/100\rfloor-2^{21}\), \(s_i=1/(3K_i)\). Both thresholds are positive throughout the table.

## All intermediate orders

Duhamel expansion in increasing material time yields for orders two through five the chains with respectively one through four copies of \(S_0\) between the \(V_t\)'s. Keep their middle edges at the following thresholds in order:
\[
 (K_1),\quad(K_1,K_1),\quad(K_1,K_2,K_1),\quad(K_1,K_2,K_2,K_1).
\]
The integrated good parts cost at most
\[
 X^2s_1/2,\quad X^3s_1^2/6,\quad X^4s_1^2s_2/24,\quad
 X^5s_1^2s_2^2/120 .
\]
The factorials follow by ordering the common pointwise norm majorant. The exact remainder from order six onward has two exterior \(S_0\)'s on either side, with the *complete perturbed* causal propagator between the third and fourth insertions. Keep thresholds \(K_1,K_2\) inward on each side. On each side two ordered copies of \(\|V_t\|\) followed by \(\|M_tB_t\|/\sqrt z\) integrate to at most \(X^2 D H/2\). The good remainder therefore costs at most \(130(X^2s_1s_2 D H/2)^2\). No expansion or frequency restriction is imposed inside this last propagator.

For each discarded path, telescope starting at either exterior high end until its first failed threshold. The adjacent \(V_t\) then has integrated price \(10^{-99}\), even if all subsequent frequencies and the other exterior chain are unrestricted. The other unweighted factors cost at most \(X<6700\), the full \(S_0\)'s at most one, and the two central insertions together cost \(130(DH)^2\) for the exact remainder. Dropping time ordering in these error terms bounds their combined cost by \(10^{-99}[16(1+X)^4+4\cdot130(DH)^2(1+X)^3]<10^{-74}\). Thus all discarded paths have been restored, including those that visit the constant angular mode. At \(J=2^{28}\) the good remainder from order six onward is below \(6.81\,10^{-8}\).

For the [R518](R518-the-complete-negative-band-return-at-angular-order-minus-one.md) matching row the prescribed reference data are \(L_n,R_m\) on the two \((1,1)\) lines. The exact [R523](R523-finite-reference-waves-and-the-first-interaction-on-the-locked-negative-band.md) midpoint gamma estimate puts each of \(\sqrt n L_n,\sqrt n R_n\) in the Sonin unit ball enlarged by \(e^{5/(144\mu^2)}<1.000001\) at these cutoffs, where \(\mu=n/\omega\). The two \(\sqrt{|j|}\) weights consequently supply \(1/3\), and the multiplier \(2e^{-imS}\) supplies 2. This gives the second column with factor \((2/3)(1.000001)^2\). These prices treat the actual central potential, both turns and the complete intervening propagation. The first interaction and the original plane-wave matching term, the actual cap-to-reference changes and the finite Schur complement are separate terms in the full matching equation.

[Exact rational evaluation of the ordered bounds](../notes/2026-12-07-e68bc6c3-R564-complete-ordered-prices.py)
