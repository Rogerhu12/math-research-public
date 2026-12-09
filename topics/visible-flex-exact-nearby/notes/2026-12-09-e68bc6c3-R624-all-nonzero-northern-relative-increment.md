# The actual northern relative increment with every angular order

For the complete northern physical potential at the original R607 field, every angular order can participate in the exact relative propagation. Sections 1–5 prove the estimate with all nonzero orders; Section 6 restores both physical zero-frequency columns with the same final constants. The high compression of its weighted relative increment has a strictly negative real part and a bounded inverse. The two temporal carriers, both angular signs, the full actual time and density changes, and every material seam remain in the operator.

Let \(P\) be any Fourier mask contained in the nonzero angular modes, and let \(\Pi_J\le P\) be any submask supported on \(|j|\ge J\). On the full \(P\) space define
\[
 D=P|{-i\partial_u}|P,\quad {\cal D}=\operatorname{diag}(D,D),\quad
 \Sigma=\operatorname{diag}(1,-1),\quad
 E={\cal W}^{1/2}{\cal D}^{1/6}.
\]
The actual Wronskian diagonal satisfies \({\cal W}\ge6{\cal D}\). Use the exact true-Jost and unit-amplitude propagators from [the full ordered physical northern comparison](2026-12-09-e68bc6c3-R624-all-ordered-northern-relative-cayley.md):
\[
 G_\sigma=i\Sigma{\cal W}^{-1/2}M_\sigma{\cal W}^{-1/2},
 \quad M_\sigma={\cal H}_\sigma^*M_U{\cal H}_\sigma,\quad
 V_\sigma'=G_\sigma V_\sigma,\quad V_\sigma(0)=I,
\]
\[
 K=V_1(s_0)^{-1}V_a(s_0),\qquad s_0=.0000038249.
\]
Here \(P\) stays in place at every insertion. In particular it may contain **all** positive and negative nonzero orders, with no lower buffer removed. The exact operator
\[
 T_J=\Pi_J E[-i\Sigma(K-I)]E\Pi_J                         \tag{1}
\]
extends from finite Fourier test vectors to a bounded operator on the range of \(\Pi_J\), with the following bounds.

| Observed orders | Complete higher-insertion fee | \(\operatorname{Re}T_J\preceq-mI\), with \(m>\) | \(\|T_J^{-1}\|<\) |
|---:|---:|---:|---:|
| \(|j|\ge2^{28}\) | 1.24 | .4558 | 2.195 |
| \(|j|\ge2^{30}\) | .62 | 1.0758 | .930 |
| \(|j|\ge2^{32}\) | .155 | 1.5408 | .650 |

All intermediate orders of \(P\), including \(1\le|j|<J\), are retained in (1). The theorem concerns the relative increment itself. It requires neither a global inverse for \(K+I\) nor a Cayley transformation of the low orders.

## 1. A fractional multiplier estimate down to order one

