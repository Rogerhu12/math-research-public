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


## 补证：The negative tame elliptic unit line and exclusion in every original Hankel size

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md)。以下保留全部证明正文。

# A nonzero rank-one tame specialization of the original inert Hermite ratio

Put $K=\mathbf Q(\sqrt{-3})$, and write $C=E_{225}$ and $R=E_{5625}$. Use the actual positive scalar-five sections $U,V$, in the common degree-$360$ chart, including the common dilation by two. Write $\psi_C,\psi_R$ for the corresponding type-one algebraic CM characters. Let $q$ be a sufficiently large good inert prime and $r=q+1$. Use the local norm-one torus $\mu_r\times\Gamma$, with $\gamma$ a generator of the pro-$q$ factor and $Y=\gamma-1$. A character $\eta$ of this torus gives the ring class character $\widetilde\eta$ by Hilbert 90, $x\mapsto\eta(x/\bar x)$. In a Hecke $L$-function below the tilde is understood. In the convention with inverse Artin all the characters in a formula are inverted together.

For $0<i<r$, $6\mid i$, let $\theta=\theta_i$ have tame exponent $i$ and trivial wild part. In the common frame let $D_{i,U}$ and $D_{i,V}$ be the integral Iwasawa coordinates of the two tame projections, and put $F_i=D_{i,U}/D_{i,V}$. Write $c_0=90\cdot89^{t_0}$ for the fixed positive-weight witness and $90\mid L$ for the actual Hankel stride. Assume $(c_0L,r)\mid i$. Then
$$
 \operatorname{ord}_{s=1} L(\psi_C\theta,s)=1
 \quad\Longrightarrow\quad
 \operatorname{ord}_{Y=0}F_i\le0,\qquad
 v_{\mathfrak q}J_m(L)=0\quad\hbox{for every }m\ge1.                 \tag{1}
$$
The same statement holds with the conjugate conventions, using the corresponding character in the hypothesis. Here $J_m(L)$ is the common numerator ideal of the nonzero tail minors of the original matrix $R_{L(x+y)}/(x+y)^2$ with $R_j=h_j(U)/h_j(V)$, $x+y\ge2m$. The analytic rank in (1) concerns a primitive weight-two form of conductor divisible by $q^2$. No assumption about the central derivative of the reference is required. If the reference twist also has analytic rank one, the first order in (1) is exactly zero. These conclusions concern orders of germs over the characteristic-zero coefficient field. No unit normalization for the central value of the meromorphic ratio is required.

## The Selmer line for a ramified tame twist

Use the two full CM ray elliptic unit classes for each curve with their natural $q$-adic Tate twist. We recall the specialization argument because changing the tame character of the curve introduces ramification at the study prime itself. Write $\mathbb V$ for the one-dimensional, over its coefficient field, CM representation $V(\psi)(1)$ with the finite character used in Kato's reciprocity formula. With the character-sum convention $\sum_\sigma\chi(\sigma)\sigma$ this is the specialization dual to the Hecke value $L(\bar\psi\chi,1)$, and conjugation of ideals identifies this value with $L(\psi\chi^{-1},1)$. Thus one uses $\chi=\theta^{-1}$ here when the physical character in (1) is $\theta$. Equivalently the induced representation is the Tate representation in the Hecke eigenspace of the weight-two newform of $\psi\theta$. Conjugation by the nontrivial element of $\operatorname{Gal}(K/\mathbf Q)$ exchanges the two descriptions. These identifications in characteristic zero follow by induction on the two CM lines and comparison of Frobenius, as in [Burungale–Kobayashi–Ota, (3.1)–(3.7)](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/7330258/7330258.pdf#page=17).

