# A signed physical block of the finite cap-to-cap matching operator

At the explicit R607 lock the \(91316\)-coordinate finite matching problem has an invertible principal block on **1575 actual southern slow traces**. It includes both complete polar Dirichlet-to-conormal maps, the full negative Cauchy evolution with both temporal signs, and all returns through the previously eliminated infinite exterior. After explicit unitary row phases and a diagonal sign, its real part exceeds \(14984.36438 I\), and its inverse norm is less than \(.000066737\) in the R518 halfweighted optical coordinates.

The original equations, with their original data, are therefore equivalent to **89741 remaining finite equations** and the back substitution below. The remaining unknowns include the mean and the three physical controls. The enlarged eliminated operator on \(P\oplus Z\), compensated on \(P\) and raw on \(Z\), has weak inverse norm below **191.630562**. An inverse for that remaining matrix, a nonlinear zero and the geometric family remain open.

| Original physical finite dimension | Positive selected traces | Negative selected traces | Signed block inverse norm | Remaining dimension |
|---:|---:|---:|---:|---:|
|91316|786|789|\(<.000066737\)|89741|

## The physical block

Take the first row of [the complete cap reduction](../notes/2026-12-09-e68bc6c3-R617-whole-physical-cap-graphs-in-the-finite-matrix.md). Write \(D_j=\max(1,|j|)\), \(d=D^{1/2}\), and let \(A\) be the R518 raw row of \(d(-C_N,I)T(I,C_S)^t d\), with its fixed outside normalization. Here \(C_e\) is the actual graph at each polar end, and \(T\) advances the entire physical negative band. We use the same reflection-even angular sector as that reduction; one southern slow coordinate corresponds to each positive magnitude. Let \(P=O_0+O_1+O_2+E\) be its infinite exterior. The ordinary groups start at \(75000,2^{28},2^{34}\) and the exceptional group starts at \(2^{48}\). Their membership is the original arithmetic test on the complete lock interval. Write \(H_P\) for the R548 left compensation on \(P\), and \(M=H_P A_{PP}\). With \(\alpha=(-1114+3\sqrt3)/1693\) set
\[
 Z=\{72000\le j<75000:\ |d_j|\ge100000\},\qquad
 d_j=2j\cos(\pi j\alpha),\qquad U_{jj}=e^{-i\pi j\alpha}.
\]
All of \(Z\) is already in the original finite trace list. The principal block on those physical coordinates is exactly
\[
 S_{ZZ}=A_{ZZ}-A_{ZP}M^{-1}H_P A_{PZ}.                    \tag{1}
\]
For this identity the other finite inputs and controls are set to zero and only the corresponding northern rows are read. The eliminated variables are solved, not constrained to vanish. The two gauges, the phase and all mixed parameter columns are reinstated by block elimination at the end. \(U\) takes the free diagonal \(j(1+e^{2\pi ij\alpha})\) into \(d_j\). Its norm on each projection is one. The [directional preconditioner](../notes/2026-12-09-e68bc6c3-R617-signed-directional-preconditioning-of-the-complete-finite-lists.md) identified this convention; its template and inverse are not used in (1).

## The two physical arms

For either endpoint restricted to \(Z\) or \(O_0\), their lower angular cutoff may be weakened to 72000. The rectangle for the raw error after the two explicit directional terms is \(c_{00}<4909.996355\): apply the complete-cap rectangle (2) in the linked reduction with its first lower end at 72000, \(k=10500\), cap subintervals of width 1024, and the original remaining cutoffs. In this evaluation only the raw \(c_{00}\) is used. The exterior mask, inverse, phase interval and thresholds in (1) stay at their original 75000 values. Both outer endpoints still exceed the 65536 threshold of the leading cap estimate. Each inner cap shell is included, with both factors of 100 where a pair of components passes through the shell containing zero. The middle of the negative propagation is unprojected.

The upper left single-insertion estimate used here contains the absolute full first variation \((2/3)1.000003 X\) and the allowance \(2(s+\beta)+B\) for subtracted directional pieces, where \(s=17.1,\ \beta=2.23,\ B=27\). Adding a further 100 covers the raw single-leg symbols, their means and the separated head together since \(2(s+\beta)+B<66\). Thus \(b=c_{00}+100<5010\) bounds \(A_{ZZ}-D(I+R)_{ZZ}\), \(A_{O_0Z}\), and \(A_{ZO_0}\), with \(R_{jj}=e^{2\pi ij\alpha}\). In the last two rectangles the free angular diagonal vanishes.

