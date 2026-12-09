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


## 补证：四个保原极的真代数参考与未平均非零复极限

完整补证原稿见 [来源笔记](../notes/2026-12-09-four-algebraic-references-preserving-the-native-ordinary-pole-and-a-nonzero-unaveraged-complex-limit.md)。以下保留全部证明正文。

# Four algebraic reference functions preserving the native ordinary pole and giving a nonzero unaveraged complex limit

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\mathcal O=\mathcal O_K$, $\Lambda=\Omega\mathcal O$, $M=90$. Fix the original $f=DG$, with its complete primitive finite character $\chi$ and its Néron differential. In the genuine transposed formula let $H,L$ be the $f,J$ functions in [the native opposite comparison](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), where $J=-y/x$. The normalized Fourier coefficients are $h(a),l(a)$ of [the spectral-boundary comparison](../notes/2026-12-09-the-exact-native-fourier-boundary-value-and-its-common-cm-distribution-on-shrinking-spectral-intervals.md), (3). In particular the nonzero number $B_*=\sum_{\prod a_i=M^5}h(a_0)\prod_{i=1}^4 l(a_i)$ uses the full old $\delta$ factor.

Here we keep $f$ itself in the first slot. The four copies of $J$ are replaced by the same explicitly defined rational elliptic function $J_{d,\lambda}$ over a *fixed number field*. Its poles and degree depend on the auxiliary integer $d$; its labels include the actual Fourier-level isogeny $\lambda$. Its residue at the native origin is exactly $1/d$. At every sufficiently large ordinary marked prime $p\nmid d$ prime to the fixed data, the connected pseudomeasure for this reference equals $d^{-1}$ times the original one plus a bounded integral measure. Consequently the fourth-order pole-cancellation condition for the original $f$ is unchanged for these four reference slots. At growing finite ideals the actual unaveraged, zero spectral-parameter additive coefficient for this family has a nonzero complex limit. The auxiliary denominator of the family is included below.

## An even algebraic weight on the auxiliary grid

Fix an even $b\ge4$. Let $\mathcal A$ be all possible indices in any of the four $l$ slots of the nonzero summands of $B_*$. This is a finite set closed under negation, since unit choices may be transferred between factors. Choose a fixed integer $d_0$ coprime to $90$ sufficiently large that the elements of $\mathcal A$ have distinct, nonzero classes modulo $d_0\mathcal O$. Put $F_0=K(E[d_0],\mu_{d_0})$. With the additive characters $e_a$ of the spectral-boundary comparison, define the fixed periodic function
$$
 U(z)=\sum_{\alpha\in\mathcal A}\alpha^b T_{b,-\alpha,d_0}(z),\qquad
 T_{b,k,d_0}(z)=\frac1{d_0^2}\sum_{C\in E[d_0]}
                         \overline{e_k(C)}F_b^c(z+C),
$$
where $F_b^c(z)=[w^{b-1}]\exp(-w\bar z/A_\Lambda)\Theta(z,w)$ and $A_\Lambda=\operatorname{area}(\Lambda)/\pi$. This is even by parity of $b$ and of the index set. It is Lipschitz, including at the finitely many translated origins: the only nonsmooth local term is a constant times $\bar z^{\,b-1}/z$. Its mean is zero. Its torsion values lie in the coordinate field over $F_0$, by the connection-function formula and the torsion division identity of [the fixed-field tests](../notes/2026-12-09-low-additive-frequencies-of-the-native-fivefold-multiplication-table-and-algebraic-tests-in-a-fixed-number-field.md). The continuous value at $O$ of $F_b^c$ is the appropriate regular coefficient of $\zeta(w)$.

More precisely, with normalized complex Haar,
$$
  \widehat U(a)=-\frac1{\Omega^b a^b}
           \sum_{\substack{\alpha\in\mathcal A\\a\equiv-\alpha\bmod d_0}}
                                  \alpha^b\quad(a\ne0).
                                                                    \tag{1}
$$
Indeed the $\partial_{\bar z}$ multiplier is $-2\pi i a/(\bar\Omega\delta)$ and the nonconstant Fourier coefficient of $\partial_{\bar z}Z$ is $1/A_\Lambda$. Since $A_\Lambda=|\Omega|^2\sqrt3/(2\pi)$ with the chosen orientation, this gives $\widehat Z(a)=-1/(\Omega a)$. Using $-A_\Lambda\partial_{\bar z}F_b^c=F_{b-1}^c$ gives (1). In particular $\widehat U(-\alpha)=-\Omega^{-b}$ for **all** participating $\alpha$, without approximation.

For $d$ coprime to $90d_0\mathrm N(\lambda)$ put
$$
 \bar U_d=d^{-2}\sum_{B\in E[d]}U(B),\qquad
 w_B=d^{-2}(1+U(B)-\bar U_d),\qquad
             F_d(R)=\sum_{B\in E[d]} w_B L(R+B).                     \tag{2}
$$
Thus $w_B=w_{-B}$ and $\sum w_B=1$ identically. Torsion away from $p$ introduces only fixed bad denominators into $U(B)$ at a good marked $p\nmid d$: a nonzero prime-to-$p$ torsion point and its nonzero prime-to-$p$ old translates have nonzero reduction, and $Z$ at each is integral by the division identity using $l,l-1$ both units and $l\equiv1$ modulo the torsion order. The possible origin coefficient is fixed. Hence the $w_B$ are all $p$-integral, uniformly in $d$.

## Finite inversion of the whole old table

Write $S=Md$. The function $F_d$ is a periodic completed elliptic function with simple poles in $E[S]$. Let $r_T$ be its residue at $T$, including zero for a regular point. Then
$$
                 r_O=0,\qquad \sum_{T\in E[S]}r_T=M.                \tag{3}
$$
The first follows since $L$ is regular at $O$, its other possible poles lie in $E[M]$, and $d$ is prime to $M$. For the second, $L(R)=Z(MR)-\delta^{-1}J((M/\delta)R)$: the first term has total residues $M$, and the meromorphic second term has total zero. The weights have total one. Thus (3) applies even though $F_d$ is not meromorphic; its antiholomorphic linear derivative has the value corresponding to this total. Also $F_d$ is odd.

Define the nondegenerate old pairing $e_S(T,Y)$ to be the residue phase of $\Psi_Y(SR)$ at $R=T$, so that the residue there is $e_S(T,Y)/S$. Equivalently, using lattice lifts it is $\exp((\overline{ST}Y-ST\bar Y)/A_\Lambda)$, from translation of the quasi-periodic sigma quotient; the opposite convention merely changes both Fourier signs in the inversion below. Define
$$
 v_Y=\frac1S\sum_{T\in E[S]} r_T\,e_S(T,[\lambda]Y)^{-1},
             \qquad J_{d,\lambda}(z)=\sum_{Y\in E[S]}v_Y Z(z+Y).
                                                                    \tag{4}
$$
Here $[\lambda]$ permutes the full $S$-torsion. By (3) and orthogonality, $\sum_Y v_Y=S r_O=0$ and $v_0=M/S=1/d$. Also $v_{-Y}=v_Y$. The antiholomorphic part cancels in (4); this is a rational, odd function on the original elliptic curve. Its constant Laurent term at $O$ is zero. The roots $e_S$ are values of the algebraic Weil pairing or its inverse, and the old residues of $L$ are rational constants on its specified CM subgroups. Thus the construction is Galois-equivariant over $F_0$: all shifts, their weights and their pairing labels are simultaneously permuted by Galois, including $[\lambda]$. The function descends to $F_0(E)$.

For a unit Fourier index the full finite transform of $J_{d,\lambda}$ is exactly $\bar\lambda^{-1}F_d(R)$ in the scale $R=[S]^{-1}Q$ of the original transposition. To verify this, the $Y=0$ contribution is $v_0 Z(SR)$, and every nonzero $Y$ contributes $v_Y\Psi_{\lambda Y}(SR)$ before division by $\bar\lambda$. The residues of their sum at each $T$ are exactly $r_T$ by (4). Its antiholomorphic derivative is that of $v_0 Z(SR)$, namely $-v_0 S/A_\Lambda=-M/A_\Lambda$, which equals that of (2). The difference is a constant holomorphic function on the torus. Both sides are odd, hence the constant is zero. This proof uses the actual old isogeny permutation, including when $\lambda$ is not trivial on the new torsion.

