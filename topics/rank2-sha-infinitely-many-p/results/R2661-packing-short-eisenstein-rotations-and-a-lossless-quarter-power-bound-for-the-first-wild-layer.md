# R2661 — Packing short Eisenstein rotations and a lossless quarter-power bound for the first wild layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-packing-short-eisenstein-rotations-and-a-lossless-quarter-power-bound-for-the-first-wild-layer.md)。以下保留全部证明正文。

# Packing short Eisenstein rotations and a lossless quarter-power bound for the first wild layer

Let $K=\mathbf Q(\sqrt{-3})$, $p>5$ split, $\rho$ a generator of one prime square over $p$, and $\Delta$ the Teichmüller group modulo $p^2$. Take primitive directions $v$ represented by $V\in\mathcal O_K$ with $(V,\bar V)=1$, up to units, excluding both primes over $p$. Put $H(v)=|V|$ and use the angular map
$$
       \alpha(v)=\bar V/V\bmod\rho\quad\bmod\Delta .
$$
The directions form a free abelian group under primitive multiplication, with one signed exponent at each pair of split primes. In these coordinates $\log H$ is the weighted $\ell^1$ norm with weights $\frac12\log\ell$. Set
$$
      m=\#\{v:\alpha(v)=1,\ H(v)\le p^{1/40}\},\qquad
      L=m^{-1/4+\epsilon}+(\log p)^{-A}.
$$
Here $A>0$ and $0<\epsilon<1/4$ are arbitrary fixed constants. For every fixed $c>0$ we prove, uniformly in the angular coset $a$,
$$
        \sum_{\alpha(v)=a} H(v)^{-1}\exp(-c H(v)^2/p^2)
                      \ll_{A,\epsilon,c} p^{1/4}L .                  \tag{1}
$$
In particular the bound is $O_c(p^{1/4})$ without any hypothesis. Every fixed nonidentity direction that is tame at $p^2$ gives $m\gg\log p$ there, by taking powers.

On the original ordinary branch of $E_{225}$ this gives, if the pure first wild orbit is nonzero,
$$
    \lambda_p\ \le\ (p-1)\left(\frac58+\frac{\log L}{2\log p}
                                            +O_{A,\epsilon}(1/\log p)\right).
                                                                    \tag{2}
$$
For the integer and exterior class test of [the original Robert derivative](../notes/2026-12-12-an-exterior-independent-robert-derivative-and-a-polynomial-threshold-for-deciding-the-original-first-wild-orbit.md) it gives
$$
              |N_p|^{1/(2(p-1))}\ll_{A,\epsilon}p^{5/4}L .            \tag{3}
$$
Thus one may use a fixed constant times $p^{5/4}$ in the primitive-root exterior threshold, with the indicated improvement when short tame directions occur.

## Two preliminary counts

Write $M_a(H)$ for the number of directions in $H/2<H(v)\le H$ in coset $a$. A single full residue class modulo $\rho$, up to fixed unit choices, has $O(1+X^2/p^2)$ directions of height $\le X$. Indeed two distinct slopes have nonzero imaginary determinant divisible by $\rho$ and $\bar\rho$, so their angular separation modulo sign is $\gg p^2/X^2$. A coset has $O(p)$ such classes. As in [the multiplicative correlation estimate](../notes/2026-12-12-multiplicative-correlations-on-the-original-ordinary-ray-and-a-global-upper-bound-for-its-trivial-tame-weierstrass-degree.md), orienting the split primes and taking $k$-fold products gives
$$
             M_a(H)\ll_k p^{o(1)}(p^{1/k}+H^2p^{-1/k})
                                                   \quad(H\le p).    \tag{4}
$$
This works for a translate since the products use $a^k$. It implies a fixed power saving over $p^{1/4}$ in the dyadic sum of $M_a(H)/H$ below $p^{0.74}$. Indeed for $x=\log H/\log p$ in $[0.1,0.74]$ choose the nearest reciprocal integer $1/k$; the distance is at most $0.24$, and below this range use $M_a(H)\ll H^2$. Above $p^{0.76}$ the full residue count with the exponential gives the same saving.

Uniformly for $p^{0.61}\le H\le p^{0.77}$ we will also use
$$
             M_a(H)\ll (H^2/\sqrt p)(\log p)^{C_0}.                  \tag{5}
$$
To see this, orient the split primes independently and retain a direction only when all its factors have the prescribed orientations. Weight retained directions by $2^{\omega(NV)}$, so some orientation has total weight at least $M_a(H)$. The products of two retained directions are primitive, with multiplicity including weights bounded by $\tau(NZ)^3$ for a product $Z$. For $n\le p^4$ one has
$$
      \tau(n)^3\ll\sum_{\substack{d\mid n\\d\le p^{0.05}}}\tau(d)^{C}
