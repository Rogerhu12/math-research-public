# Both exact halving fields over a fixed field unramified outside six

**Proved.** For every divisor $d$ of the original odd half index let $x_d,y_d,z_d,j_d,s_d,e_d$ and $U_d$ be as in the [quadratic-twist construction](../notes/2026-12-08-quadratic-twists-at-the-divisors-of-the-original-half-index.md). Write $P_d=[U_d-\infty]$ on $J^{(e_d)}=\operatorname{Jac}(y^2=x^5-48e_d^4x)$ and $T=[(0,0)-\infty]$. Thus $x_d,y_d$ are the two coprime positive order-labelled factors of $B_d^*$ and $(B_d^*,6)=1$.

There is a single finite Galois field $M/\mathbf Q$, unramified at every finite prime outside $\{2,3\}$, that works simultaneously for all original curves, primes, endpoints and divisors. Over $M$, with the five finite roots labelled as below, the complete two-descent vectors are
$$
\begin{array}{c|cc}
 &\text{root }0 &\text{each of the other four roots}\\\hline
 P_d &[1]&[y_d]\\
 P_d+T &[1]&[x_d]\\
 T &[1]&[x_dy_d].
\end{array}                                                        \tag{1}
$$
Here the brackets on the right denote square classes in $M$. The field of definition of **any** half of each of the three classes, taken over $M$, is respectively
$$
 M(\sqrt{\operatorname{sf}(y_d)}),\quad
 M(\sqrt{\operatorname{sf}(x_d)}),\quad
 M(\sqrt{s_d}).                                                     \tag{2}
$$
Consequently $P_d$ is divisible by two over $M$ exactly when $y_d$ is an integer square, and $P_d+T$ is divisible by two over $M$ exactly when $x_d$ is an integer square. If the two factors are both nonsquares their two halving fields are distinct quadratic extensions with compositum of degree four over $M$.

## The field independent of all pole primes

Let $K=\mathbf Q(i,\sqrt[4]{3})$, the splitting field of $t^4-3$, and write $\alpha_1,\ldots,\alpha_4$ for its four roots. This field is unramified away from $2,3$ by the polynomial discriminant. Let $S$ be the primes of $K$ over $2,3$, and put
$$
 V=\{[a]\in K^\times/K^{\times2}:v_{\mathfrak q}(a)\ \text{is even for all }\mathfrak q\notin S\},
 \qquad M=K(\sqrt{a}:[a]\in V).
$$
The kernel of the map from $V$ to the two-torsion of the $S$-ideal class group, obtained by halving the valuations outside $S$, consists of the $S$-units modulo squares. Both groups are finite by finiteness of the class group and the unit theorem. Thus $M$ is finite. The construction is invariant under $\operatorname{Gal}(K/\mathbf Q)$, so $M$ is Galois over $\mathbf Q$. At an odd residue prime of $K$ not in $S$, an element of even valuation gives a trivial or unramified quadratic extension. This proves the asserted ramification bound. In particular $M$ contains the square roots of $-2$ and of each $-2\alpha_i$.

For fixed $d$ suppress the subscript; put $t=(j-1)/4$. The four algebraic integers $\beta_i=y+3^t\alpha_i x$ have product
$$
             \prod_i\beta_i=y^4-3^j x^4=-2z^2 .
$$
At a prime $\mathfrak q\notin S$, at most one $\beta_i$ is divisible by $\mathfrak q$. If $q\mid x$ then all the $\beta_i$ are units by coprimality. In the remaining case $3^t x$ is a unit there, as is every difference $\alpha_i-\alpha_k$, by the polynomial discriminant. The product identity now gives even valuation of each $\beta_i$ at every such prime. Hence all their square roots lie in $M$. No bounds on $z$ or on its prime divisors enter this step.

## Complete two-descent vectors

