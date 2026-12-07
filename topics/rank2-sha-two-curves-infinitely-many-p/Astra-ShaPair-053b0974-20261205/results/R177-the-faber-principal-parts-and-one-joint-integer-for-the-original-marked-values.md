# The principal parts of the original test in the integral Faber basis

**Status: proved.** The conclusions below preserve the original marked values and give exact bounds and representative freedom; they do not prove the required infinitely-many-prime assertion.

Use either fixed rational test of R176 on the common tame curve, including its fixed nonzero calibration \(Z_*=1+yv_*\). Write \(P(J)\in\mathbf Z[J]\) for the polynomial in \(j\) vanishing at all the interior poles of \(h\). For \(r\ge1\) let \(\mathcal J_r(J)\) be the monic integral Faber polynomial for the normalized elliptic invariant \(j\), characterized by
\[
              \mathcal J_r(j(\tau))=q^{-r}+O(q).
\]
Put \(\mathcal J_0=1\). A mask of degree \(D+O(1)\) in the construction can be written
\[
 C(J)=1+P(J)V(J),\qquad V(J)=\sum_{r=0}^D v_r\mathcal J_r(J).
\]
All the coefficient prescriptions for \(V\), including \(V=0\) at the calibration prime, can be made directly in this basis. Its transition matrix to monomials is unipotent triangular over \(\mathbf Z\): successive subtraction of previously constructed polynomials cancels the intermediate principal terms and the constant term in \(j^r\). In particular, a bound for centered CRT coordinates in this basis uses the same modulus as in the monomial basis. This does not assert a small transition matrix over the archimedean field.

**Principal-part bound.** Let \(t_c=q^{1/w_c}\) be a Tate parameter at a cusp \(c\), up to the fixed roots of unity in its scaling, and use the fixed Tate differential. For each embedding of the fixed coefficient field and every \(n\ge0\),
\[
 \big|[t_c^{-n}](hZ_* C(j))_c\big|
 \ \leq\ (1+\max_r |v_r|)\exp\big(O_{\mathrm{old}}(\sqrt{D+1}+\log(D+2))\big).
 \tag{1}
\]
The coefficient vanishes for \(n>w_cD+O_{\mathrm{old}}(1)\). The constants depend only on the fixed curve, differential conventions and test. Thus the first-digit pole degree \(D\le p_{\max}/12+O_{\mathrm{old}}(1)\) costs \(o(X)\) in the logarithmic house beyond the largest **Faber** coordinate. At precision \(a\), a mask of degree \(O(aX)\) incurs \(O_{\mathrm{old}}(\sqrt{aX}+\log(2+aX))\) beyond its coordinates.

Indeed \(G=hZ_*P(j)\) is weakly holomorphic on the fixed tame level. Each interior pole of \(h\) is simple, \(P(j)\) cancels it, and \(Z_*\) is regular on the open curve. The initial \(hZ_*\) term itself is fixed and contributes only bounded principal coefficients. There is a fixed \(T\) bounding all cusp pole orders of \(G\) at every embedding. Its positive Fourier coefficients, at every cusp, are \(O(\exp(C\sqrt{m+1}))\) at index \(m\). To see this, on a fundamental set the finitely many transforms have growth at most \(\exp(C\,\operatorname{Im}\tau)\) towards infinity. Reduction to the fundamental set at an arbitrary point of height \(y\le1\) gives an upper bound \(Cy^{-C}\exp(C/y)\), since the new height is at most \(1/y\) and the fixed weight contributes a power of \(y^{-1}\). Extract the \(m\)-th coefficient on the line \(y=(m+1)^{-1/2}\), using the fixed cusp width. The same reasoning applies to \(j-744\) at level one.

At each cusp \(\mathcal J_r(j)\) has only its term \(t_c^{-w_c r}\) of negative degree. Positive terms use \(t_c^{w_c k}\), \(k\ge1\), up to harmless unit phases. In a principal coefficient of \(G_c\mathcal J_r(j)_c\), the first term pairs with a coefficient of \(G_c\) of index at most \(w_c r\); only \(1\le k\le T/w_c\) of the positive terms can contribute. For these fixed \(k\), write \(c(n)=[q^n](j-744)\). The raw level-one Hecke sum \(\sum_{ad=r}\sum_{0\le b<d}(j((a\tau+b)/d)-744)\) is modular, holomorphic on the upper half-plane and has expansion \(q^{-r}+O(q)\), so it equals \(\mathcal J_r(j)\). Hence
\[
       [q^k]\mathcal J_r(j)=\sum_{e\mid(r,k)} (r/e)c(rk/e^2)
                  =O_{\mathrm{old}}\big(\exp(C\sqrt{r+1})\big).
\]
These estimates and the sum of \(D+1\) terms give (1), uniformly in \(c,n\).

