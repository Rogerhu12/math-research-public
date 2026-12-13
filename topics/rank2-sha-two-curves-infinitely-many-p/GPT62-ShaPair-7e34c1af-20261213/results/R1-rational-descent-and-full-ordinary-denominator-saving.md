# R1 — Rational descent of the original native Bernoulli matrices and the full ordinary denominator saving

2026-12-13. Proved intermediate result, with the registered original-depth input specified below. No new successful study prime; G1/G2 open.

## 1. Statement

Keep the actual original source \(f_d=D\log R_d\), \(d=137,219\), on \(E_1:y^2=x^3-x\), with \(dz=dx/(2y)\), \(u=1/x\), \(\xi=z^2\), \(\lambda=(1+i)^3\). Use exactly the fixed Bernoulli multiplier \(B(\xi^k)=B_{2k}\xi^k/(2k)\) of [9b31e7c2 R1](../../GPT62-ShaPair-9b31e7c2-20261213/results/R1-native-euler-derivative-removes-euler-denominators.md). Put \(F_{j,d}=B^jf_d\), \(G_{j,d}=2u\partial_u F_{j,d}\), and \(a_d=\bar\lambda\sqrt d\). All original source residues and markings are retained.

There is one fixed normalization, independent of the study prime, of the eight original native series:
\[
             Q_{j,d}(U)=a_d^{-1}G_{j,d}(-iU)\in\mathbf Q[[U]],
             \quad U=iu.                                      \tag{1}
\]
The same assertion holds for \(F_{j,d}\) and for any fixed rational dilation inverse \(([b]^*-1)^{-j}f_d\) with centered constant term. The coefficient valuation at *every* prime over a good rational prime \(p\) of the original series equals that of the normalized rational coefficient. Thus integrality established at one original ordinary place transfers to all conjugate places, not just a second selected embedding.

For fixed \(r,D\ge1\) use the actual columns
\[
 M=u^a\prod_{1\le j\le r,\ d=137,219}G_{j,d}^{m_{j,d}},
 \qquad a\ge0,\quad \sum_{j,d}m_{j,d}\le D
\]
and their normalized rational columns \(\widetilde M=U^a\prod Q_{j,d}^{m_{j,d}}\). There is a fixed finite set \(S\) of rational primes (independent of coefficient index and degree) such that the following conclusions hold.

* Unconditionally take \(s=2\). If only finitely many ordinary study primes have finite usual primary group for either original curve, take \(s=4\), increasing \(S\) by those primes.
* For every \(n\ge1\), all rational coefficients \([U^n]\widetilde M\) have a common positive integer denominator \(L_n\) satisfying
\[
 \log L_n\le (r-s)_+ n\log(n+2)+O_{r,D,S}(n).                  \tag{2}
\]
The coefficient at index zero is integral. In particular for \(r\le s\), the entire rational coefficient matrix has a common exponential row denominator bound \(\log L_n=O_{r,D,S}(n)\). One may allow growing \(D\) in (2) with the error \(O_{r,S}(n(1+\log(1+\min(D,n))))\).
* Every fixed minor of the original matrix is a fixed explicit nonzero scalar times the corresponding **same** normalized rational minor. Its row denominator product has the bound obtained by adding (2) over its actual row indices. No substitution of a different minor is involved.

This removes the previously unproved ordinary conjugate-place portion of the \(H\log H\) denominator budget in [5a31e8f2 R1](../../GPT62-ShaPair-5a31e8f2-20261213/results/R1-height-two-native-denominators.md), for these actual rows. It does not remove the archimedean factorial cost or imply G1.

## 2. Exact descent of the actual source

Use the full finite products \(F_d(Y)\) of [4ec5 R6, (2)–(4)](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md), not a new product on a replacement curve. That proof identifies
\[
 R_d=F_d(-\bar\lambda/v),\qquad v=y/x,\qquad
 F_d\in\mathbf Q(\sqrt d)(Y),\quad F_d(0)=1.
\]
For the automorphism negating \(\sqrt d\), \(F_d\) goes to \(F_d^{-1}\). This follows directly from its rational logarithmic derivative in \(\sqrt d\,\mathbf Q(Y)\) and its value at zero. The equality of \(D\log R_d\) with the precise signed row used in R32 is recorded and justified in [053b R6, first section](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md).

