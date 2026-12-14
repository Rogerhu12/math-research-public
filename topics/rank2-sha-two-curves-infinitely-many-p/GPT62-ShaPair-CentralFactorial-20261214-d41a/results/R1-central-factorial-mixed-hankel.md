# R1 — Central-factorial normalization of actual mixed derivative Hankel determinants

2026-12-14. Complete determinant and local-measure argument, relative to the registered original ordinary arithmetic inputs. Neither G1 nor G2 is proved. This is a different construction from the dilation grid of MomentVandermonde and DoubleVandermonde: it removes the entire leading factorial height cost while keeping a fixed number of actual order-four-sensitive columns of BOTH original curves. The loss remaining is quadratic, not a proved negative net budget.

## 1. Fixed objects and theorem

Use the original marked even functions \(f_d(z)=\sum_{n\ge2}A_{d,n}z^n\), \(d=137,219\), on \(E_1:y^2=x^3-x\), with the invariant coordinate \(z\) and fixed coefficient field \(L=\mathbf Q(i,\sqrt{137},\sqrt{219})\). They have nonempty simple pole divisors and zero constant term. Write, for even \(n\ge2\),
\[
 M_{j,d}(n)=n!A_{d,n}(B_n/n)^j,\qquad j\ge0.
\]
These are exactly the moments of BernoulliNative R1, not new marked functions. Fix an integer \(k\ge1\), and choose \(k\) distinct types \((j_a,d_a)\), \(1\le j_a\le J\), where \(J\le4\) is fixed. For example take the four types \((3,137),(4,137),(3,219),(4,219)\). For each \(m>k\) let \(I=\{0,\ldots,m-1\}\). Choose a subset \(S\subset I\), \(|S|=m-k\). Define the square matrix whose rows are indexed by \(i\in I\), whose first \(m-k\) columns are
\[
 M_{0,137}(2i+2s+2)\quad(s\in S),
\]
and whose last \(k\) columns are
\[
 M_{j_a,d_a}(2i+2)\quad(1\le a\le k).
\]
Denote its determinant by \(\Delta_{m,S}\). The normalization is the rational integer
\[
 F_{m,k}=\prod_{i=0}^{m-1}(2i)!\;\prod_{l=0}^{m-k-1}(2l)!,\qquad
 \delta_{m,S}=\Delta_{m,S}/F_{m,k}.                       \tag{1}
\]

**Theorem.**
(a) At every eligible ordinary prime \(p\equiv1\bmod4\) where the registered original order \(r\) measure input holds for all types in the matrix and \(r\ge J\), the actual \(\delta_{m,S}\) is integral at all places over \(p\), for every \(m,S\). This is exact, with no finite Euler error and no loss from choosing a subset of columns. Thus it holds for \(J\le2\) unconditionally in the registered range, and for \(J\le4\) when both original usual primary groups are infinite at \(p\).
(b) At eligible inert primes,
\[
 v_p(\delta_{m,S})\ge
 -\left\lfloor\frac{2m(m-1)}{p^2-1}\right\rfloor
 -kJ\,b_p(2m),                                           \tag{2}
\]
where \(b_p(X)=0\) if \(X<p-1\), and otherwise \(1+\lfloor\log_p(X/(p-1))\rfloor\). At any fixed exceptional prime the lower bound is \(-O_p(m^2)\).
(c) At all complex embeddings, \(\log^+|\delta_{m,S}|=O_{k,J}(m^2)\), uniformly in \(S\). For infinitely many \(m\) there exists \(S\), chosen in characteristic zero once and for all, with \(\delta_{m,S}\ne0\).
(d) Consequently, under cofinite double usual-primary failure (the negation of G1), the four-type example has an infinite sequence of actual nonzero normalized determinants and one rational clearing integer \(Q_m\) independent of \(S\), supported only at inert and fixed exceptional primes, with
\[
 \log Q_m=O(m^2),\qquad Q_m\delta_{m,S}\in\mathcal O_L,\qquad
 \log^+|\sigma(Q_m\delta_{m,S})|=O(m^2).                 \tag{3}
\]
In particular, the leading \(m^2\log m\) deficit of the preceding fixed dilation determinant is absent, including with both original high Bernoulli layers present. This is a height upper bound and a genuine ordinary integrality constraint, not a contradiction to the product formula.

## 2. Exact shifted full measures, including the Euler factors

