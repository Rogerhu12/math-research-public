# R1 — Sharp ordinary factorial denominator budget for fixed original invariant-coordinate differential combinations

2026-12-14. Proved global denominator estimate, not G1 or G2. This concerns the actual invariant-coordinate Borel route (BorelPoles), not the native t-coordinate bound (BorelBudget, BernoulliRadius). It eliminates the possibility of avoiding its factorial cost by a fixed polynomial differential combination of the original rows.

## 1. Fixed inputs and statement

Use the same old E_1 marking field L, invariant coordinate z, native t, and original centered f_d(z)=sum A_{d,n} z^n, d=137,219, as BernoulliRadius R1 and BernoulliNative R1. Set
$$U_{j,d}(z)=\sum_{n\ge2} A_{d,n}(B_n/n)^j z^n,\qquad V_{j,d}(t)=U_{j,d}(z(t)).$$
Here j is a fixed positive integer. The allowed ordinary rational primes are p=1 mod 4 outside the fixed finite exceptional set of the registered measure input (enlarge that set by ramified primes of L if necessary). At each such place the actual integral additive measure and integral ordinary formal isomorphism give
$$m_d(n):=n!A_{d,n}=\Omega^{-n}\int_{\mathbb Z_p}x^n\,d\mu_{d,p}(x). \tag{1}$$
The unit Omega is from the same formal group E_1, with z(iota(X))=Omega log(1+X); choose this same coordinate for both measures. No high central Mellin vanishing is assumed.

Let F be any fixed nonpolynomial series of the form
$$F(z)=\sum_{a,s,j,d}c_{a,s,j,d}\,z^a D^sU_{j,d}(z),\quad D=d/dz,$$
where the finite sum has a,s nonnegative, coefficients in L, and all data are independent of the study prime and of the truncation. For integer r define
$$W_r(z)=\sum_{n\ge0}\frac{[z^n]F(z)}{(n!)^r}z^n.$$
Let Q_r^ord(N) be the smallest positive rational integer supported on the eligible ordinary primes that clears the first N+1 coefficients of W_r at every place of L above those primes. Zero coefficients impose no restriction.

**Theorem.** If r>=0, then
$$\log Q_r^{\rm ord}(N)=(r+1)\sum_{\substack{p\le N\\p\ \mathrm{eligible\ ordinary}}}v_p(N!)\log p+O_{F,r}(N)
=\frac{r+1}{2}N\log N+O_{F,r}(N). \tag{2}$$
The bound is unconditional relative to (1), the original ordinary measure identity, without the G1 failure assumption. If r<=-1 the ordinary logarithmic common denominator is O_{F,r}(N). For every fixed r in Z and all sufficiently large eligible ordinary p, at every original completion the exact radius of W_r in z is
$$R_p(W_r)=p^{-(r+1)/(p-1)}. \tag{3}$$
The exception set can depend on F, not on N. In particular no nonpolynomial fixed polynomial differential combination of these original invariant series can have an exponentially bounded ordinary common denominator after any nonnegative factorial division. This does not make a claim about native t Borel transforms, nor variable polynomial degrees in a Padé matrix.

## 2. A congruence of the complete invariant moments

Put M_{j,d}(n)=m_d(n)(B_n/n)^j for n>=2 and put M=0 for n<2. Choose any fixed integer k>=2 and an eligible ordinary p>k+1. For n>=2 with n=k mod(p-1), (1) gives
$$m_d(n)\equiv\Omega^{k-n}m_d(k)\pmod p. \tag{4}$$
Indeed both integral functions x^n and x^k agree on Z_p mod p, including the nonunits, by the multiplicative group of F_p. The unit powers of Omega are retained in (4); we do not assume Omega lies in F_p.

For completeness, the Bernoulli factor congruence follows from the actual smoothing measure in BernoulliRadius R1 (4). Choose the same b generating Z_p^* as there. The integral unit measure has moments
$$(b^n-1)(1-p^{n-1})B_n/n.$$
For n=k mod(p-1) the integrands x^n and x^k agree mod p on the units, hence these two moments are congruent. The factors b^n-1 and b^k-1 are units with equal reductions, since 2<=k<p-1, and both Euler factors are 1 mod p. Dividing by these units proves
$$B_n/n\equiv B_k/k\pmod p.$$
It also proves the integrality used in this congruence, even when p divides n. Consequently
$$M_{j,d}(n)\equiv\Omega^{k-n}M_{j,d}(k)\pmod p. \tag{5}$$
This is just an actual full-moment relation and is not a central Mellin nonvanishing claim.

