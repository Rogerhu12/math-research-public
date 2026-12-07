# R43, supplement — Two integral Hankel layers of the original middle coefficients

Put \(B_j=A_{d,4j}=e_d(P_d^{(4j)}(0))^2\) with the original R43 signed Jacobi factor, for \(d=137,219\). For an allowed odd split prime put \(t=(p-1)/4,\ a=a_p(E_1)\) and \(u=a^2\). The comparison to the original quadratic digit holds at \(j=kt\). Write \(E\) for forward shift of an integer sequence. For every \(j\ge0\),
\[
 (E^t-u)B_j\equiv0\pmod p,\qquad (E^t-u)^2B_j\equiv0\pmod {p^2}.
\]
Indeed R43 constructs a bounded measure \(\mu\) with \(\int x^n d\mu=\Omega_p^nP_d^{(n)}(0)\), where \(\Omega_p^{-(p-1)}\equiv a\bmod p\). Then \(B_j\) is the \(j\)-th moment of the pushforward of \(e_d\,d\mu(x)d\mu(y)\) by \(X=\Omega_p^{-8}(xy)^4\). On both variables' unit loci we have \(X^t\equiv u\bmod p\). On the complement \(X\) is divisible by \(p^4\). The complement has mass zero since both the full and the unit masses of \(\mu\) vanish. Therefore \(\int X^j(X^t-u)^k\) is divisible by \(p^k\) for \(k=1,2\), also at \(j=0\). More generally this holds for \(j\ge\lceil k/4\rceil\), and for \(j=0,\ k\le4t\). Modulo \(p\), the nonzero frequencies comprise at most \(t\) values, namely the fourth powers times the common frame scalar. The other frequency has mass zero. Vandermonde factorization gives the exact rank of the \(t\)-square moment matrix as the number of nonzero unit frequency masses.

For the \(2t\)-square Hankel matrix use the basis \(X^i,\ X^i(X^t-u)/p\), \(0\le i<t\), on both sides. The resulting matrix \(G\) is integral by the displayed congruences, and \(\det(B_{i+j})=p^{2t}\det G\). If the original quadratic digit vanishes, R43 gives \(p^2\mid P_d^{(k(p-1))}(0)\) for \(k=1,2\). Consequently the entry \(G_{t,t}=(B_{2t}-2uB_t+u^2 B_0)/p^2\) vanishes modulo \(p\).

At \(p=233\), \(a=26\). Both original quadratic digits vanish and the two reduced toric series have order four by the R43 depth-two calculation. Applying the companion certificate to the two fixed R43 polynomials gives the following residues.

| \(d\) | \(\det (B_{i+j})_{0\le i,j<58}\) | \(\det G\) | \(G_{58,58}\) |
|---|---:|---:|---:|
|137|136|72|0|
|219|166|61|0|

For each original sequence the \(116\)-square integer matrix has 58 unit elementary divisors at 233 and 58 of valuation two. First replace \(X^{t+i}\) by \(X^i(X^t-u)\), an integral unimodular change. The first block is invertible and the off-diagonal and lower diagonal blocks have factors \(p\) and \(p^2\). Eliminating the first block gives \(p^2\) times the invertible Schur complement of the first block in \(G\). The example tests the consequence of the available quadratic digit. R43's finite test gives order two in characteristic zero for the principal toric series of each curve, and order four after reduction.

The checker evaluates the two signed squares through index \(4(4t-2)=920\) using the original Hurwitz recurrences modulo \(233^3\), followed by ordinary elimination modulo 233. Its input is the published R43 article containing the complete polynomial arrays A137 and A219.

The [exact checker](../scripts/original-middle-hankel-at-233.mjs) is part of this supplement. This finite example does not assert that either usual primary group is infinite; it tests the proposed extra rank consequence of the registered quadratic digit and the indicated integral moment relations.
