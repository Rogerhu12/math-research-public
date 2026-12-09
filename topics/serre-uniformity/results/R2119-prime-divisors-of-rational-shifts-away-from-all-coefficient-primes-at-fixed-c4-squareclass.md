# Large prime divisors of rational shifts of the original invariant at fixed squareclass of $c_4$

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。height_recover 冻结源 `5a2f98a85c85dc635717021de2770db4f59304e2`；root 全文及主文献公式复核，global 与 auxiliary_orbits 独立审定。固定的是原曲线的 c4 平方类，不是原二分域。本文只给必要的大素因子质量，不声称原始例外层已被绝对排除。

Let $J=A/D$, in lowest terms with $D>1$, be the invariant of an original rational non-CM curve, $H=h(J)$. Let $N>1$ be any product of attained Cartan prime powers above 37, with distinct underlying primes. The original Tate conditions at **each** $q\mid D$ are $N\mid v_qD$ and $N\mid(q^2-1)$, with every $q\mid D$ prime to $N$. Fix the rational squareclass of $c_4$, equivalently the possibly split field

$$
 F=\mathbb Q(\sqrt{J(J-1728)}).

$$
Indeed $J(J-1728)=c_4^3 c_6^2/\Delta^2$. We allow $F=\mathbb Q$. Fix also $c=r/s\in\mathbb Q$ with $s>0$ and $(r,s)=1$. Put $Z=|sA-rD|$ and $\Phi(x)=\log x/\log\log(3x)$ for $x\ge 3$.

**Theorem.** There are effective positive constants $b,K,N_0$, depending only on $F,c$, with the following property. For $N>N_0$, let $\mathcal E$ be any set of at most $\exp(b\Phi(N))$ rational primes up to $N\exp(b\Phi(N))$. Then $Z\ne0$ and

$$
 \sum_{\substack{q\mid Z,\ q\nmid N,\ q\notin\mathcal E\\
                 q>\sqrt N\exp(b\Phi(N))}}
       v_q(Z)\log q\ \ge\ H\{1-K\exp(-b\Phi(N))\}.                 \tag{1}

$$
Thus above the square-root threshold, outside every coefficient prime, either there are more than $\exp(b\Phi(N))$ prime divisors or one exceeds $N\exp(b\Phi(N))$. The assertion is simultaneous for any prescribed finite set of distinct rational shifts after taking common constants. The primes counted sufficiently far out for distinct shifts are disjoint. In particular (1) applies at a single attained prime, to $A$ and $A-1728D$, including every valuation at that coefficient prime in the discarded part. No size restriction is imposed on $D$.

## The mark and the archimedean contribution

Choose a root $u$ of $u+u^{-1}=2-J/432$. It lies in $F$ and is a relative norm-one number when $F$ is quadratic. For $q\nmid 6D$, both roots are units. At $q\mid D$, the roots have opposite rational valuations of absolute value $v_qD$ and already lie in $\mathbb Q_q$, by the two distinct Newton slopes with degree-one factors. At $2,3$ there is no pole of $J$, by the original Tate conditions. The absolute values of the two rationally normalized valuations of $u$ are at most $v_q(432)$ there. These facts also give $h(u)\ll 1+H$. They are the signed divisor input in [the simultaneous pole ideal](R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md).

Suppose first that $F$ is quadratic. Write $h=h_F$. In fractional ideals $(u)=\mathfrak a\mathfrak b^N$, where $\mathfrak a$ includes the entire divisor at 2 and 3, hence comes from a fixed finite list (multiply the displayed rational local bounds by the ramification index). The support of $\mathfrak b$ lies only at poles. Write $(z)=\mathfrak a^h$ with $z$ in a fixed finite list and $(\gamma)=\mathfrak b^h$. In the real quadratic case let $\epsilon$ be a fundamental unit. We can choose the generator $\gamma$ so that $u^h=z\epsilon^j\gamma^N$ with $0\le j<N$. Roots of unity can be put into $\gamma^N$, as $N$ is prime to their order. In the imaginary case omit the unit term. Dividing by the conjugate gives

$$
 u^{m_0}=z_0\epsilon_0^j g^N,\qquad
 m_0=2h,\quad z_0=z/\bar z,\quad \epsilon_0=\epsilon/\bar\epsilon,\quad
 g=\gamma/\bar\gamma.                                                \tag{2}

