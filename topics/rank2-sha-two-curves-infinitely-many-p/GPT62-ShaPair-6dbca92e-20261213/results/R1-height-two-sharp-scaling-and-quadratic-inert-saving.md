# R1 — Height-two sharp ramified scaling and a quadratic denominator saving for the original normalized mixed Hankel minors

**Proved intermediate result, 2026-12-13.** We improve the inert-prime denominator certificate for the very same rational mixed minors of [a4c981e6 R1](../../GPT62-ShaPair-a4c981e6-20261213/results/R1-critical-height-mixed-normalized-Hankel.md). The gain is a strictly positive, explicitly convergent constant times the sum of the indices, with a uniform subquadratic error when the shifts are linear. This gain is unconditional, not a new Selmer-failure implication. We also give the exact sparse leading slope at each inert prime, which shows why a uniform further linear improvement of every entry cannot follow from the height-two formal coordinate alone.

## 1. A sharp integral coordinate at height two

Let $p$ be a sufficiently large inert good prime, outside the fixed set of the cited R1, and let $q=p^2$. Use the good integral formal group of $E_1:y^2=x^3-x$ over a finite unramified extension of $\mathbf Q_p$ containing the old marks. The formal parameter $t$ is normalized by $\ell'(0)=1$ for its invariant logarithm $\ell(t)$; the standard parameter $-x/y$ has this normalization for $dx/(2y)$. Write
$$ [p](t)=pt+\sum_{j\ge2}c_jt^j. $$
The reduction has height two (supersingularity of this CM curve at inert primes), so $c_j\in p\mathcal O$ for $2\le j<q$ and $c_q\in\mathcal O^\times$. For clarity, the height statement can also be seen from the CM invariant-vector-field argument of the cited R1: the Hasse invariant is zero since $[i]$ acts by $i$ and $i^p=-i$; an elliptic formal group in characteristic $p$ with zero Hasse invariant has height two. Equivalently the multiplication-by-$p$ map on a supersingular elliptic curve has inseparable degree $p^2$.

Adjoin $\varpi$ with $\varpi^{q-1}=p$ (Eisenstein), and normalize $v_p(p)=1$. We claim that
$$ F(U)=\varpi^{-1}\ell(\varpi U)\in\mathcal O[\varpi][[U]],\qquad
 F(U)\bmod\varpi=U+\overline{c_q}U^q. \tag{1} $$
Here $\mathcal O$ denotes the complete ring of integers before adjoining $\varpi$. Set $U_k=[p]^k(\varpi U)/(p^k\varpi)$. Starting with $U_0=U$, the recurrence is
$$ U_{k+1}-U_k=\sum_{j\ge2}c_j\varpi^{j-1}p^{k(j-1)-1}U_k^j. $$
For $k=0$ all coefficients of this difference are integral: for $j<q$ use $p\mid c_j$, while for $j\ge q$ use $(j-1)/(q-1)\ge1$. For $k\ge1$ the same bounds show that the difference is divisible by $p^k$. Thus every $U_k$ is integral and the coefficientwise limit exists in the complete ring. It is $F$: use $\ell([p]^k(t))=p^k\ell(t)$ and, for each fixed degree, compare $\ell([p]^k(\varpi U))/(p^k\varpi)$ with $U_k$; the higher terms have factors $p^{k(j-1)}$ and tend to zero. Reduction of $U_1$ leaves precisely the term of degree $q$ as well as $U$, and all later differences reduce to zero. This proves (1).

Let $\exp_E$ be the formal inverse of $\ell$. Since the linear coefficient of $F$ is one, its inverse
$$ G(U)=\varpi^{-1}\exp_E(\varpi U) $$
is integral by coefficient recursion. In characteristic $p$, the inverse of $U+\bar c_q U^q$ is the additive series
$$ \bar G(U)=\sum_{a\ge0}g_aU^{q^a},\qquad
 g_0=1,\quad g_a=-\bar c_q\,g_{a-1}^q. \tag{2} $$
