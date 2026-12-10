# A common rational sampling sequence, its two central limits and a simultaneous primorial obstruction

R57 Supplement 337. Use the original Gaussian characters of R317, \(f_d=8d\) for \(d=137,219\), and put \(k=4n+1\) for \(n\ge1\). Define independently of any study prime
\[
  A_d(n)=\frac1{\sqrt d}
    \frac{L_{f_d}(\bar\psi_d^{\,k},k)}
         {L_{f_d}(\bar\psi_1^{\,k},k)},\qquad
  m_b=2\,\mathrm{lcm}(1,\ldots,b+1).
\]
The subscript deletes precisely the Euler factors at primes over the indicated integer; the square root is positive. The numbers \(A_d(n)\) are positive **rationals**, tending exponentially to \(1/\sqrt d\) as \(n\) grows. We give an exact formula by repeated rational differentiation at torsion of a fixed order. No division point of varying prime order is required to define any entry.

## Fixed denominator torsion and Galois action

For \(E_1\) take the square period lattice \(\Omega_1\mathbf Z[i]\) with \(\wp=x,\ \wp'=2y\). Write \(\mathcal R=\mathbf Z[i]\), \(\psi_1((a))=\varepsilon_1(a)a\) at odd \(a\), and \(\eta(a)=\chi_d(a\bar a)\) for the rational quadratic twist character of discriminant \(d\) or \(4d\) as in R317. Both unit-class weights factor modulo \(f=f_d\). For \(\xi=\eta,1\), put
\[
       S_\xi=\sum_{a\in(\mathcal R/f\mathcal R)^\times}
          \varepsilon_1(a)^{-1}\xi(a)
                 \wp^{(k-2)}(\Omega_1 a/f).
\]
Each derivative is a rational function over \(\mathbf Q\) on the same curve: start with \(x\) and apply \(2y\partial_x+(3x^2-1)\partial_y\). Its poles lie only at the origin. By the absolutely convergent lattice expansion of the derivative, \(S_\eta/S_1=\sqrt d\,A_d(n)\). Indeed \(\wp^{(k-2)}\) sums inverse \(k\)-th powers with common factor \((-1)^{k-2}(k-1)!\); the class decomposition supplies \((f/\Omega_1)^k\), and the four generators of every prime-to-\(f\) ideal contribute equally since \(k=1\bmod4\). This is exactly the Hecke series because \(\bar\psi^k/\mathrm N^k=\psi^{-k}\) and the twist exponent is odd. The Euler products are absolutely convergent and nonzero.

For any automorphism \(\sigma\) over \(K=\mathbf Q(i)\), the action on \(E_1[f]\) is multiplication by some \(u\in(\mathcal R/f\mathcal R)^\times\) since it commutes with CM. In the two finite sums reindex by this multiplication. Their ratio transforms by \(\eta(u)^{-1}=\eta(u)\). The determinant of the multiplication is \(u\bar u\bmod f\), the cyclotomic character by the Weil pairing. The quadratic subfield of the cyclotomic field for \(\chi_d\) is \(\mathbf Q(\sqrt d)\) (its conductor divides \(f\)). Hence \(A_d(n)\) belongs to \(K\). It is real and positive: conjugate split primes pair up in the complex products, and at inert primes the two Euler factors coincide. Thus \(A_d(n)\in\mathbf Q_{>0}\). Bounding the tails absolutely by \(\sum_{\mathfrak a\ne1}(\mathrm N\mathfrak a)^{-k/2}\) gives the exponential convergence, for instance by factoring out \(2^{-(k-5)/2}\) and summing at \(5/2\).

## Arithmetic specialization and two simultaneous tests

For every sufficiently large inert good prime \(p\) and \(p^2-1\mid4n\), R317 (1) gives at the chosen embedding
\[
                          R_d(4n)=\sqrt d\, A_d(n).                  \tag{1}
\]
The angular factor is trivial on the whole ideal sum. The extra deleted ideal over \(p\) has norm \(p^2\), at which \(\chi_d(p^2)=1\), so its two Euler factors cancel **exactly**. Suppressing the square root before checking this identity would not give the indicated rational normalization. It is a unit at every study place.

With \(w=1+v_p(n)\), put \(D_{d,a}(n)=A_d(2n)-2^a A_d(n)\). Then
\[
 \begin{array}{c|cc}
 & v_p(A_d(n)) & v_p(D_{d,a}(n))\\ \hline
 \text{unconditionally},\ a=2 &\ge 2w&\ge 3w\\
 \mathrm{Sha}(E_d/\mathbf Q)[p^\infty]\text{ infinite},\ a=4
                    &\ge 4w&\ge 5w .
 \end{array}                                                       \tag{2}
\]
Indeed R312 gives a double zero and a pure quadratic modulo \(p^3\); under the infinite-primary hypothesis there is a zero of order at least four and a pure quartic modulo \(p^5\). These are Gauss congruences for the numerator. The denominator of R313 is an integral unit constant modulo \(p\); its inverse has the same property. Replacing \(W\) by \(x/(p^2-1)\) does not cost precision. Thus in the respective row \(R_d(x)=c_a x^a+p^{a+1}x^{a+1}U(x)\) with \(v_p(c_a)\ge a\) and \(U\) restricted integral. Equation (1) proves both estimates.

If \(p\le b\) is odd, both \(p-1,p+1\) divide \(\mathrm{lcm}(1,\ldots,b+1)\), and their gcd is 2. Thus \(p^2-1\mid m_b\). For each fixed sufficiently large inert \(p\), writing \(R_d(x)=\sum c_{i,p,d} x^i\), we have the simultaneous limits
\[
 \lim_{b\to\infty}\frac{A_d(m_b)}{(4m_b)^2}=\frac{c_{2,p,d}}{\sqrt d},
 \qquad
 \lim_{b\to\infty}\frac{D_{d,2}(m_b)}{4(4m_b)^3}
                         =\frac{c_{3,p,d}}{\sqrt d}.              \tag{3}
\]
Indeed \(v_p(m_b)\to\infty\), so both follow by expanding (1), with \(2^3-4=4\) in the latter. The same two rational sequences serve at all the inert primes. Both real limits are zero. In particular nonzero limits in (3) at infinitely many study places would suffice for the original infinitude conclusion. The limits themselves do not assert that all central vanishings are detected by the ordinary corank.

## Common numerator divisibility

For a finite fixed excluded set \(S\) containing all old exceptions put
\[
 P_b(S)=\prod_{\substack{p\le b,\ p=3\bmod4\\p\notin S}}
                      p^{1+v_p(m_b)}.
\]
This satisfies \(\log P_b(S)=b+o(b)\), and \(\log m_b=b+o(b)\). Indeed the first power of each prime contributes \(b/2+o(b)\) by the prime number theorem in fixed progressions. The valuation of the lcm contributes the same main term, with higher powers contributing \(O(\sqrt b\log b)\) and the fixed exclusions \(O_S(\log b)\). The ordinary prime number theorem gives the second assertion.

Let \(B_b\) be the gcd of the absolute reduced numerators of the two \(A_d(m_b)\), and \(C_b\) that of the two \(D_{d,4}(m_b)\). Put
\[
   W_b=\gcd\big(P_b(S)^{20}, B_b^5,C_b^4\big),\qquad
   \mathcal D_b=\log P_b(S)-\tfrac1{20}\log W_b .
\]
Every inert prime at which both usual primaries are infinite contributes its full power \(20(1+v_p(m_b))\) to \(W_b\), by (2). Consequently, if \(T(b)\) counts the different inert primes up to \(b\) at which at least one original usual primary is finite, then
\[
       0\le\mathcal D_b\le \sum_{\substack{p\ \mathrm{counted}\\\mathrm{in}\ T(b)}}
                  (1+v_p(m_b))\log p
             \ \le\ 2\,T(b)\log(b+1).                              \tag{4}
\]
In the last bound \(p\) is odd and \(p^{v_p(m_b)}\le b+1\). No prime can enter a deficit merely from reducing a fraction with a nonunit denominator, since the valuations required in the second row of (2) concern the rational numbers themselves.

In particular, failure of the original infinitude assertion forces \(\mathcal D_b=O(\log b)\) and \(W_b\ge m_b^{20-o(1)}\). Unbounded \(\mathcal D_b/\log b\) would suffice for infinitude, and \(\limsup\mathcal D_b/b>0\) would give positive upper relative density even among the inert primes. Unconditionally \(P_b(S)^2\mid B_b\); replacing the difference index 4 by 2 gives the unconditional third power for its gcd. These are consequences of common rational samples, not assumptions of independence between the two curves. Neither the archimedean convergence nor the weight-wise independence of R317 establishes the required lower bound for the deficit in (4).
