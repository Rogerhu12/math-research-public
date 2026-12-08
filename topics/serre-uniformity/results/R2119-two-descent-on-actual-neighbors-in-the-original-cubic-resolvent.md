# R2119: two-descent on the actual neighbors in the original cubic resolvent

The original non-CM curve and its actual neighbor points are fixed throughout this result. The cubic field is its true three-division resolvent. The bounds below consume the rational twists carrying those points; the class-group restrictions and the existence of the two required signed subsets remain explicit.

The full source was read at immutable commit 8e5a9bbeac8987fc94a9129a4affc69d2ca29073, blob 4253db0b7c998e437094d1ef0fdae1fdc93173b0: [source note](../notes/2026-12-08-two-descent-on-the-actual-neighbor-twists-over-the-original-cubic-resolvent.md). Root and height independently audited its entire argument. The following full proof makes one citation scope explicit: Kezuka's Appendix A treats the parameter prime to three, while the displayed formula of Das--Jha covers the divisible-by-three cases as well.


Let $E/\mathbf Q$ be a non-CM elliptic curve with rational invariant $J$ and discriminant $\Delta$. A rational change of Weierstrass variables changes $\Delta$ by a twelfth power. Set $\delta=[\Delta]=[J-1728]$ in the rational squareclass group. Assume throughout that $J$ is not a rational cube. Put
$$
 L=\mathbf Q(\sqrt[3]J)=\mathbf Q(\sqrt[3]\Delta)\subset\mathbf R,\qquad
 h_2(L)=\dim_{\mathbf F_2}\operatorname{Cl}(L)[2].
$$
Indeed $c_4^3=J\Delta$. This $L$ is the cubic field of the three partitions of the original four cyclic subgroups of order three, by the cubic resolvent in [the cross-prime calculation](../notes/2026-12-08-the-quadratic-characters-of-all-the-neighbor-sums-on-one-original-mordell-curve.md). The class group is the ordinary class group.

For each original nonsplit-normalizer prime $p>37$, with imaginary Cartan field $K_p$, put $D_p=[p^*d_{K_p}^{[p=3\bmod4]}]$ as in that calculation. For a nonempty set $S$ of distinct attained primes set $N=\prod_{p\in S}p$, $D=\prod_{p\in S}D_p$, and let $\epsilon=1$ or $-1$ agree with $N$ modulo six. The [actual composite-neighbor theorem](../notes/2026-12-08-the-regular-quadratic-representation-from-all-composite-order-neighbors.md) constructs a rational point on
$$
  C_{\epsilon,D}:\quad y^2=x^3-1728\Delta^\epsilon D^3.                    \tag{1}
$$
Choose a rational representative of $D$ in this formula. Changing it by a square gives an isomorphic curve. For the empty set use $(D,\epsilon)=(1,1)$ and the original point $(c_4,c_6)$ of infinite order whenever $E$ admits an exceptional prime above 37, by the original-point torsion calculation. For nonintegral $J$, if $S$ omits the largest prime of a finite set of attained primes, the actual point has infinite order. In the singleton case a single pole with order divisible by $p^2$ suffices. Without either size hypothesis, every rank-zero conclusion below still imposes the full finite norm and, for a single prime, complex height bounds on the same invariant. With $H=\operatorname{den}J$, the composite torsion bound is
$$
 H^{1/N}\mid\prod_{p\in S} N_p,\qquad
 N_p=\left|\operatorname{Norm}_{\mathbf Q(\zeta_p)^+/\mathbf Q}
           \sum_{x\bmod p}\left(\frac{x^2-b_p}{p}\right)\zeta_p^x\right|
       \le(p+1)^{(p-1)/4},                                                 \tag{2}
$$
where $b_p$ is the nonsquare prescribed by the construction. For integral $J$ the single-prime torsion height bound and the inverse period inequality exclude three attained layers at primes at least $p$ for sufficiently large $p$, as in [the single-prime height theorem](../notes/2026-12-08-the-complex-disk-and-total-height-in-the-quadratic-marked-neighbor-test.md).

Define the subgroup
$$
 \mathcal C_L=\langle-1,\ r\text{ prime with exactly one prime of }L
                         \text{ above }r\rangle
          \ \subset\ \mathbf Q^\times/\mathbf Q^{\times2}.
$$
It allows arbitrary support. For instance every $r$ with $3\nmid v_r(J)$ occurs, and so does every $r\equiv1\bmod3$ where $J$ is a unit which is not a cube modulo $r$. Put $t=\delta D$.

