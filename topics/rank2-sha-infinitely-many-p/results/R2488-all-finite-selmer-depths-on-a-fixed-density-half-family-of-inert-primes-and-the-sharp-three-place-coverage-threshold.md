# R2488 — All finite Selmer depths on a fixed density-half family of inert primes and the sharp three-place coverage threshold

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-finite-selmer-depths-on-a-fixed-density-half-family-of-inert-primes-and-the-sharp-three-place-coverage-threshold.md)。以下保留全部证明正文。

# All finite Selmer depths on a fixed density-half family of inert primes and the sharp three-place coverage threshold

Let $E_1=G_{137}$, $E_2=G_{219}$ be the two rank-two Gaussian curves, and $K=\mathbf Q(i)$. The auxiliary primes in this note are uniform samples from the single fixed rational progression $\ell\equiv3\bmod4$, omitting finitely many bad primes. No division-field splitting or Mordell–Weil Kummer condition is imposed. The cutoffs below count auxiliary primes sampled, not their numerical size.

For a study prime $p$ and a depth $m\ge0$ use the genuine finite image
$$
    S_{i,m}=\operatorname{im}\bigl(\operatorname{Sel}_{p^{m+1}}(E_i/\mathbf Q)
                                  \longrightarrow\operatorname{Sel}_p(E_i/\mathbf Q)\bigr).
$$
With $W_i=E_i(\mathbf Q)/pE_i(\mathbf Q)$ the decreasing flag $S_{i,m}/W_i$ has dimension $h_{i,m}$, where
$$
 h_{i,m}=\operatorname{corank}_{\mathbf Z_p}A_i+\#\{j:e_j>m\},
 \qquad A_i=\Sha(E_i/\mathbf Q)[p^\infty],
$$
and $p^{e_j}$ are the elementary divisors of its finite quotient by the divisible subgroup. Every positive dimension is at least two by parity and the alternating Cassels–Tate pairing, as proved in [R2484](../notes/2026-12-12-two-auxiliary-primes-test-every-finite-selmer-depth-of-both-original-curves-without-killing-any-rational-points.md). Vanishing of $h_{i,m}$ is exactly equality $A_i[p^{m+1}]=A_i[p^m]$. The existence of such an $m$ is equivalent to finiteness of this entire usual primary.

Fix any finite window $\mathcal P$ of sufficiently large primes, and choose $N_p\ge3$ for each of them. Sample an ordered tuple of $\max N_p$ auxiliary primes from the fixed progression. For a given $p$ take the first three among the first $N_p$ satisfying $\ell\equiv-1\bmod p$. If there are fewer than three, declare this study prime inconclusive. At the three selected places restrict the reduction of each $z\in S_{i,m}$ to the quadratic residue fields $\mathbf F_{\ell^2}$. Mark the curve at depth $m$ if for every such $z$ **one point in the full group $E_i(K)$** agrees with $z$ modulo $p$ at all three places. The point may vary with $z$. All embeddings of $K$ yield the same test.

Put
$$
       f_{p,N}=\sum_{j=0}^2 {N\choose j}
             \left(\frac1{p-1}\right)^j
             \left(1-\frac1{p-1}\right)^{N-j}.
$$
The relative density that every study prime is conclusive and every mark correctly classifies the plateau on *both* curves at *every* depth is at least
$$
              \prod_{p\in\mathcal P}(1-f_{p,N_p})(1-2p^{-2}).
$$
Densities are joint natural densities of prime tuples, with independent entries up to a common real bound tending to infinity. The statement also holds for iterated prime densities. The number of study primes and auxiliary tuple length are finite in each assertion.

In particular take
$$
               N_p=\left\lfloor(p-1)(\log p+c\log\log p)\right\rfloor .
$$
For any fixed $c>2$ the lower bound tends uniformly to one on all finite windows in the tail; all sufficiently large study primes through $X$ can use the same tuple with $O(X\log X)$ entries. The coefficient $2$ in this cutoff is sharp for the independent sampling experiment: for $c\le2$ the relative probability that even the supply of three places exists for every sufficiently large $p\le X$ tends to zero as $X\to\infty$. It does not bound how few specially chosen primes with externally prescribed congruences could suffice.

## Inert reduction and the trace of a single global point

At any good $\ell\equiv3\bmod4$ the Frobenius trace on each Gaussian curve is zero. This also follows by pairing the abscissae $x$ and $-x$ in the character sum for $y^2=x^3-n^2x$, since $-1$ is a nonsquare. When $p\mid\ell+1$ and $p$ is odd, Frobenius on $E_i[p]$ consequently has the two distinct eigenvalues $1,-1$. Its unramified cohomology quotient is one-dimensional and identifies through the finite-field Kummer map with $E_i(\mathbf F_\ell)/p$. Restricting to $\mathbf F_{\ell^2}$ is injective since the extension degree is two.

