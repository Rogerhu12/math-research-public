# R1582 — The second wild layer of the fixed curves by a paired projective lattice sieve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-second-wild-layer-by-sieving-pairs-on-the-critical-projective-lattices.md)。以下保留全部证明正文。

# The second wild layer by sieving pairs on the critical projective lattices

**Theorem (proved).** Use the primitive CM character $\psi$ of $E_{225}$ or of $E_{5625}$ over $K=\mathbf Q(\sqrt{-3})$. For every sufficiently large good $p$, every tame ring class character $\theta$ at $p$, and every principal anticyclotomic character $\xi$ of order $p^2$,
$$
       W(\psi\theta\xi)=+1\quad\Longrightarrow\quad
                       L(1,\psi\theta\xi)\ne0.                      \tag{1}
$$
The bound is independent of the tame character. Thus together with [the higher-layer proof](../notes/2026-12-10-the-third-wild-layer-and-all-deeper-positive-layers-uniformly-in-the-tame-character.md) this holds for every wild order at least $p^2$. For the original split trivial-tame branch the first active depth is at most **two**. The inert trivial-tame branch has negative sign at this second layer; its previously proved bound of three is not changed by (1).

Write $P=\log p$, $H=\log P$, $J=\log H$. The conductor parameter in the folded sum is $Q=p^3$. The difficulty relative to $Q\ge p^4$ is at primitive norm $T=p^2$. Counting the primitive ideals directly there costs $p$; counting pairs costs $p^2$ before taking the square root. Neither gives a saving against the weight. We will use two Möbius cutoffs independently, and count the surviving pairs by a sieve on the actual $\asymp p$ modular lines. Only a logarithmic saving is needed, but the loss from ordered factorizations and the discarded smooth part must both be included.

## Folded sum and the scalar variable

Set
$$
 a=1/16,\quad X=p^a,\quad K_0=p^{a/4},\qquad
 y=P^{1000},\qquad z=\exp(P\sqrt J/H).
$$
In particular $y<z$ for sufficiently large $p$. Use all prime ideals outside the fixed old support and $p$, in two disjoint ranges $N\mathfrak l\le y$ and $y<N\mathfrak l\le z$. In range $j=0,1$ use the sum over squarefree divisors $\mathfrak d_j$ of the product of those primes with $N\mathfrak d_j\le X$. Multiply the two mollifiers, with coefficient at $\mathfrak d=\mathfrak d_0\mathfrak d_1$ given by $\mu_K(\mathfrak d)\psi\theta\xi(\mathfrak d)/N\mathfrak d$.

Use (2) of the higher-layer proof, now at $n=2$ with these divisors. Its proof by the positive-sign Fricke equation, followed by averaging the full Galois orbit over $K$ and the tame values, uses no $n\ge3$ condition. The average is
$$
 2\left(\frac p{p-1}T(H_2)-\frac1{p-1}T(H_1)\right),\qquad
 T(A)=\sum_{\mathfrak b\in A}
 \frac{\psi(\mathfrak b)\theta(\mathfrak b)}{N\mathfrak b}
 \sum_{\mathfrak d\mid\mathfrak b}^{*}
 \mu_K(\mathfrak d)\exp\left(-\frac{c_\psi N\mathfrak b}{Q N\mathfrak d}\right).
                                                                  \tag{2}
$$
Here $H_j$ is the kernel of the principal direction at level $p^j$, star retains the two cutoffs, and the full $Q$ stays in both weights. Truncate at $M=QX^2P^2$ at superpolynomially small error by the exponential before convolution. Write $\mathfrak b=(k)\alpha$ with $\alpha$ primitive, $k\ge1$. Factors at all excluded primes are omitted. The scalar coefficient is $\chi_K(k)/k$. The number of primitive ideals of norm $\le T$ in any translate of $H_j$ is
$$
                    \ll\min(T,p(1+T/p^{j+1})),                      \tag{3}
$$
by separation of real directions by their nonzero determinant on each modular line. Write $\tau$ for the ideal divisor function. At fixed $\alpha$, summation on any interval of $k$ costs at most
$$
           \frac{P^{C}\tau(\alpha)}{\sqrt{N\alpha}}.                \tag{4}
$$
On $k>K_0$ this has an additional factor $K_0^{-1/\log z}$; if only the first mollifier is present use $H^C$ and $K_0^{-1/\log y}$ instead. Indeed for fixed $\mathfrak d$ the primes not dividing $\alpha$ impose divisibility by the product $k_1$ of their distinct rational primes. The scalar tail by Abel summation is $O(\min(1/K_0,1/k_1))$, using bounded interval sums of the old quadratic character with $p$ removed. There are at most $3^{\omega(k_1)}$ choices once the part dividing $\alpha$ has been specified. Interpolating the two bounds with exponent $1/\log z$ and using the elementary Mertens bound proves (4) and its variants. In particular
$$
 K_0^{-1/\log z}=P^{-a/(4\sqrt J)}
