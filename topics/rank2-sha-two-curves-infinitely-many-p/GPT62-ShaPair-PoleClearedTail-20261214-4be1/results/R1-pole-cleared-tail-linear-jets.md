# R1 — Pole-cleared native tail rank with a linear jet bound

2026-12-14. Complete characteristic-zero and conditional arithmetic lemma for the actual fixed Robert rows, following OddFactorial R1. G1/G2 remain open. This constructs a DIFFERENT rectangular native jet test, not a new estimate for the old square factorial-normalized minor. It isolates the high columns without paying the base determinant's quadratic height in the isolated tail test.

## 1. Statement and fixed inputs

Use E_1:y²=x³−x, t=−x/y, invariant logarithm z=t+O(t^5), D=d/dz, and X=1/x. The original marked even rational functions f_d, d=137,219, have disjoint nonempty simple pole sets and f_d(0)=0 (BernoulliNative R1 §§1,3,5, citing 93e R33). Put
$$U_{j,d}(z)=\sum_{h\ge1}A_{d,2h}(B_{2h}/(2h))^j z^{2h},\quad V_{j,d}(t)=U_{j,d}(z(t)).$$
Fix a nonempty finite set of distinct types (j,d), 1≤j≤4, in particular the four high types (3,137),(3,219),(4,137),(4,219). Denote their number by k.

For every m≥1 let the base functions be $b_s=tD^{2s+1}f_{137}$, 0≤s<m, and the high functions $g_{j,d}=tDV_{j,d}$. These are even in t and therefore can be written as formal series in X, since t²=X/(1−X²). There is a single polynomial Q(X) in the fixed coefficient field L, Q(0)=1, and constants C,T independent of m such that:

(a) Every Q^m b_s is a polynomial of degree ≤Cm, and the m polynomials are independent.

(b) For all sufficiently large m and every integer N≥m, the matrix of coefficients of the k series Q^m g_{j,d} in degrees N,N+1,...,N+T−1 has rank k. The same assertion holds at each complex embedding, with uniform thresholds after taking maxima over the finitely many embeddings.

(c) Taking N> Cm and N≥m with N=O(m), the high tail test annihilates all m pole-cleared base functions identically. Consequently the full actual mixed family of m base and k high functions has full jet rank by degree O(m) in X, or O(m) in t. This holds for EVERY sufficiently large m, without a normal-index subsequence. A k×k nonzero high tail minor can be chosen once in characteristic zero, independently of p.

(d) Each such high tail minor has log^+ complex absolute value O(m log(m+2)), and under the original cofinite double usual-primary failure assumption its common rational clearing integer can be chosen with log O(m). The ordinary integrality of the high tail uses the original registered R32 local input; it is unconditional for j≤2 in the same range. No new ordinary divisibility of the tail minor is claimed.

## 2. Exact geometric elimination of the base

The involution P↦−P fixes x and negates t. D is odd under conjugation by this involution, and f_137 is even. Thus every b_s is even and belongs to L(X). The invariant vector field is regular everywhere on the elliptic curve; at a pole of order h one differentiation raises its order by at most one. At a simple pole the leading term after r derivatives is nonzero in characteristic zero, of pole order exactly r+1 (a local coordinate has an invariant vector field with nonvanishing leading coefficient). Multiplication by t adds only its fixed divisor. Hence b_s have poles only at a fixed finite divisor, with pole orders bounded by 2m+O(1) for s<m. On the quotient P¹_X the same order bound holds, since pullback multiplies orders by the ramification index. They are regular at X=0. Choose a polynomial Q vanishing at all finite possible nonzero X-poles with sufficiently large fixed multiplicities; the set is Galois invariant over L, and we normalize its constant to 1. Then Q^m b_s has no finite poles and its pole order at infinity is bounded by Cm. It is a polynomial of degree at most Cm. If a constant-coefficient combination of b_s vanishes, divide by the nonzero rational function t; at any original simple pole the term of highest derivative order has strictly higher pole order than all lower terms and cannot cancel. This proves (a).

## 3. Uniform high coefficient estimate after the common pole clearing

