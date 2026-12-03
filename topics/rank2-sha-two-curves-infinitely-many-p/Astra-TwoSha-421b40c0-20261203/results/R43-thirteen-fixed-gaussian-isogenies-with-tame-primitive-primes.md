# R43 — A fixed finite set of Gaussian isogenies with primitive tame angular action at infinitely many inert primes

**已证明的中间结论；主目标未完成。**

**Theorem.** Let $I=\mathbf Q(i)$ and let $N\ge1$ be any fixed common tame marking level. There are thirteen fixed Gaussian integers $\alpha_1,\ldots,\alpha_{13}$, all congruent to $1$ modulo $N\mathbf Z[i]$, such that, for all sufficiently large $x$, at least $c_N x/(\log x)^2$ primes $x<p\le2x$ are inert in $I$ and satisfy
$$
       \operatorname{ord}_{T_p}(\alpha_i/\bar\alpha_i)=p+1
       \quad\hbox{for some }i,\qquad
       T_p=\ker(\mathbf F_{p^2}^{\times}\longrightarrow\mathbf F_p^\times).
$$
The map defining $T_p$ is the norm. One single member of this fixed list has the stronger weighted infinitude
$$
       \sum_{\substack{p\ {\rm inert}\\ \operatorname{ord}_{T_p}
           (\alpha_i/\bar\alpha_i)=p+1}}\frac{\log p}{p}=+\infty .
$$
The theorem concerns the tame reduction and uses no generalized Riemann hypothesis.

## Choice of the isogenies and rational progression

Choose thirteen different split rational primes $l_i\equiv1\bmod4$, prime to $2N$, with generators $\alpha_i\equiv1\bmod N\mathbf Z[i]$ at one of the two Gaussian primes above them. For example, take rational primes splitting completely in the normal closure over $\mathbf Q$ of the fixed ray class field of $I$ of modulus $N\mathbf Z[i]$. Chebotarev and the defining splitting criterion for the ray class field give these generators. Each $\gamma_i=\alpha_i/\bar\alpha_i$ has divisor supported on the two primes above $l_i$, with valuations $+1,-1$. These supports are disjoint, so the thirteen elements are multiplicatively independent even modulo roots of unity.

Take $v=8\prod_i l_i$. Fix a residue class $u\bmod v$ with $u\equiv3\bmod8$ and $u\bmod l_i$ a nonzero nonsquare for every $i$. Since $-1$ is a square modulo every $l_i$, neither $u$ nor $u+1$ is zero modulo $l_i$. For $p\equiv u\bmod v$, $v_2(p+1)=2$, $p$ is inert and quadratic reciprocity gives $(l_i/p)=-1$. If $\alpha_i\bmod p=g^t$ for a generator $g$ of $\mathbf F_{p^2}^{\times}$, its norm is $(g^{p+1})^t$, whereas $\gamma_i=g^{-(p-1)t}$ is the $t$-th power of a generator of $T_p$. Thus all $\gamma_i\bmod p$ are nonsquares in $T_p$. Their indices in that cyclic group are odd.

The principal levels of the actual sections in [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md) divide $4b\ell$. For the concrete common level $N=120012=2^2\cdot3\cdot73\cdot137$ one can take
$$
 \alpha_j=1+120012 k_j i,\qquad
 (k_j)=(3,13,17,20,40,45,53,55,75,90,97,103,108).
$$
Here is an elementary primality certificate for all thirteen distinct norms $n_j=1+(120012k_j)^2$. Respectively take
$$
 (w_j)=(5,10,5,7,17,13,5,7,19,7,7,10,5).
$$
Direct repeated squaring gives $w_j^{n_j-1}\equiv1\bmod n_j$ and $w_j^{(n_j-1)/q}\not\equiv1\bmod n_j$ for every prime $q\mid120012k_j$. The checks may be reproduced with these integer instructions: for each $k,w$ as paired above, form $a=120012k$, $n=1+a^2$; test $\operatorname{pow}(w,n-1,n)=1$, and for each member $q$ of $\{2,3,5,11,13,17,53,73,97,103,137\}$ dividing $a$, test $\operatorname{pow}(w,(n-1)/q,n)\ne1$. These sets exhaust the prime factors of $n-1$. Hence $w_j\bmod n_j$ has order $n_j-1$, so $\varphi(n_j)\ge n_j-1$ and $n_j$ is prime. For any enlarged fixed marking the general ray-class construction above still applies.

