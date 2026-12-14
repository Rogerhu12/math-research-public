# R1 — Actual coupled row/column Vandermonde divisibility and the sharp ambient factorial barrier

2026-12-14. Complete intermediate proof relative to the registered original ordinary local measure inputs. Neither G1 nor G2 is proved. This extends MomentVandermonde R1 (f7645ffaf2c39301e474c798637ef99cbe5626c1), rather than replacing the original moment by a different readout. There are two new conclusions: an upper bound, sharp in its leading constant, for *every* choice of distinct positive even weights in its independent interpolation model, and an additional local determinant lower bound using the coupling of actual dilation columns, which the independent model forgets.

## 1. Inputs and notation

Keep the actual two original f_d, d=137,219, on E_1 and their original fixed coefficient field L. With invariant coordinate z, D=d/dz, and the fixed Bernoulli series of BernoulliNative R1, write
$$M_{j,d}(n)=D^n f_d(0)(B_n/n)^j,\qquad
\Delta=\det(b_c^{n_i}M_{j_c,d_c}(n_i))_{1\le i,c\le m}.$$
The n_i are distinct positive even integers, the b_c positive rational integers, and 0≤j_c≤J≤r. The precise arithmetic inputs are those of MomentVandermonde R1 §§1–2: r=2 for the registered unconditional order-two input, and r=4 at an eligible ordinary prime when both original usual primary groups are infinite. No new claim about the validity of the upstream arithmetic comparison is made here.

At an eligible ordinary p≡1 mod4, v(p)=1, work in the original completed local coefficient ring O. The common invariant period Ω is a unit. Put a_i=n_i mod(p−1), u_i=(1+p)^{n_i}−1, λ_i=1+v_p(n_i), and
$$v_{ik}=\begin{cases}1+v_p(n_i-n_k)&a_i=a_k,\\0&\text{otherwise}.\end{cases}$$
The exact Euler-factor estimate of the preceding proof gives, for each actual type g=(j,d),
$$\Omega^{n_i}M_g(n_i)=F_{g,a_i}(u_i)+e_{g,i},\quad
F_{g,a}\in O[[U]],\quad F_{g,0}\in U^{r-j}O[[U]],\quad
v_p(e_{g,i})\ge n_i-1. \tag{1}$$
Crucially the same F and the same error e occur for all columns of that type before dilation. This follows from the actual integral measure and the exact factors (1−u_dπ^n)(1−p^{n−1})^j in MomentVandermonde R1 (4). The statement does not suppose that these factors can be removed to infinite precision.

Define w_i=(r−J)λ_i if a_i=0, zero otherwise. Define the ambient guaranteed valuation of the preceding paper as
$$T_p(r,J)=\min_E\{\sum_{i\in E}(n_i-1)+\sum_{i\notin E}w_i+
\sum_{i<k,\ i,k\notin E}v_{ik}\}.\tag{2}$$
Here E runs over all subsets of the rows. For independent integral interpolation series and arbitrary errors of the indicated precision, this is exactly the ambient determinant ideal, as proved there. Actual columns are not independent interpolation series.

## 2. A sharp uniform barrier, not only for consecutive weights

For any finite set S of excluded primes define
$$A=\sum_{p\equiv1(4),\ p\notin S}\log p\sum_{i:p-1\mid n_i}(1+v_p(n_i)),\quad
B=\sum_{p\equiv1(4),\ p\notin S}\log p\sum_{i<k}v_{ik},$$
$$H=\sum_i\log(n_i!),\qquad W=\sum_i n_i.$$
All sums over primes are finite. Uniformly in the entire row set, with r fixed,
$$0\le\sum_p T_p(r,J)\log p\le B+rA
\le \tfrac12 H+O_r(W). \tag{3}$$
Moreover
$$A\ll \sum_i\sqrt{n_i}\log(n_i+1). \tag{4}$$
The factor 1/2 in (3) cannot be lowered in general, even with the exact Euler error constraints in (2). This also bounds the independent-interpolation model that uses the individual column orders r−j_c rather than their common minimum.

