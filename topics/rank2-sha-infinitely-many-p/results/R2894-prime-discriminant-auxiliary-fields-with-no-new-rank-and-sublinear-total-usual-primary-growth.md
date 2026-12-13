# R2894 — Prime-discriminant auxiliary fields with no new rank and sublinear total usual primary growth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-prime-discriminant-auxiliary-fields-with-no-new-rank-and-sublinear-total-usual-primary-growth.md)。以下保留全部证明正文。

# Prime-discriminant auxiliary fields with no new rank and sublinear total usual primary growth

Let $E:y^2=x^3+5x^2-12x$ be the fixed non-CM rank-two curve of R2854. Write $\log_j$ for the $j$-fold iterated natural logarithm. There are unbounded $Y$ and prime discriminants $D=-d$, $d$ an odd prime, with the following simultaneous properties:
$$
 \left(\frac Dq\right)=-1\quad(q\le Y,\ q\text{ prime}),\qquad
 \log d\ll Y/\log_3Y,\qquad H=\mathbf Q(\sqrt D).                      \tag{1}
$$
The symbol at $2$ is Kronecker. For every one of these discriminants,
$$
 \dim_{\mathbf F_2}\mathrm{Sel}_2(E^D/\mathbf Q)=1,\quad
 \operatorname{rank} E^D(\mathbf Q)=0,\quad
 L(E^D,1)\ne0,\quad \Sha(E^D/\mathbf Q)\text{ is finite}.             \tag{2}
$$
In particular $E(H)$ has rank exactly two, and for every odd $p$ restriction preserves the entire divisible corank of the usual $p$-primary group.

Set $\mathcal P_Y=\{p:Y/2+3\sqrt Y\le p\le Y,\ p\text{ prime}\}$. Quantitatively,
$$
 \log h(H)+
 \sum_{p\in\mathcal P_Y}
  \log\left|\operatorname{coker}\bigl(\Sha(E/\mathbf Q)[p^\infty]
                   \longrightarrow\Sha(E/H)[p^\infty]\bigr)\right|
       \ll_E \log d \ll Y/\log_3Y.                                     \tag{3}
$$
The restriction maps are injective. One auxiliary field serves all study primes and depths and ramifies at only one rational prime. Except for $O_E(Y/(\log Y\log_3Y))$ study primes, restriction in (3) is an isomorphism on the **whole usual primary group** and the sign-center obstruction of R2890 vanishes at every depth. For these primes the joint ordinary class quotient of R2890 tests the full rational strict group, every prime through $Y$ splits in the associated relative class extension, and quadratic base change contributes no extra primary classes.

For every sufficiently large $Y$ one can still achieve R2890 with an odd discriminant $D=-d$, $\omega(d)\le2$, all $q\le Y$ inert, and $\log d=o(Y)$. In this version $\operatorname{rank}E^D(\mathbf Q)\le2$ and $\operatorname{rank}E(H)\le4$.

## Primes along an unbounded sequence

