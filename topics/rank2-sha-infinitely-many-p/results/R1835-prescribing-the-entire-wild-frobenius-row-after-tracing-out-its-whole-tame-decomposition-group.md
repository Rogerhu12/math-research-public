# R1835 — Prescribing the entire wild Frobenius row after an actual tame trace on both kinds of study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-prescribing-the-entire-wild-frobenius-row-after-tracing-out-its-whole-tame-decomposition-group.md)。以下保留全部证明正文。

# Prescribing the entire wild Frobenius row after an actual tame trace on both kinds of study prime

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\omega)$, $f=90$. Let $v\mid p$ be the study place and put $k_0=\mathbf F_{Q_0}$, its residue field. Write $\beta=\psi(v)$ for the scalar of arithmetic Frobenius, so $N\beta=Q_0$. At inert primes $\beta=-p$, $Q_0=p^2$; at split primes use the marked generator of the selected degree-one prime and $Q_0=p$. Suppose $p$ is sufficiently large. There are two families.

* For each inert $p$, take any fixed $d\ge3$ prime to $p$ such that $(-p)^d\equiv1\bmod f$, for instance three times the order of $-p$ modulo $90$. Every depth $j\ge1$ below is allowed.
* For each ordinary $p$ use a fixed $d\ge3$ prime to $p$ and an $e\in\mu_6$ so that $e\beta^d\not\equiv1\bmod\bar v$. For instance first choose $d\equiv1\bmod(p-1)$, prime to $p$, then at most one $e$ is forbidden. For the fixed positive-density ordinary ray in [the one-sided ordinary transfer](../notes/2026-12-11-removing-the-conjugate-auxiliary-primes-from-the-ordinary-frobenius-conductor-with-its-full-euler-transfer.md) take $e=\omega$ and $d\equiv1\bmod\operatorname{lcm}(24,p-1)$, prime to $p$. This keeps a nonanomalous prime at each sufficiently large depth. In the general ordinary family take the depth sufficiently large for the fixed $p,d$.

Put $e=\omega$ in the inert family, $\alpha=e\beta^d$, $n=p^j$, $\mu=\Phi_n(\alpha)$. At inert primes use the modulus $(\mu)$. At ordinary primes retain only the larger prime-ideal exponent over each rational prime as in the ordinary transfer, and use either the marked orbit directly at the remaining $\mathfrak m$ or the transfer of the full $\mu$ orbit with all omitted Eulers included. Denote this new ray group by $G$ and the corresponding coefficients by $D_g$. Its decomposition group at $v$ is cyclic of exact order $dn$. Let $\sigma$ be arithmetic Frobenius, with $\overline{D_{g\sigma}}=\overline D_g^{\,Q_0}$. Thus $H_t=\langle\sigma^n\rangle$ is its entire prime-to-$p$ part of order $d$, and $H_w=\langle\sigma^d\rangle$ has order $n$.

For **every** $z\in\mathbf F_{Q_0^n}$ there are primitive ray marks $g$ with
$$
                        \sum_{\rho\in H_t}\overline{D_{g\rho}}=z .   \tag{1}
$$
These are coefficients of the genuine global ray pushforward to $G/H_t$. The entire Frobenius row on the coset of the remaining wild decomposition group is then exactly $(z^{Q_0^{dh}})_{0\le h<n}$. Thus the projected marked coefficients include every possible normal-basis input in this fixed residue field, as well as every possible input of shorter Frobenius length. Equivalently one may force its first nonzero binomial moment at any index $0\le i<n$ with any prescribed nonzero value in $k_0$. The assertion concerns the true tame *decomposition group*. A further global prime-to-$p$ quotient of $G/H_t$ can still combine different rows.

## The modulus and the exact Frobenius order

Work over $\mathbf F_{Q_0^d}$ on the twist with Frobenius $[\alpha]$. As in [the Frobenius-coset count](../notes/2026-12-10-equidistribution-of-the-original-marked-frobenius-moments-on-a-one-sided-conductor-at-every-depth.md), its $\mu$-torsion is the entire trace-zero subgroup over the relative last layer $\mathbf F_{Q_0^{dn}}/\mathbf F_{Q_0^{dn/p}}$. All old weights are kept. In fact the original old rational function before twisting descends over $k_0$: Frobenius sends each $A_b$ to $A_{\beta b}$ and $\epsilon(\beta)=1$. This also follows from $\beta=\epsilon(z)z$ for the chosen generator of $v$ and $\epsilon(u)=u^{-1}$ on $\mu_6$. The constant old sum vanishes, and the $\mu_6$-invariance permits the twist over $\mathbf F_{Q_0^d}$.