The simple modular quotient $A_f/\mathbf Q$ of this newform has trivial nebentypus, since the ring class character is trivial on rational ideles and the restriction of the weight-one unitary CM character is the quadratic character of $K$. The rank-one theorem of Gross–Zagier and Kolyvagin gives rank one over the Hecke field and finite Tate–Shafarevich group for $A_f$ under the hypothesis in (1). More explicitly, the argument in [Burungale–Kobayashi–Ota, proof of Proposition 3.5](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/7330258/7330258.pdf#page=18) chooses an auxiliary imaginary quadratic field satisfying the Heegner hypothesis for the entire level and with nonvanishing complementary twist, then applies Gross–Zagier and Kolyvagin to its Heegner point. The input to this argument is the weight-two newform and its analytic rank. Primes dividing its level, including $q$, are included in the Heegner hypothesis on that auxiliary field. We use only the resulting characteristic-zero Selmer statement. Shapiro and the Kummer map give $\dim H^1_f(K,\mathbb V)=1$.

Localization of this line at $q$ is nonzero. Indeed take a nontorsion $P\in A_f(\mathbf Q)$. The connected Zariski closure of the group generated by $P$ is defined over $\mathbf Q$, so simplicity over $\mathbf Q$ makes it all of $A_f$. After multiplication into a formal neighborhood, a nonzero algebraic differential cannot kill $\log_{A_f}P$. Otherwise its kernel is a proper algebraic linear subspace of the Lie algebra and the [$q$-adic analytic subgroup theorem of Fuchs–Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768) gives a proper algebraic subgroup containing a positive multiple of $P$. Apply this to an eigendifferential for the chosen embedding of the Hecke field. Projecting the local Kummer class to that embedding has nonzero logarithm. Induction at the unique place of $K$ over $q$ transports this assertion to $\mathbb V$. Conjugation gives the same conclusion for $\mathbb V^*(1)$, because $\mathbb V^c\simeq\mathbb V^*(1)$ and the place is fixed.

Let $S$ contain $q$, the infinite place and the fixed bad support. The strict dual group is zero. Indeed it lies in the one-dimensional dual finite Selmer group just considered and has zero local image at $q$. The local rational cohomology at the other finite places of $S$ is acyclic: at the old primes of the CM conductor there is nontrivial inertia and the tame ring class twist is unramified there. At any extra good prime the Weil weight excludes eigenvalue one for the representation and its Tate dual. At $q$ the local dual invariants also vanish. Poitou–Tate now gives $H^2(G_{K,S},\mathbb V)=0$. Global invariants vanish and the imaginary quadratic Euler characteristic gives $\dim H^1(G_{K,S},\mathbb V)=1$. This is precisely the finite Selmer line, with injective localization.

For clarity, the actual elliptic unit has nonzero image on this line. Work in the two-variable CM ray Iwasawa algebra, separated into its finite character parts. The prime-to-$q$ ray of the elliptic curve is fixed, the additional tame factor at $q$ has order dividing $q^2-1$, and $q$ does not divide the order of the finite part for sufficiently large $q$. The two principal local directions account for the $\mathbf Z_q^2$ extension of $K$, whose class number is one and whose global units are finite. The selected torsion character and the two-variable twist by the CM Tate character specialize $\Lambda(\eta)(1)$ to $\mathbb V$. The compatibility of twisting elliptic units with these coefficient maps is [Johnson-Leung–Kings, Lemma 6.1](https://arxiv.org/pdf/0804.2828). Work at the characteristic-zero arithmetic point of the two-variable algebra. The cohomological base change of its global Iwasawa complex is $R\Gamma(G_{K,S},\mathbb V)$, by derived Shapiro. Equivalently, the étale complex on the integers with $q$ inverted used in the main conjecture agrees here with this Galois complex: at an old ramified prime the nontrivial finite inertia character has invertible difference from one in the local characteristic-zero algebra. The preceding fiber calculation implies that the localized perfect complex is free of rank one in degree one, by taking its minimal free representative over the local ring.

The characterwise main conjecture in [Johnson-Leung–Kings, Theorem 5.2](https://arxiv.org/pdf/0804.2828#page=24) gives divisor zero for the map from the smoothing ideal of the zeta element to that shifted complex. At our arithmetic point take the smoothing ideal $\mathfrak a=(11)$. For either curve $\psi((11))=-11$: the good inert Frobenius squared is multiplication by $-11$. All anticyclotomic characters are trivial on $(11)$. Kato's actual smoothing factor at the point is consequently $121-(-11)=132$, which is nonzero. The smoothing ideal is the whole local ring and this particular generator is a unit multiple of the normalized zeta generator. The determinant map between free lines now has no divisor. Over the regular local ring it is an isomorphism, since a nonzero nonunit principal element has a height-one prime divisor. The class of this actual smoothed unit survives the fiber and its localization at $q$ is nonzero. This uses the characterwise theorem after inverting $q$ and imposes no equivariant integral $\mu$ hypothesis at the inert prime.

## The two local classes on the same tame circle

Write $\Lambda=\mathcal O[[\Gamma]]$ with coefficients large enough for the two local characters. Restrict the two smoothed systems to the tame component above and the anticyclotomic tower, and localize at $q$. Call the resulting local Iwasawa classes $Z_C,Z_R$. The cubic twist from $225$ to $5625=25\cdot225$ becomes trivial over $\mathbf Q_q$, since cubing is an isomorphism on its units for good $q\equiv2\bmod3$. Choose the isomorphism from the marked cube root of five, and transport the differential and the local Tate module together. The two classes are now in the same free rank-two $\Lambda$ module, up to a fixed scalar denominator. One way to see freeness is to use the local perfect complex for this one-variable deformation. In its residual fiber, scalar tame inertia contains $\mathbf F_q^\times$, on which the original LT Tate character is the standard nontrivial character; the norm-one twist is trivial on the scalars. The Tate dual CM character is the Frobenius conjugate on this subgroup, hence nontrivial there as well. Thus residual $H^0,H^2$ vanish and residual $H^1$ has dimension two by the local Euler characteristic. A minimal representative gives the assertion and specialization on $H^1$. With either choice of cohomological orientation all local coordinate series are bounded after a common scalar clearing. The previous section, applied to the target, gives
$$
                            Z_C(0)\ne0.                              \tag{2}
$$

For a finite $\nu$ of $\Gamma$, set $\xi=\theta\nu$. The global sign in this family is $(-1)^{a_q(\xi)}$ for both curves. The tame character kills the image of the trace-zero direction $-1$; at the old nonsplit places $2,3,5$ it changes no old toric type. This is the parity calculation in [the prescribed tame orbit](../notes/2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md). At all odd conductor exponents the two primitive central values vanish. Apply [Kato, Proposition 15.9 and (15.9.1)–(15.9.2)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143) with $\chi=\xi^{-1}$, and $K'$ the finite ring class extension containing that character. The image of each class under the dual exponential is zero on this component. The kernel in local $H^1$ has dimension one over its character coefficient field. Indeed one can first work over the finite extension killing the finite twist, where the good CM elliptic module has finite local condition the Kummer subspace and $\ker\exp^*=H^1_f$ (both crystalline eigenvalues for the rational Tate module have absolute Frobenius weight excluding one). Taking the finite-character summand in characteristic zero gives the same equality; the formal logarithm and the normal basis theorem give dimension one in this summand. Equivalently these are the two labeled Hodge weights of the local CM character, one zero and one nonzero. Hence $Z_C\wedge Z_R$ specializes to zero at infinitely many distinct finite wild characters. Its coefficients in a fixed basis are bounded power series. Weierstrass preparation implies
$$
                             Z_C\wedge Z_R=0.                         \tag{3}
$$

We describe explicitly how the scalar of proportionality is read, including its dependence on these varying characters. Put $a_q(\xi)=2h$. In the common Schrödinger model the norm-one orbit is represented by $v=q^{-h}v_0$ with $v_0$ a unit. Its stabilizer character on $T_h/T_{2h}$ in $T=K_q^1$ is the additive character with parameter $-15N(v_0)/2q^h$, and matching it to $\xi^{-1}$ gives one orbit. The sum $\sum_{t\in T/T_h}\xi(t)D_{tv}\phi_0$ has norm squared $(q+1)q^{h-1}$. The extra $\theta$ is trivial on the stabilizer. On the original sections let $\Theta_W(\xi)$ be this full reduced theta sum, for $W=U,V$. In the old CRT lift its label is $-\bar v^\circ\Omega/(4\delta)$. Thus $t$ on the Weyl label acts by $\bar t$ on the elliptic argument. The weight $\xi(t)$ is precisely the $\theta_i$ projector with tame coefficient $u^{-i}$ in the elliptic variable, followed by the $\nu$ Fourier row with coefficient $\nu(\gamma)^{-j}$ in the $\gamma^j$ argument. In particular, on applying the angular operator $\rho(\gamma)$ the row is multiplied by $\alpha=\nu(\gamma)$. These assertions retain the magnetic translation phase on the stabilizer, as in [the original wild vector, (4)–(7)](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md).

In the integral angular summand $\Pi_i W=D_{i,W}(\rho(\gamma)-1)e_i$, where $e_i=w^i e_*$ with the invariant frame. The row just described on $e_i$ is nonzero. In fact the action on the primitive labels modulo $\mu_r$ of the selected norm is a monomial cycle of length $q^{h-1}$, with the indicated primitive stabilizer phase as the scalar after traversing that cycle. The tame action on the primitive points is free, so its character projector leaves one fiber on every cycle label. The resulting Fourier row has nonzero entries. Restriction of the full formal module to these division points is surjective after extending the fraction field to contain them: use first the quotient by the division polynomial, then the finite generic fiber and the tame idempotent. Since the summand is generated by $e_i$ over $\Lambda$, the nonzero eigenrow cannot vanish on $e_i$. Consequently
$$
 \Theta_U(\xi)/\Theta_V(\xi)=F_i(\alpha-1)                            \tag{4}
$$
whenever the denominator is nonzero. The common factors identifying the Weyl translations with the integral frame divide out before (4). For the nonvanishing of the denominator generically, use the actual positive-weight witness in the progression $n\equiv i\bmod r$, $c_0L\mid n$. Its values $h_n(V)$ are nonzero. The identity $h_n(V)=h_n(e_i)D_{i,V}(\gamma^n-1)$ shows $D_{i,V}\ne0$. The same witness supplies a nonzero numerator: the positive-section ratio on the small $89$-adic disk is injective on positive multiples of $c_0$, and this progression contains infinitely many distinct such integers. See [the characteristic-zero witness](../notes/2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md). Thus (4) is finite and nonzero at all sufficiently deep even-conductor characters, by Weierstrass preparation. This step does not need a positive-measure claim on the new tame branch.

## Comparing the two explicit reciprocity scalars

For these even-conductor characters, [Yang, Corollary 2.14 and Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf) express each squared full evaluation as the corresponding primitive $L(1,\psi_W\xi)$ times the prescribed factors. We detail what cancels in the ratio. The archimedean scalar-five variable and Gaussian are fixed. The local norm and factor $1+q^{-1}$ at $q$ coincide. At $2,5$ an unramified ring class character is trivial on the lifts of local norm-one units, and at $3$ its only possible additional torus label comes from $\delta/\bar\delta=-1$, which is killed. Thus the original two fixed old rows (including their different $3$-parts) have exactly their original relative scalar. The good unramified split Euler factors are included in the individual $L$-values; the fixed vectors there are spherical. Both original conductors have the same prime support, so removing the $q$-factor and the old factors in Kato's primitive-character formula changes neither numerator nor denominator. Complex conjugation sends $v$ to $-\bar v=t_*v$ and $t$ to $t^{-1}$. Reindexing $t\mapsto t_*t^{-1}$ in the entire orbit, with its stabilizer phase, gives the common multiplier $\xi(t_*)^{-1}$ for the conjugate theta evaluations in the fixed real-normalized rows. The quotient of absolute squares is therefore the literal square of (4), times a fixed nonzero scalar. This argument keeps the full factor $\theta(t_*)$.

In Kato's formula the common finite extension and the character sum $\sum_\sigma\chi(\sigma)\sigma$ can be taken identical for the two classes. The $q$-primary conductor ring class fields have a unique place over $q$ because the class number is one and their Galois group is generated by the local units. Thus in the common local coefficient line the ratio of the nonzero dual exponentials is the ratio of the algebraic normalized Hecke values. Explicitly the character sum is the finite-group idempotent times the order of the full group, and both factors occur on both sides; equivalently its value is a common resolvent times the de Rham coordinate of each class. Proposition 15.9 with one fixed Betti vector and differential per curve gives $L_{qf}(\bar\psi_W\chi,1)$ divided by its corresponding fixed Betti period. The equality $L(\bar\psi_W\xi^{-1},s)=L(\psi_W\xi,s)$ follows by conjugating ideals. The smoothing factor in (15.9.1) is $132$ on the entire anticyclotomic family. The two Betti periods have algebraic ratio, by the global sextic twist and its differential. The identifying local isomorphism also acts on the differentials by a fixed algebraic scalar. All these factors are independent of the wild conductor. If a compatible division generator is changed by a norm-one unit $u$, relabeling the orbit gives the character $\xi(u)$; in the fixed tame summand this is the one group-like unit $\theta(u_{\rm tame})[u_{\rm wild}]$, with the corresponding inverse for the opposite relabeling. One can use the same local generators and rational lifts throughout. There is no individual division by a varying Gauss period asserted to be a unit.

For precision one may choose the overall scalar at any one even-conductor character where both values are nonzero. Formula (4), the algebraicity statement in Kato's reciprocity law and the fixed de Rham comparison make it algebraic there. The preceding common norm, old-vector, conjugation and period calculations show it is the same scalar at every other even conductor, after any indicated fixed change of generator. In the coordinate of the local classes spelling both Kato characters as $\chi=\xi^{-1}$ reverses the wild group variable. Reindex the common local module by this inversion. Equations (3), (4) and these two reciprocity laws give in that coordinate
$$
                     Z_C(Y)=a\, [u](Y)\, F_i(Y)^2 Z_R(Y),
                     \qquad a\ne0.                                  \tag{5}
$$
Indeed (3) makes the scalar ratio of the two vectors well-defined meromorphically, since their dual exponentials at sufficiently deep even conductors are nonzero. At every such specialization the quotient of the dual exponentials computes that scalar. Multiply (5) by $D_{i,V}^2$ and clear fixed coefficient denominators. Weierstrass preparation on each bounded coordinate gives the identity from those infinitely many evaluations. With un-reversed Kato labels replace $Y$ by $(1+Y)^{-1}-1$ on one side of (5). This substitution, as well as the group-like unit, preserves the order at zero.

Since $Z_R$ is integral up to a fixed coefficient scalar, (2) and (5) imply $2\operatorname{ord}_0 F_i=-\operatorname{ord}_0 Z_R\le0$. Here the order of a vector means the minimum of the orders of its coordinates in an integral basis. If the reference twist has analytic rank one the same constant-fiber argument gives $\operatorname{ord}_0 Z_R=0$.

Finally choose $e=r/(c_0L,r)$ and $\lambda=c_0Le\log_q\gamma$. Shift the physical positive weights along $h=e(x+y)+v$ with $c_0Lv\equiv i\bmod r$, $v\to0$ $q$-adically and $v\to+\infty$ at the real place. Up to a common constant unit the entries tend to $F_i(\exp(\lambda(x+y))-1)/(x+y)^2$ away from its poles. Near zero this germ has a pole of order at least two. To obtain the size-$m$ negative valuation minor, choose $m$ distinct integral offsets for rows and their negatives for columns, all sufficiently close to zero that their nonzero differences avoid all other poles. Perturb all column offsets by a common $q$-adically small nonzero shift. Exactly one permutation then has $m$ entries tending to the pole and the other permutation products have fewer. Its valuation tends to minus infinity. The offsets can be lifted to nonnegative integers, and the real tail and congruence on the weights can be enforced by CRT before approximating that finite nonzero determinant to the required precision. This is the original ideal, not an independently normalized minor; it proves (1) on every size. The assertion removes a prime from these numerator ideals whenever the stated derivative is nonzero. No analytic rank assertion for the tame twist, or finiteness for infinitely many primary groups of the untwisted curve, follows from this local deduction alone.


## 补证：A shifted prime average for the actual negative tame derivative and both positive orbits

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md)。以下保留全部证明正文。

# A shifted prime average for the actual negative tame derivative and both positive orbits

**Theorem (proved).** Let $\psi$ be either primitive CM character of $E_{225}$ and $E_{5625}$ over $K=\mathbf Q(\sqrt{-3})$, with arithmetic center one. Fix $0<b<1/3$. For every sufficiently large good prime $q$ write $r=q-\chi_K(q)$, take $6\mid g\mid r$, $g\le q^b$, and put $D=r/g$. On local units use the ratio $x/\bar x$, with either common reciprocity orientation. For any orbit of the tame anticyclotomic characters of order $D$ over the fixed coefficient field there is a character $\theta$ in that orbit such that
$$
 \begin{cases}
    L(1,\psi\theta)\ne0,&q\text{ split},\\
    L'(1,\psi\theta)\ne0,&q\text{ inert}.
 \end{cases}                                                       \tag{1}
$$
The inert twists in (1) have sign $-1$, hence analytic rank exactly one. No Galois equivariance of transcendental derivatives is used. The result for an orbit asserts existence, separately for each $\psi$. A second consequence is that at either reduction type, for any $b'<2/3$, $g\le q^{b'}$, every such tame $\theta$ and every wild $\xi$ of order $q$ with positive joint sign satisfy
$$
                         L(1,\psi\theta\xi)\ne0.                    \tag{2}
$$
Here the tame orbit has the prescribed order $D$; in (2) retain $6\mid g\mid r$. The inequalities on $b,b'$ are strict.

We use the primitive Hecke normalizations, old factors and folded equation of [the original split tame average](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) and [the prescribed inert angle](../notes/2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md). At split $q$ the inverse Gauss factors give sign $+1$, and at inert $q$ conductor exponent one contributes the negative sign. Indeed in the unramified quadratic field an anticyclotomic residue character is trivial on scalars, and its Gauss sum for the trace additive character is $q$ times its value on a trace-zero unit: group by projective lines, the trace-zero line contributes $q-1$ and the others $-1$. That value is one since the ratio is $-1$ and the exponents are even. The original unramified unitary CM value at the inert uniformizer is $-1$. At the fixed old primes the rational uniformizers or the ratio $-1$ at three are killed. The same calculation at even inert conductor is the positive case of the prescribed-angle proof.

## Primitive orbit weights and a uniform product estimate

Use $e=1$ for (1), $e=2$ for (2), and let $\beta$ be the respective exponent bound $b$ or $b'$ (increase to a small positive bound if needed). Thus $3\beta<e$. Set
$$
 P=\log q,\quad a=1/100,\quad X=q^a,\quad y=P^{100}.
$$
Away from the actual excluded primes $2,3,5,q$ use the mollifier
$$
 M(\vartheta)=\sum_{\mathfrak d\mid\mathfrak D_y,\ N\mathfrak d\le X}
                  \mu_K(\mathfrak d)\psi\vartheta(\mathfrak d)/N\mathfrak d ,
$$
where $\mathfrak D_y$ is the product of prime ideals of norm $\le y$. In (1) take $\vartheta=\theta$, in (2) take $\vartheta=\theta\xi$.

Write the tame characters as $\theta_0^j$ with $(j,D)=1$. One can restrict to a class $j=j_0\bmod c$ with $c=(D,B)$ for any fixed cyclotomic modulus $B$ accounting for the maximal abelian subfield of the fixed coefficient field. This gives a subset of the desired orbit by the Chinese remainder theorem, taking $j_0$ admissible. At $e=2$ the primitive wild powers vary independently. Möbius inclusion-exclusion on $j$ as in (3) of the prescribed-angle proof produces divisors $d\mid D$, $(d,c)=1$, with coefficients
$$
       \lambda_d=\frac{\varphi(c)}c\,\frac D{\varphi(D)}\,
                               \frac{\mu(d)}d .
$$
Their signed sum is one; their absolute sum is $O((\log P)^2)$ by Mertens, and $|\lambda_d|\ll(\log P)/d$. Each term has a phase of modulus one on the selected directions, equal to one on the scalar direction. At $e=2$ primitive wild orthogonality contributes $q/(q-1)$ on the full kernel and $-1/(q-1)$ on the shallower kernel, with **the same Fricke weight**. For $e=1$ no shallow term occurs.

The full directional subgroup for $d$ occupies at most $cgd$ lines modulo $q^e$. It and every translate contain
$$
           O(\min(T,cgd(1+T/q^e)))                                  \tag{3}
$$
primitive ideals of norm $\le T$: use distinct primitive generators in a fixed unit sector and the nonzero lattice determinant divisible by $q^e$ on the same modular line. This is an upper bound even for a translate of the kernel. Products of $l$ ideals in one translate belong to a single power translate. If $T=q^t$, $t_0\le t\le e+3a$ for any fixed $t_0>0$, choose
$$
        0<\delta<\min((2e-6\beta)/4,(e-2\beta-3a)/2),\qquad
        l=\lceil(2\beta+\delta)/t\rceil .
$$
For $l=1$, $2\beta+\delta\le lt\le e+3a$. For $l\ge2$, $2\beta+\delta\le lt<4\beta+2\delta$. In either case
$$
           lt/2-\beta-\max(0,lt-e)\ge\delta/2 .
$$
For the upper endpoint in the latter case this uses $e-3\beta-\delta>\delta/2$. All these integers $l$ are bounded in terms of the fixed parameters. Among $B_T$ primitive ideals of norm in $[T,2T)$ in the coset, an orientation retaining only one of the two primes over each split rational prime can keep $q^{-o(1)}B_T$ by expectation. This uses the bound $o(P)$ for the number of distinct prime factors. Inert factors cannot occur in a primitive ideal and three is omitted. The resulting products are primitive, with at most $q^{o(1)}$ ordered factorizations each by the ordinary divisor bound. Applying (3) up to $(2T)^l$ gives
$$
 \frac{B_T}{d\sqrt T}
    \le q^{o(1)} d^{1/l-1}
          q^{(\beta+\max(0,lt-e))/l-t/2}
    \ll q^{-c_1}.                                                   \tag{4}
$$
Here and below $c_i>0$ may depend on the fixed exponents. The factor $1/d$ in (4) is the actual scale of the orbit weight, so that the $q^{o(1)}$ choices of $d$ cause no problem. Fixed powers of divisor functions and of $P$ may be inserted.

For low primitive norms we may retain only $d\le q^\rho$ with $\rho=1/1000$. Indeed on $N\alpha\le q^{\rho/2}$ the full lattice estimate after weighting gives $q^{\rho/4+o(1)}/d$; above this apply (4) with $t_0=\rho/2$. These bounds hold with absolute scalar harmonic weights of size $q^{o(1)}$ after any truncation at a fixed power of $q$. The omitted signed sum of $\lambda_d$ is $O(q^{-\rho+o(1)})$.

For $d\le q^\rho$, $w=y$ or $w=b_0P^2$ ($0<b_0<1$ fixed), we need
$$
 \sum_{\substack{1<N\alpha\le X,\ \alpha\ w\text{-rough primitive}\\
                   \alpha\text{ in one coset}}}
 \frac{\tau_K(\alpha)}{\sqrt{N\alpha}}
           \ll \exp(D_w)-1,\qquad D_w=C\frac P{\log w}w^{-1/10}.
                                                                    \tag{5}
$$
Use $w^{j/10}\le N\alpha<w^{(j+1)/10}$, $j\ge10$, $v=(j+1)\log w/10$, $l=\lfloor eP/v\rfloor$, $f=\lfloor j/10\rfloor$. There are at most $f$ factors with multiplicity. As before retain a proportion $2^{-f}$; the products have norm $\le q^e$ and (3) bounds their number by $O(q^{\beta+\rho})$. Each has at most $l^{lf}$ ordered factorizations. Since $v/P\le a+o(1)$,
$$
    (\beta+\rho)P/l\le(\beta+\rho)v/(e-v/P)
                         \le(2/5)(j/10)\log w
$$
for $e=1,2$ using $\beta<e/3$. Multiplying the resulting bin count by $2^f w^{-j/20}$ gives $(D_w/f)^f$ up to an enlargement of $C$. Summation proves (5).

## A positive kernel estimate uniform under shortening

Put $c_\psi=2\pi/\sqrt{|D_K|N\mathfrak f_\psi}$, and let $\mathop{\rm Avg}$ denote the indicated finite average, not conjugation. For $1\le u\le 2q^a$ we have
$$
 \mathop{\rm Avg}_{\vartheta} M(\vartheta)
       \sum_{\mathfrak a}\frac{\psi\vartheta(\mathfrak a)}{N\mathfrak a}
             \exp(-u c_\psi N\mathfrak a/q^e)
       = C_{y,q}+o(1/\log y),                                      \tag{6}
$$
where $C_{y,q}=L(1,\chi_K)\prod_{\ell\in S_y}(1-\chi_K(\ell)/\ell)
\gg1/\log y$ and $S_y$ consists of the excluded rational primes and all rational primes below $\mathfrak D_y$. Only (6) at $u=1$ is needed for the positive cases.

Here are details of the truncations. Regroup by $\mathfrak b=\mathfrak a\mathfrak d=(k)\alpha$ as above, cutoff $N\mathfrak b\le M_0=q^eXP^2$ at superpolynomially small cost. The scalar factor is $\chi_K(k)/k$. For $e=2$ the shallow term uses (3) with $q$ in place of $q^e$ and the extra factor $1/(q-1)$. The absolute dyadic sum including the weights is at most
$$
                q^{-1+o(1)}(1+q^\beta + q^\beta\sqrt{M_0}/q)
                     \ll q^{-c_2}.
$$
For the full term, large $d$ are already handled. Fix a remaining $d$. Below $N\mathfrak b\le X$ replacement of the exponential by one costs $O(q^{a-e} X^{3/2+o(1)})$. The Möbius sum then leaves precisely the $y$-rough ideals away from the excluded support.

For $\alpha=1$ this is (7) of the [paired sieve](../notes/2026-12-10-the-second-wild-layer-by-sieving-pairs-on-the-critical-projective-lattices.md) with threshold $y$, up to $O(X^{-1/(2\log y)}(\log y)^C)$. Indeed inclusion-exclusion on squarefree scalar divisors $k_0$ costs $O(\min(1/k_0,1/\sqrt X))$ for the omitted harmonic tail by bounded interval sums of the old quadratic character and omission of $q$. For $\alpha\ne1$ the allowed scalar partial sum is $O((\log y)^C)$ by the same computation without a cutoff gain. Formula (5) gives an error $\ll(\log y)^C P^{-9}$, still negligible after summing the absolute orbit weights.

Above $N\mathfrak b>X$, primitive norms $N\alpha>\sqrt X$ are disposed of by (4) with the orbit weights. Otherwise $k>K_\alpha=\sqrt{X/N\alpha}\ge q^{a/4}$. For each $\mathfrak d$ the part with prime divisors already in $\alpha$ has at most $\tau_K(\alpha)$ choices. The rest imposes a squarefree scalar divisor $k_0\mid k$, with at most $3^{\omega(k_0)}$ choices at fixed $k_0$. The exponential after fixing $\mathfrak d$ is monotone in $k$ for every $u$. Abel summation gives $O(\min(1/k_0,1/K_\alpha))$ on the interval, hence a total bound per small $d$ of
$$
       \ll q^{-a/(4\log y)}(\log y)^C
          \sum_{\alpha\text{ in the coset},\ N\alpha\le\sqrt X}
                    \frac{\tau_K(\alpha)}{\sqrt{N\alpha}}.
$$
Splitting off the $w=b_0P^2$-smooth part costs at most $\exp(C_K\sqrt{w}/\log w)$ by its divisor Euler product and the prime upper bound; the rest is in a translate and costs $\ll\exp(D_w)$ by (5).
Since $D_w=o(P/\log P)$, a sufficiently small fixed $b_0$ gives exponential decay in $P/\log P$, uniformly. This proves (6) since the signed sum of the retained weights is $1+O(q^{-\rho+o(1)})$ and $q/(q-1)=1+O(1/q)$ when present.

For the positive cases the two halves of the central integral agree, so twice (6) at $u=1$ gives the nonzero mollified average. This proves the split case in (1). In (2) vanishing of one member implies vanishing of the full indicated orbit by algebraicity and equivariance of the critical value divided by its CM period, as in H. Jia, [*On L-functions of Hecke characters and anticyclotomic towers* (2026), §§2–3](https://arxiv.org/pdf/2412.05867) and the prescribed-angle proof. Thus every member in (2) is nonzero.

## The derivative and the moving prime

Now $q$ is inert, $e=1$. Write
$$
                 E_1(t)=\int_1^\infty e^{-ut}\frac{du}{u}.
$$
The folded central derivative is
$$
        \frac12 L'(1,\psi\theta)
           =\sum_{\mathfrak a}
              \frac{\psi\theta(\mathfrak a)}{N\mathfrak a}
                         E_1(c_\psi N\mathfrak a/q).                 \tag{7}
$$
Indeed the completed Mellin integral has sign minus; on folding at one the two weights are $t^{s-1}-t^{1-s}$ against the theta series and $dt$. Differentiation at one gives $2\log t$. The completed prefactor at one is $q/c_\psi$, its derivative contributes zero since the central value vanishes, and integration by parts gives (7). The central Euler factors at $q$ and the old support are omitted as required by the exact conductor. In particular the logarithm here cannot simply be replaced by $\log q$ inside the mollified sum.

Take $B_1=q^a$ and average uniformly over all prime ideals $\mathfrak l$ over split rational primes with $B_1\le N\mathfrak l\le2B_1$. There are $\gg B_1/P$ by the prime number theorem modulo three. Write $B_{\mathfrak l}=N\mathfrak l$. Multiply (7) by
$$
 M(\theta)\left(1-\frac{B_{\mathfrak l}}
                             {\psi\theta(\mathfrak l)}\right).
$$
In the shifted term with the minus sign, separate $\mathfrak a$ divisible by $\mathfrak l$. Writing $\mathfrak a=\mathfrak l\mathfrak a'$ cancels the scalar and the character exactly. There is no coprimality restriction on $\mathfrak a'$. Thus the unshifted term and this divisible term give precisely the same mollified average as (6), integrated against $du/u$ from one to $B_{\mathfrak l}$, since
$$
               E_1(t)-E_1(B_{\mathfrak l}t)
                   =\int_1^{B_{\mathfrak l}}e^{-ut}\frac{du}{u}.
$$
Their joint value, after averaging $\theta$, is
$$
                (\log B_{\mathfrak l})(C_{y,q}+o(1/\log y)).        \tag{8}
$$
This exact subtraction removes the logarithms of the individual mollifier divisors rather than bounding their absolute values.

For the other shifted terms $\mathfrak l\nmid\mathfrak a$, truncate $N(\mathfrak a\mathfrak d)\le M_0=qXP^2$, using $E_1(t)\le e^{-t}/t$ on the tail. The prime $\mathfrak l$ does not divide $\mathfrak d$ since $B_1>y$. Write $\mathfrak a\mathfrak d=(k)\alpha$ as before. Now $\mathfrak l\nmid\alpha$, so
$$
                        \gamma=\bar{\mathfrak l}\alpha
$$
is a **primitive** ideal. Its direction is exactly the one tested in the orbit average: $\theta(\mathfrak l)^{-1}=\theta(\bar{\mathfrak l})$.
For a given $\gamma$ there are $q^{o(1)}$ choices of $\mathfrak l$ by divisor counting. Its norm is between $B_1$ and $2B_1M_0\le q^{1+3a}$. The weight before the prime average in absolute value is at most
$$
           O(P)\frac{\sqrt{B_{\mathfrak l}}}{k\sqrt{N\alpha}}
           = O(P)\frac{B_{\mathfrak l}}{k\sqrt{N\gamma}},
$$
since the argument of $E_1$ is at least $c_\psi/q$. Averaging the primes removes $B_{\mathfrak l}$ up to $O(P)$, and the scalar harmonic sum and divisor choices cost $q^{o(1)}$. Hence (4) with $t_0=a$ applies to this **entire** leftover average, including the actual $\lambda_d$. Its cost is $O(q^{-c_3})$. In particular no direction on which a short prime happens to lie needs to be assumed absent.

Combining (8) with this error proves that the doubly averaged, explicitly weighted half derivative is $(aP)C_{y,q}(1+o(1))$. This proves the inert assertion in (1), including the individually prescribed primitive tame orbits. Only the nonzero average, not a Galois assertion about logarithms, was needed.

For the [original negative tame specialization](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md), take $g=(c_0L,q+1)$ at an inert prime, where $c_0$ is the fixed witness multiplier. The exponent $i$ obtained for the target is nonzero, $g\mid i$, $6\mid i$. Thus the hypothesis of its (1) holds for one allowed angle whenever $g\le q^b$. At split primes take $g=(L,q-1)$ and use the original split comparison instead. These implications concern exclusion of nonnative primes in the original Hankel ideal. Neither an allowed nontrivial angle nor a wild positive value proves nonvanishing at the untwisted center.


## 补证：Cubic support and fourth power upper capacity in all sizes

完整补证原稿见 [来源笔记](../notes/2026-12-10-cubic-support-and-a-fourth-power-all-size-bound-for-the-actual-hankel-capacity.md)。以下保留全部证明正文。

# Cubic support and a fourth-power all-size bound for the actual Hankel capacity

**Proved.** Let $90\mid L$, and take the original numerator ideals $J_m(L)$ of the nonzero positive-tail minors for the $225/5625$ section pair. Keep the coefficient field $F$ and the fixed exclusions $S$ of the [common-support comparison](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md). Put $r_q=q-\chi_K(q)$, $g_q=(L,r_q)$, and $\tau_q=1+v_qL$. For every $\epsilon>0$ the following bounds hold with constants independent of $L$:
$$
 \begin{aligned}
 \exists m\ge1,\ \mathfrak q\mid q,\ q\notin S,\ v_{\mathfrak q}J_m(L)>0
       &\quad\Longrightarrow\quad q\ll_\epsilon g_q^{3+\epsilon},\\
 \limsup_{m\to\infty}\frac{v_{\mathfrak q}J_m(L)}{m^2}
       &\ll_\epsilon \tau_q\,g_q^{3+\epsilon}\quad(q\notin S),\\
 C_{\rm sup}^S(L)=\limsup_{m\to\infty}
      \frac{\log\operatorname{Norm}^S J_m(L)}{[F:\mathbf Q]m^2}
       &\ll_\epsilon L^{4+\epsilon}.
 \end{aligned}                                                       \tag{1}
$$
No synchronization of favorable subsequences is needed. At split primes the second bound uses the second wild layer, whereas at inert primes it uses different estimates on the two sides of the first wild range.

Take $b<1/3$ so close to $1/3$ that $1/b<3+\epsilon/2$. For split primes the [moving-prime orbit theorem, (1)](../notes/2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md) supplies a nontrivial allowed central value of the target if $g_q\le q^b$ and $q$ is sufficiently large.
 The [ordinary comparison, (6) and its antidiagonal](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) excludes every size; the smallness restriction there was used only to produce the central value. For inert primes use $G=(c_0L,q+1)$ with the fixed witness multiplier $c_0=90\cdot89^{t_0}$. We have $g_q\le G\le c_0g_q$. If $G\le q^b$, the inert part of that same theorem gives a nonzero target derivative at a nonzero exponent $i$ with $6\mid i$, $G\mid i$. Apply [the negative tame elliptic-unit comparison, (1)](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md). Again every size is excluded. These statements prove the first bound, even with exponent $1/b$, allowing the constant to cover finitely many smaller primes.

For a large split prime pass to the subgrid multiplying all row and column nodes by $r_q/g_q$. This only multiplies every entry for the native stride $Lr_q/g_q$ by a $q$-unit. The tail and nonzero conditions are preserved. If the original primary group is finite, this native ideal has valuation zero. Otherwise the [second wild layer](../notes/2026-12-10-the-second-wild-layer-by-sieving-pairs-on-the-critical-projective-lattices.md) bounds its all-size quadratic coefficient by $q\tau_q+1$. This proves the second bound at split primes.

At inert primes first suppose $G>q^{2b}$. The same subgrid and [third-layer estimate](../notes/2026-12-10-the-third-wild-layer-and-all-deeper-positive-layers-uniformly-in-the-tame-character.md) give an all-size coefficient at most $q^2\tau_q+q+1$, which suffices since $q^2<G^{1/b}$. For $G\le q^{2b}$ apply (2) of the moving-prime orbit theorem with $b'=2b$. Both physical sections have nonzero first-wild evaluations on the entire tame orbit of exact order $(q+1)/G$.

In particular the [reference degree and innermost pole argument, (1)–(3)](../notes/2026-12-10-the-average-first-wild-reference-and-the-innermost-circle-of-the-inert-hankel-ratio.md) applies with $G$ in place of its small-gcd parameter. To spell out the extension, its estimate on the squared mean of the unnormalized Fourier sums on the full $K$-orbit is $O_V(G(q+1)\log\log(3(q+1)))$ by orthogonality and grouping cosets of the $G$-element subgroup. The bound is valid for every $G\mid q+1$ by the same counting. All terms are nonzero by the new input. The product formula at the unique inert place of $K$ therefore puts the valuation of one marked reference sum at most $1/2+b+o(1)<1$. The integral frame has nonnegative valuation there. The denominator stem for that angle has zero common valuation and distinguished degree $\le(1/2+b+o(1))(q-1)<q-1$. All other steps of the cited argument use only these facts, the admissibility of the exponent, and the first-wild numerator nonvanishing. In particular its proof gives zero valuation for order less than two at zero, all-size coefficient at most $\tau_q$ in the analytic case, and at most $(q-1)(\tau_q+1/(q-1))$ when poles remain, by bounding the total innermost order by the denominator degree. Thus in this range the cost is $O(q\tau_q)$, sufficient by the first bound. The finitely many smaller good primes have cost $O_q(\tau_q)$ by the fixed available layer and the same native subgrid. This proves the second assertion with exponent $1/b$ as well.

Finally for any $g\mid L$ the common-support estimate bounds $\sum\log q$ over the actual supporting primes with $g_q=g$ by $O(g\log(2g))$, simultaneously in every size. The support for fixed $L$ is finite, so the limsup of its sum is at most the sum of the individual limsups.
 After summing the normalized residue degrees, we obtain
$$
 C_{\rm sup}^S(L)\ll_b (1+\log L)\sum_{g\mid L}g^{1+1/b}\log(2g)
                 \ll_\epsilon L^{4+\epsilon}.
$$
In fact $\sum_{g\mid L}g^{1+1/b}\le\zeta(1+1/b)L^{1+1/b}$, and the slack in $1/b$ absorbs the logarithms. This completes (1). On a native stride $r_q\mid L$ one has $g_q=r_q$, so this argument gives no exclusion there. The fourth-power upper bound does not meet the subpolynomial threshold of the shifted-prime criterion.


## 补证：Quadratic genus characters in the genuine index two window

完整补证原稿见 [来源笔记](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md)。以下保留全部证明正文。

# Quadratic genus characters on the index-two tame component of the original Hankel grid

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $J_m(L)$ be the numerator ideal of the physical Hermite ratios of $E$ and $E_{5625}$, $90\mid L$. Put $r=q-\chi_K(q)$ at a good prime $q$. We give a fixed Chebotarev set $\mathcal P_+$ of density $1/32$ on which the actual quadratic tame component removes $q$ from every size of the numerator ideal:
$$
 q\in\mathcal P_+,\quad (q-1)/(L,q-1)\ \text{even}
 \qquad\Longrightarrow\qquad v_{\mathfrak q}J_m(L)=0
                  \quad(\mathfrak q\mid q,\ m\ge1).                  \tag{1}
$$
We omit the fixed finite exceptional set of the physical comparison. In particular this applies when the permissive tame subgroup of the original grid has exactly two members. A second Chebotarev set $\mathcal P_-$ of density $3/16$ has the negative twist $E^{(-q)}$ of exact $2^\infty$-Selmer corank one. On this second set the corresponding implication for $J_m(L)$ is given below with its analytic-rank hypothesis explicit.

## The fixed two-descent and the full joint field

Put $P=(-6,3)$, $Q=(6,21)$ on $E$. The [fixed positive-axis certificate](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md) determines their rational independence and the rank two. Here the entire two-Selmer group matters. On the actual equation the additional [PARI/GP Actions certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48509495992/job/149023806618) gives
$$
        (r_1,r_2,s)=(2,2,0),\qquad |E(\mathbf Q)_{\rm tors}|=3.
$$
The job used [workflow commit a66bba56](https://github.com/Rogerhu12/math-research-public/blob/a66bba56d3b3ca2eb52e5031fcaee1c1649d12bd/.github/workflows/rank2-e225-quadratic-tame-seed.yml), blob 9e670f6177f870577d6359ffb50536525dc9add6, and checked the complete tuple and the torsion order. In the [definition of ellrank](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank), $r_2=\dim\operatorname{Sel}_2-\dim E[2](\mathbf Q)-s$. Thus $\dim\operatorname{Sel}_2(E)=2$. At $7$ the three roots of the reduced cubic are $3,5,6$. In these three ordered coordinates the usual split two-descent sends $P$ to quadratic signs $(-,-,+)$, since its reduced abscissa is $1$. The reduction of $Q$ is $(6,0)$ and its signs are $(-,+,-)$: use $6-3$, $6-5$ and their product in the root coordinate. Hence $P,Q$ form an actual basis modulo two and in $\operatorname{Sel}_2(E)$.

Write $V=E[2]\simeq\mathbf F_2^2$, $B=\mathbf Q(E[2])$ and $\mathcal M=B(2^{-1}P,2^{-1}Q)$, with all the halves included. The roots of the cubic have the form $-\zeta_3^j\sqrt[3]{15}^2$, so $B=\mathbf Q(\sqrt[3]{15},\zeta_3)$ and $\operatorname{Gal}(B/\mathbf Q)=S_3=\mathrm{GL}_2(\mathbf F_2)$. We have
$$
             \operatorname{Gal}(\mathcal M/\mathbf Q)=V^2\rtimes S_3,
             \qquad \mathcal M\cap\mathbf Q^{\rm ab}=K.               \tag{2}
$$
Indeed $H^1(S_3,V)=0$ by restriction to its normal subgroup of order three, since $V^{C_3}=0$ and three is invertible. The joint translation image over $B$ is an $S_3$-submodule of $V^2$. If it were proper, a nonzero $S_3$-linear map $V^2\to V$ would kill it: $V^2$ is a sum of simple modules, and $\operatorname{End}_{S_3}V=\mathbf F_2$. A nonzero mod-two combination of $P,Q$ would then give zero on restriction to $B$, contradicting inflation–restriction and their Kummer independence. With full translations and surjective linear part, the affine permutation group is the full indicated semidirect product. The $S_3$-coinvariants of $V$ are zero, so the abelianization of this group is the sign quotient, with fixed quadratic field $K$.

For odd $q\nmid30$ let $D=q^*=(-1)^{(q-1)/2}q$. On $E[2]$ twisting by this discriminant changes only the Kummer condition at $q$. Here are all the places that enter that statement. At $3,5$, $X^3-15$ is Eisenstein. The action on the three nonzero two-torsion points is transitive. There are no invariants; the Weil pairing and the odd-place local Euler characteristic give $H^1(\mathbf Q_\ell,V)=0$. At the real place both real curves are connected. At the remaining finite primes away from $2,q$, good reduction and the unramified twist give the common unramified condition.

At $2$, $D\equiv1\bmod4$, so the extension is either split or unramified quadratic. The local curve is $E_1$ since $15$ is a cube of a $2$-adic unit. Its displayed model has minimal discriminant of valuation four. The conductor exponent is two, also following from the original conductor $24300$. Ogg's formula gives three geometric components, with integral $j$ and additive reduction, hence type IV and component group of odd order. In the unramified quadratic extension the norm on the identity component of the special fiber is surjective (on its additive group it is the residue-field trace). On each successive quotient of the formal group it is again the residue-field trace, and completeness lifts the norm through the formal group. On rational component classes multiplication by two is surjective and is itself a norm on rational points. Thus the full local norm is onto. The local intersection formula for quadratic-twist Kummer images gives the unchanged condition at two.

At $q$ the ramified quadratic Kummer image is disjoint from the original unramified Kummer image, both of dimension $\dim V^{\mathrm{Fr}_q}$. For instance the norm from the ramified quadratic extension reduces to twice a point of the unchanged residue field, and multiplication by two on the good formal group is invertible. Its norm subgroup is exactly $2E(\mathbf Q_q)$, giving the assertion by the same intersection formula. These local conditions and the strict/relaxed comparison used below are also given in [Mazur–Rubin, Lemmas 2.9–2.10 and Proposition 3.3](https://arxiv.org/pdf/0904.3709).

## The two Frobenius classes and the physical marking

Define $\mathcal P_+$ by $q\equiv1\bmod12$, with linear part of $\mathrm{Fr}_q$ on $V$ the identity and its two translations in (2) linearly independent. Define $\mathcal P_-$ by $q\equiv-1\bmod12$ and requiring at least one of the two translations nonzero in $V/(\mathrm{Fr}_q-1)V$. In this latter progression the linear part is a transposition, and representatives of the two translations are taken after choosing the two halves; the coinvariant condition is independent of these choices and of simultaneous conjugation. Both sets are specified by the same fixed Galois extension and a cyclotomic congruence. Outside the finite ramification set their relative densities in their progressions are respectively $1/8$ and $3/4$. In the first progression the linear quotient is distributed in $A_3$, the identity has fraction $1/3$, and $6$ out of $16$ ordered translations form a basis. In the second, both independent translations have a single uniform bit in the coinvariants of a transposition. This gives the two stated absolute densities. By (2) the same relative densities hold in any finer compatible arithmetic progression.

On either set the image of the original $\operatorname{Sel}_2(E)$ at $q$ is the entire unramified Kummer line or plane. Indeed the unramified Kummer values of $P,Q$ are their respective Frobenius translations in the coinvariants. The localization of the relaxed global Selmer group at $q$ is the orthogonal annihilator of itself, by Poitou–Tate with all other local conditions fixed and self-dual. It already contains the full original Kummer subspace, also its own annihilator. Therefore it equals that subspace. Intersecting with the transverse ramified-twist subspace leaves zero, so the twisted Selmer group is the original strict kernel. We have proved
$$
 \dim\operatorname{Sel}_2(E^{(q)})=0\quad(q\in\mathcal P_+),
 \qquad
 \dim\operatorname{Sel}_2(E^{(-q)})=1\quad(q\in\mathcal P_-).          \tag{3}
$$
The second value gives exact $2^\infty$-corank one: there is no rational two-torsion and the finite quotient of the $2$-primary Tate–Shafarevich group by its maximal divisible subgroup has an alternating nondegenerate Cassels–Tate pairing, hence an even number of cyclic factors. The same reasoning gives corank zero on the positive set.

The quadratic character of the angular torus $\mu_r$, pulled back by $x/\bar x$, is exactly the character of $E^{(D)}$. At an inert $q$, $\big(x/\bar x\big)^{(q+1)/2}$ equals the quadratic symbol of $N(x)\bmod q$. At a split $q$, writing $x=(x_1,x_2)$, the quadratic symbol of $x_1/x_2$ equals that of $x_1x_2$. As $K$ has class number one, on prime-to-$q$ ideals this is the pullback of the Dirichlet character $(D/\cdot)$ by the ideal norm, by quadratic reciprocity. Thus the primitive degree-one Hecke value has precisely the rational quadratic twist $L$-function. On these progressions $r/2$ is divisible by six, so the full old scalar-five projector permits this character. In particular, at the old ramified CM prime the projective class $-1$ has trivial character.

For $q\in\mathcal P_+$, the [published rank-zero converse of Burungale–Tian, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01) applies at the prime two to $E^{(q)}$: equation (3) implies $L(E^{(q)},1)\ne0$. The original ordinary tame Katz square for the target at $i=r/2$ now has a nonzero central value, including its ramified local epsilon factor. The reference square is generically nonzero and may have a zero at this character. The anti-diagonal proof with both positive-weight ordinary Euler factors and the vanishing inner-ball error gives (1) exactly as in [the split angular transfer, (6) and the final section](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md). That part of the transfer needs only $i$ divisible by $(L,r)$ and the target central nonvanishing. The index-two condition in (1) is precisely that divisibility for $i=r/2$.

For $q\in\mathcal P_-$, **if** $L'(E^{(-q)},1)\ne0$, then likewise $v_{\mathfrak q}J_m(L)=0$ for every $m$ when $(q+1)/(L,q+1)$ is even. Here the tool is [the negative tame elliptic-unit specialization](../notes/2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md). To implement its positive-weight witness without changing the two-part of the allowed subgroup, multiply the lists by $c_0/(c_0,L)$ in place of $c_0$, so that the common stride is $\operatorname{lcm}(c_0,L)$. As $c_0=90\cdot89^{t_0}$ and $90\mid L$, this multiplier is odd, is a $q$-unit for all sufficiently large $q$, and the witness still applies at every resulting positive weight. Divisibility of $r/2$ by $(\operatorname{lcm}(c_0,L),r)$ is equivalent to the same divisibility by $(L,r)$ since only the two-part matters. The analytic implication here is conditional; the Selmer calculation (3) by itself is the unconditional conclusion for the negative twists in this proof. In either progression one can take $q\equiv\pm1\bmod 180$ and $L=r/2$, so the actual allowed tame subgroup has order exactly two.

## The average mass of a removed near-native window

Here is an exact way of inserting (1) into a common-stride comparison. Fix $90\mid k$, put $a=v_2(k)$, and use the genuine index-two window $q-1\mid 2kn$ but $q-1\nmid kn$. Then
$$
 \lim_{X\to\infty}\frac1{X\log X}\!
 \sum_{X<n\le2X}\ \sum_{\substack{q\in\mathcal P_+,\,q\le X\\
                         q-1\mid2kn,\ q-1\nmid kn}}\log q
       =\frac{1}{8}\sum_{d\mid k}
                 \frac{\varphi(d)}{\varphi(\operatorname{lcm}(12,2^{a+1},d))}
       =\frac{c(k)}{8(a+1)},                                        \tag{4}
$$
where $c(k)=\sum_{d\mid k}\varphi(d)/\varphi(\operatorname{lcm}(3,d))$ is the coefficient for split primes in the [native average](../notes/2026-12-10-averaging-the-stride-of-the-original-hankel-numerator-ideal-over-ordinary-primes.md). Every term counted in (4) has zero valuation on every original numerator ideal $J_m(kn)$.

Indeed $e_q=(q-1)/(q-1,k)$. The window has positive multiplicity precisely when $e_q$ is even, or $q\equiv1\bmod 2^{a+1}$. The difference of the two interval counts, for multiples of $e_q/2$ and of $e_q$, equals $X/e_q+O(1)$ uniformly. After division by $X$ the total weighted floor error over $q\le X$ is $O(1)$. Expand $(k,q-1)=\sum_{d\mid(k,q-1)}\varphi(d)$. For each fixed $d$ the joint congruence is $q\equiv1\bmod\operatorname{lcm}(12,2^{a+1},d)$, in which the relative Frobenius fraction is $1/8$. The prime number theorem in the fixed compositum and partial summation give the first equality of (4). For the second, the odd-prime factors in this divisor sum are precisely those of $c(k)$. At two, the old sum contributes $a+1$, while the replacement factor is $\sum_{j=0}^a\varphi(2^j)/\varphi(2^{a+1})=1$, since $a\ge1$. This proves (4), including all powers of two in $n$. For instance $k=90M$ with $(M,30)=1$ gives $c(k)/16$.

The window in (4) is disjoint from the native window $q-1\mid kn$. It quantifies a set that can be deleted in estimating nonnative support. It gives no subtraction from the native lower bound, and it does not supply a uniform upper bound for the remaining primes or an infinite set of finite usual primary groups of the fixed curve.


## 补证：Cassels–Tate for both surviving classes on the order-three Frobenius locus

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-cassels-tate-pairing-on-the-order-three-frobenius-classes-of-the-coefficient-225-curve.md)。以下保留全部证明正文。

# The Cassels–Tate pairing for prime twists on the order-three Frobenius classes of the coefficient-225 curve

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and fix the rational points $P=(-6,3)$ and $Q=(6,21)$. There is a Chebotarev set $\mathcal P_{\rm CT}$ of rational primes of density $1/12$ with
$$
 q\equiv1\bmod 12,\qquad
 L(E^{(q)},1)\ne0,\qquad
 \Sha(E^{(q)}/\mathbf Q)[2^\infty]\simeq(\mathbf Z/2)^2.             \tag{1}
$$
Here $E^{(q)}$ is the quadratic twist. Both of the mod-two Kummer classes of $P,Q$ survive as Selmer classes on these twists. Their Cassels–Tate pairing is $1/2$. The set is disjoint from the set $\mathcal P_+$ of the [quadratic genus calculation](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md), where the mod-two Selmer group of the twist was zero.

Together these two sets have relative density $11/24$ in **every fixed invertible arithmetic progression contained in $q\equiv1\bmod 12$**. For the numerator ideal $J_m(L)$ of the original Hermite ratios of $E$ and $E_{5625}$, outside the finite exceptions of the ordinary comparison, one has
$$
 \begin{split}
 q\in\mathcal P_+\cup\mathcal P_{\rm CT},\quad 90\mid L,\quad
  (q-1)/(q-1,L)\ \text{even}
   \quad\Longrightarrow\quad
        v_{\mathfrak q}J_m(L)=0\quad(\mathfrak q\mid q,\ m\ge1).
 \end{split}                                                        \tag{2}
$$
In particular the test retains primes where the only available nontrivial tame character is quadratic. We give the governing group, its central sign and the dependence on the old local squareclasses.

## The governing extension for the two original points

Put $V=E[2]$. Write the Weil pairing $e:V\times V\to\mathbf F_2$ additively. Choose halves of the two points, giving cocycles $a,b:G_{\mathbf Q}\to V$. In the field $M=\mathbf Q(V,2^{-1}P,2^{-1}Q)$ their joint image is
$$
                   (a,b,\rho)(G_{\mathbf Q})=V^2\rtimes S_3,
$$
with the standard action on $V$. Moreover $a,b$ are an $\mathbf F_2$-basis of $\operatorname{Sel}_2(E/\mathbf Q)$; both come from rational points. The full two-descent and the joint field are proved for these exact points in the [fixed two-descent and the full joint field](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md), using the [original PARI certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48509495992/job/149023806618).

The class of $a\cup_e b$ in $H^2(\mathbf Q,\mu_2)$ is zero. Its restriction at every place is zero by isotropy of the local Kummer image, and the Brauer group of $\mathbf Q$ embeds in the sum of the local Brauer groups. Choose a continuous normalized cochain $\gamma:G_{\mathbf Q}\to\mathbf F_2$ with $d\gamma=a\cup_e b$. Define a group $\widetilde G$ by
$$
 (v,w,t,g)(v',w',t',g')=
  (v+gv',w+gw',t+t'+e(v,gw'),gg'),
 \qquad v,w\in V,\quad t\in\mathbf F_2,\quad g\in S_3 .              \tag{3}
$$
The cocycle identity shows that $(a,b,\gamma,\rho)$ is a homomorphism into this group. Its image projects onto $V^2\rtimes S_3$. Choose $v,w$ with $e(v,w)=1$ and any lifts in the image of $(v,0,1_{S_3})$ and $(0,w,1_{S_3})$. Their commutator is the nontrivial central kernel element $z=(0,0,1,1_{S_3})$. Thus the image is **all** of $\widetilde G$, of order 192. Write $\widetilde M$ for the fixed field of the kernel. The central kernel is in the derived group, so abelianization agrees with that of $V^2\rtimes S_3$. Both copies of $V$ have zero coinvariants, giving
$$
       \operatorname{Gal}(\widetilde M/\mathbf Q)^{\rm ab}=C_2,
               \qquad \widetilde M\cap\mathbf Q^{\rm ab}=K.           \tag{4}
$$

We can choose $\gamma$ so that $\widetilde M$ is unramified outside $2,3,5$. Indeed $M$ already has this property by good reduction and the étaleness of the halves of the two integral sections at every good odd prime. At each odd prime $\ell\nmid30$ at which the lift ramifies, inertia maps into the central kernel in (3). Its quadratic inertia character is the unique nonzero quadratic character of tame inertia. Add to $\gamma$ the global quadratic character of the product of all such $\ell$. Its inertia restriction agrees at every one of them, it is unramified at all other odd primes outside $30$, and it has zero coboundary. This changes the lift but preserves (3) and (4). We use this choice below.

For $\sigma=(v,w,t,g)\in\widetilde G$ with $g$ a three-cycle, put
$$
             \epsilon(\sigma)=t+e((g-1)^{-1}v,w)\in\mathbf F_2.
                                                                         \tag{5}
$$
It is a class function on these elements, as follows either from (3) by conjugation or from Morgan's Frobenius formula. The two central lifts of each element with linear part $g$ have opposite values.

## The pairing and the old local corrections

Write $D=q$ for a prime $q\equiv1\bmod12$, outside the fixed bad set, and take the quadratic character $\chi_q$ of $\mathbf Q(\sqrt q)$. On $V$ it changes none of the underlying Galois action. At the real place it is trivial. At $3,5$ one has $H^1(\mathbf Q_\ell,V)=0$. At $2$ the twist is split or unramified quadratic, with unchanged local mod-two Kummer image on this particular curve. The verification uses the surjectivity of the unramified norm on the type IV model and its formal group, as detailed in the [quadratic genus calculation](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md). Every other place away from $q$ has the common unramified condition. If $g=\rho(\operatorname{Fr}_q)$ is a three-cycle then $H^1(\mathbf Q_q,V)=0$, by local duality and the Euler characteristic since $V^g=0$. Thus the full twisted Selmer group is the very same two-dimensional subspace with basis $a,b$.

First assume $q\equiv1\bmod120$, so $\chi_q$ is trivial over $\mathbf Q_2,\mathbf Q_3,\mathbf Q_5$ and $\mathbf R$. Proposition 3.3 of [Morgan, *Hasse principle for Kummer varieties in the case of generic 2-torsion*](https://doi.org/10.1112/plms.70066) applies to this *single ramified prime*. In his notation the local primitive of $a$ at $q$ is the unique $(g-1)^{-1}a(\operatorname{Fr}_q)\in V$. Since the untwisted pairing of $a,b$ is zero, the formula yields
$$
       \operatorname{bit}(\operatorname{CTP}_{\chi_q}(a,b))
            =\epsilon(\operatorname{Fr}_q)\quad\text{in }\mathbf F_2. \tag{6}
$$
Here $\operatorname{bit}$ is the isomorphism identifying $\tfrac12\mathbf Z/\mathbf Z$ with $\mathbf F_2$.

For the other old squareclasses we need the local formula **before** setting the old terms to zero. We explain its use to retain all progressions. In the proof of [Morgan, Proposition 3.3, equation (3.6)](https://arxiv.org/pdf/2309.02374#page=11), the sum of the two pairings on their common Selmer classes is computed on the quadratic induction extension of $V$ by $V$. The middle module is the induced module from the kernel of $\chi_q$, the inclusion $i$ is diagonal, and the quotient map is the sum. With the fixed cocycles above, take the global lift $f$ given by $f(s)=1\otimes a(s)$ in the model $\mathbf F_2[\mathbf Z/2]\otimes V$ with group action on the first factor through $\chi_q$. At a place $v$ the local term is the invariant of
$$
       i^{-1}(f_v-\phi_v)\cup_e b_v-\chi_{q,v}\cup\gamma_v .         \tag{7}
$$
Here $\chi_{q,v}$ is written additively and $\phi_v$ is any local cocycle in the induced local Kummer condition mapping to $a_v$. The local choices exist since $a$ lies in the intersection of the two Selmer groups. Formula (7) is the cochain construction for the sum of the untwisted and twisted Cassels–Tate pairings; this construction on their intersection is also proved in [Morgan–Smith, *Field change for the Cassels–Tate pairing*, §8.2](https://doi.org/10.1007/s40993-024-00545-2). The proof expresses the local data through the quadratic étale algebra over $\mathbf Q_v$ and the fixed $E,a,b,\gamma$. In particular two identical quadratic characters of $G_{\mathbf Q_v}$ give the same local term by taking identical $\phi_v$. At good unramified places the entire cocycle is unramified and has invariant zero. At $q$ the proof gives exactly (5). The remaining local terms at $2,3,5,\infty$ are fixed on each invertible residue class $c\bmod 120$ contained in $1\bmod12$: that congruence fixes the squareclass of the unit $q$ in each local field. Accordingly there are fixed bits $\kappa_c$ with $\kappa_1=0$ such that
$$
      \operatorname{bit}(\operatorname{CTP}_{\chi_q}(a,b))
            =\epsilon(\operatorname{Fr}_q)+\kappa_c
        \qquad(q\equiv c\bmod120,\ \rho(\operatorname{Fr}_q)
                                     \text{ a three-cycle}).         \tag{8}
$$
No evaluation of the remaining bits is required to count the primes. Equivalently each bit is given directly by the sum of the four fixed terms (7).

Define $\mathcal P_{\rm CT}$ by requiring that the right side of (8) be one. Since the pairing on an elliptic curve is alternating, its matrix on the common two-dimensional Selmer group is then nonsingular. The kernel of the pairing on $\operatorname{Sel}_2$ is the image of $\operatorname{Sel}_4$. In particular the Mordell–Weil rank is zero and the $2^\infty$-Selmer corank is zero. To see also the stated finite group, $E^{(q)}(\mathbf Q)[2]=0$ as on the untwisted curve, so its finite rational Mordell–Weil group contributes nothing modulo two. Hence $\Sha[2]$ has dimension two. An element of order four in $\Sha$ would have nonzero double in the kernel of its pairing with all of $\Sha[2]$, by bilinearity. This proves the group in (1). The [published rank-zero two-adic converse for CM curves, Burungale–Tian, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01) now gives $L(E^{(q)},1)\ne0$. The nonzero $2$-primary subgroup of this twist occurs at the descent prime $2$.

## Counting on the original strides

In any fixed invertible progression contained in $1\bmod12$, first intersect with the residue classes modulo $120$. In every compatible resulting class the Frobenius on $K$ is trivial, and (4) gives the uniform Chebotarev distribution on the entire inverse image of $A_3$ in $\widetilde G$. The two order-three linear parts have combined fraction $2/3$. For every choice of the two translations the two central lifts are equally frequent, and exactly one satisfies (8). Thus the relative density of $\mathcal P_{\rm CT}$ is $1/3$ on each progression, and the absolute density is $1/12$. The earlier $\mathcal P_+$ asks for identity linear part and two independent translations, of relative density $(1/3)(6/16)=1/8$ there. This proves the claimed relative $11/24$, or absolute $11/96$ for the union.

At $q\equiv1\bmod12$ the quadratic character on $\mu_{q-1}$ under the split CM marking is $\theta_{(q-1)/2}$. For a local pair $(x_1,x_2)$ it is the quadratic symbol of $x_1/x_2$, equal to that of the norm $x_1x_2$. Globally it is therefore the quadratic twist in (1), with its full primitive conductor and the original old CM character. On both sets it has nonzero central value. The [split angular transfer, (6) and its final section](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) applies at this index whenever $(L,q-1)\mid(q-1)/2$, giving (2) on the original ideals, including the two ordinary Euler factors and the separate inner contribution.

In particular for fixed $90\mid k$, $a=v_2(k)$ and $c(k)=\sum_{d\mid k}\varphi(d)/\varphi(\operatorname{lcm}(3,d))$, the exact index-two window of excluded primes has total logarithmic weight
$$
 \lim_{X\to\infty}\frac1{X\log X}
 \sum_{X<n\le2X}\ \sum_{\substack{q\le X,\ q\in\mathcal P_+\cup\mathcal P_{\rm CT}\\
                              q-1\mid2kn,\ q-1\nmid kn}}\log q
            =\frac{11\,c(k)}{24(a+1)}.                                \tag{9}
$$
Indeed the prime occurs for $X/e_q+O(1)$ indices when $e_q=(q-1)/(k,q-1)$ is even and for none otherwise. The total floor error divided by $X$ is $O(1)$. Expand the gcd into the divisor sum of $\varphi(d)$ and work in each fixed progression $1\bmod\operatorname{lcm}(12,2^{a+1},d)$. Weighting $\log q/(q-1)$ gives the density there times $\log X+o(\log X)$ by partial summation. The divisor sum over its 2-part yields $1$ in place of the factor $a+1$ in $c(k)$, exactly as in the [index-two window formula](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md). This proves (9). The window consists of nonnative primes, so its removal improves the available support estimate. The capacities of the remaining primes, including the native primes with $q-1\mid kn$, still have to be controlled to deduce an infinite-prime assertion about $E$ itself.