$$
All three bases have norm one, and $h(g)\ll_F 1+H/N$, by taking heights in (2). In the split case take $m_0=1$, omit $\epsilon_0$, and use the rational identity $u=z_0 g^N$, with $z_0$ from the finite list allowed by the 2,3-valuations (take either sign). In both cases $g$ is a local unit at every nonpole, including the places over 6.

Let $\beta,\beta^{-1}$ be the roots of $\beta+\beta^{-1}=2-c/432$, and put $F_c=\mathbb Q(\sqrt{c(c-1728)})$, interpreted as $\mathbb Q$ for the repeated root. The compositum $L=F F_c$ has degree at most four. We use

$$
 J-c=-432 (u-\beta)(u-\beta^{-1})/u .                              \tag{3}

$$
If $(u/\beta)^{m_0}=1$ for either choice of root, then $u$ and $J$ belong to fixed finite lists, since $\mu(L)$ is finite. This includes $Z=0$. Each member with $D>1$ has bounded $N$ by $N\mid q^2-1$ for any $q\mid D$. Enlarge $N_0$ accordingly. In what follows

$$
 \Xi=(u/\beta)^{m_0}=\alpha\,\epsilon_0^j g^N\ne1,\qquad
 \alpha=z_0\beta^{-m_0},                                             \tag{4}

$$
for either choice. The factor $\alpha$ ranges through a fixed finite list dependent on $F,c$.

If $|J-c|$ is sufficiently small, $u$ is in a compact annulus depending on $c$; by (3) one can choose $\beta$ with $|u/\beta-1|\ll_c |J-c|^{1/2}$, also when the roots coincide. For this choice $|\Xi-1|\ll_{F,c}|J-c|^{1/2}$. The Baker–Wüstholz bound for a nonzero complex logarithmic form gives

$$
 \log^+(1/|J-c|)\ll_{F,c}(1+H/N)\log(2N).                          \tag{5}

$$
Indeed in (4) at most $g$ has variable height, and to make a logarithm of the product near one use the principal logarithms of the bases and add $2k\log(-1)$, with $|k|\ll 2+N$. Near one the nonzero logarithm is $O(|\Xi-1|)$; elsewhere the required estimate is immediate. The height factors of the fixed bases and $-1$ are bounded. For large $|J|$, $Z=sD|J-c|$ has $\log Z=H+O_c(1)$. For bounded $|J|$, the same identity and (5) give, in both cases,

$$
 H-O_{F,c}((1+H/N)\log(2N))\le\log Z\le H+O_c(1).
 \qquad H\ge N\log(N+1)/2 .                                        \tag{6}

$$
The last inequality follows from a single true $q\mid D$.

## The residue subgroup at a prime of a shift

Ignore for now a finite set of primes depending on $F,c$. Include in it the primes over 6, the conductors of both fixed fields, the primes in $s$, and the prime factors of each **nonzero** member of $r,r-1728s$. If $q\mid Z$ outside this set, then $q\nmid D$. In (3) all three numbers are units. Some choice of $\beta$ gives $v_q(u/\beta-1)\ge v_q Z/2$. Integer powers do not decrease a positive valuation of a unit minus one, so

$$
 v_q Z\le 2v_q(\Xi-1).                                               \tag{7}

$$
We normalize $v_q(q)=1$ throughout. For $c\ne0,1728$, $J(J-1728)\equiv c(c-1728)\ne0\bmod q$. The Frobenius at $q$ on the two quadratic fields therefore has the same sign, with sign $+1$ by convention for a split field. If the residue degree $f$ in $L$ is two, its Frobenius $\sigma$ acts as the conjugation on both genuine fields. For $c=0,1728$, $\beta$ is $1,-1$, respectively. Here the only moving residue field is that of $F$; in the inert case $\beta$ is still sent to $\beta^{-1}$. Thus in all cases $f=1$ or else $f=2$ and every factor in (4) satisfies $\sigma(y)=y^{-1}$. At a split rational $F$, an inert second field cannot occur for a nonbranch shift with $v_qZ>0$.

Fix a large $q$ of this kind. We adjoin $k$ multiplicatively independent local units with exponent zero to (4). If $F$ is a field, choose $k$ distinct rational primes $\ell$ split in $F$, each at most $C_F(2k)^C$ for an effective absolute exponent $C$. For instance take a prime $l$ between $2k$ and $4k$, coprime to the fixed conductor, and $k$ different invertible classes modulo $l$, each extended to the class 1 modulo the conductor. An effective Linnik bound in these progressions gives the assertion. For small $k$ enlarge $C_F$. Write $\mathfrak l^h=(\lambda_\ell)$ above each chosen $\ell$. In a real field multiply by a power of the fundamental unit to balance the two archimedean logarithms within $O_F(1)$ of each other. In an imaginary field the two moduli already agree. The resulting

