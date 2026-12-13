# R2 — Subquadratic gain from entrywise original depths and exact large-prime carry determinant

**Proved intermediate result (2026-12-13).** In the actual bounded-shift, consecutive-row normalized mixed Hankel matrices of [R1](R1-critical-height-mixed-normalized-Hankel.md), the optimized common denominator improves by only $O(N^{3/2})$ in log size from *all* the known trivial-tame entrywise depth bounds, even under simultaneous usual infinitude. This is smaller than the critical $O(N^2)$ residual height budget in R1. The proof uses the maximum factorial-denominator assignment, not the rowwise minimum or a naive sum over all pairs. A precise large-prime leading carry polynomial is also identified. This does not exclude further genuine determinant cancellation or prove any new successful prime.

## 1. The original entrywise input and optimized denominator

Keep exactly the coefficients $b_{d,n}$, the consecutive rows $0\le i<N$, start $m\ge1$, arbitrary nonnegative column shifts $k_j$ and colors $d_j=137,219$ of R1. For clarity put $n_{ij}=2(m+i+k_j)$ and $L=\max_{ij}n_{ij}=2(m+N-1+\max_j k_j)$. Assume $m,\max k_j\ll N$ only when drawing the final asymptotic conclusion. No requirement that the shifts be distinct across colors is needed.

At good ordinary split primes $p\notin S$, the original integral measure and actual trivial tame order input are precisely [4f18c7e2 R1, §§1–2](../../GPT62-ShaPair-4f18c7e2-20261213/results/R1-all-tame-shifted-divided-differences.md), from [93e R32](../../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md). They give the following entrywise bound after the exact rational normalization of R1:
$$
 v_p(b_{d,n/2})\ \ge\ -v_p(n!)+s(1+v_p(n)){\bf1}_{p-1\mid n}, \qquad n>0\ {\rm even}.       \tag{1}
$$
Here $s=2$ always, and $s=4$ if the original usual primary groups of both curves are infinite. Indeed the unit Mellin transform at a trivial weight has valuation at least $s\,v_p((1+p)^n-1)=s(1+v_p(n))$; the nonunit moment remainder has valuation at least $n$. For a positive multiple $n$ of $p-1$ and $p\ge5$, writing $a=v_p(n)$ gives $n\ge(p-1)p^a\ge4(a+1)$, so the nonunit remainder pays this entire bound for $s\le4$. The conductor and rational-normalizing scalars are units outside the fixed set; no depth in any other tame branch is asserted.

For a split prime define the maximum-term denominator certificate
$$
 B_p(s)=\max\left(0,\max_{\sigma\in S_N}
 \sum_{i=0}^{N-1}\left[
 v_p(n_{i,\sigma(i)}!)-s(1+v_p(n_{i,\sigma(i)})){\bf1}_{p-1\mid n_{i,\sigma(i)}}\right]\right).
 \tag{2}
$$
Then $v_p(\Delta)\ge-B_p(s)$ by the determinant expansion and ultrametric inequality. With $s=0$ this is the actual split-prime clearing exponent of R1. With $s=4$ outside the finite success set it is an improved clearing exponent under failure of G1. We keep the same inert and fixed-place exponents as R1. One can also allow a different $s$ for each curve or prime, provided $0\le s\le4$ and (1) holds at the chosen values; the upper bound below remains valid.

The new quantitative result is
$$
 0\le \sum_{p\ {\rm good\ split}}\big(B_p(0)-B_p(s)\big)\log p
       =O\!\left(N\sqrt L+L\log(L+2)\right).                    \tag{3}
$$
In particular the total gain in log common denominator from passing all entrywise original depth bounds from 0 to 4 is $O_C(N^{3/2})=o(N^2)$ for $L\le C N$. The gain from 2 to 4 is bounded by the same quantity. These are assertions about the best maximum-term certificate (2), not upper bounds on the actual determinant valuation.

## 2. Large primes: a carry matching lemma

Fix $p>2\sqrt L$ (and $p\ge5$). For $p>L$ the two denominator exponents are already zero, so suppose $p\le L$. Since $L<p^2$, Legendre's formula reduces to $v_p(n!)=\lfloor n/p\rfloor$ for every matrix entry. Write
$$
 2i=p a_i'+a_i,\qquad 2(m+k_j)=p b_j'+b_j,
 \qquad 0\le a_i,b_j<p .
$$
Put $c_{ij}={\bf1}_{a_i+b_j\ge p}$. Then
$$
 \lfloor n_{ij}/p\rfloor=a_i'+b_j'+c_{ij}.
$$
A permutation maximizing the uncorrected sum in (2) therefore maximizes the number of carry edges $c_{ij}=1$. Fix any maximizing permutation. The carry edges it uses form a maximum-cardinality matching in the bipartite graph of all carry edges: otherwise extend a larger carry matching to a permutation in the complete bipartite graph, contradicting maximality. Denote the row and column sets not covered by its carry matching by $I_0,J_0$. Every pair in $I_0\times J_0$ is noncarry, since a carry edge there could be added. In particular, if these sets are nonempty and
$$ a_*=\max_{i\in I_0}a_i,\qquad b_*=\max_{j\in J_0}b_j,$$
then $a_*+b_*\le p-1$.

Let $R=\lfloor L/(p-1)\rfloor<p$ (the strict inequality follows from $p>2\sqrt L$). If the weight of a selected edge is trivial tame, $n_{ij}=\ell(p-1)$ with $1\le\ell\le R$, then $n_{ij}\bmod p=p-\ell\ge p-R$ and $v_p(n_{ij})=0$.

* For a carry edge with this property, $a_i+b_j\ge2p-R$, so $a_i\ge p-R+1$.
* For a noncarry edge with this property, $a_i+b_j\ge p-R$ and $b_j\le b_*$, hence $a_i\ge p-R-b_*\ge a_*+1-R$.