$$
alone is insufficient for a fixed inverse power of $P$. We use a stronger interpolation below.

Take $u=J/(2\log z)$. For any fixed $C_1$ the Euler sums
$$
 \prod_{N\mathfrak l\le z}\left(1+\sum_{j\ge1}
       (j+1)^{C_1}(N\mathfrak l)^{-j(1-u)}\right)\le P^{O_{C_1}(1)}
                                                                  \tag{5}
$$
hold also with rational primes in place of prime ideals. In fact the higher powers in the logarithm cost $O_{C_1}(1)$, and by the prime upper bound and partial summation
$\sum_{\ell\le z}\ell^{-1+u}\ll\log\log z+e^{u\log z}\ll H$.
For example subtract the ordinary reciprocal sum and bound the integral of $(e^v-1)/v$ up to $u\log z$ by $O(e^{u\log z})$. Thus (4) on $k>K_0$ costs $P^C K_0^{-u}\tau(\alpha)/\sqrt{N\alpha}$, where $K_0^{-u}=\exp(-aH\sqrt J/8)$ saves every fixed power of $P$.

The entire shallow term with its $1/(p-1)$ is $O(p^{-c})$ for some $c>0$. Indeed (3) with $j=1$ and (4) give $p^{o(1)}(p^{-1/2}+\sqrt M/p^2)$ by splitting at $p$ and summing the two geometric bounds. The same calculation with $j=2$ and no $1/(p-1)$ handles primitive norms from $p^{21/10}$ to $M$, at cost $p^{o(1)}(p^{-1/20}+\sqrt M/p^2)$.

## Small primitive norms

For $w=y$ or $w=bP^2$ with $b>0$ fixed small, the following bound is uniform on a translate of $H_2$:
$$
 \sum_{\substack{1<N\beta\le K_0,\ \beta\text{ primitive}\\
          \beta\text{ in the translate},\ \beta\ w\text{-rough}}}
       \frac{\tau(\beta)}{\sqrt{N\beta}}
           \ll \exp(D_w)-1,\qquad
             D_w=C\frac P{\log w}w^{-1/10}.                         \tag{6}
$$
Indeed in the bins $[w^{i/8},w^{(i+1)/8})$, $i\ge8$, put $j=\lfloor i/8\rfloor$, $V=(i+1)\log w/8$, $l=\lfloor3P/V\rfloor$. As in (4) of the higher-layer proof, there are at most $j$ prime factors. Choosing one side of each split pair retains at least $2^{-j}$ of the ideals, and the $l$-fold products are primitive, of norm at most $p^3$ and in one coset. By (3) there are $O(p)$ products with at most $l^{lj}$ ordered factorizations each. Now $P/l\le V/(3-V/P)\le(2/5)(i/8)\log w$ since $V/P\le a/4+o(1)$. Multiplying $(2l)^j(O(p))^{1/l}$ by $2^j w^{-i/16}$ gives at most $(D_w/j)^j$ after changing the constant. Summation proves (6).

In the full $H_2$ term with $N\alpha\le K_0$ first discard $k>p^{1/3}$. Here the weaker exponent $1/\log y$ in (4) suffices even with the second mollifier: the part of the required scalar divisor $k_1$ coming from primes assigned to $\mathfrak d_1$ is at most $X$. When interpolating, this costs at most $X^{1/\log y}$ times the unshifted Euler sum on those primes. If the two prime-ideal ranges share an underlying rational prime the larger power need only be assigned once. Thus the saving including this cost is $\exp(-(1/3-a)P/\log y)$ up to powers of $P$. The unrestricted sum of $\tau(\alpha)/\sqrt{N\alpha}$ in this low range is at most
$$
 \exp\left(O(\sqrt b\,P/\log P)+O_b(P^{4/5}/\log P)\right):
$$
split off the $bP^2$-smooth part and use its divisor-weighted Euler bound by the prime upper bound, then (6) in each translated coset. Choose $b$ sufficiently small for this cost to be absorbed also by $\exp(-aP/(4\log y))$.

In the remaining low terms replace the exponential by one. The error is $O(p^{-c})$, since $N\mathfrak b\le K_0p^{2/3}$ and the full lattice sum costs at most $(K_0p^{2/3})^{3/2+o(1)}/Q$. Write $k_s$ for the part of $k$ supported on rational primes $\le y$. Discard $k_s>K_0$ absolutely. Indeed the sum of $\tau((k))/k$ on this exceptional set costs at most $P^C K_0^{-1/\log y}$ by Rankin on $k_s$ and the elementary divisor Euler sum up to $p^{1/3}$ on the rest. This absorbs the preceding unrestricted low bound. Now all eligible first divisors have norm at most $N\alpha\, k_s^2\le K_0^3<X$. Their full Möbius sum kills every non-$y$-rough $\alpha$.

