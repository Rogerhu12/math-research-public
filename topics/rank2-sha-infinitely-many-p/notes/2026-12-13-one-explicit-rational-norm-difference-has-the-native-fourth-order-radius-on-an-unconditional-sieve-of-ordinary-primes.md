# One explicit rational norm difference has the native fourth-order radius on an unconditional sieve of ordinary primes

Put $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, $f=90$, and let $G(z)=\sum_{n>0}a_nz^n$ be the original primitive elliptic source in its invariant additive parameter. Let $\zeta$ be a primitive sixteenth root of unity, $F=\mathbf Q(\zeta+\zeta^{-1})$, $\xi=2+\zeta+\zeta^{-1}$, and $(q_0,q_1,q_2,q_3)=(2,3,5,7)$. Define the positive rational integers
$$
 D_n=N_{F/\mathbf Q}\left(\sum_{i=0}^3\xi^i(q_i^n-1)\right),
 \qquad Y(z)=\sum_{n>0}\frac{a_n}{D_n}z^n.                           \tag{1}
$$
The coefficients of the full germ $Y(\log_A t)$ belong to the original field $K$, with $t=-x/y$. Every choice in (1) is fixed before choosing the study prime.

For every sufficiently large $X$ there are $\gg X/(\log X)^2$ primes $X<p\le2X$, all split in $K$, with the following property at either connected mark. Write $r_j=p^{-1/\varphi(p^j)}$ and use the original trivial-tame Mellin order $d_p(G)$. The radius $R_p$ of the **full** germ in $t$ satisfies
$$
 d_p(G)<4\quad\Longrightarrow\quad R_p=r_1,\qquad
 d_p(G)\ge4\quad\Longrightarrow\quad R_p\ge r_2.                      \tag{2}
$$
In particular divergence at any root $t^p=p$ is equivalent to $d_p(G)<4$ on this sieve and suffices for finiteness of the entire usual $p$-primary group on $A/\mathbf Q$. Its complex continuation in $z$ is meromorphic and transcendental over $\mathbf C(A)$. If the original fourth-order condition holds at all but finitely many sieve primes, then the gain over the first radius for this one transcendental germ satisfies
$$
 \sum_{\substack{p\le X\\p\ {\rm in\ the\ sieve}}}
       (\log R_p-\log r_1)\gg \log\log X .                            \tag{3}
$$
Here one may use disjoint dyadic intervals to define the sieve. All its assertions are unconditional implications, with no hypothesis on the wild index of any of the four small integers.

## A split sieve and four prescribed generators