In the first case at most $R$ different row residue values can occur, and in the second at most $R$ different row residue values can occur (restricted to the unmatched row set). Each residue $a_i=2i\bmod p$ occurs among the consecutive $N$ rows at most $\lceil N/p\rceil$ times, because 2 is invertible modulo $p$. Thus **any** maximum-factorial assignment at a large prime uses at most $2R\lceil N/p\rceil$ trivial-tame entries. This argument makes no assumption on the distribution of the column residues, and works for every mixed minor constructed by the zero estimate of R1.

The original penalty in (2) is at most 4 on each such entry and zero on all others. Evaluating the corrected maximum at this same maximizing permutation, and retaining the nonnegative clipping in (2), proves
$$
 0\le B_p(0)-B_p(s)\le 8\lfloor L/(p-1)\rfloor\lceil N/p\rceil
 \qquad(p>2\sqrt L).                                           \tag{4}
$$
The important point is that the optimizing assignment cannot contain a macroscopic proportion of trivial-tame entries at these large primes. Merely counting all entries in the matrix does not prove this.

## 3. Sum over all primes

For $p\le2\sqrt L$ the difference in (2) is bounded by the correction on any one maximizing permutation, at most $4N(1+\log L/\log p)$. Summing with weight $\log p$ costs $O(N\sqrt L)$ by the classical Chebyshev bounds for $\vartheta(x)$ and $\pi(x)$ (adjust the absolute constant for bounded $L$). At the larger primes up to $L$, (4) gives
$$
 \sum_{2\sqrt L<p\le L}\big(B_p(0)-B_p(s)\big)\log p
 \ll L N\sum_{p>2\sqrt L}\frac{\log p}{p^2}
       +L\sum_{p\le L}\frac{\log p}{p}
 = O(N\sqrt L+L\log(L+2)).
$$
The tail estimate and second sum follow by partial summation from Chebyshev. Restricting to good split primes can only decrease these upper bounds. This proves (3); for $L=O(N)$ the second term is also $O(N^{3/2})$.

In particular one cannot obtain a superquadratic gain, or change the coefficient of a putative $N^2$ second-order asymptotic by a nonzero constant, merely by adding (1) to the optimized factorial denominator certificate. A sharper residual height of smaller order, or *additional* determinant cancellation, could still make these entrywise bounds useful. We do not assert that the actual log numerator is asymptotic to a positive constant times $N^2$.

## 4. The exact local carry determinant for further arithmetic

The same decomposition yields a concrete actual residual to study, rather than another model. At a good split prime $p>2\sqrt L$, let $M_p$ be the maximum number of carry edges in a permutation, so
$$ B_p(0)=\sum_i a_i'+\sum_j b_j'+M_p.$$
Define integral entries
$$
 X_{ij}=p^{a_i'+b_j'+c_{ij}}\, b_{d_j,n_{ij}/2}.
$$
Let $X^{(0)}$ have entry $X_{ij}$ on noncarry edges and zero on carry edges, and $X^{(1)}$ the complementary matrix. Put
$$ F_p(Z)=\det(X^{(0)}+Z X^{(1)})=\sum_{\ell=0}^{M_p}F_{p,\ell}Z^\ell.$$
Its degree is at most $M_p$, by maximality of the carry count. The exact determinant expansion gives in $\mathbb Q_p$
$$
 p^{B_p(0)}\Delta=\sum_{\ell=0}^{M_p}p^{M_p-\ell}F_{p,\ell},
 \qquad
 p^{B_p(0)}\Delta\bmod p=F_{p,M_p}\bmod p.                     \tag{5}
$$
Every entry is from one of the two original rational moment rows; no reference normalization or projection is changed. The equality follows by extracting $p^{-a_i'}$ from each row, $p^{-b_j'}$ from each column, and observing that the remaining determinant terms with exactly $\ell$ carry edges carry denominator $p^\ell$.

For an explicit evaluation of the entries in (5), put $n=n_{ij}=pA+B$, $0\le B<p$, $A=a_i'+b_j'+c_{ij}<p$. Wilson's theorem and the multiples of $p$ in the factorial give the exact congruence of units
$$
 p^{-A} n!\equiv (-1)^A A!\,B!\pmod p.
$$
Consequently
$$
 X_{ij}\equiv
 \frac{d_j^{-n-1}D^n f_{d_j}(O)}{A_{d_j}i^{n/2}(-1)^A A!\,B!}\pmod p
$$
at the original selected place (and its value is the rational entry modulo $p$). If $D^p=\gamma D$ in the reduction, as in the invariant-vector-field proof of R1, then writing $n=q(p-1)+r$ with $1\le r\le p-1$ gives $D^n=\gamma^q D^r$ in characteristic $p$. This is obtained by repeatedly replacing $D^p$ with $\gamma D$; the invariant scalar is constant. Thus (5) genuinely uses all the original tame residues, plus factorial units and carry weights. The original trivial tame entries of $X$ are already zero modulo $p^2$ by (1) at depth 2; simultaneous usual infinitude makes them zero modulo $p^4$. Nontrivial entries are not subject to that conclusion. To exploit depth 4, cancellations in the actual carry coefficient polynomial and its higher digits must be established, not just the same zero pattern modulo $p$.

The combination of R1 and (3)–(5) narrows the concrete net-budget problem: use the simultaneous failure assumption to force a new collective determinant valuation, or get a sufficiently sharp smaller residual height. The original s=4 input alone as an entrywise correction yields only the subquadratic saving above. G1 and G2 remain open. No new successful study prime, no auxiliary Selmer replacement, and no conditional result asserted as completion.
