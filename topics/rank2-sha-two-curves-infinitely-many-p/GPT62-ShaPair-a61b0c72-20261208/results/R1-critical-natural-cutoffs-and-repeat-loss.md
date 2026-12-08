# R1. Critical natural cutoffs and universal repeated-prime-power loss

2026-12-08. Complete analytic lemma and applications to the original absolute classes. No new successful research prime is asserted.

## 1. Inputs and notation

Use the original allowed good inert auxiliary primes q (q=3 mod 4, excluding fixed bad primes), n_q=(q-1)/2, and original absolute class C_q. Write h_q=ord(C_q), h'_q for its prime-to-fixed-exceptions part, and r_q for the order of the original coefficient class modulo the squarefree part of n_q outside the fixed exceptions. In particular r_q is not rad(h'_q). Use the fixed exception set from 93e06dda R5/R6 and a76c91d2 R1, enlarging it by finitely many primes if required for these comparisons.

References in this topic:
- Astra-ShaPair-93e06dda-20261205, R5/R6/R7, original usual-primary comparisons;
- GPT62-ShaPair-a76c91d2-20261208/results/R1-exact-abel-moment-threshold-and-original-radical-law.md, commit efdcd2c55c403c059e442032de15100304b2079d;
- GPT62-ShaPair-2e703ca1-20261206/results/R1-critical-order-tail-and-clipped-mean.md, commit 829d0a73dc4b3260d0cd71df0b0bba716c98adf4 (already treats clipped first moments and critical tail counting of full successful prime support; not re-proved here).

Let Z be the eligible primes with zero usual primary group on at least one of the two original curves, k_p the number of such curves, and lambda_p=(1-p^{-k_p})/(p-1). The registered arithmetic inputs are:
(i) h_q divides n_q;
(ii) for eligible p, if e=v_p(h_q)>0 and j=v_p(n_q), then p-primary finiteness on at least one curve and e<=max(j-A_p,0), where A_p is the minimum of the finite primary lengths, infinity if neither is finite; if p not in Z the finite nonzero primary length is at least two;
(iii) p divides r_q iff e=j>0, and for each fixed squarefree m outside the exceptions the relative natural density of m|r_q is the product of lambda_p over p|m.
These inputs refer to the actual original classes, not an independent random-prime model.

Write N(X) for the number of allowed q<=X and M_f(X)=sum_{q<=X}f(q)/N(X) when N(X)>0. Let
$$D(\epsilon)=\sum_q q^{-1-\epsilon},\qquad E_\epsilon f=D(\epsilon)^{-1}\sum_q f(q)q^{-1-\epsilon}.$$
The prime number theorem in the fixed progression gives N(X)~X/(2 log X) and D(epsilon)~(1/2)log(1/epsilon). The preceding a76c91d2 R1 proves, for alpha>0,
$$\lim_{\epsilon\downarrow0}E_\epsilon r_q^\alpha=L_\alpha=\prod_{p\in Z}(1+\lambda_p(p^\alpha-1)).$$
This is finite iff sum_{p in Z} p^{alpha-1}<infinity. Its finite-window lower bound also gives liminf_X M_{r^alpha}(X)>=L_alpha, interpreted as infinity if divergent. For 0<alpha<1, set u_p=0 for Z and the fixed exceptional primes and u_p=2 otherwise, and
$$F_\alpha(n)=\prod_{p\mid n} p^{\alpha(v_p(n)-u_p)_+}.$$
Then h_q^alpha<=F_alpha(n_q). The same preceding R1 proves
$$\lim_{\epsilon\downarrow0}E_\epsilon F_\alpha(n_q)=U_\alpha=\prod_{p\text{ odd}}\left(1+\frac{p^\alpha-1}{p^{u_p}(p-1)(1-p^{\alpha-1})}\right).$$
Again U_alpha is finite under the stated summability on Z. These are Abel results; a76c91d2 explicitly did not deduce a pointwise natural mean upper bound at the critical summability endpoint.

## 2. Transfer to log-log density of natural cutoffs

Lemma. Let f>=0. Suppose E_epsilon f tends to a finite L and liminf_{X to infinity} M_f(X)>=L. For a fixed X_0 sufficiently large,
$$\lim_{Y\to\infty}\frac1{\log\log Y}\int_{X_0}^{Y}|M_f(x)-L|\frac{dx}{x\log x}=0.$$
In particular liminf_X M_f(X)=L, and for each eta>0 the cutoffs where |M_f(x)-L|>eta have zero relative log-log measure density.