At an inert prime the exact order of the rational $(-p)^d$ modulo every prime in $\mu$ is $3n$, forcing one-sided split rational conductors as before. Since $\alpha\equiv\omega\bmod90$, the native old character again gives $\epsilon(\mu)=(-\omega^{2n/p})^{-1}\ne1$ and some nonanomalous $q$ at all $j$. At an ordinary prime there are no factors above $p$ by the condition on $\bar v$ and the fact that $\alpha$ is divisible by $v$. If $q$ were inert in $K$, then $q\equiv\pm1\bmod n$. The plus case gives $q\le|\alpha-\bar\alpha|\le2p^{d/2}$, and the minus case gives $q\mid p^d-1$; both are impossible once $n>2+p^d+2p^{d/2}$. Therefore every remaining $q$ splits and is $1\bmod n$. Multiplicative independence of $\alpha,\bar\alpha$ follows from their valuations at $v,\bar v$; Corvaja–Zannier, Corollary 1 of [the height inequality for S-units](https://arxiv.org/pdf/math/0311030), bounds the norm discarded in keeping one side by $\exp(o_{p,d}(n))$. The cited ordinary transfer proves this from the conjugate gcd. Its exact Euler operator after translating the labels is $\prod_{\lambda\ {\rm discarded}}([l]^*-\bar\psi((l))/Nl)$, one factor per distinct discarded prime. The full term has a surviving simple pole and its degree is $\exp(o_{p,d}(n))$. On the specified ordinary ray $d\equiv1\bmod24$ also preserves the relevant residues at $2,5,9$ of $\beta^d$ (at $9$ one has $\beta\equiv1$), hence the nonanomalous witness persists by the same old character computation.

At either type $\sigma^d$ has exact order $n$ in the remaining full ray because $e\beta^d$ has this order at every individual remaining prime power, and the quotient by global units preserves the $p$-part. Also $\beta^{dn}\in\mu_6\bmod\mathfrak m$, so $\operatorname{ord}\sigma=hn$ with $h\mid d$. If $h<d$, then for one $u\in\mu_6$,
$$
                \mathfrak m\mid(\beta^{hn}-u),\qquad
                N\mathfrak m\le(Q_0^{hn/2}+1)^2 .
$$
In the inert case $N\mathfrak m\asymp Q_0^{d(n-n/p)}$, and in the ordinary case its logarithm is $d(n-n/p)\log Q_0+o_{p,d}(n)$. These are incompatible with $h\le d/2$. In the inert case the absolute constants are uniform even when $d$ is chosen as three times the order modulo $90$. This proves the claim about the decomposition group.

## The entire tame trace

Put $L=\mathbf F_{Q_0^{dn}}$, $L_w=\mathbf F_{Q_0^n}$. On a primitive marked point $P$ the reduction of the original coefficient is a rational function $F(P)$ over the indicated twist, and equation (1) reads exactly $\operatorname{Tr}_{L/L_w}F(P)=z$. This remains true for the ordinary transferred coefficients: after a translation of the ray marks they are values of the above Euler-transformed function with its noncancelled simple pole.

The primitive-point additive character sum bound is
$$
       \left|\sum_{P\ {\rm primitive}}\chi(F(P))\right|
                \le 2\deg(F)\,2^{\omega(N\mathfrak m)}|L|^{1/2}
                         \qquad(\chi\ne1).
$$
Use Kohel and Shparlinski's complete elliptic curve subgroup estimate with the simple-pole test followed by inclusion–exclusion, as in the two cited proofs. To impose the single value of the field trace, use additive Fourier inversion on $L_w$ and the nontrivial pullbacks along the surjective field trace. The count of primitive points is therefore their total number divided by $Q_0^n$, with an absolute error at most the displayed bound. Passing to primitive ray marks divides the count by six.

The total point count is $N\mathfrak m\prod_{q\mid N\mathfrak m}(1-1/q)$. In the inert case $\omega(N\mathfrak m)\le \log(N\mathfrak m)/\log(3n+1)$ and each Euler factor here is at least $1-1/(3n+1)$. Hence the total is at least $Q_0^{d(n-n/p)-O(d/(j\log p))}$, and $2^{\omega(N\mathfrak m)}\le Q_0^{O(dn/(j\log p))}$ with uniform constants. These estimates allow every $d$ as specified and every $j$ at all sufficiently large $p$. In the ordinary case the total is $Q_0^{d(n-n/p)}\exp(o_{p,d}(n))$ and both the degree and the inclusion–exclusion loss are $\exp(o_{p,d}(n))$. The main exponent after division is $d(1-1/p)-1$, whereas the square-root exponent is $d/2$. The strict inequality $d(1/2-1/p)>1$ holds for $d\ge3$ and $p>6$. This proves (1) for the stated ranges. On $L_w/k_0$ the automorphism $\sigma^d$ generates the cyclic extension of degree $n$ because $d$ is prime to $p$. The normal-basis divided-derivative calculation gives the asserted full range of leading moments.

## Consecutive conjugate-conductor operations in the inert case

For every fixed $0<e_0<1/2$, every sufficiently large inert $p$, every $j\ge1$, and any $t\le(1/2-e_0)p$, one can choose the allowed $d$ so as to prescribe (1) simultaneously and independently at the $t$ adjacent translates $g,\bar\mu g,\ldots,\bar\mu^{t-1}g$. Here $\bar\mu$ is the conjugate conductor generator acting through the one-sided ray. This is the complete Artin action of the conjugate generator, including when $\bar\mu$ is composite. Inserting one smoothing factor for that ideal thus gives a full tame-traced wild row with arbitrary prescribed residue. The operation of omitting an Euler factor at each prime divisor of the conjugate ideal is a different polynomial.

To see the small representative for the inverse, write $x=(-p)^d$, so $\alpha=\omega x$, $\bar\alpha=\omega\alpha$. Since $x\equiv1\bmod90$ and $(n,3)=1$, put
$$
                u=\frac{1-\bar\alpha^{n/p}}{1-\omega^n}\in\mathcal O_K .
$$
The denominator generates the prime above $3$ and divides the numerator. In $\mathcal O_K/(\mu)$ we have $\alpha^n=1$, and the exact identity
$$
         \bar\mu u=\frac{1-\bar\alpha^n}{1-\omega^n}\equiv1\bmod\mu
$$
uses the invertibility of $1-\omega^n$ there. Consequently multiplication of all the marks by $u^{t-1}$ turns the $t$ specified translates into $P,[u]P,\ldots,[u]^{t-1}P$ in reverse order. The factor $u$ is prime to $p$ and $Nu\le(1+p^{dn/p})^2/3$; for large $p$ this is at most $Q_0^{dn/p}$. It is a nonunit in $\mathcal O_K$.

Take any nonzero $k_j'$-linear combination of these $t$ functions on the elliptic curve, with $k_j'=\mathbf F_{Q_0^{dn}}$. If the highest nonzero index is $a$, take a point of exact annihilator $(fu^a)$ over the geometric residue field whose image under $[u]^a$ is an old pole. This exists in the prime-to-$p$ cyclic division module; every primitive old $f$-mark is a pole. Every smaller power has image of exact annihilator $(fu^{a-b})$ for $b<a$, larger than $(f)$. Thus the highest term supplies a simple pole that cannot cancel. The degree of the combination is at most $Dt Q_0^{dn(t-1)/p}$. Character orthogonality for all $t$ field traces, with this uniform bound for every nonzero linear combination, gives the number of primitive points above any tuple of $t$ wild values as
$$
 \frac{|E[\mu]^*|}{Q_0^{nt}}
       +O\big(Dt\,2^{\omega(N\mu)}Q_0^{dn/2+dn(t-1)/p}\big).
$$
The leading exponent exceeds the square-root exponent, before the inclusion–exclusion factor, by $n(d/2-t-dt/p)$. Choose a multiple $d$ of $\operatorname{ord}_{90}(-p)$, prime to $p$, with $d>2p/e_0$. Then $d/2-t-dt/p>e_0d/2$. The uniform bound $2^{\omega(N\mu)}=Q_0^{O(dn/(j\log p))}$ and the previous Euler-product estimate absorb the remaining errors. This proves positivity and the assertion after passage to unit orbits. In particular these prescribed residues also detect every nonzero linear combination of fewer than $t+1$ consecutive translates with a nonzero reduced coefficient. They keep the decomposition-complement labels which occur in (1).