At an eligible ordinary prime use the common original unit period \(\Omega\). MomentVandermonde R1 (4), proved from 93e R32 and the smoothed Bernoulli measure, gives a bounded integral measure \(\mu_{j,d}^{\times}\) on \(\mathbf Z_p^\times\) such that for positive even \(n\ge2\),
\[
 \int x^n\,d\mu_{j,d}^{\times}
 =\Omega^n(1-u_d\pi^n)(1-p^{n-1})^j M_{j,d}(n).         \tag{4}
\]
Here \(u_d\) is a unit, \(\pi\) is the chosen CM prime element, embedded in \(\mathbf Z_p\) with valuation one. The input for \(j\le2\) is the original rank-two ordinary vanishing; for \(j=3,4\) it is the corresponding original usual-primary infinite hypothesis. No implication in the reverse direction is used.

There exists a bounded integral measure \(\sigma_{j,d}\) on all of \(\mathbf Z_p\) whose even moments, including degree zero, are
\[
 \int x^{2h}\,d\sigma_{j,d}=\Omega^{2h+2}M_{j,d}(2h+2),
 \qquad h\ge0.                                          \tag{5}
\]
For \(j=0\) one can simply multiply the full original integral Amice measure by \(x^2\). For general \(j\), let \(\eta=x^2\mu_{j,d}^{\times}\) be extended by zero outside the units. For \(j\ge1\), define the actual measure
\[
 \sigma_{j,d}=\sum_{a,b\ge0}(u_d\pi^2)^a
       {b+j-1\choose j-1}p^b\,
       (x\mapsto\pi^a p^b x)_*\eta.                     \tag{6}
\]
The terms are bounded measures and their norms tend to zero uniformly as \(a+b\to\infty\): their coefficient valuations are at least \(2a+b\). This gives convergence in the complete sup norm of bounded measures on the clopen subsets of \(\mathbf Z_p\); finite additivity and integrality pass to the limit. Evaluate (6) at \(x^{2h}\), using (4) at \(n=2h+2\). The two geometric/binomial sums are exactly \((1-u_d\pi^{2h+2})^{-1}\) and \((1-p^{2h+1})^{-j}\). Their convergence is absolute in the nonarchimedean sense; both factors cancel (4) precisely. Thus (5) holds. For \(j=0\) the same formula with \(b=0\) alone also works. The factor \(x^2\) is essential to make the inverse Euler measure bounded; this does not assert that one can remove \(p^{-1}[p]^*\) from an arbitrary unshifted integral measure.

## 3. The exact integer-valued central factorial lattice

For \(i=0\) put \(P_0(x)=1\); for \(i\ge1\) put
\[
 P_i(x)=x^2\prod_{l=1}^{i-1}(x^2-l^2).
\]
This is a monic polynomial of degree \(i\) in \(x^2\), with integral coefficients. For every odd \(p\),
\[
 \frac{P_i(x)}{(2i)!}
 =\frac12\left({x+i\choose 2i}+{x+i-1\choose 2i}\right)
 \in\mathbf Z_p\quad(x\in\mathbf Z_p).                  \tag{7}
\]
The identity follows by factoring the two products of \(2i\) consecutive linear factors: the common factor is \(x\prod_{l=1}^{i-1}(x^2-l^2)\) and the remaining factors are \(x+i\), \(x-i\). Binomial polynomials take integral values at every integer, and by density and continuity at every \(p\)-adic integer. Formula (7) also holds at \(i=0\).

Multiply row \(i\) of the matrix defining \(\Delta_{m,S}\) by \(\Omega^{2i+2}\) and each base column \(s\) by \(\Omega^{2s}\). These are units. Formula (5) now writes the entries as
\[
 \int x^{2i}x^{2s}\,d\sigma_{0,137},\qquad
 \int x^{2i}\,d\sigma_{j_a,d_a}.
\]
On the rows use the monic triangular change of basis \(x^{2i}\mapsto P_i(x)\) (determinant one). Divide row \(i\) by \((2i)!\), leaving all entries integral by (7) and boundedness of the respective measures.

For every remaining base column \(s\), expand the monomial \(x^{2s}\) in the monic triangular basis \(P_l(x)\), \(0\le l\le s\). Its coefficients are integers, by downward elimination of the leading term. Expand the determinant multilinearly in the base columns, leaving all high columns unchanged. Whenever two selected \(P_l\) coincide, that term is zero because the two base columns have identical entries. For a nonzero term, the selected \(m-k\) distinct indices \(l\) permit extraction of the corresponding factors \((2l)!\), since
\[
 \int \frac{P_i(x)}{(2i)!}\frac{P_l(x)}{(2l)!}\,d\sigma_{0,137}\in\mathcal O.
\]
If these indices are listed increasingly \(l_0<\cdots<l_{m-k-1}\), then \(l_h\ge h\), so their factorial product is divisible as an integer by \(\prod_{h=0}^{m-k-1}(2h)!\). Every term is therefore divisible by this same fixed factor. Restoring the row factors proves (a). In the unmixed case \(k=0\), this extracts exactly the full two factorial products from the raw Hankel determinant. No choice of a local minor or of a local grid of dilation integers has been made.