Proof. Partial summation (or Tonelli, since f>=0) gives the probability measure
$$d\mu_\epsilon(x)=D(\epsilon)^{-1}(1+\epsilon)N(x)x^{-2-\epsilon}\,dx$$
on [2,infinity), with E_epsilon f=int M_f dmu_epsilon. Take M_f=0 where N=0. The mass on each fixed bounded interval tends to zero. The deficit (L-M_f)_+ is bounded by L and is at most any prescribed eta once x is sufficiently large. Hence its integral tends to zero. Integrating |M_f-L|=M_f-L+2(L-M_f)_+ proves that its mu_epsilon integral tends to zero. Now set epsilon=1/log Y. For X_0<=x<=Y, x^{-epsilon}>=exp(-1); the PNT lower bound on N and the upper bound D(epsilon)<<log log Y show dmu_epsilon(x)>=c dx/(x log x log log Y) with a fixed c>0. The claimed limit follows. The assertion about liminf follows since the complementary set of each eta-deviation set has arbitrarily large cutoffs; the measure-density assertion follows by Markov. QED.

Apply to f=r_q^alpha in the finite case of section 1. This proves the exact critical natural-cutoff limit in log-log L1, without any extra convergence rate for the sum over Z. In particular the natural liminf is the Abel Euler product. It does not prove a bound at every large cutoff.

For the full order use the majorant F_alpha above. Write g=F_alpha*mu, with mu the arithmetic Möbius function (F_alpha is regarded as a multiplicative function on odd positive integers). Its local increments are nonnegative. For every fixed odd m, m|n_q has natural relative density 1/phi(m), by the PNT in the fixed progression q=1 mod 2m and q=3 mod 4. Finite truncation in the nonnegative divisor expansion F_alpha(n_q)=sum_{m|n_q}g(m) gives liminf M_{F_alpha}(X)>=sum_m g(m)/phi(m)=U_alpha. The lemma therefore also applies to F_alpha, for 0<alpha<1 when U_alpha is finite. Since h_q^alpha<=F_alpha(n_q) pointwise,
$$\frac1{\log\log Y}\int_{X_0}^Y (M_{h^\alpha}(x)-U_\alpha)_+\frac{dx}{x\log x}\longrightarrow 0.$$
Consequently liminf M_{h^alpha}<=U_alpha and for each eta>0 the upper deviations beyond U_alpha+eta have zero log-log density. This conclusion uses no assertion of independence of moving moduli.

## 3. An ordinary natural mean endpoint with logarithmic summability

Lemma. Suppose f(q)=sum_{m|n_q} b(m) I_m(q), where b>=0, 0<=I_m<=1 and for each fixed m the relative natural mean of 1_{m|n_q} I_m(q) tends to d_m. Assume
$$\sum_{m\ \mathrm{odd}}\frac{b(m)(1+\log m)}{\phi(m)}<\infty.$$
Then M_f(X) tends to sum_m b(m)d_m.

Proof. For odd m<=sqrt X, Brun–Titchmarsh for q=1 mod m and N(X)>>X/log X gives a uniform relative count <=C/phi(m) (m=1 is trivial). For m>sqrt X, the congruence q=1 mod 2m has at most X/(2m) positive prime candidates, since q=1 is not prime. The relative count is <=C log X/m; for m>(X-1)/2 it is zero. Hence the contribution of m>sqrt X is at most
$$C\log X\sum_{m>\sqrt X}\frac{b(m)}{m}\le 2C\sum_{m>\sqrt X}\frac{b(m)\log m}{m}\longrightarrow0.$$
The part T<m<=sqrt X is uniformly bounded by C sum_{m>T}b(m)/phi(m), tending to zero as T grows. For m<=T use the fixed-m limits before taking T to infinity. This proves the assertion. QED.

For f=r_q^alpha, expand over squarefree divisors of r_q with b(m)=product_{p|m}(p^alpha-1) for m squarefree supported on Z, and zero otherwise; b(1)=1. Take I_m(q)=1_{m|r_q}; d_m=product_{p|m}lambda_p. For any nonnegative multiplicative w with w(1)=1 and finite Euler product, Tonelli gives
$$\sum_m w(m)\log m=\sum_p\log p\left(\sum_{k\ge1} k w(p^k)\right)\prod_{\ell\ne p}\left(1+\sum_{k\ge1}w(\ell^k)\right).$$
For w=b/phi, only k=1 contributes, w(p)=(p^alpha-1)/(p-1) on Z. Thus the hypothesis of the lemma holds if
$$\sum_{p\in Z}p^{\alpha-1}\log p<\infty.$$
The ordinary natural moment then converges to L_alpha. This requires no fixed positive power saving in the summability exponent.

