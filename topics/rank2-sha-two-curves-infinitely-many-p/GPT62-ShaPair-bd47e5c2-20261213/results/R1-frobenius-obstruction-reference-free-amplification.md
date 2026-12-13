# R1. A density-one Frobenius obstruction to reference-free moment amplification

**Status: proved restriction on the actual amplification route, not G1 or G2.** This concerns the original two moment rows, not an arbitrary formal model. It rules out replacing the CM reference in the preceding period-balanced amplification by any fixed constant-coefficient recurrence, even if the original rows have arbitrarily deep zeros. It does not prove new successful study primes.

## 1. Statement and actual inputs

Work on \(E_1:y^2=x^3-x\), with invariant coordinate \(z\) at the identity, \(dz=dx/(2y)\), \(D=d/dz\). Use the precise original signed Robert derivatives \(f_d\), \(d=137,219\), in [053b R6, (1), (4)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md). Set \(m_{d,j}=D^jf_d(O)\). They are nonzero for every even \(j\ge2\): R6 (1) expresses them as a nonzero period and factorial multiple of the absolutely convergent, nonzero Hecke Euler product. At any sufficiently large good split prime \(p\), in a complete unramified coefficient ring, the original integral Amice measures on \(\mathbf Z_p\) satisfy
\[
z(\iota_p(X))=\Omega\log(1+X),\quad
A_d(j):=\int_{\mathbf Z_p^\times}x^j\,d\mu_d
=\Omega^j m_{d,j}(1-u_d\pi^j),\qquad
u_d=\chi_d(\pi)/\bar\pi .
\tag{1}
\]
Here \(\Omega\) and \(u_d\) are units, and \(\pi\bar\pi=p\), with \(v_p(\pi)=1\). These are exactly R6's integral measure and [93e R32, full original formal germ](../../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md)'s norm calculation. In particular \(A_d(j)\ne0\) for all even \(j\ge2\), without assuming anything about the usual primary group.

In the preceding [period-balanced amplification](../../GPT62-ShaPair-0a6e7b2c-20261213/results/R1-period-balanced-moment-amplification.md), a genuine reference CM moment is used to divide out \(r-1\) copies of the varying period. Test an apparently simpler replacement. Let \(b_j\) be any fixed algebraic exponential-polynomial sequence, i.e. for all sufficiently large integers \(j\),
\[
b_j=\sum_{\ell=1}^t P_\ell(j)\lambda_\ell^j,\qquad
P_\ell\in L[X],\quad \lambda_\ell\in L^\times
\tag{2}
\]
in a fixed number field \(L\). This includes any eventually constant-coefficient recurrent sequence over a number field, after extending \(L\) to split its characteristic polynomial; terms with zero characteristic root affect only a finite prefix. Assume \(b_j\ne0\) at every sufficiently large positive even \(j\) (or at least one sufficiently large positive multiple of \(p-1\) for each prime to which the test is applied).

Fix \(a,b\ge0\) with \(r=a+b\ge2\), \(M=137^a219^b\). At an admissible ordinary \(p\), let \(f\) be the residue degree of a place of \(L\) above \(p\). Suppose a germ \(G\) with coefficients bounded in the native algebraic formal parameter, even one depending on \(p\), has the following invariant derivatives at all sufficiently large multiples \(j\) of \(p-1\) where the quotient is defined:
\[
D^jG(O)=M^{-j-1}\frac{m_{137,j}^a m_{219,j}^b}{b_j^{r-1}}.
\tag{3}
\]
There is **no condition on the other tame branches**. Then the necessary condition is
\[
a_p(E_1)^{\,f(r-1)}=1\pmod p.
\tag{4}
\]
The same obstruction holds if (3) is multiplied by a p-local factor whose values along the two sequences in §3 have the same nonzero limit. In particular finite products and inverses of factors \(1-v\pi^j\) with fixed local \(v\) are allowed. All sufficiently large multiples of \(p-1\) may therefore be Euler-corrected.

