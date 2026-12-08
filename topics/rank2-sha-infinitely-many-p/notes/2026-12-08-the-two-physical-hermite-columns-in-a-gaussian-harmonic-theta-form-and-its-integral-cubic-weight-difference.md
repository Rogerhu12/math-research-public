# The two physical Hermite columns in a Gaussian harmonic theta form and its integral cubic weight difference

Let \(E:y^2=x^3+1,\ K=\mathbf Q(\delta),\ \delta=\sqrt{-3},\ \omega=(-1+\delta)/2\). We use the two degree-360 sections \(s_A=-27s_{225}(2z)/64,\ s_B=h_{-200}(\delta z)\) and \(J_i(k)=s_i^{(k)}(0)\) in the Néron variable \(dz=dx/(2y)\). These are the entire actual old rows over all the dyadic, triadic and fifth-place coordinates. Write
\[
                 \Delta(n)=J_A(n)J_B(2n)-J_A(2n)J_B(n).
\]
We construct a Gaussian harmonic theta test for this fixed determinant. Our first construction works for the universal two-column weights \(n=2(p-\epsilon)\), where \(\epsilon=(-3/p)\). On the infinite progression \(p\equiv5\bmod12\) a second construction at \(n=p+1\) is holomorphic and admits three full global divisions by the study prime on its tame modular curve. Its CM value, in the algebraic differential, is a unit times \(\Delta(p+1)/p^3\). Thus a value nonzero modulo \(p^2\) at the marked point suffices for finiteness of a usual primary group on at least one of the two specified curves. All assertions below concern sufficiently large good primes outside the fixed exclusions of the original calibrations.

## The common Hermite chart

Take the complete two scalar-five unary forms \(f_A,f_B\) in the chart of the [real oscillator, (2)–(3)](2026-12-08-the-gaussian-weight-three-divided-form-for-the-original-supersingular-first-coefficient.md). Explicitly their finite waves are the indicated original Schwartz functions \(a_i(t)\) on rational \(t\), with the additive phase \(\exp(\pi i c t^2)\) included in \(b_i(t)\), and
\[
 f_i(\tau)=\sum_t b_i(t)e^{2\pi i c t^2\tau},\qquad c=15,\quad
 s_i(z)=l_i F_i(\lambda z),\quad
 F_i(X)=e^{-X^2/(8\pi)}\sum_t a_i(t)e^{-\pi(3\sqrt3\cdot5)t^2+\sqrt{3\sqrt3\cdot5}\,tX}.
\]
Both physical arguments are precisely \(c_*\delta z/2\), using the [two positive binary axes](2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md); their fixed normalizing constants, including \(-27/64\), are included in the \(l_i\). Put \(y_0=\Im\omega,\ u=2y_0\lambda^2\). For \(D_q=(2\pi i)^{-1}\partial_\tau,\ \partial_k=D_q-k/(4\pi\Im\tau)\), with its successive weights increased by two, the full invariant derivatives satisfy
\[
             J_i(2j)=l_i u^j\partial_{1/2}^{\,j} f_i(\omega).
                                                                    \tag{1}
\]
This follows by expanding the displayed Gaussian: its coefficient of \(D_q^a f_i\) after taking \(2j\) derivatives uses \((2j)!/((2a)!(j-a)!\,4^{j-a})=\binom ja(a+1/2)_{j-a}\). The two forms have zero value at \(\omega\), and their jets in (1) vanish for \(3\nmid j\) by the actual sixth-root symmetry. Here and below a rising factorial is used only in this Gaussian identity.

If \(k_0=2\pi i/\Omega\) in the real Néron period convention, then \(k_0^2/u\) is a fixed nonzero algebraic number, by the explicit period lattice of the common oscillator. Moreover \(k_0/(l_A l_B)\) is algebraic and nonzero. For clarity, choose the nonzero \(E_{25}\) reference in the same degree-360 chart, with \(s_0(0)=l_0 f_0(\omega)=1\). The fixed weight-one form \(f_0^2\) has algebraic Néron value \(k_0 f_0(\omega)^2\). The actual scalar-five reference and both targets on the common old theta basis give algebraic ratios \(l_i/l_0\). One can also obtain these ratios with any fixed positive nonzero jets: the modular algebraic evaluation of the normalized covariant derivative after tensoring with \(f_0\), (1), and the algebraic \(k_0^2/u\), determine \(l_i/l_0\). Such a jet exists since each displayed nonzero positive-degree section has zero value at the origin but is not identically zero. In particular the factors \(k_0/(l_A l_B)\) and \((k_0^2/u)^j\) are units at the study prime after fixed exclusions, uniformly in \(j\). This makes no assertion of algebraicity for either individual analytic period.