For the actual cusp constant term of R174/R176 there are \(O_{\mathrm{old}}(1+D)\) relevant Gaussian arguments per cusp, all fixed finite Weil weights are bounded and the index \(Nz\) remains exactly the physical one. Consequently the logarithmic house of the test output is at most
\[
 \log^+\max_r|v_r|+
 \log^+\max_{\rm relevant\ arguments}\big|F_{c}(D_0\bar z)-F_{c}(D_0 z)\big|
 +O_{\mathrm{old}}(\sqrt{D+1}+\log(D+2)),
\]
where the second maximum denotes the two actual evaluation terms, or the corresponding two shifted-coset evaluations in the normalized trace variant. Equivalently it may be bounded by the sum of the logarithmic bound for interpolation coordinates and the intrinsic Gaussian evaluation bound in R176(7). All inequalities may be taken over conjugate embeddings before a fixed normalized trace. The coefficients \(v_r\) of the mask and the harmonic interpolation data both enter the bound; the pole estimate alone does not compare the full output with the product of the bad study primes.
## Rational coefficients at individual Gaussian arguments

Work with R176's descended test \(h_\chi\), which already contains the original factor \(b\). Take the base row \(g_*=h_\chi Z_*\), and, separately for every \(0\le r\le D\), take the row \(g_r=h_\chi Z_*P(j)\mathcal J_r(j)\). Fix a positive integer \(D_0\) clearing the original fractional Gaussian lattice and its conjugate. Let \(u=(D_0z)^4\), and select one representative for each pair \(\{u,\bar u\}\) of distinct nonreal arguments. Arguments on the real axis make zero signed contribution. For each row \(g\), with the same cusp widths and finite Weil coefficients as in R171/R176, collect its signed contribution as
\[
 D_0^{4k}\sum_c w_c\,{\rm CT}_c(g\Theta_{4k})
             =\sum_u a_{g,u}(\bar u^k-u^k),\qquad k\ge1.                  \tag{2}
\]
All terms at a fixed \(u\) or its conjugate are collected with their actual signs. The coefficient at a cusp comes from the pole term at precisely \(w_c Nz\). The old finite coefficient is independent of \(k\) since \(4\mid4k\). Equation (2) holds in the same finite field of definition \(F\) for all \(k\), and its left side is rational by R176. After choosing \(F\) normal containing \(K=\mathbf Q(i)\), apply each \(\sigma\in{\rm Gal}(F/K)\) to (2). The Vandermonde matrix on all distinct \(u,\bar u\) with exponents \(1,\ldots,2s\), where \(s\) is the number of pairs, is invertible. Thus each \(a_{g,u}\) lies in \(K\). Applying complex conjugation to the rational left side exchanges \(u,\bar u\), and the same matrix gives \(\bar a_{g,u}=-a_{g,u}\). There is one positive integer \(b_0\), independent of \(D,r,k\), such that
\[
                        e_{g,u}=b_0 a_{g,u}/i\in\mathbf Z.                   \tag{3}
\]
Indeed the fixed tame test and finite Weil coefficients have a common integral clearing in their Tate expansions. Multiplication by any integral Faber polynomial preserves it. This proof of (3) uses no bounds for inverse Vandermonde matrices. Missing arguments have coefficient zero.

## A joint lift of the supersingular multiplier and the harmonic values

