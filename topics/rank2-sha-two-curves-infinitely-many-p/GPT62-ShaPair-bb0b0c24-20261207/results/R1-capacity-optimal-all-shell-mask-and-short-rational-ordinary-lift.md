# R1 — All-shell selector capacity and near-linear rational pure ordinary lifts

Status: proved intermediate result. This does not prove any new successful study prime. We sharpen the degree and arithmetic coefficient bounds of GPT62-ShaPair-7733c3a2-20261207 R1, sections 2–3 (commit 2454fc4abe086c98d6486b93bf476c954aa55d58, blob 1c088f068f81f8959bf166abe670590c6ff9c1f6), not its direct-limit description. For the exact physical lattice and full signed Fourier formula use GPT62-ShaPair-f6c28d71-20261207 R1, section 2 (18fdfe5da072d072dd8a93d6ec494ec8dd07d7ce). Both proofs were read in full. Keep their original split study prime restrictions, coefficient DVR O, uniformizer p>=5, physical variable t and marks. Write c=p^(p-1), T_e=c^e(1+p Z_p), S={0} union all T_e, S_+=c S. All valuation statements below have v_p(p)=1. The two original elliptic curves and local conditions are unchanged.

## 1. Monic selectors on the entire nonunit shell union

Put l(r)=ceil(log_p(r+1)), r>=0. There exist monic F_r in Z[t] of degree r with all roots in S intersect Z, such that

    v_p(F_r(x)) >= r-l(r)-2     for every x in S.                 (1)

Construction: F_0=1, F_1=t. For r>=2 let m=ceil(r/p), n=r-m, and define

    F_r(t) = product_(i=0)^(n-1)(t-1-p i) * c^m F_m(t/c).

This is monic integral, since it is the product of linear factors with integral roots; m<r. On T_0 all scaled roots have positive valuation, so their factors are units. For x=1+p z, z in Z_p, the first n factors have total valuation at least n+v_p(n!). In fact any n consecutive residue classes modulo p^j have at least floor(n/p^j) hits of the specified class, which proves the factorial bound for every z (and at a zero the inequality is automatic). Legendre's formula gives

    n+v_p(n!) = p n/(p-1) - s_p(n)/(p-1)
              >= p n/(p-1)-l(n)
              >= r-l(r)-2,

because n>= (p-1)r/p-1. On S_+, the first n factors are units and the induction bound for the scaled factor gives (p-1)m+m-l(m)-2 >= r-l(r)-2. The bases are immediate, including x=0. Thus (1) holds on every shell with no depth cutoff.

In particular

    W_r(t)=c^r F_r(t/c)

is monic integral, W_r(0)=0 for r>=1, is a unit on T_0, and satisfies

    inf_(x in S_+) v_p(W_r(x)) >= p r-l(r)-2.                     (2)

## 2. Optimal leading constant for a monic all-shell selector

For any monic polynomial W over Q_p (indeed over C_p) of degree r, if v_p(W(x))>=A for every x in S_+, then

    r >= A/p.                                                   (3)

Here the monicity matters; this is not a bound for arbitrary rational or scaled selectors.

Proof. Let mu give mass (p-1)/p^(e+1) to T_e, with the uniform probability on 1+p Z_p transported to that shell; {0} has mass zero. For each y in S define the potential I(y)=integral v_p(x-y) d mu(x). At y in T_0 the other shells contribute zero, and conditional on T_0 the expectation is 1+sum_(j>=1)p^-j=p/(p-1). Hence I(y)=1. On S_+ use the identity of measures

    mu = ((p-1)/p) mu_0 + (1/p) [c]_* mu,

where mu_0 is uniform probability on T_0. For y in S_+ the first term contributes zero, and I(y)=((p-1)+I(y/c))/p. This proves I=1 at each nonzero shell by induction. For y=0 the expectation is (p-1) sum_e e (p-1)/p^(e+1)=1. All these integrals are finite; the single possible equality point has measure zero.