## Exact integral projection in windows longer than the residual torus

Let \(e=p-\epsilon,\ h=e/6\). At \(p\), integral norm-one units of \(K\) reduce onto the group of order \(e\), non-split or split as appropriate. For \(\xi=d+b\omega\in K^1(\mathbf Q)\) integral and invertible above \(p\), put
\[
 \gamma_\xi=\begin{pmatrix}d-b&-b\\ b&d\end{pmatrix}\in{\rm SL}_2(\mathbf Q).
\]
It fixes \(\omega\), with \(j(\gamma_\xi,\omega)=\xi\). Choose a metaplectic lift and multiply the slashed \(g=f_B\) by its own half-weight automorphy factor at this point, thereby obtaining \(g_\xi\). Changing the lift changes both signs and leaves \(g_\xi\) the same. The scalar is a choice of \(\sqrt{\xi}\), algebraic and a unit in an unramified extension at \(p\). For every \(j\),
\[
                \partial_{1/2}^{\,j}g_\xi(\omega)
                   =\xi^{-2j}\partial_{1/2}^{\,j}g(\omega).
\]
This uses a single lift rather than replacing the physical conjugate CM eigenvalue in the differential. The finite unary vector is the actual Weil translate of \(b_B\), with this scalar. Poisson summation and the usual translation and dilation formulas keep the same scalar \(c\) in the quadratic space. At \(p\), \(\gamma_\xi\in{\rm SL}_2(\mathbf Z_p)\) preserves the unramified test up to its Weil unit; the other finite Fourier transforms, rational Haar volumes, roots of unity and local square roots introduce no \(p\)-denominator. Each resulting form has integral Fourier expansions on a common fine level prime to \(p\), over an unramified extension there. The tame levels can vary with the rational matrices. No common level bounded independently of \(p\) is required or asserted.

The following interpolation will be used with \(b=3,6\). For each of the \(h\) elements of the residual group of sixth powers, choose \(b\) rational norm-one lifts \(\xi_a\) such that \(y_a=\xi_a^{-6}\) have that residue and are distinct modulo \(p^2\) within the cluster. Indeed the rational parametrization \((1+t\delta)/(1-t\delta)\) covers the integral residual norm-one torus (in the split case omit its zeros and poles). Multiplication by \((1+p j\delta)/(1-p j\delta)\) changes \(y_a\) to \(y_a(1-12pj\delta)\bmod p^2\), providing the required choices. The point at infinity poses no restriction. Assume \(p>\max(13,b)\).

Let \(L_a(Y)\) be the Lagrange polynomial at these \(bh\) nodes and set
\[
 w_a=\frac1h\sum_{\rho\in\mu_h}L_a(\rho),\qquad g_*=\sum_a w_a g_{\xi_a}.
\]
The full root average kills all powers of \(Y\) not divisible by \(h\) and hence belongs to \(K\) on polynomials over \(K\). In particular \(w_a\in K\). Each denominator of \(L_a\) has valuation \(b-1\). At the Teichmüller root in the cluster of \(a\), the numerator has at least \(b-1\) factors in the maximal ideal; at every other such root it has at least \(b\). These are unramified integral evaluations and \(h\) is a unit. This proves **every \(w_a\) is integral at the chosen study place**, despite the collisions among the rational nodes. Interpolation in characteristic zero gives
\[
       \sum_a w_a y_a^l=\mathbf1_{h\mid l}\qquad(0\le l<bh).       \tag{2}
\]
Thus the native jets of \(g_*\) up to the open top end are those of \(f_B\) when their full Hermite order \(2j\) is divisible by \(e\), and zero otherwise: nonzero input requires \(j=3l\). A top-order term at \(l=bh\) will only occur against \(f_A(\omega)=0\). In the formulas the row \(g_*\) retains all the finite coefficients of the displayed linear combination, not just a single residue class of its Fourier indices.