The Galois covariance of the original fixed functions is that recorded in BernoulliNative R1 §3: conjugation changes each original row by a root unit and a common rotation of \(z\) by a root of unity. The rational Bernoulli multipliers preserve it. In our determinant the sum of the derivative orders over a permutation is \(2\sum i+2\sum_{s\in S}s+2m\), independent of the permutation. Thus every conjugate of the determinant differs by a root unit, using also the column signs. Integrality at the original completion holds at all places over the same rational prime. This argument concerns the fixed old field \(L\), not an extension varying with \(p\).

## 4. Inert and exceptional places

The original fixed good native series \(f_d(t)\) is integral and has order at least two. JetWeight R1 Lemma 1 proves that at inert \(p\), after adjoining \(\varpi^{p^2-1}=p\), the two inverse coordinate maps \(z(\varpi T)/\varpi\) and \(t(\varpi Z)/\varpi\) are integral. Consequently \(f_d(t(\varpi Z))/\varpi^2\) is integral, i.e.
\[
 v_p(A_{d,n})\ge -(n-2)/(p^2-1).
\]
The smoothed Bernoulli measure (BernoulliNative R1 (6)) gives \(v_p(B_n/n)\ge0\) for \(p-1\nmid n\), and otherwise at least \(-1-v_p(n)\). Thus for even \(n\ge2\),
\[
 v_p(M_{j,d}(n))\ge v_p(n!)-(n-2)/(p^2-1)
       -j\,{\bf1}_{p-1\mid n}(1+v_p(n)).                \tag{8}
\]
Only the \(k\) high columns incur the last term, and for them \(n\le2m\), so it costs at most \(kJ b_p(2m)\). For each permutation term use the integer binomial/multinomial coefficient to extract the row factorial \((2i)!\) and the base column factorial \((2s)!\) from \((2i+2s+2)!\), or just the row factorial from \((2i+2)!\) in a high column. The selected base factorial product is an integer multiple of the second product in (1). The sum of \(n-2\) over the entries of any permutation is
\[
 2\sum_{i=0}^{m-1}i+2\sum_{s\in S}s\le2m(m-1).
\]
At unramified places the valuations of elements of \(L\) are integers, so (2) follows after summation and rounding. All ramified or bad-model primes can be included in the fixed exception set.

At a fixed exceptional prime the actual rational elliptic function and formal coordinate admit a fixed rescaling making their local expansions integral, as in BernoulliNative R1 §4; thus \(v_p(A_{d,n})\ge-C_p n\). For Bernoulli factors use the classical bound \(v_p(B_n)\ge-1\) for even \(n\ge2\). The identical factorial extraction in each permutation, and the \(k\) fixed high columns, give a lower bound \(-O_p(m^2)\), uniform in \(S\).

Under G1 failure, all but finitely many eligible ordinary primes satisfy (a) even at \(J=4\). The logarithmic total inert denominator cost in (2) is bounded by
\[
 2m(m-1)\sum_{p\equiv3(4)}\frac{\log p}{p^2-1}
   +kJ\sum_{p\le2m+1}b_p(2m)\log p=O(m^2).
\]
The first series converges absolutely. For the second use \(b_p(2m)\le1+\lfloor\log_p(2m)\rfloor\) on its support and the elementary Chebyshev bound for the weighted prime and prime-power counts; it is \(O(m)\). The fixed exceptions also cost \(O(m^2)\). This supplies the claimed \(Q_m\) and its support without depending on a choice of \(S\).

## 5. Complex upper bound without a dilation grid

At every embedding the original fixed meromorphic function is analytic near \(z=0\); by Cauchy \(|M_{0,d}(n)|\le C^n n!\) after increasing a fixed \(C\). The Bernoulli even-value formula gives \(|B_n/n|\le C^n n!\), so the \(k\) high entries in a permutation incur an extra \(O_{k,J}(m\log m)\) logarithmic cost. For a base entry with \(n=2i+2s+2\),
\[
 \frac{n!}{(2i)!(2s)!}=n(n-1){n-2\choose 2i}\le n^2\,2^{n}.
\]
For a high entry \(n=2i+2\), \(n!/(2i)!=n(n-1)\). All weights sum to \(O(m^2)\). The only further cost of the normalization (1) rather than the actual selected base column factorials is the ratio
\[
 \frac{\prod_{s\in S}(2s)!}{\prod_{l=0}^{m-k-1}(2l)!}
 \le\prod_{l=m-k}^{m-1}(2l)!,
\]
whose logarithm is \(O_k(m\log m)\). This inequality follows because \(S\) is a subset of \(I\), and factorials are at least one. Bounding every determinant permutation by these estimates, and summing at most \(m!\) terms, proves \(\log^+|\delta_{m,S}|=O_{k,J}(m^2)\). In contrast with the old dilation grid, there is no factor \(b_c^{n_i}\); the use of shifted derivative columns provides the second factorial extraction. This is an upper bound on the actual determinant, not an estimate that assumes a cancellation among its permutation signs.

