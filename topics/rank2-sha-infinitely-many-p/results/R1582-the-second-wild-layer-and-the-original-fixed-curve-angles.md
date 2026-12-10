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