## The two real harmonic ladders

For two unary forms of weight \(1/2\) use the normalized holomorphic bracket
\[
 B_j(f,g)=\sum_{v=0}^j(-1)^v\binom{2j}{2v}D_q^v f\,D_q^{\,j-v}g.
\]
It also equals the same expression in covariant derivatives. This is the usual Rankin–Cohen bracket divided by \(\binom{2j}{j}/4^j\). The normalization follows by duplication of the two half-integral binomial coefficients, or directly by inserting (1)'s covariant expansion and cancelling each positive depth. Write \(N=2r\). For each \(0\le b\le r\) put
\(\mathcal B_{N,b}=\partial_{1+N-2b}^{\,b} B_{r-b}(f_A,g_*)\).
It is nearly holomorphic of weight \(1+N\), with holomorphic input the full binary Gaussian harmonic theta of degree \(N-2b\) and weight \(1+N-2b\). In covariant derivatives at the marked point it gives coefficients, at the first-row Hermite order \(k=2j\),
\[
     (-1)^j\binom Nk\,P_b(k),\qquad
 P_b(k)=\binom Nb^{-1}\sum_{t=0}^b(-1)^t
                          \binom kt\binom{N-k}{b-t}.                 \tag{3}
\]
Indeed the covariant derivative of a product obeys the Leibniz rule with its two actual weights. The coefficient is that of the even terms in \((x^2+y^2)^b(y+ix)^{N-2b}=(y+ix)^{N-b}(y-ix)^b\). Expanding the right side and selecting the \(b\) negatively signed positions among \(N\) proves (3), including the sign. In particular the polynomials \(P_0,\ldots,P_3\) have successive degrees \(0,\ldots,3\), leading coefficient \((-2)^b/(N(N-1)\cdots(N-b+1))\), and \(P_b(N-k)=(-1)^bP_b(k)\).

Take \(e=p-\epsilon,\ n=2e,\ N=6e,\ r=3e\), and \(b=6\) in (2). The interior terms left at \(\omega\) have \(k\in\{e,2e,3e,4e,5e\}\); the two endpoints vanish separately by the two zero masses. The polynomial
\[
                   P(k)=\frac{(k/e-1)(k/e-3)(k/e-5)}3
\]
is zero at \(e,3e,5e\) and is \(+1,-1\) at \(2e,4e\). Its expansion in (3)'s basis is \(P=a_1 P_1+a_3 P_3\), since it is antisymmetric about \(N/2\). The coefficients \(a_1,a_3\) are \(p\)-integral: all falling factors of \(N\) of lengths at most three are units for \(p>13\). Both remaining exponents \(j=e,2e\) are even. We obtain the exact equality
\[
       \big(a_1\mathcal B_{6e,1}+a_3\mathcal B_{6e,3}\big)(\omega)
              =\frac{\binom{6e}{2e}}{l_A l_B\,u^{3e}}\,\Delta(2e).
                                                                    \tag{4}
\]
Thus only the first and third genuine covariant raises of the two indicated Gaussian harmonic forms are required. On multiplying both sides by \(k_0^{1+6e}\), the period and differential contribution on the right is a unit. The binomial coefficient is a unit at inert \(p>13\) by Lucas (\(\binom62^2\)); at split \(p>13\) it has valuation exactly one, by subtracting the factorial valuations of \(2p-2,4p-4\) from that of \(6p-6\). In particular the [all-prime joint threshold](2026-12-08-the-same-fixed-hermite-determinants-at-both-reduction-types.md) translates to valuation at least five at inert \(p\), at least six at split \(p\), for this algebraically normalized value when both usual groups are infinite. The distinction comes from the complete binomial coefficient. This formula does not evaluate the two nearly holomorphic forms by a separate ordinary splitting at a supersingular point.

## Three divisions on the split Gaussian, supersingular Eisenstein progression