For y outside S, choose x_0 in S maximizing v_p(x_0-y), possible since S is compact and disjoint from y. For every x in S, v_p(x-y)<=v_p(x-x_0): if the latter is below v_p(x_0-y) use the ultrametric equality, otherwise use maximality of x_0. Thus I(y)<=1 even for algebraic or C_p roots outside S. For the pushforward of mu to S_+, the same bound becomes p-1+1=p. Factor W into its r linear factors; monicity and integration give integral v_p(W)<=p r. The pointwise lower bound A proves (3). Together (2)–(3) yield minimum monic degree A/p+O(1+log_p(A+1)/p), uniformly in p>=5. For example the upper bound uses the least r>=1 with p r-l(r)-2>=A, whose difference from A/p is bounded by 1+(l(r)+2)/p. This is the capacity of the *complete* nonunit shell union; it does not merely use a bounded collection of positive shells.

## 3. Mahler interpolation without the previous linear Taylor loss

For a>=1 put

    b(n)=n+v_p(n!)-1-floor(log_p n), n>=1,
    N=min{n>=1 : b(n)>=a}-1,
    d=1+floor(log_p N),
    r=min{j>=1 : p j-l(j)-2>=a+d}.

Then N>=1. The function b(n) is strictly increasing: its increment is 1+v_p(n+1) minus the increase (0 or 1) in floor(log_p n); when the floor increases n+1 is a positive power of p and v_p(n+1)>=1. It tends to infinity. These choices give

    N=(p-1)a/p + O(1+log_p(a+1)),
    r=a/p + O(1+(1+log_p(a+1))/p).

Indeed b(n)<=p n/(p-1), while b(n)>=p n/(p-1)-2l(n)-1. Also b(2a+4)>=a (use floor(log_p n)<=(n-1)/2 for p>=5); thus N<=2a+3, which bounds the logs in these estimates. For r use minimality and l(j)<=j; r<=a+d+4, and when r>1 the failed inequality at r-1 bounds p r by a+d+l(r-1)+2+p. The constants above can be taken absolute. In particular N+r<=a+O(1+log_p(a+1)), improving the previous pa/(p-1)+O(log a) pure lift bound at fixed p.

Use W=W_r from (2). On T_0 write L(t)=log(t)/log(1+p) (the actual unit coordinate). The analytic function f(t)=L(t)/W(t) has expansion at t=1,

    f(1+z)=sum_(m>=1) C_m z^m,
    v_p(C_m)>=-1-floor(log_p m).

Indeed W(1) is a unit, so the inverse series of W(1+z) has coefficients in Z_p; the coefficients of log(1+z)/log(1+p) satisfy the bound, which weakens monotonically with m. Put g(x)=f(1+p x) and Newton coefficients

    B_n=Delta^n g(0), 
    A_n=B_n/(p^n n!)=sum_(m>=n) C_m p^(m-n) S(m,n),

where S(m,n) is the integer Stirling number of the second kind. The formula follows by termwise finite differences of the uniformly convergent series, using Delta^n x^m at 0 = n! S(m,n). For n>=1 the displayed sum converges, and

    v_p(A_n)>=-1-floor(log_p n).

Indeed m-floor(log_p m) is nondecreasing; each summand has the stated bound. In particular A_n is integral up to the single logarithmic loss, rather than the full factorial denominator. As f(1)=0, the n=0 term is zero. Define Q_n(t)=product_(i=0)^(n-1)(t-1-p i). For t in T_0, v_p(Q_n(t))>=n+v_p(n!). Therefore

    f(t)=sum_(n>=1) A_n Q_n(t)     on T_0.

To justify equality, the sum converges uniformly by the bound b(n) on terms, and at t=1+p j for every nonnegative integer j it is just the finite Newton interpolation identity; continuity gives equality on T_0. By the choice of N, truncation after N agrees with f modulo p^a on all of T_0. This factorial saving is why no fixed-p linear loss above a is needed when the all-shell selector is used.

