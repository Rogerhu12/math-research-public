# A positive-part second moment for all the true pole phases together

Work on the double-zero branch of [the simultaneous Taylor estimates](R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch.md). Write $H=h(J)$, $J=j(E)=A/B$ in lowest terms. Fix $K=\mathbf Q(\omega)$ for a primitive cube root $\omega$. Take the connected full marked curve $X=X(6)$ over $K$, using fixed symplectic components, and put $z=1/J$ as rational function. The two projections have Legendre and Hesse coordinates $\lambda,x$. Choose the cusp $c$ with $\lambda=0,x=\infty$ and put
$$
         f_i=(x-\omega^i)/(x-1)\quad(i=1,2),\qquad f_3=1-\lambda .
$$
Let $Y\to X$ be the smooth cover with $W_i^p=f_i$. Write $y$ for the lift of the actual marked point, $F=K(y)$, $d=[F:K]$. These degrees are bounded absolutely since the three roots exist in the marked field. At a place $w$ of $F$ over a pole with reduction to $c$ use the line of the three residue exponents of the $W_i$, allowing the zero vector as its own class. Write
$$
         m_l=\sum_{\substack{w\text{ over a pole at }c\\
                              \text{residue class }l}}
                    \frac{\operatorname{ord}_w(t)\log Nw}{[F:\mathbf Q]},
                       \qquad t=\lambda x ,
$$
where $Nw$ is the residue cardinality and $\operatorname{ord}_w$ is integer normalized. Each $t$ has order one at $c$ and $6\operatorname{ord}_w(t)=-\operatorname{ord}_w(J)$ there. Write $s_+=\max(s,0)$.

**Theorem.** Uniformly as $p$ increases through actual exceptional pairs in this branch,
$$
 \sum_l m_l=(1+o(1))H/72,\qquad
 \boxed{\displaystyle
 \sum_l\left(m_l-(1+o(1))\frac{H}{72p^2}\right)_+^2
               \le\left(\frac{11}{144d}+o(1)\right)p\log p\,H .} \tag{1}
$$
The error in the centering is a single number independent of the class. In particular
$$
             \sum_l m_l^2\ll H^2/p^2+p\log p\,H .
$$
It follows that the number of different classes and also of different rational primes carrying any fixed positive proportion of the mass are
$$
                          \gg\min\{p^2,H/(p\log p)\}.             \tag{2}
$$
The same argument works at each of the twelve cusps separately. We include the multiplicity at the actual point in the proof. A small solution of the auxiliary linear equations need not have nonzero value at that point.

## 1. The fixed curve and its local charts

The degree of $X\to\mathbf P^1_z$ is $72$ by the product action $S_3\times A_4$ on symplectic projective labels. The cusps are the twelve pairs of cusps, one for each binary and ternary pair, of width six. The other branch indices are three and two at the elliptic points, so $X$ has genus one by Riemann–Hurwitz. Use $c$ as origin. In terms of $s=1/x$ we have
$$
  z=\lambda^2(1-\lambda)^2/(256(1-\lambda+\lambda^2)^3)
          =s^3(1-s^3)^3/(27(1+8s^3)^3).
$$
Writing $\lambda=t s$ shows $s/t^2$ starts at $27/256$ by a simple implicit equation. Thus $t$ is the stated parameter and $f_i=1+O(t^2)$, integrally away from a fixed set of primes. The three cusp divisors are independent modulo large $p$, since the two ternary differences and the binary difference are independent under the product action. Consequently $[K(Y):K(X)]=p^3$ by geometric Kummer theory. The other eleven cusps are ramified, since at least one of the three orders is nonzero at each. Away from cusps the cover is étale in characteristic zero.

The local height sum on the fixed curve at each cusp is $H/72+O(\sqrt H+1)$. Indeed the difference of that cusp and $1/72$ times the pole divisor of $J$ has degree zero. On an elliptic curve its height is a fixed Néron–Tate linear pairing plus a bounded function, hence $O(\sqrt H+1)$ by Cauchy–Schwarz and height comparison. Equivalently one may use torsion of cusp differences. All finite poles are at $q\equiv\pm1\bmod p$, so avoid any fixed bad set for large $p$. At each fixed finite place the local height is bounded on $|J|\le1$, and the total archimedean cusp contribution is $o(H)$ by $\log B\sim H$ from [the split pole theorem](R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations.md) and its matched pole input. This proves the first part of (1). Denote the corresponding total finite weight at the eleven other cusps by $\beta H$, so $\beta=11/72+o(1)$.

## 2. An auxiliary section with derivative congruences

Choose a $K(z)$-basis $e_1,\ldots,e_{72}$ of $K(X)$ integral over $\mathcal O_K[z]$ by clearing denominators. Fix nonnegative real weights $r_l$ and positive $L,V$. For fixed $p$ and the given actual point let an integer $N$ tend to infinity. Use the section in function notation
$$
       P=\sum_{0\le a_i<p,\ b=1,\dots,72} W^a e_b
                   \sum_{k=0}^{\lfloor NL\rfloor} c_{abk} z^k ,
                \qquad c_{abk}\in\mathcal O_K .