Sieve $p\equiv115\bmod144$ for which $m=(p-1)/6$ has no prime factor $\ell\le X^{2/9}$. In this progression $(m,6)=1$. For a squarefree $d$ coprime to $6$, the condition $d\mid m$ restricts $p$ to one reduced class modulo $144d$. Its density relative to the progression is $1/\varphi(d)$. Thus the problem has sieve dimension one. Bombieri–Vinogradov on the dyadic interval supplies the required sum of absolute remainders to level $X^{1/2}/(\log X)^B$ with arbitrary logarithmic saving on taking $B$ large. The ratio of log level to log sifting limit tends to $9/4>2$, so the lower-bound linear sieve gives $\gg X/(\log X)^2$ primes. For the same application of these two classical theorems see the proof of Proposition 6.1 in [Fan and Pollack, *Counting primes with a given primitive root, uniformly*](https://doi.org/10.1112/mtk.70055).

For all these primes except $O(X^{35/36}/\log X)$ the four fixed integers generate $\mathbf F_p^\times/\mu_6$. Indeed, otherwise their joint subgroup in $\mathbf F_p^\times$ has size at most $2X^{7/9}$, by a prime divisor of its index after adjoining $\mu_6$. For a subgroup of size $\le T$, pigeonhole on a four-dimensional cube gives a nonzero relation $\prod q_i^{u_i}=1\bmod p$ with $\max|u_i|\ll T^{1/4}$. The nonzero integer obtained by clearing its denominator has logarithmic size $\ll T^{1/4}$. Multiplicative independence ensures it does not vanish. Summing over the $O(T)$ possible relations bounds the number of such primes in the dyadic interval by $O(T^{5/4}/\log X)$. Take $T=2X^{7/9}$. Our progression also gives $p\equiv3\bmod16$, whose image modulo sign has order four. Hence $F$ is unramified of residue degree four at $p$.

## The full denominator and the native center

Write $\sigma_q$ for $z\mapsto qz$ and set
$$
 L_\tau=\sum_i\tau(\xi)^i(\sigma_{q_i}-1)
       \quad(\tau\in{\rm Gal}(F/\mathbf Q)),\qquad D=\prod_\tau L_\tau.
$$
Then $DY=G$ on positive powers, by (1). The primitive distribution relation for the units of $\mathcal O_K$ gives $G([u]Z)=G(Z)$ for $u\in\mu_6$, since $t_f(u)=u$. Thus $Y$ has the same fixed symmetry. Over a completed unramified study field we may use the integral multiplicative formal coordinate of the [ordinary conductor rule](2026-12-13-the-first-uncancelled-character-gives-the-exact-torsion-radius-and-one-fixed-integer-multiplier-tests-every-ordinary-study-prime.md). On every tame character $\chi$ which occurs, $\chi|_{\mu_6}=1$. If $\chi\ne1$, some $\chi(q_i)\ne1$ by the joint generation just proved. The four powers of each $\tau(\xi)$ are independent over $\mathbf F_p$ at reduction. The constant coefficient $\sum_i\tau(\xi)^i(\chi(q_i)-1)$ is therefore a unit. Every $L_\tau$ acts by an integral Iwasawa-algebra unit on this entire tame component.

On the trivial tame component put $\gamma=1+p$, $w_i=\log_p(q_i)/\log_p(\gamma)$, $k=\min_i v_p(w_i)$, $w_i=p^k u_i$. At least one $u_i$ is a unit. With $X$ the Iwasawa variable and $V=(1+X)^{p^k}-1$, the actual denominator on this component is
$$
 D=V^4\prod_\tau
 \left(\sum_i\tau(\xi)^i\,\frac{(1+V)^{u_i}-1}{V}\right).            \tag{4}
$$
Each parenthesis is a unit since $\sum_i\tau(\xi)^i u_i$ is nonzero on reduction, by the same residue-field independence. The four conjugates account for exactly four copies of the common wild operator. Formula (4) also treats simultaneous exceptional lifting of the small integers.

For completeness, restrict $G$ to the measure on the units by the operator $1-(\pi/p)\sigma_\pi$ of the conductor rule. This operator commutes with $D$ and acts invertibly on zero-constant functions on any disk strictly inside the unit disk. When $d_p(G)\ge4$ the bounded principal Mellin series divides by $X^4$ integrally. Cancel these four factors of $V$ in (4). All remaining factors of $V/X$ are $1+X-\epsilon$ with $\epsilon$ a nontrivial root of $p$-power order. The analytic inversion of the conductor rule makes each of them invertible on every closed disk of radius $<r_2$. Unit power series in $X$ act there by their convergent series in $\sigma_\gamma-1$. The nonprincipal components were already units. This constructs the analytic solution there and its positive coefficients are the unique ones in (1).

For the converse, analytic continuation as a Taylor series across $r_1$ admits the continuous Mahler pairing with $\mathbf1_{\mathbf Z_p^\times}\log^j\langle x\rangle$, $0\le j\le3$, from the [first-torsion test](2026-12-13-failure-of-the-original-ordinary-inverse-has-exactly-the-first-torsion-radius-and-is-detected-by-second-division-of-any-nontorsion-point.md). Each $L_\tau$ sends such a test to a linear combination of tests of strictly lower logarithmic degree, by multiplying $x$ by each $q_i$ and subtracting. The fourfold product kills the test, so the unit measure of $G$ annihilates all four moments. This would give $d_p(G)\ge4$. Finally $R_p\ge r_1$ always here. On $a_n\ne0$ we have $6\mid n$, and independence of the four residual basis elements shows $v_p(D_n)=4\min_i v_p(q_i^n-1)$. This is either zero or $O_p(1)+4v_p(n)$ by the lifting formula for powers of units. Thus the denominators do not shrink the convergence disk of the original additive Taylor series inside its first exponential radius. The usual logarithm identifies this open disk in $t$ and $z$. This proves (2). The test $|p^{1/p}|\in(r_1,r_2)$ and the original inequality $d_p(G)\ge2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$ with even excess give the stated implication. Since $\log r_2-\log r_1=(\log p)/p$, summing the dyadic lower bound gives (3).

## The complex poles of the fixed germ

At a real embedding write $\xi_\tau=\tau(\xi)>0$. In the positive-degree coefficient of $L_\tau$, extract $\xi_\tau^3 7^n$. The residual factor is $1$ plus a linear combination of $(5/7)^n,(3/7)^n,(2/7)^n,(1/7)^n$, with coefficient $\xi_\tau^{-1}>0$ at $(5/7)^n$. Each inverse may be expanded geometrically for all sufficiently large $n$. Their product expresses the tail of $Y(z)$ as a convergent sum of multiples of tails of $G(\lambda z)$, with
$$
 \lambda=7^{-4}\prod_{\ell=1}^{s}r_\ell,\qquad
 r_\ell\in\{5/7,3/7,2/7,1/7\}.
$$
To justify continuation on any compact disk, choose a fixed Taylor truncation degree $n_0$ large enough that for each embedding the sum of the absolute coefficients times $r_\ell^{n_0}$ is $<1$. The sum of the absolute dilation coefficients weighted by $\lambda^{n_0}$ is then finite. Only finitely many dilations have $\lambda|z|$ outside any fixed small disk at $O$. All others converge normally there by the $O((\lambda|z|)^{n_0})$ estimate on the Taylor tail. This gives the asserted meromorphic continuation.

Take a lattice period $\Omega$ with lattice $\Omega\mathcal O_K$. The primitive source has a simple pole at $\Omega/f$ and none at a positive real multiple of $\Omega$ smaller than $1/f$. At
$$
                 z_j=\frac{7^{4+j}\Omega}{5^j f},\qquad j\ge0,
$$
a dilation can have a pole only if it contains at least $j$ choices of $5/7$. Indeed $f\lambda z_j/\Omega$ is a rational number and at a pole must lie in $\mathcal O_K\cap\mathbf Q=\mathbf Z$. With at least $j$ such choices, $\lambda z_j/\Omega\le1/f$, with equality only for the word consisting entirely of those $j$ choices. Its total coefficient is nonzero: every partition of the $j$ factors among the four conjugates has the same sign $(-1)^j$ and positive absolute coefficient. So $z_j$ is an actual pole. Its class modulo the elliptic lattice has $5$-part of order $5^{j+v_5(f)}$. A monic algebraic equation over $\mathbf C(A)$ would put all poles above the finite union of the pole sets of its coefficients on $A$. These distinct classes contradict such an equation.

The transversal sieve controls ordinary radii; a global algebraization would additionally require estimates on the actual finite jets at the other places, including primes larger than the jet order. The logarithmic divergence in (3) alone supplies no such estimate.