$$
for a fixed $C$: discard the bounded number of prime factors above $p^{0.025}$ counting repetitions, then group the others greedily into a bounded number of blocks of size at most $p^{0.05}$ and take a block of maximal divisor count. Divisibility $d\mid NZ$ selects at most $2^{\omega(d)}$ ideal divisors of norm $d$ by primitivity. Dividing by a chosen generator leaves a translated coset and the height bound $H^2/\sqrt d$. Its count is $O(H^4/(pd))$ by the full residue bound. The sum of $2^{\omega(d)}\tau(d)^C/d$ is bounded by a fixed logarithmic power by Euler products. This proves (5), also for a fixed enlargement of either dyadic endpoint within the indicated bounds.

## Counting products with no logarithmic loss in the multiplicity

Suppose now $p^{0.74}\le H\le p^{0.76}$. We claim
$$
                     M_a(H)^2\ll m H^4/p+p^{1.99}.                  \tag{6}
$$
In a pair $V,W$ write $VW=gZ$ with $g$ a positive rational integer and $Z$ primitive. Pairs with $g>p^{0.04}$ are negligible. For fixed $V$, $g\mid NV$, and $W$ must contain the conjugate of the specified ideal part of $V$ of norm $g$. There are $p^{o(1)}$ possibilities for $g$. By (4) with $k=2$ the number of such $W$ for each is $\ll p^{o(1)}(\sqrt p+H^2/(g\sqrt p))$. Here the proof of (4) works for a disk as well. There are $O(p)$ first entries, so these pairs contribute $\ll p^{1.98+o(1)}$.

Fix $g\le p^{0.04}$ and put $X=H^2/g$, so $X\ge p^{1.44}$. First allocate the factors of $g$ in the ideal product. At split primes dividing $g$ the two factors $V,W$ have opposite orientations, and the surplus in $Z$ is forced once the orientations are given. This costs at most $2^{\omega(g)}$ choices. For any $y\ge1$ such that
$$
         (NZ)_{\le y}:=\prod_{\ell\le y}\ell^{v_\ell(NZ)}\le p^{1/40},
$$
allocate all factors of $Z$ above $y$; there are at most $\tau((NZ)_{>y})$ choices, using the ordinary divisor count. After these choices any two possible first directions differ by a direction of height at most $p^{1/40}$ in the kernel of $\alpha$. In fact the ratio is supported on the small factors and the difference in their exponents is bounded by their total available exponents. Thus there are at most $m$ possibilities. This bound uses the tame condition on **both** candidate first entries.

It remains to show that one can choose the cutoffs individually with
$$
       \sum_{\substack{\alpha(z)=a^2\\H(z)\le X}}
                \tau((NZ)_{>y(z)})\ll X^2/p .                 \tag{7}
$$
Use $y=p^{1/u}$ for successive dyadic $u\ge128$ and stop at the first qualifying cutoff. The weight is at most $2^{4u}$ since $NZ\le p^4$. For the first cutoff this is an absolute constant. At a later cutoff the smooth part for $Y=p^{2/u}$ exceeded $p^{1/40}$, so there exists a divisor $d$ supported on primes $\le Y$ with $p^{1/40}<d\le p^{1/20}$, by multiplying successive factors, repetitions allowed. We need only consider previous $Y\ge2$. Put $\beta=\min(1/3,(\log u)/(4\log Y))$ and define the nonnegative multiplicative function $h_\beta$ by $\sum_{e\mid d}h_\beta(e)=d^\beta$. The number of such directions is at most
$$
 \begin{split}
 &p^{-\beta/40}\sum_{\substack{e\le p^{1/20}\\P^+(e)\le Y}}
             h_\beta(e)\#\{z:\alpha(z)=a^2,\ H(z)\le X,\ e\mid NZ\}\\
 &\qquad\ll (X^2/p)\exp(-\min(\log p/120,u\log u/320))
      \prod_{\ell\le Y}\left(1+2\sum_{k\ge1}
                              h_\beta(\ell^k)/\ell^k\right).
 \end{split}                                                       \tag{8}
$$
The first inequality uses just the divisors of the selected $d$ and the second the same ideal division as in (5).
The logarithm of the product in (8) is $O(1+u^{1/4}\log u)$: the terms $k\ge2$ are summable by $\beta\le1/3$, and $\ell^\beta-1\le\beta\ell^\beta\log\ell$ together with $\sum_{\ell\le Y}(\log\ell)/\ell\ll\log Y$ handles $k=1$. If the minimum in (8) uses $u\log u/320$, this is summable over the cutoffs even after multiplication by $2^{4u}$. In the other case use $\tau((NZ)_{>y})\le p^{o(1)}$ and $u\ll\log p$ since $Y\ge2$. The resulting power saving allows summation over all the remaining cutoffs. This proves (7). Summing the product count with $\sum_g 2^{\omega(g)}/g^2<\infty$ gives (6).

## Packing the short kernel against a dense shell