The native marked simple pole has therefore survived with the explicit unit $1/d$. Indeed subtract $d^{-1}J$ from (4). The new residue array has total zero and its coefficient at $O$ vanishes. All of its other points have nonzero prime-to-$p$ reduction and the coefficients are integral for $p$ outside the fixed exceptions, $p\nmid d$. By zeta addition the rational slopes at these points have the same principal term at the origin with integral regular coefficients in the good formal parameter. Their common principal term cancels. The constants $Z(Y)$ are integral as above. Thus $J_{d,\lambda}-d^{-1}J$ has an integral bounded Amice measure in the connected chart, for every such $d,\lambda$. At any fixed choice of this reference its simple Mellin pole at the original inverse first-power character has unchanged order, since its leading coefficient is multiplied by $1/d$. In particular testing $DG$ against four such references requires the same fourth-order vanishing there. Under this vanishing, the finite products are integral even with different $d,\lambda$ chosen at each depth: expand the four references and use the integrality of $D J^j$, $0\le j\le4$, on the entire connected residue ring in the mixed interpolation theorem. This last implication only uses integrality of the bounded terms, which is uniform; it does not infer the converse from an arbitrary moving diagonal subsequence.

## The genuine unaveraged coefficient

Use the inverse-different convention of the spectral-boundary comparison and write $R_\lambda^{(d)}$ for (1) of the two-direction table with the four copies of $J_{d,\lambda}$. Put $C_\lambda=(5/\mathrm N\lambda)\chi(\lambda)(\bar\lambda/\lambda)^3$ as there. The normalized additive coefficient at $k_0=5M$ is
$$
 Y_\lambda(d)=\frac{C_\lambda}{\varphi_\lambda}
        \sum_{s\in A_\lambda^\times}
           R_\lambda^{(d)}((-S)^5d^{-1}s^5)\,
                   \overline{e_{k_0}(\bar s\Omega/\bar\lambda)} .     \tag{5}
$$
The inverse of $d$ in the index is taken modulo $\lambda$. The original first-slot transposed function at the $S$ scale is $H(dR)$, since its level is still $M$. Replace only its unit input $x_0$ by $d x_0$ in the multiplicative constraint. The factor $d^{-1}$ in (5) precisely restores the constraint $\prod x_i=s^5$ after this substitution. Thus (5) is the same finite operator as (1),(2) of the spectral-boundary comparison, with *unchanged* $H$ and with the four last slots $F_d$. All coefficients before the complex argument in (5), and the additive-character values at the nodes, are algebraic. Over $F_0$ they use the actual $\lambda$-division coordinates and the corresponding cyclotomic roots. In particular no growing $d$-division field needs to be adjoined to the result. If $\lambda$ has just one prime orientation above $p$, the fifth-power reindexing under Galois further gives the same single orientation for the final additive coefficient as in the original full table.

Let $\lambda$ tend to infinity with all its support exponents at least two and all prime divisors prime to $90d_0$. This includes full rational grids and levels with an increasing number of primes. Choose any $d$ as above with $d\ge N_\lambda^3$. Then
$$
                     \lim_\lambda Y_\lambda(d)
                            =(-\Omega^{-b})^4 B_*\ne0 .               \tag{6}
$$
There is no averaging in an imaginary spectral parameter in this formula.

Here are the estimates justifying the limit. Put $F(R)=\int(1+U(t))L(R+t)\,dt$ with normalized Haar. At all unit nodes,
$$
             |F_d(R)-F(R)|\ll (\sqrt{N_\lambda}+\log(2d))/d .        \tag{7}
$$
Partition a fundamental torus into cells of diameter $O(1/d)$ around its $d$-torsion points. The $\ell^1$ error in averaging the bounded Lipschitz weight alone is $O(1/d)$, including $\bar U_d$. A pole in the $L$ factor has size $O(1/r)$ and gradient $O(1/r^2)$ at distance $r$. Off the cells meeting an $O(1/d)$ neighborhood of the finitely many poles, the annular gradient estimate gives $O(\log(2d)/d)$. The integral of the near cells is $O(1/d)$. Their nearest possible sampled distance is $\gg1/(d\sqrt{N_\lambda})$: after multiplication by $Md$ a difference of the sampled point from a pole is a nonzero point of $E[\bar\lambda]$, whose minimum distance is a fixed multiple of $N_\lambda^{-1/2}$. Thus the finitely many near samples, each with weight $O(d^{-2})$, cost the first term of (7). The grid correction $\bar U_d$ multiplies a uniformly bounded discrete mean once $d\ge N_\lambda^3$, by the same estimate with constant weight. In particular $F_d$ is bounded uniformly at these nodes. The absolute sum of the coefficients in the normalized finite operator acting on five bounded functions is at most $N_\lambda^2$, by counting four free units for each $s$. Thus (7), applied in each of the four slots, changes (5) by $o(1)$.

It remains to pass to the limit for $H,F,F,F,F$; the first slot still has only borderline absolute Fourier decay. For $a\ne0$ one has $\widehat F(a)=l(a)\widehat U(-a)=O(|a|^{-b-1})$, and $\widehat F(0)=0$. For any fixed four characters in these last slots, the norm of the resulting functional on the first bounded slot is at most
$$
 \frac{N_\lambda}{\varphi_\lambda}
       \prod_{\mathfrak l\mid\lambda}(1+1/\mathrm N\mathfrak l)
                         \,\|H\|_\infty
             \ll (1+\log N_\lambda)^2\|H\|_\infty.                  \tag{8}
$$
Indeed use the finite Fourier expansion of the first slot on its grid, with any bounded values at the unused nonunit nodes. The critical calculation requires all four input characters to be units at every prime, or gives zero since $k_0$ is primitive. Otherwise each term in the Ramanujan expansion imposes one residue class on the *first* additive frequency modulo $\lambda/\mathfrak e$, $\mathfrak e\mid\operatorname{rad}\lambda$. Summing its discrete coefficients on that class is a normalized first-grid Fourier coefficient on the subgrid for $\lambda/\mathfrak e$, of magnitude at most the mean of $|H|$ on the subgrid. This proves (8). The product estimate follows by comparison with $\zeta_K(1+1/\log(2N_\lambda))$: the changes in its logarithmic Euler factors on the finitely many included primes have bounded sum, by $\sum_{\mathfrak l\mid\lambda}\log(\mathrm N\mathfrak l)\le\log N_\lambda$.

Take $X=N_\lambda^{1/50}$. By (8) the four $F$ slots may be truncated at $|a|\le X$ at a total cost $O((1+\log N_\lambda)^2 X^{1-b})$. For the first slot one can use a trigonometric polynomial of frequencies $O(X)$ with vanishing mean absolute error, uniformly on every subgrid in (8), even after its logarithmic factor. For explicit bounds take convolution with a smooth periodic approximate identity whose Fourier cutoff is $X$, whose absolute mass is bounded and whose tails are rapidly decreasing on the scale $1/X$ (periodize a Schwartz inverse transform equal to one near zero in frequency). The finitely many old singularities of $H$ are bounded conical terms. Outside disks of radius $X^{-1/3}$ their first derivatives are $O(X^{2/3})$, which suffices for pointwise error $O(X^{-1/3})$ there, after enlarging the disks by a fixed factor to treat the tails. This local bound follows also directly from the finite zeta products in the native opposite comparison, (4): the sole nonholomorphic singular term at a marked pole is bounded and proportional to $\bar z/z$ in a translated coordinate, with derivative $O(1/|z|)$. The bounded error on the disks has mean $O(X^{-2/3}+(\mathrm N(\lambda/\mathfrak e))^{-1})$ by the plane lattice disk count. Every such sublevel has norm at least $N_\lambda^{1/2}$. Thus (8), applied to this mean error and the bounded Fourier $\ell^1$ norm in the four other slots, again costs $o(1)$.