$$
 y_\ell=\lambda_\ell/\bar\lambda_\ell,\qquad h(y_\ell)\ll_F \log(2k)

$$
are independent by their disjoint nontrivial fractional ideal supports. They are norm-one units locally at $q$ provided $C_F(2k)^C<q$. For rational $F$, use distinct rational primes with the same size bound as the $y_\ell$; only $f=1$ occurs at the good marked primes in that case. This is the auxiliary-factor method of Stewart, as described by Yu. No requirement that the original bases be independent of the new ones is imposed.

We apply K. Yu's Theorem 1, (1.24), with $n=k+O(1)$ bases, the extra bases carrying exponent zero, $d=[L:\mathbb Q]\le4$, and $B=\max(3,N)$. In his notation $\mathfrak b$ runs over independent subsets of full rank. For **every** such subset the field of residues contributes

$$
 \frac{q^{f}}{\delta(\mathfrak b)}\ll q .                            \tag{8}

$$
For $f=1$ this is immediate. If $f=2$, each member of $\mathfrak b$, including the new bases if selected, has $\sigma$-norm one. For rank at least two, Yu's (1.5)–(1.6) use generators $\vartheta_i$ of a saturated lattice. A power of each $\vartheta_i$ lies in the group generated by the chosen bases and a root of unity of $L$. Hence $\vartheta_i\,\sigma(\vartheta_i)$ is itself a root of unity in $L$. The finite-field norms of all the generators of the residual group, including the fixed root of unity in Yu's definition, belong to the reduction of $\mu(L)$. Its size is bounded absolutely in degree at most four. The kernel of the norm of $\mathbb F_{q^2}^\times$ has order $q+1$. This proves (8), since Yu's cardinality equals $(q^f-1)/\delta(\mathfrak b)$. The rank-one version uses the ordinary residue order and has the same bound. At an odd $q$, (1.5) of Yu imposes no extra extension.

For completeness, the following estimates keep the number of generators in Yu's constants. For the minimum $\Omega$ in (1.20)–(1.21), extend the $k$ independent auxiliary bases to one full independent subset. Their $k$ factors then use ordinary heights, without a $q$-dependent floor. The at most three remaining factors include at most one of variable height, even when one of them is dependent. Since $n\ll\log q$, the definition of the height floor gives

$$
 \Omega\ll_{F,c}(C_F\log(2k))^k(1+H/N)(1+\log q)^3.                 \tag{9}

$$
Identity bases can simply be omitted, and any torsion factor in (4) may be retained in the dependent list. For a subset minimizing $\Omega$ we use (8), which was proved without choosing that subset. Equations (1.9), (1.22), (1.28), (1.30) give in the unramified case

$$
 C_1^*(n,d,\mathfrak q,\mathfrak b)
 \ll n^{O(1)}(C n)^n
       \max\{q/(\log q)^{n+1},(\mathrm e/n)^n\}.                     \tag{10}

$$
Indeed $n^n(n+1)^{n+1}/n!\ll n^{O(1)}(\mathrm e n)^n$; $d\le4$, the factor $a^{(1)}=7(q-1)/(q-2)$ is bounded, and the last maximum in (1.9) divided by $f\log q$ is bounded since $n\ll\log q$. These are bounds for the constants at the actual $n$, including any dependent bases.

Put $k=\lfloor\kappa_F\Phi(q)\rfloor$, taking $\kappa_F>0$ small enough. Then $C_F(2k)^C<q$ eventually. Upon multiplying (9) by (10), the first member of the maximum costs at most