## Primes with few possible odd index divisors

Put $z=x^{2/9}$. There are $\gg_v x/(\log x)^2$ primes $x<p\le2x$, $p\equiv u\bmod v$, for which every prime factor of $(p+1)/4$ is at least $z$. Here are the details of the sieve input. For squarefree $d$ prime to $v$, imposing $d\mid(p+1)/4$ gives the single reduced residue class $a_d\bmod vd$ defined by $p\equiv u\bmod v,\ p\equiv-1\bmod d$. Write $\mathcal X=(\mathrm{Li}(2x)-\mathrm{Li}(x))/\varphi(v)$. The sieving density is multiplicative $g(d)=1/\varphi(d)$; in particular $g(q)=1/(q-1)$ for $q\nmid v$. The remainders are the prime progression errors at $vd$. For every fixed $A>0$, the Bombieri–Vinogradov theorem gives
$$
 \sum_{\substack{d\le D\$d,v)=1}}
 \left|\#\{x<p\le2x:p\equiv a_d\bmod vd\}
           -\mathcal X/\varphi(d)\right|\ll_{v,A}x(\log x)^{-A}
$$
with $D=x^{1/2}(\log x)^{-B}/v$ for sufficiently large fixed $B$, by using the two endpoints and the maximum over reduced classes in that theorem.

The published sieve input can also be used with its weighted remainder hypothesis. Write the preceding errors as $r_d$, setting $r_d=0$ when $(d,v)>1$. For $d\le D$ one has $|r_d|\ll_v x/d$: bound the progression count by $2x/(vd)+1$ and its main term by $O_v(x/d)$, using $d/\varphi(d)\ll\log\log(3d)$ and the factor $1/\log x$. Hence Cauchy–Schwarz gives
$
 \sum_{d\le D}\mu^2(d)3^{\omega(d)}|r_d|
 \ll_v
 \left(x\sum_{d\le D}\frac{\mu^2(d)9^{\omega(d)}}d\right)^{1/2}
 \left(\sum_{d\le D}|r_d|\right)^{1/2}.
$
The first sum over $d$ is at most $\prod_{q\le D}(1+9/q)\ll(\log D)^9$. Applying Bombieri–Vinogradov with exponent larger than $2A+9$ makes the weighted error $O_{v,A}(x(\log x)^{-A})$. We use the classical published lower linear sieve of H. Halberstam and H.-E. Richert, *Sieve Methods*, Academic Press (1974), Theorem 8.4, p. 236, and the distribution theorem of E. Bombieri, *On the large sieve*, Mathematika **12** (1965), 201–225. Cohen's below-linked argument supplies a convenient primary-source application, rather than a new unproved hypothesis.

For dimension one, the lower linear sieve at level $D$ bounds the sifted count below by
$$
 \mathcal X\prod_{\substack{q<z\\q\nmid v}}
     \bigl(1-1/(q-1)\bigr)\bigl(f(\log D/\log z)+o(1)\bigr)
     -O_{v,A}\bigl(x(\log x)^{-A}\bigr).
