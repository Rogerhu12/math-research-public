# R1 — Length-stratified radical moments and uniform remote nonoptimal-support bounds

**Proved analytic intermediate result, using the registered original-cycle arithmetic inputs specified below.** No new successful study prime and no new lower bound independent of the ground primary lengths is asserted.

## 1. Actual objects and arithmetic inputs

Let q run over the original good inert auxiliary primes q=3 mod 4, with the same fixed bad primes omitted. Put n_q=(q-1)/2, h_q=ord(C_q) for the original absolute cycle, and h'_q its part prime to the fixed finite exceptional set S_0 (enlarged to include p<=5). Write j_p(q)=v_p(n_q), e_p(q)=v_p(h'_q). For eligible p put
$$A_p=\min_{d=137,219}\log_p|\Sha(E_d/\mathbf Q)[p^\infty]|,$$
assigning infinity to an infinite primary before taking the minimum. Let S={p:A_p<infinity} and Z={p:A_p=0}. The usual Kummer conditions are unchanged.

The registered inputs are:
* 93e06dda R5/R6, in particular the full-depth original comparison: $0\le e_p(q)\le(j_p(q)-A_p)_+$, with right side zero for infinite A_p. Finite nonzero A_p is even by Cassels--Tate on the finite usual primary.
* GPT-ShaPair-2e703ca1-20261206 R1, commit 829d0a73dc4b3260d0cd71df0b0bba716c98adf4, section 2: for each p in S, each exact depth j>A_p, a sufficient event on one fixed minimizing color gives e_p=j-A_p with conditional relative natural density c_p, independent of j, with $1-2/(p-1)\le c_p\le1$. For any fixed finite collection of distinct p the sufficient events are independent conditional on the specified exact depths. We only need c_p>=1/2; we do not assume independence of arbitrary nonoptimal events. The later exact optimal density results are not needed.
* GPT62-ShaPair-a76c91d2-20261208 R1, commit efdcd2c55c403c059e442032de15100304b2079d, section 2: uniform Abel divisor bound for odd m,
$$\mathbb P_\epsilon(m\mid n_q)\le C/\varphi(m),\quad 0<\epsilon\le1/2,$$
with fixed-m limit 1/phi(m). Here $\mathbb E_\epsilon$ uses weights $q^{-1-\epsilon}$ divided by their sum over the original q. That proof is the Brun--Titchmarsh estimate integrated from m to infinity, not a moving-field Chebotarev estimate.
* GPT62-ShaPair-a61b0c72-20261208 R1, commit 23d7b61d784d6d3c3189f328b3282f43d9a2602b, section 3: the natural divisor-mean lemma under $\sum b(m)(1+\log m)/\varphi(m)<\infty$. We give its short proof below for the precise majorants used here.