In fact for any finite list of inert primes, the reductions of a list of rational local classes are simultaneously represented over the quadratic residue fields by one point of $E_i(K)$ if and only if they are represented over the rational residue fields by one point of $E_i(\mathbf Q)$. If $U$ is a quadratic point representing them, conjugation at the unique prime above each $\ell$ fixes each original rational class. Hence $U+\bar U$ is a rational point representing twice each restricted class. Restriction injectivity and multiplication by an integer inverse of two modulo $p$ give a single actual rational representative. The converse is restriction. In particular the true comparison subspace in the three rational one-dimensional targets has dimension at most two. There are no sign configurations or unknown indices of quadratic point subgroups in this argument. One may alternatively restrict to the fixed family where $\ell$ is inert in $K,D_1,D_2$, for $D_1=\mathbf Q(\sqrt{685})$ and $D_2=\mathbf Q(\sqrt{1095})$. It has density $1/8$, and the very same conclusions then hold on replacing $K$ by $D_i$ in the respective point tests. The three quadratic characters are independent by their distinct ramified primes.

## Distributions in the progression

Away from the conductors, the cyclotomic determinants at different study primes are independent uniform elements of $\prod_{p\in\mathcal P}\mathbf F_p^\times$ on the fixed auxiliary progression. This is the Chinese remainder theorem and the distribution of primes in reduced residue classes. The stronger fixed family in the previous paragraph imposes only a condition of fixed conductor and has the same independence after the finitely many excluded primes are omitted. Thus for each $p$ the supply count in its assigned prefix is binomial with success probability $1/(p-1)$. These counts are independent even with different prefix lengths, since the cross-prime determinant arrays are independent.

Now additionally condition on the joint linear Frobenius conjugacy data at all entries (one can first mark representatives upstairs). The translation surjectivity for all residual first Selmer spaces in R2484 still gives uniform evaluations on each active unramified quotient. Indeed, on a coset above a given linear Frobenius $\sigma$, changing the lift adds a full arbitrary evaluation in the residual module, and projection to $V/(\sigma-1)V$ is onto. The quotient kills all coboundary changes, so the original evaluation varies as a linear map on the marked class module. This works for each of the separate twist modules before taking its individual quotient. Independence across the two originals follows from the two independent quadratic twist characters exactly as in R2484 on the auxiliary joint linear field. Imposing the determinant conditions merely chooses some of its cosets. Alternatively a union bound for the two curves suffices here. Across the study primes the translation modules have different prime characteristics and are independent once the linear data are specified.

At the selected three entries for one $p$, condition also on the evaluations of the original rational Mordell–Weil points. The image of $W_i$ spans a subspace of dimension at most two in $\mathbf F_p^3$. A complement to $W_i$ in $\operatorname{Sel}_p$ has independent uniform evaluations in this three-dimensional joint target. If a positive-dimensional finite lift space is falsely marked, the smallest positive-dimensional member of the entire flag is marked; it has quotient dimension at least two. The conditional probability of that event is at most $p^{-2}$ for one curve. The bound holds on every conditioned supply configuration. Multiplication over the study primes and a union over the two original curves give the claimed product. This also proves invariance under the initial choice of representatives of the linear Frobenius conjugacy data.

With just two such inert entries the rank-two rational point images fill the two-dimensional joint target with probability $(1-p^{-1})(1-p^{-2})$. On that event all finite classes pass. Thus the third entry provides the first uniformly positive codimension when the point coordinates are unrestricted on this progression. More generally using $k\ge3$ hits instead of three gives codimension at least $k-2$ and probability of any wrong mark at most $2p^{-2(k-2)}$ provided the hits exist.

## Size and sharpness of the supply

For the displayed $N_p$ put $\lambda=N_p/(p-1)$. The zero-hit probability is $\exp(-\lambda+O(\lambda/p))$. In the sum for $f_{p,N_p}$, after factoring this probability out, the two-hit term is asymptotic to $\lambda^2/2$, and the other two terms have lower order. Thus
$$
           f_{p,N_p}\sim\frac{(\log p)^{2-c}}{2p}.
$$
By partial summation with the prime number theorem these errors are summable over all primes precisely when $c>2$. Together with the independent determinant counts this proves both directions of the coverage threshold. The same calculation for a prescribed $k\ge3$ places gives the threshold $c>k-1$.

For finite windows and finite depths one can count primes with at least one marked curve, treating inconclusive primes as unmarked. The difference between the supremum over finite common depths of this expected count and the count of actual primes in the window with a finite original primary has absolute value at most $\sum_{p\in\mathcal P}(f_{p,N_p}+2p^{-2})$. A sufficiently large common depth reaches every existing plateau in a finite window. On every other prime a false mark at any depth or insufficient supply is the only possible discrepancy. For $c>2$ these errors are summable even across all study primes. The original infinite-prime conclusion still requires proving that the finite-data means become unbounded. Prime supply in a fixed progression does not estimate that mean from below.
