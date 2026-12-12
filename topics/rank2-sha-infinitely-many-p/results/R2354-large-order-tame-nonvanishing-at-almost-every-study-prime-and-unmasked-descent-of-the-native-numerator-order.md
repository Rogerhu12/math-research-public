# R2354 — Large-order tame nonvanishing at almost every study prime and unmasked descent of the native numerator order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-large-order-tame-nonvanishing-at-almost-every-study-prime-and-unmasked-descent-of-the-native-numerator-order.md)。以下保留全部证明正文。

# Large-order tame nonvanishing at almost every study prime and unmasked descent of the native numerator order

Let $K=\mathbf Q(\sqrt{-3})$, $C=s_{225}$, $V=a_{5625}/a_{5625}(0)$ in their common degree-$90$ physical marking. Write $c_i,v_i$ for their full derivatives and $q_i=c_i/v_i$. For a retained prime $p$ put $e=p-\chi_{-3}(p)$ and $M=e/6$. The six-compatible tame character group is cyclic of order $M$. Use the [ordinary convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) and, in the inert case, the [individual primitive wild comparisons](../notes/2026-12-12-the-same-global-scalar-in-the-inert-rubin-quotient-and-every-primitive-wild-tame-angle.md). Finite wild conductors in the inert statement are the positive even local conductor exponents of that comparison.

**Theorem.** Outside a relative density-zero set of each type, for $P<p\le2P$, every tame character of order
$$
                         d>\sqrt P\,(\log P)^5
 \tag{1}
$$
has the following property for both curves simultaneously. At ordinary $p$, the central critical Hecke value is nonzero at that character and at every one of its finite wild twists. Both actual physical tame centers are nonzero in characteristic zero. At inert $p$, all the individual primitive Hecke values at the indicated positive even conductors are nonzero for every wild twist of the specified conductor. The latter assertion concerns the finite wild values. The inert signed interpolation does not identify its zero-wild center with these values. At most $p^{1/2+o(1)}$ tame characters per prime lie outside (1).

Moreover, for at least a fraction $1/2-o(1)$ of the primes of each type in this dyadic interval there is a prime divisor $r>\sqrt P(\log P)^5$ of $M$. Put $g=M/r$. For the original numerator gcd
$$
 G(L)=\gcd_{a\ge1,\ q_{6La}\ {\rm defined}}
                      |\operatorname{num}q_{6La}|_{\rm ret}
$$
one has at **all** depths $k\ge0$
$$
 v_p G(gp^k)=0,\qquad
 v_p\left(\frac{G(Mp^k)}{G(gp^k)}\right)=\nu_{p,k+1}.
 \tag{2}
$$
Here $\nu_{p,h}$ is the true minimum in the native ball of valuation $h$. Every retained prime $t\ne r$ dividing this integer quotient has $r\mid e_t/6$. Thus the original quotient retains the entire native valuation while removing every exterior prime below $6r-1$, with the sole possible exception $r$. It uses only the actual numerators.

## Small unit witnesses and all large-order orbits

Choose a fixed $D$ clearing all Hurwitz denominators. The actual targets $c_{6i}$ never vanish, and the reference $v_{6i}$ is nonzero for all sufficiently large $i$ by [the physical progression theorem](../notes/2026-12-12-the-physical-split-prime-eigencharacters-and-two-sided-growth-of-the-original-rational-weight-quotient-on-each-fixed-native-row.md). For $Y=\sqrt P/(\log P)^2$ form the product of all nonzero $Dc_{6i},Dv_{6i}$ for $1\le i\le Y$. The Gaussian bound gives logarithmic size $O(Y^2\log(2Y))$. Therefore at most $O(Y^2)$ primes of $(P,2P]$ divide it. Off this common exceptional set, both readings are units at all nonmissing indices in this window.

