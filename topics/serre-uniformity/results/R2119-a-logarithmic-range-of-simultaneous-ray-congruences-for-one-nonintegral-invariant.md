# A logarithmic range of simultaneous ray congruences for one nonintegral invariant

Fix $0<\epsilon<1/4$. Let $p$ be a sufficiently large actual nonsplit-normalizer prime of a non-CM curve over $\mathbf Q$ with nonintegral $J$. Use the [real cyclotomic order matrix and the simultaneous oriented ideal](R2119-a-common-order-bound-for-groups-of-oriented-pole-classes-in-real-cyclotomic-ray-fields.md), namely
$$
 \mathcal C=\mathbf F_p^\times/\{\pm1\},\qquad F=\mathbf Q(\zeta_p)^+,\qquad
 (Mw)_h=\sum_i v_{hi}w_i,\qquad
 \mathfrak A=\prod_{q}\mathfrak q^{m_q},\quad
 \mathfrak A_h=\sigma_h^{-1}\mathfrak A,\qquad m_q=-v_q(J)/p .
$$
The product runs over all true poles, oriented by the fixed reference orders $v_i$ of $y^2-\lambda_0 x^2$ at the chosen primes $\mathfrak q$. Set $s=|\mathcal C|$. In each such embedding take the second label $a_q$ as in [the oriented denominator theorem](R2119-one-invariant-per-oriented-denominator-at-every-sufficiently-large-coefficient-prime.md), §1, so that $a_q$ is the class of a square root of $\lambda/\lambda_0$. Write
$$
           \mathfrak A(a)=\prod_{a_q=a}\mathfrak q^{m_q}.
$$

**Theorem.** For every integer $1\le l\le(1/4-\epsilon)\log_2 p$, there is a family $\mathcal W_l$ of at least $c\,p/4^{l-1}$ nonzero weights $w\in\{0,\pm1\}^{\mathcal C}$ with at most eight nonzero entries each, all of sum zero and with $(Mw)_1=0$. Here $c>0$ is absolute. All supports are pairwise disjoint even across different $l$, and the weights can be chosen independently of the curve. Form
$$
        Z(w)=\prod_i V_i^{w_i},\qquad
        G(w)=\prod_i \left(\prod_{[y^2]=i}(1-\zeta_p^y)^{12}\right)^{w_i},
        \qquad
        \mathfrak I(w)=\prod_{h\ne1}\mathfrak A_h^{(Mw)_h}
$$
using the exact products at exponent twelve. Then $G(w)$ is a unit, and for $w\in\mathcal W_l$
$$
      (Z(w))=\mathfrak I(w),\qquad
             Z(w)/\sigma_aG(w)\equiv1\bmod\mathfrak A(a)^l
                                   \quad\text{for every }a.           \tag{1}
$$
For $p\equiv1\bmod4$ we have $G(w)=1$, so that
$$
                             Z(w)\equiv1\bmod\mathfrak A^l .           \tag{2}
$$
In particular (2) uses one modulus including every pole without an assumption on the second labels. The ideals in (1) are multiplicatively independent over all the indicated weights and levels. Their exponents have absolute value $O(p^{3/2})$.

There is a nonzero integer $N(w)$ with $\log |N(w)|\ll p$ depending only on the coefficient data. Whenever $m_q>v_q(N(w))$ the precise depth is
$$
     v_{\mathfrak q}\big(Z(w)/\sigma_{a_q}G(w)-1\big)
                =l m_q+e_q(w),\qquad
       0\le e_q(w)\le v_q(N(w)),\qquad
                 \sum e_q(w)\log q\ll p .                           \tag{3}
$$
The total $\sum m_q\log q$ omitted by this condition is $O(p)$ for each weight. At any one $l$, the corresponding first nonzero coefficient vectors, viewed as elements of $F$ in the reference frame, are linearly independent over $\mathbf Q$.

## 1. The number of colors with a specified first row

Use $\chi$ for the quadratic character of $\mathbf F_p$ extended by zero. Put
$$
        I_j=\{[z^2-\lambda_0 j^2]:z\in\mathbf F_p\},\qquad
        B_l= I_l\setminus\bigcup_{j=1}^{l-1} I_j .