Now replace each A_n for n<=N by a rational representative a_n=p^-d z_n with z_n an integer in [0,p^(a+d)), chosen to satisfy v_p(a_n-A_n)>=a. This is possible by the bound on A_n and because all coefficients are in Q_p. The products Q_n have integer coefficients, so this replacement preserves the approximation on T_0 and loses no precision there. Define the rational polynomial

    H(t)=W(t) sum_(n=1)^N a_n Q_n(t).

Its degree is at most N+r. On T_0 it is L(t) mod p^a since W is a unit. On S_+ all Q_n(t) are integral and all a_n belong to p^-d Z_p, while W(t) is divisible by p^(a+d), so H(t)=0 mod p^a there. We have H(0)=H(1)=0 exactly.

## 4. Rational height and denominator

The same construction satisfies

    p^d H in Z[t],
    log max(1, ||p^d H||_1) = O(a log(p(a+1))),                 (4)

where || ||_1 is the coefficient sum of absolute values and constants are absolute. Proof: ||Q_n||_1<= (2+pN)^N for n<=N; the sum in p^d H has norm at most N p^(a+d)(2+pN)^N. To bound ||W||_1, let r_e=ceil(r/p^e) until it first reaches 1, and n_e=r_e-r_(e+1) at levels before that. These are exactly the counts of nonzero roots in the recursive definition, with one final zero root. The identity for iterated ceilings holds for integer r,p by the definition of ceiling. In W the nonzero roots at level e are c^(e+1)(1+p i), i<n_e. Their contribution to log ||W||_1 is at most the sum of log(1+absolute root), hence at most

    (p-1) log p * sum_e (e+1)n_e + r log(2+p r).

We have sum_e n_e=r-1 and sum_e e n_e=sum_(j>=1)(r_j-1)<=r/(p-1), with r_j=1 beyond the last level. Consequently log ||W||_1<=p r log p+r log(2+p r). If r=1, W=t and this cost is zero. If r>=2, minimality implies a+d>p-3, so p=O(a+1); the estimate on r then gives p r=O(a+1). Combining with N=O(a+1), d=O(1+log_p(a+1)), proves (4). This estimate controls the actual constructed rational polynomial, not just the p-adic norm of one arbitrary lift.

## 5. Transfer to the actual Fourier packet and completion boundary

The polynomial H satisfies integral differences on *every* actual T_e. Hence it belongs to the physical L from f6 R1 (1). H/p^a is an invariant: on the unit shell its difference is the logarithmic difference divided by p^a, and under scaling t -> (1+p)t the logarithm increases by 1; on every other shell H is zero mod p^a. Its shell coordinates in 7733 R1 (1) are precisely h_0=1/p^a mod O and h_e=0 for e>0. It has exact order p^a because that coordinate does. By the full Fourier formula (4) of 7733 R1, retaining the genuine own-p reindexing at all norms, we obtain

    Theta[H] = gamma D mod p^a

coefficientwise, with the same unit gamma=(p-1) from its log normalization. There are no extra Frobenius directions in this lift. The original two marked readouts are gamma times the original B_i=M'_i(0) at this precision (as in that result's meromorphic comparison). We have changed neither the original theta packet nor the two mark functionals. In particular the pure ordinary cyclic subgroup is already present in degree a+O(1+log_p(a+1)), with rational log height (4) and only a p^d coefficient denominator.

The monic degree lower bound (3) is sharp in leading order for the auxiliary selector, not asserted for all possible pure lifts. The latter may use different constants on different shells, and (3) does not directly constrain such polynomials. No uniform meromorphic pole cap or global CRT mask height has been proved here; the height in (4) is for H in the physical weight variable, not the modular form or its q-expansion after common CRT. The two true B_i still carry the same original single marked line. Thus there is no inference of infinitely many successful study p, no replacement of an original mark by a freely chosen test, and neither original usual Sha goal has been achieved.
