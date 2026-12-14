# R1 — Fixed original Bernoulli Borel towers: exact prime-power poles and algebraic independence

2026-12-14. Proved analytic intermediate theorem, not a proof of G1/G2. This follows the fixed original Bernoulli rows, not the moving-b divided germs. It is complementary to BorelBudget R2: even before the common-denominator obstruction, the natural factorial Borel transforms do not satisfy finite-order linear ODEs over C(s).

## 1. Objects and theorem

Use the two original even elliptic functions f_d(z)=sum_{n>=2} A_{d,n} z^n, d=137,219, and the common period lattice Lambda in 93e06dda R33 §1. They have nonempty disjoint simple polar sets in (1/N)Lambda/Lambda, for some fixed integer N, and no pole at zero. This uses the original marked signed Robert functions and their actual surviving poles, not an arbitrary representative. The only input from that result used here is precisely these geometric properties. In particular we do not invoke R32's arithmetic comparison or any unverified external nonvanishing theorem.

BernoulliNative R1 (1) defines the genuine formal series U_{j,d}(z)=sum A_{d,n}(B_n/n)^j z^n, j>=1. For the following natural factorial Borel normalization, remove the fixed scalar and linear rescaling in the even Bernoulli formula. Define
$$H_{j,d}(s)=\sum_{n\ge2} A_{d,n}\zeta(n)^j s^n.$$
Indeed the actual coefficients of U_{j,d} divided by ((n-1)!)^j give (-2)^j H_{j,d}(i^j z/(2\pi)^j), because B_n/n=-2 i^n (n-1)! zeta(n)/(2 pi)^n for positive even n. All odd coefficients vanish.

**Theorem.** For every fixed r>=1:
1. H_{j,d} are single-valued meromorphic functions on C, with poles at a locally finite subset of the lattice (1/N)Lambda, all at most simple.
2. Each nonzero C(s)-linear combination of the 2r actual H_{j,d} has infinitely many poles. In particular no such combination is D-finite over C(s).
3. For each original d separately, H_{1,d},...,H_{r,d} are algebraically independent over C(s).
4. Every nonzero constant-coefficient combination of the original formal U_{j,d} is not D-finite in z (hence its coefficient sequence is not P-recursive).

No assertion of joint algebraic independence for both rows is made. Part 4 is in the invariant variable z; it does not assert non-D-finiteness of the native t-compositions or of an arbitrary differently weighted Borel transform.

## 2. Exact Borel continuation

Let d_j(k) denote the number of ordered j-tuples of positive integers with product k. For Re(n)>1 the absolutely convergent Dirichlet series for zeta(n)^j is sum_{k>=1} d_j(k) k^{-n}. In a small complex disk around zero, Taylor expansion and absolute convergence give the identity
$$H_{j,d}(s)=\sum_{k\ge1}d_j(k) f_d(s/k). \tag{1}$$
To justify both the exchange and global continuation: f_d(z)=O(z^2) uniformly in some disk about zero. For any compact set of s, all sufficiently large k give |f_d(s/k)|<=C |s|^2/k^2. Since sum d_j(k)/k^2=zeta(2)^j<infinity, this tail converges normally and is holomorphic on a neighborhood of the compact set. Only finitely many initial meromorphic terms remain. All possible poles of each term are in k(1/N)Lambda, hence in (1/N)Lambda, a discrete subset; the finite sum at a given point has at most a simple pole. Thus (1) is the continuation of the actual germ, not a formal asymptotic expansion.

## 3. Exact residue at a common sequence of dilated original poles

Let D be a nonempty subset of the two rows. Choose a positive ray from 0 containing a pole of a row in D. Because every pole belongs to (1/N)Lambda, this lattice intersects the line in Z gamma for a primitive nonzero gamma, oriented on the chosen ray. Write lambda=n_0 gamma for the *first* positive pole among all participating rows (n_0>=1). This pole belongs to a unique row d_* in D by disjointness modulo Lambda; denote its nonzero residue by R. Take any positive integer m whose prime factors q all satisfy q=1 mod N and q does not divide n_0. In particular all divisors of m are 1 mod N, and gcd(m,n_0)=1.

