# A fixed finite family of elliptic units reads the exact first Artin digit of the full two-sided primitive denominator at every wild level

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, and $\omega_E=dx/(2y)$. Fix a finite abelian extension $J/K$. There is a finite family of normalized rational functions $F_i\in\mathbf Q(E)^\times$, and an integer $c>0$, all depending only on $E,J$, with the following property. Fix any rational nontorsion point $P$. For every sufficiently large rational prime $p$ split in $K$ and every $b\ge1$, write $d=\operatorname{ord}(\bar P\in E(\mathbf F_p))$ and $t=v_p(\log_E([d]P))\ge1$. For some member of the fixed family the actual product
$$
 B_{b,i}(P)=
 \prod_{\substack{T\in E[p^b]\\
           T\text{ primitive on both CM axes}}}
                      \frac{F_i(P+T)}{F_i(T)}\in\mathbf Q^\times
$$
satisfies the exact equality
$$
                     v_p(\log_p B_{b,i}(P))=b-1+t.                 \tag{1}
$$
In particular there is a good rational prime $\ell$ completely split on the normal closure of $J$ over $\mathbf Q$ and on $E[p^b]$ such that
$$
 \operatorname{Ann}_{\mathcal O}(\overline{[c]P})=(p^b),\qquad
 v_p(d_\ell([p^bc]P))+v_p(\ell-1)-b\le t-1.                    \tag{2}
$$
Here $d_\ell$ means positive formal intersection depth. If the rational point has $t=1$, the same $\ell$ has $v_p(\ell-1)=b$ and $p\nmid d_\ell([p^bc]P)$, at every level including $b=1$. The large-prime threshold can depend on $P$, while the functions are selected before choosing $P$. No assumption on the elliptic logarithm index is needed for (1) or (2).

The [single fixed two-sided function](2026-12-14-the-full-two-sided-primitive-denominator-of-one-fixed-rational-point-escapes-double-wild-splitting-at-every-sufficiently-deep-level-of-every-large-ordinary-study-prime.md) previously gave a finite periodic loss $h_b$ and an exact formula in sufficiently deep levels. We eliminate that loss at every level, retaining complete splitting in the independently specified field. We first give an explicit two-function explanation, then prove the finite determination which allows the prescribed splitting.

## An explicit pair and the order-three exclusion

Let $T_0=(0,15)$, a rational point of order three, and let $\zeta$ be a primitive cube root of unity acting by $(x,y)\mapsto(\zeta x,y)$. The normalized functions
$$
      F_1^0=(y-15)/(y+15),\qquad F_2^0=x^3/y^2
$$
have logarithmic derivatives divided by $\omega_E$ equal to $90/x$ and $1350/(xy)$, respectively. Write $\pi=\psi(\mathfrak p)$ for the CM Frobenius at the chosen study place and $\bar\pi$ for its conjugate. The residue $s=\bar\pi\bmod\pi$ belongs to $\mathbf F_p^\times$. For all large split $p$,
$$
                              s^3\ne1.                            \tag{3}
$$
Indeed, otherwise $\pi\mid \bar\pi-\zeta^j$ for some $j$. The nonzero isogeny $[\bar\pi-\zeta^j]$ kills $T_0$, since this rational point is fixed by the Frobenius at the opposite place and by $\zeta$. Thus its norm is divisible by $3p$. But the norm lies between $(\sqrt p-1)^2$ and $(\sqrt p+1)^2<3p$.

If $X,Y$ have sufficiently large order, all four evaluations are finite and nonzero. Simultaneous proportionality $\varphi_j(X)=s\varphi_j(Y)$ would give $y(X)=y(Y)$ by the ratio of derivatives. Consequently $Y=[\zeta^j]X$, giving $s=\zeta^j$ from the $x$-coordinates. This gives the required separation for (1) using just the two displayed elementary functions if no restriction is imposed on the residue type of the exterior primes. Their divisors contain conjugation-stable old orders. We use an asymmetric old order to force complete rational splitting in the next construction.

## Finite detection by integer multiples

Let $g\in\mathbf Q(E)$ be a nonconstant even rational function. There exist positive integers $k_1,\ldots,k_m,D$ and a finite set of characteristics, all depending only on $g,E$, for which the following holds over the algebraic closure of every other residue field. If $X,Y$ both have order greater than $D$, and $s$ is a nonzero scalar with $s^3\ne1$, some $i$ satisfies
$$
                         g([k_i]X)\ne s g([k_i]Y)                 \tag{4}
