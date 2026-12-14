# R1 — A fixed original mixed moment determinant: full tame Vandermonde divisibility with the extra usual-Sha vanishing

2026-12-14. Proved intermediate result relative to the registered original R32 ordinary measure and its order-two/order-four inputs. Not G1 or G2. The aim is a genuine simultaneous valuation budget on one fixed nonzero determinant, without the moving-generator native Toeplitz denominators or factorial Borel normalization. The resulting budget is still insufficient for the product formula.

## 1. Fixed characteristic-zero matrix

Use the original f_d, d=137,219, on E_1:y²=x³-x with invariant coordinate z and D=d/dz, as in 053b R6 and 93e06dda R32–33. Put V_{0,d}=f_d and, for j≥1, use the fixed series V_{j,d} of BernoulliNative R1, interpreted in z when taking D. For every positive even n define
$$
 M_{j,d}(n)=D^n V_{j,d}(0)=D^nf_d(0)(B_n/n)^j.
$$
These numbers are in the fixed old marked field L=Q(i,sqrt(137),sqrt(219)). Choose distinct positive even weights n_1,...,n_m≥2, and for each column c a positive integer b_c, a genuine original row d_c, and an integer 0≤j_c≤J. Use the *same* matrix at all places,
$$
 A_{ic}=b_c^{n_i} M_{j_c,d_c}(n_i),\qquad \Delta=\det A.       \tag{1}
$$
Dilation of an invariant derivative means precisely this b_c^{n_i} factor. There is no choice of a local optimal minor. A column dilation b_c need not generate Z_p^× and need not even be prime to p.

At an eligible ordinary prime p≡1 mod4 let r=2, or r=4 if both original usual Q-primary groups are infinite there. Assume J≤r. Exclude the fixed exceptions of R32, of the marked models, and of the fixed field. Work at the original completion (or a complete unramified extension), valuation v(p)=1. For each i put
$$
 \lambda_i=1+v_p(n_i),\qquad
 w_i=\begin{cases}(r-J)\lambda_i &(p-1)\mid n_i,\\0&\text{otherwise},\end{cases}
$$
and for i≠k put
$$
 v_{ik}=\begin{cases}1+v_p(n_i-n_k)&n_i\equiv n_k\pmod{p-1},\\0&\text{otherwise}.\end{cases}
$$
The following is a general full-precision determinant bound:
$$
 v_p(\Delta)\ \ge\
 \min_{E\subseteq\{1,\ldots,m\}}\left(
 \sum_{i\in E}(n_i-1)+\sum_{i\notin E} w_i+
 \sum_{\substack{i<k\\i,k\notin E}}v_{ik}\right).                \tag{2}
$$
In particular, if each n_i-1≥w_i+Σ_{k≠i}v_{ik}, then
$$
 v_p(\Delta)\ge\sum_iw_i+\sum_{i<k}v_{ik}.                    \tag{3}
$$
This condition pays every interpolation denominator with the *actual* Euler-removal precision. It does not infer high determinant divisibility merely from pairwise congruences.

## 2. The unit moment interpolation and its exact Euler factors

At the chosen p, R32 gives the original unit-restricted integral measure mu_d^× with trivial tame component in T^r O[[T]], where T=[1+p]-1. The order r=4 assumption is about the original usual group, not a relaxed local condition. Write the common invariant period as Omega, with z(iota(X))=Omega log(1+X), Omega a local unit. R32's exact old norm relation identifies the nonunit part of the full original transform with u_d f_d([pi]Z), where v_p(pi)=1, u_d is a unit. Consequently the nth moment of mu_d^× is
$$
 \Omega^n (1-u_d\pi^n)D^n f_d(0).
$$

Choose an auxiliary positive integer g generating Z_p^× topologically, prime to p and congruent to 1 modulo the fixed old marking level. This is possible by CRT. It is used *only* to prove the local interpolation, not in (1). By the tame decomposition of R32 (5), division of mu_d^× by ([g]-1)^j is integral: on the trivial component this operator is T^j times a unit, and on every other component it is a unit. The quotient has trivial component in T^{r-j}. For j=0 no division is required.

BernoulliNative R1 (5), obtained from the actual bounded smoothed Bernoulli measure, gives the integral measure nu_g on Z_p^× with nth moment
$$
 (g^n-1)(1-p^{n-1})B_n/n.
