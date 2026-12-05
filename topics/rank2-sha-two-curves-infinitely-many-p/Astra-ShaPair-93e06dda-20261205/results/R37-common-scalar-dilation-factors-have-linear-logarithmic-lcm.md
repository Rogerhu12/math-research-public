# R37. The lcm of the common scalar dilation factors has logarithm asymptotic to the jet order

**Proved intermediate result.** Fix the old marking multiple \(N\), \(a>0\), \(C>2\). Let \(X\to\infty\), \(J=\lfloor X^a\rfloor\), \(y=(\log X)^C\), and take exactly the common dilation set
\[
   B_X=\{\ell\text{ prime}:y/2\le\ell\le y,\ \ell\equiv1\bmod N\}.
\]
Define positive rational integers \(g_s=\gcd_{\ell\in B_X}(\ell^s-1)\), \(1\le s\le J\), and \(G=\operatorname{lcm}_{s\le J}g_s\). Then
\[
  \log G\ll_{N,C,a} J\log(2J).
\]
If \(C>3\), in particular for the \(C>18\) of R32, there exists \(\eta>0\) depending on \(C\) such that
\[
           \log G=\vartheta(J)+O_{N,C,a}(J^{1-\eta})\sim J,
 \qquad \vartheta(J)=\sum_{q\le J,\ q\ {\rm prime}}\log q .              \tag{1}
\]
For a fixed power \(r\), the lcm of the gcds of \((\ell^s-1)^r\) is exactly \(G^r\). The statement concerns the scalar factors in the invariant characteristic-zero coordinate. In the native \(t=-x/y\) coordinate the pullback operators mix different orders. This argument does not identify the Smith denominators of a truncated native system, produce a common meromorphic solution of several difference equations, or establish an original nonzero quadratic coefficient.

## Prime powers and a Vandermonde bound

Fix any \(D>C/(C-1)\) and set \(M=J^D\). Write \(k=|B_X|\sim y/(2\varphi(N)\log y)\), by the prime number theorem in the fixed ray. Products of
\[
                m=\lfloor\log M/\log y\rfloor
\]
distinct members of \(B_X\) form a set \(\mathcal A\) of \(K=\binom{k}{m}\) distinct positive integers at most \(M\). Because \(\log J\sim a\log X\), the bound \(\binom{k}{m}\ge(k/m)^m\) gives
\[
 K\ge J^{D(1-1/C)+o(1)} .
\]
In particular \(K/J\to\infty\). If \(q^e\mid G\), then \(q^e\mid g_s\) for some one \(s\le J\). No member of \(B_X\) is divisible by \(q\), and the exponent of its generated subgroup modulo \(q^e\) divides \(s\). For odd \(q\), the unit group is cyclic, so the subgroup has at most \(s\) members. For \(q=2\), the unit group is cyclic at \(e\le2\) and otherwise a product of a group of order two and a cyclic group. Its \(s\)-torsion has at most \(2s\) members. Thus \(\mathcal A\) occupies at most \(2J\) residue classes modulo every such \(q^e\).

For large \(X\) this forces \(q^e<M\), since otherwise the distinct positive integers in \(\mathcal A\subset[1,M]\) would all be distinct modulo \(q^e\). More precisely their repetition guarantees a nonzero difference divisible by \(q^e\), of absolute size less than \(M\). To sum many powers at once, the number of unordered pairs of distinct members coinciding modulo \(q^e\) is at least \(K(K-2J)/(4J)\) by Cauchy–Schwarz on the occupied classes. For the nonzero integer Vandermonde \(V=\prod_{u<v,\ u,v\in\mathcal A}(v-u)\), the valuation \(v_q(V)\) is the sum of the counts of these pairs over **all** \(e\ge1\). Hence
\[
  \frac{K(K-2J)}{4J}\log G
   \le\sum_q v_q(V)\log q=\log|V|
   \le\frac{K(K-1)}{2}\log M .
\]
This proves the first bound, with the dyadic prime and every layer of each valuation included.

## Tame generation removes the large-prime tail

Now choose \(C>3\). There exists a fixed \(D\) with
\[
           C/(C-1)<D<\min(2,C/2).
\]
Use this \(D\) in the preceding argument. In every dyadic interval \([U,2U]\) between \(J\) and \(2J^D\), the number of primes where \(B_X\) generates a proper subgroup of \(\mathbf F_q^\times\) is at most \(U^{2/C+o(1)}\), uniformly. Here is the direct R32 large-sieve proof with the same \(B_X\). The set of products of \(m_U=\lfloor2\log U/\log y\rfloor\) distinct members is contained in \([1,U^2]\) and has size at least \(U^{2-2/C+o(1)}\). Uniformity follows from \(\log U/\log X\) lying between two positive constants depending on \(a,D\). At a bad prime this set occupies at most \((q-1)/2\) classes, so the sum of its squared Fourier amplitudes at \(j/q,\ 1\le j<q\), is at least the square of its size by additive orthogonality. The additive large sieve for fractions of denominator up to \(2U\) bounds this summed quantity by \(5U^2\) times the size of the set. This gives the stated count. See [Pappalardi, *On minimal sets of generators for primitive roots*, Lemma 2](https://papparnta.github.io/pappa/papers/BULLCMS_38_1995.pdf).

Every \(q>J+1\) dividing \(G\) is one of these bad primes, because its generated subgroup has order dividing some \(s\le J<q-1\). Also \(q\le J^D\). Summing the dyadic estimate gives at most \(J^{2D/C+o(1)}\) such primes. Each contributes at most \(D\log J\) including its whole exponent, by \(q^{v_q(G)}<J^D\). Below \(J+1\) a second power can occur only at \(q<J^{D/2}\), whose total excess contribution is \(O(J^{D/2}\log J)\) by the same bound. The possible extra prime \(q=J+1\) contributes \(O(\log J)\).

Conversely, every prime \(q\le J\) outside \(B_X\) divides \(g_{q-1}\) by Fermat's theorem, including \(q=2\) when it is in range. A prime from \(B_X\) never divides \(G\), and its omitted total log weight is \(O(y\log y)\). This proves (1), for example with any fixed \(\eta\) strictly below \(1-\max(D/2,2D/C)\), using the prime number theorem for the final asymptotic. The proof supplies uniform versions for \(J\) in any fixed power band \(X^{a_0}\le J\le X^{a_1}\), \(0<a_0\le a_1<\infty\).

## Fixed source version and the actual scalar index

The common ray, the rational dilation family, and the tame-generation large sieve used here are those of R32, commit 46fab499cfa58a69cb87482e519ea0d18d93b64f. This proof has included the modified counting argument so its uniformity for the present range of \(J\) is explicit. The scalar exponent \(s\) is the exponent in the invariant coordinate \(z\); for the even coordinate \(\xi=z^2\), a jet through \(\xi^J\) uses exponents through \(2J\), and the corresponding assertion is applied with \(2J\). There is no replacement of a native jet matrix by its diagonal in this statement.
