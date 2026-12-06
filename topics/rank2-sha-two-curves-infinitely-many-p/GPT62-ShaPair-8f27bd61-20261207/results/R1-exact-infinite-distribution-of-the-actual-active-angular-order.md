# R1 — Exact infinite-prime distribution of the original active angular order

**Proved from the registered, direction-corrected R129 scalar and full-depth marked Galois image/independence.** This supplies the infinite tail missing in 4a01fa5c. It does not prove the full Brandt–Miller equality or either Sha objective.

## Actual local law

Use the fixed old completely split plus family, actual angular class \(B_Q=\mathcal B_{\mathrm{Im},Q}\in\mathbf F_Q^\times/\mu_4\), actual \(Z_Q\), old sign \(\eta(v_Q)\) and \(N_Q=\#E_{137}(\mathbf F_Q)\). Remove the finite study-prime exceptions of corrected R129 and ea01c4b6; write \(\mathcal P\) for the remaining study primes. At \(Q\) call \(p\in\mathcal P\) active if \(p\mid Q-1,\ p\nmid N_Q\) and the registered scalar comparison applies. At each fixed \(p\) finitely many auxiliary exceptions are harmless for density. Write \(h=v_p(Q-1)\). The actual relation is
\[
 j_{Q,h}(B_Q)=c_p\eta(v_Q)j_{Q,h}(Z_Q)\pmod{p^h}.
\]
Here \(c_p\in\mathbf Z_p\) is the actual unique scalar of the split and inert supplements of R129, corrected in e69abd5d; no nonvanishing assumption is made.

Let \(n_B(Q)\) be the order of the product of the active study-primary parts of \(B_Q\). Let \(n_\epsilon(Q)\), for \(\epsilon=\pm1\), be the order of the product of the active study-primary parts of \(B_Q^4Z_Q^{-\epsilon\eta(v_Q)}\in\mathbf F_Q^\times\). In each case inactive and excluded primary components are discarded, not asserted to vanish. These orders divide \(Q-1\). Put \(n=n_B,\ a_p=c_p\), or \(n=n_\epsilon,\ a_p=4c_p-\epsilon\), respectively; \(k_p=v_p(a_p)\), allowing infinity. Define \(m_p=p-1\) for split \(p\), \(m_p=p+1\) for inert \(p\), and
\[
 b_p(k)=\frac{m_p-1}{m_p}\frac{p^{1-k}}{p^2-1},\qquad b_p(\infty)=0.
\]
At an active prime of depth \(h\), the order of the \(p\)-component exceeds \(p^r\), \(r\ge0\), exactly when \(h>r\) and \(a_pj_{Q,h}(Z_Q)\ne0\bmod p^{h-r}\). All study primes are odd, so the \(\mu_4\) quotient does not change this order. On the nonsingular Cartan the actual marked cofactor is uniform modulo \(p^h\) by ea01c4b6. Determinant depth \(h\ge1\) has probability \(p^{-h}\); the nonsingular fraction is \((m_p-1)/m_p\). Conditional on that depth and fraction, the probability of the indicated nonzero residue is \(1-p^{-(h-k_p-r)}\) if \(h>k_p+r\), zero otherwise. Summing the geometric series yields
\[
 d\{v_p(n)>r\}=b_p(k_p+r).                                      \tag{1}
\]
Here \(d\) denotes relative natural density in the fixed old plus family as in 4a01fa5c. To justify the all-depth limit first truncate at depth \(A\); the omitted determinant event has density \(1/((p-1)p^{A-1})\). For every fixed finite set of study primes the corresponding events are independent at fixed depths by the registered full-depth disjointness theorem; letting the depths tend to infinity incurs only the sum of finitely many such errors. Thus (1) gives independent finite-dimensional distributions, without invoking an infinite Chebotarev theorem.

## Arithmetic tail, including large prime factors

For any set \(U\) of rational primes such that \(\sum_{p\in U}1/p<\infty\), we claim
\[
 \lim_{Y\to\infty}\limsup_{X\to\infty}\frac1{\pi(X)}
 \#\{Q\le X:Q\text{ prime},\ 
 (\exists p>Y,\ p\in U,\ p\mid Q-1)
 \text{ or }(\exists p>Y,\ p^2\mid Q-1)\}=0.                       \tag{2}
\]
This is a real shifted-prime tail, with no restriction \(p\le X^\delta\). Use the established shifted-prime Erdős–Wintner sufficiency and characteristic-function formula for any nonzero shift (G. Tenenbaum, *A note on the distribution of some additive functions*, Proc. Steklov Inst. Math. 276 (2012), p. 257, formulas (1),(3), https://tenenb.perso.math.cnrs.fr/PPP/note-distr-add.pdf; see also I. Kátai, Compositio Math. 19 (1968), 278–289, Theorems 1–2, https://www.numdam.org/item/CM_1968__19_4_278_0/, which explicitly treats shift +1). The cited 2012 published text covers the required shift -1; the first pages of both originals were checked.

Define a nonnegative additive function \(f_Y\), for \(Y>2\), by \(f_Y(p^\nu)=1\) when \(p>Y\) and either \(p\in U,\nu\ge1\) or \(p\notin U,\nu\ge2\), and zero otherwise. The three series in the sufficiency theorem converge since \(f_Y(p)\) is a 0/1 indicator supported on a set of summable reciprocals. On primes shifted by -1, the local law of valuation \(\nu\) is probability \(1-1/(p-1)\) at zero, and \(p^{-\nu}\) at each \(\nu\ge1\). The limiting characteristic function is consequently the product of Bernoulli characteristic functions with parameters \(q_p=1/(p-1)\) for \(p>Y,\ p\in U\), and \(q_p=1/(p(p-1))\) for \(p>Y,\ p\notin U\); all other parameters are zero. Their sum converges, so the independent Bernoulli sum is almost surely finite and realizes that law. Weak convergence at \(1/2\) gives the exact density of \(f_Y(Q-1)=0\), namely \(\prod_p(1-q_p)\). The complementary density is bounded by
\[
 \sum_{p>Y,\ p\in U}\frac1{p-1}+\sum_{p>Y}\frac1{p(p-1)}\to0.
\]
This proves (2). The fixed old plus family has positive density; restricting to it divides an upper bound by at most a fixed constant. Counting degree-one places instead of rational primes adds at most the fixed field degree to the numerator bound. Thus (2) also holds relatively, with the original marking. There is no need for a shifted-prime distribution theorem conditioned on a Galois coset.

## Exact infinite-order law

For every positive integer \(M\), the exact relative natural density is
\[
 \boxed{d\{Q:n(Q)\mid M\}
      =\prod_{p\in\mathcal P}\bigl(1-b_p(k_p+v_p(M))\bigr).}        \tag{3}
\]
The same relative Dirichlet density follows by partial summation. To prove (3), let \(U=\{p:k_p=0\}\). If its reciprocal sum diverges, the product vanishes: removing the finitely many divisors of \(M\) leaves a divergent sum of \(b_p(0)\asymp1/p\). The finite-window upper bound then forces upper density zero. Otherwise take \(Y\) beyond the prime divisors of \(M\). A nonzero active order at a prime \(p>Y\) in \(U\) requires \(p\mid Q-1\); outside \(U\) it requires \(p^2\mid Q-1\), since the actual scalar vanishes at depth one. All omitted failures are therefore contained in (2). Squeeze the full event between the finite-window event and that event minus the tail, then let \(Y\to\infty\). This gives (3), not merely an upper bound.

In the convergent case there is an actual tight probability distribution on positive integer orders. Choose independent \(V_p\ge0\) with \(\Pr(V_p>r)=b_p(k_p+r)\); these define laws by monotonicity and the limit zero. The sum of \(\Pr(V_p>0)\) converges (outside \(U\) it is \(O(p^{-2})\)), hence only finitely many \(V_p\) are nonzero almost surely. The finite integer \(\prod p^{V_p}\) has precisely (3) as its divisibility law. Ordinary finite Möbius inversion now gives
\[
 d\{Q:n(Q)=M\}=\sum_{d\mid M}\mu(M/d)
       \prod_{p\in\mathcal P}(1-b_p(k_p+v_p(d))).
\]
This law has total mass one. In the divergent case \(\omega(n(Q))\) tends to infinity in relative density: for a finite window the number of nonzero valuations is a sum of independent Bernoulli variables of probabilities \(b_p(k_p)\), with variance at most its mean. Letting the window grow makes the mean diverge. Chebyshev's inequality bounds the density of \(\omega(n)\le L\) by a quantity tending to zero for any fixed \(L\). No uniform finite-X independence is assumed.

## Consequences and exact boundary

For \(n_\epsilon\), (3) with \(M=1\) gives the exact natural density of passing every active comparison test, \(P_\epsilon=\prod_p(1-b_p(v_p(4c_p-\epsilon)))\), whether positive or zero. The two-sign intersection has density zero: at each active odd prime, subtracting the two comparison congruences forces the original \(Z_Q\) logarithm to vanish. The finite-window upper product \(\prod_p(1-b_p(0))\) tends to zero. Thus passing all active tests with a freely chosen sign has density exactly \(P_++P_-\) (at most one is positive). This closes the infinite-active-tail gap of 4a01fa5c. It is not the density of the full equality, since singular and excluded primary parts remain untested.

For the original \(n_B\), divergent reciprocal sum of actual unit scalars implies \(\omega(n_B)\to\infty\) in density, hence the first Sha objective by R129. Convergent reciprocal sum implies tightness, NOT failure of the objective: infinitely many nonzero nonunit scalars or a harmonically thin infinite set of units still suffice. Indeed each finite subset of nonzero scalar primes has a positive-density simultaneous nontrivial-order event by (1). We still have to prove that the actual nonzero set has unbounded cardinality (or supply the other curve's genuine cross-prime witness). Neither objective is completed; no new successful study prime is certified. R129 and ea01c4b6 are registered inputs, not independently re-proved in full.