If a summand f_d(s/k) in (1) has a pole at s=m lambda, then m n_0/k is a positive integer, so k=k_1 k_2 with k_1|m, k_2|n_0. At that point its argument is (m/k_1)(n_0/k_2) gamma. As N gamma belongs to Lambda and m/k_1=1 mod N, this argument is congruent to (n_0/k_2) gamma modulo Lambda. For k_2>1 the latter is earlier on the ray than lambda and is not a pole of any participating row. For k_2=1 it is lambda modulo Lambda, so exactly the row d_* contributes. Its residue in s is k_1 R. Consequently
$$\operatorname{Res}_{s=m\lambda}H_{j,d}\,ds=
\begin{cases} R \displaystyle\sum_{k\mid m} k d_j(k),&d=d_*,\\0,&d\in D\setminus\{d_*\}.\end{cases} \tag{2}$$
The other row is holomorphic there. No hidden pole from the infinite tail is possible by §2. By unique factorization, d_j is multiplicative and d_j(q^b)=binom(b+j-1,j-1). Hence for m=prod_i q_i^{a_i} with distinct q_i,
$$\sum_{k\mid m} k d_j(k)=\prod_i\left(\sum_{b=0}^{a_i}q_i^b\binom{b+j-1}{j-1}\right). \tag{3}$$
For a single prime power q^a the right side is a polynomial in q of exact degree a and leading coefficient B_j(a)=binom(a+j-1,j-1). Here B_j(a) is a polynomial in a and is not a Bernoulli number. For m with any fixed list of exponents a_i and all q_i tending to infinity, (3) divided by m tends to prod_i B_j(a_i). There are infinitely many such primes by Dirichlet's theorem for the fixed congruence 1 mod N; the finite exclusions dividing n_0 do not matter.

## 4. All joint linear combinations have infinitely many genuine poles

Clear rational denominators. Let sum_{j,d} P_{j,d}(s) H_{j,d}(s) be a nontrivial polynomial-coefficient combination. Take D to be the rows with at least one nonzero P. Choose lambda,d_* as above, and let L be the largest degree among the nonzero P_{j,d_*}. Write c_j for the coefficient of s^L in these polynomials, some c_j nonzero. For m=q^a with a>=1 fixed, (2)-(3) show that its residue at s=q^a lambda, divided by R lambda^L q^{a(L+1)}, tends as q grows to
$$\sum_{j=1}^r c_j B_j(a).$$
The polynomials B_j(a) have distinct degrees 0,...,r-1 and nonzero leading coefficients, so this is a nonzero polynomial in a. Choose a positive integer a outside its finite set of roots. The displayed limiting residue is nonzero for every sufficiently large q in the indicated progression. Thus there are infinitely many distinct actual poles. Multiplication or division by the common clearing polynomial changes this at only finitely many points. An analytic germ satisfying a nonzero linear ODE with polynomial coefficients can have finite-plane singularities only at the zeros of the leading coefficient: at every other point the analytic first-order system for the derivatives has holomorphic coefficients and all local solutions extend holomorphically. The meromorphic continuation just constructed therefore cannot satisfy such an ODE.

## 5. Single-row algebraic independence of every finite height

Fix either original row and suppress d. Suppose a nonzero polynomial relation holds, after clearing denominators, of the form
$$\sum_{\mathbf e} P_{\mathbf e}(s)\prod_{j=1}^r H_j(s)^{e_j}=0,$$
with distinct nonnegative exponent vectors e and nonzero polynomial coefficients. Let K=max |e|. If K=0 it is a nonzero polynomial in s, impossible. For K>0 let L=max deg P_e among |e|=K and T be the nonempty set of e attaining both K and L. Write c_e for their nonzero leading coefficients.

