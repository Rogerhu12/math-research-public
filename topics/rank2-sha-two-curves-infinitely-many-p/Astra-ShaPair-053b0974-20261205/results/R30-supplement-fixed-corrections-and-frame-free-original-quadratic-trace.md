# R30 supplement. Fixed corrections and the frame-free original quadratic trace

**Proved intermediate result.** Use the original marked data and the same differential of [R30](R30-complete-first-ordinary-etale-quadratic-digit-on-one-layer.md), commit 1e6339bd4c5af20a77ffd8eb9ba070005361322c. The two descended correction functions have explicit fixed rational representatives, and the complete pure quadratic digit has a generator-free trace on the first étale division scheme. By [R31](R31-exact-pure-katz-quadratic-coefficient-and-original-cls-moment.md), commit bd0a05c57a65c4b24d06675ea10727740e78e3d5, this is also the first possible CLS digit up to its original displayed unit. It is one original test, and its nonvanishing for infinitely many study primes has not been proved.

## Explicit fixed old-pole representatives

Write \(S\) for the nonempty simple pole support of the even original \(f=f_d\). It does not meet \(E[2]\). For one point \(T\) in each pair \(\{T,-T\}\subset S\), set
\[
 r_T=\operatorname{res}_T(f\omega),\qquad
 c_T=\operatorname{const}_T(b_N)/N^2,
\]
where \(N=4d\) kills the old pole set and the Laurent constant uses a translated odd parameter with tangent \(\omega\), as in R30. The fixed division logarithmic derivative \(b_N\) is odd, so \(c_{-T}=-c_T\); evenness of \(f\) gives \(r_{-T}=-r_T\). The residue relation in R30 (4) for \(j=1\) gives
\[
                       \sum_{\{T,-T\}} r_Tc_T=0.
\]
That relation is in characteristic zero, proved there by reduction at infinitely many good split primes and Riemann–Roch. There is no dependence on the chosen study prime in these constants.

The unique odd first correction and the even second correction normalized to vanish at \(O\) are
\[
 G_1(Z)=\sum_{\{T,-T\}}
       \frac{2r_Tc_T\,y(Z)}{x(Z)-x(T)},\qquad
 G_2(Z)=\sum_{\{T,-T\}}
       \frac{2r_Tc_T^2\,y(T)}{x(Z)-x(T)}.                         \tag{10}
\]
These expressions do not depend on which member represents each pair. For a simple pole at \(T\), use \(dx=2y\,\omega\). The first summand has residues \(r_Tc_T\) at both \(T\) and \(-T\), exactly \(r_{1,\pm T}\); the second has residues \(r_Tc_T^2\) and \(-r_Tc_T^2\), exactly \(r_{2,\pm T}\). There are no further finite poles. At \(O\), \(y/(x-x(T))\) has one simple pole with leading coefficient \(-1\) in the parameter \(t=-x/y\). The displayed residue relation cancels all these principal parts in \(G_1\). The second function is regular and zero at \(O\). They have the required odd and even parities, respectively. Subtracting them from R30's normalized functions gives a regular function on the complete elliptic curve; oddness or the value at \(O\) kills that constant. Thus (10) gives exactly those representatives, including all old terms.

The formula for \(G_1\) also explains its regularity at \(O\) without choosing a Riemann–Roch basis. Fixed torsion coordinates and the coefficients of \(b_N\) suffice to compute both functions.


## The frame-free trace

The first étale layer also gives a single trace using the generator-free coordinate of [R11, (5), (8)](R11-period-free-etale-formula-for-original-cls-digits.md). Write \(U(W)=\zeta_\Lambda(W)-\overline W/\mathcal A\), \(Y(W)=\pi U(W)\), \(m=p-1\), and on \(H=E[\bar\pi]\setminus\{O\}\) put
\[
 w(W)=\frac{Y(W)^m/\bar\pi-1}{\pi m}\pmod\pi .
\]
The \(Y(W)\) are units, additive modulo \(\pi\), and satisfy \(Y(W)^{p-1}\equiv\bar\pi\). Thus \(w\) is defined in the integral first-layer étale algebra. R11 (5) computes it from the actual division polynomial modulo \(\pi^2\).

For one of the endomorphisms \(\alpha=[a],[\bar\pi]\), the Miller logarithmic derivative is
\[
 b_\alpha(Z)=\alpha U([\alpha]Z)-(N\alpha)U(Z).
\]
Indeed the antiholomorphic summands cancel. The remaining elliptic functions have identical principal parts at the kernel and are odd. For \(\alpha=\bar\pi\) the characteristic-zero kernel specializes étale, so its divisor and logarithmic derivative specialize to those defining \(b_q\). Lift \(T=pP=[\pi]P_1\) by the same identity on the marked characteristic-zero points. Since \([\bar\pi]T=O\), the difference \(b_{\bar\pi}(Z+T)-b_{\bar\pi}(Z)\) equals \(-p(U(Z+T)-U(Z))\). The zeta addition law gives \(U(T)\) plus the ordinary algebraic addition slope in parentheses. The slope is integral at a generic good \(Z\). Reduction therefore gives \(c=\beta Y(T)\). On \(E[\bar\pi]\) the endomorphism \([\pi]\) equals the integer \([\pi+\bar\pi]\), so \(c=\beta^2\kappa\) with \(\kappa=Y(P_1)\bmod\pi\).

For \(x=1,\dots,p-1\), write \(W=[x]P_1\). The integral identity for \(b_x\) and \(\omega(x)^{-1}\equiv x^{-1}(1-pq_p(x))\pmod {p^2}\) show
\[
 u_x=\frac{b_x(P_1)}{x^2}-\frac c\beta q_p(x)
     =\frac{Y(W)/\omega(x)-Y(P_1)}{\pi}\pmod\pi .
\]
In R11's notation \(Y=\tau X\) where \(\tau(W)^m=\bar\pi\), \(\tau([x]P_1)=\omega(x)\tau(P_1)\) and \(X(W)\equiv1+\pi w(W)\pmod{\pi^2}\). Hence \(u_x=\kappa(w(W)-w(P_1))\) and \(x^{-1}=\kappa/Y(W)\) in the residue field. Inserting these two identities in R30 (6), the terms from the common translation by \(w(P_1)\) vanish by the complete identities \(M_0=M_1=0\). For the latter use the displayed first-moment formula with the same \(g_0,g_1\) scalings. It follows that
\[
 M_2=\frac{\epsilon}{\beta}\operatorname{Tr}_{H}
 \left(f w^2+2G_1 w/Y+G_2/Y^2\right),\qquad
 {\rm CW}_d(a_d)=-\frac{\epsilon}{2\beta^3}\operatorname{Tr}_{H}
 \left(f w^2+2G_1 w/Y+G_2/Y^2\right)\pmod\pi .
\]
The trace sums every nonzero point of the original first étale division scheme over the fixed old coefficient field. The constant ambiguity of \(G_2\) disappears since \(\sum_H Y(W)^{-2}=0\). This expression needs neither a generating set for \(\mathbf F_p^\times\) nor any individual Fermat quotient. Its division polynomial still varies with \(p\); the four-edge formula instead uses fixed-degree edge functions on its stated subfamily. Both calculate the same pure coefficient.

The symbol \(\beta\) here is R30's differential residue \(\bar\pi\bmod\pi\), not a complex lattice period. Each trace retains its own original curve's full old markings. Formula (10), the trace, and the all-prime recurrence of R30 are three computations of the same complete digit; no extra independent vanishing condition is asserted.