For the nonidentity primitive terms now apply (6) at $w=y$. The scalar absolute divisor sum is $O(P^3)$ since $\tau((k))\le\tau_{\mathbf Z}(k)^2$; hence these terms are $O(P^{-90})$. The identity term can restore the discarded scalar subrange at negligible cost. Its value with weight one through $p^{1/3}$ is
$$
 C_{z,p}=L(1,\chi_K)\!\!\!\prod_{\ell\ \mathrm{old}\ \mathrm{or}\ \ell=p\ \mathrm{or}\ 
             \ell\ \mathrm{under\ a\ sieve\ prime}}\!\!\!
             (1-\chi_K(\ell)/\ell)
                                                                  \tag{7}
$$
up to $O_A(P^{-A})$ for any fixed $A$. Indeed the part above $K_0$ is negligible by (5) and the strengthened scalar tail. Up to $K_0$ both cutoffs are complete; the remaining scalar series prime to the excluded rational set extends to infinity by inclusion-exclusion and the same interpolation with exponent $u$ for the tail. In (7) use the union of the three indicated sets. Here $C_{z,p}\gg1$: all split primes through $z$ and inert primes through $\sqrt z$ are removed, except for primes already excluded separately. The product through $\sqrt z$ is bounded above and below by positive constants by the prime number theorem in the fixed progression modulo three with its classical error, and the extra split interval has bounded sum of prime reciprocals.

For the middle shells $K_0\le T\le p^{19/10}$ use $t=\log T/P$ and $l=\lceil 2.05/t\rceil$. Thus $2.05\le lt\le3.95$, with $l$ bounded. The oriented-product proof of (5) in the higher-layer calculation gives for $B$ primitive representatives $B^l\le p^{1+\max(0,lt-3)+o(1)}$ by (3). Since $lt/2-1-\max(0,lt-3)\ge0.025$, (4) gives a power saving throughout. As usual half-open shells may be cut at the indicated endpoints.

## Weighted pair bounds in the critical interval

Let $p^{19/10}\le T\le p^{21/10}$ and $R=T/p^2$. All sums over $\alpha$ below are on a primitive shell $[T,2T)$ of $H_2$. Write $\alpha_z$ for the full part supported on prime ideals of norm $\le z$. For each fixed $D\ge0$ we have
$$
 \sum_\alpha \tau(\alpha)^D\ll P^{C_D}T/p,\qquad
 \sum_{N\alpha_z>K_0}\tau(\alpha)^D\ll_{A,D}P^{-A}T/p               \tag{8}
$$
for any $A$. To prove this, choose one side at each split pair independently and retain only ideals on the chosen sides. Weight each retained ideal additionally by $2^{\omega(\alpha)}$, where $\omega$ counts distinct prime ideals. The expected sum is the original sum. For one choice attaining at least this expectation, square the weighted sum. The products $\beta$ are primitive of norm $\le4T^2$ in $H_2$, and the total weight per product including the number of factorizations is $\le\tau(\beta)^{2D+3}$. For the second sum the product has $N\beta_z>K_0$.

For a divisor $\mathfrak h$ with $N\mathfrak h\le p^{1/3}$, the number of such products divisible by $\mathfrak h$ is
$$
                         \ll \frac{T^2}{p^2 N\mathfrak h}.           \tag{9}