## 3. Uniform nonzero factorial coefficients near every truncation

Let A be the largest a in the fixed sum, S the largest s, J the largest j. Since F is nonpolynomial, choose once n_0>=A+2 with [z^{n_0}]F not zero. For n>=A+2 direct differentiation gives
$$n![z^n]F=\sum_{a,s,j,d}c_{a,s,j,d}(n)_a M_{j,d}(n-a+s),\quad (T)_a=T(T-1)\cdots(T-a+1). \tag{6}$$
Define the single fixed polynomial
$$P(T)=\sum_{a,s,j,d}c_{a,s,j,d}(T)_a M_{j,d}(n_0-a+s)\in L[T].$$
It has degree at most A and P(n_0)=n_0![z^{n_0}]F is not zero. Exclude the finite primes needed for integrality of its coefficients and the c's, and the primes dividing the numerator norm of P(n_0). Also take p>n_0+S+2 and p>A+1. At every completion above any remaining eligible ordinary p, P reduces to a nonzero polynomial. When n>=A+2 and n=n_0 mod(p-1), use (5) for each index n-a+s, with k=n_0-a+s. All these comparisons have the same unit Omega^{n_0-n}, independent of a,s,j,d. Thus
$$n![z^n]F\equiv\Omega^{n_0-n}P(n)\pmod p. \tag{7}$$

For N large and any such prime p<=N/(A+2), take the largest n<=N with n=n_0 mod(p-1) and the A preceding members of this residue class. They all lie in [N-(A+1)(p-1),N] and are >=A+2 (uniformly once N is large). Their residues mod p are distinct, since p-1=-1 mod p and A<p. The nonzero polynomial P has at most A roots in the residue field. Therefore at least one such n has
$$v_p(n![z^n]F)=0. \tag{8}$$
The valuation is at the same place throughout the argument. The witness n may depend on that place; the common denominator is of the entire one fixed series, so each witness supplies a necessary valuation of the same rational integer Q_r^ord(N). For an interval of length at most (A+1)(p-1), at most A+2 multiples of any p^b occur, b>=1. Hence
$$v_p(N!)-v_p(n!)\le(A+2)\lfloor\log_p N\rfloor.$$
For r>=0 this gives the explicit uniform lower bound
$$v_p(Q_r^{\rm ord}(N))\ge(r+1)\big(v_p(N!)-(A+2)\lfloor\log_p N\rfloor\big). \tag{9}$$
A negative right-hand side is harmless. For fixed p, the same construction provides arbitrarily large n satisfying (8).

## 4. Matching global upper bound

From (1), v_p(m_d(n))>=0 at every eligible ordinary place. Use the bound of BernoulliNative R1 (6), also used in BernoulliRadius R2:
$$v_p(B_k/k)\ge-b_p(M),\quad
b_p(M)=\begin{cases}0&M<p-1,\\1+\lfloor\log_p(M/(p-1))\rfloor&M\ge p-1,\end{cases}$$
for 2<=k<=M. The fixed c's are integral outside a finite set. Formula (6) holds for all n if absent terms (n<a, or n-a+s<2) are set to zero. Since (n)_a is integral, for 0<=n<=N we get
$$v_p(n![z^n]F)\ge-J b_p(N+S). \tag{10}$$
At the finite eligible primes dividing denominators of c, subtract additionally a fixed constant depending on the prime; their total contribution below is O(N). It follows for r>=0 that
$$v_p(Q_r^{\rm ord}(N))\le(r+1)v_p(N!)+Jb_p(N+S)+O_{F,p}(1), \tag{11}$$
where the final term vanishes outside a fixed finite set. For r<=-1 the first term may be omitted because multiplying n![z^n]F by a nonnegative factorial power does not cost denominators.