Proof. Order the n_i increasingly. For one row of weight n, all positive differences with earlier rows are distinct integers ≤n−2. For each p, the number of earlier rows whose difference is a multiple of (p−1)p^a is at most n/((p−1)p^a). By expanding 1+v_p(difference) into these indicator layers, its contribution to B is at most
$$n\sum_{p\le n+1,\ p\equiv1(4)}
\frac{p\log p}{(p-1)^2}=\tfrac12 n\log n+O(n).$$
Indeed p/(p−1)^2=1/(p−1)+1/(p−1)^2; the second prime sum converges and the first is (1/2)log n+O(1) by the classical fixed-modulus prime number theorem with its standard error term (partial summation). Stirling's estimate replaces n log n by log(n!) at cost O(n). Summing rows proves the asserted bound for B, without any density or shape hypothesis on the weights.

The number of primes with p−1|n is at most the divisor count τ(n)≤2√n. Their log p contribution is at most 2√n log(n+1); their extra v_p(n)log p contribution is at most log n. This proves (4), which is O(W). Taking E empty in (2) proves (3). If individual column powers are retained, all columns are still permitted to vanish to order r in the trivial tame block. Choose the columns supported separately in tame blocks, using consecutive monomials 1,U,... in each block and multiplying by U^r in the trivial block. With zero errors, their determinant valuation is exactly the local B+rA, by ordinary Vandermonde. Thus no greater universal valuation is forced even by the column-specific orders *in the independent interpolation model*. This last argument does not impose actual shared dilations or their correlations.

For sharpness let n_i=2i, 1≤i≤m, N=2m. As in the prime count in MomentVandermonde R1 §4, the exact full B satisfies
$$B=\sum_{p\equiv1(4),\,p\notin S}\log p
 \sum_{a\ge0}\sum_{1\le h\le (m-1)/(ep^a)}(m-hep^a),
\qquad e=(p-1)/2.$$
The a=0 inner sum is m²/(p−1)+O(m) when e<m, zero otherwise. Its main term is (1/2)m²log m and accumulated error O_S(m²); all a≥1 contribute O(m²) by bounding each inner sum by m²/(2ep^a). Hence B=(1/2)m²log m+O_S(m²).

We must pay the finite error precision at the *small* rows of this weight interval. At p, retain rows n_i≥1+Np/(p−1)², and denote this set by I_p. For any row, the incident edge weight satisfies
$$\sum_{k\ne i}v_{ik}\le \sum_{a\ge0}\left\lfloor N/((p-1)p^a)\right\rfloor\le Np/(p-1)^2.$$
Both directions of differences are counted in the first inequality: their two interval lengths have sum at most N, so the two floors add to at most the indicated floor. Each retained row can therefore pay every incident edge by its error cost n_i−1. In (2) discard all nonnegative contributions involving the omitted rows, as well as the w_i terms. Every remaining lost edge in I_p is paid at least once by an error row in I_p. Thus T_p is at least the full edge sum within I_p.

At most O(N/p+1) rows were omitted; their incident edges cost at most O(N/p) per omitted row. The difference between full and retained edge sums is at most O(N²/p²+N/p), and is zero at p>N+1. Multiplication by log p and summation gives O(N²+Nlog N)=O(N²), using the convergent weighted p^−2 sum and the same Mertens estimate. It follows that the *actual finite-precision ambient bound* has
$$\sum_p T_p(r,J)\log p=\tfrac12 m^2\log m+O_{S,r}(m^2)
=\tfrac12 H+O_{S,r}(m^2). \tag{5}$$
Here H=m²log m+O(m²), and W=O(m²). This proves sharpness.

Finally, for fixed J≤2, (2) directly gives
$$0\le T_p(4,J)-T_p(2,J)\le 2\sum_{i:p-1\mid n_i}\lambda_i.$$
Indeed every expression in the minimization increases by a number between zero and the right side. Summation and (4) give a uniform bound on the extra failure contribution. When the maximum distinct positive weight tends to infinity, W=o(H): for each fixed K the weights below K have bounded total, and for all larger weights log(n!)/n tends uniformly to infinity with K. Thus both O(W) and the entire order-four increment are o(H).

The sharp ambient coefficient is therefore 1/2, while the ordinary elementary Cauchy derivative majorant already contains H for the original j=0 columns, before positive dilation costs, or Bernoulli factorial growth. This is a limitation on this particular arithmetic estimate versus the elementary archimedean majorant; it is NOT a lower bound for the actual complex determinant, and does not rule out a genuine complex cancellation or extra local relations. No change of the distinct weight sequence alone can make this ambient valuation estimate exceed that majorant asymptotically.

## 3. Additional actual column coupling

