# R2 — Pointwise N log log N factorial denominator lower bound at every sufficiently large truncation

2026-12-14. Strengthens R1 to a pointwise estimate, using the same actual original row and classical effective prime number theorem in the fixed progression 1 mod 4. No additional Sha assumption beyond the stated local input. Does not solve G1/G2.

## Theorem

With the original h_{j,d}=dV_{j,d}/dt, W_{j,d,s} and minimal rational common denominator Q(N) as in [R1](R1-native-factorial-borel-denominator-obstruction.md), and the same hypothesis that the original BernoulliNative (3) holds at all but finitely many ordinary primes, one has
$$\liminf_{N\to\infty}\frac{\log Q(N)}{N\log\log N}\ge\frac{s}{2}.$$
Thus the obstruction is not confined to a sparse subsequence of large N, nor to logarithmic mean. This applies unconditionally relative to the registered input to j=1,2, and under cofinite original usual-primary infinitude to j=3,4. The full normalization s=j cannot have exponential common denominators, even along any unbounded sequence of truncation orders. No assertion of a matching upper bound for Q is made.

## Proof

For a sufficiently large integer N put M=(N+1)/2, L=log M, and A=floor(L/(log L)^4). Fix a positive real constant B (which will be sent to infinity only after N→∞). For each integer a with 2≤a≤A put
$$x_a=M^{1/a},\qquad y_a=(M e^{-B})^{1/a}.$$
Use the actual ordinary primes p in (y_a,x_a], p≡1 mod 4. These intervals for distinct a are disjoint for all sufficiently large N: y_a>x_{a+1} is equivalent to L>B(a+1), and A=o(L). Their minimum lower endpoint obeys log y_A=(L-B)/A≥(1-o(1))(log L)^4. Consequently p exceeds all fixed exceptional primes and p>a+j uniformly in these windows for fixed j. The latter makes the binomial factor in R1 (3) a unit without any restriction on a modulo p. Also n_a=2p^a-1≤2M-1=N. R1 (4)–(5), for this same original row, now imply
$$v_p(Q(N))\ge s v_p((2p^a-1)!).$$
In fact for odd p, the exact Legendre floor sum is
$$v_p((2p^a-1)!)=\sum_{k=1}^a(2p^{a-k}-1)
=2\frac{p^a-1}{p-1}-a.$$
For a≥2 it is at least 2p^{a-1}-a=(2-o(1))p^{a-1} uniformly here, since a≤L and p≫L. This is why the a=1 window is omitted.

It remains to count these genuinely different primes with their actual factorial weights. Write θ_1(u)=Σ_{p≤u,p≡1 mod4} log p. The classical de la Vallée Poussin prime number theorem in a fixed arithmetic progression gives
$$\theta_1(u)=\tfrac12 u+O(u e^{-c\sqrt{\log u}})$$
with some fixed c>0 (modulus 4; any possible fixed exceptional real zero also contributes an error of this size for sufficiently large u). This standard unconditional estimate, e.g. the fixed-modulus PNT in Davenport's Multiplicative Number Theory, does not require GRH or any novel claimed theorem.

Throughout these intervals the relative error is bounded by ε_L=C exp(-c' (log L)^2), which is o(L^{-k}) for every fixed k. Partial summation, including both endpoints, yields
$$
\begin{aligned}
S_a&=\sum_{y_a<p\le x_a,\ p\equiv1(4)} p^{a-1}\log p\\
&=\int_{(y_a,x_a]}u^{a-1}d\theta_1(u)\\
&=\frac{x_a^a-y_a^a}{2a}+O(\varepsilon_L x_a^a)\\
&=\frac{M(1-e^{-B})}{2a}+O(\varepsilon_L M).
\end{aligned}
$$
Indeed, with E(u)=θ_1(u)-u/2, the partial-summation error is bounded by
$$|x_a^{a-1}E(x_a)|+|y_a^{a-1}E(y_a)|+(a-1)\int_{y_a}^{x_a}u^{a-2}|E(u)|du
\le 3\varepsilon_L x_a^a.$$
Thus the asymptotic for S_a is uniform in 2≤a≤A, since a ε_L→0. Notice that merely using a nonquantitative PNT with an unspecified error for shrinking relative intervals would not justify this step.

The prime sets are disjoint, and the one positive integer Q(N) must pay each of these separate rational valuations. Hence
$$
\begin{aligned}
\log Q(N)
&\ge s(2-o(1))\sum_{a=2}^A S_a\\
&\ge s(1-o(1))M(1-e^{-B})\sum_{a=2}^A\frac1a.
\end{aligned}
$$
The harmonic sum is log A+O(1) = log L-4log log L+O(1) = (1-o(1))log log N. Since M/N→1/2, for this fixed B,
$$\liminf_{N\to\infty}\frac{\log Q(N)}{N\log\log N}\ge \frac{s}{2}(1-e^{-B}).$$
Let B→∞. This proves the theorem for every row and every fixed s in the stated range.

## Consequence for the intended Padé step

Even if a sequence of specially chosen jet lengths N is used to accommodate the unknown characteristic-zero first nonzero jet of BernoulliNative R1, one cannot get a fixed exponential clearing denominator for the entire factorial-normalized coefficient system. This closes the possible sparse-subsequence escape from R1. It does not rule out a tailored weighted minor that pays fewer denominators, nor an analytic method for divergent arithmetic series that explicitly handles larger than exponential denominator growth. The proof supplies no success prime. G1 (infinitely many original usual-primary finite primes in the union of the two curves) and G2 (on one fixed curve cofinite p vanishing and finite exceptional primary parts) remain open.

Source of the actual local input: R1 §2 and GPT62-ShaPair-BernoulliNative-20261214-a61e/results/R1-fixed-bernoulli-native-series-and-linear-denominators.md (3). No external rank-two theorem is newly invoked.