Indeed substitution gives the identity coefficient by coefficient. All $g_a$ are nonzero.

## 2. Actual normalized Robert coefficients and the frontier

Use exactly the signed function $f_d$ of [053b R6, (1)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), $d=137,219$, not the sigma section of 053b R634. Its old divisor is prime to the good prime and the marked translates avoid the pole at the identity, so its formal germ is integral, just as in a4c981e6 R1 §2. Subtract its constant term, which does not affect any positive-index coefficient. It is even in the invariant coordinate, so in the formal parameter it has order at least two. The coefficient of order two is nonzero in characteristic zero by 053b R6 (1) at $n=3$ and the absolutely convergent nonzero Euler product (or the actual pole formula of a4c981e6 R1 §3). Enlarge the fixed excluded set $S$ by the finitely many primes dividing this leading coefficient or its denominator. Then
$$ f_d(t)-f_d(0)=u_{d,2}t^2+O(t^3),\qquad u_{d,2}\in\mathcal O^\times. $$
Equation (1) gives the exact integral scaled expression
$$ \varpi^{-2}(f_d(\exp_E(\varpi U))-f_d(0))
   \in\mathcal O[\varpi][[U]],\qquad
 \bmod\varpi=\bar u_{d,2}\left(\sum_{a\ge0}g_aU^{q^a}\right)^2. \tag{3} $$
Only the leading term of the original integral germ survives in this reduction; no new auxiliary Selmer group or different marked function enters.

With the same rational coefficients as a4c981e6 R1,
$$ b_{d,n/2}=\frac{d^{-n-1}D^n f_d(O)}{A_d i^{n/2}n!},\qquad A_d=\bar\lambda\sqrt d,\qquad n>0\ \text{even}, $$
all extra scalar factors are units at these good primes. Hence
$$ v_p(b_{d,n/2})\ge -\left\lfloor\frac{n-2}{p^2-1}\right\rfloor. \tag{4} $$
This follows from integrality of the coefficient of $U^n$ in (3) and integer-valued valuation on the original rational coefficient. It is also valid without the leading-coefficient unit assumption, provided the germ is integral and of order at least two.

Moreover when $n\equiv2\pmod{q-1}$, equality in (4) occurs **if and only if** $n=q^a+q^b$ for nonnegative integers $a,b$. The square in (3) has exactly this support: the unordered pair is unique by base-$q$ expansion (since $q>2$), and the coefficient is $g_a^2$ or $2g_ag_b$, nonzero since $p$ is odd. When the pair does not exist the coefficient in (3) is in the maximal ideal; the unramified valuation of the unscaled coefficient is an integer, so in this congruence class the valuation is at least one greater than the bound (4). For a pair that exists, the coefficient is a unit, giving equality exactly. For other congruence classes (4) is the asserted bound, not an equality claim. In particular the slope $1/(p^2-1)$ is sharp for both original rows at each fixed good inert prime, along infinitely many positive indices. This is a statement about moments, not successful study primes. The earlier height-two estimate for the native difference-tower denominators (5a31e8f2 R1) is a different operator; the height-two coordinate in 053b R634 §3 is used for a sigma section with an additional exponential. The assertion here concerns the factorial-normalized meromorphic Robert rows themselves.

## 3. The same mixed determinant: a strict quadratic gain in the common denominator

Retain the notation of a4c981e6 R1, with $n_{ij}=2(m+r_i+k_j)$, $2T=\sum_i n_{i,\sigma(i)}$ independent of $\sigma$, $L=\max n_{ij}$, $m\ge1$, and determinant $\Delta$ of the actual rational $b_{d_j,n_{ij}/2}$. In the original proof the inert clearing exponent was
$$ E_p^{\rm old}=\max_\sigma\sum_i A_p(n_{i,\sigma(i)}),\qquad
 A_p(n)=v_p(n!)-\lfloor n/p\rfloor=\sum_{a\ge2}\lfloor n/p^a\rfloor. $$