$$
as points of $\mathbf P^1$. Infinite order is allowed as well.

To prove this, first work over $\overline{\mathbf Q}$. On $E^2\times\mathbf G_m$ take the intersection $Z$ of the equalizers $g([k]X)=s g([k]Y)$ for all positive integers $k$, using scalar multiplication on $\mathbf P^1$ fixing infinity. Each is closed, and the Noetherian property makes a finite subfamily sufficient. Take a geometric irreducible component of $Z$, and work over the algebraic closure of its function field at its generic point. If either coordinate is torsion there, a fixed integer annihilates that same coordinate on the entire component. Suppose both coordinates are nontorsion. The Zariski closure of the positive integral multiples of $(X,Y)$ is an algebraic subgroup of $E^2$. For example, translating the closure by the point yields the closure of a tail, equal to the initial closure since descending tail closures stabilize and translation is an automorphism. It contains zero and is stable under the group operation and inversion by closure. The component of the identity has surjective projections to both factors. The relation $g(U)=s g(V)$ holds on the whole subgroup, so this component has dimension one. It admits a parametrization $z\mapsto([A]z,[B]z)$ by an isogeny from $E$, for some nonzero $A,B\in\mathcal O$. Indeed either projection is an isogeny and one can compose its dual with both projections, using the elliptic principal polarizations.

Thus $g([A]z)=s g([B]z)$ on $E$. In the characteristic-zero formal logarithm coordinate, the Laurent expansion of $g$ at zero has only even exponents. At least two different coefficients are nonzero. Otherwise complex uniformization would give a single Laurent monomial on an open disk, and hence everywhere by meromorphic continuation, incompatible with double periodicity for a nonconstant function. Comparison at two different exponents shows $A/B$ is a root of unity in $K$, and comparison at an even exponent gives $s\in\mu_3$. These identities in the constant coefficients remain valid over the function field. Each component of the finite equalizer is therefore contained in $s^3=1$, $[D!]X=0$, or $[D!]Y=0$ for some common $D$. Use $D_0=D!$ as a single integer annihilating the bounded coordinate on each exceptional component.