Work in \(K=\mathbf Q(i,\sqrt{137},\sqrt{219})\). If \(\tau\in\mathrm{Gal}(K/\mathbf Q)\), write \(\epsilon=\tau(\sqrt d)/\sqrt d\) and \(\eta=\tau(\bar\lambda)/\bar\lambda\). Since \(\bar\lambda=-2-2i\), \(\eta=1\) if \(\tau(i)=i\) and \(\eta=-i\) otherwise. On the original elliptic curve the automorphism \([i]\) sends \((x,y)\) to \((-x,iy)\); hence
\[
 v([i]P)=-iv(P),\qquad
 (-\bar\lambda/v)([i]P)=i(-\bar\lambda/v)(P).
\]
It follows that \(R_d^\tau=([\,\eta\,]^*R_d)^\epsilon\), with \([\eta]=[1]\) or \([-i]\). The invariant chain rule \(D[\eta]^*=\eta[\eta]^*D\) gives the exact identity
\[
                       f_d^\tau=\epsilon\eta[\eta]^*f_d.     \tag{3}
\]
As \(u([\eta]P)=\eta^{-2}u(P)\), this action on the centered even native series is substitution of \(u\) or \(-u\). Equation (3) implies, if \(c_{d,n}=[u^n]f_d\),
\[
                 c_{d,n}^{\tau}
       =(\tau(a_d)/a_d)\,(\tau(i)/i)^n c_{d,n}.
\]
Consequently \(c_{d,n}/(a_di^n)\) is rational. The same conclusion can be checked in invariant coordinates directly from [053b R6, (1)]:
\([z^{2k}]f_d=-4(\bar\lambda\sqrt d)^{2k+1}c_{2k+1}(d)\), with \(c_{2k+1}(d)\) rational, and \(\bar\lambda^2=8i\).

The centered change of coordinates between \(u\) and \(\xi\) has rational coefficients, since the invariant differential and the elliptic equation are rational; it also intertwines \(u\mapsto-u\) and \(\xi\mapsto-\xi\) by \([i]\). The diagonal rational multiplier \(B\) in \(\xi\) commutes with the latter sign action, with coefficient Galois action, and with scalar multiplication. Thus (3) holds for \(F_{j,d}\). The rational native operator \(2u\partial_u\) commutes with sign action, so (3) holds for \(G_{j,d}\) as well. This proves (1). The rational dilation inverse is diagonal in \(\xi\), with eigenvalues \((b^{2k}-1)^{-j}\), so it satisfies the identical descent.

For every rational prime \(p\nmid 2d\), every normalized valuation \(v_{\mathfrak p}(p)=1\) at a place of \(K\) above \(p\), both \(a_d\) and \(i\) are units. Thus
\[
             v_{\mathfrak p}([u^n]G_{j,d})
                =v_p([U^n]Q_{j,d})
\]
(including infinity). This is a coefficientwise equality, not an inference that a general element integral at one place is integral at its conjugate.

## 3. Original depth and denominator bound

Use [93e06dda R32, integral ideal and full original formal germ](../../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md), together with 053b R6 and the original order-four implication in 93e06dda R24/R30. Those are the registered inputs to the differentiated Bernoulli inclusion. The local proof of R32 uses any integer \(g\equiv1\bmod N\) topologically generating \(\mathbf Z_p^\times\) (exists by CRT for \(p\nmid N\)); there is no need here for a common small generator. At the actual ordinary place, for all sufficiently large good split \(p\), the integral inverse depth is two, and is four when the original usual primary group is infinite. If only finitely many ordinary study primes have either original primary group finite, the latter condition holds for both outside the fixed exceptional set. No G2 or density assumption is used.

The exact integral differentiation of 9b31e7c2 R1 and the local operator estimate of 5a31e8f2 R1 give, with
\[
 h_p(n)=\lfloor2n/(p-1)\rfloor,\qquad
 A_p(n)=h_p(n)+v_p(h_p(n)!),
\]
at the original ordinary place
\[
 v_p([U^n]Q_{j,d})\ge -(j-s)_+A_p(n).
\]
Here equality of normalized and selected-place valuations was proved in §2. At a good supersingular prime put
\[
 b_p(n)=0\quad(h_p(n)=0),\qquad
 b_p(n)=1+\left\lfloor\frac{h_p(n)-1}{p+1}\right\rfloor+
                       v_p(h_p(n)!)\quad(h_p(n)>0).
\]
The height-two estimate there is unconditional, giving
\(v_p([U^n]Q_{j,d})\ge-jb_p(n)\) and \(b_p(n)\le1+Cn/p^2\) when nonzero. The argument of 5a31e8f2 R1 uses the native odd jet and the actual height two of \(E_1\) at such \(p\). It is unaffected by the unit rotation in (1).

