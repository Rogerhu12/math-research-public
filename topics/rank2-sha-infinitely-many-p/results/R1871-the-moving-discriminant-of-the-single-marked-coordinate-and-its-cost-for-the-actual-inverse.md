# R1871 — The moving discriminant of the single marked coordinate and its cost for the actual inverse

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-moving-discriminant-of-the-single-marked-coordinate-and-its-cost-for-the-actual-inverse.md)。以下保留全部证明正文。

# The moving discriminant of the single marked coordinate and its cost for the actual inverse

Let $\lambda$ be one sufficiently large fixed sifted split conductor of norm $q$ and let $\mathcal T_n=(E[\lambda^n]-E[\lambda^{n-1}])/\mu_6$, of size $M_n=(q-1)q^{n-1}/6$. Keep the full original degree-$3888$ function $G$ on $E$, its normalizations, and the [torsion separation and integral power bases](../notes/2026-12-11-torsion-separation-and-eventual-integral-power-bases-for-the-original-marked-division-values.md). For a positive integer $b>1$ prime to $q$, put
$$
 f_b(P)=G(P)-G([b]P),\qquad
 A_{b,n}=\prod_{P\in\mathcal T_n} f_b(P)\in K .
$$
For large $n$ none of the factors is zero. Use normalized logarithms of ideal norms, divided by the degree of the coefficient field over $\mathbf Q$. A superscript $S$ retains the places outside the fixed bad set and $q$. These norms are unchanged by finite base extension when ideals are extended. The values $f_b(P)$ are integral at the places retained.

Writing $e_T=\operatorname{ord}_T f_b$ at its zeros, one has the exact limit
$$
 \lim_{n\to\infty}q^{-n}\log\|(A_{b,n})^S\|
   =\frac{1-q^{-1}}6\sum_{\substack{f_b(T)=0\\T\ {\rm nontorsion}}}
                                  e_T\widehat h(T).                 \tag{1}
$$
The canonical height uses the usual half-$x$ normalization. The sum includes each geometric zero. Its right-hand side is bounded below by a positive constant independent of every sufficiently large fixed $b$ prime to $q$. Consequently for the power discriminant $\mathcal D_{G,n}$ of the single element $G(P_n)$ on the full primitive shell,
$$
              \lim_{n\to\infty}q^{-n}\log\|\mathcal D_{G,n}^S\|
                          =+\infty.                                 \tag{2}
$$
Every sufficiently high shell has a moving external prime dividing its discriminant. Each fixed external prime is eventually absent. None of this moving cost occurs in the [simultaneous marked coordinate algebra](../notes/2026-12-11-fixed-marked-generators-with-no-moving-index-and-the-discriminant-support-of-the-actual-inverse.md).

## The norm identity from the actual zeros

Work in a fixed finite extension $L/K$ containing the zeros and poles of $f_b$. Temporarily exclude the finitely many places at which their sections meet, at which its divisor has a vertical part, or at which a torsion section has residual characteristic dividing its order. For $T$ nontorsion let $D_{\lambda^n}(T)$ be the primitive part of the CM denominator ideal of $x([\lambda^n]T)$, using its square-root denominator. It consists of the valuations at good places where the reduction of $T$ has exact endomorphism annihilator $(\lambda^n)$. See [Streng, *Divisibility sequences for elliptic curves with complex multiplication*, Main Theorem and §3, pp. 203–204](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf).

At a retained place where this holds, exactly one geometric primitive $\lambda^n$ point reduces to $T$. This uses the étale kernel of $[\lambda^n]$. In an unramified extension containing this point $P$, the order of $t(P-T)$ is precisely the valuation of the square-root denominator at $T$: the derivative of $[\lambda^n]$ is a unit there and $[\lambda^n](T-P)=[\lambda^n]T$. The order of $f_b(P)$ is $e_T$ times this number. Conversely every positive valuation in the product over *all* primitive points arises from one of these zeros. Fixed torsion zeros cannot occur eventually, and the poles have old bounded order once $b$ is fixed. Thus away from the finite exclusions the ideal equality is
$$
             (A_{b,n})^6=\prod_{T\ {\rm nontorsion\ zero}}
                               D_{\lambda^n}(T)^{e_T}.
$$
The exponent six is the exact multiplicity of the rotation quotient. At the additionally excluded good étale places no equality $G(P)=G([b]P)$ survives at large $n$, by torsion separation. The primitive part at any fixed place for fixed $T$ occurs at most once. Thus the finite additional exclusions do not affect (1). In the maximal CM order Streng's formula on p. 204 gives
$$
 \log\|D_{\lambda^n}(T)\|
       =(1-1/q)\widehat h(T)q^n+o_{T,\lambda}(q^n).
$$
Here the norm-squared of the CM ideal in that formula is its index $q^n$. This proves (1) with the stated normalizations. The primitive divisor theorem also yields an actual prime at every sufficiently high level as soon as a nontorsion zero exists. Its residue Frobenius acting on a primitive $\lambda^n$ point has order bounded by $[L:K]$, by passing to the place of $L$ at which $T$ is rational.