After deleting finitely many primes all the finite maps to $\mathbf P^1$ and the equalizers spread out over $\mathbf Z[1/M]$. Remove the union of the three closed loci $s^3=1$, $[D_0]X=0$, $[D_0]Y=0$ from the finite equalizer. The remaining finite-type scheme has empty geometric generic fiber; its image in $\operatorname{Spec}\mathbf Z[1/M]$ is constructible and thus finite. This proves (4), taking $D=D_0$. For the constructibility step see [Chevalley's theorem, Stacks Project, Tag 054K](https://stacks.math.columbia.edu/tag/054K).

## A single odd unit with the required old splitting marks

Start with $F_1^0$ from above. It has divisor $3[T_0]-3[-T_0]$ and satisfies $F_1^0(-Z)=1/F_1^0(Z)$. Pull it back under $[3^u]$ for a fixed $u$ large enough to dominate the three-primary conductors of $J$ and of its conjugate. All divisor points then have the same exact three-primary CM annihilator $(3^u)(1-\zeta)$: the point $T_0$ has annihilator $(1-\zeta)$, and $3$ has only one prime above it in $K$.

Choose an integral ideal $\mathfrak B$ prime to $3$ divisible by the away-from-three parts of both conductors. At an additional split tag prime $w\bar w$ assign positive unequal exponents to $w,\bar w$. Let $\mathcal S$ be the union of the generators of $E[\mathfrak B]$ and of $E[\overline{\mathfrak B}]$. Take the product of $F_1^0([3^u](Z+S))$ over $S\in\mathcal S$. Distinct translates have disjoint support, by coprimality at three and the distinct exact annihilators of the translation labels. The product is a nonconstant rational function over $\mathbf Q$, since the union of labels is Galois-stable. Its value at zero is one by pairing $S$ with $-S$; the tag can be chosen of odd order greater than three, excluding order-two fixed labels. Write $F$ for this product. Then $F(-Z)=1/F(Z)$ and $g=(d\log F)/\omega_E$ is nonconstant and even. Nonconstancy follows from a genuine nonzero logarithmic residue at any divisor point.

Choose the $k_i$ of (4) and take $F_i=F\circ[k_i]$. These functions are normalized at zero. Every divisor point of $F_i$ has annihilator divisible by both fixed conductor ideals. At the two tag primes its exponents are those of one of $\mathfrak B,\bar{\mathfrak B}$ plus the corresponding valuations of $(k_i)$. Both initial exponents are positive, and $(k_i)$ adds equal amounts at the conjugate tag primes. Hence these annihilators are all asymmetric. A common rational integer $c$ kills the support torsion of the finite family.

## Exact study-place and exterior evaluations

At every sufficiently large split study prime the rational point $P$ has reduction order $d$ prime to $p$. In fact $3\mid\#E(\mathbf F_p)$ and Hasse's bound excludes both $p$ and $2p$ as possible orders of this group for large $p$. Also $d\to\infty$ as $p\to\infty$ since $P$ is a fixed nontorsion point. Write $P=P_0+P_f$ in $E(\mathbf Q_p)$ with $P_0$ the prime-to-$p$ torsion lift of $\bar P$. Put $L=\log_E(P_f)$, of valuation $t$. The CM Frobenius fixes $P_0$ by reduction and injectivity on prime-to-$p$ torsion. For a fixed $b$, put
$$
       X=\operatorname{red}([\bar\pi^{\,b-1}]P_0),\qquad
       Y=\operatorname{red}([\bar\pi^b]P_0).
$$
Both points have order $d$, since $[\bar\pi]P_0=[p]P_0$. The finitely many derivative evaluations in (4) have integral values: the fixed pole supports have bounded order, whereas $[k_i]X,[k_i]Y$ have order at least $d/k_i$.

Write $\varphi_i=(d\log F_i)/\omega_E=k_i\,g\circ[k_i]$. Equations (3) and (4) supply $i$ such that $\varphi_i(X)-\bar\pi\varphi_i(Y)$ is a unit. The kernels of $\pi,\bar\pi$ have the distribution formula of the [two-sided norm](2026-12-14-the-full-two-sided-primitive-denominator-of-one-fixed-rational-point-escapes-double-wild-splitting-at-every-sufficiently-deep-level-of-every-large-ordinary-study-prime.md) for every $F_i$, because the actual Galois Frobenius preserves its fixed rational torsion divisor with multiplicities. Inclusion and exclusion express $B_{b,i}$ as $F_i([p^b]P)F_i([p^{b-1}]P)/(F_i([\pi p^{b-1}]P)F_i([\bar\pi p^{b-1}]P))$. The quotient at $P_0$ is one. The first term of its logarithm is $p^{b-1}L$ times
$$
       (\pi-1)\big(\bar\pi\varphi_i([\bar\pi^b]P_0)
                         -\varphi_i([\bar\pi^{b-1}]P_0)\big).
$$
This coefficient is a unit at $\mathfrak p$. The logarithmic Taylor remainder has valuation at least $2(b-1+t)>b-1+t$. This gives (1) even at the first wild level.

At fixed exceptional places outside $p$ the primitive $p^b$-torsion marks survive reduction, and for all large $p$ cannot meet the difference of the fixed support and $P$. One may work over a fixed field of potential good reduction there, cancelling equal vertical scales in the ratios. At $p$ the primitive opposite axis survives with exact order $p^b$, whereas the fixed support and rational point have reduction orders prime to $p$. Thus no such place contributes a valuation. At any prime $\ell$ occurring in the rational factorization there is a unique collision between $\bar P+\bar T$ and a divisor point with old annihilator $\mathfrak a$. The CM annihilator of $\bar P$ is $(p^b)\mathfrak a$, asymmetric at the tag. Thus $\ell$ is split in $K$, as a rational point at an inert place would have conjugation-stable annihilator. Frobenius fixes the full geometric kernel generated over $\mathcal O$ by $\bar P$, hence is one on $E[p^b]$ and one modulo the two conductors defining the prescribed abelian splitting. The same collision gives $\operatorname{Ann}(\overline{[c]P})=(p^b)$. The absolute multiplicity in $B_{b,i}$ is the formal depth $d_\ell([p^bc]P)$ times a fixed divisor multiplicity, a $p$-unit for the study primes in question. Finally $\log_p B_{b,i}=\sum_\ell v_\ell(B_{b,i})\log_p\ell$ and $v_p(\log_p\ell)=v_p(\ell-1)\ge b$ at these split factors. At least one summand has valuation at most (1), as claimed.

The same finite family works separately for any fixed finite set of rational nontorsion points, after taking a common lower threshold on $p$. Translating the integral Heegner numerator by a multiple of $p^r$ gives a point of a varying field, with a trace already divisible by $p^r$. Formula (1) for fixed rational points alone gives no bound on that moving point's global divisibility.
