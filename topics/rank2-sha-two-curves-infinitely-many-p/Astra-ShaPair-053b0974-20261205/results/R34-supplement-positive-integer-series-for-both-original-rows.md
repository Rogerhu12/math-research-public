# A positive integer series for both original rows

Keep \(F_m,C_m,B_d\) of the [R34 integral-circulant construction](R34-positive-integral-circulants-for-the-original-quadratic-coefficient.md). Put \(T=\gamma-1\), \(H=F/T^2\) in the integral Iwasawa algebra and \(D=H\,\iota H\). The exact identity in this algebra is \(F\,\iota F=\Delta^2 D\), where \(\Delta=2-\gamma-\gamma^{-1}=T\,\iota T\). For a nontrivial principal character write \(\delta_\chi=2-\chi(\gamma)-\chi(\gamma)^{-1}>0\) in the chosen complex embedding. Define for each \(j\ge2\)
\[
 t_{d,p,j}=\frac{16B_d^2p^j}{p^{j-2}}
 \sum_{\operatorname{cond}\chi=p^j}
 \frac{J_j(\chi)J_j(\chi^{-1})}{\delta_\chi^2}.
                                                               \tag{5}
\]
These are nonnegative rational integers attached to the actual primitive spectra. For each fixed sufficiently large \(p\), all sufficiently high \(j\) give positive integers by the [R32 published ordinary comparison](R32-supplement-integral-anticyclotomic-regulator-and-published-mu-zero.md), formula (5), and nonnegativity of each central value. Their native identity in \(\mathbf Q_p\) is
\[
 B_d^2\bar\pi^4H(0)^2
   =-\sum_{j=2}^{\infty}\left(\frac{\pi}{\bar\pi}\right)^{j-2}t_{d,p,j}.
                                                               \tag{6}
\]
Truncation after \(j=m\) has error in \(p^{m-1}\mathbf Z_p\). The coefficients of this positive integer series require no choice of the supplementary lifts \(q_j\).

Indeed the sum in (5) before division by \(p^{j-2}\) is the primitive-character trace of \(B_d^2\bar\pi^{2j}\widehat C_j(\chi)/\delta_\chi^2\). Its rationality follows from (2)–(3), since the complete set of primitive characters is Galois stable and the real formula is symmetric under inversion. At every prime away from \(p\), \(\delta_\chi\) is a unit because \(\chi(\gamma)\) has \(p\)-power order. The fixed \(B_d\) gives integrality there. Write \(b_j\) for the coefficient of the identity of the image of \(D\) in \(G_j\), including \(b_1=H(0)^2\). At the chosen \(p\)-adic place, finite Fourier orthogonality gives the exact primitive trace
\[
 p^{j-2}t_{d,p,j}
   =B_d^2\bar\pi^{2j}\big(p^{j-1}b_j-p^{j-2}b_{j-1}\big).
\]
Thus \(t_{d,p,j}\) is integral at \(p\), as each \(b_j\) is in the integral coefficient ring. This proves the asserted ordinary integrality. Multiplying by \((\pi/\bar\pi)^{j-2}\) and telescoping gives the partial sum \(B_d^2\bar\pi^4(p^{m-1}b_m-b_1)\), proving (6). In particular \(H(0)^2\) lies in \(\mathbf Q_p\). In fact \(H(0)=[T^2]F\) does too: the original Galois identity \(\sigma F=\gamma^aF\), together with \([T^0]F=[T^1]F=0\), fixes this coefficient under the unramified Galois action. The coefficient is therefore in \(\mathbf Q_p\).

In both rows use the same choices of \(\pi\) and positive principal generator. For \(p\equiv5\bmod8\), \(-2\) is a quadratic nonresidue. The series formed with coefficients \(t_{137,p,j}+2t_{219,p,j}\) therefore has \(p\)-adic valuation exactly \(2\min_d v_p(B_d H_d(0))\), allowing \(+\infty\). It vanishes exactly when both usual primary groups are infinite, by the R32 implication in both directions. For any other split study prime replace \(2\) by a positive quadratic nonresidue modulo \(p\); here \(-1\) is a square. These combinations preserve the sign at every order.

The archimedean estimate on \(J_j\), together with \(\sum_{1\le a<p^{j-1}}|1-\zeta_{p^{j-1}}^a|^{-4}\ll p^{4j-4}\) (use \(\sin x\gg x\) on \([0,\pi/2]\)), gives \(t_{d,p,j}\ll_d p^{5j-2}\). Positivity and small coefficient heights alone do not prevent a zero at precisely this \(p\)-adic argument. For \(s=\pi^2+\bar\pi^2\), the series
\[
 p+(2p-s)\sum_{n\ge1} n z^n=\frac{p-sz+pz^2}{(1-z)^2}
\]
has strictly positive integer coefficients and vanishes at \(z=\pi/\bar\pi\). In fact \(2p-s=4(\operatorname{Im}\pi)^2\) is prime to \(p\). The remaining issue in (6) concerns the arithmetic of its specific central-value coefficients.