For \(O_1,O_2,E\) set \(\epsilon=10^{-8}\). Apply the [complete two-way off-cone estimate](../notes/2026-12-08-e68bc6c3-R607-optical-boundary-off-cone.md) with \(K=75000,\ J=2^{28}\). It covers both cap-terminated launches and the transposed northern test. Even allowing 16 on each outside for the fixed scalar and coordinate conventions, the prefactor is below \(2^{256}\) and the positive decay exponent exceeds 1000. For \(J\ge2^{28}\) the logarithmic derivative of \(1+J\) is below .000060. Thus each far raw arm in either direction costs at most \(\epsilon\). No analytic similarity of a combined two-foot transfer is needed.

For the compensated launch, the [R619 left factor](../notes/2026-12-09-e68bc6c3-R619-four-derivatives-after-both-full-cap-eliminations.md) satisfies
\[
 \|H_P-I\|\le (s+\beta)/(75000-s).
\]
Indeed \(H_P^{-1}=\mathcal L^{-1}-iA_-\) with \(\|\mathcal L^{-1}-I\|\le\beta/75000\) and \(\|A_-\|\le s/75000\). The free \(\mathcal L\) is contractive, and its geometric correction gives \(\|H_P\|\le(1-s/75000)^{-1}\). Apply \(H_P-I=H_P(I-H_P^{-1})\). These prices apply to the **whole** exterior. The three far launch costs in the raw column and the \(O_0\) cost give total norm at most \(\sqrt{b^2+3\epsilon^2}<b+1\). Add
\[
 u=(b+1)(s+\beta)/(75000-s)<1.291796
\]
to every component of the compensated launch column, including its exceptional component. The returning row \(A_{ZP}\) is in the original southern input coordinates.

## Entrywise comparison of the infinite inverse

Use \(w_i\), the reciprocal lower square roots of the compensated ordinary principal moduli, and the residual prices \(C_{ij}\) from the **original** complete-cap 75000 run. In the ordinary block, first divide both sides by the exact square root of the principal modulus, at each index. After the free diagonal unitary has been removed the resulting error has block norms bounded by the symmetric nonnegative matrix
\[
 K_{ij}=w_iw_j\,[\max(C_{ij},C_{ji})+27],\qquad F=I-K
 \quad(0\le i,j<3).                                           \tag{2}
\]
The original quadratic-form proof could charge the one bounded directional operator only on the three diagonal norm squares. In (2) its norm **27 is charged on every ordered block**. This is necessary to estimate individual entries of the ordinary inverse. \(F\) has successive positive pivots \(>.31157,.81982,.79069\). Since \(K\) is real symmetric and entrywise nonnegative, its spectral radius is its largest eigenvalue, below 1. The geometric series for the actual normalized ordinary inverse is therefore dominated block by block by \(F^{-1}=\sum_{n\ge0}K^n\). The same bound applies with input and output interchanged. This argument uses operator norms even when the true angular block is nonsymmetric.

Write \(r\) for the three original bounds on the normalized \(O\leftarrow E\) column, and \(l\) for those on \(E\leftarrow O\); the values in that order satisfy
\[
 r<(.084012,.167752,.273522)^t,\qquad
 l<(.088885,.125962,.211268)^t .
\]
They include the true arithmetic restriction on the off-diagonal directional head reaching \(E\), against the variable ordinary diagonal. The exceptional Schur inverse, **after its full ordinary return**, already has norm below \(1/.0271997\) by the original complete-cap proof. That proof of the exceptional margin remains valid; (2) is used for the two new physical arms. All products below use the full-precision directed numbers, not the displayed decimal vectors.