For F_alpha use b=g. Its nonzero prime-power increments occur at k>=u_p+1 and are
$$g(p^k)=(p^\alpha-1)p^{\alpha(k-u_p-1)},\qquad
\sum_{k\ge1}\frac{g(p^k)}{\phi(p^k)}=
\frac{p^\alpha-1}{p^{u_p}(p-1)(1-p^{\alpha-1})}.$$
For 0<alpha<1 the ratio of successive nonzero w(p^k)=g(p^k)/phi(p^k) is p^{alpha-1}<=3^{alpha-1}<1. The k-weighted sum is at most C_alpha times the unweighted sum, since u_p is 0 or 2. On Z the unweighted sum is O_alpha(p^{alpha-1}); off Z and exceptions it is O_alpha(p^{alpha-3}); the finitely many exceptions are harmless. The same logarithmic summability ensures the lemma applies with I_m=1 and d_m=1/phi(m). Hence M_{F_alpha}(X)->U_alpha and limsup_X M_{h^alpha}(X)<=U_alpha. In the divergent case of unweighted summability the lower bound of a76c91d2 already gives divergence of the natural radical and full moments. No pointwise upper bound under mere unweighted critical summability is claimed here.

## 4. Uniform control of the repeated-prime-power loss

Without ANY summability hypothesis on Z, set B_q=h'_q/r_q. This is a positive integer. Indeed, for eligible p with j=v_p(n_q)>0 and e=v_p(h'_q), the exponent of p in r_q is 1 if e=j and 0 otherwise. If e=j then e-1=j-1; otherwise e<=j-1. Thus
$$B_q\mid n_q/\operatorname{rad}(n_q).$$
This is an elementary comparison of actual coefficient classes at prime powers; it does not replace r_q by rad(h'_q).

For 0<alpha<1 define G_alpha(n)=(n/rad(n))^alpha. It has the same divisor expansion as in section 3 but with u_p=1 for every odd p. Its Euler local increment sum is
$$a_{p,\alpha}=\frac{p^\alpha-1}{p(p-1)(1-p^{\alpha-1})}=O_\alpha(p^{\alpha-2}).$$
Because alpha<1, both sum a_{p,alpha} and sum a_{p,alpha} log p converge, even by comparison with all positive integers. The weighted k-sum bound is unchanged, now with u_p=1. The lemma proves
$$M_{G_\alpha(n_q)}(X)\longrightarrow V_\alpha=\prod_{p\text{ odd}}(1+a_{p,\alpha})<\infty.$$
In particular, limsup_X M_{B^\alpha}(X)<=V_alpha; also limsup_{epsilon downarrow0} E_epsilon B^alpha<=V_alpha, by partial summation of the convergent natural majorant mean (or the uniform Abel divisor bound from a76c91d2). Markov gives
$$\limsup_{X\to\infty}\frac{\#\{q\le X:B_q>T\}}{N(X)}\le V_\alpha T^{-\alpha},$$
and the identical Abel upper bound. Moreover, log B_q<=B_q^alpha/alpha, so the mean logarithmic loss is bounded. For primes p>Y alone, put G_{alpha,>Y}(n)=product_{p>Y}p^{alpha(v_p(n)-1)_+}; the identical lemma gives its ordinary natural mean minus 1 equal in the limit to product_{p>Y}(1+a_{p,alpha})-1=O_alpha(Y^{alpha-1}), by bounding the tail by the sum over all integers >Y. Thus the expected contribution in this majorant from remote repeated powers tends uniformly to zero in the limiting natural mean. No independence between B_q and r_q is assumed.

## 5. Scope

These refinements distinguish critical Abel convergence, convergence along log-log almost all natural cutoffs, and ordinary convergence under logarithmic summability. The universal loss bound does not imply a new successful p or divergence of the original moments. In particular no direction is established from nonvanishing of an auxiliary object to the original usual-primary finiteness beyond the registered arithmetic inputs. Both final goals remain open.