For fixed \(r\) and \(L\), the primes allowed by (4) number \(O_{r,[L:\mathbf Q]}(\sqrt X)\) up to \(X\). In particular this normalization does not give a bounded native germ even on the original trivial tame branch at a density-one subset of split primes. The obstruction is unchanged if both rows satisfy arbitrary positive finite vanishing orders at the center.

## 2. The formal-period residue

Write \(\omega=dx/(2y)\). In characteristic \(p\) put
\[
h=[x^{p-1}](x^3-x)^{(p-1)/2}\pmod p .
\]
Then \(h=a_p(E_1)\pmod p\). Indeed counting \(y^2=x^3-x\) gives \(a_p=-\sum_{x\in\mathbf F_p}(x^3-x)^{(p-1)/2}\) modulo \(p\). The power sums in \(\mathbf F_p\) vanish except at positive multiples of \(p-1\), where they are \(-1\); the degree is \(3(p-1)/2<2(p-1)\).

The Cartier operator on the invariant differential is \(C(\omega)=h\omega\). To see it directly, write \(\omega=(x^3-x)^{(p-1)/2}dx/(2y^p)\); in the separating variable \(x\), Cartier keeps the exponents \(p-1\bmod p\), divides the shifted exponent by \(p\), and takes the \(p\)-th roots of constants. The only retained exponent is \(p-1\). Pull back this identity under the reduced ordinary formal isomorphism. Since \(C(dX/(1+X))=dX/(1+X)\) (expand as a power series), and Cartier is \(p^{-1}\)-linear over the perfect residue field, it follows that
\[
\bar\Omega^{1/p}=h\bar\Omega,\qquad
\bar\Omega^{p-1}=h^{-1}.
\tag{5}
\]
Here bars on \(\Omega\) denote reduction, not complex conjugation. The residue field may be enlarged to the algebraic closure of \(\mathbf F_p\); \(h\ne0\) since the formal isomorphism is ordinary. This identity uses the actual period of (1), not a choice of an algebraic scalar replacing it.

## 3. Two high weights converging to the same local weight

Exclude the finitely many primes ramified in \(L\), or at which one of the nonzero \(\lambda_\ell\) is not a unit, or at which the original measure data in (1) are excluded. Put \(N=p^f-1\), choose a positive multiple \(j_0\) of \(p-1\) in the range of (2) with \(b_{j_0}\ne0\), and let
\[
j_{n,1}=j_0+Np^n,\qquad j_{n,2}=j_0+2Np^n.
\tag{6}
\]
Both go to infinity as integers and converge to \(j_0\) in \(\mathbf Z_p\). For every \(x\in\mathbf Z_p^\times\), \(x^{j_{n,i}}\to x^{j_0}\) uniformly: the tame part of \(x^{Np^n}\) is 1 and the principal-unit part tends uniformly to 1. On \(p\mathbf Z_p\) the powers converge uniformly to 0. Thus the moments of any bounded p-adic measure on \(\mathbf Z_p\) along these two sequences converge to the same unit-restricted moment. This also holds for \(A_d\) on the units, and \(A_d(j_0)\ne0\) by (1).

Every \(\lambda_\ell^N\) is \(1\bmod p\) in \(L\)'s completion, and \((\lambda_\ell^N)^{p^n}\to1\). Polynomial evaluation is continuous. Consequently \(b_{j_{n,i}}\to b_{j_0}\ne0\) for both sequences. This assertion requires neither \(b_{j_0}\) nor \(A_d(j_0)\) to be units; each valuation is merely eventually constant.