Put
\[
 a_i=w_i(b,\epsilon,\epsilon)_i,\qquad
 a'_i=w_i(b+u,\epsilon+u,\epsilon+u)_i.
\]
The ordinary-only contribution in (1) is bounded by \(a^tF^{-1}a'\). In the exact block inverse with final unknown \(x_E\), the outgoing and incoming arms that meet its Schur inverse have bounds \(\epsilon+a^tF^{-1}r\) and \(\epsilon+u+l^tF^{-1}a'\), respectively. Thus
\[
\begin{split}
 \|US_{ZZ}-\operatorname{diag}(d_j)\|
 \le b+a^tF^{-1}a'
  +\frac{(\epsilon+a^tF^{-1}r)(\epsilon+u+l^tF^{-1}a')}
     {.0271997}
 <85015.635618.                                             \tag{3}
\end{split}
\]
The direct, ordinary and exceptional costs before summation are below \(5009.996355,\ 17971.976893,\ 62033.662371\); the two oriented exceptional arms are below \(42.167125,\ 40.014515\). This calculation preserves both orientations and every return, including repeated transitions between \(E\) and the ordinary groups.

## Enforced sign, explicit indices and reconstruction

Let \(J_Z=\operatorname{diag}(\operatorname{sgn}d_j)\). Equation (3) implies
\[
 \Re\langle J_Z U S_{ZZ}z,z\rangle>
 14984.36438\,\|z\|^2\quad(z\ne0).
\]
In particular the positive and negative index subsets give definite real parts of opposite signs for the dephased compression, and the entire \(S_{ZZ}\) is invertible with the stated norm. No symmetry of the physical shooting matrix or use of a determinant is required. A convergent inverse expansion in the real free diagonal has operator contraction below .850157. It can use the full \(S_{ZZ}\) action (1) at each step.

Let \(Y\) be all other finite coordinates. For data \((f_Z,f_Y)\) in the **already exterior-reduced** original equations, the remaining equation and reconstruction are
\[
 (S_{YY}-S_{YZ}S_{ZZ}^{-1}S_{ZY})y
 =f_Y-S_{YZ}S_{ZZ}^{-1}f_Z,\qquad
 z=S_{ZZ}^{-1}(f_Z-S_{ZY}y).
\]
The three parameter columns, both gauges and the phase in \(Y\) use their actual mixed entries. Next reconstruct the original exterior by \(M^{-1}(g_P-B(z,y))\) and solve the two true cap problems with the resulting traces. For completeness both mixed arms give an inverse estimate on the **enlarged** exterior. Put \(W_o=\operatorname{diag}(w_i)\), \(h=.0271997\), \(t=(\epsilon+u+l^tF^{-1}a')/h,\ t'=(\epsilon+a^tF^{-1}r)/h\). Solving the ordinary block again after its exceptional output yields
\[
 \|M^{-1}H_P A_{PZ}\|\le \sqrt{t^2+\|W_oF^{-1}(a'+rt)\|_2^2}<1471.741068.
\]
Apply the same calculation to the transpose with \(a,l,t'\) in place of \(a',r,t\): \(\|A_{ZP}M^{-1}\|<1550.719257\). The inverse of the enlarged block is \(\operatorname{diag}(M^{-1},0)\) plus the product of \((-M^{-1}H_P A_{PZ},I)^t\), \(S_{ZZ}^{-1}\), and \((-A_{ZP}M^{-1},I)\). Hence its norm is less than
\[
 39.321250+
 \frac{\sqrt{1+1471.741068^2}\sqrt{1+1550.719257^2}}{14984.36438}
 <191.630562.
\]
The original weak bound 39.321250 is used only on the original infinite block in that identity. 

The same arms also give a strong inverse in the graph weight from R619. Set \(W=(1+2^{-120}D)^4,\ \theta=2^{-440},\ g=(I+\theta^2W^2)^{1/2}\). On the forced launch the compensation cancels exactly: \(M^{-1}H_P A_{PZ}=M_{\rm raw}^{-1} A_{PZ}\). The finite-ended physical arm estimate (1)–(3) and the inverse transfer in [the complete-cap R619 proof](../notes/2026-12-09-e68bc6c3-R619-four-derivatives-after-both-full-cap-eliminations.md) give \(\|WA_{PZ}\|<2^{200}\) and
\[
 \theta\|W M_{\rm raw}^{-1}A_{PZ}\|
 <51.091534\,[2^{-240}+2^{-36}\,39.34\,(b+1)]<.000147 .
\]
The stronger norm of the launch column thus uses its weak \(1471.741068\) plus this additional component in squared sum. On \(Z\), \(\|g_Z\|<1.000001\). Multiplication on the input by \(g^{-1}\) only contracts the returning row. In the enlarged block inverse identity, the old compensated block costs \(51.105\) in the graph norm; the product term is at most
\[
 \frac{\sqrt{1.000001^2+1471.741068^2+.000147^2}\sqrt{1+1550.719257^2}}{14984.36438}.
\]
Consequently the enlarged \(g\)-inverse norm is **below 203.415**, its norm in the single polynomial weight \((1+2^{-230}D)^4\) is below 3255, and ordinary \(D^4\) conjugation costs below \(1.074\,10^{261}\) since \(D\ge72000\) on the enlarged space. These are fixed-field estimates; the neighborhood and its forcing enter separately.

The [directed reader and exact list](../notes/2026-12-09-e68bc6c3-R634-signed-physical-finite-block.mjs) verifies the old source blobs and returns 47 interval checks in addition to the signed counts. Its option \(\texttt{--emit}\) prints each magnitude and sign in increasing order. Machin's formula gives a directed \(\pi\), the exact surd phase is reduced in Q160 before taking each sine or cosine, and a Taylor remainder smaller than \(10^{-44}\) is included. Among all 3000 inspected indices the smallest distance of \(|d_j|\) from the selection threshold exceeds 45.30593.