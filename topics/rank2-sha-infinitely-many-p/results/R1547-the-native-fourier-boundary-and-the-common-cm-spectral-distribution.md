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
