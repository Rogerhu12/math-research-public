# R1547 — 原 Fourier 边界值与同一 CM 谱分布

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-exact-native-fourier-boundary-value-and-its-common-cm-distribution-on-shrinking-spectral-intervals.md)。以下保留全部证明正文。

# The exact boundary value of the native additive Fourier coefficient and its common CM distribution on shrinking spectral intervals

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\mathcal O=\mathcal O_K$, $\Lambda=\Omega\mathcal O$, $M=90$, and the primitive finite character $\chi$ of the original differential. On $A_\lambda=\mathcal O/(\lambda)$ let $R_\lambda$ denote the one-$DG$, four-$J$ multiplicative convolution of additive transforms for $P_\lambda=\Omega/\lambda$ with the inverse-different character $\epsilon_\lambda(-ab)$ of [the table in both ordinary directions](../notes/2026-12-09-both-ordinary-directions-in-the-same-fourier-table-and-the-full-slope-three-bound-on-the-etale-direction.md). The level ideal $(\lambda)$ is prime to $90$, and we take large good residue characteristics. No condition on the number of factors, their splitting, or simultaneous occurrence of both primes above a split rational prime is imposed. Write $\varphi_\lambda=|A_\lambda^\times|$, $N_\lambda=\mathrm N(\lambda)$, and
$$
 \epsilon(\lambda)=\prod_{\mathfrak l^e\parallel\lambda}
                 (5/\mathbf F_{\mathrm N\mathfrak l})^e,\qquad
 C_\lambda=\epsilon(\lambda)\chi(\lambda)(\bar\lambda/\lambda)^3.
$$
The symbol is the quadratic character of the indicated finite field at $5$. In particular it is $+1$ at a good inert prime of residue degree two.

We use probability over the whole **unit** output index; keeping $\varphi_\lambda$ instead of $N_\lambda$ accounts for the unit densities even when the number of prime factors grows. Our actual atomic measure at this level is
$$
     \mathcal D_\lambda=\frac{C_\lambda}{\varphi_\lambda}
           \sum_{s\in A_\lambda^\times}
                  R_\lambda((-M)^5s^5)\,\delta_{\bar s\Omega/\bar\lambda}.
                                                                    \tag{1}
$$
The fixed $-M$ is a unit at all included ideals. Its role can be checked directly in the old transposition: pairing $[b]P_\lambda$ with $M\bar a\Omega/\bar\lambda$ gives $\epsilon_\lambda(Mab)$ and the subsequent $[M]^{-1}$ sends the transposed point to $\bar a\Omega/\bar\lambda$. Thus each old Fourier array is reindexed at $-Ma$. The formula for the transposition on nontrivial characters uses only the perfect pairing of the two CM kernels and the residues of the Kronecker section, without any hypothesis of cyclicity as an additive group. For units it gives
$$
 C_\lambda R_\lambda((-M)^5s^5)=\frac{\epsilon(\lambda)}{N_\lambda^2}
        \sum_{\substack{x_i\in A_\lambda^\times\\\prod x_i=s^5}}
           H(\bar x_0\Omega/\bar\lambda)\prod_{i=1}^4
                                     L(\bar x_i\Omega/\bar\lambda).  \tag{2}