We use the proof of Lau and Wu, *On the least quadratic non-residue*, Proposition 5.1, with changed signs. Their printed proposition imposes positive symbols. Write $P_Y=\prod_{q\le Y}q$. For odd primes $d>Y$ request $(\frac{-1}{d})=-1$, $(\frac2d)=-1$ and $(\frac{-d}{q})=-1$ at every odd $q\le Y$. The first two conditions give $d\equiv3\bmod8$. Using $\chi_{q'}(d)=(\frac dq)$ for $q'=(-1)^{(q-1)/2}q$ gives targets $-(\frac{-1}q)$ for the latter characters. The indicator is the product, divided by $2^{\pi(Y)+1}$, of $1+\epsilon_j\chi_j(d)$ for the same independent characters $\chi_4,\chi_8,\chi_{q'}$ as in their (4.2)–(5.5). There are two independent characters at $2$ and one ramified at each odd $q$. The sole principal term is the empty product with coefficient $+1$.

In their (5.5) and (5.6) the nonprincipal prime sums $S_x(m),S_x(4m)$ acquire coefficients of absolute value one. The weight used to extend the prime interval is positive and the indicator product remains bounded by $2^{\pi(Y)+1}$. In (5.7)–(5.10) all nonprincipal zeros are estimated in absolute value over the same two products of Dirichlet $L$-functions. Their Lemma 4.2 gives a sequence with no exceptional zero in (4.5) for either product. Proposition 5.1's lower bound for the count of primes in $(\sqrt x,x\log x]$ thus remains valid on that sequence for our pattern. Take $Y=\delta(\log x)\log_3 x$ with fixed sufficiently small $\delta>0$, in the range of their (5.1). For each resulting $x$ there is a prime $d$ satisfying (1). In particular $\log d\ll Y/\log_3Y$. The use of a subsequence retains the possible exceptional real zero. The discriminant $D=-d$ is fundamental.

## At most two discriminant factors in every interval

Fix $0<\epsilon<1$, put $X=\exp(\epsilon Y)$, and let $\mathcal A$ be the $d\le X$ with the prescribed symbols, $d\equiv3\bmod8$, coprime to $Q=\prod_{2<q\le Y}q$. For $k$ prime to $2Q$, count multiples of $k$ in $\mathcal A$ by substituting $d=kt$. This changes only the signs and the invertible residue modulo $8$. Put
$$
       A_0=\frac{X}{8\cdot2^{\omega(Q)}}\frac{\varphi(Q)}Q .
$$
When $k\le X^{9/10}$ the remaining interval has length $U=X/k\ge X^{1/10}$. The expansion of R2890 gives uniformly
$$
 \#\{d\in\mathcal A:k\mid d\}
 = A_0/k+O_\epsilon\bigl(\exp(o(Y))U^{1-c_\epsilon}\bigr)
$$
for fixed $c_\epsilon>0$. Indeed each resulting character sum of length $\le U^{1/2}$ is trivial to bound, and conductor $\le U^{1/4}$ is handled by periodicity. For larger conductors $M\le\exp(2Y)$ and length $\ge U^{1/2}$ take the fixed Graham–Ringrose exponent $\epsilon/40$, since $U^{1/2}\ge\exp(\epsilon Y/20)$. The prime divisors of $M$ are $\le Y$, giving its required smoothness. There are at most $3^{\omega(Q)}=\exp(o(Y))$ expanded terms, including the coprimality inversion. The principal counting error is absorbed. Summing the absolute remainders over squarefree $k\le X^{9/10}$ gives
$$
       O_\epsilon\bigl(\exp(o(Y)) X^{1-c_\epsilon/10}\bigr).
$$
At primes dividing $2Q$ the divisibility density is zero. The other local densities $1/\ell$ satisfy the upper dimension-one product condition uniformly by Mertens's theorem. Apply the lower linear sieve with level $X^{9/10}$ and sifting limit $X^{2/5}$. The logarithmic ratio $9/4>2$ gives a positive lower sieve function. The main term is $\gg A_0/\log X$ and dominates the remainder. The resulting $d$ has no prime factor $\le X^{2/5}$ and hence at most two factors with multiplicity. The residue $3\bmod8$ excludes squares. Minimizing the discriminant for each $Y$ gives $\log d=o(Y)$ since the argument works eventually for every fixed $\epsilon$. This proves the required arithmetic input for R2890 in every interval.

## Two-isogeny descent on the actual twists

Take any squarefree $d$ of either construction with $Y\ge73$. Put $w=\omega(d)\in\{1,2\}$ and $D=-d$, so that
$$
  D\equiv5\bmod8,\qquad (D/3)=(D/73)=-1,\qquad d\equiv1\bmod3 .
$$
The two curves in the pair have respective coefficients $(a,b)$ in $y^2=x(x^2+ax+b)$ equal to
$$
            (5D,-12D^2),\qquad (-10D,73D^2).
$$
The local connecting map for the isogeny into each curve is the $x$ squareclass, with values $1$ at the origin and $b$ at $(0,0)$. For a candidate squareclass $b_1$ the local quartic is
$$
       n^2=b_1 u^4+a u^2v^2+(b/b_1)v^4.                               \tag{4}
$$
A candidate has a squarefree representative supported at the prime divisors of $b$ and the sign: outside that support a negative $x$-valuation forces $3v(x)$ even and a positive one forces $v(x)$ even. The two initial spaces have dimensions at most $3+w$ and $1+w$. The second curve has only positive $x$-classes at the real place since $x^2-10Dx+73D^2$ has negative discriminant.

On the first curve $v_2(x)$ is even. Negative valuations already satisfy this, and at valuation at least three the quadratic factor has valuation two. If $x=2u$ with odd $2$-adic unit $u$, the square $y^2/4=u(2u^2+5Du-6D^2)$ would equal $5\bmod8$. The class of $(0,0)$ also has even valuation. This removes the independent factor $2$.

At $73$ all local $x$-classes of the first curve are squares. When $v_{73}(x)<0$ divide $y^2$ by $x^3$ and use the square principal unit. At positive valuation the other factor is a square unit since $(-12/73)=1$. At a unit $x$, reduction gives $y^2=x(x+5D/2)^2$. The singular residue $-5D/2$ is itself square: $(-5/2\,/\,73)=-1$ and $(D/73)=-1$. The class $b$ at $(0,0)$ is square as well. Thus $(b_1/73)=1$ is forced. Since $(d/73)=-1$ and $(2/73)=1$, this eliminates a second, independent dimension. The first isogeny-Selmer space now has dimension at most $w+1$.

On the second curve $b_1\equiv1\bmod4$ is necessary. Here $b=73D^2\equiv1\bmod16$ and $a=-10D\equiv14\bmod16$. If a positive odd $b_1$ is $3\bmod4$, then $b/b_1$ is also $3\bmod4$. Choose primitive $2$-adic $u,v$ in (4). For different parities the value is $3\bmod4$. If both are odd one obtains $b_1+b_1^{-1}+14\equiv12\bmod16$. Neither is a square. Since $d\equiv3\bmod4$, this genuine condition bounds the second isogeny-Selmer dimension by $w$.

There is always one further independent exclusion. If every prime factor of $d$ is $1\bmod3$, some factor $r$ is $3\bmod4$, hence $r\equiv7\bmod12$. Take the first candidate $b_1=-1$. At $r$, (4) gives $n^2=-u^4\bmod r$ when $r\nmid u$, impossible. When $r\mid u$, we have $r\nmid v$ and division by $r^2$ gives $(n/r)^2=12(D/r)^2v^4\bmod r$, again impossible since $(3/r)=-1$. The class $-1$ passed the previous two necessary tests on this side. If any prime divisor of $d$ is $2\bmod3$, there are exactly two and both have that residue since $d\equiv1\bmod3$. Neither may occur in a squarefree candidate on the second curve. Indeed at $r\mid b_1$ the right side of (4) is divisible by $r$, so $r\mid n$. Dividing by $r$ and reducing gives a binary quadratic in $u^2,v^2$ with nonsquare discriminant $-192(D/r)^2$ and nonzero outer coefficients. There is no nonzero projective solution. Thus only $1,73$ remain on this side, improving the previous dimension bound $w=2$ by at least one.

The isogeny-Selmer dimensions sum to at most $2w$. In the exact sequence for the usual two-Selmer group the source correction $E^{\prime D}(\mathbf Q)[\widehat\phi]/\phi E^D(\mathbf Q)[2]$ has dimension one: the quadratic factor of the first cubic has discriminant $73D^2$ and all its rational two-torsion is the isogeny kernel. Thus $\dim\mathrm{Sel}_2(E^D)\le2w-1$ and $\operatorname{rank} E^D(\mathbf Q)\le2w-2$. If $w=1$, the rational two-torsion accounts for the whole two-Selmer group. The twist has rank zero and $\Sha(E^D)[2]=0$, so the whole $2$-primary group vanishes. Theorem A of Burungale and Tian gives $L(E^D,1)\ne0$, and Gross–Zagier–Kolyvagin gives finiteness of the full usual group. This proves (2).

## Bounding the complete base-change cokernels

For odd $p$, prime-to-$p$ restriction and the two quadratic idempotents give the usual, locally trivial decomposition
$$
   \Sha(E/H)[p^\infty]\simeq
   \Sha(E/\mathbf Q)[p^\infty]\oplus\Sha(E^D/\mathbf Q)[p^\infty].
$$
There is the analogous decomposition of Mordell–Weil spaces after inverting $2$. To bound the second summands take the prime-discriminant sequence (1). Every sufficiently large $p\in\mathcal P_Y$ is a good prime for $E^D$ with surjective residual representation. The fixed $E[p]$ image is full for all large $p$. Restricting to the quadratic kernel of $\chi_D$ leaves a subgroup containing $\operatorname{SL}_2(\mathbf F_p)$, by perfection and the determinant abelianization. Twisting retains this subgroup and the full determinant. In particular rational $p$-torsion vanishes uniformly.

The integral rank-zero bound of Kato–Perrin-Riou–Schneider as stated in Stein and Wuthrich, Theorem 8.1, applies to each such $p$, including supersingular primes. Its allowed exceptional primes are $2$, primes of additive reduction, and primes with nonsurjective residual representation. The torsion factor is a unit and the Tamagawa factors integral, giving
$$
     v_p(\#\Sha(E^D/\mathbf Q))\le v_p(L(E^D,1)/\Omega_{E^D}).        \tag{5}
$$
There is one fixed positive integer $c_E$ such that $c_E L(E^D,1)/\Omega_{E^D}$ is a nonzero integer of absolute value $\ll_E d\log(2d)$. Indeed the odd modular-symbol formula for the fixed newform of $E$ expresses $\sqrt d\,L(E,\chi_D,1)$, divided by the absolute primitive imaginary period of $E$, up to fixed sign and powers of two, as a sum of at most $d$ normalized odd modular symbols at $a/d$. The symbols have a common fixed denominator: the relative modular-symbol lattice is finite rank, and each individual normalized edge has rational value by the modular parametrization and the torsion of cuspidal differences. Continued-fraction decomposition uses $O(\log(2d))$ unimodular edges, with finitely many $\Gamma_0(N)$ cosets for the fixed form. This gives the claimed bound on the sum. For the period comparison the original and twisted integral models are everywhere minimal, since their discriminants are $2^8 3^2 73$ and $2^8 3^2 73d^6$, with all valuations below $12$. The complex twist isomorphism scales the Néron differential by $\sqrt D$ and takes the real period line to the imaginary one. Component and primitive homology conventions change this formula by at most a fixed power of two.

Apply (5) over $\mathcal P_Y$ and use those prime parts of the one nonzero integer. Their logarithms add to at most $\log d+O_E(\log\log(3d))$. The quadratic class-number estimate gives $\log h(H)\le\tfrac12\log d+O(\log\log(3d))$, proving (3). Dividing by $\log(Y/2)$ gives the exceptional prime count. This controls the actual additional usual primary groups arising from the varying quadratic field. The size of the fixed rational summand in the displayed decomposition remains open.

- Y.-K. Lau and J. Wu, [On the least quadratic non-residue, Proposition 5.1, Lemmas 4.1–4.3 and formulas (5.4)–(5.10)](https://hkumath.hku.hk/~yklau/p/34.pdf).
- S. W. Graham and C. J. Ringrose, *Lower bounds for least quadratic nonresidues*, Progress in Mathematics 85 (1990), Theorem 5. H. Iwaniec, [Rosser's sieve](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf).
- A. Burungale and Y. Tian, [A rank-zero 2-converse to the Gross–Zagier and Kolyvagin theorem, Theorem A, version of 5 December 2026](https://arxiv.org/abs/2611.11566).
- W. Stein and C. Wuthrich, [Algorithms for the arithmetic of elliptic curves using Iwasawa theory, Theorem 8.1](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf).
- [R2886, prescribed splitting at the original depth](../notes/2026-12-13-a-quadratic-sign-center-for-prescribed-splitting-of-the-entire-usual-group-without-extra-marking-depth.md).
- [R2890, joint fields and the exact local splitting cost](../notes/2026-12-13-one-quadratic-field-and-one-joint-class-group-for-an-entire-prime-interval-with-sublinear-total-splitting-loss.md).
