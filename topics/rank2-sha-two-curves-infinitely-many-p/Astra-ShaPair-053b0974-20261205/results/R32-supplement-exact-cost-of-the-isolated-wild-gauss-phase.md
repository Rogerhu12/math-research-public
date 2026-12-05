# The isolated first-wild Gauss phase and its exact integral cost

**Proved intermediate result.** The statement concerns the isolated Gauss phase in the actual primitive spectrum, with the scope specified below.

Write \(L=p^2\), \(p\ge5\), choose \(\zeta=\zeta_{p^2}\), \(\zeta_p=\zeta^p\), and use the principal quotient \(C_p\) with coordinate \(k=\ell(z)\bmod p\). For \(b\in\mathbf F_p^\times\) let \(\chi_b(z)=\zeta_p^{b\ell(z)}\). In the primitive Mellin transform of the cyclic-slope formula [R32 (5)](R32-the-full-symmetric-fourier-table-and-original-anticyclotomic-reading.md), the complete additive Gauss sum is
\[
 \sum_{z\in(\mathbf Z/p^2)^\times}\chi_b(z)\zeta^{z}
       =p\,\zeta^{\widetilde{-b}},
\]
where \(\widetilde a\) is the Teichmüller lift modulo \(p^2\). Indeed \(z=\widetilde a(1+pk)\) gives the inner sum \(\sum_k\zeta_p^{(b+a)k}\), supported exactly at \(a=-b\). Using a negative additive exponent or the inverse character changes the displayed sign. Either normalized phase has the form \(\eta_b=\zeta^{\widetilde{\delta b}}\) with \(\delta=\pm1\).

Consider a group-ring element \(U=\sum_{j\bmod p}u_j[j]\) with values \(\eta_b\) at every nontrivial \(\chi_b\). Allow an arbitrary value at the trivial character and any finite extension of the coefficient field containing \(\zeta\). Normalize \(v_p(p)=1\). Then for every \(j\ne0\)
\[
                  v_p(u_j-u_0)=-1+2/p.                               \tag{*}
\]
In particular no integral element even after ramified coefficient extension can realize these values. The least denominator valuation allowing all coefficients to be integral is exactly \(1-2/p\), when the trivial value is free. The assertion also holds for \(\eta_b^{-1}\), and multiplying the phases by the evaluations of a fixed group translation merely permutes the coefficients.

To prove (*), use Fourier inversion, with the convention \(\chi_b([j])=\zeta_p^{bj}\), to obtain
\[
       p(u_j-u_0)=\sum_{b=1}^{p-1}
          (1+\varpi)^{\widetilde{\delta b}}(\zeta_p^{-bj}-1),
                   \qquad \varpi=\zeta-1 .
\]
The trivial value cancels exactly. Work modulo \(\varpi^{2p-1}\); the ramification index \(p(p-1)\) exceeds \(2p-2\). Since \(\zeta_p=(1+\varpi)^p\), one has \(\zeta_p^{-bj}-1\equiv -bj\varpi^p\bmod\varpi^{2p-1}\). Thus for \(0\le i\le p-2\) the coefficient at degree \(p+i\) is, modulo \(p\),
\[
               -j\sum_{b\in\mathbf F_p^\times}
                              b{\delta b\choose i}.
\]
The binomial here is the degree-\(i\) polynomial over \(\mathbf F_p\); the residue of the Teichmüller exponent is \(\delta b\). For \(i<p-2\) all powers of \(b\) in the summand have degree between one and \(p-2\), so these coefficients vanish. At \(i=p-2\) the leading term of degree \(p-1\) gives \(j\delta^{p-2}/(p-2)!\ne0\). Hence the numerator has valuation \((2p-2)/(p(p-1))=2/p\). Choosing the trivial value \(-\sum_{b\ne0}\eta_b\) makes \(u_0=0\) and proves sharpness. A fixed scalar of valuation zero leaves the cost unchanged.

This calculation concerns the isolated normalized Gauss phase in the unit-slope Mellin transform. The complete central period can involve additional local and old normalizations. A compensating phase in those normalizations must be checked in that complete expression. In particular the sign or positive type of the actual one-variable product pushforward does not follow from (*).