$$
If $p\equiv1\bmod4$, delete from $B_l$ all square classes in $\mathcal C$ as well. The resulting sets, still denoted $B_l$, are disjoint. Uniformly in the indicated range,
$$
       |B_l|=\frac{p}{2g}\cdot\frac{3}{4^l}+O(l\sqrt p),
                       \qquad g=\gcd(2,s).                            \tag{4}
$$

Indeed, on a lift $t\in\mathbf F_p^\times$ of a color, the condition $[t]\notin I_j$ says that both $\lambda_0 j^2+t$ and $\lambda_0 j^2-t$ are nonsquares, excluding zero. When $g=2$ the extra condition is $\chi(t)=-1$. For $j\le l$ all the $2l$ roots of the linear polynomials are distinct and nonzero since $2l^2<p$. Adjoin the root zero for the extra condition if needed. Prescribing the signs of any such list of $b$ factors counts $p/2^b+O(b\sqrt p)$ values: expand the product of $(1\pm\chi)/2$ away from the roots, use the Weil bound $(d-1)\sqrt p$ on a product of $d$ distinct linear factors, and allow $O(b)$ exceptions at the roots. Subtract the count avoiding the first $l$ rows from the count avoiding the first $l-1$ rows and divide by two for signs. This gives (4). In particular $|B_l|\gg p/4^{l-1}$ since $4^l\le p^{1/2-2\epsilon}$.

The orders $v_i$ are integers of size $O(p^{3/2})$ by [the conic estimates](R2119-a-finite-pole-count-for-every-large-coefficient-prime-over-the-common-real-cyclotomic-field.md) and [the quadratic sum cancellation](R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count.md). Until fewer than half of $B_l$ remain, choose two distinct four-element subsets with equal sum of $v_i$ from the remaining colors. Such a pair exists since the number of subsets is $\gg p^{2+8\epsilon}$ whereas there are only $O(p^{3/2})$ possible sums. Take the difference of their indicator vectors as a weight and remove its support. This produces the families and proves the asserted support, size and order properties.

## 2. Local order and independence

For the reference diagonal norm and parameter $T$, the product of the colors with weights $w$ has no initial monomial by $(Mw)_1=0$. For $1\le j<l$ every factor of positive degree $j$ in a Siegel product would have its color in $I_j$, from the rows $x=j$ and $x=p-j$. Neither can occur. The $x=0$ row contributes its leading coefficient and then only degrees at least $p$. At degree $l$ the two rows give the same sum by simultaneous negation of both coordinates. Hence after removing $G(w)$ the series is
$$
              1+D_l(w)T^l+O(T^{l+1}),\qquad
              D_l(w)=-24\sum_{z\in\mathbf F_p}
                              w_{[z^2-\lambda_0l^2]}\zeta_p^z .      \tag{5}
$$
The absence of smaller degrees is factor by factor and remains true for negative weights. After extracting the leading term all coefficients are integral. In the normalized frame at $q$, scaling the second coordinate by $a_q$ changes $G(w)$ and $D_l(w)$ to their $\sigma_{a_q}$ conjugates and still excludes all rows below $l$. The parameter has valuation $m_q$. This proves the congruences. For $g=2$ every selected color has empty leading product by construction. For $g=1$ the common leading valuation above $p$ cancels since the weights sum to zero.

For fixed $l$ any rational combination of the $D_l(w)$ that vanishes has a constant coefficient list in $z$ by the prime cyclotomic polynomial. This constant must be zero: if the weights give the same value at every represented color, they give that value throughout $I_l$, vanish off $I_l$, and have sum zero. The combination of weight vectors is therefore zero. Their supports are disjoint and nonempty, proving linear independence. Each $D_l(w)$ is real and integral and has absolute value at most $24\cdot 8\cdot 4$ at every embedding since there are at most four roots per color. Take $N(w)=|\mathrm N_{F/\mathbf Q}D_l(w)|$. In (5) the first term of positive degree has strictly smaller valuation than the tail when $m_q>v_q(N(w))$. This proves (3) and the bound on omitted mass.

Finally the orders and conjugacy of the products give exactly the ideal equality in (1), with no factor over $p$ by the zero sum. The ideals $\mathfrak A_h$ have pairwise disjoint supports since the poles split completely and there is at least one pole. The order matrix is injective on the augmentation lattice by §1 of the real cyclotomic order theorem. Hence the independence of the weights across all levels implies that of the ideals, as claimed.
