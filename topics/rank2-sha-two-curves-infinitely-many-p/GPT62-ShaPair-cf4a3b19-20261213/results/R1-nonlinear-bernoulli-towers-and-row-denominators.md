# R1 — Nonlinear independence and row denominator bounds for the actual fixed Bernoulli towers

2026-12-13. **Proved intermediate result.** Local result number; latest peer priority not exhaustively checked. G1 and G2 remain open.

## 1. Actual objects and statement

Use the actual two even centered Robert derivatives f_d=D_E log R_d, d=137,219, on E:y²=x³−x, with the original signed poles in [93e06dda R33](../../Astra-ShaPair-93e06dda-20261205/results/R33-algebraic-independence-of-the-two-original-difference-towers.md). The nonempty simple polar sets have distinct odd annihilators (137),(219). Put xi=z², u=1/x; the two parameters are analytically and strictly invertibly related at zero. Use the fixed B of [7700f21d](../../GPT62-ShaPair-7700f21d-20261212/open.md), not the older dilation inverse:
$$F_{j,d}=\sum_{n\ge1}(B_{2n}/(2n))^j[\xi^n]f_d\,\xi^n.$$

**(A)** For each j≥1 the pair F_{j,137},F_{j,219} is algebraically independent over the fraction field of the ring of Gevrey series of order strictly less than 2j (order s means coefficient bound C^(n+1)(n!)^s). Hence all 2r original Bernoulli tower members of heights 1≤j≤r are algebraically independent over convergent Laurent germs. Every nonzero polynomial actually depending on the highest layer j, with coefficients of strictly lower Gevrey order, has exact order 2j. These claims also hold in the actual native parameter u. This is nonlinear independence of the fixed Bernoulli tower, not R33's different dilation tower or the already proved linear Borel estimate.

**(B)** For actual native monomials M=u^a product_{j,d} F_{j,d}^{e_{j,d}} of total degree ≤D, each n≥1 row satisfies, uniformly at the fixed complex embeddings,
$$|[u^n]M|\le C^{n+D+1}((2n-1)!)^r.$$
At each good odd p and original coefficient place let s_p≤r be its proved common original integral inverse depth (0 always; 2 at the applicable ordinary place; 4 under original double failure, when r≥4). Define
$$A_p(n)=h_p+v_p(h_p!),\quad h_p=\lfloor2n/(p-1)\rfloor,\quad b=\min(n,D),$$
$$E_p(n,D)=\min(\lfloor2n/p\rfloor,\lfloor b\log_p(2en/b)\rfloor),$$
with E_p=0 for D=0, and e the base of natural logarithms. Then
$$v_p([u^n]M)\ge-(r-s_p)A_p(n)-E_p(n,D),\qquad
\sum_{p\ {\rm odd}}E_p(n,D)\log p\ll n(1+\log(1+\min(n,D))).$$
Neither the highest complex factorial order nor the principal finite denominator term is multiplied by D. These are bounds for the same actual nonlinear matrix.

## 2. The closest poles of the top Borel layer