$$
Here $H,L$ are the original completed functions of [the opposite comparison](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (4),(5). Their zero Fourier coefficients vanish by rotation. For $a\ne0$, in the basis $e_a(z)=\exp(2\pi i\,\operatorname{Tr}(\bar a z/(\Omega\delta)))$ and normalized complex Haar measure we have
$$
 h(a)=\widehat H(a)=c_H\chi(a)/a^2,\qquad
 l(a)=\widehat L(a)=\frac{c_L}{a}
           \left(\mathbf1_{M\mid a}-\frac13\mathbf1_{M/\bar\delta\mid a}\right)
                                                                    \tag{3}
$$
with the fixed nonzero constants of [the low-frequency comparison](../notes/2026-12-09-low-additive-frequencies-of-the-native-fivefold-multiplication-table-and-algebraic-tests-in-a-fixed-number-field.md). Put
$$
     B(n)=\sum_{\substack{a_0\cdots a_4=n\\a_i\in\mathcal O\setminus\{0\}}}
                               h(a_0)\prod_{i=1}^4l(a_i).
$$
All unit choices in this finite sum are retained.

## The true value on the line of conditional convergence

For a complex variable $w$ multiply the Fourier coefficients of both $H$ and $L$ in (3) by $(\mathrm N a)^{-w}$. For $\Re w>1/2$ the resulting two series converge absolutely. Let $\Gamma_\lambda^w(k)$ be (2) so deformed, integrated as in (1) against $\overline{e_k}$. For each fixed finite level it continues to a neighborhood of $\Re w\ge0$ with
$$
                \Gamma_\lambda^0(k)=\int\overline{e_k}\,d\mathcal D_\lambda.
                                                                    \tag{4}
$$
In fact for $z$ a nonzero sampled point, the multiplier $(\mathrm N a)^{-w}$ is the Mellin transform of the heat multiplier $\exp(-t\mathrm N a)$ divided by $\Gamma(w)$. Large $t$ gives exponential decay. Each original function is locally smooth at $z$, since the torsion order is prime to the old level and $z\ne0$. At small $t$ the heat transform is $H(z)+O_z(t)$, respectively $L(z)+O_z(t)$: this follows by Taylor expansion in a neighborhood of the point and Gaussian decay off it, with the global singularities integrable. Subtracting the constant gives continuation through $w=0$ and the stated values. The raw coefficient in (4) therefore occurs at the boundary of this *specific* absolute series.

Suppose all exponents $e$ in $(\lambda)$ are at least two, and $k$ is prime to $\lambda$. For $\mathfrak d\mid(\lambda)$ put
$$
 D_{\mathfrak d}(w;k)=
      \sum_{\substack{n\ne0\\ n\equiv(k/5)^5\bmod\mathfrak d}}
                     B(n)(\mathrm N n)^{-w}.
$$
At first this is used in the absolute half-plane. There one has the exact finite-level identity
$$
 \Gamma_\lambda^w(k)=\frac{N_\lambda}{\varphi_\lambda}
       \sum_{\mathfrak e\mid\operatorname{rad}(\lambda)}
         \frac{\mu_K(\mathfrak e)}{\mathrm N\mathfrak e}
                           D_{(\lambda)/\mathfrak e}(w;k).           \tag{5}
$$
To prove it, insert five characters into (2) and use $e_a(\bar x\Omega/\bar\lambda)=\epsilon_\lambda(-ax)$. Locally at $\mathfrak l^e$ the additive characters from CRT have a common unit in their argument; this cancels when the five corresponding frequencies are compared to $k$. In the deep unit Kloosterman sum with product $s^5$, use the four free product variables and also vary $s$. Last-digit orthogonality in these five variables requires equal $a_ix_i$ up to the common choice of the $s$ scaling, with their sum equal to $ks$ modulo $\mathfrak l$. Thus all $a_i$ must be units at this prime. This also deals with frequencies all divisible through the penultimate layer, without applying a primitive stationary formula to an imprimitive frequency.

For unit inputs the four-variable Hessian has determinant five up to squares. At even exponent the local stationary formula has factor $Q^{2e}$ and at odd exponent the same size times $(5/\mathbf F_Q)$, where $Q=\mathrm N\mathfrak l$. This holds over the unramified completion of degree one or two: successive lifts of a nonsingular root are unique, and the last quadratic Gauss sum in four variables contributes $(5/\mathbf F_Q)Q^2$. The square of the ordinary one-variable Gauss sum is $(-1/\mathbf F_Q)Q$, so the fourth power introduces no extra sign. The outer sign and norm in (2) remove these factors. One is left with a sum over all solutions $z^5=\prod_i a_i$ in the local unit ring, with additive phase $s(5z-k)$ up to a common unit. Averaging $s$ over the full unit group gives
$$
 \frac{\mathbf1_{\mathfrak l^e\mid 5z-k}
           -Q^{-1}\mathbf1_{\mathfrak l^{e-1}\mid 5z-k}}
             {1-Q^{-1}} .
$$
Since $5$ and $k$ are units and $e\ge2$, the map $z\mapsto z^5$ has unit derivative at $k/5$. Thus the numerator, summed over roots, is exactly the same pair of indicators for $\prod a_i-(k/5)^5$. This proves (5) after multiplying over all local rings.

Equivalently (5) is the *normalized primitive-character average* at conductor $(\lambda)$. The multiplicative inverse transform gives weight
$\bar\vartheta((k/5)^5)/(\varphi_\lambda\prod_{\mathfrak l\mid\lambda}(1-1/Q))$ to the product
$$
 \left(\sum_a h(a)\vartheta(a)(\mathrm N a)^{-w}\right)
             \left(\sum_a l(a)\vartheta(a)(\mathrm N a)^{-w}\right)^4 .
                                                                    \tag{6}
$$
Characters are zero on nonunits, and lower conductors cancel by the exact $1/Q$ factors in (5). Only $\vartheta(v)=v$ on $\mu_6$ survives in the sums over generators. Removing nonzero constants and the common six generators, the first factor is a unitary Hecke $L(1+w)$, with finite character $\chi\vartheta$ and angular type $a\mapsto |a|^2/a^2$. The second is a unitary Hecke $L(1/2+w)$ with finite character $\vartheta$ and angular type $|a|/a$, multiplied before its fourth power by
$$
 c_L\left(\frac{\vartheta(M)(\mathrm N M)^{-w}}{M}
       -\frac{\vartheta(M/\bar\delta)(\mathrm N(M/\bar\delta))^{-w}}
                      {3(M/\bar\delta)}\right).
$$
All fixed old exclusions are already carried by these factors or by $\chi$. They extend holomorphically through the line in (4), with polynomial growth in its imaginary coordinate on each fixed vertical strip and fixed finite conductor, by the Hecke functional equation and absolute convergence on the right. This also proves (5) at $w=0$ as analytic continuation of its precise primitive combination.

A useful sign check concerns rational $\lambda$ supported at split rational primes. A purely anticyclotomic $\vartheta$ then has inverse components on each pair of split primes. It is trivial on the rational diagonal, in particular at $-1$. Such a character cannot satisfy $\vartheta(-1)=-1$ required in (6). Projection to those characters cannot turn the four physical factors into a positive absolute fourth moment.

## Normalized averages in a shrinking neighborhood of the original coefficient

Choose $k'\in\mathcal O$ prime to $90$ and take $k=5M k'$. Assume the level contains $(k')$ and each of its support exponents is at least $v_\mathfrak l(k')+2$. This latter condition includes all newly introduced primes with $v_\mathfrak l(k')=0$. Define on primitive frequencies
$$
     m(k')=(5/\mathrm N(k'))\,\chi(k')\,\frac{\bar k'^{\,2}}{(k')^4},
                                                                    \tag{7}
$$
where $(5/\mathrm N(k'))$ is the quadratic Dirichlet character modulo five on the integer norm. For a unit this definition is independent of local choices. For these deep levels the following identity is true in the absolute half-plane and by continuation at $w=0$:
$$
 \Gamma_\lambda^w(5M k')=
        m(k')\,(\mathrm N k')^{-5w}\,\Gamma_{\lambda/k'}^w(5M).
                                                                    \tag{8}
$$
For a proof, at a prime of valuation $t=v_\mathfrak l(k')$ use first the average over the high digits of $s$ in the same local stationary calculation. A nonzero term requires that every $a_i$ is divisible by $\mathfrak l^t$ and has valuation exactly $t$. In detail, if the minimum among their valuations is smaller than $t$, the reduced stationary phase in four variables is either zero or has unit fifth-root phase incompatible with $k$ after averaging $s$; if larger, the primitive residual character from $k$ is incompatible, also when all five have valuation at least $e-1$. When that minimum equals $t$, all inputs must be units after division and the lower-level calculation applies. The four free unit lifts in (2) give $Q^{4t}$ and the lower stationary sum has size $Q^{2(e-t)}$. After including the normalizer, this leaves $(5/\mathbf F_Q)^t Q^{2t}$ times the lower-level calculation with its probability unit average. Equivalently choose a uniformizer multiplied by the local unit giving exactly $k'$ before stripping. Now write $a_i=k'b_i$ globally. Equation (3) and primeness to $90$ give the multiplier $\chi(k')/(k')^6$; the five spectral weights give $(\mathrm N k')^{-5w}$. The product of the local signs is $(5/\mathrm N(k'))$, and that of the norm factors is $(\mathrm N k')^2$. These are exactly (7). This argument keeps the two old complex constants and all $\delta$-divisibilities.

There is a fixed nonzero constant
$$
                                  B_* = B(M^5).                       \tag{9}
$$
Indeed in a factorization of $M^5$ write the four single-pole indices as $a_i=(M/\bar\delta)u_i$. Primitivity of $\chi$ forces $a_0$ a unit. There are four local choices at each of $2,5$, and the $\delta$ sum is $[X^8]((X-1/3)/(1-X))^4=16/27$. The four free global units have a common phase by $\chi(v)=v$ and the fixed product. This is the same explicit nonzero coefficient calculated in the low-frequency comparison.

Let $w_0$ be a Schwartz function on $\mathbf R$ with smooth Fourier transform
$\widehat w_0(\xi)=\int w_0(t)e^{-it\xi}dt$ supported in $(-1,1)$, and $\widehat w_0(0)=1$. For $0<c<1/2$ put $T=c\log N_\lambda$. Then for every sufficiently large level satisfying the above hypotheses one has the exact identity
$$
 \int_{\mathbf R} T w_0(Tt)\,\Gamma_\lambda^{it}(5Mk')\,dt
       =B_*\,m(k')\,
          \widehat w_0\!\left(\frac{\log\mathrm N((Mk')^5)}{T}\right).
                                                                    \tag{10}
$$
For $\Re w>1/2$ integrate the right side of (5) with $w+it$ in place of $w$, after (8), and interchange by absolute convergence. The Fourier cutoff kills all products with $\mathrm N((k')^5 n)>\exp T$. There are only finitely many other products. Both the finite expression and the integral of the primitive functions (6) continue to $w=0$; the rapid decay of $w_0$ dominates the polynomial vertical growth uniformly for $w$ on compact subsets at this fixed level. This proves the same finite cutoff identity at the original line without a uniform interchange in the conductor. A surviving $n$ in the lower level of (8) must satisfy $n\equiv M^5$ modulo $(\lambda/k')/\operatorname{rad}(\lambda/k')$. This modulus has norm at least $(N_\lambda/\mathrm N(k'))^{1/2}$. If $n\ne M^5$, then $\mathrm N(n-M^5)$ is at least this large, whereas from $\mathrm N((k')^5 n)\le \exp T$ it is $O_{k'}(1+N_\lambda^c)$. This is impossible at large level. For $n=M^5$ all local Ramanujan factors add to one with the probability normalization of (1). The remaining scalar is exactly (10).

We can choose $\widehat w_0=1$ near zero; then (10) is identically $B_*m(k')$ at all these large levels. Alternatively one can take $w_0\ge0$ by normalizing the squared absolute value of a Schwartz function with smooth Fourier transform supported in $(-1/3,1/3)$. In this case (10) converges to the same value. The width in the imaginary spectral parameter tends to zero at the explicit scale $1/\log N_\lambda$. Since the level may contain all prime ideals away from $90$ to increasing depths, the limiting coefficients (10), after $[5M]$ and the old primitive mask, give a *single nonzero finite-order complex distribution*: specify its coefficient at every primitive $k'$ by $B_*m(k')$ and zero at imprimitive indices. These coefficients are square summable because $|m(k')|=1/\mathrm N(k')$. We give a uniform finite-order bound so that this convergence also holds weakly on all smooth test functions. At a general frequency $k\ne0$, before applying the fixed $[5M]$ and old mask, split off the level part $\lambda_B$ supported at primes dividing $k$ for which $e\le v_\mathfrak l(k)+1$. Then $N_{\lambda_B}\le(\mathrm N k)^2$. In the finite Fourier sum obtained by the same $t$ cutoff, the crude local bound for the normalized Kloosterman and its unit average at this block is $N_{\lambda_B}^2$, by summing the four free variables in absolute value. This cutoff identity applies at every $k$: even without primitivity, the finite sum of heat-deformed factors at each level has polynomial vertical growth. For example each individual sampled factor is a finite linear combination of lattice progressions of (3), and after dividing their fixed gcds, finite character inversion gives Hecke series of fixed angular type; their functional equations give polynomial growth on fixed strips. The nonzero angular type excludes a pole in these individual series. Thus the integration argument preceding (10) still applies.

For the remaining level $\lambda_G=\lambda/\lambda_B$ each exponent satisfies $e\ge v_\mathfrak l(k)+2$. Put $d_G=\prod_{\mathfrak l\mid\lambda_G}\mathfrak l^{v_\mathfrak l(k)}$, of norm at most $\mathrm N k$. The local calculation for (8) requires the divisibility of $5^5 n-k^5$ by the prime-to-radical part of $(\lambda_G)/d_G$, an ideal of norm at least
$
                       N_\lambda^{1/2}(\mathrm N k)^{-3/2}.
$
It gives a factor of absolute value at most $(\mathrm N d_G)^2$ at this block: the normalized local Ramanujan values are $1,-1/(Q-1),0$. If $\mathrm N k\le N_\lambda^\eta$ with $\eta>0$ chosen so that $\max(c,5\eta)<1/2-3\eta/2$, then the cutoff $\mathrm N n\le N_\lambda^c$ implies $5^5n=k^5$ at all sufficiently large levels. The finitely many divisor tuples of this element, the bad blocks and the remaining factors are therefore bounded by a fixed polynomial in $1+\mathrm N k$, including absolute values of all summands. If $\mathrm N k>N_\lambda^\eta$, use the absolute bound $N_\lambda^2$ on all local factors and the number $O((1+N_\lambda^c)^5)$ of input tuples in the cutoff; each individual coefficient of (3) is bounded. This again gives a fixed polynomial in $1+\mathrm N k$. The zero frequency is zero by oddness. The bounds are uniform in the full level. Applying the fixed pushforward and the old mask preserves such a bound. The Fourier coefficients of a smooth function decay faster than every fixed polynomial, so dominated convergence now gives weak convergence in distributions on the complex torus. The common distribution agrees up to a nonzero scale and the fixed quadratic character of the norm with [the distribution characterized by the original primitive character and the CM traces](../notes/2026-12-09-a-finite-order-distribution-with-the-original-marked-character-and-the-spectral-test-distinguishing-the-native-five-factors.md), equation (4).

The congruence in (5) locates the unresolved terms for the isolated point $w=0$: they occur at product norms comparable to or larger than the norm of the prime-to-radical part of the level. The cutoff in (10) excludes them. In particular the full unit average at the small-product frequencies forces the five input valuations to be equal at every included prime. Its common spectrum therefore agrees with (7); the more general Dirichlet convolution on unequal valuations in the one-sided radial computation cannot be substituted for it. Neither the shrinking-interval identity nor the absolute series alone evaluates the unaveraged limiting boundary coefficient. A proof that the usual primary group is finite for infinitely many study primes would require a further input.
