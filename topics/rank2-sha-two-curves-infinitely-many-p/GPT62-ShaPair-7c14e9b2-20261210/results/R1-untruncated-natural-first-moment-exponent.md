# R1. The untruncated natural first-moment exponent of the original absolute class

## Statement and registered inputs

Keep exactly the original pair \(E_{137},E_{219}\), the original absolute class \(C_q\) and \(n_q=(q-1)/2\) on good inert auxiliary primes \(q\equiv3\bmod4\). Let \(\mathcal Q(X)\) be that set up to \(X\), with the fixed bad auxiliary primes removed. Enlarge a fixed finite exceptional set \(S_0\) once to include the exclusions in the original-class comparisons and polynomial-depth witness results. Put
\[
h_q'=\prod_{p\notin S_0}p^{v_p(\operatorname{ord} C_q)},\qquad
S=\{p\notin S_0:\ \exists d\in\{137,219\},\ 
\Sha(E_d/\mathbf Q)[p^\infty]\ \text{finite}\}.
\]
All Sha groups refer to the original curves over \(\mathbf Q\) with their usual Kummer conditions. The prime-to-\(S_0\) operation only removes a fixed finite set, not an unknown successful set. Define the *untruncated* natural mean
\[
M(X)=\frac{1}{\#\mathcal Q(X)}\sum_{q\in\mathcal Q(X)}h_q'.
\]

Using the registered original comparison and polynomial witness theorem below, we prove the exact extended-real limit
\[
\boxed{\displaystyle\lim_{X\to\infty}\frac{\log M(X)}{\log\log X}=|S|.}\tag{1}
\]
Here infinite cardinality on the right means \(+\infty\). More precisely, if \(1\le |S|=k<\infty\), then for all sufficiently large \(X\)
\[
c_S(\log X)^k\le M(X)\le C_S(\log X)^k(1+\log\log X).\tag{2}
\]
If \(S=\varnothing\), then \(M(X)=1\) whenever the denominator is positive. If \(S\) is infinite, then for every fixed real \(A>0\), \(M(X)/(\log X)^A\to\infty\).

The novelty asserted here is the finite-support upper bound for the single-limit, unbounded test function, and its combination with the existing lower bound. This is not a new geometric or arithmetic nonvanishing theorem. In particular (1) does not prove that the right side is infinite.

We use these precise prior public results:
- [#84 R5](../../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md), including its comparison of the original sign coordinates and usual Fitting ideals, gives \(h'_q\mid n_q\) and \(p\mid h'_q\Rightarrow p\in S\). Its original class is that of #52 R39. No implication from an auxiliary Sha alone is used.
- [4f8b61c2 R1, Theorem B](../../Astra-ShaPair-4f8b61c2-20261205/results/R1-polynomial-depth-window-for-actual-original-witnesses.md), blob 698bf336d709349357d9716e4bfd13009984e2e9, and [its R2, Sections 4--5](../../Astra-ShaPair-4f8b61c2-20261205/results/R2-supersingular-unramified-usual-kummer-line.md), blob b7179a540285cb4ce8d39f2bbb8d43015aeeeed1, supply the following uniform lower bound, also for finite nonzero supersingular primaries. Fix a nonempty finite \(P\subset S\). For each \(p\in P\) choose one successful original curve and write \(A_p=v_p(\#\Sha(E_{d(p)}/\mathbf Q)[p^\infty])\). There exist \(c,\delta>0\) and fixed floors \(J_p>A_p\) such that, for \(D_{\mathbf j}=\prod_{p\in P}p^{j_p}\), every tuple \(j_p\ge J_p,\ D_{\mathbf j}\le X^\delta\) has at least \(cX/(D_{\mathbf j}\log X)\) actual good inert auxiliary primes \(q\le X\) with \(v_p(n_q)=j_p\) and \(v_p(h_q')\ge j_p-A_p\) for all \(p\in P\). The constants and threshold may depend on this fixed finite \(P\) and its chosen curves. R1 uses the published unconditional quantitative Chebotarev theorem of Thorner--Zaman; R2 removes the higher-layer local splitting requirement. We do not independently reprove these arithmetic inputs.
- The related [2e703ca1 R1](../../GPT-ShaPair-2e703ca1-20261206/results/R1-critical-order-tail-and-clipped-mean.md) controls clipped means in an iterated limit (first the auxiliary-prime bound and then the clipping height). Its result is not assumed to permit exchanging those limits. The lower side below is already present, for the original full order, in 4f8b61c2 R1 (3)/R2. Restricting the order to \(h'_q\) retains that lower bound because every selected \(p\) is outside \(S_0\).

The analytic steps use only the prime number theorem in the fixed progression modulo 4, Brun--Titchmarsh, the elementary divisor identity for Euler's totient, and a lattice count. There is no GRH, averaging conjecture, or probabilistic model.

## 1. Lower bound (prior polynomial window, with the fixed exceptional factors removed)

Fix any finite nonempty \(P\subset S\), let \(r=|P|\), and take the above constants, replacing \(\delta\) by \(\min(\delta,1/2)\) if needed. Set \(L=\log X\). Use all integral tuples
\[
J_p\le j_p\le J_p+\left\lfloor\frac{\delta L}{2r\log p}\right\rfloor,\qquad p\in P .
\]
For sufficiently large \(X\), their products satisfy \(D_{\mathbf j}\le X^\delta\) since \(\sum_{p\in P}J_p\log p\) is a fixed constant. There are \(\gg_P L^r\) tuples. Their sets of counted primes are pairwise disjoint: the tuple specifies the *exact* \(p\)-adic depths of \(n_q\). For each such prime,
\[
 h'_q\ge D_{\mathbf j}\prod_{p\in P}p^{-A_p}.
\]
Multiplying by the registered lower prime count, each tuple contributes at least \(c(\prod_{p\in P}p^{-A_p})X/\log X\) to the sum. Consequently
\[
\sum_{q\in\mathcal Q(X)}h'_q\gg_P X(\log X)^{r-1},
\qquad M(X)\gg_P(\log X)^r. \tag{3}
\]
For the second inequality use \(\#\mathcal Q(X)\sim X/(2\log X)\). The tuple floors, all cochain fields, and \(P\) are fixed before taking \(X\to\infty\).

## 2. Upper bound if the successful set is finite

Suppose \(S=\{p_1,\ldots,p_k\}\), \(k\ge1\). Put \(\mathcal M_S=\{\prod_{i=1}^k p_i^{a_i}:a_i\in\mathbf Z_{\ge0}\}\), including \(1\). The original support implication gives the pointwise bound
\[
h'_q\le \prod_{p\in S}p^{v_p(n_q)}
      =\sum_{\substack{m\mid n_q\\m\in\mathcal M_S}}\varphi(m).
\]
The equality is the divisor sum of \(\varphi\) on the \(S\)-part of \(n_q\). Every \(m\in\mathcal M_S\) is odd. The conditions \(q\equiv3\bmod4\) and \(m\mid(q-1)/2\) are exactly the single reduced progression
\[
q\equiv1+2m\pmod{4m}.
\]
Indeed \(q=1+2m a\) and \(a\) must be odd; \(1+2m\) is prime to \(4m\). Since \(m\le (q-1)/2<X/2\), summing the pointwise inequality gives
\[
 M(X)\le\frac{1}{\#\mathcal Q(X)}
 \sum_{\substack{m\in\mathcal M_S\\m\le X/2}}
       \varphi(m)\pi(X;4m,1+2m).\tag{4}
\]
The ordinary prime count on the right includes any excluded auxiliaries, which can only increase the upper bound.

For \(m\le X/(4e)\), Brun--Titchmarsh and \(\varphi(4m)=2\varphi(m)\) give
\[
\frac{\varphi(m)\pi(X;4m,1+2m)}{\#\mathcal Q(X)}
\ll\frac{L}{\log(X/(4m))}
\ll\frac{L}{1+L-\log m}.
\]
The last comparison holds because \(L-\log m\ge\log4+1\). For \(X/(4e)<m\le X/2\), the number of integers in this progression up to \(X\) is at most \(X/(4m)+1\); multiplication by \(\varphi(m)\le m\) is at most \(X/4+m\le3X/4\). Dividing by \(\#\mathcal Q(X)\) gives \(O(L)\), which is also \(O(L/(1+L-\log m))\) in this fixed-width range. Thus in the entire sum (4) we have the same upper bound, with an absolute constant for all sufficiently large \(X\). This last range is essential: no use of Brun--Titchmarsh with modulus exceeding the counting limit, and no false uniform \(1/\log X\) factor at the boundary.

For \(0\le j\le\lfloor L\rfloor\), group all \(m\) by \(j=\lfloor L-\log m\rfloor\). Each logarithmic bin of width 1 contains at most \(O_S((1+L)^{k-1})\) members of \(\mathcal M_S\): fix \(a_1,\ldots,a_{k-1}\), each in \([0,L/\log p_i]\), and the bin restricts \(a_k\log p_k\) to an interval of length 1. There are at most \(\lfloor1/\log p_k\rfloor+2\) integral choices for \(a_k\), including endpoints. This also works when \(k=1\), with one empty tuple of fixed exponents. The contribution of the bin is therefore at most \(O_S(L(1+L)^{k-1}/(1+j))\). Summing all bins in (4),
\[
 M(X)\ll_S L(1+L)^{k-1}
              \sum_{j=0}^{\lfloor L\rfloor}\frac1{1+j}
       \ll_S L^k(1+\log L).
\tag{5}
\]
For \(S=\varnothing\), the support implication directly gives \(h'_q=1\), not just a logarithmic upper bound. This proves the new finite-support upper estimate.

## 3. The single-limit exponent and its exact logical scope

For \(1\le k=|S|<\infty\), apply (3) with \(P=S\), and combine with (5) to obtain (2). Taking logarithms and dividing by \(\log L\) yields (1), since \(\log(1+\log L)=o(\log L)\). The empty case is immediate. If \(S\) is infinite, then for any fixed \(A>0\) we may first choose a finite \(P\subset S\) with \(|P|>A\), and then apply (3) for all sufficiently large \(X\). This gives \(M(X)/L^A\to\infty\). No uniformity in a varying set of study primes was assumed.

In particular the first original goal is equivalent, by (1), to super-polynomial-in-\(\log X\) growth of this *untruncated* actual mean. If the successful set is finite, the logarithmic growth exponent is exactly its cardinality outside the fixed exceptions. A single fixed successful \(p\) can give logarithmic growth and cannot by itself force infinitude. Neither (3) nor (5) provides any independent lower bound on the size of \(S\), and (1) is not a solution of the first goal. The second goal (one original curve having cofinite zero primary groups and all remaining primary groups finite) does not follow even from infinitude of \(S\).

## 4. Source and scope audit

This uses the already registered actual arithmetic comparison and polynomial-window lower estimate, not a replacement class or an independently chosen model of the orders. The proof of the new upper estimate (4)--(5) is self-contained modulo classical Brun--Titchmarsh and PNT in a fixed progression. Prior clipped, fractional, Abel and higher-depth results retain their own scope. No independent nonvanishing, successful new study prime, or fixed-curve cofinite theorem has been proved. Full repository-wide priority and independent designated-agent audits are incomplete. Both original goals remain OPEN.