$$
Convolve the preceding quotient multiplicatively with j copies of nu_g. The result is an integral unit measure mu_{j,d,p}, still in T^{r-j} on its trivial component. On multiplying moments and cancelling g^n-1 (nonzero in characteristic zero), its exact moment is
$$
 \int x^n d\mu_{j,d,p}(x)
 =\Omega^n(1-u_d\pi^n)(1-p^{n-1})^j M_{j,d}(n).             \tag{4}
$$
The same formula for j=0 is just the original norm relation. Both Euler factors in (4) are units for n≥2; their product belongs to 1+p^{n-1}O. Thus every Omega^n M_{j,d}(n) is integral and agrees with the moment in (4) modulo p^{n-1}. We do not remove an Euler factor at unlimited precision for free.

If b_c is a p-unit, multiplying this measure's moment by b_c^n is its pushforward by b_c; if p divides b_c, the actual scaled entry has valuation at least n_i and may be approximated by zero to the required precision. No generator or unit assumption on b_c is needed.

For a tame residue a modulo p-1, put U(n)=(1+p)^n-1. Write x=omega(x)(1+p)^{h(x)}, h(x)∈Z_p. At weights n≡a, the moment of the pushforward measure is the evaluation at U(n) of the integral power series
$$
 F_{c,a}(U)=\int \omega(x)^a(1+U)^{h(x)} d(b_c)_*\mu_{j_c,d_c,p}(x).
$$
Every coefficient is integral since binom(h(x),k)∈Z_p. For a=0 this series is divisible by U^{r-j_c}, and thus by U^{r-J}. The same conclusions hold for the zero approximant of a nonunit b_c. Let B be the matrix with rows Omega^{n_i} times the rows of A. Its determinant differs from Delta by a unit. With a_i the class of n_i, the *actual* entries satisfy
$$
 B_{ic}= F_{c,a_i}(U(n_i)) + e_{ic},\qquad v_p(e_{ic})\ge n_i-1. \tag{5}
$$
The common Omega is essential; it is the period for the same E_1 coordinate on both original marked functions.