Fix $d$ as in (1), $h=M/d$. Tame exponents $6ha$ for $(a,d)=1$ have order exactly $d$. Use primes $a$ in $[B\log P,2B\log P]$ in each of the two reduced classes modulo three. For a sufficiently large fixed $B$, in each class there is a prime not dividing $d$: the product of all primes in the class in this interval exceeds $2P$ by the fixed-modulus prime number theorem. These two weights satisfy $ha\le Y$, grow beyond the finite missing reference entries, and $0<6ha<p-1$. Both corresponding physical branches are units on their entire open disks, by the [genuine interior center calculation](../notes/2026-12-12-additive-shift-independence-of-the-actual-theta-ratios-and-many-distinct-unit-tame-centers.md). Explicitly the ordinary reductions are the small full derivative times a unit period. At an inert place the Lie derivative of the tame cyclic generator is a unit at these interior weights; dividing by it gives the reduction of the actual coefficient series. Hence the target and reference outputs are units at every finite wild character of either witness branch.

The genuine squares give nonzero individual ordinary critical values at these test characters, including the pure tame characters. Positive conductor Katz interpolation has nonzero ramified local factor there. The inert primitive-value comparison gives nonzero individual values at every indicated wild twist of each witness. To pass to other characters of the same order we use Galois equivariance of vanishing for the **complex critical values**. The fixed CM ideal characters take values in $K$. For an automorphism fixing $K$, the theta newform of the finite twist is taken to the theta newform of the conjugate finite twist. Shimura's equivariance of its weight-two central modular symbol, up to nonzero periods, preserves vanishing. This is the conjugacy step for type-$(1,0)$ Hecke characters in [Jia, introduction](https://arxiv.org/pdf/2412.05867), independent of any fixed-ramification nonvanishing theorem.

For characters of order $d$, the image of the automorphisms fixing $K$ on $\mu_d$ is the full group $(\mathbf Z/d)^\times$ if $3\nmid d$, and its subgroup of exponents $1$ modulo three if $3\mid d$. Indeed $K=\mathbf Q(\mu_3)$ has conductor three. The two chosen multipliers meet every orbit. The same automorphisms can fix any prescribed wild character of order $p^m$: prescribe exponent one modulo $p^m$ by CRT, including the condition modulo three when required. Thus all finite twists claimed in the theorem have nonzero complex critical values. At ordinary pure tame characters the actual square and its nonzero interpolation factors transfer this characteristic-zero nonvanishing back to the physical centers. Conjugacy is used only for nonvanishing; preservation of a unit at the originally chosen place is not required. Finally $\sum_{d\mid M,\,d\le\sqrt P(\log P)^5}\varphi(d)\le\sqrt P(\log P)^5\tau(M)=p^{1/2+o(1)}$.

## A prime-order rollback in the actual gcd

