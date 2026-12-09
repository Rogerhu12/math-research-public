# The actual northern relative increment with every nonzero intermediate order

For the complete northern physical potential at the original R607 field, every nonzero angular order can participate in the exact relative propagation. The high compression of its weighted relative increment has a strictly negative real part and a bounded inverse. The two temporal carriers, both angular signs, the full actual time and density changes, and every material seam remain in the operator.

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

The result removes all **nonzero** low-return exclusions from this local fixed-optical-time relative increment. The zero angular component has a different physical normalization and is not covered by \({\cal W}\ge6{\cal D}>0\). The true changes between fixed-optical-time leaves and material slices, the rest of the optical path, both original physical endpoint maps, and the full finite matching operator still require their own complete estimates. In particular this local inverse does not stand for the full Gauss inverse or the strong nonlinear existence ball.
