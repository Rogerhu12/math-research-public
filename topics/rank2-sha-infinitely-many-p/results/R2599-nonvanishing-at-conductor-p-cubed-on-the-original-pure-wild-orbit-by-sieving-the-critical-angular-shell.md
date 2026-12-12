# R2599 — Nonvanishing at conductor p cubed on the original pure wild orbit by sieving the critical angular shell

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md)。以下保留全部证明正文。

# Nonvanishing at conductor p cubed on the original pure wild orbit by sieving the critical angular shell

Let $K=\mathbf Q(\sqrt{-3})$ and fix a self-dual arithmetic Hecke character of type $(1,0)$ in the setting of the [squarefree angular inverse](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md). Its restriction on positive rational integers prime to the conductor is $m\chi_K(m)$. The old part belongs to a fixed finite list. At a large split prime $p$ take a fixed admissible tame part, possibly depending on $p$, and every primitive wild twist of order $p^2$. The local angular group is $(\mathcal O_K/p^3)^\times/(\mathbf Z/p^3)^\times$. For sign $+1$ the central Hecke value is nonzero for every sufficiently large $p$ and every such twist. The pure wild orbit already has kernel $p-1$ at conductor $P=p^3$, the endpoint excluded by the strict power saving in the previous theorem.

In particular the original coefficient-$225$ unary measure has nonzero evaluations at **every character of exact wild order $p^2$ on the trivial tame branch** for every sufficiently large ordinary $p$. The [global upper bound from multiplicative correlations](../notes/2026-12-12-multiplicative-correlations-on-the-original-ordinary-ray-and-a-global-upper-bound-for-its-trivial-tame-weierstrass-degree.md) now gives its genuine residual Weierstrass degree the unconditional bound
$$
                         \lambda_p\le (1/2+o(1))p(p-1).                \tag{1}
$$

## The exponent average and two cutoffs

We use the exact sign-plus central formula (7) of the squarefree angular inverse, with its angular directions indexed by signed powers of one oriented ideal over each eligible split prime $\ell$. A direction $u$ has primitive numerator $V\in\mathcal O_K$ up to units, $(V,\bar V)=1$, and height $H(u)=|V|$. Its coefficient $b(u)$ has absolute value $1/H(u)$. Positive integer radial factors have already been grouped into the function
$$
 S(t)=\sum_{(m,pf)=1}\chi_K(m)e^{-tm^2}/m,\qquad
 s_0=\sum_{(m,pf)=1}\chi_K(m)/m\gg_f1
$$
with $f$ fixed. The partial sums of the restricted character are uniformly bounded by inclusion-exclusion on the old factors and $p$. Hence $S(t)=s_0+O_f(\sqrt t)$ for $0<t\le1$, by partial summation, and $S(t)\ll_f e^{-t/2}$ for $t\ge1$.

Average over the primitive wild conjugates keeping the tame part fixed. The cyclotomic extensions for the wild and tame coefficients are disjoint over the fixed old coefficient field at all large $p$; in particular the full set of exponents prime to $p$ on $\mu_{p^2}$ is realized while fixing the tame and old data. This follows also from total ramification of the former and unramifiedness of the latter at $p$. Denote the resulting angular average by $A(u)$, allowing a harmless unit factor from the choice of a reference twist. The Ramanujan sum at $p^2$ has absolute value one when the angular residue of $u$ belongs to the tame subgroup modulo $p^3$, at most $1/(p-1)$ when it is tame only modulo $p^2$, and zero otherwise. Here the residue can be read as $\epsilon\bar V/V$ at one split ideal above $p$; changing inversion or a sixth root of unity preserves the criterion.

Fix $b=1/200$, $Q=p^{11/10}$, and set
$$
 y=p^\delta,\qquad \delta=\frac{\log\log\log p}{R\log\log p}
$$
for a sufficiently large fixed $R$. We will specify how large after only fixed inequalities. Divide the eligible split primes up to $p^b$ into the ranges $\ell\le y$ and $y<\ell\le p^b$. In each range use the angular polynomial
$$
 M_i=\sum_{\substack{d\le p^{2b}\ {\rm squarefree}\\
                         \ell\mid d\Rightarrow\ell\ {\rm in\ range}\ i}}
                      \prod_{\ell\mid d} U_\ell,\qquad
 U_\ell=\frac{2/\ell-\alpha_\ell x_\ell-\bar\alpha_\ell x_\ell^{-1}}{1-1/\ell}.
