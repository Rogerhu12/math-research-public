# R2626 — Eight ninths of growing cubic radical packets vanish at the actual study prime of a fixed rank-two Fermat curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-eight-ninths-of-growing-cubic-radical-packets-vanish-at-the-actual-study-prime-of-a-fixed-rank-two-fermat-curve.md)。以下保留全部证明正文。

# Eight ninths of growing cubic radical packets vanish at the actual study prime of a fixed rank-two Fermat curve

Put $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and let $E=C_{65}$, where
$$
 C_N:\ x^3+y^3=N,\qquad
 E_N:\ y^2=x^3-432N^2,\qquad E'_N:\ y^2=x^3+16N^2 .
$$
Here $C_N$ means the smooth projective cubic with origin at infinity, the middle model represents $C_N$, and the last model is its rational $3$-isogenous curve. The rank of $E(\mathbf Q)$ is two. A published pair of generators on the middle model at $N=65$ is $(129,567),(156,1404)$. [Everest, Ingram and Stevens, Table 2](https://doi.org/10.1112/S1461157000000024)

There is a set $\mathcal P$ of rational primes of natural density $1/81$ with the following property on a subset of full relative natural density. For each such $p$ one can choose distinct primes $q_1,\dots,q_t$ different from $p$, with $t=t(p)\longrightarrow\infty$ and $\prod_i q_i=p^{o(1)}$. For exponents $a_i,b\in\{0,1,2\}$ put
$$
 A=\sum_i a_i\bmod 3,\qquad N=65p^b\prod_i q_i^{a_i}.
$$
Simultaneously for every $(A,b)\ne(0,0)$,
$$
 \operatorname{Sel}_3(C_N/\mathbf Q)=0,\qquad L(C_N/\mathbf Q,1)\ne0,\qquad
 \operatorname{Sel}_{p^\infty}(C_N/K)=0.                                      \tag{1}
$$
All $8\cdot3^{t-1}$ of these twists have zero entire usual study-primary Selmer group over $\mathbf Q$ as well. Each carries an explicit weight-one character in the same wild division tower of the original curve with the old, prime-to-$p$ radicals adjoined. Its one-sided $p$-ray and unramified $p$-class group both vanish integrally at every wild level.

In particular one may take a single fixed $q$, then vary $p$ on a set of positive density. All eight nontrivial cubic twists in this two-dimensional character group satisfy (1). In the actual degree-eighteen field $M=K(\sqrt[3]q,\sqrt[3]p)$ there is no increase in the usual $p$-primary Selmer or Tate–Shafarevich group of $E$ over $K$. With $q$ chosen sufficiently far out one even has $E(M)=E(K)$. For the growing version write
$$
 M=K(\sqrt[3]{q_1},\ldots,\sqrt[3]{q_t},\sqrt[3]p),\qquad
 B=K(\sqrt[3]{q_i/q_1}:2\le i\le t).
$$
Then restriction gives
$$
 \operatorname{Sel}_{p^\infty}(E/B)\simeq\operatorname{Sel}_{p^\infty}(E/M),
 \qquad \Sha(E/B)[p^\infty]\simeq\Sha(E/M)[p^\infty].                       \tag{2}
$$
Here $[M:B]=9$ and $B$ is independent of the new $p$-radical. The same conclusions on $p$-primary groups hold on taking the fixed fields of complex conjugation in both fields.

## Choosing the directed cubic residue symbols

At each split prime $l$ choose one prime $\mathfrak l$ of $K$ above it and write $[u]_l\in\mathbf F_3$ for the logarithm to the base $\omega$ of the cubic residue symbol $(u/\mathfrak l)_3$. Fix a choice at $13$. We use the following simultaneous conditions. All marked primes are $1\bmod9$. The auxiliary primes $q_i$ satisfy
$$
 [q_i]_{13}=1,\quad [5]_{q_i}=1,\quad [13]_{q_i}=0,\qquad
 [q_j]_{q_i}=0 \quad(i\ne j).                                                   \tag{3}
$$
The study prime satisfies
$$
 [p]_{13}=1,\quad [5]_p=1,\quad [13]_p=1,\qquad
 [p]_{q_i}=0,\quad [q_i]_p=1.                                                   \tag{4}
$$
In particular both directions of the last pair have been specified and their unequal values are essential.

Here are the compatibility and density details. Write $l=\alpha\bar\alpha$ with primary generators in the Eisenstein integers, and take $\alpha$ above the chosen prime at $l$. At a new split prime $r=\rho\bar\rho$, cubic reciprocity and conjugation give
$$
 [l]_r=[\alpha]_r+[\bar\alpha]_r,\qquad
 [r]_l=[\alpha]_r-[\bar\alpha]_r.                                               \tag{5}
$$
A primary convention differing by signs gives the same symbols. The matrix has determinant $-2$ in $\mathbf F_3$. Prime classes $\alpha,\bar\alpha$ for all the previous split primes, the inert prime element $5$, and the unit $\omega$ are independent in $K^\times/K^{\times3}$, by their distinct valuations followed by the unit group. The condition $[\omega]_r=0$ is $r\equiv1\bmod9$ for $r$ of residue degree one. Applying Kummer theory and Chebotarev in the finite compositum of their cube-root extensions proves that an infinite sequence satisfying (3) exists, starting above any fixed finite set. It also proves that incidences for the two symbols of each fixed $q_i$ in (4) are independent, each prescribed pair having probability $1/9$ after the four base coordinates from $\omega,5,\alpha_{13},\bar\alpha_{13}$ are fixed. The base prime-ideal Frobenius has density $1/81$. Its underlying rational prime has a unique acceptable orientation because $[5]_p=1$ changes sign at the conjugate prime. Degree-two prime ideals have density zero. This proves the stated rational density for the set $\mathcal P$ defined by the base coordinates alone, and density $1/(81\cdot9^t)$ for (4) with a fixed list.

For the growing assertion take one infinite sequence (3). For any integer $j$ choose $m_j$ so that the probability of fewer than $j$ successes in $m_j$ independent trials of probability $1/9$ is $<2^{-j}$. The first $m_j$ fixed primes have that exact limiting distribution on $\mathcal P$. Choose increasing thresholds $X_j$ so large that for every $X\ge X_j$ the relative fraction up to $X$ with fewer than $j$ successes among those primes is $<2^{1-j}$ and their product is at most $X_j^{1/j}$. The thresholds can be increased to ensure the number of primes below $X_{j-1}$ is $o(\#\{p\in\mathcal P:p\le X_j\})$. In $[X_j,X_{j+1})$ retain primes with at least $j$ successes and use any $j$ of those primes. The lost fraction tends to zero: up to any $X$ in that interval, the loss from the current interval is at most $2^{1-j}$ of the full count, the preceding interval contributes at most $2^{2-j}$ of the count up to its endpoint, and earlier intervals have negligible count by the threshold choice. Thus $t\to\infty$ and the selected product is $p^{o(1)}$. This argument does not require uniformity in Chebotarev for growing conductors.

## A three-isogeny descent with two different residue directions

Write $\phi:E_N\to E'_N$ for the isogeny with kernel $\mu_3$ and $\hat\phi$ for its dual. In $H^1(\mathbf Q,\mu_3)=\mathbf Q^\times/\mathbf Q^{\times3}$ the Kummer map on $E'_N$ is given, up to inversion, by $y-4N$. Indeed its divisor is $3(0,4N)-3(O)$ and $(y-4N)(y+4N)=x^3$. The two rational nonzero kernel points of $\hat\phi$ give the line generated by $8N$, namely by $N$. For the candidate exponents here the $\phi$-Selmer group is supported on $5,13$ and those marked primes that actually divide $N$. To see this also at $2$ and $3$, put $d_-=y-4N,d_+=y+4N$. If $v(d_-)\ne v(d_+)$, their smaller valuation equals $v(8N)$ and their sum is a multiple of three. If their valuations agree, each is a multiple of three. These statements apply to nonintegral points too, and the exceptional torsion points have the stated torsion classes. At any prime outside the support $v(8N)$ is a multiple of three.

At a split $l\mid N$, $l\ne3$, with $v_l(N)=1$ or $2$, the local Kummer image is the line spanned by $N$. For an explicit verification it suffices to divide out a suitable power of the torsion class so the Kummer class has valuation zero modulo three. If the two factors have equal valuation strictly below $v(8N)$, their unit parts agree modulo $l$, and their product is a cube, so each unit part is a cube modulo $l$. If unequal, the smaller valuation is $v(8N)$ and its unit part equals the unit part of $\pm8N$ modulo $l$. The larger factor is then determined modulo cubes by the smaller factor through their product. Equal valuations at or above $v(8N)$ would have to be multiples of three and at most $v(8N)$, which is impossible. Since the cube map is an automorphism of the principal units for $l\ne3$, this gives the local line. In particular for a candidate $d$ the normalized unit $d/N^{v_l(d)/v_l(N)}$ must be a cubic residue at $l$, with the quotient of exponents read in $\mathbf F_3$ after removing uniformizer cubes.

Multiply by a power of $N$ so $v_{13}(d)=0$ in $\mathbf F_3$. Write
$$
 d=5^x\prod_{a_i\ne0}q_i^{a_i v_i}\,p^{bw}
$$
with $w$ omitted if $b=0$. Since $5=(-2)^3\bmod13$, the local condition at $13$ reads $\sum a_i v_i+bw=0$. At each active $q_i$, equations (3)–(4) and $[65]_{q_i}=1$ give $v_i=x$. No $p$ term occurs here because $[p]_{q_i}=0$. If $b\ne0$, the condition at $p$ reads
$$
 x+\sum_i a_i v_i-([65]_p+\sum_i a_i)w=0.
$$
As $[65]_p=-1$ in $\mathbf F_3$, all the equations reduce to
$$
 A x+bw=0,\qquad (1+A)x+(1-A)w=0\quad(b\ne0).                                \tag{6}
$$
The determinant $A(1-A)-b(1+A)$ is nonzero for all $A\in\mathbf F_3$ and $b=\pm1$: its three values for $A=0,1,-1$ are $-b,b,1$. For $b=0$ the only remaining equation is $Ax=0$, sufficient whenever $A\ne0$. The rational $\phi$-Selmer group is therefore precisely the torsion line in all the asserted cases.

For clarity, the local expression above at $p$ uses the unit $d/N^w$: the $q_i$ terms in it have exponents $a_i(v_i-w)$ and $[q_i]_p=1$. This is where a symmetric choice of the two directed symbols would give different equations. The rank difference in the two isogeny Selmer groups is $r(N)-t(N)$ by Satgé's formula, with $r$ the number of inert rational prime divisors and $t=1$ for $N\equiv\pm1\bmod9$, $0$ otherwise when $3\nmid N$. Here $r=1$ from $5$ and $N\equiv65\equiv2\bmod9$, so the dual group has dimension zero. The isogeny sequence for the full $3$-Selmer group quotients the first group by $E'_N(\mathbf Q)[\hat\phi]/\phi E_N(\mathbf Q)[3]$, which accounts for its torsion line. Hence $\operatorname{Sel}_3(C_N/\mathbf Q)=0$. This proves vanishing of the full $3^\infty$-Selmer group and the unconditional rank-zero CM converse at $3$ gives $L(C_N/\mathbf Q,1)\ne0$. [Kezuka, proof of Theorem 3.1 and Satgé's formula](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1183.pdf) [Burungale–Tian, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01)

The complementary one ninth has an exact calculation too. When $b=A=0$ the preceding equations leave at most the span of $N$ and $13$, since a representative prime to $13$ is $(N/13)^x$. The class of $13$ actually passes all local tests. At $5$ any rational unit is a cube, and at $q_i\mid N$ it is a cube by (3). At $13$ the unit $13/N$ is a cube by $[5]_{13}=0$ and $A=0$. At $3$ the unit $13/N^2$ is a cube because it is $1\bmod9$. At $2$ any odd unit is a cube, and at every other finite good place the unit class is unramified, the finite local condition there. At the real place cubing is bijective. The two classes are independent by their valuations at $5$ and $13$. Satgé gives dimensions $2,1$; the image of the full $3$-Selmer group in the one-dimensional dual isogeny Selmer group is the radical of its alternating Cassels–Tate pairing, hence the entire line. Thus $\dim_{\mathbf F_3}\operatorname{Sel}_3(C_N/\mathbf Q)=2$ on precisely this one ninth and zero everywhere else in the family. [van Beek–Fisher, introduction, equation (2)](https://arxiv.org/abs/1711.02432)

## Uniformity at the study prime, including bad reduction

Write $Q=\prod q_i$. The rational conductor of $C_N$ is $O((pQ)^2)$ uniformly: for primes outside $2,3$ the additive conductor exponent is two and the fixed $2,3$ contributions are bounded (their potential local twist classes are finite). The convexity bound in the conductor aspect gives $L(C_N/\mathbf Q,1)\ll_\epsilon(pQ)^{1/2+\epsilon}$, also for $b=0$. This follows from the weight-two functional equation and the uniform Hasse bounds in the region of absolute convergence. At the complex place of $K$ the period is a fixed multiple of $N^{-2/3}$ for the displayed differential by scaling the coordinates by $N^{2/3},N$. The comparison with a minimal differential is bounded independently of the marks: at every marked prime the discriminant valuation of the displayed model is $4$ or $8$ and $K$ is unramified there. At the fixed places the valuations of the model discriminant are bounded. Torsion over $K$ is uniformly bounded by reduction at two distinct fixed good primes different from all the marks, for instance places over $7$ and $11$.

The rational $-3$ quadratic twist is $3$-isogenous to $C_N$ (the twist of the middle model is the last model after scaling by $3$). Hence $L(C_N/K,1)=L(C_N/\mathbf Q,1)^2$. The full CM rank-zero BSD formula of Burungale–Flach applies over $K$ since the entire torsion extension over this field is abelian. It gives
$$
 |\Sha(C_N/K)|\ll_\epsilon (pQ)^{1+\epsilon}N^{2/3}
                  \le p^{1+2b/3+o(1)+\epsilon}.                                 \tag{7}
$$
The constants may be taken uniform over all the exponents, and in the selected range $Q=p^{o(1)}$. At a study prime $p>3$ the plus and minus components of $\Sha(C_N/K)[p^\infty]$ both identify with $\Sha(C_N/\mathbf Q)[p^\infty]$ by the prime-to-$p$ isogeny. A nontrivial rational component has order at least $p^2$ by its perfect alternating Cassels–Tate pairing, so would give order at least $p^4$ over $K$. This contradicts (7), even for $b=2$. The rank is zero over both fields by the same base change, so the whole $p^\infty$-Selmer groups vanish. The uniform torsion bound also gives vanishing of the mod-$p$ Selmer groups for large $p$. [Burungale–Flach, full rank-zero CM theorem](https://arxiv.org/abs/2206.09874)

## All the characters in the original division tower

For $p=\pi\bar\pi$ let $\lambda,\bar\lambda$ be the tame lifts of the residual CM slot characters of $E$, labelled so that $\lambda$ has cyclotomic inertia at $\pi$. Set $h=(p-1)/3$ and $\theta=(\lambda/\bar\lambda)^h$. This character cuts out the actual $K(\sqrt[3]p)$, up to inversion. To see this, at an unramified principal prime ideal $(\alpha)$ take primary generators. The CM Hecke value is a unit times $\alpha$ for the matching CM type. The ratio of the unit to its conjugate lies in $\mu_3$ and $3\mid h$. Cubic reciprocity gives
$$
 (\alpha/\pi)_3\,(\bar\alpha/\pi)_3^{-1}
       =(\alpha/\pi)_3\,(\alpha/\bar\pi)_3=(p/\alpha)_3 .
$$
These are the matching Frobenius values, and inversion only exchanges the two nontrivial exponents. Write $F_m=K(E[p^m])$, $D=K(\sqrt[3]{q_i}:1\le i\le t)$ and $\mathcal F_m=F_mD$. The factors $F_m$ and $D$ are disjoint over $K$: $F_m$ is unramified at the $q_i$ and every nontrivial subextension of $D/K$ is ramified at one of them, by the inertia coordinate generators. If $\eta_i$ is the Kummer character of $\sqrt[3]{q_i}$, all the pairs
$$
 z=\lambda\theta^b\prod_i\eta_i^{a_i},\qquad
 \bar z=\bar\lambda\theta^{-b}\prod_i\eta_i^{-a_i}                              \tag{8}
$$
with $(A,b)\ne(0,0)$ occur as twist slots, up to a single simultaneous inversion of all twist exponents. This follows from the change of variables over the cube-root field on the middle model. Over $D$ the change has only the two multipliers $\theta^{\pm b}$; it fixes $\theta$ because $3\mid h$ and thus is invertible on the original matrix image at every precision. In particular $D K(C_N[p^m])=\mathcal F_m$ for all $m$.

Consider the Galois group of the maximal abelian pro-$p$ extension of $\mathcal F_m$ unramified outside the places above $\pi$. Its full tame $z$-eigenspace vanishes for (8). Otherwise reduction and Nakayama for the wild $p$-group yield a nonzero equivariant quotient to $\mathbf F_p(z)$. The nontrivial tame character on the abelian group $\operatorname{Gal}(\mathcal F_m/K)$ annihilates its cohomology with these coefficients, so inflation–restriction gives a nonzero global class over $K$. It satisfies the finite local conditions for the corresponding $\pi$-isogeny of the cubic twist. Here are the details, including the good ordinary twists with $b=0$.

* For $b\ne0$, the inertia powers at the two primes above $p$ are $1+bh,-bh$ with compatible sign choices. Neither the slot nor its Cartier dual has any invariants at either prime. At $\pi$ the local $H^1$ has dimension one by the Euler characteristic, as does the local Kummer image, by the differential of $[\pi]$ and absence of local kernel. At $\bar\pi$ the Kummer image is zero. The class from the one-sided ray group vanishes there: its restriction is unramified over $\mathcal F_m$ and equivariance under inertia forces it to vanish on the unramified quotient. The local inflation kernel is zero by nontriviality on the abelian decomposition group.
* For $b=0$ the curve has good ordinary reduction at $p$. Its rational model is $3$-isogenous to one with rational $3$-torsion, so its point count over $\mathbf F_p$ is divisible by $3$. Consequently $p\nmid\#C_N(\mathbf F_p)$ for large $p\equiv1\bmod 3$: the Hasse interval contains only $p$ as a possible multiple of $p$, and $3\nmid p$. The unit root is different from $1\bmod p$ in the étale slot. The Cartier dual of the connected slot has the same nontrivial unramified character. At each of the two primes the local $H^1$ again has dimension one and the finite dimensions are respectively one and zero. At $\bar\pi$ the equivariant unramified restriction vanishes because the Frobenius character on the target differs from one, and local inflation contributes nothing. On the abelian quotient of the unramified absolute local Galois group the conjugation action is trivial, also after extending the residue field.
* Away from $p$, all inertia in $\mathcal F_m/K$ has order prime to $p$. Indeed the new cubic radicals are tame in this sense, and the original CM curve is potentially good with fixed finite inertia. Unramified restriction therefore gives an unramified class downstairs. At these places the unramified classes satisfy the finite condition, using good reduction or the potentially good additive reduction with component groups of order prime to large $p$.

The resulting class would belong to the zero $\pi$-Selmer group supplied by (1). This proves the ray assertion. Interchange $\pi,\bar\pi$ for $\bar z$; the ordinary unramified $p$-class group is a quotient in either case. All statements hold for every $m$, without truncating the divisible part a priori.

## The degree-nine comparison

The Galois group of $M/K$ is $\mathbf F_3^{t+1}$ on the ordered radicals, with characters indexed by $(a_1,\ldots,a_t,b)$. The subgroup $H$ generated by $(1,\ldots,1,0)$ and $(0,\ldots,0,1)$ has fixed field $B$. Its annihilator consists exactly of $A=b=0$. Since $p$ splits in $K$ and $p\ne3$, integral tame idempotents separate all the characters on both CM slots of $E[p^\infty]$. Twisting by the cubic Kummer character identifies each character's Selmer group with the matching slot of the indicated rational model over $K$, by restriction–corestriction and ordinary local Kummer descent. Equivalently, on the $\pi$-slot the change of variables multiplies by that cubic character and on the conjugate slot by its inverse. The nontrivial $H$-characters in the usual Selmer group are all zero by (1). Restriction from $B$ identifies its Selmer group with the $H$-invariants. The same argument applies to point tensors and to $\Sha[p^\infty]$, proving (2). Restriction to the invariants of complex conjugation is exact at the odd prime $p$, giving the real-subfield comparison as well.

For $t=1$, $B=K$ and the ranks over $M$ and $K$ agree. The degree of $M/\mathbf Q$ is always $18$, so all torsion orders in these fields for the fixed $E$ are bounded, for example by reduction at fixed distinct good primes and the bounded residue degrees. Choose $q,p$ outside the ramification of the resulting one fixed torsion field, and outside the primes of bad reduction and $3$. Every nontrivial subfield of $M/K$ ramifies at $q$ or $p$, whereas those torsion fields are unramified there. Thus $E(M)_{\rm tors}=E(K)_{\rm tors}$. For $P\in E(M)$ each difference $\sigma P-P$ is fixed torsion and these differences define a homomorphism from the exponent-three Galois group. Therefore $3P\in E(K)$. The full third-division field of a fixed $K$-point is unramified at $q,p$ by good reduction and finite étaleness of $[3]$. Hence $P\in E(K)$. This also proves equality on taking complex-conjugation invariants.

[R2594](R2594-all-three-nontrivial-quartic-shifts-vanish-integrally-in-one-rank-two-curves-own-division-fields.md) treats the three quartic shifts for a Gaussian rank-two curve. [R2598](R2598-half-the-unramified-quartic-genus-characters-of-degree-eight-fields-have-zero-whole-study-primary-selmer-group.md) treats half the characters of its growing quartic extensions. The different residue directions in (3)–(4) give the two-dimensional quotient in (6) for an Eisenstein rank-two curve and the exact $0,2$ dichotomy of full $3$-Selmer dimensions. The untwisted $C_{65}$ belongs to the exceptional one ninth. Its usual study-primary group remains in (2), and the finiteness of this original group for infinitely many different $p$ remains open.