The independent-series ceiling above does not apply when exploiting (1)'s shared F and e. Here is one such actual improvement. Fix p as above, assume all b_c are p-units, and that within each same-type group the b_c are distinct (otherwise Δ=0). Partition the columns by their actual type g=(j,d) AND by the residue of b_c modulo p. In each block let
$$h_c=\log_p\langle b_c\rangle/\log_p(1+p)\in\mathbf Z_p.$$
The p-adic logarithm here is the principal-unit logarithm. The h_c in each block are distinct: the difference is the logarithm of the ratio of distinct positive integers in 1+pZ_p, on which logarithm is injective. Define
$$C_p=\sum_{\substack{c<c'\\g_c=g_{c'}\\b_c\equiv b_{c'}\bmod p}}
v_p(h_c-h_{c'})
=\sum_{\substack{c<c'\\g_c=g_{c'}}}\max(v_p(b_c-b_{c'})-1,0). \tag{6}$$
The identity follows because log(1+p) has valuation one and log on 1+pZ_p preserves the valuation of x−1. No collision between different original rows or different Bernoulli layers is asserted.

For l≥0 put
$$\kappa_p(l)=\max_{k\ge l}\{v_p(k!)-(k-l)\}.$$
The maximum is finite; 0≤κ_p(l)≤⌊l/(p−1)⌋ by Legendre's estimate v_p(k!)≤k/(p−1). In particular κ_p(0)=0. For a set E of error rows let s_a(E) be the number of remaining rows in tame class a, and put
$$L_p(E)=\sum_{a\bmod(p-1)}\sum_{l=0}^{s_a(E)-1}\kappa_p(l).$$
Then on the same actual fixed Δ,
$$v_p(\Delta)\ge C_p+
\min_E\{\sum_{i\in E}(n_i-1)+\sum_{i\notin E}w_i+
\sum_{\substack{i<k\\i,k\notin E}}v_{ik}-L_p(E)\}. \tag{7}$$
In particular, combining with the old independent bound,
$$v_p(\Delta)\ge T_p(r,J)+\max(0,C_p-L_p(\varnothing)).\tag{8}$$
This preserves the real Euler precision and gives a new guaranteed additional valuation when C_p exceeds the displayed loss; it is not a local choice of a different determinant.

Proof. Multiply row i by the common unit Ω^{n_i}. Within a column block, the exact entry after this multiplication is
$$\omega(b_c)^{a_i}(1+u_i)^{h_c}
(F_{g,a_i}(u_i)+e_{g,i}).$$
The character factor is the same for the whole block, and so are F and e. Perform the triangular column operation replacing successive columns of the block by their divided differences in h at its initial nodes. Its determinant is the inverse of the ordinary column Vandermonde. For column of order l the exact new entry is
$$\omega(b_c)^{a_i}K_l(u_i)(F_{g,a_i}(u_i)+e_{g,i}),\quad
K_l(U)=[h_0,\ldots,h_l](1+U)^h.$$
Here the nodes are precisely the first l+1 h-values of the given block, and the common tame value ω(b_c) is unambiguous.

The binomial expansion gives
$$K_l(U)=\sum_{k\ge l}\frac{P_{l,k}(h_0,\ldots,h_l)}{k!}U^k,\tag{9}$$
where P is the ordinary divided difference of the integral polynomial h(h−1)...(h−k+1). It is an integral polynomial in the nodes: for a monomial its divided difference is zero below the order, and otherwise the complete homogeneous symmetric polynomial of the appropriate degree. Linearity proves this for any integral polynomial. This identity can also be proved inductively by the divided-difference recursion. The infinite sum (9) converges at u∈pO because v_p(k!)≤k/(p−1)<k. The divided difference of the convergent binomial series equals that sum: finitely many evaluations at the distinct h-nodes are involved, with fixed nonzero denominators, so the series converges after the linear combination. Consequently K_l(u) is integral for every u∈pO, and its coefficient in degree k has valuation at least −v_p(k!). Thus, even after the potentially nonunit column operations, the error on the transformed entry still has valuation at least n_i−1. This is precisely where the fact that it is the *same* Euler error for equal-type columns is needed.

Expand the transformed determinant multilinearly in its rows into good and error terms. In the term E extract p^{n_i−1} for each error row and u_i^{r−J} from every good trivial-tame row. A good column on a given tame block is now the evaluation of the product of K_l and an integral power series (a quotient of F by U^{r−J} in the trivial block), times the fixed root of unity for that tame class. Each degree-k coefficient of that product has valuation at least −v_p(k!): convolution with integral coefficients and monotonicity of v_p(k!) suffice.

For such a series H(U), its row divided difference of order s at distinct points in pO has valuation ≥−κ_p(s). Indeed the monomial U^k has divided difference zero for k<s, and otherwise a homogeneous polynomial of degree k−s, so its valuation at these nodes is at least k−s. Multiplying by a coefficient of valuation ≥−v_p(k!) gives precisely the bound defining κ_p(s). The valuations tend to infinity with k, so termwise summation is legitimate. This handles the entire power series and does not assume that its coefficients were integral after the column operation.

Apply these row divided differences within each remaining tame block. The row Vandermonde extracted has valuation ∑v_{ik} over remaining pairs, by LTE. After all the operations the rows of order s have their entries of valuation at least −κ_p(s), while error rows are integral after their earlier factor extraction. Therefore each determinant term is bounded below by the expression inside the braces in (7), with L_p(E) subtracted. Restore the column Vandermonde of valuation C_p, sum terms, and note that the original row normalization was a unit. This proves (7). Since L_p(E)≤L_p(empty), (8) follows from the previous (2) and the new (7).

## 4. Size of this extra mechanism in the preceding construction

For the grid choice 1≤b_c≤m in MomentVandermonde R1 (within a type distinct whenever Δ is nonzero), this extra mechanism cannot improve the N²log N leading coefficient. With the number of types fixed, one has
$$\sum_{\substack{p\equiv1(4),\,p\notin S\\p\nmid\prod b_c}} C_p\log p=O_J(m^2). \tag{10}$$
Indeed for one type the pairs are a subset of the pairs of integers between 1 and m. Expand the positive term in (6) as the sum of indicators p^a|(b_c−b_c'), a≥2. The number of such pairs is at most
$$\sum_{h\le(m-1)/p^a}(m-hp^a)\le m^2/(2p^a).$$
Summing over a≥2, and then over p with log p weights, converges after division by m². There are at most 2(J+1) types. This proves (10); omitting the primes dividing some b_c only weakens the sum.

For consecutive even weights in an interval of length N with m=O(N), the loss also sums to O(mN), since
$$L_p(\varnothing)\le (p-1)^{-1}\sum_a \binom{s_a(\varnothing)}2
\le mN/(2(p-1)^2).$$
Here the second inequality counts earlier rows with differences a positive multiple of p−1, at most N/(p−1) per row; alternatively use s_a−1≤N/(p−1) and sum the class sizes m. Thus the extra lower bound in (8) is explicitly nonnegative and can be substantial for actual columns with high p-adic collisions, but with the previous small grid its global increment is at most O_J(m²), of lower order than the original archimedean deficit. This controls a genuine same-type correlation, not just a new ambient choice.

We do not claim this is the sharp actual determinant ideal, nor that all possible actual correlations are bounded by (3) or (10). The p-unit restriction in §3 is explicit; primes dividing some b_c still have the old bound (2), not the new column formula. One may use the fixed nonzero grid determinant of the previous paper; if Δ=0 inequalities are vacuous. No new infinite family of good original primes has been deduced.

## 5. Remaining problem

These results establish a quantitative obstruction to improving the independent interpolation proof just by adjusting weights, and a concrete additional simultaneous row/column divisibility for the actual original determinant. To force G1 one must improve the complex estimate for the same actual nonzero determinant by a leading-order amount, or use further structure giving a larger arithmetic budget than the independent interpolation and the bounded-grid same-type collision factors. No contradiction to the product formula is presently established. The original full C_q horizontal quantifier and inert W_p remain open. G2, for the same fixed curve and all but finitely many p followed by finite exception treatment, is also open.

Sources: MomentVandermonde R1 (f7645ffaf2c39301e474c798637ef99cbe5626c1), especially (2),(4),(5) and §4; BernoulliNative R1 (85fc93d00d3bb2cdf7e13ab6965b222cabb84bd9); original R32 of Astra-ShaPair-93e06dda. The above local determinant operations and prime estimates are proved here; the original local arithmetic inputs remain inherited in precisely their previous range. No unverified external arithmetic theorem is added. The classical prime number theorem in the fixed progression 1 mod4 and elementary Legendre estimates suffice for all new prime estimates.