## 6. Infinitely many genuine nonzero mixed determinants

Here is a self-contained normal-index argument. For the base sequence \(a_h=M_{0,137}(2h+2)\) set \(H_m=(a_{i+s})_{0\le i,s<m}\). The sequence has no constant-coefficient linear recurrence: otherwise its terms would be at most exponentially large, and the even Taylor series of \(f_{137}\), with coefficients \(a_h/(2h+2)!\), would be entire. This contradicts its genuine pole divisor by analytic continuation. A recurrence valid for all sufficiently large indices also implies the same exponential bound.

Define a bilinear form on polynomials in \(X\) by \(\langle X^i,X^s\rangle=a_{i+s}\). If \(\det H_l\ne0\), there is a monic \(P\) of degree \(l\) orthogonal to \(1,\dots,X^{l-1}\), obtained by the invertible linear system. For \(l=0\) take \(P=1\) and the empty determinant one. The absence of a recurrence implies that some \(\langle P,X^t\rangle\ne0\); choose the least such \(t\ge l\). In the degree \(\le t\) polynomial basis
\[
 1,\dots,X^{l-1}, P, XP,\dots,X^{t-l}P,
\]
the Gram matrix is block diagonal because every mixed exponent in \(\langle X^u,X^vP\rangle\) is \(u+v\le t-1\). Its first block is \(H_l\); its last block has zero entries for \(u+v<t-l\), and the same nonzero \(\langle P,X^t\rangle\) for \(u+v=t-l\), by monicity of \(P\). The last block is anti-triangular with nonzero anti-diagonal, so is invertible. The basis change is triangular with diagonal one; hence \(\det H_{t+1}\ne0\). Iteration gives arbitrarily large nonzero principal Hankel determinants.

The \(k\) infinite high vectors \((M_{j_a,d_a}(2i+2))_{i\ge0}\) are linearly independent. Indeed a relation would give a coefficientwise relation among the corresponding fixed Bernoulli formal series \(U_{j_a,d_a}(z)\), by dividing the even \(n\)-th coefficient by \(n!\). They have no constant or odd terms. Their linear independence is proved in BernoulliNative R1 §5 (even polynomial independence in native \(t\), hence in particular constant-coefficient independence after the invertible coordinate change). Therefore their first \(m\) coordinates are independent for all sufficiently large \(m\), by stabilization of the finite-dimensional relation space.

For each sufficiently large normal index \(m\), the base columns of \(H_m\) form a basis of \(L^m\). The \(k\) independent high columns can be extended to a basis by choosing \(m-k\) of these base columns: start from the high-column span and repeatedly choose a base column outside the current proper span. This gives precisely a subset \(S\) for which the mixed \(\Delta_{m,S}\ne0\). The choice uses only characteristic-zero linear algebra; it is independent of every rational or local prime. The normalization is nonzero. This proves (c) and completes (d).

## 7. Scope and next exact gap

This construction retains actual order-four-sensitive columns of both original curves, uses exact shifted moments rather than truncated Euler congruences, and makes the ordinary factorial extraction large enough to remove the preceding leading \(m^2\log m\) height excess; inert coordinate costs are quadratic. It does NOT show that the ordinary local integrality must fail infinitely often. The remaining height is \(O(m^2)\), with no proved competing lower valuation of greater order or sufficiently large leading constant. In particular, we do not deduce an impossibility from a nonzero algebraic integer of norm at most \(\exp(O(m^2))\). A possible next concrete goal is to establish infinite ordinary denominator support in these fixed mixed determinants, or an independent arithmetic factor that dominates their now-quadratic height. Merely constructing more fixed high columns or proving characteristic-zero nonzero does not do that. No finite list of determinant tests constitutes G1.

Sources: original 053b R6 (1),(4),(5), 93e R32 ordinary order-two/order-four measure input; BernoulliNative R1 (85fc93d00d3bb2cdf7e13ab6965b222cabb84bd9) §§2–5; JetWeight R1 (0fa5d64316f8ea419175dfc3311f58b087d4874b) Lemma 1; MomentVandermonde R1 (f7645ffaf2c39301e474c798637ef99cbe5626c1) (4); DoubleVandermonde R1 (d8fe58674b5f354a4f8591a426fcff607eb1c2a6). All new measure inversion, factorial lattice, mixed determinant normalization, nonzero normal indices, and height estimates are proved above. The original local comparison is inherited rather than independently reproved. G1 and G2 remain open.
