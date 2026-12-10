# R1664 — A uniformizer from the ordinary cyclic primitive

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-uniformizer-from-the-actual-ordinary-cyclic-primitive-and-its-exact-auxiliary-power-residues.md)。以下保留全部证明正文。

# A uniformizer from the actual ordinary cyclic primitive and its exact auxiliary power residues

Let \(q=\pi a\) be an ordinary split prime for the marked degree-ninety section \(C=\sigma^{90}P_{225}(x^3)\) on \(E_1:y^2=x^3+1\). Work outside the fixed old exceptional set and take \(q>19\). Put \(N=q^s,\ s\ge2,\ n=\varphi(N)/6,\ d=(q-1)/6\). Choose any generator \(G\) of \(H_s=(\mathbf Z/N)^\times/\mu_6\), lifted to a positive integer. Use the [normalized mean-zero primitive](../notes/2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md)
\[
 b_r=m_{G^r},\qquad B_r=\frac1n\sum_{i=0}^{n-1}i\,b_{r+i},\qquad Y_r=B_r/b_r .
\]
This note concerns the single original primitive \(Y_0\). Its normalization uses its own first mass, with no reference section.

Write \(L_s=K(E_1[a^s])^{\mu_6}\), \(K=\mathbf Q(\sqrt{-3})\). These quotients \(Y_r\) belong to \(L_s\) itself. In fact their common factor \((\eta_\pi/a)^s\) cancels. The opposite sigma at a connected division point belongs to its CM point field by the three division-function identities, equivariantly over \(K\). The polynomial \(P_{225}\) is rational and the original section is invariant under \(\mu_6\). The extension \(L_s/K\) is cyclic of degree \(n\): already locally at \(a\) the ordinary connected CM division line has the full unit action, and globally the CM representation takes values in the same unit group. It is totally ramified over \(a\) and unramified over \(\pi\), where this line is étale. In particular \(\mu_q\not\subset L_s\). All roots of unity of \(L_s\) have order prime to \(q\), so are fixed by the entire inertia group at \(a\) and lie in \(K\). [Opposite-ray algebraicity and orientations](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

## The second term and the full local ring

Suppose that \(Y_0\) is integral over \(a\). For instance when both actual first tangents vanish this holds at every sufficiently large depth. With \(v_a(q)=1\) one has
\[
          v_a\left(Y_0-\frac1{G^6-1}\right)=\frac1n.                 \tag{1}
\]
Thus \(Y_0\) generates \(L_s\) over \(K\); after the indicated translation it is a uniformizer over \(a\), and \(\mathcal O_{L_s,a}=\mathbf Z_q[Y_0]\) in the completion. The element \(Y_0\) itself is a unit there and is not a \(q\)-th power even locally.

Here is the calculation retaining the second coefficient of the target. At the primitive point \(Q\) use the full division field before taking the quotient by \(\mu_6\). An integral parameter \(w=x^{-1/2}=z+O(z^7)\) is uniformizing there, with \([\epsilon]^*w=\epsilon w\) for \(\epsilon\in\mu_6\). The additive logarithm through degree twelve has integral coefficients, since \(q>19\); use its polynomial truncation for \(z\). Then \(z=w+O(w^7)\), and multiplication by \(G\) replaces \(z\) with \(Gz\) to this precision. These statements concern jets in the local ring at \(Q\); the untruncated elliptic logarithm vanishes at \(Q\) and is not used in (1). The full field has ramification index \(\varphi(N)>12\). Its residue ring modulo the thirteenth uniformizer power therefore has characteristic \(q\). Since inertia fixes its residue field and \(\mu_6\) acts linearly, \(Y_0=y_0+y_6z^6+O(z^{12})\) in this computation.

The exact recurrence \(B_1-B_0=b_0\) and the common mass normalization give
\[
      (CY)([G]Q)-(CY)(Q)=C(Q)
\]
in the same opposite connected frame. The additive coefficients of the actual numerator are \(c_6=35,\ c_{12}=-1300\), so that its first two terms are \(c_6 z^6+c_{12}z^{12}\). These coefficients follow by expanding the fixed polynomial \(P_{225}\) and the reduced sigma at the origin. Thus modulo \(q\)
\[
      y_0=\frac1{G^6-1},\qquad
      y_6=\frac{c_{12}}{c_6}\left(\frac1{G^{12}-1}-\frac1{G^6-1}\right)
                =\frac{260G^6}{7(G^{12}-1)} .
\]
The class of \(G^6\) has order \(d>2\). The displayed coefficient is nonzero for all the primes considered. Since changing the lift of \(y_0\) in \(\mathbf Z_q\) changes it by valuation at least one, the first nonconstant term has valuation \(6/\varphi(N)=1/n\). This proves (1). The translated element has Eisenstein minimal polynomial of degree \(n\); writing elements in its power basis, all valuations of the \(n\) summands are distinct modulo \(\mathbf Z\), which also proves the integral basis assertion. Finally let \([y_0]\) be the Teichmüller lift of the residue. Then \(Y_0/[y_0]-1\) has valuation \(1/n\). For any principal unit \(1+v\) in this field the binomial expansion gives
\[
           v_a((1+v)^q-1)\ \ge\ \min(1+1/n,q/n)>1/n.
\]
This proves the nonpower assertion for the marked unit.

## Positive-density auxiliary primes for every prescribed depth

Fix an integer \(k\ge1\). There is a positive-density set of degree-one primes \(\lambda\) of \(K\), over rational ordinary primes \(\ell\), such that \(\lambda\) splits completely in \(L_s\),
\[
 v_q(\ell-1)=k,\qquad
 v_q\big(\operatorname{ord}_{\mathbf F_\ell^\times}(Y_0\bmod\Lambda)\big)=k
                                                                    \tag{2}
\]
at a chosen prolongation \(\Lambda\mid\lambda\). One may also prescribe complete splitting in a fixed finite abelian extension \(A/K\), provided the inclusion
\[
 \mu_{q^{k+1}}\not\subset A L_s(\mu_{q^k})
\]
holds. For \(A=K\) it holds for every \(k\), by ramification at \(\pi\). For each fixed \(A,L_s\) it holds for all sufficiently large \(k\).

Indeed \(T^q-Y_0\) is irreducible over \(L_s\) by the prime-degree binomial criterion; (1) excludes the \(q\)-th powers. Adjoining one root gives a non-Galois degree-\(q\) extension: otherwise it contains \(\mu_q\), whose degree over \(L_s\) is \(q-1\) by the unramified condition at \(\pi\). Hence this root cannot lie in any abelian extension of \(K\) containing \(L_s\). Over \(M=A L_s(\mu_{q^k})\), its Kummer extension has degree \(q\) and is independent of \(M(\mu_{q^{k+1}})/M\). Were the two degree-\(q\) fields equal, the root would belong to an abelian extension of \(K\). Select Frobenius nontrivial in both factors over \(M\). Extending this choice to a normal closure and applying Chebotarev over \(K\) gives a positive density of primes with the stated prolongations. Primes of \(K\) of residue degree greater than one contribute zero to this density. Remove the finitely many bad, ramified, or nonunit places. The cyclotomic condition yields the first equality in (2); the Kummer condition says \(Y_0\) is not a \(q\)-th power in the cyclic group \(\mathbf F_\ell^\times\), which gives the second. The oriented place is relevant: simultaneous splitting in both conjugate CM division lines can already force deeper cyclotomic splitting.

Consequently the hypothesis that both original tangents vanish still supplies an explicit nonpower at every sufficiently deep marked layer, with arbitrary prescribed \(q\)-primary order at suitable ordinary auxiliary places. To use this as a contradiction one would need a reciprocity statement forcing the particular quotient \(B_0/b_0\) to be a power at those places. The integrality of \(B_0\) at the native place alone does not give that statement.