Fix any large constant $B$. Fix also $D>0$. In the range $p^{0.74}\le H\le p^{3/4}(\log p)^D$ put $\sigma=M_a(H)/p$. If $\sigma\ge(\log p)^{-B}$ we prove
$$
                         m\ll_{B,D,\eta}\sigma^{-1-\eta}               \tag{9}
$$
for every fixed $\eta>0$. Let $\mathcal V$ be the directions counted by this shell. Multiply $\mathcal V$ by directions in the short kernel defining $m$. All outputs have height at most $p^{0.785}$ and stay in coset $a$, so their union has size $O(p)$ by the full residue count.

For a ratio $r$ of two shifts, write $R=H(r)\le p^{0.05}$. Their intersection size is bounded by the number of $v\in\mathcal V$ with $rv\in\mathcal V$. Writing $U$ for the representative of $r$, removal of the rational common factor $d$ from $UV$ divides the product height $RH(v)$ by $d$, so $d\ge R/2$ and $d\mid NU$. For each $d$, a specified ideal of norm $d$ divides $V$ in the opposite orientations to $U$. Dividing it out puts $V$ in a translated coset at scale $H/\sqrt d$. Applying (5) gives
$$
        |\mathcal V\cap r\mathcal V|
                  \ll \frac{H^2}{\sqrt p}(\log p)^{C_0}
                                          \frac{\tau(NU)}{R}.       \tag{10}
$$
Above $p^{3/4}(\log p)^D$ the trivial full residue bound with the exponential cutoff already sums to $O(p^{1/4}(\log p)^{-D})$.

Take $R_0=(\log p)^E$ with $E$ sufficiently large in terms of $B,D,C_0$. As $\tau(NU)\ll R^{1/2}$, intersection sizes for $R\ge R_0$ are $O(p(\log p)^{-2B-2})$. For any family of $n$ shifts pairwise separated in this sense, Cauchy on their union gives
$$
             (n\sigma p)^2\ll p(n\sigma p+n^2 p(\log p)^{-2B-2}).
$$
Thus $n\ll1/\sigma$. A maximal such family covers the short kernel by ratio balls of height at most $R_0$.

To bound a ball, let $d$ be the rational dimension spanned by all kernel directions of height $\le R_0$ in signed exponent coordinates. If $d$ were at least a fixed integer $d_0>B+2$, choose $d_0$ independent such directions. Take their products with each exponent a multiple of $k=\lceil 2\log R_0\rceil+1$ in $[0,(\log p)/(40d_0\log R_0)]$. They lie in the short kernel and are separated since a nonidentity direction has height at least $\sqrt7$ and heights exponentiate under powers. This would give $(\log p)^{d_0-o(1)}$ separated shifts, impossible. Thus $d<d_0$. Projection onto some $d$ coordinates is injective, so the ball contains at most $O_B((1+\log R_0)^{d_0})$ kernel elements. If $d>0$, the same construction on one direction already gives $1/\sigma\gg(\log p)^{1-o(1)}$. Hence the ball size is $O_{B,D,\eta}(\sigma^{-\eta})$ also in this case. Multiplying by the covering number proves (9) in the required range.

## Dyadic summation and consequences

Put $z=H/p^{3/4}$ in the critical range. For shells with $\sigma<(\log p)^{-B}$ use
$$
        \sigma\ll\min((\log p)^{-B},z^2(\log p)^{C_0})
$$
by (5). Summing $\sigma/z$ over them gives $O((\log p)^{(C_0-B)/2})$ by the two geometric series. Choose $D>A$ and $B>C_0+2A$. For the remaining shells below the upper cutoff, (6) and (9) give
$$
        \sigma\ll \min(m^{-1/(1+\eta)},\sqrt m\,z^2)+p^{-0.005}.
$$
The final error can be absorbed into the second argument for shells considered here since $\sigma\ge(\log p)^{-B}$: in (6) the term $p^{1.99}$ is then smaller than half the left side. The dyadic sum of $\sigma/z$ is
$$
                  \ll m^{1/4-1/(2(1+\eta))}.
$$
Choosing $\eta$ sufficiently small in terms of $\epsilon$, and including the exterior ranges from (4), proves (1).

In the multiplicative correlation estimate, the short vector for each tame residue with $H_t<p/3$ gives a direction in the kernel of height $\le H_t$ with bounded repetitions by the six unit choices. Thus the sum in its (6) at $h=2$ is $O(p^{1/4}L)$, the other errors being bounded. Its Parseval bound (9) becomes $O(p^{2+1/4}L)$ and its product formula yields (2). In the exterior derivative estimate, the first moment of the positive central values is $O(1+p^{1/4}L)$ by (1) and the bounded non-tame contribution there. Geometric averaging proves (3). In particular the original first-layer estimate now has an absolute constant at the quarter power even when there is no short nonidentity tame angle. This does not yet give nonvanishing of that layer or of the unshifted derivative for infinitely many study primes.
