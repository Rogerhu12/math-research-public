# R102: the complete original division-polynomial array through six p-adic digits

Status: a proved intermediate result for the two original curves, not an infinite-prime nonvanishing result. The underlying usual Kummer conditions, old ray norms, smoothing, twelfth powers, and Néron frames are those of [the second integral coordinate](R102-the-second-integral-local-coordinate-and-the-complete-degree-two-test.md) and [the exact Frobenius correction](R102-the-exact-frobenius-correction-and-its-original-pth-power-remainder.md). The seven critical-value test remains [as previously proved](R102-seven-complete-pure-critical-values-for-the-second-integral-coordinate.md).

Use the two original odd Robert units on \(E_d\), \(d=137,219\), including their old ray traces, smoothing and twelfth powers. The preceding Frobenius result gives the exact identity
\[
 f^{\sigma_q}([-p]P)/f(P)^q=\prod_Q\psi_{d,p}(P-Q)^{e_Q},\quad
 {\rm div}(f)=\sum e_Q[Q],\quad q=p^2,
\]
for large good \(p\equiv3\bmod4\). The present calculation uses the *entire polynomial* on \(E_1:y^2=x^3-x\). Under \(\iota_d:E_d\to E_1,\ (x,y)\mapsto(x/d,y/d^{3/2})\), one has \(\psi_{d,p}=d^{(q-1)/2}\psi_{1,p}\circ\iota_d\) by the divisor and the normalized leading coefficient. The constant cancels in the displayed product. Transport each old \(Q\) by this same \(\iota_d\).

Put \(p=4n+3,\ N=(q-1)/4,\ X=x^2\), and \(C_j=\binom{2j}j/4^j\). Define two fixed rational power series
\[
 A(X)=\sum_{j\ge0}C_jX^j/(4j+1),\qquad
 B'(X)=\frac1{4\sqrt{1-X}}\sum_{j\ge0}C_j X^j/(4j+3),\quad B(0)=0 .
\]
Then, coefficient by coefficient, the entire division polynomial satisfies
\[
 \psi_{1,p}(x)\equiv
 -\left[\sum_{j=0}^5
 \frac{(p^4 XA(X)^4/12-p^2 B(X))^j}{j!}\right]_{\le N,\;X}
 \pmod {p^6}.                                                         \tag{1}
\]

## Fixed expansion and finite precision