We give the prime count for both retained types. In the primes $p$ of one fixed reduced class modulo six, write $M=(p-\sigma)/6$, $\sigma=\chi_{-3}(p)$. Average $\log M=\log P+O(1)$. The mean contribution of the first powers of primes $s\le\sqrt P/(\log P)^B$ to $\log M$ is $(1/2+o(1))\log P$ for a sufficiently large absolute $B$. For $s>3$, the extra condition is one reduced class modulo $6s$, of relative density $1/(s-1)$. Apply Bombieri–Vinogradov with one extra logarithm for the factor $\log s$, and $\sum_{s\le x}\log s/(s-1)=\log x+O(1)$. The two small primes contribute $O(1)$ to the first powers. See [Gallagher's proof of the mean value theorem](https://doi.org/10.1112/S002557930000231X). Up to $\sqrt P(\log P)^5$ the remaining first powers have mean contribution $O(\log\log P)$ by Brun–Titchmarsh, summing $\log s/(s-1)$ over this logarithmic window.

Higher powers together have bounded mean up to $s^a\le P^{1/3}$ by Brun–Titchmarsh for modulus $6s^a$ (using $6s^a$ also for $s=2,3$), and $\sum_{s,a\ge2}\log(s)/\varphi(s^a)<\infty$, where $s$ ranges over primes. Above this threshold use the elementary bound $O(P/s^a+1)$. The tail $\sum_{s^a>P^{1/3},\,a\ge2}\log(s)/s^a=o(1)$ and the total logarithmic weight of prime powers with $a\ge2$, $s^a\le2P$, is $O(\sqrt P\log^2P)$. After division by the prime count this is $o(\log P)$. The primes $r$ above the threshold of (1) therefore account on average for $(1/2+o(1))\log P$. Each $M$ contains at most one of them, and contributes at most $\log(2P)$. This proves the asserted lower proportion.

The unit witness for $d=r$ supplies a nontrivial tame branch that is a unit for both physical rows. At every depth there are positive weights divisible by $6gp^k$ in this branch by CRT. Their true ratios are units; the ordinary positive Euler corrections have valuation zero. This gives the first equality of (2). The native minimum gives the second. For a retained $t$ the [true overlap identity](../notes/2026-12-12-a-power-saving-for-the-proper-tame-overlap-of-the-original-numerator-gcd-and-a-logarithmic-gap-before-its-saturated-exterior-primes.md) says that the valuation at argument $L$ depends only on $\gcd(L,e_t/6)t^{v_tL}$. For $t\ne r$ and $r\nmid e_t/6$ the two arguments in (2) have identical local divisors. This proves the support assertion.

## Exact slopes when all proper tame layers are removed

For any fixed retained $p$ write $b\in\mathbf Z/M$ for the tame label, with physical exponent $6b$, and let $m_b$ be the difference of the characteristic-zero orders of the target and reference coefficient series at their tame centers. The two nonzero analytic series exist in every branch by the cited ordinary and inert results. Negative differences are allowed. In particular $m_0=d_p$ is the native multiplicity. For $g\mid M$ put
$$
 \delta(g)=\max(0,\min_{b\in g\mathbf Z/M}m_b).
$$
There is an integer $c(g)$ such that, for all sufficiently large $k$ at this fixed $p$,
$$
                   v_p G(gp^k)=(k+1)\delta(g)+c(g).
 \tag{3}
$$
Indeed near zero on a branch the meromorphic ratio equals $T^{m_b}$ times an analytic nonvanishing factor of fixed valuation. At a six-divisible positive integer weight $n$ on the branch $v_p(T)=1+v_p n$. The ordinary Euler factor at such positive readings is a unit. On inert branches this is the quotient in the common cyclic generator, so its evaluation at the marked dilation has the same ratio as the two full Lie derivatives. Inside $n\in6gp^k\mathbf Z$ arbitrarily deep radii and the least radius $k+1$ occur at each eligible tame label by CRT. For a pole the reduced numerator reaches valuation zero at sufficiently deep samples. A nonzero order-zero value gives a constant nonnegative numerator valuation near the center. If all orders are positive, the minimum is eventually obtained at radius $k+1$ in one of the finitely many branches of least order, with the smallest intercept. This proves (3).

Consequently the true integer
$$
       Q_k=\frac{G(Mp^k)}
                   {\mathop{\rm lcm}_{s\mid M,\ s\ {\rm prime}}
                                             G((M/s)p^k)}
$$
has eventually affine native valuation, of slope
$$
                    d_p-\max_{s\mid M,\ s\ {\rm prime}}\delta(M/s).
 \tag{4}
$$
If this slope is zero, one entire prime-order tame subgroup, including its $s-1$ nontrivial characters, has $m_b\ge d_p$. In particular if the native derivative vanishes, each of the $s$ target series in that subgroup has a zero of order at least two. At ordinary $p$ the pure tame critical values of all these target branches then vanish. Outside the common exceptional set, $s$ must be at most $\sqrt P(\log P)^5$ at both types, because for larger $s$ there is an actual unit branch already before Galois conjugation. Formula (4) distinguishes the transfer of multiplicity to proper tame centers from complete retention in the actual primitive quotient. It does not determine $m_0$ on infinitely many primes.