**Single-character test.** Suppose $J\notin\mathbf Q_3^{\times3}$ and $t\in\mathcal C_L$. For either sign,
$$
 \dim_{\mathbf F_2}\operatorname{Sel}_2(C_{\epsilon,D}/\mathbf Q)
                       \le 1+h_2(L).                                       \tag{3}
$$
When $h_2(L)=0$, a positive global root number forces zero rational rank on this very curve. Thus an attained infinite-order neighbor with positive root number forces even class number of $L$. This works with arbitrary Cartan fields and arbitrarily many primes in $J$ and $t$.

**Two signs at unramified two.** Assume in addition $3\mid v_2(J)$, $t\in\{1,-3\}\mathbf Q_3^{\times2}$ and $h_2(L)=0$. The root numbers of $C_{+,D}$ and $C_{-,D}$ are opposite. They cannot both have positive rank. In particular if two subsets giving the same $D$ and opposite $\epsilon$ are both forced to have infinite-order neighbors, this excludes the original input. One determines attainability by the joint map $S\mapsto(D_S,\epsilon_S)$; surjectivity to its two separate coordinates does not give a simultaneous preimage.

**Two different dyadic Kummer lines.** Suppose $3\nmid v_2(J)$, $J\notin\mathbf Q_3^{\times3}$, $h_2(L)=0$ and $\delta D\in\mathcal C_L$. If $v_2(\Delta D)$ is odd, then at least one of $C_{+,D}$ and $C_{-,D}$ has rank zero. This also holds when $v_2(\Delta D)$ is even and
$$
   3\,\operatorname{odd}_2(\Delta)\operatorname{odd}_2(D)\equiv1\bmod4,
   \qquad \operatorname{odd}_2(a)=2^{-v_2(a)}a\in\mathbf Z_2^\times.       \tag{4}
$$
These statements use the same ordinary class and two different Kummer lines and impose no root-number condition on either sign. Section 4 also compares different $D$'s, including the marked empty-set curve. Thus one need not have a relation among the $D_p$'s when distinct attained twists already give incompatible lines.

## 1. The common global upper bound

For the separable irreducible cubic on the right of (1), the usual $2$-descent embeds its $2$-Selmer group into $L^\times/L^{\times2}$ in the kernel of norm to $\mathbf Q^\times/\mathbf Q^{\times2}$. The local Kummer map away from its exceptional points sends $(x,y)$ to
$$
                         x-a,\qquad a=12D\sqrt[3]{\Delta^\epsilon}.
