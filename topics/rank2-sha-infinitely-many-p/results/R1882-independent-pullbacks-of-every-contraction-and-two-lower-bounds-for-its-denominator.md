# R1882 — Independent pullbacks of every contraction and two lower bounds for its denominator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-independent-pullbacks-of-every-contraction-and-two-lower-bounds-for-its-denominator.md)。以下保留全部证明正文。

# Independent pullbacks of every contraction and two lower bounds for its denominator

Keep $B_E$, the four small maps, $t,z$ and the weighted finite denominator $A_H(n)$ of [the algebraic-germ obstruction](../notes/2026-12-11-the-four-original-differences-over-algebraic-germs-and-an-adelic-radius-bound.md). Fix one nonempty product $a$ of the four maps. Write $\sigma F(z)=F(az)$ and let $H_k$ be the unique zero-constant formal solution of
$$
                          (\sigma-1)^k H_k=B_E,\qquad k\ge1 .
$$
These functions over $K$ have meromorphic continuations in $z$ of order at most two, in the quotient sense proved there. Put $H_0=B_E$. All conclusions below apply in particular to the third and fourth inverses with a fixed small multiplier.

Choose any infinite set of distinct rational primes $c$ outside $2,3,5,7$. Then
$$
                  \{H_k(cz): k\ge1,\ c\text{ in this set}\}            \tag{1}
$$
is algebraically independent over the full union of the isogeny function fields $\mathcal F$ of that calculation. One may include $c=1$. In the **original Néron coordinate**, for each individual $k\ge1$,
$$
 \boxed{\displaystyle
        \liminf_n\frac{A_{H_k}(n)}{\log n}\ge\frac14,\qquad
        \limsup_n\frac{A_{H_k}(n)}{\log n}\ge\frac12 .}                \tag{2}
$$
No contribution from any prescribed finite set of places is required for these two inequalities.

## 1. Many independent right hand sides

We first show that no nonzero constant linear combination of $B_E([c]P)$ for a finite selection is in $(\sigma-1)\mathcal F$. Recall the finite residue functional on individual rational functions from [the joint residue calculation](../notes/2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md). It uses the residues of the function times the invariant differential and weights on torsion supported over $2,3,5,7$. Its value on $B_E$ is nonzero, and on pullback by each of the four maps it is unchanged. The identity on weights is pointwise, since for each old supported $Q$ the sum of weights on its preimages under $[a]$ is $a$ times the weight at $Q$.

For $c>1$ use instead points $P$ such that $[c]P$ is supported at those old primes and the $c$-primary part of $P$ is nonzero. Give $P$ the old weight at $[c]P$. The same preimage identity holds since $[c]$ identifies the $[a]$ preimages bijectively and $[a]$ preserves nonvanishing on $E[c]$. No point outside this new support has an $[a]$ preimage inside it. Thus this functional kills $(\sigma-1)\mathbf C(E)$. It vanishes on all $B_E\circ[d]$ with $d\ne c$ in the list, as their poles have no $c$-part. On $B_E\circ[c]$ its value is $(c^2-1)/c$ times the old nonzero value, from the $c^2-1$ permitted preimages and scaling of the differential. This separates all the primes, after which the original functional separates $c=1$.

For the descent from $\mathcal F$, clear a common multiplication denominator $m$. The combination after $[m]^*$ is an ordinary rational difference by $a$. As in Section 1 of the algebraic-germ obstruction, peel off the four prime factors of the maps modulo the sum of their difference spaces and take normalized trace for the coprime part. We are left with the original combination in that sum, which the new functionals also kill. This proves the assertion.

## 2. Algebraic independence at all depths

In the field of complex Laurent series in $z$ the constants for $\sigma$ are exactly $\mathbf C$, and the constant term of any difference is zero. We record the elementary additive argument. Over a $\sigma$-stable subfield $L$ containing $\mathbf C$, let $\sigma y_i=y_i+g_i$ with $g_i\in L$. If the $y_i$ satisfy a polynomial relation over $L$, choose a monic relation with smallest leading monomial in graded lexicographic order. Applying $\sigma$ to its coefficients and substituting $Y_i+g_i$ gives a relation with the same leading term. Subtraction shows the two polynomials are identical. Its highest homogeneous part therefore has constant coefficients. In the next degree some coefficient of the directional derivative of this highest part is a linear combination of the $g_i$ with constant coefficients not all zero, since the highest part is nonconstant in characteristic zero. Comparing this coefficient expresses that combination as a difference in $L$.

Apply this first to $H_1(cz)$ and Section 1. Inductively take the field generated over $\mathcal F$ by the depths through $k-1$ for a fixed finite list of $c$. It is rational in these named variables by induction, and is stable in both directions since $\sigma H_j=H_j+H_{j-1}$. A relation at depth $k$ would give
$$
                       (\sigma-1)F=\sum_c d_c H_{k-1}(cz)
$$
in this field with constants $d_c$ not all zero. Partial differentiation with respect to any top variable $H_{k-1}(cz)$ commutes with $\sigma$, by the triangular formula. For $d_c\ne0$ this would give a difference equal to a nonzero constant in the Laurent field. This proves (1).

## 3. One denominator for all pullbacks

For each rational integer $c$ the formal series $t([c]P)$ in $t(P)$ is integral at every finite prime of the integral Weierstrass equation, including bad reduction by the formal group at the origin. Its constant term is zero. Thus the finite estimate (2) of the algebraic-germ obstruction for $H_k$ bounds all pullbacks in (1) at the same $k$, with **no factor for the number of pullbacks**. Any product contributing to a coefficient of degree $j$ uses a total of at most $j$ old indices. The same holds for pullback by $a$ outside a fixed finite set, using the integral CM endomorphisms at good places.