This remains valid by the invariant derivation argument there. Combining it with (4) yields the improved certificate
$$
 E_p^{\rm new}=\max_\sigma\sum_i \min\left\{ A_p(n_{i,\sigma(i)}),
               \left\lfloor\frac{n_{i,\sigma(i)}-2}{p^2-1}\right\rfloor\right\}. \tag{5}
$$
All indices are at least two. Both certificates are nonnegative integers. The determinant expansion gives $v_p(\Delta)\ge-E_p^{\rm new}$; we are not assuming the maximum-term bound is attained by the determinant. Use the *same* split and fixed-place clearing exponents in both global products, with $S$ as enlarged above (apply the original fixed-place bounds to this same enlarged $S$). Write $Q_{\rm old}$ and $Q_{\rm new}$ for the products of these clearing prime powers. Then $Q_{\rm new}\Delta$ is an integer, and $Q_{\rm new}\mid Q_{\rm old}$.

Define the strictly positive finite constant
$$ c_S=\sum_{\substack{p\equiv3\pmod4\\p\notin S}}\frac{\log p}{p(p^2-1)}. $$
We prove the uniform asymptotic
$$ \log(Q_{\rm old}/Q_{\rm new})=2T c_S+O(N\sqrt L). \tag{6} $$
For $p\le\sqrt L$ the elementary floor error in the sum over $a\ge2$ and its geometric tail give, uniformly for $2\le n\le L$,
$$ A_p(n)=\frac n{p(p-1)}+O(1+\log L/\log p). $$
The other bound in (5) is $n/(p^2-1)+O(1)$. Since $1/[p(p-1)]>1/(p^2-1)$, their minimum differs from $n/(p^2-1)$ by $O(1+\log L/\log p)$, uniformly in the entry. Every permutation has the same sum $2T$; hence each maximum has the corresponding main term and error $O(N(1+\log L/\log p))$, independent of the maximizing permutations. Subtracting gives the main term $2T/(p(p^2-1))$ at each such prime, with that same error. Summing the errors times $\log p$ costs $O(N\sqrt L)$ by $\vartheta(x)\ll x$, $\pi(x)\ll x/\log x$ (with bounded $L$ absorbed into the constant). At $p>\sqrt L$ the old exponent vanishes, so the new one also vanishes. Extending the convergent sum to infinity adds at most $O(T/L)=O(N)$ by partial summation and $2T\le NL$. This proves (6).

In particular for every bounded-shift nonzero minor of a4c981e6 R1 §4 with $m=N$, one has $T\asymp N^2$ and $L=O(N)$. The old clearing integer is divided by a factor of logarithmic size
$$ 2T c_S+O(N^{3/2}), $$
a strictly positive quadratic improvement on the same nonzero integer. Archimedean estimates do not change because the matrix has not changed. Formula (6) uses just good inert primes and the elementary formal group; it is independent of the ordinary depth-two/four entrywise correction of a4c981e6 R2, whose saving is subquadratic. The sharper leading coefficient in (6) is a savings relative to the old certificate, not a claim of additional valuation on a determinant that was already cleared by another sharper method. It does not double-count inert places or fixed conductor factors.

## 4. Remaining target and limitations

The residual upper bound $\log|Q_{\rm new}\Delta|=O(N^2)$ still has an uncontrolled constant. The gain (6) holds without simultaneous usual infinitude, so it does not prove any new successful research prime. The frontier formula (3) cannot on its own be turned into a failure-specific gain: it gives the same sparse pattern under success and under failure, and it is a scaled local coefficient statement, not an assertion that any prescribed global minor has vanishing leading determinant. The original complete trivial-tame/central condition must still force an additional global constraint on the same selected minor (or a different genuine original global object). Both G1 and G2 remain open. No external unreviewed paper or numerical assumption is used in the proof.