$$
There are $M_0=72p^3(\lfloor NL\rfloor+1)$ independent coefficients.

At every lift of $c$ corresponding to a vector on line $l$ impose vanishing to order $\lceil Nr_l\rceil$. For the zero class impose it at the single lift. There are at most $pN\sum_l r_l+O_p(1)$ equations over $K$: write the Taylor rows at one representative in the cyclotomic basis $1,\ldots,\zeta_p^{p-2}$ and use conjugacy. For $p>3$ this basis works over $K$ since $K$ is ramified at three. The height cost of row $j$ after making it integral, measured by the log maximum of entries over embeddings, is at most
$$
                   \left(\frac{p\log p}{2(p-1)}+O(1)\right)j+O_p(1).
$$
In fact the three binomial expansions at $c$ use at most $\lfloor j/2\rfloor$ factors in total, so their $p$-denominator divides $p^{\lfloor j/2\rfloor+v_p(\lfloor j/2\rfloor!)}$. Away from $p$ binomial coefficients of integral local exponents are integral; fixed bad denominators of the series are bounded by a fixed exponential in $j+1$ by the simple local equations or a fixed integral rescaling. At infinity use a fixed small circle with $|z|<1$, bounded $e_b$ and analytic branches of $f_i^{a_i/p}$, so the bound is uniform in $k$ and $a_i/p\in[0,1]$. Expanding the root of unity in the indicated basis uses only coefficients $0,\pm1$. Thus the sum of row costs is at most
$$
                  A_p N^2\sum_l r_l^2+o_N(N^2),\qquad
                        A_p=(1+o_p(1))p\log p/4 .                 \tag{3}
$$

Take a fixed $K$-rational local parameter at the origin of $X$ with unit differential outside a fixed bad set. Use its translate $u$ at the image of $y$, lifted to $Y$ at $y$. At every place $w$ above a pole at one of the other eleven cusps, impose the further congruences
$$
                         [u^j]P\in\mathcal O_{F_w},
                               \qquad 0\le j\le\lfloor NV\rfloor . \tag{4}
