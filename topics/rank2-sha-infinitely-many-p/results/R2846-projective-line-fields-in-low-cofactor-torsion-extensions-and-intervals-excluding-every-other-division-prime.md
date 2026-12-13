# R2846 — Projective line fields in low-cofactor torsion extensions and intervals excluding every other division prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-projective-line-fields-in-low-cofactor-torsion-extensions-and-intervals-excluding-every-other-division-prime.md)。以下保留全部证明正文。

# Projective line fields in low-cofactor torsion extensions and intervals excluding every other division prime

Fix a non-CM elliptic curve $E/\mathbf Q$ and write $F=\mathbf Q(E_{\rm tors})$. If $L\subset F$ is a finite subfield, let $A(L)=L\cap\mathbf Q^{\rm ab,(p)}$, where the second field is the maximal abelian pro-$p$ extension of $\mathbf Q$. Set
$$
 C_p(L)=\ker\big(H^1(\mathbf Q,E)[p^\infty]\longrightarrow H^1(L,E)\big).
$$
For a line $V\subset E[\ell]$ its field $\mathbf Q(V)$ is the field of definition of the subgroup, equivalently of the point parametrizing the associated cyclic $\ell$-isogeny. All assertions about $p$ assume it is sufficiently large in terms of the fixed curve.

### The fields of small prime-to-$p$ degree

Suppose $[L:\mathbf Q]=p^a d$, $(d,p)=1$, $d<(p-1)/2$. There are distinct primes $\ell_i$ and lines $V_i\subset E[\ell_i]$ defined over $L$, such that
$$
 \ell_i+1=c_i p^{k_i},\qquad k_i>0,\quad 2\mid c_i,\quad
 \prod_i c_i\mid d,\qquad
 a=\log_p[A(L):\mathbf Q]+\sum_i k_i.                              \tag{1}
$$
The line fields have degrees $\ell_i+1$, are jointly linearly disjoint, and their compositum $D$ is linearly disjoint from $A(L)$. One has
$$
  [L:D A(L)]=d/\prod_i c_i,\qquad C_p(L)=C_p(D A(L)).              \tag{2}
$$
In particular for odd $d$ all $p$-primary capitulation already takes place in $A(L)$. If $d=2$ there can be at most one line field, necessarily at $\ell=2p^k-1$. When it occurs, $L=\mathbf Q(V)A(L)$ itself.

In the single tower $\mathbf Q(E[p^\infty])$ the conclusion is stronger. Every field of these degrees splits as a compositum of the degree-$p^a$ cyclotomic layer $Q_a(p)$ and an extension of degree $d$ prime to $p$. Its $p$-primary kernel is $C_p(Q_a(p))\subseteq C_p(Q_2(p))$, of exponent at most $p^2$. The same conclusion about the kernel holds for a subfield of this tower of arbitrary degree with solvable normal closure. For the full adelic torsion field and solvable normal closure one has $C_p(L)=C_p(A(L))$ without a bound on $d$.

### Horizontal consequences

1. For any fixed integers $a_0,d_0$ there is a natural-density-one set of study primes such that every $L\subset F$ with $a\le a_0,d\le d_0$ satisfies $C_p(L)=C_p(A(L))$ and $[A(L):\mathbf Q]=p^a$.
2. For any nonnegative function $u(p)=o(\log p)$, a density-one set of study primes has the following simultaneous property. Form the compositum $F_{\le pu(p)}$ of all $\mathbf Q(E[\ell^\infty])$ for rational primes $\ell\le pu(p)$, **adjoining the $p$-tower in any case**. Every finite subfield with either $d<(p-1)/2$ or solvable normal closure has
$$
                   C_p(L)=C_p(Q_a(p))\subseteq C_p(Q_2(p)).        \tag{3}