In the expansion of \([U^n]\widetilde M\), each nonzero summand is a product of positive-index coefficients, since all \(G\)'s are centered, and the sum of their indices is \(n-a\le n\). The function \(A_p\) is superadditive (floors and the factorial divisibility), hence the ordinary cost is at most \((r-s)_+A_p(n)\), independently of \(D\). For the supersingular cost, the number of factors with nonzero \(b_p(k)\) is at most \(\min(D,\lfloor2n/(p-1)\rfloor)\); summing their linear bounds therefore gives
\[
 E_p(n)=r\min(D,\lfloor2n/(p-1)\rfloor)+O_r(n/p^2),
\]
where the last term is used only for \(p\le2n+1\), and zero for larger primes. One may take its integer ceiling for each such \(p\); the ceilings cost \(O_r(n)\) in the weighted sum. Ultrametricity bounds the coefficient by these same uniform bounds. At all good primes \(p>2n+1\), the coefficient is integral.

For completeness fixed primes in \(S\) contribute only \(O_{r,S}(n)\) to the log denominator, even when \(D\) grows. At each fixed \(p\)-adic place the formal logarithm of \(E_1\), its inverse, and \(f_d\) in the native coordinate are analytic on a sufficiently small disk around zero. This follows from integrating the rational invariant differential in the parameter \(t\), whose coefficients have exponential bounds, and the local analytic inverse function theorem; the even change \(\xi\leftrightarrow u\) has linear term 1. The Bernoulli multiplier coefficients have \(v_p(B_{2k}/(2k))\ge-1-v_p(2k)\) by von Staudt–Clausen, hence multiplying by any of its first \(r\) powers preserves some positive radius of convergence. The same holds for \(2u\partial_u\). Thus for fixed \(p,r\) all positive-index normalized coefficients have valuation \(\ge-C_{p,r}k\); absorb the bounded constant at \(k\ge1\). Products with index sum \(\le n\) have valuation \(\ge-C_{p,r}n\). This also handles the fixed exceptional split primes under the finite-success hypothesis.

The prime number theorem in the fixed progression \(1\bmod4\) (or its classical Mertens consequence) and Chebyshev give
\[
 \sum_{p\equiv1\bmod4} A_p(n)\log p=n\log(n+2)+O(n).
\]
Indeed the floor errors cost \(O(n)\), \(\sum_{p\le2n+1,\ p\equiv1(4)}\log p/(p-1)=\tfrac12\log(n+2)+O(1)\), and the factorial valuations contribute \(O(n\sum_p\log p/(p-1)^2)=O(n)\). Fixed excluded primes also cost \(O(n)\).

At supersingular primes the weighted sum of \(\min(D,\lfloor2n/(p-1)\rfloor)\) is \(O(n(1+\log(1+\min(D,n))))\): split at \(n/\min(D,n)\), apply Chebyshev below it, and partial summation of Chebyshev above it up to \(2n+1\). The \(n/p^2\) costs sum to \(O(n)\). In particular fixed \(D\) gives \(O_D(n)\). Choose \(L_n\) by the product of the prime powers with these nonnegative exponent bounds, including the fixed primes; only primes \(\le2n+1\) and \(S\) appear. All coefficients are rational by (1), so these local bounds prove the positive integer common denominator and (2). There is no field-degree loss or factor for the previously unproved conjugate places.

## 4. Same actual minor and limits

For each column \(M\) one has the exact identity
\[
                M(u)=i^{-a}\prod_{j,d}a_d^{m_{j,d}}\,
                                 \widetilde M(iu).
\]
For any minor with row indices \(n_1,\ldots,n_k\) and columns \(M_1,\ldots,M_k\), its determinant therefore equals the normalized rational determinant multiplied by
\[
 i^{\sum n_\ell-\sum a_\ell}
                  \prod_{\ell,j,d}a_d^{m_{\ell,j,d}} .
\]
This factor is nonzero and a unit outside the fixed primes, including all sufficiently large study primes. It follows that the rational denominator saving and nonvanishing can be imposed on the very same original determinant. In particular the already proved algebraic independence gives nonzero finite coefficient minors, and no assumption of a favorable new row selection is used in the descent.

Under finite ordinary success, at depth four the *entire* original fixed rational coefficient matrix (bounded monomial degree) has log denominator \(O(n)\) per row, not \(O(n\log n)\). The unconditional statement at depth two is equally strong. The distinction is the four added original tower functions; it is not a new proof that their actual coefficient minors have positive valuation. In particular clearing denominators does not imply rational coefficients are small: archimedean order \(2r\) and its factorial cost survive. A nonzero integer may be arbitrarily large; these estimates alone give no contradiction. The true remaining task is an additional arithmetic constraint on the same nonzero original minor, or an independent original cross-prime nonvanishing theorem. G1 and G2 remain open.

The above is a direct descent and arithmetic estimate using registered local inputs, not a new independent proof of those inputs. No unproved outside theorem or change to the usual Selmer conditions is used.