Suppose now \(p\equiv5\bmod12\), put \(e=p+1,\ n=e,\ N=3e,\ r=3e/2\), and use \(b=3\) in (2). The only possible nonzero interior terms in \(B_r(f_A,g_*)(\omega)\) have \(k=e,2e\). Their signs are respectively \(-1,+1\). Consequently
\[
               B_r(f_A,g_*)(\omega)=
                -\frac{\binom{3e}{e}}{l_A l_B\,u^{3e/2}}\Delta(e).
                                                                    \tag{5}
\]
Here \(\binom{3e}{e}\equiv9\bmod p\). The otherwise possible terms whose binomial coefficients only vanish to a single power of \(p\) have been removed exactly by (2). In this progression the same projection can also use squared lifts with factors \(\xi^{-4j}\): since \(e\equiv6\bmod12\), their sixth Hermite angular images again give the full group of order \(h\).

Let \(A=E_{p-1}\), with constant term one, and \(\alpha=c^{(p-1)/2}\). For \(j=0,1,2,3\) let \(H_j=B_{(6+j(p-1))/2}(f_A,g_*)\), so the same transformed Schwartz function occurs in every term. On the same prime-to-\(p\) fine level form the holomorphic weight \(3e+1\) form
\[
             \mathcal K=
           \frac{H_3-3\alpha A H_2+3\alpha^2 A^2 H_1-\alpha^3 A^3 H_0}{p^3}.
                                                                    \tag{6}
\]
It is integral on the full tame model. Indeed for a pair of rational frequencies \(v,t\), write \(z=t+iv,t-iv\) in the two Gaussian orientations, \(i\in\mathbf Z_p\) since \(p\equiv1\bmod4\). Before division the complete Fourier expression is
\[
  \frac{c^3\alpha^3}{2}
       \sum_{v,t} b_A(v)b_*(t)q^{c(v^2+t^2)}
                 \sum_{z=t\pm iv} z^6\big(z^{p-1}-A(q)\big)^3 .    \tag{7}
\]
At a unit orientation, \(z^{p-1}\equiv1\equiv A(q)\pmod p\). At a nonunit orientation \(z^6\) is in \(p^6\). Every frequency is integral at \(p\) and only finitely many contribute below any fixed Fourier bound. Both \(i\)-orientations are counted even where their residues coincide. Thus (7) is divisible by \(p^3\) coefficientwise. The expansion principle at a cusp on the smooth geometrically integral fine-level component containing our marking proves global integrality: the original numerator is holomorphic and each division by \(p\) introduces only a possible vertical divisor on this component, detected by its expansion. Equivalently one can repeat the same calculation on the other tame components with their slashed finite unary vectors. No value of \(A^{-1}\) is used at the supersingular points.

At \(\omega\) the characteristic-zero value \(A(\omega)\) vanishes, by the *level-one* weight \(p-1\not\equiv0\bmod6\) and the order-six stabilizer. Evaluating the whole form (6) therefore gives (5) divided by \(p^3\), in the algebraic Néron frame a study unit times \(\Delta(e)/p^3\). This is the primitive two-row lower normalization, not a first coefficient of either separate curve. For example (7) modulo the next two powers after division uses the entire \(q\)-series
\[
 \frac{c^3\alpha^3}{2}\sum_{v,t} b_A(v)b_*(t)q^{c(v^2+t^2)}
         \sum_{\substack{z=t\pm iv\\z\in\mathbf Z_p^\times}}
               z^6\left(\frac{z^{p-1}-1}{p}
                        -\frac{E_{p-1}(q)-1}{p}\right)^3
                      \pmod {p^2}.                                  \tag{8}
\]
All nonunit orientations omitted here have valuation at least three *after* division. The Eisenstein terms in the cube and the full finite transformed weights are part of the integral holomorphic extension of this Gaussian weight expression. The ordinary Gaussian logarithm at a unit, including its second digit if (8) is used modulo \(p^2\), can equivalently be used via \(z^{p-1}=\exp((p-1)\log_p z)\). The original CM curve has supersingular reduction at this prime. It is the whole holomorphic form (6) whose value there has just been identified. Nonvanishing as a Fourier expansion or at an ordinary Gaussian eigenline is insufficient to decide that marked value. An upper bound below two for its valuation at infinitely many such marked study primes, or the corresponding bound in (4), remains open.