$$
All depths $a$ are allowed. Thus the kernel has exponent at most $p^2$ on this whole family. More quantitatively, for each $\eta>0$ a constant $c_\eta>0$ allows the interval $\ell\le c_\eta p\log p$ on a set of lower prime density at least $1-\eta$. In that set the compositum of all the indicated division towers other than $p$ is pro-prime-to-$p$.
3. On one infinite set of primes both kinds of control hold with growing parameters. For an absolute $c>0$, (1) has **no projective line factors anywhere in the full adelic field** whenever $a,d\le c(\log p)^{1/3}$. At the same primes (3) holds for $\ell\le cp\log p$, with no bound on $a$ in that assertion.

These conclusions apply to the complete usual Tate–Shafarevich group by intersection. In particular a class of order $p^m$, $m>2$, that capitulates in one of the fields in part 1 cannot be accounted for by wild cyclotomic ramification alone. Its actual abelian $p$-subfield must have total tame inertia exponents at least $m-2$ outside $p$, as in [R2838](../notes/2026-12-13-pure-prime-power-subfields-of-the-adelic-torsion-field-and-a-two-layer-bound-for-weil-chatelet-capitulation.md). Parts 1 and 2 can be imposed simultaneously. The admissible division fields in (3) then exclude such capitulation altogether.

## Subgroups of the adelic image

Choose a finite set $S$ so that the adelic image is a direct product $G_S\times\prod_{\ell\notin S}\mathrm{GL}_2(\mathbf Z_\ell)$, with all the small exceptional primes in $S$. This follows from the open image theorem as in R2838. For sufficiently large $p$ the group $G_S$ is pro-prime-to-$p$, since its finite quotients have prime divisors in one fixed finite set. Write $H$ for the open subgroup fixing $L$. For every normal factor $U$ its intersection with $H$ has index dividing $p^a d$ in $U$, since the index is $[UH:H]$.

First take $U=\mathrm{SL}_2(\mathbf Z_p)$. A proper subgroup of $\mathrm{PSL}_2(\mathbf F_p)$ has index whose prime-to-$p$ part is at least $(p-1)/2$, for $p>59$. If it contains a Sylow $p$ subgroup, either it fixes that subgroup's line and its index is divisible by $p+1$, or it contains two opposite root groups and equals the whole group. A subgroup of order prime to $p$ is cyclic, dihedral, or one of $A_4,S_4,A_5$ by the standard classification of finite tame subgroups of the projective linear group. A semisimple element in $\mathrm{PSL}_2(\mathbf F_p)$ has order at most $(p+1)/2$ by the two determinant-one tori modulo their common center of order two. Thus a cyclic or dihedral subgroup has order at most $p+1$, and the same bound holds for the three exceptional groups. The prime-to-$p$ part of $|\mathrm{PSL}_2(\mathbf F_p)|$ is $(p^2-1)/2$, proving the index bound. Therefore the intersection maps onto the full projective residual group. It maps onto $\mathrm{SL}_2(\mathbf F_p)$ as well, since a subgroup missing the center in this situation would have index two in a perfect group. The integral $\mathrm{SL}_2$ lifting lemma proved in R2838 gives $U\subset H$. The cofactor threshold is sharp for this subgroup conclusion: the inverse image in $\mathrm{GL}_2(\mathbf Z_p)$ of the normalizer of a nonsplit Cartan has index $p(p-1)/2$. This sharpness assertion is about fields, independent of any capitulation in that example.

For $\ell\notin S\cup\{p\}$ with $\ell>d$, the normal pro-$\ell$ residual kernel is contained in $H$. The image of $H\cap\mathrm{SL}_2(\mathbf Z_\ell)$ contains a full unipotent root group since its index is prime to $\ell$. If it does not equal $\mathrm{SL}_2(\mathbf F_\ell)$, it fixes the unique line of that root group, again because any two distinct root groups generate $\mathrm{SL}_2$. The intersection is normal in $H$, so all of $H$ preserves this unique line. This produces an actual line field in $L$ of degree $\ell+1$. As $\ell>d$, necessarily $p\mid\ell+1$, hence $\ell\equiv-1\bmod p$. Only finitely many such line fields can occur. Direct product independence outside $S$ gives their joint degree $\prod_i(\ell_i+1)$. This proves the asserted divisibility by $\prod c_i$ and shows that the number of line fields is at most $\lfloor\log_2d\rfloor$.