Choose the first original pole lambda along some ray for this one row. At s=m lambda the coefficient of (s-m lambda)^{-K} in the asserted relation is exactly
$$\sum_{|\mathbf e|=K} P_{\mathbf e}(m\lambda) R^K \prod_{j=1}^r\left(\sum_{k\mid m} k d_j(k)\right)^{e_j}. \tag{4}$$
Lower total degree terms cannot affect this coefficient even when some P have higher polynomial degree. Take m to be a product of ell distinct primes q_i, each to the same fixed positive exponent a, with the same congruences and exclusions as in §3. Divide (4) by R^K lambda^L m^{K+L}, and let every q_i tend to infinity. The asserted relation would force
$$\sum_{\mathbf e\in T}c_{\mathbf e}\left(\prod_{j=1}^r B_j(a)^{e_j}\right)^\ell=0 \qquad(a,\ell\ge1). \tag{5}$$
For distinct e,e' of total degree K the rational polynomials prod_j B_j(X)^{e_j} are distinct. Indeed B_1=1, and for j>=2, B_j(X)=(X+1)...(X+j-1)/(j-1)!; their multiplicities at the root -(r-1), then -(r-2), down to -1 successively recover e_r,...,e_2. Then e_1 is recovered from the total degree. For the finitely many e in T we may choose a single positive integer a such that all these positive values x_e=prod B_j(a)^{e_j} are distinct. Equation (5) for ell=1,...,|T| is an invertible Vandermonde system (the standard matrix for exponents 0,...,|T|-1 times diag(x_e)), contradicting c_e nonzero. This proves the asserted algebraic independence over C(s) for the actual Borel tower of each original row. It does not replace the joint independence problem: for nonlinear relations involving both rows, the holomorphic values of the other row could enter the leading polar coefficient and have not been controlled.

## 6. Formal differential obstruction for the original U-series

For formal series over C, D-finiteness implies a recurrence with polynomial coefficients for its coefficients, by coefficient extraction from the differential equation; conversely such an eventual finite-shift recurrence gives an inhomogeneous polynomial-coefficient differential equation with polynomial right side, which becomes homogeneous after enough differentiation. Explicitly, multiplying by rational functions of n and shifting the sequence by a fixed integer preserves this class after clearing finitely many denominators.

Suppose a nonzero constant combination F(z) of the U_{j,d} were D-finite. Let J be its highest j with a nonzero coefficient. Dividing its nth coefficient (n>=2) by ((n-1)!)^J preserves P-recursivity: in each finite-shift recurrence the ratio ((n+k-1)!/(n-1)!)^J is a polynomial for nonnegative integer shift k. Any recurrence can be shifted so that all shifts are nonnegative, and finitely many initial terms do not matter. Thus the resulting Borel series is D-finite. Its J-layer is a nonzero constant combination of H_{J,d} with a common fixed nonzero rescaling of z and a common scalar, so it has infinitely many poles by §4. Every lower j-layer becomes an entire function, because |A_{d,n}|<=C^n and its coefficients are bounded by C'^n/((n-1)!)^{J-j}. Adding the finitely many entire functions cannot remove any of the poles. This contradicts D-finiteness and proves part 4.

## 7. Scope and exact remaining gap

The two separate Borel towers are algebraically independent even after factorial normalization; the complete joint linear family retains an infinite discrete polar spectrum with exact residue polynomial (3). Hence the natural Borel coordinate z does not yield a finite-dimensional linear differential system of the kind needed to invoke a G-function or algebraic-connection theorem. This is an analytic obstruction complementary to BorelBudget R2's native denominator lower bound. It does not imply that all weighted Padé approaches fail, does not transfer D-finiteness through the transcendental elliptic logarithm z(t), and does not prove any new p-primary finiteness instance. No arithmetic assumption was required beyond the previously registered geometric identification of the two original rows.

G1 remains: for every finite S there is p outside S with corank_Zp Sha(E_d/Q)[p^infty]=0 for at least one original d, with usual Kummer local conditions. G2 remains the same curve's zero Sha[p] outside a finite set and finite exceptional primaries. The cofinite double-failure assumption gives the native higher-layer integrality by upstream R32, but the analytic assertions here already hold without it; an arithmetic comparison separating height 4 from height 2 is still required.

Sources: 93e06dda/results/R33-algebraic-independence-of-the-two-original-difference-towers.md §1 (original fixed pole sets), GPT62-ShaPair-BernoulliNative-20261214-a61e/results/R1-fixed-bernoulli-native-series-and-linear-denominators.md (1), §5 (actual Bernoulli series and even Bernoulli formula). Distinct from the moving-b meromorphic difference towers of R33 and from the native factorial denominator lower bound of BorelBudget R2. No claim of exhaustive novelty over all other sessions.