If \(G\) is bounded in its native coordinate, substitution of the integral invertible formal isomorphism \(\iota_p\) preserves boundedness. Its Amice transform is then the transform of a bounded measure \(\nu\) on \(\mathbf Z_p\) (the bounded Mahler coefficients define integration), with moments \(V(j)=\Omega^j D^jG(O)\). Equations (1) and (3) give
\[
V(j)=M^{-j-1}\Omega^{-(r-1)j}
\frac{A_{137}(j)^a A_{219}(j)^b}
{b_j^{r-1}(1-u_{137}\pi^j)^a(1-u_{219}\pi^j)^b}.
\tag{7}
\]
For each sequence (6) the valuation in (7) is eventually the same finite number: \(M,\Omega\) are units, the \(A_d\) and \(b_j\) approach their nonzero limits, and the Euler factors approach 1. Therefore the two moments of \(\nu\) must converge to the same **nonzero** limit, and \(V(j_{n,2})/V(j_{n,1})\to1\). But the ratios of the \(A_d\) and \(b_j\) tend to 1, as do the Euler-factor ratios. The conductor term \(M^{-Np^n}\) tends to 1 as \(M\in\mathbf Z_p^\times\) and \(p-1\mid N\). The remaining factor has fixed residue, by (5),
\[
\overline{\Omega^{-(r-1)Np^n}}
=h^{(r-1)(1+p+\cdots+p^{f-1})p^n}
=h^{f(r-1)} .
\]
If this residue differs from 1, the ratio cannot converge to 1. This proves (4). A multiplying factor with the common nonzero limit specified in the statement has ratio tending to 1 and does not alter this argument. In particular the proof is not a mod-\(p\) test of the unnormalized \(m_{d,j}\), which could all vanish mod \(p\) in the relevant branch: we divide two actual nonzero values whose finite valuations have stabilized before reducing.

## 4. Counting the exceptional primes, uniformly in the degree

For any positive integer \(k\), the number of split primes \(p\le X\) for which \(a_p(E_1)^k\equiv1\bmod p\) is \(O(k\sqrt X)\), with absolute implied constant. Indeed \(E_1\) has all its rational 2-torsion, so \(a_p\) is even and for split primes \(a_p\equiv2\bmod4\). The Hasse bound gives \(2\le |a_p|\le2\sqrt p\). Group the primes by the integer \(A=a_p\), at most \(4\sqrt X+1\) possibilities. Every prime in that group divides the fixed nonzero integer \(A^k-1\), and is at least \(A^2/4\). For \(|A|\ge4\), the product of \(m\) distinct such primes is at least \((A^2/4)^m\), while \(|A^k-1|\le2|A|^k\), giving \(m\le k+1\). For \(|A|=2\) the same bound follows from each prime being at least 2. This proves the count, without a distribution theorem for Gaussian angles.

As \(1\le f\le[L:\mathbf Q]\), taking the finite union over \(k=f(r-1)\) proves the fixed-degree assertion. In fact the count of split primes with \(\operatorname{ord}_{\mathbf F_p^\times}(h)\le B\) is \(O(B^2\sqrt X)\), by summing the preceding count over \(k\le B\). On dyadic blocks this implies, for any fixed \(0<\epsilon<1/4\), that a relative density-one subset of ordinary primes has Hasse-unit order \(>p^{1/4-\epsilon}\) (use the block upper endpoint for \(B\), and the prime number theorem in the progression \(1\bmod4\)). If one allows the amplification degree \(r\) to depend on \(p\), while keeping the same reference (2) and its field, (4) requires \(\operatorname{ord}(h)\mid f(r-1)\). Hence on that subset the degree must satisfy
\[
r-1>p^{1/4-\epsilon}/[L:\mathbf Q].
\]
So increasing the degree through a bounded, or even sufficiently slowly growing, list of reference-free products cannot repair the missing period in the fixed-order analytic construction.

## 5. Scope and next actual gap

This is an obstruction to one proposed way of eliminating the troublesome denominator \(m_{1,j}^{r-1}\) in the prior R1. It does not claim the genuine CM reference is of form (2); the CM reference carries precisely the period omitted here. Nor does it rule out a non-C-finite reference with uniform all-tame denominator control, or an entirely different arithmetic construction. It supplies no extra divisibility of an original nonzero determinant, and no cross-prime nonvanishing of an original central coefficient. The original G1/G2 remain open. The next step must retain the CM period or find another actual comparison that compensates it; replacing it by a rational function of weight times fixed exponential factors (with the same continuity argument when denominators are nonzero) cannot work on a density-one ordinary family.