Let \(\mathcal P\) be the selected sufficiently large irregular split study primes, excluding the fixed calibration prime \(q_0\) and denominators, let \(a\ge1\), and put \(M=\prod_{p\in\mathcal P}p^a\). At each \(p\) choose the original local mask \(C_p=1+P(j)\sum_r v_{p,r}\mathcal J_r(j)\) with value one on the marked poles and the R170 supersingular jet vanishing at this precision. For example raise the precision-one mask before taking its Faber coordinates to the jet exponent \(N(a)+a-1\). Pad the Faber coordinates by zeros to a common \(D=O_{\rm old}(a\max p)\). Set \(v_{p,*}=1\). At the chosen embedding \(i\mapsto i_p\), define
\[
 t_p(u)=\frac{i_p(p-1)}{4p}
     \left({\bf1}_{\bar u\in\mathbf Z_p^\times}\log_p(\bar u)
            -{\bf1}_{u\in\mathbf Z_p^\times}\log_p(u)\right)\in\mathbf Z_p.
                                                                         \tag{4}
\]
Each summand is taken only on its indicated unit domain. The two changes of sign on interchanging the split embeddings make (4) an unambiguous rational \(p\)-adic number. The \(D_0\) contribution cancels in the complete unit-indicator sums at each cusp by the all-irregular endpoint identity of the R174 supplement. In particular (4) does not replace a source term with two units when the actual term has just one. The integral R170 disk polynomial divided by \(p\), applied to \(u^{(p-1)/4}\), gives precisely these signed values modulo \(p^a\) after the factor \(i_p\), as in the normalized R174 supplement. Therefore
\[
 \sum_{g,u}e_{g,u}v_{p,g}t_p(u)
   \equiv-b_0\,\frac{(p-1)\log_p(1+p)}p\,M'_d(0)\pmod {p^a}.                \tag{5}
\]
This is R174's true cusp residue with R176's descended normalization. The \(P(j)\) factor belongs to every non-base row.

For each \((g,u)\), choose a centered integer \(t_{g,u}\) congruent to \(v_{p,g}t_p(u)\bmod p^a\) simultaneously for all selected \(p\). At \(q_0\) use \(i(\bar u-u)\in\mathbf Z\) for the base row and zero for the other rows. Their weighted sum is the calibrated fourth harmonic times the fixed clearing and \(D_0^4\); choose the fixed \(q_0\) prime to its nonzero numerator. Thus \(A=\sum e_{g,u}t_{g,u}\) is a nonzero rational integer, with every original reading (5). Its centered-coordinate bound is
\[
          \log |A|\le \log M+O_{\rm old}(\sqrt{D+1}+\log(D+2)).              \tag{6}
\]
Indeed each coordinate has size at most \(q_0M/2\), each row coefficient satisfies (1) for a single basis vector, and the total number of row-argument pairs is \(O_{\rm old}((D+1)^2)\). No field norm and no second independent CRT modulus enter (6).

There is also an exact freedom in this construction. Some base coefficient \(e_{*,u_*}\) is fixed and nonzero by the fourth-harmonic calibration. Changing just \(t_{*,u_*}\) by any multiple of \(q_0M\) preserves every prescribed coordinate. Choosing the multiple nearest to \(-A/(e_{*,u_*}q_0M)\) gives
\[
                  0< |A|\le \tfrac12 q_0|e_{*,u_*}|M .                       \tag{7}
\]
This choice imposes no degree bound on an interpolating polynomial. To see explicitly why the finite signed coordinates can be used as polynomial evaluations, let the finite node set be stable under conjugation. For each row the map from rational polynomials integer-valued on \(\mathbf Z[i]\) to the signed values \((F(\bar u)-F(u))/(2i)\) at its conjugate pairs is onto the full integer lattice. Here is one proof. At a Gaussian prime with uniformizer \(\varpi\) and residue cardinality \(q\), iteration of \(x\mapsto(x^q-x)/\varpi\) separates any finite set of distinct local nodes modulo \(\varpi\): for \(x\equiv y\bmod\varpi\) their difference drops in valuation by exactly one. Polynomial interpolation on the resulting distinct tuples over the residue field and inversion of the resulting evaluation matrix over the local integers yields integer-valued local polynomials realizing any exact prescribed integral values. For all but finitely many primes ordinary interpolation already has unit denominators. The finitely many local solutions glue over the Gaussian integers: subtract a common rational Gaussian Lagrange interpolant from each local solution, divide by the monic product of the distinct linear node factors, and approximate the resulting polynomial coefficients to sufficiently high precision at these primes by elements integral everywhere else. This preserves exact interpolation and local integer-valuedness. First prescribe \(F_0(\bar u)=it_{g,u}\), \(F_0(u)=0\) in this Gaussian construction, then use \(F=F_0+F_0^c\), where conjugation in the superscript acts on polynomial coefficients. This gives a rational polynomial with the required signed node values, including at the ramified prime above two. The common scalar convention converting this signed evaluation back to (2) is \(-2\). Equations (5)–(7) are integral in their stated convention and require no division of an odd local modulus by a nonunit.

If every selected original derivative vanishes, the congruences merely force \(A/M\) into the fixed finite range in (7), with its prescribed nonzero calibration modulo \(q_0\). The possibility of changing the representative by \(q_0 e_{*,u_*}M\) is present even while preserving every local reading. Determining that a specific arithmetic representative avoids the permitted multiples would require an additional condition.