Fix \(0<\beta<1/2\). For a real periodic Lipschitz function \(f\), put \(A=\|f\|_\infty\) and \(L=\|f'\|_\infty\). Since \(D\ge I\), the unweighted multiplier norm is at most \(A\), and
\[
 \|DPM_fPD^{-1}\|\le A+L.
\]
Indeed the derivative of \(fPD^{-1}v\) is the sum of \(f'PD^{-1}v\) and \(fP\partial_uD^{-1}v\); the two Fourier factors have norms at most one. Interpolation of \(D^zPM_fPD^{-z}\), first on finite Fourier cores and then by bounded extension, gives
\[
 \|D^\beta PM_fPD^{-\beta}\|
 \le A^{1-\beta}(A+L)^\beta
 \le\sqrt{A(A+L)}.                                      \tag{2}
\]
Adjunction gives the other directed norm because \(f\) is real. The same proof works for an arbitrary nonzero Fourier mask; multiplication is never commuted past the mask.

Actual fixed-optical-time material slices have finitely many possible jumps. Let \(S\) be the zero-mean unit-jump sawtooth, with \(\|S\|_\infty\le1/2\), distributional derivative
\[
 S'=\delta_0-\frac1{2\pi},\qquad
 |\widehat S(k)|=\frac1{2\pi|k|}\quad(k\ne0).
\]
For \(m,n\ne0\) the fractional commutator matrix has absolute entries
\[
 \frac{\big|(|m|/|n|)^\beta-1\big|}{2\pi|m-n|}.
\]
Use the Schur weight \(w_n=|n|^{-1/2}\). Writing \(a=|m|\), \(b=|n|\), one has
\[
 \frac{|(a/b)^\beta-1|}{|m-n|}
 \le
 \begin{cases}
 a^{\beta-1}b^{-\beta},&a>b,\\
 1/b,&a<b.
 \end{cases}                                            \tag{3}
\]
For equal absolute orders the numerator is zero. For opposite angular signs the denominator is larger, so (3) remains valid.

For a row, the \(b<a\) sum is bounded by
\[
 a^{\beta-1/2}\sum_{b<a}b^{-\beta-1/2}
 \le\frac1{1/2-\beta},
\]
and the \(b>a\) sum by \(2\). For a column the two corresponding bounds are \(2\) and \(1/(1/2-\beta)\). The integral comparisons are valid from order one. The two choices of angular sign cancel the factor two in \(2\pi\). Thus
\[
 \|D^\beta PM_SPD^{-\beta}-PM_SP\|
 \le \frac{(1/2-\beta)^{-1}+2}{\pi}.                     \tag{4}
\]
No positive-only angular estimate is used.

For a piecewise Lipschitz \(f\), let \(V=\sum|\Delta f|\), and subtract its translated zero-mean sawtooths. The continuous remainder has bounds
\[
 A_c\le A+V/2,\qquad L_c\le L+V/(2\pi).
\]
The second term is the actual sawtooth compensation. Equations (2)–(4) prove both directed fractional estimates, with the additional cost
\[
 V\left(\frac12+\frac{(1/2-\beta)^{-1}+2}{\pi}\right).     \tag{5}
\]

We use \(\beta=499/1000\). The parenthesis in (5) is strictly less than \(320\). This large harmless constant multiplies only the complete measured seam variation; it does not multiply the smooth physical potential.

## 2. The same whole physical inputs

The coefficient envelopes \(A(s)\) and \(B(s)\) in equations (9)–(11) of [the full ordered comparison](2026-12-09-e68bc6c3-R624-all-ordered-northern-relative-cayley.md) bound respectively
\(\|U(s)\|_\infty\) and \(\|\partial_uU(s)_{\rm ac}\|_\infty\). They contain the entire signed root term, actual time and density correction, true incident-foot displacement, pure radial derivative, and complete label and sine contributions. The common incident foot is unchanged in all four temporal blocks.

Direct integration of those same explicit envelopes gives
\[
 A_*=\int_0^{s_0}A(s)\,ds<2.733,\qquad
 B_*=\int_0^{s_0}B(s)\,ds<5423.                          \tag{6}
\]
For all fixed-\(s\) seam intersections, the original coarea argument gives
\[
 V_*=\int_0^{s_0}\sum|\Delta U(s)|\,ds
 \le
 \frac{3\pi(2.502)(.00000193137)s_0}
 {(1.43913)^2(.99452)(.00015109)}
 <.00000056.                                            \tag{7}
\]
This is the same seam graph used in the earlier proof. It retains every intersection, with the true material third-derivative jump. No analytic continuation through that seam is assumed.

Apply Cauchy--Schwarz in time to (2), after the decomposition above. A single integrable scalar function \(b_\beta(s)\) can dominate both directed norms of the complete \(U(s)\), and
\[
 \int b_\beta
 \le
 \sqrt{(2.733+V_*/2)(2.733+V_*/2+5423+V_*)}
       +320V_* .                                       \tag{8}
\]
In (8), \(V_*/(2\pi)\le V_*\) was enlarged outward. This accounts for the compensation once.

The true finite-beta amplitude bound \(|a|<1.24\) on **all nonzero** orders is the one in [R630](../results/R630-a-two-temporal-buffer-for-the-complete-physical-negative-wave.md). The carrier and amplitude maps commute with angular powers. Their two-temporal norms are at most \(\sqrt2(1.24)\) and \(\sqrt2\). On the concatenated true path and reversed plane path there are consequently majorants \(b(t)\) and \(g_0(t)\) such that
\[
 \|{\cal D}^{\pm\beta}M(t){\cal D}^{\mp\beta}\|\le b(t),
 \qquad \|G(t)\|\le g_0(t),
\]
\[
 {\cal B}=\int b(t)\,dt
 \le2(1+1.24^2)\int b_\beta<620,                         \tag{9}
\]
\[
 m_0=\int g_0(t)\,dt
 \le\frac{2(1+1.24^2)A_*}{6}<2.312.                     \tag{10}
\]
The ordinary norm in (10) uses the actual unweighted potential. It does not pay the much larger fractional derivative norm at every intermediate insertion.

## 3. Only the two outer factors pay a fractional cost

Set
\[
 \gamma=1/6,\qquad \delta=\beta-\gamma=997/3000.
\]
The observed projection provides
\(\|\Pi_J{\cal D}^{\gamma-\beta}\|\le J^{-\delta}\), whereas
\(\|{\cal D}^\beta{\cal W}^{-1/2}\|\le1/\sqrt6\) on the entire nonzero space. Therefore
\[
 \|\Pi_J E G(t)\|
 \le J^{-\delta}b(t)/\sqrt6,\qquad
 \|G(t)E\Pi_J\|
 \le J^{-\delta}b(t)/\sqrt6.                            \tag{11}
\]
For example the nontrivial factor in the first bound is
\[
 \Pi_J{\cal D}^{\gamma}M{\cal W}^{-1/2}
 =
 \Pi_J{\cal D}^{\gamma-\beta}
 ({\cal D}^{\beta}M{\cal D}^{-\beta})
 {\cal D}^{\beta}{\cal W}^{-1/2}.
\]
The other bound follows from the opposite directed multiplier norm. The factors \(\Sigma\) commute with the weights and have norm one.

Write the exact ordered exponential for \(K\) on the concatenation of the true-Jost path and the genuinely time-reversed negative plane path. In a term containing \(n\ge2\) insertions, apply (11) only to the two outer generators. Each of the \(n-2\) intervening generators pays its ordinary bound \(g_0\). Summing every intervening ordered simplex at fixed outer times costs at most \(e^{m_0}\). The remaining two-time triangle has integral at most \({\cal B}^2/2\). Thus
\[
 \left\|\Pi_JE[-i\Sigma(K-I-Z_1)]E\Pi_J\right\|
 \le
 \eta_J
 =\frac{{\cal B}^2e^{m_0}}{12J^{2\delta}}
 <\frac{620^2e^{2.312}}{12J^{997/1500}},                 \tag{12}
\]
where \(Z_1\) is the exact first Dyson term.

Every intermediate mode of \(P\) participates in (12). In particular the factor \(1/\sqrt6\) in (11) uses only the smallest nonzero mode, not the observed cutoff \(J\). Time reversal changes the order and sign of the second path; neither is suppressed in its exact propagator. Its norm estimates remain (9)–(10).

First prove these statements for finite Fourier cores and for \(s\ge\varepsilon>0\). The integrable majorants (6)–(10) give the unweighted infinite propagators and convergence of all the ordered products as the restrictions are removed. Equations (11)–(12) give a bounded extension of the weighted high remainder. This is the same operator on finite test vectors, so the extension introduces no replacement propagation.

## 4. The actual first term and invertibility

The exact first term is
\[
 Z_1=i\Sigma{\cal W}^{-1/2}{\cal R}_{\rm phys}{\cal W}^{-1/2},
 \qquad
 {\cal R}_{\rm phys}=\int_0^{s_0}(M_a-M_1)\,ds .
\]
Its high compression is independent of which other nonzero modes \(P\) retains. Thus
\[
 \Pi_JE[-i\Sigma Z_1]E\Pi_J
 =
 \Pi_J{\cal D}^{1/6}{\cal R}_{\rm phys}{\cal D}^{1/6}\Pi_J. \tag{13}
\]
The [complete physical northern first-insertion theorem](2026-12-09-e68bc6c3-R624-complete-physical-northern-first-insertion.md) proves that (13) is at most \(-1.6959I\) for every \(J\ge2^{26}\). The separately proved complete first-insertion norm is less than \(100\). Both facts pass to any higher compression. All four temporal blocks and both angular signs are included.

For \(J=2^k\) use
\[
 J^{997/1500}\ge2^{\lfloor997k/1500\rfloor}.
\]
For \(k=28,30,32\), the integer exponents are \(18,19,21\). A positive Taylor enclosure gives \(e^{2.312}<10.1\), and (12) gives exactly the three fees in the table. Subtracting them from \(1.6959\) gives the stated strict margins. The norm of (1) is at most \(100+\eta_J\).

Finally, if a bounded operator \(T\) satisfies
\(\operatorname{Re}\langle Tx,x\rangle\le-m\|x\|^2\),
then \(T\) and \(T^*\) are both bounded below by \(m\). The range of \(T\) is closed and its orthogonal complement is the kernel of \(T^*\), which is zero. Hence \(T\) is onto, one-to-one, and \(\|T^{-1}\|\le1/m\). This proves the actual inverse claimed for (1), including for an infinite observed mask. It does not rely on a determinant of a finite truncation.

## 5. Verification and the physical interface still to be supplied

The accompanying [standalone rational verifier](2026-12-09-e68bc6c3-R624-all-nonzero-northern-relative-increment.mjs) at commit a08f573f34e5666541325b4ca1b8348c1562068c checks 19 strict gates: the complete physical integrals and seam mass, the sawtooth bound, both whole-path masses, the exponential, and the three coercivity and inverse estimates. Every decimal is exact; square and cube roots are enclosed by integer powers at denominator \(10^{45}\). The exponential is a positive Taylor sum with a geometric bound for its full tail. The computation contains no floating-point spectral or special-function test.

An independent review checked the two-angular-sign sawtooth estimate, both weighted endpoint bounds, the reversed inverse path, the ordered middle integrals, and the range argument. The previous physical coefficient and amplitude certificates are retained unchanged.

Before this continuation, root personally read the actual partial-checkout/pull receipt at 2026-12-09 13:13:39.289448 UTC, HEAD 149cadbfc8f92a38664183202b8f08c1cca15ca9, run48227060959/job148324013549. The root and topic instruction blobs were unchanged at b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.

The result so far removes all **nonzero** low-return exclusions from this local fixed-optical-time relative increment. The next section supplies the two actual mean columns without using an artificial positive lower bound for their angular order.


## 6. Both physical means: a symplectic change only at zero

The same table in the theorem holds for the **complete angular space**, including both original zero-frequency temporal columns at every intermediate insertion. The exact outside operator remains (1), with the original Wronskians and original propagators. No norm of an artificial mean extension is substituted at either observed end.

### 6.1 The actual zero-frequency columns near the northern root

Use the genuine mean columns in [R629, equations (7) and (10)](../results/R629-the-complete-analytic-regular-parent-and-its-returning-history-buffer.md) and the Wronskian normalization in [R630, equation (2) and its pressure-impulse formula](../results/R630-a-two-temporal-buffer-for-the-complete-physical-negative-wave.md). In the inward northern clock \(r\), \(0<r\le s_0\), the conjugate pair has amplitudes
\[
 a_{0,\rho}(r)=
 {\mathbb E}\left(\frac{1-w_\rho}{1-Vw_\rho}\right)^\nu,
 \quad w_\rho=e^{-2i\rho\Omega r},\quad
 V\sim{\rm Beta}(\nu,1-\nu),\quad \nu=1/6,\quad\Omega<4.59 .
                                                               \tag{14}
\]
The carrier \(e^{ij u_\sigma}\) equals one at \(j=0\). There is no additional \(e^{\pm i\Omega r}\) factor. Formula (14) uses the original continued branch, which on this real inward interval equals the difference of the two principal logarithms. Its two values are complex conjugates. The actual positive mean Wronskian satisfies \(W_0>.63\).

The comparison \(V_1\) is the specified unit-amplitude height-form evolution on this original two-coordinate space. At zero its two height entries are both one; the original \(\Sigma\) and \(W_0\) still define its Hamiltonian generator. No Wronskian is reconstructed from derivatives of those identical comparison heights. The true evolution \(V_a\) keeps both independent physical beta columns in (14).

The beta expectation in (14) obeys
\[
 {\mathbb E}(1-V)^{-\nu}
 =\frac{{\rm B}(\nu,1-2\nu)}{{\rm B}(\nu,1-\nu)}
 \le1+\frac{\nu}{1-2\nu}=1.25.                            \tag{15}
\]
For a direct proof subtract the two beta integrals. The numerator difference is
\[
 \int_0^1v^{\nu-1}(1-v)^{-2\nu}
                 [1-(1-v)^\nu]\,dv
 \le\int_0^1(1-v)^{-2\nu}\,dv=\frac1{1-2\nu};
\]
here \(1-(1-v)^\nu\le v\), and the denominator is at least \(1/\nu\). Since
\(|1-w_\rho|\le2\Omega r\) and \(|1-Vw_\rho|\ge1-V\), this proves
\[
 |a_{0,\rho}(r)|
 \le1.25(2\Omega r)^{1/6}<.23.                            \tag{16}
\]

There is also a strict sector bound for the same actual amplitude. For unit \(w\) and \(0\le v<1\),
\[
 \operatorname{Re}\frac{1-w}{1-vw}
 =\frac{(1+v)(1-\operatorname{Re}w)}{|1-vw|^2}\ge0 .
\]
On this real interval the quotient lies in the right half-plane, and the indicated logarithm difference has argument between \(-\pi/2\) and \(\pi/2\). Its \(\nu\)-power lies in the convex sector of half-angle \(\pi/12\). A positive beta average remains in that sector. Consequently
\[
 |\operatorname{Im}a_{0,\rho}|
 \le\sin(\pi/12)|a_{0,\rho}|<.259|a_{0,\rho}|.             \tag{17}
\]
The elementary identity \(\sin^2(\pi/12)=(2-\sqrt3)/4\) gives the exact rational check used below. Equations (16)–(17) hold over the whole stated collar, including the limit at zero.

### 6.2 A constant change preserving the exact temporal form

On the zero pair write \(q=(z_++z_-)/\sqrt2\), \(p=(z_+-z_-)/\sqrt2\). In these coordinates \(\Sigma\) exchanges \(q\) and \(p\). Define \(T_0\) by
\[
 (q,p)\longmapsto(tq,t^{-1}p),\qquad t=.32,
\]
and put \(T=I\) on every nonzero angular order. Then
\[
 T^*\Sigma T=\Sigma,\qquad T^{-1}\Sigma=\Sigma T^*.       \tag{18}
\]
This is a fixed invertible change of the same two mean coordinates. It discards neither their height nor their pressure.

Set
\[
 \widetilde D=\max(1,|{-i\partial_u}|),\qquad
 \widetilde{\cal W}_0=6I_2,\quad
 \widetilde{\cal W}_j={\cal W}_j\ (j\ne0).
\]
Thus \(\widetilde{\cal W}\ge6\widetilde{\cal D}\), where \(\widetilde{\cal D}\) has two temporal copies of \(\widetilde D\). The original generator has the exact similarity
\[
 \widetilde G_\sigma=T^{-1}G_\sigma T
 =i\Sigma\widetilde{\cal W}^{-1/2}
       \widetilde{\cal H}_\sigma^*M_U\widetilde{\cal H}_\sigma
       \widetilde{\cal W}^{-1/2},
 \quad
 \widetilde{\cal H}_\sigma
 ={\cal H}_\sigma{\cal W}^{-1/2}T
                         \widetilde{\cal W}^{1/2}.        \tag{19}
\]
All matrices in (19) are the displayed actual ones. The new value \(6\) at zero is only a factorization of the same operator.

If the original zero pair is \((a,\overline a)\), its two transformed height coefficients are
\[
 \sqrt{6/W_0}\left(t\operatorname{Re}a
                   \ \pm i\,t^{-1}\operatorname{Im}a\right).
                                                               \tag{20}
\]
For the plane map \(a=1\), their squared moduli are less than
\[
 \frac6{.63}(.32)^2<1.
\]
For the true map, (16)–(17) give squared moduli less than
\[
 \frac6{.63}(.23)^2
       \left[(.32)^2+\left(\frac{.259}{.32}\right)^2\right]
 <(.62)^2.
                                                               \tag{21}
\]
The full transformed plane height still has norm at most \(\sqrt2\); the full transformed true height still has norm at most \(\sqrt2(1.24)\). The zero coefficients in fact satisfy stronger bounds than required. All these Fourier diagonals commute with powers of \(\widetilde D\).

### 6.3 The multiplier estimate with zero input and output

For a smooth real \(f\), the full angular norm now satisfies
\[
 \|\widetilde D M_f\widetilde D^{-1}\|\le2A+L.
\]
Indeed \(\|\widetilde Dh\|_2\le\|\partial_u h\|_2+|\widehat h(0)|\). The derivative part costs \(A+L\), and its actual mean costs at most \(A\). Interpolation therefore replaces (2) by \(\sqrt{A(2A+L)}\).

The sawtooth calculation also keeps both zero input and zero output. Use \(w_0=1\), \(w_n=|n|^{-1/2}\) otherwise. Each nonzero Schur row or column has one additional zero entry, with weighted size at most \(1/(2\pi)\). The new zero row has sum at most \(3/\pi\); the new zero column has sum at most
\[
 \frac{1+(1/2-\beta)^{-1}}{\pi}.
\]
The first follows by bounding \(\sum_{n\ge1}n^{-3/2}\le3\); the second follows from
\(\sum_{n\ge1}n^{\beta-3/2}\le1+(1/2-\beta)^{-1}\).
The complete commutator is thus bounded by
\[
 \frac{(1/2-\beta)^{-1}+5/2}{\pi}.
\]
After adding the ordinary sawtooth norm \(1/2\), the full directed multiplier norm is still less than \(320\) at \(\beta=.499\). The adjoint gives the other direction, including its zero column.

The unchanged complete physical integrals (6)–(7) consequently give
\[
 \int \widetilde b_\beta
 \le
 \sqrt{(2.733+V_*/2)
       [\,2(2.733+V_*/2)+5423+V_*\,]}
       +320V_* .
\]
With the height bounds (20)–(21),
\[
 2(1+1.24^2)\int\widetilde b_\beta<620,\qquad
 \int\|\widetilde G(t)\|\,dt<2.312.                       \tag{22}
\]
The square-root interpolation changed; the actual verified constants did not. In particular no exponential of a fictitious large zero-mode norm is charged.

### 6.4 The outside operator is exactly the original full one

Let \(\widetilde K=T^{-1}KT\), and
\(\widetilde E=\widetilde{\cal W}^{1/2}\widetilde{\cal D}^{1/6}\).
On the observed high space \(T\), \(\widetilde{\cal W}/{\cal W}\), and \(\widetilde{\cal D}/{\cal D}\) are all the identity. Thus
\[
 \Pi_J\widetilde E[-i\Sigma(\widetilde K-I)]
                  \widetilde E\Pi_J
 =
 \Pi_J E[-i\Sigma(K-I)]E\Pi_J .                           \tag{23}
\]
Equation (23) is an exact equality before any estimates. It does not pay \(\|T\|\) at an outside endpoint. Its first ordered term is still exactly (13), since there is no intermediate frequency in that term.

Apply the full ordered endpoint argument (11)–(12) to (19), using \(\widetilde{\cal D}\ge I\) and (22). Every angular order, including both true mean columns, is now present between every pair of insertions. The same three fees and the same first-insertion margin prove the table for the actual full operator on the right side of (23). The bounded-range argument proves the same actual three inverse bounds.

The [mean-inclusive rational verifier](2026-12-09-e68bc6c3-R624-all-angular-northern-relative-increment.mjs) at commit f94fa15396c5d03e85ce163ab162f6161eda453d checks 23 strict rational gates. Besides the complete physical and ordered-history gates, it verifies the actual zero amplitude, its sector, both transformed height bounds, and the full sawtooth estimate. The proof used the exact original beta law and original \(W_0>.63\); the mean columns were not replaced by artificial constant solutions.

The remaining interface is to the actual material-leaf maps, the rest of the optical path, both original boundary graphs and the full finite matching operator. The all-angular relative increment established here is local to the stated genuine northern optical collar. A high inverse for this relative increment still does not assert that the complete Gauss boundary system or its strong nonlinear equation has been solved.


## 7. Independent execution of all complete certificates

After the all-angular extension, run 48314155030/job148338933150 executed the original buffered verifier, the nonzero verifier, the full mean-inclusive verifier and the wide physical rectangle verifier in one fresh partial checkout. All four passed. The runner performed an actual pull at 2026-12-09 13:36:36.675610 UTC, HEAD bd5fd60bbe92c1261ab4e16f7d3f3487f9dc77ba. Root personally read that receipt and both unchanged instruction blobs.

| Complete source | Git blob | SHA-256 | Result |
|---|---|---|---|
| Buffered relative Cayley | 71f323b61519ba8423c0ce3119217d6810e1ea09 | df76a956574e867dd58ff21f754a341fed7c3d63c23fe7e36ba8e845369850f7 | 23 exact gates |
| All nonzero relative increment | c38d34916b984b705cd1ed9733e4539285f28012 | 7cc8b2e154e07fb6180ca03f15dcfe03af69c5a4e53faf905dcf899e4600d1e3 | 19 exact gates |
| All angular relative increment | 75cbe8c227e2fb0b9c842ab7e3e6e0407d473106 | 225d25581b985c8256eb50dd5d59a89e351e50342b986a1bee15f68137b9c38a | 23 exact gates |
| Wide physical Jost rectangles | c69afff9b03e95e8cb9ffb40584d99045f3ecf23 | 1535b871744f80ee0d732a2c58741d7208875afa285395ccd2153093c7d4622d | All scalar gates and four original Q160 exterior masks |

The four source files, full outputs and receipt are artifact 16290368794, ZIP SHA-256 cfc2f3d868f76dfb546b4227aa57af4435c144743accf0dc5e422bf4e027cc9e, retained through 2026-12-16. The workflow is pinned at 22ec5939184b8ef6445bcb175f3d78cb476aa98d. The actual three all-angular inverse bounds were again 2.195, .930 and .650. The [separate wide-contour result](2026-12-09-e68bc6c3-R617-wide-physical-jost-rectangles.md) reproduced its full 83642, 84958, 84548 and 84257 complementary-magnitude counts without changing their physical ports. This execution verifies the displayed complete scalar and sieve calculations; it does not expand the respective operator scopes.

The mean-inclusive proof and its 23-gate source were also independently read and executed before this runner result was consumed. That review specifically checked the actual zero-frequency beta branch, the unit-height comparison convention, the exact \(\Sigma\)-preserving similarity, all zero Schur rows and columns, and equality (23) for the original outside operator.