Fix j and put W_n=((2n−1)!)^j for n≥1, W_0=1. By Euler's even zeta formula,
$$G_d(\xi)=\sum_{n\ge1}[\xi^n]F_{j,d}\,\xi^n/W_n
=(-2)^j\sum_{m\ge1}\tau_j(m)f_d(\alpha_j\xi/m^2),\quad
\alpha_j=(-1)^j/(2\pi)^{2j}.$$
Here tau_j(m) counts ordered j-factor factorizations. This is the actual Borel representation of [b8e71a3c R1 §2](../../GPT62-ShaPair-b8e71a3c-20261213/results/R1-native-bernoulli-borel-pade-zero-estimate.md); the tail converges normally on compact sets since f_d(0)=0 and sum tau_j(m)/m² converges. Its nearest poles are precisely the nearest source poles scaled by alpha_j^(-1): terms m>1 cannot have poles there. Let the nearest radius be R_d>0. Among the variables actually used in a polynomial, let R=min R_d and I={d:R_d=R}. The closest pole sets P_d of the rows in I are disjoint, by the actual distinct odd annihilators. Subtract their finite simple principal parts and use Cauchy's estimate on a slightly larger circle free of other poles. For a_{d,n}=[xi^n]G_d one obtains, for d in I,
$$a_{d,n}=\sum_{\lambda\in P_d} C_{d,\lambda}\lambda^{-n}+O((R')^{-n}),\quad
|\lambda|=R,\ C_{d,\lambda}\ne0,\ R'>R.$$
For the other used row if any, a_{d,n}=O((R')^{-n}) on shrinking R' if necessary. Every C here is the actual nonzero residue divided by −lambda.

## 3. Complete large-index convolution estimate

Let P be a polynomial in the height-j variables with coefficients of Gevrey order strictly less than 2j. There are finitely many coefficient series, each bounded in absolute value at index n by C R^(-n) W_n and, after division by W_n, decaying faster than any geometric sequence. The top variables have the same bound. For every fixed integer A≥0,
$$
[\xi^n]P(F)/W_n =
\sum_{d\in I}\sum_{a=0}^A [\xi^a](\partial_d P)(F)\,
(W_{n-a}/W_n)a_{d,n-a}
+O_{P,A}(R^{-n}n^{-2j(A+1)}). \tag{3}
$$
Proof: expand each monomial, treating repeated factors as separately labelled and treating its coefficient series as one additional factor. For n>2A, at most one factor can have index ≥n−A. If it is an I-variable, summing over the label of that factor and all remaining indices of total a gives exactly the partial derivative coefficient in (3). If the large factor is another row or the coefficient series, its normalized coefficient is exponentially smaller; finitely many fixed a≤A contribute within the error.

For the remaining terms choose a maximal index n−ell≥n/q, where q is the fixed number of labelled factors. Then A+1≤ell≤n−n/q. Since W_a W_b≤W_(a+b), also for zero indices, the other factorials can be bounded by W_ell. The normalized bound for their factorial product is exactly
$$W_{n-\ell}W_\ell/W_n=\left((2n-1){2n-2\choose 2\ell-1}\right)^{-j}.$$
For A+1≤ell<T fixed this is O_ell(n^(-2j ell)), and the number of other-index choices is bounded independently of n. Choose fixed T>A+1 with 2jT>2j(A+1)+q. For ell≥T and n−ell≥n/q≥T, the binomial coefficient is at least binom(2n−2,2T−1), by symmetry and monotonicity up to the midpoint; each term is O_T(n^(-2jT)). At most (n+1)^(q−1) compositions occur, times q possible labels. The geometric factor is always R^(-n). This proves the claimed error; q=1 has no remaining terms. Summation over the finitely many monomials proves (3). No uniformity in growing polynomial degree is asserted in (3).

## 4. Algebraic independence and exact Gevrey order

The strictly-lower Gevrey series form an integral ring by the factorial product inequality, and a relation over its fraction field can be cleared of denominators. Suppose a nontrivial relation exists; choose one of minimal total formal degree P. If some d in I has partial derivative evaluation nonzero, take the least a_0 of their first nonzero coefficients. Apply (3) with A=a_0. Using W_(n−a_0)/W_n=(2n)^(-2ja_0)(1+O(1/n)), the assumed zero relation, multiplied after normalization by R^n (2n)^(2ja_0), implies
$$0=\sum_{d\in I}\sum_{\lambda\in P_d}
 C_{d,\lambda}\lambda^{a_0}[\xi^{a_0}](\partial_d P)(F)(R/\lambda)^n+o(1).$$
All unit-modulus frequencies R/lambda are distinct. Multiply by the inverse nth power of one frequency and take Cesaro means: the other frequencies average to zero. Thus every coefficient is zero. Since actual residues and lambda are nonzero, this contradicts a_0. Consequently all I-partial derivatives evaluate to zero. But at least one I-variable occurs in P; its formal derivative is a nonzero polynomial of strictly smaller degree in characteristic zero, contradiction. This proves independence over the lower Gevrey fraction field. Lower tower layers have order at most 2h<2j; applying the result at the maximal occurring layer proves independence of the entire tower over convergent Laurent germs.

For an arbitrary nonzero P actually depending on the highest layer, independence ensures that at least one I-derivative evaluates nonzero. The same computation gives the normalized coefficient as a nonzero finite exponential sum plus o(1). Its squared Cesaro average is strictly positive and it is bounded. Therefore a positive lower density of integer indices n has
$$|[\xi^n]P(F)|\ge c\,W_n R^{-n}n^{-2ja_0}.$$
The direct convolution bound gives the upper Gevrey order 2j; this lower bound excludes all smaller orders. (It also gives exact radius R of this Borel-normalized series.) Coordinate substitution by any analytic strict parameter preserves each nonnegative Gevrey order: bound coefficients of its kth power on one small fixed circle by an exponential in n+k, then sum k≤n using (k!)^s≤(n!)^s; apply also the inverse substitution. Independence and exact order therefore transfer to the native u. The Borel radius itself is not asserted invariant under reparametrization.

## 5. Native denominator proof for nonlinear monomials

Use the exact same original B and [7700f21d open §§3–5](../../GPT62-ShaPair-7700f21d-20261212/open.md): for e_p(k)=floor(log_p(2k)), the k-jet of p^e_p(k) F_{j,d} belongs to Delta_g^(-max(0,j−s_p)) V_k. Here Delta_g is integral and v_p(det Delta_g)=A_p(k), since g generates Z_p^×. The adjugate or Smith form bounds the inverse by p^(-A_p(k)) times an integral matrix. Hence
$$v_p([u^k]F_{j,d})\ge-\max(0,j-s_p)A_p(k)-e_p(k).$$
In a nonzero convolution term of a monomial M, all m=sum e_{j,d} factor indices k_i are positive since the F's are centered, and sum k_i=n−a≤n. Thus m≤b=min(n,D). The function A_p is superadditive: the floors sum to at most floor(2n/(p−1)), and the product of their factorials divides the factorial of their sum and hence the larger factorial. Consequently sum A_p(k_i)≤A_p(n). Also p e_p(k_i)≤p^e_p(k_i)≤2k_i whenever e_p(k_i)>0. Therefore sum e_p(k_i)≤floor(2n/p). The alternative AM–GM bound is
$$\sum_i e_p(k_i)\log p\le\sum_i\log(2k_i)
\le m\log(2n/m)\le b\log(2en/b),$$
where m log(b/m)≤b proves the last inequality. The case m=0 is the integral monomial u^a. Taking the minimum gives E_p(n,D). The ultrametric inequality proves the claimed bound for the coefficient, not just an individual product term.

For p≤2n/b, bound E_p(n,D) log p by b log(2en/b) and apply Chebyshev pi(x)≪x/log(2x), giving O(n). For 2n/b<p≤2n, the other bound gives sum 2n log p/p=O(n(1+log b)) by partial summation with theta(x)≪x. There are no Euler terms for p>2n. The fixed bad places' per-factor bound O_r(k_i+1) in 7700f21d §5 adds to O_r(n), not O(Dn). At unproved good places use s_p=0; no multiplying one designated place's saving by the entire number field degree.

For the complex bound in native u, each F coefficient is bounded by C^(k+1)((2k−1)!)^r by Euler's formula and the fixed analytic coordinate substitution (as in §4, retaining the exact factorial weight). Thus each term has factorial product at most ((2n−1)!)^r and exponential bound C^(n+D). There are at most binom(n+D,D)≤2^(n+D) terms. Enlarging C proves the stated bound uniformly in n,D.

## 6. Consequences and exact remaining gaps

All total-degree ≤D monomials in u and the 2r true F's, numbering N=binom(D+2r+1,2r+1), are linearly independent, so some finite native greedy coefficient truncation has full rank. On any one nonzero minor, with row indices n_i, the row valuation bounds in (B) add under Leibniz, without another D or column-count factor per row. Hadamard gives arch log cost at most O(N log N)+O(sum_i(n_i+D+1))+r sum_{n_i>0} log((2n_i−1)!). The zero row is directly integral and bounded. For r=4, original double failure removes the principal 2A_p(n_i) denominator certificate at each applicable large ordinary place relative to the unconditional depth2. Euler row cost is O(n_i(1+log D)), not O(D n_i). This is a comparison of proved certificates, not necessarily an actual determinant valuation improvement.

The remaining nonlinear task is a uniform zero estimate as D grows and an arithmetic constraint furnishing a strictly negative net budget on the SAME nonzero minor. The previous linear zero estimate cannot simply be invoked. Exact Gevrey order and positive lower density of large complex coefficients do not give original cross-study-prime nonvanishing. No new successful study p, no G1/G2 completion. Do not count this as a proof of either goal. No outside unproved theorem or Lean input used; only the indicated registered original source, exact finite-jet bound and classical Euler formula.