$$
Here the central local coefficient has $|\alpha_\ell|=\ell^{-1/2}$. Take $M=M_1M_2=\sum_v m(v)x^v$. Its support has $H(v)\le p^{2b}$ and $\sum|m(v)|\le p^{2b+o(1)}$. The local absolute coefficient comparison of (6) in the angular inverse gives
$$
           \sum_v|m(v)b(v^{-1}u)|\ll (\log p)^C C^{\omega(H(u)^2)}/H(u) .
                                                                    \tag{2}
$$
Indeed the two prime ranges are disjoint, and dropping both subset cutoffs after taking absolute values gives the same local majorants.

Write $a(u)b(u)=\sum_v m(v)b(v^{-1}u)$. At a prime outside the support of $u$ the relative coefficient of $U_\ell$ times the local Dirichlet series is zero. At a prime in the support it is $-1$, since multiplication there by $1+U_\ell$ leaves only the constant coefficient one. Consequently
$$
 a(u)=\prod_{i=1}^2
 \left(\sum_{\substack{d\mid \operatorname{rad}_i H(u)^2\\d\le p^{2b}}}\mu(d)\right),
                                                                    \tag{3}
$$
where $\operatorname{rad}_i$ is the squarefree product from that prime range. Thus $a(1)=1$, and $a(u)=0$ for $1<H(u)\le p^{b/2}$. For every nonzero residual term either $H(u)^2$ has no prime factor $\le y$, or its squarefree part from primes $\le y$ exceeds $p^{2b}$. Always $|a(u)|\le 2^{\omega(H(u)^2)}$. On the former, rough set this is $(\log p)^{o(1)}$ for $H(u)\le Q$, because $1/\delta=o(\log\log p)$.

## Taking the radial limit

For one specified angular residue at modulus $p^j$, primitive directions of height $\le T$ number $O(1+T^2/p^j)$. Indeed two different primitive slopes in a unit choice have purely imaginary determinant divisible at both conjugate ideals to exponent $j$. Their angular separation modulo sign is $\gg p^j/T^2$. The same bound holds for any translated class. For the entire tame subgroup there are at most $p-1$ classes. For $H\le Q$, the terms where the residue is tame at $p^2$ but not $p^3$ therefore contribute, with their Ramanujan factor, $o(1)$ even with the weights $C^{\omega(H^2)}(\log p)^C$. On each dyadic shell the bound before those $p^{o(1)}$ weights is
$$
 O\!\left(\frac{\min(H^2,p(1+H^2/p^2))}{pH}\right)
             \ll p^{-1/2}+Q/p^2 .
$$

For the tame-at-$p^3$ classes write $M_0(H)$ for the count before weighting. The signed product argument of the angular inverse gives, for any fixed positive $k$ and $H\le Q$,
$$
 M_0(H)\ll p^{o(1)}\left(p^{1/k}+H^2p^{-2/k}\right).               \tag{4}
$$
In fact orient the split prime pairs randomly, retaining each denominator with probability $2^{-\omega(H(u)^2)}$. In a common orientation $k$-fold products have no cancellation. Their multiplicities are $p^{o(1)}$ by the divisor bound. At height $H^k$ they occupy at most $p$ residue classes, giving $O(p(1+H^{2k}/p^3))$ distinct products. For $H=p^x$ with $b/2\le x\le 0.95$ one can choose a bounded integer $k$ with $1/x<k<2/x$. Compactness yields a uniform positive power saving for $M_0(H)/H$ on this range. For $p^{1.05}\le H\le Q$ use $M_0(H)\ll p(1+H^2/p^3)$. On the intervening range (4) with $k=2$ and the latter bound give $M_0(H)/H\le p^{o(1)}$.

The expansion used here is precisely the finite character average of $M$ times the central value divided by two. Its $u,v$ radial weight is $S(cH(v^{-1}u)^2/p^3)$ with a fixed $c>0$. The tail $H(u)>Q$ is $o(1)$. For fixed $v$, count the possible $v^{-1}u$ of height $T\gg Q/p^{2b}$ on the translated tame classes. After applying the Ramanujan weights their number is $O(p(1+T^2/p^3))$ for $p^3$ and $O(1+T^2/p^2)$ for $p^2$. Summing with weight $T^{-1}\exp(-cT^2/(2p^3))$ and then the coefficient absolute sum gives $O(p^{4b-1/10+o(1)}+p^{-1/2+2b+o(1)})$. For $H(u)\le Q$ we have $H(v^{-1}u)\le Qp^{2b}$, so $S$ can be replaced by $s_0$ with error $O(p^{-3/2}Qp^{2b})$ in each radial factor. Bounds (2), (4) and the trivial count for $H\le p^{b/2}$ show that the sum of the absolute remaining factors is at most $p^{b/2+o(1)}$. Thus this replacement costs $o(1)$. It remains to control
$$
 \sum_{\substack{p^{0.95}/2\le H(u)\le 2p^{1.05}\\
          \text{tame modulo }p^3}}\frac{|a(u)|}{H(u)} .              \tag{5}