Consider the full subgroup $G_D$ fixing their compositum. At the study prime and at all other large nonmarked primes with $\ell>d$, divide out the full integral special linear factors contained in $H$. At each marked prime the inverse image of a Borel has order prime to $p$ in all finite quotients: it has a pro-$\ell$ kernel and residual order $\ell(\ell-1)^2$. At every $\ell\le d$ not in $S$ the whole local group is pro-prime-to-$p$, since $\ell+1<p$. The surviving additional exceptional factor $G_S$ is likewise pro-prime-to-$p$. All other surviving factors are determinants, which are cyclotomic. The resulting quotient of $G_D$ is therefore a direct product $C\times P$ where $C$ is pro-prime-to-$p$ and $P$ is abelian pro-$p$ and comes from determinants already defined on the whole adelic image. The $p$-parts of the determinant factors discarded at the marked and the small primes were trivial. For any open subgroup of $C\times P$ the two projections have no common nontrivial finite quotient, so it is their direct product by Goursat's lemma (or by taking appropriate powers in a finite quotient). Consequently the $p$-part in $L/D$ is a cyclotomic abelian $p$-extension descending to $\mathbf Q$. Its descended subfield is exactly $A(L)$, since the normal covers of the independent line fields have no abelian $p$-quotients. For the latter statement each large $\mathrm{GL}_2(\mathbf F_{\ell_i})$ has abelianization given by determinant, of order $\ell_i-1$. This proves the degree statements in (1)–(2). Restriction–corestriction proves (2) on Weil–Châtelet groups, since the remaining degree is prime to $p$.

In the single $p$-tower there are no marked primes and the determinant has only one pro-$p$ direction, giving the stated decomposition. For the solvable assertion replace $L$ by its normal cover when determining which special linear factors are absent. Every $\mathrm{SL}_2(\mathbf Z_\ell)$ at $\ell\ge5$ is perfect: elementary root matrices generate it and are commutators with a determinant-one diagonal matrix whose two eigenvalues are distinct modulo $\ell$. Its projection to a finite solvable group is therefore trivial. This puts the original field in the product of $G_S$-extensions and determinant extensions. The same direct product argument applies. The exponent conclusion uses the two-layer equality in R2838.

## Excluding the projective fields at fixed complexity

For fixed $d_0,a_0$, a marked field would require primality of $c p^k-1$ for some $2\le c\le d_0$ even and $1\le k\le a_0$. For each such pair, the study primes for which this is prime have density zero. Indeed, take auxiliary primes $r$ splitting completely in the splitting field of $cX^k-1$, omitting its finite bad set. There is at least one unit root modulo each $r$. Outside finitely many bounded $p$ the study primes yielding a prime value must avoid a unit class modulo each of any specified finite selection of these $r$. The prime number theorem in fixed arithmetic progressions bounds their upper density by $\prod_r(1-1/(r-1))$ for this selection. The reciprocal sum over the split primes diverges by Chebotarev and partial summation, hence the upper density is zero. A finite union proves part 1. This argument is independent of the curve.

## A simultaneous interval of pro-prime-to-$p$ local images

For $\ell\ne p$ the order of every finite quotient of $\mathrm{GL}_2(\mathbf Z_\ell)$ is prime to $p$ whenever $\ell\not\equiv\pm1\bmod p$, since $|\mathrm{GL}_2(\mathbf F_\ell)|=\ell(\ell-1)^2(\ell+1)$ and the residual kernel is pro-$\ell$. This holds for the entire local image of any elliptic curve as well. We show that a large interval can avoid both congruence classes simultaneously.

Uniformly for even $e\le\log X$, either sign satisfies
$$
 \#\{X<p\le2X:ep\pm1\text{ prime}\}
       \ll\frac{X}{(\log X)^2}
             \prod_{\substack{r\mid e\\r>2}}\frac{r-1}{r-2}.        \tag{4}