All fixed exceptional places separately contribute bounded amounts as $n$ grows. In the logarithmic coordinate the coefficients are those of $B_E(\exp_E z)$ divided by $(a^j-1)^k$. At any fixed finite place the numerator germ converges on a positive disk. The extra valuations are zero at primes of $a$ and $O_{\mathfrak l,a}(1+\log j)$ otherwise, by passing to a fixed power in the domain of the local logarithm, using $|a|_\infty>1$ to exclude torsion. Return to $t$ by a convergent local germ. This proves the boundedness including the fixed exceptional primes.

Take $s$ of the independent functions $H_k(cz)$. Repeat the coefficient pigeonhole proof of Section 2 of the algebraic-germ obstruction with the variables $t$ and these $s$ functions, and separate degrees $\le d=\lceil N^{1/(s+1)+\varepsilon}\rceil$. If $A_{H_k}(n)$ is not $O(\log(2n))$, the limsup assertion is immediate. Otherwise the same finite-ideal and archimedean bounds give a polynomial with integer coefficients of logarithmic size $o(N)$ and contact $M\ge N$, since $(d+1)^{s+1}$ exceeds $N$ by a power. Independence makes $M$ finite. The leading coefficient $c_*$ satisfies
$$
        -M A_{H_k}(M)\le\log|c_*|
            \le -M\log R+O_{s,\tau}(dR^\tau)+o(N),\qquad \tau>2 .
$$
The growth estimate uses only the fixed finite list of meromorphic functions. Set $R=M^\theta$ with $\theta\tau<1-1/(s+1)-\varepsilon$. Letting $\varepsilon$ decrease to zero and $\tau$ to two proves a limsup of at least $s/(2s+2)$. Now let $s$ increase. This gives the second bound of (2).

## 4. A quadratic contact estimate for the first inverse

Here the bound is needed at all sufficiently large truncations. Put $Y_0=H_1$ and $G=B_E$. There is a constant $C_a$ such that any nonzero $P\in\mathbf C[X,Y]$ of separate degrees at most $d\ge1$ satisfies
$$
                        \operatorname{ord}_0 P(t,Y_0)\le C_a d^2.     \tag{3}
$$
For a polynomial $F\in\mathbf C(E)[Y]$ put $m_Q(F)$ equal to the minimum order of its nonzero coefficients at $Q$, and $h(F)=-\sum_Q m_Q(F)$. By the Gauss lemma $h$ is additive on products and unchanged by scalar factors. It is nonnegative by comparison with any single coefficient. Define the excess at the origin to be
$$
               e(F)=\operatorname{ord}_0 F(Y_0)-m_O(F).
$$
This too is additive, nonnegative and scalar-invariant. All orders are finite by independence.

Take a monic irreducible factor $F$ of degree $r>0$ over $\mathbf C(E)$. Put $F^*=(\sigma F)(Y+G)$, acting on coefficients first. It is monic and has the same degree. It is coprime to $F$, since otherwise it would equal $F$ and comparison in degree $r-1$ would make $rG$ a rational difference, excluded in Section 1. At $O$ the integral translation by $G$ and its inverse preserve the minimum coefficient order, and the isogeny is unramified, so $m_O(F^*)=m_O(F)$. Also $e(F^*)=e(F)$ by the functional equation. Globally
$$
                h(F^*)\le (Na)h(F)+r\deg(G)_\infty
$$
by pullback of coefficients and the binomial expansion, with $(G)_\infty$ the pole divisor.

At each point the nonzero resultant of $F,F^*$ has valuation at least $r(m_Q(F)+m_Q(F^*))$. At the origin the bound improves by $e(F)$, because after locally normalizing the polynomials by their minimum valuations, the resultant is an integral polynomial combination of them, which can be evaluated at the integral germ $Y_0$. Summing valuations gives
$$
                  e(F)\le r\big((1+Na)h(F)+r\deg(G)_\infty\big).
$$
Apply this to all factors of $P(t,Y)$ with multiplicities. Its height is at most $d\deg(t)_\infty$, and $m_O(P(t,Y))\le d$ since $t$ is a parameter. Summation proves (3), including polynomials constant in $Y$.

## 5. No long gaps in the logarithmic denominator bound

For $H_1$ it suffices to consider any unbounded sequence of $n$ with $A_{H_1}(n)\le\log n$. Choose $d=\lfloor\sqrt{n/(2 C_a)}\rfloor$, increasing $C_a$ to at least one, and $N=\lfloor n^{1-\varepsilon}\rfloor$ for small fixed $\varepsilon>0$. The pigeonhole argument now costs logarithmic coefficient height $O(N^2\log n/d^2)=o(N)$, since only indices below $N$ are required. By (3) the actual order lies in $[N,n]$. Hence the same upper and lower bounds for its leading coefficient give
$$
          A_{H_1}(n)\ge \theta\log n-o(1)
        \qquad\text{if}\qquad \theta\tau<1/2-\varepsilon ,
$$
using $R=n^\theta$ and $\tau>2$. This proves the liminf bound as $\tau$ decreases to two and $\varepsilon$ to zero. Finally $H_1=(\sigma-1)^{k-1}H_k$, so the integral pullback argument gives $A_{H_1}(n)\le A_{H_k}(n)+O_{a,k}(1)$. This proves the assertion for every depth.

These lower bounds hold for a fixed multiplier even when it fails to generate the local unit group. At such primes a denominator can come from other characters. In particular the bounds do not count only primes certifying finiteness of the original usual primary.