$$
At such a place put $m_w=-\operatorname{ord}_w(J)/6$. Each entry before imposing (4) has order at least $-(j+C_p)m_w$. Indeed in a cusp coordinate $t_w$ each $f_i=t_w^{a'_i}g_i$ for a fixed unit $g_i$. The translated expansion of $t_w$ has integral coefficients and constant term of order $m_w$. The ratios of the roots to their central values expand by binomial series with exponents integral at this place since $w\nmid p$. Each positive-order factor from $t_w(u)/t_w(0)-1$ loses at most $m_w$, and the prefactors cost $O_p(m_w)$. The $e_b,z$ are integral regular at this cusp. Good integral charts and translations exist uniformly after excluding finitely many primes by spreading out the fixed curve and functions. Therefore each congruence costs at most $(j+C_p)m_w\log Nw$ in log index. Summing and dividing by $[K:\mathbf Q]$ gives cost at most
$$
                           d\beta H V^2 N^2/2+o_N(N^2).            \tag{5}
$$

Denote the log maximum over all archimedean embeddings of all coefficients, with one included, by $h_c$. If $L>\sum r_l/(72p^2)$, there is a nonzero solution satisfying
$$
          h_c\ \le\
          N\frac{A_p\sum r_l^2+d\beta H V^2/2}{72p^3L-p\sum r_l}
                   +o_N(N).                                      \tag{6}
$$
Indeed take a coefficient box in an integral basis of $K$, of side $\exp(h)$ up to a constant. Each exact integral row of cost $a$ has at most $\exp([K:\mathbf Q](h+a+O(\log M_0)))$ outputs by lattice counting. For the congruences use the finite quotients in (5). When the input count exceeds their product take the difference of two inputs with identical outputs. Letting the excess in $h/N$ tend to zero proves (6), since $O(M_0\log M_0)=o_N(N^2)$. Basis independence gives $P\ne0$ as a function.

## 3. Bounding its actual multiplicity

Put $v=\operatorname{ord}_y P$. We have
$$
                          d v H\le 72p^3 h_c+O_p(\log(N+2))        \tag{7}
$$
with the other parameters fixed. In fact
$$
               z^{C'_p}\operatorname{Norm}_{K(Y)/K(z)}P
$$
is a nonzero polynomial for a fixed exponent clearing possible poles over $z=0$. Its logarithmic Mahler height, using Gauss norms at the finite places and circle means of log absolute value at infinity, is at most the right side of (7). At finite places use the Gauss valuation and its extensions: the coefficients are integral, $z$ is a unit, and the finitely many basis monomials have bounded Gauss sizes at a fixed $p$, integral outside finitely many places. The ultrametric estimate introduces no factor growing with $N$. On $|z|=1$ all the basis monomials are bounded on the compact preimage, so only the number of terms contributes extra log growth. This explains the use of $z$ itself for the long polynomial part. The rational value $1/J$ is a root of multiplicity at least $dv$ since all $d$ distinct conjugates occur and this is an unramified fiber. Mahler height is additive under products, nonnegative by the product formula on a leading coefficient, and the linear factor has height $H$. This proves (7).

It follows from (6) and (7) that $v\le\lfloor NV\rfloor$ for sufficiently large $N$ provided
$$
      V\left(L-\frac{\sum r_l}{72p^2}\right)>
                     \frac{A_p\sum r_l^2}{dH}+\frac{\beta V^2}2 . \tag{8}
$$
This implication permits using (4) for the first **nonzero** Taylor coefficient without assuming $v=0$.

## 4. The product formula for this coefficient

Write $b_*=[u^v]P\ne0$. At each primary place $w$ of class $l$,
$$
                       \operatorname{ord}_w b_*
                          \ \ge\ \lceil Nr_l\rceil\,\operatorname{ord}_w t .
$$
Indeed lift the residues of the $W_i$ to the corresponding roots of unity in the local field. The centered expansions give the actual branch by uniqueness for principal units, since these places do not divide $p$. The Taylor series in $t$ has integral coefficients, is divisible by $t^{\lceil Nr_l\rceil}$, and the quotient vanishes at $t(y)\ne0$ to order $v$. It is therefore divisible by $(t-t(y))^v$ with integral power series quotient, by repeated convergent division since $|t(y)|<1$. The coordinates $u$ and $t-t(y)$ have unit relative tangent there. At the other pole places the coefficient is integral by (4).

Here are the remaining bounds, to track uniformity when $v$ is large. At good finite places with integral $J$, use the regular frame
$$
                          J^{\lfloor NL\rfloor+C}P
$$
with a fixed integer $C$ for which $J^C e_b$ is regular over the finite $J$-line. Such $C$ exists by the pole condition on $e_b$. Since $P$ vanishes through order $v-1$ the leading coefficient changes just by the value of this factor. The translated expansions of $J,J^C e_b$ and the units $f_i$ are integral there on the good integral chart. The $p$-root expansions are integral except over $p$, where the binomial denominators through degree $v$ cost at most $vp/(p-1)$ in rationally normalized valuation. Thus the finite height contribution outside pole places is bounded by the corresponding sum for $(\lfloor NL\rfloor+C)\log^+|1/J|$ plus $O(v\log p)$ and the fixed bad-place costs.

At each fixed bad prime, $J$ is integral for sufficiently large $p$. There are only finitely many possible local fields of bounded degree up to isomorphism. The preimage of $|J|\le1$ in each is compact away from the cusps. On discs of a fixed positive radius in translated parameter, the functions $J,J^C e_b$ are bounded and the ratios of the $f_i$ to their central values lie in the principal units. This follows by compactness and the nonvanishing of the $f_i$ there. The root series are bounded since these residue characteristics differ from $p$, and the central monomials $W^a$ are uniformly bounded since $0\le a_i/p\le1$. The extra log cost is $O(NL+v+1)$ by the coefficient estimate on these discs. The constants here are independent of $p$.

At infinity, away from fixed small cusp neighborhoods use the same regular frame and fixed-radius discs with bounded functions and root branches (shrink the discs so the individual unit ratios are close to one). Near a cusp use $P$ directly and discs of radius a fixed small multiple of the absolute value of a cusp parameter. The roots to powers $a_i$ cost only $O(1+\log^+|J|)$ by the fixed cusp orders and $0\le a_i/p\le1$. The number of terms contributes $O(\log M_0)$. Cauchy's estimate therefore gives, besides $h_c$ and the contribution of $(\lfloor NL\rfloor+C)\log^+|1/J|$, at most
$$
             O\left(NL+\log M_0+(v+1)(1+\log^+|J|_\infty)\right).
$$
All absolute values use the usual normalized weights. In particular the extra cost per unit of $v$ is $o(H)$ uniformly, since $\log^+|J|_\infty=o(H)$ and $H\gg p^2\log p$.

By (6) and (8), $h_c/N\le d H V/(72p^3)+o_N(1)$. Apply the product formula to $b_*$ and let $N\to\infty$ first. We conclude
$$
                    \sum_l r_l m_l\le LH+o_p(1)(L+V)H             \tag{9}
$$
whenever (8) holds. Here the error factor after taking this limit is independent of $r,L,V$, by the bounds just given and $d=O(1)$.

## 5. Optimization

For nonzero $r$ put $L_0=\sum r_l/(72p^2)$. Take $V=(L-L_0)/\beta$ and let $L$ decrease to
$$
                       L_0+\sqrt{2\beta A_p\sum r_l^2/(dH)}
$$
from above. Inequality (9) gives
$$
  \sum_l r_l\left(m_l-(1+o(1))\frac H{72p^2}\right)
   \le (1+o(1))\sqrt{\frac{\beta}{2d}\,p\log p\,H\sum_l r_l^2}.
$$
Use the positive parts of the parentheses as the weights, with the uniform centering error taken as an upper bound. This proves (1). The number of lines plus the zero class is $p^2+p+2$, giving the ordinary second moment by the elementary square inequality. Cauchy–Schwarz gives (2), since each rational prime supplies at most $[F:\mathbf Q]$ places. This bounds the concentration of the total mass, and still allows a distribution on the scale of the number of all projective lines.