In the five finite polynomials the product index now has norm $O(X^{10})=o(N_\lambda^{1/2})$. The same Ramanujan congruences force this product to equal $M^5$ exactly. For sufficiently large $X$ the smooth multiplier on each first-slot divisor of $M^5$ is identically one; the other four coefficients there equal $l(a)(-\Omega^{-b})$ by (1). The probability normalization gives weight one on this product. This proves (6).

## Descent of a full numerical output and its identified limit

One may also descend the *whole number* to a field independent of both $\lambda$ and $d$. Fix a good inert rational prime $\ell$ prime to $90d_0$ and take $d$ to be the first power of $\ell$ at least $N_\lambda^3$. Restrict to levels prime to $\ell$. Take a sufficiently large fixed integer $D_0$ divisible by $90,d_0,\ell$ and all finitely many excluded residue characteristics. Choose a sufficiently large even integer $e$. In (5) replace the additive character by the algebraic value $T_{e,-1,D_0}([5M]\bar s\Omega/\bar\lambda)$, retaining every prefactor and unit index. Denote this value by $Y_\lambda^{\rm alg}$. Galois over
$$
                           F=K(E[D_0],\mu_{D_0})
$$
reindexes the point and the raw array simultaneously. Indeed on $E[\bar\lambda]$ a scalar of the Galois action multiplies the point, and its fifth power, with the same conjugate-coordinate convention as in (2), reindexes the output of the five transposed factors. Formula (4) is already invariant in $F_0(E)$. Therefore $Y_\lambda^{\rm alg}\in F$ at every finite level, with no $E[d]$ or variable $\lambda$-division field in the final scalar.

Along the net that includes every allowed prime ideal with arbitrarily large exponents, the exact limit is
$$
 \lim Y_\lambda^{\rm alg}
       =-B_*\Omega^{-(4b+e)}
               \sum_{k\equiv1\bmod D_0\mathcal O}
                              \frac{\bar k^2}{k^{4+4b+e}}
                         \ \in\ \pi_{\mathbf R}^{-2}
                                   \overline{\mathbf Q}^{\,\times},   \tag{10}
$$
where $\pi_{\mathbf R}$ denotes the real circular constant. Here is the convergence argument. First replace $F_d$ by $F$ of the integral convolution in the previous section (as a function; the number field in (10) is fixed separately). Bound (7) times $N_\lambda^2$ and the bounded fixed output test again gives $o(1)$. For a fixed $k\equiv1\bmod D_0$ the local valuation calculation in (8) of the spectral-boundary comparison forces $a_i=k b_i$ at the diagonal, with $\prod b_i=M^5$. For each $l$ slot, (1) now gives
$\widehat U(-kb_i)=-\Omega^{-b}k^{-b}$, since $k\equiv1\bmod d_0$. The remaining change in $h(a_0)\prod l(a_i)$ and the stationary normalizer gives $(5/\mathrm N k)\chi(k)\bar k^2/k^4=\bar k^2/k^4$ on this congruence class. In the outgoing test the Fourier frequency is $-k$, with coefficient $-\Omega^{-e}k^{-e}$. These are exactly the terms of (10).

For completeness one needs a uniform bound in $k$ to sum the outgoing test. We give it for the limiting smoothed inputs $H,F,F,F,F$, since the replacement estimate above was already uniform as an error in the whole bounded output test. The finite additive coefficients at $5Mk$ are bounded by a fixed polynomial in $1+\mathrm N k$ independent of the level. To see this, use the good/bad local-block proof of finite order from the spectral-boundary comparison, with $5Mk$ in place of its general frequency. The bad part $\lambda_B$ has norm $O_M((1+\mathrm N k)^2)$; the trivial estimate on its four free unit variables costs at most $N_{\lambda_B}^2$. On the good part strip the required common valuation at each prime. The normalized Ramanujan calculation on the first slot then bounds its absolute contribution by
$$
 (1+\mathrm N k)^{O(1)}(1+\log N_\lambda)^2
$$
times the mean of the absolute value of that slot on a good subgrid, possibly translated by a fixed bad coordinate. More explicitly the first-frequency valuation and congruence imposed by the good block are one residue class on each good local ring of the lowered level, possibly after restoring its common uniformizer factor. The resulting subgrid has norm at least $N_\lambda^{1/2}(1+\mathrm N k)^{-O(1)}$. This follows from removing $\lambda_B$, the common strip of norm dividing $\mathrm N(5Mk)$, and then the radical of a level all of whose remaining exponents are at least two. Bad coordinates may instead be kept pointwise in the original unit sum; this gives the same norm bound uniformly in their translate. If $\mathrm N k\le N_\lambda^\eta$ for a sufficiently small fixed $\eta>0$, this subgrid still has norm at least $N_\lambda^{1/3}$. Thus the $X=N_\lambda^{1/50}$ truncations used above cost $(1+\mathrm N k)^{O(1)}$ times a negative power of $N_\lambda$ times the logarithmic factor. In the truncated sum the product-frequency congruence has modulus of norm at least $N_\lambda^{1/2}(1+\mathrm N k)^{-O(1)}$, while $\mathrm N(5^5\prod a_i-(5Mk)^5)\ll_M X^{10}+(1+\mathrm N k)^5$. Decrease $\eta$ if necessary. Only the equality $\prod a_i=(Mk)^5$ survives, and the absolute sum of its finitely many divisor terms, with the local factors, is polynomially bounded in $1+\mathrm N k$. For $\mathrm N k>N_\lambda^\eta$ the elementary $N_\lambda^2$ bound on bounded functions is itself polynomial in $\mathrm N k$. This proves the assertion. Choose $e$ large enough for summable domination by this polynomial times $|k|^{-e}$. Every fixed $k\equiv1\bmod D_0$ is supported at allowed primes, so the indicated cofinal limit and the above diagonal calculation apply to every term.