Center the characteristic-zero Néron logarithm \(z\) at the point \(T_0=(0,0)\). Take \(u^2=-x\) with orientation \(z=u+O(u^5)\). The Weierstrass equation gives \(dz=du/\sqrt{1-u^4}\) and \(z=u A(u^4)\). With a lattice lift \(a\) of \(T_0\), put \(\Theta(z)=\sigma(a+z)\exp(-\zeta(a)z)/\sigma(a)\), using the Néron frame. Its logarithm satisfies
\[
 (\log\Theta)''=-x(T_0+z),\quad
 \log\Theta(0)=(\log\Theta)'(0)=0 .
\]
Thus \(\log\Theta(z)=z^4/12+O(z^8)\). Integrating \(-x=u^2\) once and substituting \(X=u^4\) gives \(\log\Theta(z(u))=B(X)\), including the factor \(1/4\) in \(B'\). From the division-polynomial sigma formula and \(\zeta(a)=\eta_{2a}/2\), quasi-periodicity cancels the linear exponent exactly, giving
\[
 \frac{\psi_{1,p}(T_0+z)}{\psi_{1,p}(T_0)}
           =\frac{\Theta(pz)}{\Theta(z)^q}.
\]
The constant equals \(-1\) in characteristic zero. More generally \(\psi_{2b+1}(T_0)=(-1)^b\), by the odd division recurrence, the vanishing of its even factors at \(T_0\), and the initial values \(\psi_1(T_0)=1,\ \psi_3(T_0)=-1\).

Through degree \(q-1\) in \(u\), the change \(u\mapsto z\) and its inverse are integral at \(p\). Indeed a denominator divisible by \(p\) has \(4j+1<q\) and \(j\bmod p=(3p-1)/4\), so doubling \(j\) gives a carry in \(C_j\). The coefficient of \((\log\Theta)''\) is consequently integral through that window. Integrating twice loses at most one digit: the two consecutive integers in each denominator are below \(q\). In particular \(p B\) is integral through \(N\). Substitution in \(\log\Theta(pz)\) leaves only \(p^4z^4/12\bmod p^6\) in that window, since all remaining degrees are at least eight. The exponent on the right of (1) belongs to \(p\mathbf Z_p[X]/X^{N+1}\). For \(p\ge7\), \(j-v_p(j!)\ge6\) for \(j\ge6\). The degree of \(\psi_{1,p}\) in \(x\) is \((q-1)/2\), and it is even in \(x\) by its invariant divisor and leading term under \([i]\). Hence this single truncation supplies all coefficients. In particular (1) may be evaluated at a \(p\)-integral old translate even if the infinite series themselves do not converge there.

At \(T\in E_d[p]\), the functions \(\psi_{1,p}(\iota_d(T-Q))\) are units: the distinct old nonzero marked points have reduction different from \(O\), and \(\psi_{1,p}\equiv-1\). Therefore (1) gives their exact weighted product modulo \(p^6\). Taking the logarithm and dividing by \(-q\) gives \(\log f(T)\bmod p^4\). Use the actual polynomial Lubin–Tate parameter \(t\), \(t^{q-1}=p\), on \(E_d\). The two field projections \(e_{\omega^r}\), \(r=1,p\), of an integral error in \(p^4\mathcal O_{K(t)}\) belong to \(p^4t^r\mathcal O_K\), as is seen in the integral power basis \(1,t,\ldots,t^{q-2}\). The same holds after unramified old base change. Thus the known difference \((\sigma t^{-1}e_\omega-(1+p)t^{-p}e_{\omega^p})\log f/p\) retains its full three digits. Here \(\sigma\) applies after \(t^{-1}e_\omega\), in the original frame. Equivalently transport the first division point as well: under \(\iota_d^{-1}\) its root in the strict \(E_d\) parameter is \(\omega(1/\sqrt d)\) times its root in the strict \(E_1\) parameter, by the Lubin–Tate endomorphism with linear coefficient \(1/\sqrt d\). Both pieces of the row acquire the same tame scalar when one changes the chosen first point consistently.

## Complete first digit, including its \(p\)-th powers

Write \(S=(\psi_{1,p}+1)/p\bmod p\). Put
\[
 H_k=\sum_{a+b=k}\frac{C_a C_b}{4a+1},\quad
 J_0=0,\quad J_k=\frac{1+2\sum_{j<k}H_j}{4k}\quad(k\ge1),\quad
 G_p(X)=\frac{C_n}{4}\int_0^X t^n(1-t)^{(p-1)/2}dt .
\]
The integral is an ordinary polynomial over \(\mathbf F_p\) of degree \(3n+2<p\). Then exactly in \(\mathbf F_p[x]\),
\[
 S(x)=\sum_{k=0}^n J_k X^{kp}
       +G_p(X)\sum_{k=0}^n H_k X^{kp}.                               \tag{2}
\]
In particular every coefficient invisible to differentiation, \([x^{2kp}]S\), is the reduction of the fixed \(J_k\). The first three are \(3/4,21/40,77/180\) when their indices are present.

In fact (1) gives \(S=[p B]_{\le N}\bmod p\). Its coefficient of \(X^s\), \(s>0\), before reduction is
\[
 \frac{p}{4s}\sum_{a=0}^{s-1} \frac{C_a C_{s-1-a}}{4a+3}.
\]
If \(s=kp+r,\ 1\le r<p\), only \(a=n+lp\) can contribute. The denominator is \(p(4l+1)\), with \(4l+1<p\). Lucas gives zero unless \(n+1\le r\le 3n+2\), including the case of a borrow when \(r\le n\). Otherwise the coefficient is \(C_n C_{r-1-n}H_k/(4r)\). Here \(C_j=(-1)^j\binom{(p-1)/2}{j}\bmod p\) in the indicated low range, giving the second term of (2).

If \(s=kp\), split \(a=lp+j\). For unit denominators both binomials survive only at \(j=(p-1)/2\); these terms give 1 inside the sum, since \(\sum_{l+b=k-1}C_lC_b=1\) and \(4j+3\equiv1\). In the exceptional denominator \(j=n\), set \(j'=p-1-n\) and \(b=k-1-l\). There is exactly one carry in \(C_{bp+j'}\), and expanding the factorials after removal of their \(p\)-multiples gives
\[
 C_{bp+j'}/p\equiv(2b+1)C_b(C_{j'}/p),\qquad
 C_n C_{j'}/p\equiv-1/(2n+1)=2\bmod p .
\]
For the second congruence use Wilson on \((2j'-p)!\) and \(j'!\); the powers of 4 have total exponent \(p-1\). Both high digits are below \(p/2\). The resulting coefficient is
\[
 (4k)^{-1}\left(1+2\sum_{l+b=k-1} C_l C_b(2b+1)/(4l+1)\right)=J_k .
\]
The last equality follows from \(\sum (2b+1)C_b X^b=(1-X)^{-3/2}\). The possible upper partial block is complete through \(r=3n+2\), since \(N=np+3n+2\).

The coefficients of the common polynomial representative in (1) have a simultaneous rational denominator \(\exp(O(q))\) and archimedean size \(\exp(O(q))\). For example a fixed power of \({\rm lcm}(1,\ldots,2q)\) and \(4^{O(q)}\) clears all products: each coefficient uses fixed powers of \(A,B\), their binomial powers of 4 have total index \(O(q)\), and the integration denominators occur with bounded multiplicity per summand. This prices the single polynomial before the varying tame projector. Neither the division-coordinate conversion nor independent evaluations for different primes turn that bound into a horizontal nonvanishing theorem.