$$
Indeed the quotient is primitive in a translate, so (3) applies, and $T^2/(p^3N\mathfrak h)\ge p^{7/15}$. For the divisor weight use
$$
 \tau(\beta)^{2D+3}\ll_D
       \sum_{\mathfrak d\mid\beta,\ N\mathfrak d\le p^{1/8}}
                       \tau(\mathfrak d)^{C'_D}.
$$
Split the prime factors with multiplicity into those above $p^{1/16}$ in norm (bounded in number), and a bounded number of groups of product norm at most $p^{1/8}$, greedily closing a group when its norm first exceeds $p^{1/16}$. Submultiplicativity and the largest divisor weight of these groups prove the inequality. Summing (9) proves the first bound by the divisor Euler product.

In the exceptional sum there is also a $z$-smooth divisor $\mathfrak e$ of norm in $(K_0,K_0z]$, by multiplying prime ideals until crossing $K_0$. Apply (9) to $\mathfrak h=\mathrm{lcm}(\mathfrak d,\mathfrak e)$, still within its range. The number of representing pairs is at most $\tau(\mathfrak h)^2$ and $N\mathfrak h_z>K_0$. The sum of $\tau(\mathfrak h)^{C'_D+2}/N\mathfrak h$ here is $\ll P^{O_D(1)}K_0^{-u}$ by inserting $(N\mathfrak h_z/K_0)^u$ and using (5) on the smooth part and the ordinary divisor Euler bound elsewhere. Taking square roots proves (8).

Also $\#\{\alpha\}\ll p$ in this interval by (3). Using (8) with $D=1,2$ and Cauchy–Schwarz gives
$$
 \sum_\alpha\frac{\tau(\alpha)}{\sqrt{N\alpha}}\ll
                   P^C\min(\sqrt R,1).
$$
The exceptional sum has this same bound with any power $P^{-A}$ in place of $P^C$. In particular the scalar tail above $K_0$ and the exceptional $\alpha$ cost less than any fixed inverse power of $P$, after summing $O(P)$ shells, by (4)–(5). On the remaining terms the replacement of the exponential by one costs $O(p^{-c})$, since $2T K_0^2/Q\ll p^{-c'}$ and the absolute divisor sum over $k\le K_0$ costs a fixed power of $P$ times the displayed bound. Now **all** eligible divisors have norm at most $K_0^3<X$. The Möbius sum retains precisely the $z$-rough ideals. Their scalar harmonic sum costs at most $O(P/\log z)=P^{o(1)}$, by the Euler bound excluding all rational primes through $\sqrt z$.

## Sieving actual products

For a primitive $z$-rough $\alpha$ in this interval both the loss in selecting sides and the number of factorizations of any product are $P^{o(1)}$, since $P/\log z=H/\sqrt J=o(H)$. We claim that the number of primitive $z$-rough products of norm at most $4T^2$ on the union of the prescribed lines modulo $p^3$ is
$$
                          \ll P^{-1+o(1)} T^2/p^2 .                 \tag{10}
$$

Fix a line and take its inverse-image lattice in $\mathcal O_K$, of covolume $\asymp p^3$ in the complex metric. Take a shortest nonzero vector $v$ of length $\lambda\ll p^{3/2}$ and extend it to a lattice basis $v,w$; it is primitive in this lattice. Count in the disk of radius $2T$. The row $\mathbf Zv$ contains at most two primitive vectors. The other rows $jw+\mathbf Zv$ intersecting the disk number $O(T\lambda/p^3)$, by the perpendicular spacing. On each the parameter along $v$ ranges over an interval of length $O(T/\lambda)$, with $T/\lambda\gg p^{2/5}$.

Use split rational primes $\ell\le Z=\exp(P/H^2)$ not dividing $p\,N(v)$. Require nondivisibility by both primes over $\ell$: this excludes exactly two parameter residues for $\ell\nmid j$, since the determinant of the basis in the original integral lattice is $\pm p^3$, and the two residues are the two zero projections modulo $\ell$. If $\ell\mid j$ discard that prime from the sieve. For nonzero rows $|j|N(v)\ll p^{C}$, so the sum of reciprocal primes discarded is $O(\log\log P)$, by splitting at $P^2$ and the elementary Mertens bound. For the remaining primes the sum of $2/\ell$ is $\log\log Z+O(\log H)=H+O(\log H)$ by the prime number theorem in the fixed split progression. Also $Z<z$.

For clarity apply upper Bonferroni through an even integer $l=20H+O(1)$. The density is bounded by the product $\prod(1-2/\ell)$ plus the exponential-series tail $\sum_{i>l}(H+O(\log H))^i/i!$, hence by $P^{-1+o(1)}$. The total interval error by CRT is at most $(1+2Z)^{l+1}=p^{o(1)}$ per row, negligible compared to $(T/\lambda)P^{-1+o(1)}$. Thus every nonzero row contributes at most this latter order. Multiplying by the row count and the $O(p)$ lines proves (10), including the central rows since $T^2/p^3\ge p^{4/5}$.

Taking square roots with the preceding factorization bound, and also using (3) directly, shows that the surviving primitive sum on the shell costs
$$
             P^{o(1)}\min(R^{-1/2},P^{-1/2}\sqrt R).
$$
Summing dyadically on the two sides of $R=P^{1/2}$ costs $P^{-1/4+o(1)}$ including the scalar factor. This proves that (2) is $2C_{z,p}+o(1)$. Since $C_{z,p}\gg1$, Galois transitivity at fixed tame character proves (1). At split primes the trivial-tame branch is positive. The original ordinary interpolation and subgrid comparison of the higher-layer proof now give $h(p)\le2$, hence a full-size upper coefficient $p(1+v_p L)+1$ by the simultaneous-parent estimate. This controls noncentral values, not the order at the central point.