$$
All constants in these ranges tolerate dyadic endpoints.

## A uniform upper sieve on a primitive angular lattice

Work in one dyadic shell $(H/2,H]$ from (5), put $X=H^2$ and $P=p^3$. The product of two primitive directions in a common prime orientation is still primitive and has a numerator of absolute value at most $X$. For a fixed residue and unit its numerators lie in a rank-two integer lattice of determinant $P$ in the usual Eisenstein integral basis:
$$
                \epsilon\bar Z=tZ\bmod\rho,\qquad N\rho=P .
$$
This is one primitive linear congruence modulo $P$. At least one of its two coefficients is a $p$-unit because the two embeddings of $\omega$ modulo $p$ are different. Primitivity of a numerator below means $(Z,\bar Z)=1$ and, in particular, primitive integral coordinates.

Uniformly in the class, the number of primitive $Z$ of size $\le X$ with $NZ$ free of rational prime factors $\le y$ is
$$
                   O\left(1+\frac{X^2}{P}(\log p)^{-1/4}\right).    \tag{6}
$$
Choose a shortest lattice vector $v$ of length $L\ll\sqrt P$ and complete it to a lattice basis $v,w$. The line through zero contributes at most two primitive points. The other lines $mv+nw$ meeting the disk number $O(XL/P)$, since their perpendicular spacing is comparable to $P/L$. On each line the interval in $m$ has length $O(X/L)$. For each split rational prime $\ell\le z=\exp(\sqrt{\log p})<y$, at least one residue class of $m\bmod\ell$ must be excluded. The vector $v$ is nonzero modulo $\ell$ since division by $\ell$ preserves this $p$-power-index lattice whenever its coordinates are divisible by $\ell$. In at least one of the two split components it is a unit, so the corresponding component of $mv+nw$ vanishes for one residue.

Here a simple upper sieve suffices. Use one prohibited residue for each such prime and truncate inclusion-exclusion at an even integer $J$ of order $C\log\log p$. The error from counting each allowed congruence in the interval instead of its expected length is at most $O((1+z)^{J+1})=p^{o(1)}$. The difference between the resulting truncated density and the full Euler product is at most $\sum_{j>J}(\sum_{\ell\le z}1/\ell)^j/j!$, less than $(\log p)^{-2}$ for a sufficiently large fixed $C$. Mertens' estimate on the split primes gives full density $O((\log z)^{-1/2})=O((\log p)^{-1/4})$. Multiplying by the number of noncentral lines gives the main term in (6) and an error $O(p^{o(1)}X/\sqrt P)$, absorbed since $X/\sqrt P\ge p^{0.39}$ for large $p$.

For the rough input subset choose a common orientation retaining a fraction at least $(\log p)^{-o(1)}$, since every input has $O(1/\delta)=o(\log\log p)$ prime factors counted with multiplicity. Its pair products have multiplicities at most $(\log p)^{o(1)}$ by the same bound, and their numerators are rough. Counting them by (6) in at most $p$ classes gives the rough weighted input sum on this shell at most
$$
 (\log p)^{o(1)}
             \left(\sqrt p+\frac{H^2}{p}(\log p)^{-1/8}\right).
$$
The weights in (3) are also $(\log p)^{o(1)}$ on these inputs. Alternatively the weighted count is at most $p(\log p)^{o(1)}$, as $H^2\ll p^{2.11}<P$ and there are $O(1)$ primitive lifts per class. Divide by $H$ and sum dyadically. The $\sqrt p/H$ term is negligible. For the other terms use the minimum of $p/H$ and $(H/p)(\log p)^{-1/8}$, whose dyadic sum is $O((\log p)^{-1/16})$. The rough part of (5) tends to zero.

## Large squarefree smooth parts, with all multiplicity weights

For fixed $B,A>0$ take $R$ sufficiently large in the definition of $y$. In each of the same primitive lattice classes one has
$$
 \sum_{\substack{|Z|\le X,\ (Z,\bar Z)=1\\
             \operatorname{rad}_{\ell\le y}(NZ)>p^{2b}}}
           \tau(NZ)^B
       \ll_{A,B,b} \frac{X^2}{P}(\log p)^{-A}.                       \tag{7}
$$
Here $\tau$ is the ordinary rational divisor function. We detail the uniform estimates. If $n=NZ\ll p^5$ meets the smooth condition, it has a squarefree divisor $s$ supported on primes $\le y$ with $p^b<s\le p^b y$, by stopping a product of these primes as soon as it exceeds $p^b$. Also, for some fixed $C=C(B,b)$,
$$
               \tau(n)^B\ll_{B,b}\sum_{d\mid n,\ d\le p^b}\tau(d)^C .