$$
Its norm is $y^2$. At the exceptional points use the locally constant Kummer map and approximation by other local points. The cubic fields and the embedding of the real roots in $L$ are fixed throughout; changing the rational model by square scaling of $x$ multiplies this representative by a square. Compare Barrera Salazar, Pacetti and Tornaría, [*On 2-Selmer groups and quadratic twists of elliptic curves*, §1 and §2](https://arxiv.org/abs/2001.02263), and [R2112's earlier upper bound](../results/R2112-the-size-and-two-three-descent-of-the-actual-CM-target.md), §7. That earlier curve has coefficient $b^2$ from its CM comparison. Here the actual neighbor supplies the twists in (1), and their marked cubic field is the resolvent of the original three-division configuration even when the earlier comparison is unavailable.

At any $r$ with a unique prime in $L$ the local norm has valuation $f$ times the local valuation, with $f=1$ or $3$. The valuation is even. This includes $3$, since $J\notin\mathbf Q_3^{\times3}$ makes the cubic irreducible there. Consider another odd $r\ne3$. Then $3\mid v_r(\Delta)$. The condition on $t$ gives $v_r(D)+v_r(\Delta)$ even. Thus the valuation of $a$ over $r$, in rational normalization, is the even integer $v_r(D)+\epsilon v_r(\Delta)/3$. Divide $x$ and $a$ by a rational square to make $a$ a local unit. Its cubic has unit discriminant at this odd prime. For negative $v_rx$, $2v_ry=3v_rx$ gives even valuations. For integral $x$, at most one prime can divide $x-a$ by separability of the reduction. Such a prime has residue degree one, and the norm is a square. This proves even valuations also here.

At $2$ the unique-prime argument covers $3\nmid v_2(\Delta)$. Otherwise all $2$-adic units are cubes and $L\otimes\mathbf Q_2=\mathbf Q_2\times\mathbf Q_2(\zeta_3)$. The exponent $2+v_2(D)+\epsilon v_2(\Delta)/3$ of the rational local root is even by $t\in\mathcal C_L$. After square scaling, the two components of $a$ have the form $a_0,a_0\zeta_3$ with $a_0\in\mathbf Z_2^\times$; the conjugate root can equally be used. For $x$ integral, $x-a_0\zeta_3$ is a unit, since its second term has residue outside $\mathbf F_2$. Square norm makes $v_2(x-a_0)$ even. For nonintegral $x$, both valuations are even by the same negative-valuation calculation. This is why the two primes above $2$ cost no valuation dimension here.

Consequently every Selmer element has even valuations everywhere. The norm condition forces positivity at the unique real embedding. Taking the square root of its principal ideal gives a class in $\operatorname{Cl}(L)[2]$. The kernel is contained in the totally positive units modulo unit squares, which have dimension one by the unit theorem, signature $(1,1)$, and the unit $-1$ of negative real sign. This gives (3). When $h_2(L)=0$, there is a single possible nonzero unit squareclass $e$. Its image in the product of dyadic completions modulo squares is nonzero: if it were square everywhere over $2$, $L(\sqrt e)/L$ would split there and at the real embedding and be unramified at every odd prime. A nontrivial such quadratic extension contradicts oddness of the ordinary class number. This argument also appears for the comparison-curve unit in the above R2112 §7.

For a rational elliptic curve the unconditional $2$-parity theorem equates the parity of its $2^\infty$-Selmer corank to the global root number. Here rational two-torsion is zero by irreducibility, and the finite quotient of the $2$-primary Tate–Shafarevich group by its divisible subgroup has square order with a nondegenerate alternating pairing. The parity of the dimension of the finite $2$-Selmer group therefore equals that corank. See Dokchitser and Dokchitser, [*On the Birch–Swinnerton-Dyer quotients modulo squares*, Theorem 1.4](https://arxiv.org/abs/math/0610290), and Das and Jha, Theorem 1.4 and Lemma 2.1, [author text](https://arxiv.org/pdf/2508.05361). Thus under odd class number a positive root number and (3) force trivial $2$-Selmer.

## 2. The exact cube-sum specialization

When $t=1$ or $-3$ in rational squareclasses, (1) is rationally isogenous to
$$
       E_m:\quad y^2=x^3-432m^2,\qquad
       [m]_3=[2J^\epsilon]_3,\qquad L=\mathbf Q(\sqrt[3]{4m}).             \tag{5}
$$
Here $[\,]_3$ is the rational class modulo cubes; take the unique positive cube-free integer representative. Indeed for $D=\Delta$ the coefficient is $-1728\Delta^{3+\epsilon}$, so $m=2\Delta^{(3+\epsilon)/2}$. The exponent is $2$ for the positive sign and $1$ for the negative sign; use $[J]_3=[\Delta]^{-1}_3$. The factor $4m$ has cube class $J^\epsilon$. If $D=-3\Delta$, the coefficient gains $-27$, the rational three-isogeny between the two coefficients. A signed cube-sum parameter can be changed to its negative by negating both input cubes.

For $m>2$, positive rank of (5) gives a sum of two rational cubes equal to $m$ by the Fermat cubic model. For $m=1$ the curve has rank zero by Fermat for exponent three (its nontrivial torsion only gives a zero summand). The case $m=2$ would make $J$ a cube and is excluded. For example when $[J]_3=\ell$ or $\ell^2$ for a prime $\ell=1\bmod9$, any infinite-order character with $t=1$ or $-3$ forces $2\ell$ or $2\ell^2$ to be a cube sum. Das and Jha, *On certain root number 1 cases of the cube sum problem*, Theorem D and Lemma 2.4, then force
$$
   \dim_{\mathbf F_3}\operatorname{Cl}(\mathbf Q(\sqrt[3]{2\ell}))[3]=2,
               \qquad 2^{(\ell-1)/3}=1\bmod\ell.                           \tag{6}
$$
This result requires neither the assumption at $3$ in (3) nor odd class number. Its $3$-class field test uses $\mathbf Q(\sqrt[3]{2\ell})$; the field in (3) itself is $\mathbf Q(\sqrt[3]\ell)$ here. [Published paper](https://doi.org/10.1016/j.jpaa.2025.108145), [author text](https://arxiv.org/pdf/2508.05361).

For $t=1,-3$ and $m>2$ the positive-root implication of (3) also recovers the conclusion of their Proposition C when $\operatorname{cf}(4m)\not\equiv\pm1\bmod9$; $\operatorname{cf}$ takes the positive cube-free part. The printed implication (2.6) to (2.7) in their author text uses one prime above each prime dividing $3m$. When $2\Vert m$, the radicand $4m$ has valuation three and the local cubic algebra at $2$ has two factors. The dyadic unit calculation of §1 proves the required even valuations on both factors in exactly this case. Neither the general twists of §1 nor the joint local tests below assume that splitting claim.

## 3. Opposite signs when the two local curves agree at two

For $C_{\epsilon,D}$ the coefficient differs by a rational sixth power from the quadratic twist by $t$ of $E_{m_\epsilon}$ in (5). Over $\mathbf Q_3$, if $t$ is a square or $-3$ times a square, this change is an isomorphism or the rational three-isogeny; it preserves the local root number. If $3\mid v_2(J)$, $\Delta$ is a cube in $\mathbf Q_2^\times$. The coefficients of $C_{+,D}$ and $C_{-,D}$ differ by $\Delta^2$, a sixth power there. At each $r\ge5$ the coefficient valuations of the two twists are negatives modulo six. For a Mordell curve the local root numbers for valuations $1,5$ agree, those for $2,4$ agree, and $0,3$ are fixed under negation. These formulas depend only on that valuation and the prime for $r\ge5$; see Desjardins, *Root number of the twists of an elliptic curve*, [Proposition 3.1 and its sextic-twist calculation](https://numdam.org/item/10.5802/jtnb.1112.pdf). The real signs agree as well.

It remains to compare the two local signs at three. Birch and Stephens' formula as recorded in Das–Jha (0.1) gives the local sign $-1$ for a cube-free $m\equiv\pm1,\pm3\bmod9$, and $+1$ otherwise. Kezuka, [Appendix A, Proposition A.2](https://www.numdam.org/item/JTNB_2021__33_3.2_945_0.pdf), gives the same formula when $3\nmid m$, the scope of that appendix; use Das–Jha for the cases $3\mid m$. If $3\nmid v_3(J)$, the two $m_\epsilon$ have respective $3$-adic valuations $1,2$. If $3\mid v_3(J)$ but $J$ is not a local cube, strip a power of three which is a cube; the resulting unit modulo $\{\pm1\}$ in $(\mathbf Z/9)^\times$ is one of the two nontrivial elements in its group of order three. The class of $2$ is a generator. Exactly one of $2J^{\pm1}$ is then a unit cube at three. Their local signs are again opposite. This proves the second test.

## 4. Two dyadic Kummer lines on the same virtual unit

Assume $3\nmid v_2(J)$. There is only one dyadic prime and $L_2=\mathbf Q_2(\theta)$ with $\theta^3=2$, normalized by $v_\theta(\theta)=1$. For the two coefficients of (1), choose representatives by rational dyadic square scaling of $x$. They have the form
$$
            y^2=x^3-2^i u^3,\qquad
          i\equiv\epsilon v_2(\Delta)+3v_2(D)\pmod6,\quad 1\le i\le5,
$$
where $u$ is an odd dyadic unit congruent modulo four to $3\operatorname{odd}_2(\Delta)\operatorname{odd}_2(D)$. Indeed cubing is a bijection on $\mathbf Z_2^\times$ and preserves its residue modulo four, even for a negative exponent. The actual local root in the common Kummer algebra is $u\theta^i$. The two values of $i$ are $\{1,5\}$ if $v_2(\Delta D)$ is odd and $\{2,4\}$ otherwise.

The index of multiplication by two in the compact local group gives
$\#(C_{\epsilon,D}(\mathbf Q_2)/2)=2$: the formal group has $\mathbf Z_2$-rank one, and the local cubic has no root, hence no rational local two-torsion. Its Kummer image is a single line. In the unit filtration of $L_2$, a class represented by $1+c\theta^j$ with $v_\theta(c)=0$ and $j=1$ or $5$ is nonzero. Indeed for a unit $1+z$ with $v_\theta(z)<3$, the square first departs from $1$ at the even depth $2v_\theta(z)$, while $v_\theta(z)\ge3$ gives depth at least six. The depth-one and depth-five classes cannot be equal, since their quotient has first departure at one. The following rational local points identify the lines.

* For $i=1$ choose odd $x\equiv1+2u^3\bmod8$. The right side is a square unit in $\mathbf Q_2$ and $x-u\theta$ first departs from $1$ at depth one.
* For $i=5$ choose $x\equiv1\bmod8$. The right side is a square unit and $x-u\theta^5$ first departs from $1$ at depth five.
* For $i=4$ choose $x\equiv1\bmod8$. The right side is a square unit. Dividing $x-u\theta^4$ by $(1+\theta^2)^2=1+\theta^4+\theta^5$ gives a unit first departing from $1$ at depth five. Here the coefficient $-(u+1)\theta^4$ has valuation at least seven.
* For $i=2$ and $u\equiv1\bmod4$, choose $x=2X$ with $X$ odd and $X\equiv(u^3+1)/2\bmod4$. Then $2X^3-u^3\equiv1\bmod8$, so $x^3-4u^3$ is four times a square unit. Divide its Kummer representative by $\theta^2$; the resulting $\theta X-u$ first departs from $1$ at depth one.

This gives incompatible lines for both stated pairs. By §1 the only possible nonzero global class for either curve is the same positive unit $e$ and it is nonzero locally at two. Hence both curves cannot have nonzero $2$-Selmer group. This inference also works for any two admissible pairs $(D_i,\epsilon_i)$ whose local cases in this list give the two indicated depths, even if $D_1\ne D_2$. In particular one may compare a nonempty attained subset directly with the original rational mark $R$ whenever $\delta\in\mathcal C_L$. No exclusion for the remaining unit case of the pair $\{2,4\}$ follows from the displayed separation.

For the empty-set comparison, when $t=\delta$ and its sole test is the mark $R$ already on $B_{-1728\Delta}$, it is that original point which supplies nonvanishing. For each other sign the rank upper bound is applied on its own rational twist before passing to the common cubic field. A general rational $J$ can have even $h(L)$, a prime with multiple places in the support of $t$, or an actual collection of neighbor classes which supplies no incompatible pair. The class group in (6) may also have the required $3$-rank. The deductions do not give an absolute bound on the exceptional primes in these remaining cases.


## 5. What is paid by the local calculation

The two signs in (1) are not interchangeable over \(\mathbf Q\) when \(J\) is not a rational cube. The argument compares their Kummer images in the **same** cubic field, without replacing one twist by the other. At two the local representative \(u\theta^i\) uses the unique root in the fixed completion; an arbitrary change of cubic algebra is not made separately for the two curves. In Section 4 the two possible units have the same residue modulo four, which suffices for the stated separation.

For clarity the local cases used there are the following. The word “depth” means the valuation of the first nonzero term after subtracting 1, with \(v_\theta(2)=3\).

| Coefficient exponent \(i\) | Rational abscissa condition | Kummer representative modulo squares | Depth |
|---|---|---|---|
| \(1\) | \(x\equiv1+2u^3\pmod8\) | \(x-u\theta\) | \(1\) |
| \(5\) | \(x\equiv1\pmod8\) | \(x-u\theta^5\) | \(5\) |
| \(4\) | \(x\equiv1\pmod8\) | \((x-u\theta^4)/(1+\theta^2)^2\) | \(5\) |
| \(2\), \(u\equiv1\pmod4\) | \(x=2X,\ X\equiv(u^3+1)/2\pmod4\) | \(\theta X-u\) | \(1\) |

Each displayed abscissa gives an actual \(\mathbf Q_2\)-point because the remaining ordinate equation is a square unit modulo eight. Any square unit in this ramified cubic field first differs from 1 at even depth below six, or at depth at least six. The depth-one and depth-five classes are therefore nonzero and different. Both local images have order two, so this proves their incompatibility on the sole possible positive global unit class. In the remaining \(i=2\), \(u\equiv3\pmod4\) case the displayed argument makes no such assertion.

The even-valuation proof at two is also required when the cube-sum parameter has valuation exactly one. The radicand \(4m\) then has valuation three and its cubic algebra has two factors, so a unique-prime shortcut is unavailable. Section 1 establishes the parity of both component valuations directly. This is an independent local verification of the consumer, not an assumption that the printed shortcut applies there.

The root checked the Kummer identification and local cardinality against Barrera Salazar--Pacetti--Tornaría, §1 and Lemma 1.3; the unconditional Selmer-corank parity against Dokchitser--Dokchitser, Theorem 1.4; the exact root-number cases against Das--Jha (0.1) and Desjardins' sextic formula; and the cube-sum implications against Das--Jha, Theorem D and Lemma 2.4. Classical Kummer descent and those theorems retain their attribution. No finiteness assumption on the Tate--Shafarevich group is used.

The new application supplies an actual zero-rank consumer of a prescribed original character, and in the dyadic case can compare one such character with the original marked point. It leaves even class number, inadmissible support, incompatible joint signatures not attained by the actual prime set, and the remaining dyadic unit case explicitly unresolved in [open.md](../open.md).