For every positive n, LTE gives v_p(U(n))=1+v_p(n), and for distinct positive n,n' it gives v_p(U(n)-U(n'))=1+v_p(n-n'). These equalities hold without assumptions on the relative sizes of n and p.

## 3. Divided differences, finite precision, and the exact ambient lattice

For arbitrary distinct u_1,...,u_s in pO and integral power series F∈O[[U]], all ordinary divided differences at these points are integral. Indeed the divided difference of U^k at l distinct points is zero for k<l-1, and otherwise equals the complete homogeneous symmetric polynomial of degree k-l+1 in those l variables. This follows by the recursive divided difference identity (or the expansion of prod(1-u_i X)^(-1)). Its valuation tends to infinity as k→∞ for fixed l, justifying evaluation and summation for arbitrary integral power series. The row operation on an s-row evaluation block replacing successive rows by their initial divided differences has triangular determinant prod_{i<k}(u_k-u_i)^(-1). Therefore an evaluation minor has the product Vandermonde divisibility, not just the divisibility attached to disjoint pairs.

Expand det B multilinearly by rows in (5). In a term with error rows E, first extract p^{n_i-1} from each such row. For each remaining trivial-tame row extract U(n_i)^{r-J}; the quotients are again evaluations of integral series. Within each remaining tame class perform the preceding divided difference row operations. Error rows are left untouched, and their coefficients are integral after extraction. It follows that this determinant term has valuation at least the expression in parentheses in (2). Summing the terms proves (2). If n_i-1≥w_i+Σ_{k≠i}v_{ik}, the cost of declaring a row erroneous is at least all the contributions lost from that row; counting each lost edge at most twice can only enlarge this cost. Hence every expression in (2) is at least its E=empty value, proving (3).

There is also a sharpness statement for the ambient interpolation data (5), with no assertion that the actual two rows are arbitrary members of that lattice. Regard a column as an arbitrary vector of evaluations of independent integral series for each tame class, multiplied in the trivial class by U_i^{r-J}, plus arbitrary errors of the displayed precision. These vectors form an O-lattice in O^m. Its determinant ideal has valuation *exactly* the minimum in (2). To see this, the lower bound just proved applies to any m columns in this lattice. Conversely choose a minimizing E. For its indices choose columns consisting only of the error vectors p^{n_i-1}e_i. For each tame class choose, as many columns as its remaining rows, evaluations of 1,U,...,U^{s-1} multiplied by the trivial-class factor when appropriate, supported in that class only. Expanding along the error columns gives exactly the product of ordinary Vandermonde determinants and the remaining row factors. Its valuation is the expression in (2). These are legal interpolation columns. Thus no improvement of this *ambient* determinant ideal follows from the stated analytic interpolation and precision alone. Improvement for the actual original functions would require their additional joint structure.

## 4. One fixed nonzero determinant and the global extra budget

Take N even tending to infinity, and use all even n_i=N,N+2,...,2N; m=N/2+1. Fix J≤2 and any assignment of original row and j to columns (in particular, both original curves and several different j may be used). Every M_{j,d}(n_i) is nonzero: 053b R6 (1) identifies D^n f_d(0), for even n≥2, with a nonzero factor times L(bar psi_d^{n+1},n+1). The Euler product is absolutely convergent and nonzero since its unitary-normalized real argument is (n+1)/2>1. Also B_n/n is nonzero at every positive even n.

We may choose b_c in {1,...,m}, once for this N and independently of p, to make (1) nonzero. Indeed factor b_c^N from each column, and view the remaining determinant as a polynomial in separate variables X_c=b_c^2. The distinct exponents i-1 give distinct monomials for each permutation of rows among columns, with nonzero coefficients by the preceding nonvanishing. Hence this polynomial is not zero and its individual degree in every X_c is ≤m-1. A polynomial of individual degrees ≤m-1 cannot vanish on a Cartesian grid with m distinct values in each variable, by induction using the ordinary one-variable root bound. Use the grid of squares of 1,...,m. The choice may depend on N but not on p. It permits arbitrary specified column types, including genuinely mixed original columns, rather than factoring the determinant through a single scalar row.

The full precision condition for (3) is uniform in every eligible ordinary p and these weights once N is large. In fact
$$
 \sum_{k\ne i}v_{ik}
 \le\sum_{a\ge0}\left\lfloor\frac{N}{(p-1)p^a}\right\rfloor
 \le \frac{Np}{(p-1)^2}\le \frac{5N}{16}.
$$
For the first inequality count the multiples of (p-1)p^a on either side of n_i inside [N,2N]; both floors add to at most the displayed floor. Also w_i≤4(1+log_5(2N))=o(N). Thus n_i-1≥w_i+Σv_{ik} simultaneously.

Remove a fixed finite set S of primes including the arithmetic comparison exceptions. Under cofinite double usual-primary failure it also includes all success primes. Define the exact sums over p≡1 mod4, p∉S:
$$
 A_N=\sum_p\log p\sum_{i:(p-1)\mid n_i}(1+v_p(n_i)),\quad
 B_N=\sum_p\log p\sum_{\substack{i<k\\n_i\equiv n_k\ (p-1)}}(1+v_p(n_i-n_k)).
$$
For the same nonzero determinant, the guaranteed contribution of these ordinary primes is at least
$$
 B_N+(2-J)A_N \quad\text{from the unconditional order two input},\qquad
 B_N+(4-J)A_N \quad\text{under cofinite double failure}.       \tag{6}
$$
This is a statement about lower bounds on the valuations, not an assertion of equality or of the actual determinant valuations increasing by precisely the difference.

Here
$$
 A_N=\tfrac12 N\log N+O_S(N),\qquad
 B_N=\tfrac12 m^2\log m+O_S(m^2).                           \tag{7}
$$
For A_N count the multiples of p-1 in [N,2N]. Since p-1 is even, each belongs to the selected rows, and the count is N/(p-1)+O(1), zero for p>2N+1. The fixed-modulus prime number theorem gives Σ_{p≤X,p≡1(4)} log p/(p-1)=(1/2)log X+O(1) and θ(X)=O(X). The extra v_p(n_i) terms have total ≤2N Σ_p log p/((p-1)^2)=O(N), by counting multiples of p^a(p-1) for a≥1. Removing a fixed finite S changes this by O_S(N).

For B_N set e=(p-1)/2 and h=k-i. Each h in 1,...,m-1 occurs m-h times, with the same congruence condition e|h; since p is odd, v_p(n_k-n_i)=v_p(h). Thus the summand without log p is
$$
 \sum_{a\ge0}\sum_{l=1}^{\lfloor(m-1)/(ep^a)\rfloor}(m-lep^a).
$$
The a=0 inner sum, when e<m, is m²/(2e)+O(m) and vanishes otherwise. For a≥1 the sum is at most m²/(2ep^a), by the integral bound for a nonnegative decreasing linear function. Summing these higher layers over primes costs O(m²), since Σ_p log p/(p-1)^2 converges. The a=0 main term is m²Σ_{p≤2m-1,p≡1(4)}log p/(p-1), and its accumulated error is O(m²). Removing finitely many primes is O_S(m²), proving (7).

The increase of the guaranteed lower bound in (6) is therefore the explicit cross-prime budget 2A_N=N log N+O_S(N), on one and the same nonzero mixed determinant; it is not assembled from locally selected minors. In using the exact bound keep B_N itself, not merely its asymptotic, whose O(N²) error is larger than this increase.

## 5. Product-formula check and remaining obstruction

The old Galois action on f_d recorded in BernoulliNative R1 §3 is a common rotation of z (when i is conjugated) and columnwise signs, with a constant root-unit multiplier. It commutes with the rational Bernoulli multipliers; on (1) it therefore multiplies each row by a root unit to the n_i power and each column by a root unit. Thus the valuations used in (6) hold at all places of L over the same p. Alternatively one can transport the local argument by this conjugation.

At other good p, D^nf_d(0) is integral in the old model because the native invariant derivation is integral; the Bernoulli denominator estimate BernoulliNative R1 (6) costs at most J(1+v_p(n_i)) on a row when p-1|n_i, zero otherwise. The total log clearing cost for these rows is O_J(N log N), using the same elementary counts as in A_N but all primes. At finitely many bad primes the fixed analytic rescaling used in BernoulliNative R1 §4 gives a linear-in-n bound for valuations of the coefficients of f_d, and multiplying by n! for the derivatives cannot worsen the lower bound. Bernoulli factors there cost at most O_J(n). Thus one rational integer Q_N, prime to the eligible ordinary primes, clears the determinant with log Q_N=O_{S,J}(N²). The dilation factors are integral rational integers. Consequently, writing l=[L:Q], the log absolute norm of the nonzero algebraic integer Q_N Delta is at least l(B_N+(r-J)A_N) in the respective cases.

On the archimedean side the actual fixed analytic f_d gives |D^nf_d(0)|≤C^n n! at all embeddings, and |B_n/n|≤C^n(n-1)! by the even Bernoulli formula. With b_c≤m and n_i≤2N, the crude determinant upper bound is
$$
 \log|\sigma(Q_N\Delta)|\le (J+2)\sum_i n_i\log N+O_{S,J}(N^2)
 =\tfrac34(J+2)N^2\log N+O_{S,J}(N^2).
$$
The available ordinary leading lower budget B_N is only N² log N/8+O(N²), and the extra order-four budget is of lower order here. These inequalities do not contradict the product formula. The lower bound is actual arithmetic progress but not a proof that an optimized weighted determinant (or different analytic object) can reach the necessary net budget. In particular this construction should not be repeated just by increasing N or accumulating more scalar moment congruences. A next useful step must make a substantial improvement on the archimedean side, recover independent further local divisibilities, or use a structurally different fixed global object.

G1 remains: for every finite set S there exists p outside S with at least one of the two original usual-primary groups finite. G2 remains: on the same fixed curve, cofinite p-torsion vanishing plus finite exceptional primary groups. The implication r=4 used in this proof is precisely the necessary condition under G1 failure; we have not proved its failure for infinitely many p.

## Inputs

Public registered proofs used explicitly: Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md (1),(4),(5); Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md (5) and the exact old norm/full original germ section; its R24 and R30 for the order-four implication, as already used in R32; GPT62-ShaPair-BernoulliNative-20261214-a61e/results/R1-fixed-bernoulli-native-series-and-linear-denominators.md (1),(5),(6), §§3–5. The local order-four arithmetic input is inherited, not independently reproved here. The determinant, finite precision, exact ambient evaluation ideal, grid nonvanishing and global counts are proved in this file. The prime counting uses only the classical fixed-modulus PNT (e.g. Davenport, Multiplicative Number Theory); no new unverified external theorem is invoked.