Work at one complex embedding. Write w²=X, choosing the branch t(w)=w(1−w⁴)^{-1/2} and z(w)=w Z(X), with Z(0)=1, Z(X)=1+O(X²); also t(w)=w G(X), G(0)=1. These are convergent germs, by the original formal logarithm and the displayed relation for t². Set
$$c_{j,d,h}=2h A_{d,2h}(B_{2h}/(2h))^j,\qquad
g_{j,d}(X)=\sum_{h\ge1}c_{j,d,h} X^h G(X)Z(X)^{2h-1}.$$
This is a formal equality and does not assert convergence of g. Let R_d be the distance to the closest pole of f_d in z; choose one representative from each ± pair of nearest poles, forming the finite set Λ_d. The pole expansion (BernoulliNative R1 §5) gives
$$R_d^{2h} A_{d,2h}=\sum_{\lambda\in\Lambda_d}c_\lambda \omega_\lambda^h+O(\eta_d^h),\quad
\omega_\lambda=(R_d/\lambda)^2,\quad |\omega_\lambda|=1,\quad \eta_d<1.$$
All c_λ are nonzero because opposite simple-pole residues combine, rather than cancel, on even degrees. Within each Λ_d the λ² are distinct and the two sets of λ² for the two original d are disjoint.

Write B(h)=B_{2h}/(2h), and define the signed nonzero scale S_{j,d}(n)=2n B(n)^j R_d^{-2n}. The classical Bernoulli formula gives
$$|B(h)/B(n)|\le C_0^{n-h}n^{-2(n-h)}\quad(1\le h\le n),$$
after allowing a fixed multiplicative constant. Indeed B(h)=(-1)^{h+1}2(2h−1)!ζ(2h)/(2π)^{2h}; the last 2(n−h) factors of (2n−1)! have geometric mean at least that of all its factors, which is ≥c n by the elementary integral estimate for log factorial; ζ(2h) is uniformly bounded above and below. Constants may be enlarged uniformly for fixed j.

For m≤n choose the Cauchy circle |X|=c/(m+sqrt(n)), with fixed sufficiently small c>0. Uniformly for h≤n, |Q(X)^m G(X) Z(X)^{2h−1}|≤C_1, because Q(0)=G(0)=1, log Z=O(X²), m|X|≤c and n|X|²≤c². Therefore its degree n−h coefficient is bounded by C_1((m+sqrt(n))/c)^{n−h}. Dividing the coefficient of Q^m g in degree n by S_{j,d}(n), the term h=n is exactly R_d^{2n} A_{d,2n}. The sum of absolute contributions h<n is bounded by a geometric sum with ratio C_2(m+sqrt(n))/n^{2j} ≤C_3/n for j≥1. For large n this is O(1/n), uniformly for m≤n. Thus
$$\frac{[X^n]Q^m g_{j,d}}{S_{j,d}(n)}
=\sum_{\lambda\in\Lambda_d}c_\lambda\omega_\lambda^n+O(1/n). \tag{1}$$
This pays the actual common denominator polynomial multiplication and actual native coordinate, with uniformity in the growing m.

## 4. Uniform tail rank, including possible phase cancellations

For any fixed bounded nonnegative integer r, the same Bernoulli formula yields
$$\frac{S_{j,d}(N+r)}{S_{j,d}(N)}
=N^{2jr}(-1)^{jr}\pi^{-2jr}R_d^{-2r}(1+O(1/N)).$$
Hence the coefficient matrix, after dividing each column by its signed scale at N, has entries
$$N^{2jr}\left(\sum_{\lambda\in\Lambda_d}c_\lambda\omega_\lambda^N a_{j,\lambda}^r+O(1/N)\right),\qquad
a_{j,\lambda}=(-1)^j\pi^{-2j}\lambda^{-2}. \tag{2}$$
All errors are uniform for m≤N and bounded r.

Group the columns by j in increasing order. For each nonempty group j use a separate consecutive row interval of length t_j=sum_d |Λ_d| over the types present in that group; concatenate these intervals without gaps, starting at r=0, and set T=sum_j t_j. For fixed j, on its interval the leading phase matrix in parentheses in (2) is a rectangular Vandermonde matrix on the distinct nonzero a_{j,λ}, times a matrix of disjoint column supports. Explicitly each column has entries c_λω_λ^N on its own Λ_d and zero elsewhere. Consecutive row powers give an invertible square Vandermonde (a diagonal factor from the interval start is nonzero). The second matrix has uniformly positive smallest singular value, as its disjoint column supports have fixed positive Euclidean norms. Consequently there exists a choice of k_j rows in this interval, k_j being the number of types at j, on which the group determinant has absolute value at least a fixed positive constant independent of N. For instance use Cauchy–Binet for the Gram determinant and the finite number of row subsets. The small error O(1/N) does not destroy that lower bound for sufficiently large N.