## Uniform positivity of the limiting size

Put $d=3888$ and let $Z_G$ be the projective coincidence divisor on $E^2$. Its six rotation graphs have multiplicity one because the map $G$ is generically separable. They are the only elliptic translates in it. The graph $P\mapsto(P,[b]P)$ meets $Z_G$ with total multiplicity $d(1+b^2)$, and meets the six rotation graphs with total multiplicity $\sum_{\zeta\in\mu_6}N(b-\zeta)=6(1+b^2)$. Thus its intersection with the remaining divisor has degree $(d-6)(1+b^2)$.

By the [Bogomolov theorem for abelian varieties, Zhang (1998)](https://annals.math.princeton.edu/articles/12893), on the finitely many remaining curve components there is a constant $\eta>0$ such that $\widehat h(X)+\widehat h(Y)\ge\eta$ away from a finite set. The intersection contribution of any fixed exceptional pair $(X,Y)$ is bounded independently of large $b$. If $X$ is nontorsion then $Y=[b]X$ for at most one $b$. Otherwise, in translated additive parameters the graph has slope $b$, and the local coincidence equation compares two series with first nonzero nonconstant terms of orders $e_X,e_Y\le d$. If the two orders are equal their leading terms cancel for only finitely many scalar slopes $b$. One uses $1/G$ at a common pole. This bounds all the local intersection multiplicities at the fixed exceptions. All common poles are fixed torsion pairs. Therefore, up to a bounded loss in the degree, these intersections give actual nontorsion zeros of $f_b$ counted with multiplicity. Each satisfies $\widehat h(T)\ge \eta/(1+b^2)$. This proves the uniform positive lower bound in (1).

For any fixed number $k$ of distinct sufficiently large positive integers $b_i$ prime to $q$, the maps $P\mapsto[b_i]P$ on $\mathcal T_n$ are distinct from the identity and from one another for all sufficiently large $n$: no $b_i-\zeta b_j$ or $b_i-\zeta$ occurring here vanishes, and only a bounded $\lambda$-power divides any of them. Their products in (1) use disjoint sets of *ordered* differences in the full discriminant. At good places these are all integral. Applying (1) for each of the $k$ fixed directions gives a lower limit in (2) bounded below by $kc$ with $c>0$ independent of $k$. The limit is taken in $n$ before $k$ is increased. In the other direction $\log\|\mathcal D_{G,n}^S\|=O_G(M_n^2)$ follows from the uniform Weil height bound on $G$ at torsion and the height inequality for differences. No quadratic-rate lower bound follows from the fixed-direction argument.

## The external cost in the inverse coordinate

Assume the actual normalized third inverse $H_n$ is integral outside $S$. It is a primitive element of the same rational shell algebra for all large $n$. Let $\mathfrak d_n$ be the external denominator ideal for expressing that same element by a polynomial in the single primitive element $G(P_n)$: locally it is the least power of the maximal ideal which sends $H_n$ into $O_v[G(P_n)]$. Write $\mathcal D_{H,n}$ for its single-element power discriminant. For each fixed direction $b$ set $D_b=d(1+b^2)$. For high $n$ one has
$$
 \log\|(A_{b,n})^S\|\ \le\
     D_b\log\|\mathfrak d_n^S\|
       +\log\left\|\left(\prod_{P\in\mathcal T_n}
                    (H_n(P)-H_n([b]P))\right)^S\right\|.            \tag{3}
$$
For this inequality fix a good external place $v$ and split the étale shell in an unramified extension. A local generator of $\mathfrak d_n$ times $H_n$ is an integral polynomial in $G$. Consequently
$$
 v(G(P)-G([b]P))\le v(\mathfrak d_n)+v(H_n(P)-H_n([b]P)).
$$
One only needs this estimate for pairs where the left side is positive. The bound on their number is $D_b$, independent of the layer: the reduction of $G-G\circ[b]$ is nonzero of degree at most $D_b$, since $G$ has good nonconstant reduction and $\deg[b]=b^2>1$, even at places dividing $b$. Primitive points stay separated on the étale kernel. This proves (3). For any fixed list of $b$ as above, its last terms are again from disjoint ordered pairs of $\mathcal D_{H,n}$.

In particular, if $\log\|\mathfrak d_n^S\|=o(q^n)$, then $q^{-n}\log\|\mathcal D_{H,n}^S\|\to+\infty$. Conversely, if $\log\|\mathcal D_{H,n}^S\|=O(q^n)$, then $\liminf q^{-n}\log\|\mathfrak d_n^S\|>0$. In the latter implication one first chooses a fixed list long enough that the lower bounds in (1) exceed the proposed discriminant bound, and then applies (3). These are costs of **one-coordinate** interpolation on the original orbit. The exact same $H_n$ admits the simultaneous algebra of the fixed marked generators without that extra index. The argument supplies no new prime in the original $w$-coordinate denominator.