$$
Here is the upper-bound sieve detail. On the interval of integers $X<n\le2X$, the product $n(en\pm1)$ has $\nu(r)=2$ roots modulo $r$ except at $r\mid e$ where it has one. For $z=X^{1/20}$ the Selberg upper-bound sieve for these roots bounds the sifted count by $X/G(z)+O(z^6)$, with $G(z)=\sum_{m\le z}\mu(m)^2\prod_{r\mid m}\nu(r)/(r-\nu(r))$. For example, this is the Selberg quadratic-form bound obtained by expanding the square of the sieve weights; the counting remainder for a modulus $[d_1,d_2]$ is at most $\prod_{r\mid[d_1,d_2]}\nu(r)\le[d_1,d_2]$. The elementary bound $|\lambda_d|\le d$ for the usual optimal normalized weights already gives the displayed error on summing $d_1,d_2\le z$. To bound the main denominator below, take the full product over $r\le y=z^{1/8}$ with local weights $1+\nu(r)/(r-\nu(r))$. In the probability measure on its squarefree divisors weighted by the corresponding multiplicative factors, the expected $\log m$ is $\sum_{r\le y}\nu(r)\log r/r\le 2\log y+O(1)$. At least half of the mass has $m\le z$ by Markov's inequality, so $G(z)\gg\prod_{r\le y}(1-\nu(r)/r)^{-1}$. Mertens' product theorem gives (4). Both primes counted by (4) exceed $z$. All constants are absolute.

The factor in (4) has bounded average over $e\le H$. Expand $\prod_{r\mid e,r>2}(1+1/(r-2))$ over squarefree divisors and sum first over their multiples: the bounding Euler product is $\prod_{r>2}(1+1/(r(r-2)))<\infty$. If $\ell\le pu(p)$ and $\ell\equiv\pm1\bmod p$ is prime, then $\ell=ep\pm1$ for an even $e\ge2$ when $p$ is large. On a dyadic interval for $p$, summing (4) over $e\le o(\log X)$ gives $o(X/\log X)$ exceptional study primes. Summing dyadic intervals gives natural density zero. Replacing $o(\log X)$ by $c\log X$ gives upper relative density $O(c)$, which proves the quantitative assertion.

At every study prime surviving this sieve, the entire compositum of division towers away from $p$ within the interval is pro-prime-to-$p$. In the adelic product it is independent of the $p$-division factor for all sufficiently large $p$. In the product with that $p$-division factor the subgroup argument above again gives no special linear $p$-factor under either hypothesis on $L$. The remaining pro-$p$ factor is the one cyclotomic direction, proving (3).

## Simultaneously growing depth and cofactor

For each large integer $T$ form the odd modulus $M$ which is the least common multiple of all odd positive integers up to $2T^3+1$ and all $e2^k-1$ for $2\le e\le T$ even, $1\le k\le T$. Then $\log M\ll T^3$. For the first part this follows from the elementary Chebyshev bound for $\log\operatorname{lcm}(1,\dots,x)$; for the remaining part sum the logarithms, bounded by $O(T^3+T^2\log T)$. Choose a prime $p$ in the unit class modulo $2M$ specified by $p\equiv2\bmod M$ and $p\equiv1\bmod2$. The least such prime satisfies $\log p\ll\log(2M)\ll T^3$ by Linnik's theorem. It is at least $M+2$, so these primes are unbounded as $T$ grows. [T. Xylouris, *On the least prime in an arithmetic progression*](https://www.impan.pl/shop/publication/transaction/download/product/83078)

For $e\le T$ even and $k\le T$, the integer $ep^k-1$ has the fixed proper divisor $e2^k-1>1$. Thus all marked fields in (1) are excluded for $a,d\le T$. For $2\le e\le T^3$ even, both $ep-1$ and $ep+1$ are likewise composite by the proper divisors $2e-1$ and $2e+1$. This excludes all $\ell\equiv\pm1\bmod p$ up to (say) $pT^3/2$. Since $T\gg(\log p)^{1/3}$, decreasing a common absolute constant proves part 3.

The local solvability of a genus-one torsor does not prescribe that its point fields occur in the restricted division towers above. In particular the necessary conditions on their actual point fields leave open finiteness of the original usual primary groups over $\mathbf Q$.