The squarefree coefficient reduction r_q in a76c91d2 R1 detects only e_p=j_p>0, and is NOT the radical of h'_q. We study the latter, including the actual nonzero, nonunit coefficients. For any fixed subset T of S put
$$D_T(q)=\prod_{p\in T,\ e_p(q)>0}p.$$
In particular $D_S=\operatorname{rad}(h'_q)$. All products at an individual q are finite.

## 2. The two-sided joint support bound

For a finite set J contained in T, define $P_J(q)$ to be the event that all p in J divide D_T(q). By the arithmetic inequality this implies $m_J\mid n_q$, where $m_J=\prod_{p\in J}p^{A_p+1}$. Thus its upper natural density, and upper limiting Abel density, are at most
$$\prod_{p\in J}\ell_p,\qquad \ell_p=1/\varphi(p^{A_p+1})=\frac{p^{-A_p}}{p-1}.$$
For the lower bound prescribe independently exact depths $j_p\ge A_p+1$. The density of exact positive depth j at p is $p^{-j}$, by subtracting two fixed CRT progressions. The joint exact-depth density is the product, since the inert condition is at 4 and the p are odd. On the simultaneous sufficient events the joint density is $\prod c_pp^{-j_p}$ and all p occur in D_T. Sum over a finite rectangle of depths, using disjointness, then let the rectangle grow. This proves for both averaging conventions
$$
\prod_{p\in J}c_p\ell_p
\ \le\ \liminf \mathbb P(P_J)\
\le\ \limsup\mathbb P(P_J)\
\le\ \prod_{p\in J}\ell_p. \tag{1}
$$
For Abel limits one uses that each fixed event with a natural density also has the same Abel density by partial summation (as in a76c91d2 R1). No assertion about density of arbitrary nonoptimal events is necessary.

## 3. Sharp Abel boundedness criterion, all positive moment exponents

For any fixed real alpha>0 set $u_p=(p^\alpha-1)\ell_p$. Then
$$
\prod_{p\in T}(1+c_pu_p)
\ \le\ \liminf_{\epsilon\downarrow0}\mathbb E_\epsilon D_T^\alpha\
\le\ \limsup_{\epsilon\downarrow0}\mathbb E_\epsilon D_T^\alpha\
\le\ \prod_{p\in T}(1+u_p). \tag{2}
$$
All products may be infinite. The lower bound also holds for the ordinary natural liminf.

Proof: expand the product over primes as a sum over finite subsets J with nonnegative coefficients $\prod_{p\in J}(p^\alpha-1)$. Restricting to a fixed finite prime window and using (1) gives the lower bound before letting the window increase. For the upper bound use the pointwise arithmetic majorant
$$
G_T(n)=\prod_{p\in T}\left(1+(p^\alpha-1)1_{p^{A_p+1}\mid n}\right),\qquad D_T(q)^\alpha\le G_T(n_q).
$$
In its divisor expansion $G_T(n)=\sum_{m\mid n} b(m)$, the coefficient is multiplicative, with $b(1)=1$, $b(p^{A_p+1})=p^\alpha-1$ on T, and zero at every other positive prime power. Thus
$$\sum_m b(m)/\varphi(m)=\prod_{p\in T}(1+u_p).$$
If this converges, the uniform Abel divisor bound in section 1 gives a summable dominating series, so fixed-m limits yield the exact limit of the majorant mean equal to that product. If it diverges, the upper bound is trivial. This proves (2).

Since c_p is bounded below by 1/2 and $u_p$ is comparable to $p^{\alpha-A_p-1}$ with constants depending only on alpha (uniform in A_p), the exact criterion is
$$
\boxed{\limsup_{\epsilon\downarrow0}\mathbb E_\epsilon D_T^\alpha<\infty
\quad\Longleftrightarrow\quad
\sum_{p\in T}p^{\alpha-A_p-1}<\infty.} \tag{3}
$$
In the divergent case both Abel and natural means tend to infinity. For convergence of the product, use $\log(1+u)\le u$; for divergence, either infinitely many factors have u>=1 or use $\log(1+u)\ge u/2$ for u<=1. This criterion permits arbitrary alpha>0, unlike the full-order fractional-moment criterion: at a given p the radical contains no unbounded prime-power factor.

## 4. Ordinary natural mean and a uniform positive-length bound

Write N(X) for the number of allowed q<=X; N(X)~X/(2 log X). For m<=sqrt X, Brun--Titchmarsh gives a uniform relative count of m|n_q at most C/phi(m). For m>sqrt X, since q=1 mod 2m and q!=1, the count is at most X/(2m), hence relative count at most C log X/m; it is zero for m>(X-1)/2. Consequently if $\sum_m b(m)(1+\log m)/\varphi(m)<\infty$, the portion from m>sqrt X is bounded by $2C\sum_{m>\sqrt X} b(m)\log m/m=o(1)$, and the portion from Y<m<=sqrt X by $C\sum_{m>Y} b(m)/\varphi(m)=o_Y(1)$. The fixed-m CRT density finishes the convergence of the majorant's natural mean.

For our b, the nonnegative multiplicative expansion gives by Tonelli
$$
\sum_m\frac{b(m)\log m}{\varphi(m)}
=\sum_{p\in T}(A_p+1)\log p\,u_p\prod_{\ell\in T,\ell\ne p}(1+u_\ell).
$$
Thus the ordinary upper bound of (2) is valid if
$$\sum_{p\in T}(A_p+1)p^{\alpha-A_p-1}\log p<\infty.\tag{4}$$
We do not assert the natural upper bound at the unweighted critical boundary.

Now put $T_+=S\setminus Z$. For p in T_+, A_p>=2. Uniformly, even without knowing T_+, 
$$D_{T_+}(q)^\alpha\le \prod_{p>5}(1+(p^\alpha-1)1_{p^3\mid n_q}).$$
For 0<alpha<2 this majorant has convergent ordinary natural mean, since the local sum is $(p^\alpha-1)/\varphi(p^3)=O_\alpha(p^{\alpha-3})$ and its log-weighted sum converges by comparison with all integers. Hence
$$
\limsup_{X\to\infty}\operatorname{mean}_{q\le X}D_{T_+}(q)^\alpha
\le \prod_{p>5}\left(1+\frac{p^\alpha-1}{p^2(p-1)}\right)<\infty. \tag{5}
$$
The same bound holds in the Abel limit. Restricting both products to p>Y shows that the limsup of the mean of the corresponding remote radical to the power alpha minus 1 is $O_\alpha(Y^{\alpha-2})$. In particular the relative upper density of any such remote prime occurring is $O(Y^{-2})$: use the union of p^3|n_q, split at p=X^{1/6}, apply Brun--Titchmarsh below and sum the elementary bound $O(\log X\sum_{p>X^{1/6}}p^{-3})=o(1)$ above, then use $\sum_{p>Y}1/\varphi(p^3)=O(Y^{-2})$. This pays the full moving-prime tail without assuming anything about the successful set.

## 5. A higher exponent for actual nonoptimal prime support

Define, on T contained in S,
$$
U_T(q)=\prod_{\substack{p\in T:\ e_p(q)>0\\ e_p(q)<j_p(q)-A_p}}p.
$$
This retains the actual nonoptimal support; its definition uses the ground lengths, not a new arithmetic class. Every included prime satisfies $p^{A_p+2}\mid n_q$, since all exponents are integers. In particular on T_+, $p^4\mid n_q$. Exactly the preceding majorant proof, now with b(p^4)=p^\alpha-1 and all other positive powers zero, gives for 0<alpha<3
$$
\limsup_{X\to\infty}\operatorname{mean}_{q\le X} U_{T_+}(q)^\alpha
\le\prod_{p>5}\left(1+\frac{p^\alpha-1}{p^3(p-1)}\right)<\infty. \tag{6}
$$
The identical Abel estimate holds. The remote version (p>Y) minus 1 has mean limsup $O_\alpha(Y^{\alpha-3})$. The remote inclusion probability has upper limit $O(Y^{-3})$, using the split at p=X^{1/8} for the p^4 divisor events. On all of S (including Z), the same argument with p^2 proves uniform moments of U_S for 0<alpha<1. There is no asserted converse for U: the nonoptimal event could be absent.

Equations (5),(6) improve the exponent range for the actual **radical support** on positive-length primaries, not for the full order h'_q/r_q. The earlier repeat-loss bound for the full order at alpha<1 is untouched. In particular taking alpha=2 in (6) is legitimate for the nonoptimal positive-length radical, even though it is not legitimate in (5).

## 6. Length strata and a direct actual fixed-depth test

For every nonnegative even integer a, take T={p in S:A_p>=a} and alpha=a+1. Then $p^{\alpha-A_p-1}=p^{a-A_p}$ equals one on the length-a stratum and is <=p^-2 elsewhere. Therefore (3) says that the Abel mean of this radical to power a+1 is bounded exactly when the length-a stratum is finite. This equivalence holds also for boundedness of the ordinary natural mean: if the stratum is finite, (4) holds because for A_p>=a+2,
$$(A_p+1)p^{a-A_p}\le C_a p^{-2}$$
(by writing A_p=a+2+b and bounding (a+3+b)3^{-b}), and $\sum p^{-2}\log p<\infty$. If the stratum is infinite, (2) gives natural divergence. In particular the *actual radical of the full eligible order*, not just the coefficient quotient, satisfies
$$
\limsup_{X\to\infty}\operatorname{mean}_{q\le X}\operatorname{rad}(h'_q)<\infty
\quad\Longleftrightarrow\quad Z\text{ is finite}. \tag{7}
$$
This is a first moment on the radical; the analogous first moment on the full order does not have this property.

There is also a direct test which does not require knowing A_p to define the observable. Fix any integer a>=0, and set
$$V_a(q)=\prod_{\substack{p\notin S_0:\ j_p(q)=a+1,\ e_p(q)>0}}p^{a+1}.$$
Every included prime has A_p<=a. If the latter set is finite, V_a is pointwise bounded by its fixed prime product. If it is infinite, take any finite subset J of that set, prescribe j_p=a+1 at each, and use the simultaneous sufficient events. By the fixed exact-depth law, their joint density is at least $\prod_{p\in J} c_p p^{-a-1}$. Expanding V_a into nonnegative subset terms, as in section 3, gives a natural and Abel liminf at least
$$\prod_{p\in J}(1+c_p(1-p^{-a-1})).$$
Since c_p>=1/2, these products grow without bound as J increases. Thus boundedness of either average of V_a is exactly finiteness of {p:A_p<=a}. This uses only one fixed auxiliary depth and no assumed independence for moving fields. It cannot detect an infinite set with unbounded lengths and all bounded-length strata finite by testing a single a.

## 7. Scope

The analytic results are proved for the original C_q comparisons, not for a replacement random model. Neither (3), (7), nor the fixed-depth test supplies an independent divergent lower bound or a new successful p. The primary lengths in (3) remain unknown. In particular even an infinite successful set can have all fixed length strata finite. The original first completion gate is still the unbounded distinct support of the actual C_q or equivalently the original nonvanishing on every full finite-exclusion progression; the second gate still requires one fixed original curve with cofinite zero primaries and finite remaining primary groups. Neither is completed.