The uniform b_p contribution is O(N) after summing with weights log p: b_p(M) counts positive integers b with p^{b-1}(p-1)<=M, which implies p^b<=2M. Hence sum_p b_p(M)log p <= psi(2M)=O(M), by the classical Chebyshev estimate. This also shows finite support. For the lower bound (9), the sum of its error over p<=N/(A+2) is at most (r+1)(A+2)pi(N)log N=O_{F,r}(N), and the omitted primes in (N/(A+2),N] contribute only O_{F,r}(N) to the factorial main sum: for large N these primes have p^2>N and v_p(N!)<=A+2. The finitely many excluded primes each contribute O(N). Combining (9) and (11) proves the first equality of (2), and proves O(N) for r<=-1.

Finally v_p(N!)=N/(p-1)+O(log N/log p) for p<=N by the exact Legendre floor sum (with absolute error bound O(log N/log p)). The fixed modulus 4 prime number theorem with its classical error, by partial summation, gives
$$\sum_{\substack{p\le N\\p\equiv1\ (4)}}\frac{\log p}{p-1}=\tfrac12\log N+O(1).$$
Deleting finitely many primes changes this by O(1). Summation of the Legendre errors is O(pi(N)log N)=O(N). This proves the second equality of (2). No GRH, RH or unproved finite-period assertion is used.

## 5. Exact radii and consequence for the old Borel route

For each fixed eligible p outside the finite exceptional set, (10) with N=n yields v_p(n![z^n]F)>=-O_{F,p}(log(n+2)). Equality zero holds at arbitrarily large n by (8). For any fixed integer r,
$$v_p([z^n]W_r)=v_p(n![z^n]F)-(r+1)v_p(n!).$$
Legendre's formula and the lower bound yield liminf of this valuation divided by n at least -(r+1)/(p-1); (8) gives the opposite inequality on an unbounded sequence. Cauchy-Hadamard gives (3). In particular r=0 already has the exact small ordinary radius for **every** such F, including the unconditional low layers. The change z(t) cannot be treated as an integral substitution in this argument: the invariant factorial costs are real and do not assert native radius loss.

For a single U_{j,d}, the actual f_d is meromorphic with a true pole at finite nonzero distance, so its complex Taylor radius is finite and nonzero. Since f_d is even, its even coefficients have limsup |A_{d,n}|^{1/n} positive and finite. The classical Bernoulli formula |B_n/n|=2(n-1)! zeta(n)/(2pi)^n for even n>=2 shows that [z^n]U_{j,d}/(n!)^r has complex radius zero if r<j; at r=j it has finite positive radius, and at r>j infinite radius. For r<j use the subsequence of even n attaining a positive exponential limsup of A; for r>=j use the corresponding exponential upper bound on A and Stirling. Thus any factorial division sufficient to give this row positive complex radius already costs at least (j+1)N log N/2+O(N) at the actual ordinary places. The usual normalization by ((n-1)!)^j rather than (n!)^j is covered too: it is n^j times the r=j normalized coefficients, equivalently apply (zD)^j to U before normalizing. That remains a fixed polynomial differential combination and nonpolynomial. Fixed nonzero algebraic exponential rescalings of z alter only finitely many places, and cannot remove this main term.

This is a sharp cost for the full invariant coefficient system and all fixed polynomial differential cancellations, not a lower bound for every specially weighted minor or a degree-growing Padé combination. BorelBudget R2 gave only an N log log N lower bound in the *different native* coordinate; the present theorem supplies the invariant-coordinate leading constant and explains why the ordinary radius loss here is independent of the desired high central condition. BernoulliRadius R2 remains the relevant native arithmetic identity. We have not proved a superlinear denominator for the native unnormalized high differential under no assumptions, nor the required original infinite-prime nonvanishing. Do not infer G1 or G2 from (2) or (3).

Inputs: GPT62-ShaPair-BernoulliRadius-20261214-22h32/results/R1-native-bernoulli-radius-gap.md §§1–2 (original measure, smoothing); same directory R2 §§3–4 (moment/denominator bound); GPT62-ShaPair-BorelPoles-20261214-09c7/HANDOFF.md (invariant Borel route and actual original pole input). All upstream ordinary comparisons are inherited as stated. No new external rank-two theorem is invoked.