$$
Its dimension condition follows from Mertens' formula, since $q>2$ and replacing $1/q$ by $1/(q-1)$ changes the products by uniformly bounded factors, with tail $1+O(1/w)$ for $q\ge w$. The product over $q<z$ is $\asymp_v1/\log z$ and $\log D/\log z\to9/4$. The lower sieve function $f(s)=2e^{\gamma_{\rm E}}\log(s-1)/s$ is positive for $2<s\le4$. Taking $A>3$ proves the claimed lower bound. This is the standard lower-sieve step in Cohen, §4.1, here run for the explicitly specified progression. The reduction modulo $v$ already removes every prime dividing $v$ from $(p+1)/4$. [Cohen, Lemmas 3.1, 3.2, 4.1](https://arxiv.org/pdf/math/0310205) [Gupta–Murty, *A remark on Artin's conjecture*](https://doi.org/10.1007/BF01388719)

There are at most four odd prime divisors, even with multiplicity: five factors $\ge z$ would have product $\ge x^{10/9}>(2x+1)/4$ for large $x$.

## Removing the small subgroups

For any fixed four of the $\gamma_i$, the number of primes $p$ off their denominators where their reduced subgroup has size $\le Y$ is $O(Y^{5/4})$. To see this choose $L=\lfloor Y^{1/4}\rfloor+1$. If $(L+1)^4>Y$, two distinct products $\prod\gamma_i^{a_i}$ with $0\le a_i\le L$ agree after reduction. For a nonzero vector $e$ with $\|e\|_\infty\le L$ we then have $\prod\gamma_i^{e_i}=1$ modulo the prime. Write this product as $u_e/v_e$ with Gaussian integer numerator and denominator formed by the indicated products of $\alpha_i,\bar\alpha_i$. Their complex sizes are $\exp(O(L))$. Multiplicative independence gives $u_e-v_e\ne0$, so $\log|N_{I/\mathbf Q}(u_e-v_e)|=O(L+1)$. Every rational prime detected divides one of these nonzero norms for the $O(L^4)$ possible $e$. The sum of their log norms bounds the number of distinct primes up to a constant factor, giving $O(L^5)$ as claimed.

If no $\gamma_i$ generates $T_p$ at a sifted prime, choose for each $i$ an odd prime $q$ dividing its index. All choices are among the at most four prime factors above. At least four of the thirteen indices share one such $q$. Those four elements lie in the subgroup of index $q$, of order
$$
                  (p+1)/q \le (2x+1)/x^{2/9}\ll x^{7/9}.
$$
There are only $\binom{13}{4}$ choices for the four elements. Thus at most $O(x^{35/36})$ primes in the interval can fail for all thirteen. Subtracting from the sieve lower bound proves the first assertion. Each large dyadic interval contributes $\gg1/\log x$ to the weighted sum over their union, so that sum diverges. A finite union of thirteen sets each with convergent sum would have convergent sum; this gives the asserted fixed member. The count alone does not imply positive natural density.

## Full angular closure and the local radius

For odd inert $p$ the angular group of local units is the product of its cyclic tame factor of order $p+1$ and its principal norm-one factor isomorphic under $\log_p$ to the anti-invariant line in $p\mathcal O_{I_p}$. Therefore topological generation by a fixed $\gamma_i$ requires, in addition to the proved tame condition, $v_p(\gamma_i^{p+1}-1)=1$. This separate prime-square condition is not a consequence of the sieve. The conditional density in the quadratic Artin problem concerns reduction modulo $p$ and involves Dedekind zeta functions of Kummer fields. No such hypothesis enters the finite-list result. [Roskam, *Artin's primitive root conjecture for quadratic fields*](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.360/)

By [R44, including its complete first-shell and moving-trace proof](R44-fixed-gaussian-difference-equation-and-original-moving-hecke-trace.md), for the original unprojected Gaussian difference series the accompanying geometric first-shell calculation uses exactly tame transitivity. On $v_p(t)>1/(p(p+1))$ the original primitive has no even-shell pole. Its cyclic average at each first odd node is $I_*$ when the tame order is $p+1$, independently of the depth of the principal component. Thus, at a prime where the usual group is infinite and $I_*=0$, it gives $R_p(H_{\alpha_i})\ge p^{-1/[p(p+1)]}$ in the original fixed parameter. The positive sieve statement and this local implication apply to the same fixed series. Their combination does not impose coefficient integrality.

For completeness, no finite list of fixed norm-one elements can generate the whole tame group at a cofinite set of inert primes. Fix $m\ge2$, choose complex $m$-th roots $\delta_i$ of the $\gamma_i$ on the unit circle, and let $L=I(\mu_m,\delta_1,\ldots,\delta_{13})$. This is Galois over $\mathbf Q$: the polynomials for conjugate $\gamma_i$ have reciprocal roots. Complex conjugation $c$ sends each $\delta_i$ and each root of unity to its inverse. Chebotarev gives positive density for the conjugacy class of $c$; for each such unramified rational prime choose a prime of $L$ whose Frobenius is $c$ itself. Away from denominators and $m$, the residue degree is two, $p$ is inert in $I$, $p\equiv-1\bmod m$, and every $\bar\delta_i$ has norm one in $\mathbf F_{p^2}$. Hence every $\bar\gamma_i$ is an $m$-th power in $T_p$, whose $m$-th powers have index $m$. The argument applies to any finite choice, regardless of the sieve estimate for the primes where it succeeds.

## The adelic distinction for an algebraic difference equation

Bost–Chambert-Loir Definition 3.7 asks for analytic germs at every completion and a positive product of the nonarchimedean arithmetic *sizes*. After Corollary 3.9 they give $\log(1+t)$ as a series with radius one at every prime and arithmetic sizes $p^{-1/(p-1)}$, with zero product. Their Theorem 6.1 assumes this arithmetic analyticity and strictly positive canonical Arakelov degree to conclude algebraicity. Improving an ordinary convergence radius at primes in a set of divergent $\sum\log(p)/p$ does not establish these hypotheses at the remaining primes, or even give the sizes at the selected primes. [Bost–Chambert-Loir, §§3 and 6](https://arxiv.org/pdf/math/0702593)

The distinction already occurs for a rational right-hand side and one of the same non-torsion Gaussian multipliers. For $\gamma=\alpha_i/\bar\alpha_i$, set
$$
 J_\gamma(t)=\sum_{m\ge1}\frac{t^m}{\gamma^m-1}.
$$
It satisfies $J_\gamma(\gamma t)-J_\gamma(t)=t/(1-t)$. At any odd unramified finite place away from the support of $\gamma$, write $s$ for its residual order. For $s\nmid m$ the coefficient is a unit; for $m=sk$ its denominator has valuation $v(\gamma^s-1)+v_p(k)$ with the normalization $v(p)=1$. The latter follows by the binomial theorem or the principal-unit logarithm. Hence its radius equals one at every such place. The valuation at $m=p+1$ is negative for every tame generating inert prime.

Yet $J_\gamma$ is transcendental over $\overline{\mathbf Q}(t)$. Otherwise $L=\overline{\mathbf Q}(t,J_\gamma)$ is finite over $\overline{\mathbf Q}(t)$ and stable in both directions under $t\mapsto\gamma t$, by the displayed difference equation. The normalized field trace of $J_\gamma$ is a rational function $R(t)$ with $R(\gamma t)-R(t)=t/(1-t)$, since trace commutes with the semilinear automorphism. Along the infinite orbit $\{\gamma^j:j\in\mathbf Z\}$ the right side has exactly one pole. If $R$ has no poles there, its difference has none. If the set of its pole indices there has least and greatest elements $a,b$, the difference has poles at the two distinct indices $a-1,b$, since just one summand has a pole at each endpoint. This contradiction proves the claim. Thus an algebraic difference equation and unit-disk analyticity, even at every good prime, require additional arithmetic input for algebraicity.

There is a further distinction for a criterion allowing meromorphic uniformization. In [Tang, Definition 3.1.3 and Theorem 3.1.5](https://web.math.princeton.edu/~yunqingt/p-curv.pdf), which states André's criterion, the uniformizing pair is allowed to be meromorphic. R44 proves that $H_\alpha=(BH_\alpha)/B$ already has meromorphic continuation to $v_p(t)>1/(p(p+1))$ at every sufficiently large inert $p$, without either the bad-Sha hypothesis or tame generation. Thus the additional holomorphic radius in (5) of R44 is not automatically a gain in that meromorphic uniformization radius. That theorem also imposes $\tau(H_\alpha)=0$ and $\rho(H_\alpha)<\infty$ for its explicit global coefficient-height quantities. No such estimate is inferred here.