$$
 (1+H/N)(\log q)^{O(1)}\,q
       \big\{C_F' k\log(2k)/\log q\big\}^{k}.

$$
The braces are at most $1/4$. The second costs at most
$(1+H/N)(\log q)^{O(1)}(C_F'\log(2k))^k
=(1+H/N)q^{o(1)}$. Polynomials in $\log q$ and the weight $\log q$ are absorbed by decreasing the exponential constant. From Yu (1.24) and (7) there exists $a>0$ with

$$
 v_q Z\log q\ll_{F,c}(1+H/N)\max\{\log(2N),\log q\}\,
              q\exp(-a\Phi(q)).                                      \tag{11}

$$
In particular (11) still holds when $q$ is a coefficient prime. Neither the exponent vector nor Yu's theorem requires $q\nmid N$.

For the finitely many excluded or small $q$, let $N_0$ exceed all their $q^2-1$. They do not divide $D$. Their contribution separately is $O_{F,c}((1+H/N)\log(2N))$. Here is the verification when a valuation can be large. If $q\mid s$, then $q\nmid rD$ and $q\nmid Z$. Otherwise $J$ and $c$ are $q$-integral, $v_qZ=v_q(J-c)$, and the valuations of both $u,\beta$ are bounded at this fixed prime by their fixed trace denominators. Formula (3) gives $v_qZ\le 2v_q(u/\beta-1)+O_{F,c,q}(1)$ for one root. Once the right-hand valuation is positive, $\Xi$ is a unit. As $g,\epsilon_0$ are units at nonpoles, the combined fixed factor $\alpha=z_0\beta^{-m_0}$ is then a unit too. Apply the fixed-number-of-factors estimate of Yu to these local units; alternatively use (1.24) without auxiliary factors, increasing the fixed field at 2 by $\zeta_3$ to meet (1.5). For a rank-zero list a nontrivial root of unity has bounded distance from one. This proves the asserted bound even when $z_0$ and $\beta^{-m_0}$ individually have nonzero valuations.

## Summing the valuations

Set $Y=\sqrt N\exp(b\Phi(N))$, $Y_1=N\exp(b\Phi(N))$, with $b>0$ to be chosen. In the part $q\le N^{1/4}$ of (11), omit the exponential saving and bound the sum of $q$ by $O(N^{1/2})$. For $N^{1/4}<q\le Y$ one has $\Phi(q)\ge\Phi(N)/5$ eventually. Hence by (6) the total mass at $q\le Y$, divided by $H$, is at most

$$
 O_{F,c}\left(\frac{\log(2N)}{\sqrt N}
        +\log(2N)\exp((2b-a/5)\Phi(N))\right).

$$
The finite exceptional primes also satisfy this estimate. Above $Y>\sqrt N$ at most one prime divisor of $N$ remains. It and the permitted $\mathcal E$ give at most $1+\exp(b\Phi(N))$ further terms, each with $q\le Y_1$, $\log q\ll\log N$ and $\Phi(q)\ge\Phi(N)/3$. Their normalized sum is $O_{F,c}(\log(2N)\exp((2b-a/3)\Phi(N)))$. Now choose $0<b<a/30$ and use the lower estimate (6) for $\log Z$. This proves (1). Distinct shifts can share a prime outside their denominators only if it divides the fixed cross determinant $s_1r_2-s_2r_1$, since $q\nmid D$. Replacing $Z$ by the reduced numerator of $J-c$ only affects primes dividing the fixed $s$ and the corresponding bounded cancellation.

The earlier [finite shift bound in a fixed two-division cubic](R2119-large-prime-divisors-of-the-original-shifted-numerators-and-two-division-parameters.md) controls a different field and a different window. The simultaneous pole ideal gives (2) before principalization and does not estimate the nonpole valuations in (1). The older signed-cube archimedean and pole budget uses global roots or a specified cube alignment and measures the denominator poles. The radical bounds of R2099 concern complete supports. Here the squareclass of $c_4$ is fixed, all rational shifts are allowed, and even the full contribution at all coefficient primes is discarded before measuring the remaining numerator. The new conclusion does not bound levels on inputs having sufficiently many or sufficiently large shift prime divisors.

Primary references: K. Yu, *p-adic logarithmic forms and a problem of Erdős*, Acta Math. **211** (2013), 315–382, §1, in particular (1.5), (1.6), (1.9), (1.20)–(1.24) and the case III constants (1.28), (1.30), [published text](https://doi.org/10.1007/s11511-013-0106-x). The many-factor construction is Stewart's, discussed by Yu on pp. 317–318. For the fixed-modulus supply see D. R. Heath-Brown, *Zero-free regions for Dirichlet L-functions, and the least prime in an arithmetic progression*, Proc. London Math. Soc. (3) **64** (1992), 265–338, Theorem 6, [primary paper](https://doi.org/10.1112/plms/s3-64.2.265). The complex logarithmic bound is A. Baker and G. Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. **442** (1993), 19–62.