The sum in (10) is nonzero once $D_0$ is large: its $k=1$ term is one and the absolute sum of all other terms tends to zero as $D_0$ increases through multiples of the required integer. To identify its period, (3) of the spectral-boundary comparison and the calculation of $\widehat Z$ above give $c_L\in K^\times/\Omega$, $c_H\in K^\times/\Omega^2$. In the latter identity the primitive old Gauss transform is algebraic and nonzero (indeed an old scalar times $M$); allowing $\overline{\mathbf Q}^\times$ in place of $K^\times$ suffices. Hence $B_*\in\overline{\mathbf Q}^{\,\times}/\Omega^6$. Put $t=4+4b+e$. The remaining lattice sum, multiplied by $\bar\Omega^2/\Omega^t$, is $e^*_{2,t}(\Omega,0;D_0\Lambda)$, by the absolutely convergent defining series. The lattice $D_0\Lambda$ comes from an algebraic elliptic curve and differential by rational homothety. Its normalized area is $D_0^2A_\Lambda$. Consequently $e^*_{2,t}/(D_0^2A_\Lambda)^2$ is algebraic by [Bannai–Kobayashi, Corollary 2.10](https://arxiv.org/pdf/math/0610163). Combining the factors leaves $A_\Lambda^2/|\Omega|^4=3/(4\pi_{\mathbf R}^2)$, proving the final assertion in (10).

## Cost at the auxiliary denominator

This construction does not inherit the height bound of a fixed reference. Its varying denominator can be estimated directly. The base inverse DFT of $L$ has residues $v^J_0=1$, $v^J_{\pm A_\delta}=-1/2$ and zero elsewhere, where $\pm A_\delta$ are the two nonzero points of $E[\delta]$. Factoring the old sum (4) through (2) gives exactly
$$
 v_Y=d^{-1}v^J_{[d\lambda]Y}\,
                \sum_{B\in E[d]} w_B e_S(B,[\lambda]Y).             \tag{11}
$$
Pairing an $M$-torsion point with $Y$ at level $Md$ gives the level-$M$ pairing with $[d]Y$. The factor accounting for $B$ has the displayed sign since its pole was translated to $T_0-B$. Its argument is determined by $[M\lambda]Y\in E[d]$. Evenness makes a common inversion of both Fourier conventions harmless.

For this last factor the constant in $w_B$ has Fourier transform supported at the trivial character. The $U$-transform is a sum, over the fixed $\alpha\in\mathcal A$, of lattice series with one CRT congruence class modulo $dd_0$. Indeed insert the absolutely convergent (1) at each $B$. Each such sum is, up to its fixed $\pm\alpha^b$, of the form
$$
     (dd_0)^{-b}\sum_{\omega\in\Lambda}(z_0+\omega)^{-b},\qquad
           z_0=\Omega\,c/(dd_0),\quad
           c\equiv-\alpha\bmod d_0,\quad c\equiv r\bmod d ,          \tag{12}
$$
with an appropriate sign in the frequency $r$. The same formula with $r=0$ computes $\bar U_d$. The point $z_0$ has a nonzero $d_0$ component in all cases. The lattice sum in (12) is $(-1)^{b-2}\wp^{(b-2)}(z_0)/(b-1)!$. At a fixed good inert $\ell\nmid 90d_0(b+1)!$ and $d=\ell^j$, it is integral, because the reduction of the prime-to-$\ell$ old component is nonzero and all $\ell$-power torsion reduces to the identity. Hence $v_\ell(v_Y)\ge-(b+1)j-O(1)$ uniformly in the complete grid, without multiplying this cost by $d^2$.

At every nonzero original input $P\in E[\lambda]$ one can pair $Y,-Y$ in zeta addition to obtain
$$
                     J_{d,\lambda}(P)
                           =\sum_{Y\ne O} v_Y\,\frac{y(P)}{x(P)-x(Y)} .
$$
Here $\sum v_Y=0$ cancels $Z(P)$ and symmetry cancels $Z(Y)$. Nonzero coefficients have old part of order dividing $\delta$ by (11). The reduction of $P$, of order prime to $90\ell$, cannot equal either sign of this old part. When $Y$ reduces to the identity, $x(Y)$ has negative valuation and the displayed reciprocal is again integral. The value at $P=O$ is the original constant-term convention. Thus at this fixed inert place the four slots cost at most $4(b+1)\log d+O(1)$ in logarithmic denominator; the output normalization may cost in addition $v_\ell(\varphi_\lambda)\log\ell$. The fixed outgoing test has bounded $\ell$-denominators at the unit nodes: they have nonzero prime-to-$\ell$ reduction disjoint from the fixed old translates once their order exceeds the fixed old orders. Zeta addition to the variable prime-to-$\ell$ point and the fixed old values gives this bound even if the old translates have $\ell$-primary components. These estimates control the new place in (10); they do not assert a total height asymptotic or a study-prime unit.

Every finite reference in (4) has nonzero native residue, whereas simply setting $1/d=0$ in a formal extrapolation would remove that pole. The nonzero complex limit (10) therefore gives a reading of *genuinely admissible finite* references. Its present denominator and convergence bounds do not force any of these readings to be a unit at infinitely many study primes, and do not yet prove finiteness of the usual primary group for infinitely many primes.


## 补证：原参考的整有限差分与同一表的两个准确 Fay 模式

完整补证原稿见 [来源笔记](../notes/2026-12-09-an-integral-extrapolation-to-the-original-four-references-and-two-fay-modes-of-the-same-fivefold-table.md)。以下保留全部证明正文。

# A finite extrapolation to the original reference and two exact modes of a CM isogeny acting on the same fivefold table

Keep the marked $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\Lambda=\Omega\mathcal O_K$, $M=90$, $A_\Lambda=\operatorname{area}(\Lambda)/\pi$, $Z(z)=\zeta(z)-\bar z/A_\Lambda$ and the differential $dx/(2y)$. Write $F_j(z)=[w^{j-1}]\exp(-w\bar z/A_\Lambda)\Theta(z,w)$, with $F_0=1,F_1=Z$. All finite transforms below use the original elliptic pairing on $E[\lambda]\times E[\bar\lambda]$. At a nonzero Fourier index the second-coordinate point is $Q$, and at the original scale the point is $R=[M]^{-1}Q$. In particular the first-slot transform is always $\beta_{DG}=(\lambda/\bar\lambda)\chi(\lambda)^{-1}H(R)$ on the split prime-power levels of the [native transposition](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (4). We do not replace that slot when changing the other four. On unit product fibers all five indices are units, so an identity at every such index can be inserted separately into any reference slot.

## An integral finite difference for the previous four references

First keep the integer $d$, the previously defined even $b\ge4$, $d_0$, the whole finite list $\mathcal A$ with its coefficients $\alpha^b$, and $J_{d,\lambda}$ of [the four algebraic references](../notes/2026-12-09-four-algebraic-references-preserving-the-native-ordinary-pole-and-a-nonzero-unaveraged-complex-limit.md), (1)–(4). Choose a positive integer $D$ divisible by $Md_0\mathrm N\lambda$, and restrict temporarily to positive $d\equiv1\bmod D$. At every nonzero $P\in E[\lambda]$ there is an explicit polynomial $P_P(X)$ of degree at most $b+1$, independent of $d$, such that
$$
 P_P(d)=d^{b+1}J_{d,\lambda}(P),\qquad
 P_P(1)=J(P),\qquad P_P(0)=-U(0)J(P),\qquad J=-y/x.              \tag{1}
$$
The $P_P(0)$ assertion is a statement about these finite values. The residue at the origin of the entire scaled source is $d^b$.

Here is the trace giving the polynomial. Put $K_P(Y)=y(P)/(x(P)-x(Y))$, extended by zero at $Y=O$, and $W_b(z)=\sum_{\omega\in\Lambda}(z+\omega)^{-b}=(-1)^{b-2}\wp^{(b-2)}(z)/(b-1)!$. The nonzero old weights are $v^J_O=1,v^J_{\pm A_\delta}=-1/2$. Write $Y=Y_0+[d_0]V$ with $Y_0\in E[\delta]$ and $V\in E[d]$; these are exactly the supported old classes and all the allowed auxiliary classes, with zero weights permitted. Since $[d\lambda]$ permutes the two nonzero old points, the coefficient on $Y_0$ is $v^J_{Y_0}$. For $V=\Omega t/d$ the auxiliary transform in (11) of that comparison selects the Fourier frequencies $a\equiv Md_0\lambda t\bmod d$, together with $a\equiv-\alpha\bmod d_0$. Indeed $e_{Md}(B,[\lambda]Y)=e_{-M\lambda d_0t}(B)$ on $E[d]$ in the sign convention of (11). Dividing the common lift by $dd_0$ gives the argument $[M\lambda]V-\Omega\alpha/d_0$ modulo $\Lambda$. The mean of $U$ on $E[d]$ is $d^{-b}U(0)$ by the same Fourier formula at zero. Consequently
$$
 P_P(d)=(d^b-U(0))J(P)+\sum_{V\in E[d]} h_P(V),
$$
$$
 h_P(V)=-d_0^{-b}\sum_{Y_0,\alpha}
 v^J_{Y_0}\alpha^b W_b([M\lambda]V-\Omega\alpha/d_0)
                    K_P([d_0]V+Y_0).                                \tag{2}
$$
The sum with $K_P(Y_0)$ is $J(P)$ by zeta addition and the old residue table. There is no evaluation at a pole in (2). All poles of the meromorphic function $h_P$ lie in $E[Md_0\lambda]$, have order at most $b+1$, and are disjoint from $O$. Write its partial fractions as a constant plus linear combinations of $Z^{(i-1)}(V-T)$, $1\le i\le b+1$, with the coefficients of the simple-pole terms summing to zero. The complete $d$-division trace of a term is $d^i Z^{(i-1)}(-dT)$ by the zeta distribution and its derivatives. Here $[d]T=T$; the constant term gives $d^2$ times that constant. This trace is a polynomial with zero constant coefficient. At $d=1$ the auxiliary grid has one point and weight one, giving (1).

With $d_j=1+jD$ this proves the integer identity
$$
 J(P)=\sum_{j=1}^{b+2}(-1)^{j-1}\binom{b+2}{j}
                      d_j^{\,b+1}J_{d_j,\lambda}(P).                 \tag{3}
$$
It is the vanishing of the $(b+2)$nd forward difference of (1). The same integer combination of the residues equals one by the forward difference for $d^b$. The constant Laurent convention at $P=O$ also satisfies (3) by oddness. Hence (3) holds at the full additive table and after its finite Fourier transform; the four applications in the raw multiplicative table may use independent indices. No inverse Vandermonde denominator is introduced at $\lambda$. The coefficients at the infinite place cost $O_b(D^{b+1})$ per reference. An invariant interpolation assertion with only expressions $A_i([d]P)$ in place of the coefficients of (1), uniformly before fixing $d\bmod\lambda$, is already false in general: for $U(0)\ne0$ the constant coefficient on every old ray with any fixed invertible $d\bmod\lambda$ is $-U(0)J(P)$. The latter follows from the same trace computation with $[d]T$ a fixed permutation of the poles' containing torsion group. The choices $d\equiv\pm1\bmod\lambda$, with $d\equiv1\bmod Md_0$, would otherwise force $A_0(P)=A_0(-P)$ while $J$ is odd and nonzero.

The weight can instead be chosen with $U(0)=0$ while retaining all the prescribed values $\widehat U(-\alpha)$ of the previous comparison. Enlarge $d_0$ and add a disjoint fixed six-unit orbit of frequency filters, with weights $\gamma^b$ in the same convention. Its value at the origin is nonzero: its finitely many principal frequencies each give $-\Omega^{-b}$ there, and the sum of the absolute values of all the other frequencies is $O(d_0^{-b})$ for this fixed orbit. This value and $U(0)$ are algebraic by the torsion formula. Subtract the required fixed algebraic multiple of the new filter. It leaves every specified old frequency unchanged and still has mean zero. In this case (2) is divisible by the polynomial variable and $d^bJ_{d,\lambda}(P)$ has degree at most $b$. The analogue of (3) uses $b+1$ nodes. This improvement concerns the whole sampled values; pointwise bounds for the separate residues before summation need not make this cancellation visible.

## An addition formula with two independent coordinates

The mixed argument can be read before any congruence at the Fourier level. We give the formula in a form also allowing a nonreal auxiliary isogeny $\sigma\in\mathcal O$. Set $\Phi(x,w)=\exp(-w\bar x/A_\Lambda)\Theta(x,w)$. Use
$$
 \Phi(x,w)\Phi(y,v)=\Phi(x-y,w)\Phi(y,w+v)
                      +\Phi(y-x,v)\Phi(x,w+v).
$$
This is the [Kronecker Fay identity, Brown–Levin, Proposition 5(iii)](https://arxiv.org/pdf/1110.6917); its two sides have the same exponential completion. The division sum in the first variable is
$$
 \sum_{B\in E[\sigma]}\Phi(B+x,w)=\sigma\Phi(\sigma x,w/\bar\sigma).
$$
After removing the common exponential in $\bar x$, this follows by matching poles and quasiperiods for generic $w$, then by continuation. In particular the two uses of $\sigma$ on the right are different for a nonreal isogeny. Sum Fay with $x=C+B,\ y=Y+B$, divide by $\mathrm N\sigma$, and take the constant coefficient in $v$ first, then the coefficient of $w^{b-1}$. Away from the poles this gives
$$
\begin{split}
 {1\over\mathrm N\sigma}\sum_B F_b(C+B) Z(Y+B)
 &=\sum_{i+j=b+1}\bar\sigma^{-j}
       F_i(C-Y)F_j(\sigma Y)\\
 &\quad+\bar\sigma^{-b} Z(Y-C)F_b(\sigma C)
         +b\bar\sigma^{-b-1}F_{b+1}(\sigma C).                      \tag{4}
\end{split}
$$
Here $i,j\ge0$. The last term is essential: it comes from the product of the $1/v$ term and the linear term of $\Phi(\sigma C,(w+v)/\bar\sigma)$. Formula (4) also gives the complete two-variable expansion of the original $F_d$ above by summing at $Y=R+T$ with the old residues of $L$ and including the constant part of its weight. The appearances of $C-Y$ and $\sigma Y$ account for the two variables explicitly.

For a sharper projection we use (4) with $b=1$. Fix a rational integer $s$ divisible by the old level of a finite coefficient array $e_C$ on $E[s]$. Assume it has $e_O=0$, $\sum e_C=0$, and $e_{uC}=u e_C$ for $u\in\mu_6$. Work over a fixed number field containing these data. Put
$$
 U(z)=\sum_C e_C Z(z+C),\quad U_0=U(0),\quad
 A(R)=\sum_C e_C F_2(C-R),\quad
 B(R)=\sum_C e_C Z(C)Z(R-C).                                      \tag{5}
$$
The elliptic rational function $U$ is even and invariant under $\mu_6$. Its actual torsion values are algebraic. The identities $A(uR)=u^{-1}A(R)$ and $B(uR)=u^{-1}B(R)$ follow directly from the theta functions. In particular the notation $B(R)$ in this section is a function and not a division point.

At a nontrivial $\sigma$ coprime to $s$ use the full weights and completed function
$$
 w_T={U(T)-U_0\over\mathrm N\sigma}\quad(T\in E[\sigma]),\qquad
 F_\sigma(R)=\sum_T w_T Z(R+T).                                    \tag{6}
$$
Their sum is $U_0(\bar\sigma^{-1}-1)$ when $\sigma\equiv1\bmod s$; this follows from the $Z$ distribution. Their origin coefficient vanishes exactly. There is no use here of an unweighted $Z$ pole at the origin of the opposite table. All arguments $T+C$ of nonzero terms are regular, including at $T=O$.

For clarity we give the actual native function. Suppose $\lambda$ is prime to $\mathrm N\sigma$ and $s$. For $T\in E[\sigma]$, $Y\in E[\bar\sigma]$ put
$$
 e^\sigma(T,Y)=\exp((\overline{\sigma T}Y-\sigma T\bar Y)/A_\Lambda),
 \qquad v_Y={1\over\bar\sigma}\sum_{T\in E[\sigma]}
                       w_{-T}\, e^\sigma(T,[\lambda]Y)^{-1}.
$$
The finite pairing is the perfect isogeny pairing or its inverse. Thus $v_{-Y}=v_Y$, $\sum_Y v_Y=0$, and
$$
 j_{\sigma,\lambda}(z)=\sum_Y v_Y Z(z+Y),\qquad
 v_O={U_0\over\bar\sigma}(\bar\sigma^{-1}-1).                       \tag{7}
$$
It is an odd rational function over the fixed field by simultaneous Galois permutation. The Fourier transform at $Q\ne0$ is $\bar\lambda^{-1} F_\sigma([\sigma]^{-1}Q)$. Indeed the residue at $T$ of $\Psi_{[\lambda]Y}(\sigma R)$ is $e^\sigma(T,[\lambda]Y)/\sigma$; Fourier inversion gives $w_{-T}$ after inserting all $v_Y$, including the term $v_O Z(\sigma R)$. The antiholomorphic derivative equals that of (6). The common oddness disposes of the constant. In the initial exchange of the Kronecker arguments the extra exponential is one: $[\bar\lambda]R$ and $[\bar\sigma]Y$ are lattice periods for the chosen lifts, as required in the alternating lattice pairing.

At any good marked place over $p$ where $U_0,e_C$ and the fixed old data are integral, $p\nmid s\,\mathrm N\sigma$, all the $w_T,v_Y$ are integral. One may see this either from good reduction of the fixed rational function away from its poles or by the old zeta addition formulas; no point of $E[\sigma]$ specializes to a nonzero supported pole under these hypotheses. The entire $j_{\sigma,\lambda}-v_OJ$ represents a bounded integral measure on the connected ordinary chart, by the same cancellation of the formal origin pole as in the previous comparison. There are fixed examples with $U_0\ne0$. Take a sufficiently small nonzero complex torsion point $C_0=\Omega/s$ and set $e_{uC_0}=u$ and all other coefficients zero. Then $U_0=6Z(C_0)\ne0$ by the expansion at zero. The bad primes for this fixed nonzero algebraic number form a finite set.

## Precisely two angular modes at each unit index

Take a good rational split $p$ sufficiently large and $\lambda=\pi^m$, $m\ge1$. We may use an auxiliary element $D=t\bar\lambda$ with $D\equiv1\bmod s$ and $t$ from a fixed finite set of nonzero algebraic integers which are units at $p$. Require $\sigma_u=D+s u$ to be prime to $p$ for all $u\in\mu_6$. To obtain such a $t$, choose first a bounded representative of $\bar\lambda^{-1}\bmod s$, and add $s h$ for seven consecutive integers $h$. At $\bar\pi$ each $\sigma_u$ is a unit; at $\pi$ at most six choices of $h$ are forbidden once $p>7$. One may start with representatives and shifts avoiding $t=0$. All $\sigma_u$ are also prime to $s$ and congruent to one modulo $s$. For $p$ outside the divisors of $s^6-1$, the native residues (7) are units whenever $U_0$ is a $p$-unit. At each nonzero $Q\in E[\bar\lambda]$ put $R=[s]^{-1}Q$ and $R_u=[\sigma_u]^{-1}Q=u^{-1}R$.

The exact angular relation is
$$
 \bar\sigma_u F_{\sigma_u}(R_u)
  =\underbrace{s A(R)+(U(R)-U_0)Z(Q)}_{\mathcal C_0}
    +u\,\underbrace{\big(\bar D A(R)+B(R)\big)}_{\mathcal C_1}.      \tag{8}
$$
Indeed in (4) the three terms of the first sum for $b=1$ have $j=0,1,2$. The $j=2$ term disappears since $\sum e_C=0$, and $\sum_C e_C F_2(C)=0$ by oddness of the coefficients and evenness of $F_2$. Thus at $R_u$ they give $u A(R)$ and $\bar\sigma_u^{-1}U(R) Z(Q)$. The $Z(Y-C)$ term gives $\bar\sigma_u^{-1}u B(R)$, and the constant part of (6) subtracts $\bar\sigma_u^{-1}U_0 Z(Q)$. Finally $u\bar\sigma_u=s+\bar D u$, which proves (8).

The zeroth and inverse-first finite unit averages extract the displayed modes individually. Their coefficients are just $\bar\sigma_u/6$ and $u^{-1}\bar\sigma_u/6$. They are integral at $p$ and cost $O_s(\sqrt{\mathrm N\lambda})$ per slot at infinity. The original $Q$ in (8) is unchanged. Consequently this entire operation applies separately to the four reference slots of the actual unit table, with the same source $\beta_{DG}$ in the remaining slot. The common factor $1/\bar\lambda$ converting each side of (8) into its physical Fourier transform is retained. At the marked place the hypothesis $h_p\ge4$ therefore gives integrality of every such fourfold product by the $DJ^j$ identities and the bounded parts in (7). The native residues of the two averaged *source functions* are respectively
$$
 U_0\left(-1-{\bar D^5\over s^6-\bar D^6}\right),\qquad
 U_0\,{s^5\over s^6-\bar D^6}.
$$
For example the second identity follows by averaging $u^{-1}/\bar\sigma_u=(s+\bar D u)^{-1}$. Both residues are units for a fixed $p$-unit $U_0$ since $\bar D\equiv0\bmod\pi$. These are residues before finite sampling, and should not be inferred by taking the Laurent term of an alternative representative of the same finite array.

## The modes of the original rank-two section

Take $s=M$ and $e_C=w_C=\chi(C)/6$ on its full marked orbit including all six rotations, so $U=G$ and $U_0=0$. This case may be read as the difference of the two actual nonzero-residue constructions for a fixed nonzero-central-value array $e^*$ and $e^*+w$, with $s$ any common multiple if needed. In fact such an array exists at $s=M$: some nonzero $C\in E[M]$ away from the smaller rotation orbits has $Z(C)\ne0$. Here is a direct count requiring no old center calculation. If all the points of exact order $M$ had $Z(C)=0$, then $Z(2C)-2Z(C)=y'(C)/(2y(C))$ in the additive parameter, with $y'=3x^2$. The order-$M$ points above a fixed point of order $45$ include three distinct order-$90$ points. Thus the rational function $3x^2/(2y)$ would have the same value on those three for every primitive $45$-point. Translating by a fixed nonzero $T\in E[2]$ gives $3x(P+T)^2/(2y(P+T))=3x(P)^2/(2y(P))$ at far more than eight such points (in each fiber two of the three are exchanged by $T$). The difference has at most eight poles counted with multiplicities, since the original function has degree four. It cannot be identically zero: the residue at $O$ is $-3/2$ while at a nonzero two-torsion point it is $1/2$, in the additive coordinate. This proves the assertion and all exact order $90$ rotation orbits have size six. Alternatively (6) with $U_0=0$ is directly a bounded-source construction.

The complete identifications in the original frame are
$$
 A(R)=-{H(R)\over cM},\qquad
 \mathcal C_0=-{DG(R)\over M}
                    +c^{-1}\sum_C w_C Z(C)\Psi_C(MR),\qquad
 \mathcal C_1=-{\bar D\over cM}H(R)+B(R),                           \tag{9}
$$
where $c\in\{1,-1\}$ is the original finite Gauss sign. To check the first, $\partial_{\bar R}A=G(R)/A_\Lambda$ from $-A_\Lambda\partial_{\bar z}F_2=Z$. On the other hand $\partial_{\bar R}H=-cM G(R)/A_\Lambda$ away from the old points by (4) of the native opposite comparison. Both functions are bounded at those points (the leading nonholomorphic term of $F_2$ is a multiple of $\bar z/z$), and both are odd. Their indicated linear combination is holomorphic with removable singularities and zero constant. Substituting the full native formula for $H$ now gives (9), with all old terms retained.

In the physical transform $\mathcal C_1/\bar\lambda$, the coefficient of $\beta_{DG}$ is $-\chi(\lambda)\bar D/(cM\lambda)$. Since $D=t\bar\lambda$, it is a $p$-unit from a fixed finite set. The factor of $\lambda$ in the true differentiated transform is necessary for this equality. The residual $B$ is a fixed odd meromorphic old function here, since $\sum_C w_C Z(C)=0$. At levels $\lambda\equiv1\bmod M$, the sum in $\mathcal C_0/\bar\lambda$ is precisely $c^{-1}\beta_{B}$, since $w_C Z(C)$ is even in $C$ and the transposition of a zeta translate is the corresponding $\Psi_C(MR)/\bar\lambda$. At other levels the permutation $C\mapsto[\lambda]C$ must be restored in that identification; the formula (9) itself holds at all the stated levels.

Thus the rank-two input gives one rational double-pole mode with every remaining simple-pole coefficient explicit, and one mode containing the same original differentiated input with its unit coefficient. For this input the averaged references themselves have zero native residue. In a nonzero-central-value array (8) both true residues survive but the extra terms depend on that array. Solely applying the six-unit average to the rank-two array does not create a nonzero fourth-order obstruction at a new study prime. No assertion of infinitude for the usual primary group follows from (1)–(9) alone.


## 补证：原十因子正相关与每个兼容首槽的统一下界

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-positive-primitive-correlation-of-the-original-five-factors-and-a-lower-bound-for-every-compatible-first-slot-eigenvalue.md)。以下保留全部证明正文。

# A positive primitive correlation of the original five factors and a lower bound for every compatible first-slot eigenvalue

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\Lambda=\Omega\mathcal O_K$, $M=90$. Retain $f=DG=-\sum_{C=b\Omega/M}\chi(b)\wp(z+C)/6$ and $J=-y/x$ with the [original CM marks](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md). Fix a sufficiently large good split prime $p$, $\lambda=\pi^m$, $N=p^m$, $m\ge2$, $U=(\mathbf Z/N)^\times$, and choose $P=\Omega/\lambda$. The additive coordinates on $E[\lambda]$ in this note are those of this chosen generator. Write
$$
 S_F(\vartheta)=\sum_{a\in U}\vartheta(a)F([a]P),\quad
 \beta_F(a)={1\over N}\sum_{b\bmod N} e(-ab/N)F([b]P),\quad
 \Theta_F(\vartheta)=\sum_{a\in U}\vartheta(a)\beta_F(a),
$$
where $e(t)=\exp(2\pi i t)$ and $J(O)=0$. At a primitive character,
$$
 \Theta_F(\vartheta)={\tau(\vartheta)\over N}S_F(\bar\vartheta),
 \qquad \tau(\vartheta)=\sum_{a\in U}\vartheta(a)e(-a/N).
                                                                    \tag{1}
$$
The normalized Fourier coefficients $\beta$ are the native ones; changing a unit in the generator only reindexes them. The raw unit table is the multiplicative convolution $R_N=\beta_f*\beta_J^{*4}$ on $U$, with restrictions to units understood in each factor. Denote the integer representing the action of $u\in\mu_6$ on $P$ by $u_\lambda$. A compatible character means $\bar\vartheta(u_\lambda)=u$ for every $u\in\mu_6$. Both $f(uz)=u^{-1}f(z)$ and $J(uz)=u^{-1}J(z)$, so $S_f(\bar\vartheta)$ and $S_J(\bar\vartheta)$ vanish outside this same finite angle.

## A uniform archimedean inverse on the entire compatible primitive space

There are positive constants independent of the study prime and the exponent such that at every compatible primitive character
$$
 {N\over(\log(2N))^{10}}\ll |S_f(\bar\vartheta)|
                      \ll N\log(2N).                                \tag{2}
$$
In particular the physical first-slot multiplier on this space has absolute value between constant multiples of $\sqrt N/(\log(2N))^{10}$ and $\sqrt N\log(2N)$. This estimate uses the primitive old function itself.

Indeed the shifted $\wp$ expansion of $f(aP)$ has the denominators $(Ma+\lambda b+M\lambda z)^2$, $z\in\mathcal O_K$, with the common factor $(M\lambda/\Omega)^2$. The subtracted constant in the $\wp$ expansion contributes zero. After the finite $a,b$ sum, the two residue classes are independent, with CRT multiplier $\bar\vartheta(M)^{-1}\chi(\lambda)^{-1}$ of absolute value one. The six rotations of a nonzero generator give identical terms on the indicated angle. Since $\mathcal O_K$ is principal, the remaining series is
$$
  L^{(M\lambda)}(1,\xi),\quad
   \xi((z))=\bar\vartheta(z\bmod\lambda)\chi(z)\,\bar z/z
        \quad\big((z,M\lambda)=1\big).                              \tag{3}
$$
The superscript means omission of every Euler factor dividing $M\lambda$; the exact scalar in the sum before the $L$-value has absolute value $M^2 N/|\Omega|^2$. The shape of a hexagonally symmetric lattice cutoff in the $\wp$ series causes no extra constant: the untwisted $z^{-2}$ sum vanishes on each six-unit orbit, and shifting any fixed summation coset moves only a boundary strip whose contribution tends to zero. Radial summation at one agrees with (3) by the estimates below.

For completeness a lower bound near one can here be obtained without assuming a lower bound for a central value. For $\xi$ and for $\xi^2$ the angular exponents on the lattice are nonzero, respectively $-2,-4$. In one residue class modulo $M\lambda$ the error on summing the angular exponential in the disk of radius $\sqrt X$, relative to its area integral divided by the covolume, is $O_M(1+\sqrt{X/N})$. For the cells meeting the boundary count perimeter divided by cell size; inside, the gradient is $O(1/|z|)$, so the total cell error has the same bound, including the bounded number of cells at the origin. Each disk integral of the angular exponential is zero. Summing over at most $M^2N$ cosets gives partial sums $O_M(N+\sqrt{NX})$ in ideal norm up to $X$. For $\xi^2$ retain exactly the same missing prime factors even if its primitive conductor drops. Truncating at $X=N^4$ and applying partial summation to the tail now gives, uniformly for $1\le\sigma\le2$,
$$
 |L^{(M\lambda)}(\sigma,\xi^2)|+|L^{(M\lambda)}(\sigma,\xi)|
      \ll_M\log(2N),\qquad
 |(L^{(M\lambda)})'(\sigma,\xi)|\ll_M(\log(2N))^2.
$$
For the finite sums these bounds just use the count $O(X)$ of ideals and their inverse norms. At $\sigma>1$ the Euler products and $3+4\cos t+\cos(2t)\ge0$ give
$$
 \zeta_K(\sigma)^3 |L^{(M\lambda)}(\sigma,\xi)|^4
                         |L^{(M\lambda)}(\sigma,\xi^2)|\ge1.
$$
The omitted primes only add positive terms from $\zeta_K$. Put $\epsilon=(\log(2N))^{-12}$; the ideal count gives $\zeta_K(1+\epsilon)\ll_K\epsilon^{-1}$. Hence at $1+\epsilon$ the first $L$-value has absolute value $\gg(\log(2N))^{-37/4}$. On going to one the derivative estimate costs $O((\log(2N))^{-10})$, strictly smaller in order. This proves (2) for all sufficiently large $N$, which is the range used below.

## The ten actual factors and the positive diagonal

Form the following algebraic values, using complex conjugation in the indicated complex embedding:
$$
 W_N(v)={1\over\varphi(N)}
    \sum_{\operatorname{cond}\vartheta=N}\vartheta(v)
          |S_f(\bar\vartheta)|^2 |S_J(\bar\vartheta)|^8,\qquad v\in U.
                                                                    \tag{4}
$$
They use all four native $J$ slots and their four opposite point values. No vanishing Euler factor has been inserted at the original inverse first-power character. For Galois over $K$, write $x,y\in U$ for its actions on $P,\bar P$. Then
$$
       \sigma W_N(v)=W_N\big(v(x/y)^5\big),\qquad
       \overline{W_N(v)}=W_N(v^{-1}).                               \tag{5}
$$
Indeed $f,J$ are defined over $K$ and their conjugate functions are fixed by $G_K$. Acting on the character values simply permutes the primitive characters. Each conjugate pair of point sums supplies the factor $\vartheta(x/y)$ with the new character in place of the old. Equation (5) places these numbers in the anticyclotomic quotient of the division fields and records its fifth power. Positivity applies at $v=1$ in the specified complex embedding.

At this diagonal there is an unconditional lower bound and the following upper bound from the fourth moment of the native $J$:
$$
 {N^6\over(\log(2N))^{20}}\ll_p W_N(1)
                             \ll_\varepsilon N^{7-4\Delta+\varepsilon}.
                                                                    \tag{6}
$$
Here $\Delta>0$ is as in the [height comparison](../notes/2026-12-09-a-strict-gap-in-the-absolute-heights-of-at-most-five-native-coefficients-at-an-ordinary-prime.md); its argument proves $\sum_{\operatorname{cond}\vartheta=N}|\Theta_J(\vartheta)|^8\ll_\varepsilon N^{2-4\Delta+\varepsilon}$. The logarithmic upper bound of (2) and (1) give the upper bound in (6).

For the lower bound use Parseval on the unit group, with its actual primitive projector:
$$
 {1\over\varphi(N)}\sum_{\operatorname{cond}\vartheta=N}|S_J(\vartheta)|^2
  =\sum_{a\in U}\left|
 J([a]P)-{1\over p}\sum_{d=0}^{p-1}J([a+dN/p]P)\right|^2 .
$$
At $a=1$, $J(P)$ has size $\asymp\sqrt N$ from its simple pole at the origin. The other $p-1$ points tend, modulo permutation, to the nonzero points of the fixed $E[\pi]$, disjoint from the poles $E[\delta]$. Their contributions are $O_p(1)$. Thus the sum is $\gg_p N$ for all large $m$. Jensen's inequality, extended by zero on the imprimitive characters, gives $\varphi(N)^{-1}\sum_{\rm prim}|S_J|^8\gg_p N^4$. Every nonzero summand belongs to the compatible angle, on which (2) applies. This proves (6). In particular no simultaneous nonvanishing conjecture for primitive twists occurs here.

Equivalently let $R_N^{\rm prim}$ denote $R_N$ with only its characters of exact conductor $N$ retained. Parseval and (1) give the actual Gram entry
$$
 W_N(v)=N^5\sum_{a\in U}R_N^{\rm prim}(a)
                                  \overline{R_N^{\rm prim}(va)}.     \tag{7}
$$
The ordering on the right corresponds to the positive character $\vartheta(v)$ in (4). Modulus squared of a Mellin coefficient accounts for $N^5$, not for $N^{10}$. Thus (6) also gives a lower bound $\gg_p N/(\log(2N))^{20}$ for the sum of the squares of the original primitive unit coefficients.

## The precise marked-place divisibility for the unsmoothed correlation

Let $h_p$ be the order of the original trivial-tame ordinary measure at its specified zero. Then for all $v\in U$ and all $m\ge2$,
$$
 h_p\ge4\quad\Longrightarrow\quad W_N(v)\in p^{2m}\mathcal O_{\mathbf C_p}
                    \quad\text{at the marked place}.                \tag{8}
$$
Consequently any one genuine failure at (8) implies finiteness of the usual $p$-primary group. This is a test on the anticyclotomic conjugates of the positive diagonal, with no primitive character division and no dependence on the Kummer roots of an unknown class.

Here is the exact finite operator. Put $F^*(a)=\overline{F([a]P)}$ and $k(a)=e(a^{-1}/N)$ on $U$. Its multiplicative transform is $\bar\tau(\vartheta)=\overline{\tau(\vartheta)}$. At imprimitive characters it vanishes, by summing the $p$ children at the last digit. At primitive ones $\tau(\vartheta)\bar\tau(\vartheta)=N$. The values (4) are the coefficients, with $v$ inverted according to the inverse Fourier convention, of
$$
            R_N * f^* *(J^*)^{*4} * k^{*5} .                         \tag{9}
$$
Indeed its Mellin transform is exactly $|S_f(\bar\vartheta)|^2|S_J(\bar\vartheta)|^8$ by (1). In particular the five complex conjugate point arrays in (9) are the actual conjugate division points, rather than extra copies of their Fourier transforms.

The normalized four-dimensional Kloosterman kernel $N^{-2}k^{*5}$ is integral at $p$. For even $m=2t$, write the inverses of four independent unit variables modulo $p^t$ and sum their last $t$ digits. Each surviving stationary point contributes a multiple of $p^{4t}$. For odd $m=2t+1\ge3$ the phase has the form $x_1+x_2+x_3+x_4+c/(x_1x_2x_3x_4)$ with $c$ a unit. Summing the last $t$ digits restricts the first four variables to critical classes modulo $p^t$ and supplies $p^{4t}$. At a critical class all five entries coincide modulo $p$. The Hessian is a unit multiple of the matrix with diagonal two and all off-diagonal entries one, of determinant five. Thus the remaining four-dimensional Gaussian sum contributes $p^2$ times a root of unity and a sign (a residual linear term only shifts its center). These are exactly the integer powers in $N^2$ at the two parities. This proof applies to all $p>5$.

At the marked place the points $\bar P$ are étale; no unit multiple can reduce to a pole of $f^c$ or of $J$, whose supports are in fixed prime-to-$p$ grids. Hence the five conjugate arrays are integral. Under $h_p\ge4$ all unit entries of the original $R_N$ are integral by the [single native Fourier criterion](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md). Applying (9) with the normalized kernel proves (8). The conjugate place has the corresponding statement for (4) by (5).

There is a useful limitation at deep levels. Even without assuming $h_p\ge4$, for each fixed sufficiently large ordinary $p$ the original polar decomposition and the opposite-column bound imply
$$
                 \inf_{v\in U}v_p(W_N(v))\ \ge\ 2m-O_p(1).
                                                                    \tag{10}
$$
In fact the primitive part of the original raw array is bounded at the marked place with a constant depending on $p$, also when the full array is unbounded. To verify this from the finite group ring, the analytic part is bounded and its primitive projection subtracts a $p$th of a bounded parent. In the only possibly polar tame component the measure has a bounded analytic part and principal parts of order at most two at the fixed first-power parameter. This uses the known order at least two of the numerator; units and other tame projections are as in the single-coefficient criterion. Write the geometric coefficient of a simple principal part at order $L=p^{m-1}$ in the form $y^j/(1-y^L)$ with fixed $y\in1+p\mathbf Z_p$, $y\ne1$ (the inverse marking gives the same argument). Set $j=j_0+aL/p$, $0\le j_0<L/p$, $0\le a<p$, $h=y^{L/p}$, and $S(h)=1+h+\cdots+h^{p-1}$. Its primitive projection is
$$
 y^{j_0}{p h^a-S(h)\over p(1-h)S(h)} .
$$
The numerator polynomial vanishes at $h=1$, so cancel $1-h$. Near one the only remaining denominators are $p$ and $S(h)$, where $v_p(S(h))=1$. The value and its first derivative with respect to $y$ are bounded uniformly in $m,j$: differentiating $h$ gives $(L/p)h/y$, and $j_0$ is integral. A double principal part is a linear combination of this simple part and its first Euler derivative in $y$, so it obeys the same kind of bound. Coefficients and units from the principal part are fixed at this $p$. On the opposite side $R_N^{\rm prim}$ has valuation $\ge-3m-O_p(1)$ from the original uniform opposite estimate and the $p^{-1}$ parent projection (changing a CM-compatible generator only permutes the parent indices). Now (7) gives (10). Thus the leading slope in this particular primitive Gram entry cannot distinguish the two cases; the exact threshold in (8) retains arithmetic information beyond that slope.

Two changes in the test would lose further information. With only two native $J$ factors the sixth moment with $|S_J|^4$ has an unconditional $p^m$ divisibility by the same proof: the true $D J^2$ is integral already, and $N^{-1}k^{*3}$ is integral by the two-dimensional version with determinant three. Also the original cotangent action converting a transformed $J$ into a bare opposite $J$ introduces a denominator. Indeed $J(z)=(3/2)Z(z)-(\delta/2)Z(\delta z)$ and the opposite transform is $\bar\lambda^{-1}(3/2)(Z(Q)-\delta^{-1}Z(Q/\delta))$. If $d$ represents $\delta$ on $E[\bar\lambda]$, then on the multiplicative character $\vartheta$ the ratio relating the latter to $\bar\lambda^{-1}$ times the bare $J(Q)$ transform is
$$
           {3+\delta\vartheta(d)\over 3-\delta/\vartheta(d)} .
$$
The denominator vanishes at the native inverse first-power value $\vartheta(d)=-1/\delta$ under the marked embedding, since the integer representing the opposite action maps to $-\delta$ in the marked $p$-adic limit. Multiplying by this denominator when simplifying the positive test would therefore alter its original pole condition.

Equations (2), (6) and (8) describe the same primitive subspace and retain the full ten factors in (4). They do not imply that (8) fails for infinitely many study primes. In particular a lower bound for the distinguished positive complex conjugate does not make all its anticyclotomic conjugates positive, and (10) rules out a conclusion based only on their leading marked valuation slope.