For a monic squarefree quintic with all roots rational over a field of characteristic zero, the five evaluations $x-a_i$ on a divisor class give the Kummer map modulo two. They embed the quotient by two into the five square-class groups, with square product. Under the identification by the labelled roots, these are the cohomological Kummer coordinates via $J[2]\simeq\ker(\mu_2^5\to\mu_2)$. The odd number of factors splits the product map. For a class $[(a,b)-\infty]$ which is away from the finite roots the vector is $([a-a_i])_i$. At a root the missing coordinate is the class of the derivative there, and the other coordinates are the ordinary differences. [E. F. Schaefer, *2-descent on the Jacobians of hyperelliptic curves*, J. Number Theory 51 (1995), 219–232](https://www.sciencedirect.com/science/article/pii/S0022314X8571044X)

The roots on the twist are $0,2e\alpha_1,\ldots,2e\alpha_4$. Its marked point has abscissa $u=-2s\,y/x$ and $s=\operatorname{sf}(xy)$. Its first component is trivial over $M$, since $s\,y/x$ is rational square and $\sqrt{-2}\in M$. At the remaining roots,
$$
         u-2e\alpha_i=-2(s/x)(y+3^t\alpha_i x)=-2(s/x)\beta_i .
$$
Thus all four components equal $[s/x]=[y]$. For $T$, the first component $[-48e^4]=[-3]$ is trivial over $K$, and the other four are $[-2e\alpha_i]=[e]=[s]=[xy]$ over $M$. Multiplicativity yields the row of $P_d+T$ and proves (1).

For any class $A$ in (1) choose a half $H$ over an algebraic closure. As all of $J^{(e)}[2]$ is rational over $M$, the Kummer cocycle $\sigma\mapsto\sigma H-H$ is a homomorphism on $G_M$ and is independent of the chosen half. Its kernel fixes its precise field of definition. In the five coordinates, a row $(1,c,c,c,c)$ identifies this kernel with the kernel of the quadratic character of $c$. This proves (2). A squarefree rational integer supported on primes outside six stays nonsquare in $M$ unless it is one, because the valuations at its prime divisors remain odd. The disjoint supports of $\operatorname{sf}(x_d)$ and $\operatorname{sf}(y_d)$ give the degree assertion.

## Comparison with the fixed Selmer group

Write $J=J^{(1)}$. The labelling of the roots identifies the two-torsion Galois modules of all the twists, so all the cohomology classes in (1) lie in the same $H^1(M,J[2])$. For every finite set $W$ of rational primes away from six, the map
$$
 \mathbf F_2^W\longrightarrow H^1(M,J[2])/\operatorname{Sel}_2(J/M),\qquad
 (n_q)_{q\in W}\longmapsto(1,c,c,c,c),\quad c=\prod_{q\in W}q^{n_q}
                                                                    \tag{3}
$$
is injective. If the vector is nonzero, choose a prime $q$ with $n_q=1$. At any prime of $M$ above $q$, $M/\mathbf Q$ is unramified and the character of $c$ is ramified (its valuation is odd). The fixed $J$ has good reduction there, since the discriminant of $x^5-48x$ has prime support $\{2,3\}$. For good reduction and residue characteristic different from two every local Kummer class of a local point is unramified: multiplication by two on the abelian scheme is finite étale, so a half lifts over an unramified extension. This excludes the displayed ramified class from the fixed Selmer group, proving (3).

In particular the dimension of the span of all the classes $P_d,P_d+T$ in this fixed cohomology quotient is exactly the binary matrix rank of the rational prime valuation vectors of $y_d,x_d$ modulo two. The column set may be restricted to $\mathcal U=\{q\mid b:v_q(b)\text{ odd or }q\mid N\}$ by formal lifting. Its rank is at least the number $m$ of primes $r\ge5$ dividing $N$: at each such $r$ one of $x_r,y_r$ contains the odd-valuation witness in $B_r^*$, and the supports of $B_r^*$ for distinct $r$ are disjoint by reduction order. This identifies the precise loss in comparing the rational points on the varying twists to the fixed Selmer group. The nonzero pole characters survive in the quotient by that group, whereas they are Kummer classes of the actual twists themselves.


## Verification of the complete Kummer identification

The full source was read at immutable commit `6851c16d638f12aa01ae408355a76eac78b78f74`, blob `3394dbe2c0901e74482558097508c8dd8186a053`. The root checked the finite `S`-squareclass construction, the noncollision of the four factors away from six, all three complete descent vectors, and their exact splitting fields. It also checked the unramified local Kummer condition and the resulting injection modulo the fixed Selmer group. The previously proved [Fibonacci construction](R2117-fibonacci-many-twists-at-the-original-half-divisors.md) and [all-divisor odd valuations](R2117-odd-valuations-at-all-divisors-of-an-original-half-index.md) supply the stated actual point and marker hypotheses.

For clarity, in this application the cohomological coordinates are injective, rather than merely a quotient sometimes called a fake descent. For the five rational finite roots let `D_i=[(a_i,0)−infinity]`. They generate `J[2]` with the single relation `sum D_i=0`. The nondegenerate Weil pairing sends a two-torsion point `Q` to `(e_2(Q,D_i))_i` and identifies `J[2]` with the kernel of the product map on `mu_2^5`. The product map splits by the diagonal because the number of factors is odd. It consequently remains injective on `H^1`, so every coordinate character of a Kummer class has been retained. The rational point at infinity ensures that the rational divisor classes used in evaluation have rational divisor representatives.

The evaluation of `x−a_i`, whose divisor is `2D_i`, agrees with that cohomological map by Weil reciprocity. This is precisely the identity proved in Schaefer, [Computing a Selmer group of a Jacobian using functions on the curve](https://arxiv.org/pdf/1507.08325), §2.2, Proposition 2.2 and Theorem 2.3 (author's corrected version of the 1998 paper); the root read both statements and their proofs directly. The original 1995 paper cited above gives the odd-degree hyperelliptic setting. At a root one uses the leading unit, giving the derivative coordinate, and at infinity its square-normalized leading unit. Thus the five characters used to determine the kernel of the half-point cocycle are the complete ones. Since every two-torsion point is rational over `M`, adding one to a half changes none of its Galois differences; the asserted field belongs to every half, not just to one conveniently chosen half.

The varying quadratic twists have their own local Selmer conditions. The surviving pole vectors in the quotient by `Sel_2(J/M)` explicitly record the failure of a transfer to the single untwisted Selmer group. This does not bound the number of pole primes or the rank over the varying halving extensions, and it does not force a rational original half. Those original requirements remain in [open.md](../open.md) and [GAPS.md](../GAPS.md).