$$
Indeed remove the bounded number of prime factors $>p^{b/2}$ counted with multiplicity. Group the remaining occurrences greedily into blocks with products in $(p^{b/2},p^b]$, leaving at most one smaller block. The number of blocks is bounded in terms of $b$, and the divisor count is at most the product of the divisor counts of the blocks times a bounded factor. Take the block with largest divisor count.

For $m=[d,s]\le p^{2b}y$ the divisibility $m\mid NZ$ of a primitive point chooses at most $2^{\omega(m)}$ ideal divisors of norm $m$ (ramified and inert primes cannot divide such a primitive norm). Divide out one chosen generator. The quotient remains primitive, now in one fixed translated angular class modulo $\rho$ and of height at most $X/\sqrt m$. The angular spacing bound gives
$$
       O\!\left(2^{\omega(m)}
                  \left(1+\frac{X^2}{Pm}\right)\right)
                 \ll 2^{\omega(m)}\frac{X^2}{Pm}.
$$
The last inequality is uniform on (5) since $X^2/P\gg p^{0.79}$. All translations here are by $p$-units. With $s$ squarefree, expansion of an Euler product gives
$$
 \sum_{d\le p^b}\frac{\tau(d)^C 2^{\omega(d)}(d,s)}{d}
                   \ll (\log p)^{C_1} K^{\omega(s)}
$$
for fixed $C_1,K$. Away from $\ell\mid s$ the local factor is $1+O_C(1/\ell)$, and at each $\ell\mid s$ it is $O_C(1)$. Enlarge $K$ to absorb $2^{\omega(s)}$ from the ideal choices. It remains to bound $\sum_{s>p^b,\ P^+(s)\le y}\mu(s)^2 K^{\omega(s)}/s$.

Put $u=b/\delta$, $\beta=(\log u)/(2\log y)$. Rankin's trick gives an upper bound
$$
        \exp\big(-\tfrac12 u\log u\big)
                  \prod_{\ell\le y}(1+K\ell^{-1+\beta}).
$$
The logarithm of the product is at most $K\log\log y+O_K(1+\sqrt u\log u)$, since $\sum_{\ell\le y}(\log\ell)/\ell=O(\log y)$ and $\ell^\beta-1\le \beta(\log\ell)y^\beta$. Now $u\log u\sim bR\log\log p$, whereas $\sqrt u\log u=o(\log\log p)$. Choosing $R$ after $A,B,C_1,K$ proves (7).

To apply (7), let $S_j(H)$ be the sum of $|a(u)|^j$ on the inputs in the shell having the large smooth radical, for $j=1,4$. Random orientation can be used without any unbounded loss outside the arithmetic weight: select inputs in the chosen orientation with weight $2^{\omega(H(u)^2)} |a(u)|^j$. Its expectation is precisely $S_j(H)$. In an orientation achieving at least the expectation, a pair product stays primitive, and its numerator retains every small prime in the two inputs. For a fixed product numerator $Z$, its total factorization multiplicity and the two factors' weights together are bounded by a fixed multiple of $\tau(NZ)^B$ for an absolute $B$ large enough for both $j$. Indeed per prime the powers can be assigned to the two oriented inputs in at most $v_\ell(NZ)+1$ ways; all factors from (3) and the orientation correction are bounded by fixed powers of these divisor counts. Unit choices have bounded multiplicity. Thus (7), summed over at most $p$ classes and a bounded number of units, gives, for any prescribed fixed $A_1$ after increasing $R$,
$$
                        S_j(H)\ll \frac{H^2}{p}(\log p)^{-A_1}.
$$
For $H\le p$ divide the $j=1$ bound by $H$ and sum the geometric progression over dyadic shells. For $H>p$ use the unweighted count $O(p)$ and Hölder with $j=4$ to obtain
$$
       \frac{S_1(H)}H\ll (p/H)^{1/2}(\log p)^{-A_1/4}.
$$
These bounds finish (5), including both sides of the critical height $p$.

The averaged mollified central reading is consequently $s_0+o(1)$. One primitive member of the fixed-tame orbit has nonzero central value, and the usual algebraicity and Galois-equivariance statement for critical Hecke values transfers this to every member while fixing that tame part. For the original $E_{225}$ the pure wild angular character has sign $+1$, and the [ordinary convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) with the nonzero primitive ramified interpolation factor transfers the conclusion to the actual unary measure. This proves (1). The first wild layer of conductor $p^2$ and the infinitude of ordinary primes with nonzero original first derivative are still open.