Select those rows in each interval, in increasing order, to form a k×k minor of (2). In its determinant expansion the largest power of N is obtained exactly by assigning each group j its designated consecutive group of selected rows: this is the strict rearrangement inequality for distinct j and distinct row indices, with arbitrary permutations allowed within each j. To check strictness, swapping an inverted assignment j>j' to rows r<r' increases the exponent by 2(j−j')(r'−r)≥2. The maximal-exponent contribution is the product of the selected group determinants, with one fixed sign. It is bounded away from zero by the preceding uniform estimate; every other permutation has exponent at least two less and bounded coefficient. The normalized determinant is therefore nonzero for all sufficiently large N. This proves (b), without assuming that any one nearest-pole phase sum stays nonzero by itself.

If N>Cm, all base columns vanish in that tail by (a). In a relation vanishing through degree N+T−1, the tail first forces all high coefficients to zero, and the remaining polynomial combination forces the base coefficients to zero. Since Q has constant 1, multiplication by Q^m is a triangular invertible transformation on jets; X(t)=t²+O(t^6) also is an invertible coordinate in the even jets. This proves (c).

## 5. Arithmetic and size of the isolated tail test

At an eligible ordinary completion, the original R32 input gives the genuine integral G_{p,j,d}=(1−p^{-1}[p]^*)^j U_{j,d} used in BernoulliNative R1 (7)–(8). Differentiation cancels the scalar p^{-a} in that inverse: $D(p^{-a}[p^a]^*G_{p,j,d})=[p^a]^*DG_{p,j,d}$. The derivative of an integral series in the native coordinate is integral, since D is the integral invariant vector field. The inverse series converges coefficientwise also after differentiation. Thus DV is integral; multiply by t, pass to X via t²=X/(1−X²), and multiply by Q^m, excluding the fixed finite denominators of Q. This proves ordinary integrality of each tail entry for all eligible places, using the actual original comparison. The argument needs r≥j, not just r=2 for the j=3,4 columns.

At a good inert place the scaled-coordinate bound of BernoulliNative R1 (9) and OddFactorial R1 (12), with varpi^(p²−1)=p, gives valuations of t DV coefficients through degree 2(N+T) at least −2(N+T)/(p²−1)−j b_p(2(N+T)). Substitution of t²=X/(1−X²) is integral and respects the lower triangular degree bound. Multiplication by Q^m does not worsen this estimate at places where Q is integral. At any fixed additional bad or exceptional completion the coefficients through degree O(m) have a linear lower valuation bound by the fixed rescalings in BernoulliNative R1 §4; Q^m adds at most O(m). These estimates hold for the same selected minor, since at most k factors occur in any term. Summing the necessary denominator logarithms over inert primes costs O(m): use convergence of sum log p/(p²−1), the Chebyshev bound for sum b_p(O(m))log p, and integer valuations to discard p>O(m). Fixed exceptions add O(m). Under G1 failure all remaining ordinary research primes carry the requisite original local input. This proves the conditional clearing estimate of (d). From (1), |S_{j,d}(n)|≤exp(O(n log(n+2))) and bounded phases, so the tail minor itself at N=O(m) has log^+ absolute value O(m log(m+2)), uniformly over the finitely many embeddings.

## 6. Exact limitation and next issue

The pole-cleared tail has no base quadratic cost, and yields a linear effective jet bound for the mixed family, instead of merely an unquantified subsequence of normal indices. But it is NOT the same factorial-normalized square determinant from OddFactorial R1: eliminating the base columns by these row coefficient functionals does not transfer the old product of row and base factorials to the isolated k×k minor. Ordinary integrality alone and the new O(m log m) size bound do not contradict the product formula. To use the test for G1 one needs an additional ordinary estimate on the *same* tail minor (or a quantitatively controlled map of the old factorial lattice onto it); the elimination argument does not supply that. No conclusion about any infinite set of successful original study primes is made. G2 is also unchanged.

Inputs read: GPT62-ShaPair-BernoulliNative-20261214-a61e/results/R1-fixed-bernoulli-native-series-and-linear-denominators.md §§1,3–5; GPT62-ShaPair-CentralFactorial-20261214-d41a/results/R1-central-factorial-mixed-hankel.md §§1,5–6; GPT62-ShaPair-OddFactorial-20261214-e831/results/R1-weak-euler-odd-factorial-same-minors.md §§1,4–6. The uniform tail-rank proof above is independent of the arithmetic hypothesis. The original R32 comparison is inherited and has not been independently reproved in this run.
