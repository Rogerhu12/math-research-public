# A power bound for all ordinary nonsplit errors in the odd free matching

Use the two gluings, profiles and actual values $W_\tau$ of [the all-height free product theorem](R2119-all-height-free-theta-product-rank-by-eliminating-one-angle.md), with $H=h(j(E))$.

**Theorem (proved).** At $q>7$, $q\nmid fp$ of potentially good ordinary reduction, splitting in $K$ but not completely in $K\mathbf Q(E[2])$, take one normalized valuation above each rational prime. Then
$$
                   \sum_{\rm profiles}\sum_{\tau}\sum_q
                             |v_q(W_\tau)|\log q\le p^{5/6+o(1)}.     \tag{1}
$$
After deleting all such primes, there remains a matching of profiles to distinct potentially good primes of cardinality at least
$$
                   p^{-o(1)}\min\{\sqrt p,\ H/p^{5/6}\}.
$$
In particular this is at least $p^{1/6-o(1)}$ at every height, and $p^{1/2-o(1)}$ when $H\ge p^{4/3}$. Each match is witnessed by a vanishing free mark. Every matched prime splits in $K$, and either splits completely in $K\mathbf Q(E[2])$ or is a supersingular product case.

## 1. The diagonal count

We count the two equations of [the one-edge reduction](R2119-the-one-edge-ordinary-products-and-two-variable-binary-forms.md) with all coefficients fixed in their respective finite sets. The first is
$$
                       Cp=Arx^2+Bsy^2+Ersz^2 .
$$
Here $r,s>0$ and $z\ne0$. The cases with $xy=0$ have already been handled there at cost $p^{1/2+o(1)}$. Interchange the variables and the fixed coefficients if needed to take $r\le s$. In dyadic ranges $r\asymp R$, $s\asymp S$, $R\le S$, fixing $r,x$ costs $O(\sqrt{pR})$. Then $s$ divides the positive difference $Cp-Arx^2$ and the remaining positive binary form $By^2+Erz^2$ represents the quotient in at most $p^{o(1)}$ ways. Indeed multiply by $B$ to obtain the norm of $By+z\sqrt{-BEr}$ and count principal ideals in the maximal order. The number of ideals of norm $m$ is bounded by the divisor function and at most six units occur. This estimate is uniform in the coefficients in the indicated range.

A second count fixes $x,y,z$ at cost $O(p^{3/2}/(RS))$. Then
$$
          (Erz^2+By^2)(Esz^2+Ax^2)=ECp z^2+ABx^2y^2
$$
has at most $p^{o(1)}$ factorizations, each fixing $r,s$. Taking the first count if $R\le p^{2/5}$ and the second otherwise gives the bound $p^{7/10+o(1)}$ after summing the dyadic ranges.

## 2. The nonsquare count

The other equation is
$$
           Cp=A(rx^2+2bxy+cry^2)+B(cr^2-b^2)z^2
$$
with $c$ a fixed positive nonsquare, $cr^2-b^2\asymp r^2$, $r>0$ and $z\ne0$. In a dyadic range $r\asymp R$ the two eigenvalues of the binary form are comparable to $R$. Fixing $r,b,z$ therefore costs $O(R\sqrt p)$, since $|b|\ll R$ and $|z|\ll\sqrt p/R$. The remaining representations cost $p^{o(1)}$ by the same imaginary quadratic ideal argument applied to
$$
                   (rx+by)^2+(cr^2-b^2)y^2 .
$$
Here $(x,y)\ne(0,0)$.

Alternatively fix $x,y,z$ at cost $O(p^{3/2}/R^2)$. Completing both squares gives
$$
 \begin{aligned}
       &(2Bc r z^2+A(x^2+cy^2))^2-c(2Bb z^2-2Axy)^2\\
       &\hspace{25mm}=4BcCp z^2+A^2(x^2-cy^2)^2 .
 \end{aligned}
$$
The right side is positive and polynomially bounded. In the fixed field $\mathbf Q(\sqrt c)$ it supplies $p^{o(1)}$ ideals. For each principal one the generators with both real embeddings bounded by a fixed power of $p$ cost $O_c(\log p)$, since neither absolute value can be smaller than the reciprocal of that bound and the unit logarithms form a discrete lattice. Each choice determines $r,b$. Taking the first count up to $R=p^{1/3}$ and the second above proves the bound $p^{5/6+o(1)}$.

By [the connected count](R2119-counting-connected-ordinary-triples-over-the-two-odd-scalar-gluings.md), the bounded discriminants and connected graphs contribute at most $p^{1/2+o(1)}$ pairs. The remaining one-edge possibilities have bounded multiplicity in the two counts, and the zero-edge case gives no error. The [ordinary projector trace bound](R2119-an-ordinary-triple-trace-bound-for-both-odd-free-theta-gluings.md) now gives (1).

## 3. Keeping the large-prime matching

Choose one gluing per profile as in §2 of the free product theorem and retain separated depths. This gives $m=p^{1/2+o(1)}$ profiles, with each nontrivial quotient of different zero-one digit products having height at least $c H/\sqrt p$ for absolute $c>0$ by [the binary digit argument](R2119-bounded-ordinary-discriminant-at-cubic-binary-actions-on-the-free-triple.md). Retain the half with smallest discarded cost in (1). Each then costs at most $p^{1/3+o(1)}$. Keeping the maximum number allowed by the further constraint that the total discarded cost is below $cH/(2\sqrt p)$ retains at least
$$
                         p^{-o(1)}\min\{\sqrt p,H/p^{5/6}\}
$$
profiles. This tends to infinity at a polynomial rate since $H\gg p$.

As all values have norm one in the imaginary quadratic field, their full weighted valuation norm is twice the height. Thus the projected digit products are still separated by $\gg H/\sqrt p$ in a ball of radius $O(mH)$. Packing loses only a logarithmic factor in dimension. Removing the boundedly many primes excluded at the outset then taking a nonzero term of a maximal minor proves the asserted matching and its geometric alternatives.
