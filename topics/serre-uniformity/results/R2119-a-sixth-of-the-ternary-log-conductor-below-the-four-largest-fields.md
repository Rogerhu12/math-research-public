# A sixth of the ternary log conductor must lie below the four largest rotation groups in weight

Use $P,V,T,M$ as in [the bounded-rank theorem at transition](R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition.md). Take a noncube $J$. Order the products $P_K$ of all selected levels by field in decreasing order, adjoining ones if necessary. Let $P_{\rm tail}$ be the product outside the four largest fields.

**Theorem (proved).** There are absolute $a,b>0$ such that for all sufficiently large $P$ with $VT\le P^{2+b}$,
$$
                   P_{\rm tail}\ge T^{1/6+a}\ge P^{1/48+a/8}.         \tag{1}
$$
In particular at least five actual fields of class number greater than one each carry a fixed positive fraction of the total logarithmic weight. Their sign rank is at least four.

## 1. The only possible short relation

Pass to a sequence with $P\to\infty$ and $VT=P^{2+o(1)}$, and suppose
$$
              R=\lim\log_P P_{\rm tail}\le t/6,\qquad
              t=\lim\log_P T>1/8 .
$$
The strict lower bound is from [the explicit eighth-power theorem](R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition.md). By the bounded-rank theorem we can pass to fixed numbers of fields, fixed sign relations and convergent weights, and discard fields of limiting weight zero. This includes discarding $M$ itself if selected. The product left has logarithm $1-o(1)$ in base $P$. The first four fields all have positive limiting weights, and $M$ lies in the remaining compositum. All logarithms below use the original base $P$. Write $W(g)$ for the limiting total weight of the fields negative on an element $g$ of the remaining group. By [the forced sign theorem](R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md),
$$
                        W(g)\ge 3t/7\qquad(g\ne1).                  \tag{2}
$$

The character $\chi_M$ belongs to the span of the first four signs. Otherwise there is an element fixing the four fields and negative on $M$, contradicting (2) since its negative weight is at most $R$.
Since these signs are distinct and odd, none equal to $\chi_M$, three of them multiply to $\chi_M$. The four are independent. The only possible nontrivial dependence would use all four, making the fourth sign equal to $\chi_M$.

Label the three signs in this relation $\chi_1,\chi_2,\chi_3$ with limiting weights $x\le y\le z$ and the fourth $\chi_4$ of weight $w$. Thus
$$
                  x+y+z+w+R=1,\qquad \chi_1\chi_2\chi_3=\chi_M.
$$

## 2. The two conductor triples

For a nontrivial character $\lambda\ne\chi_M$ let $d_\lambda$ be the limiting logarithm of its primitive conductor, passing to a subsequence. Write $m_\lambda$ for the minimum of $W(g)$ for $g$ split in $M$ and negative on $\lambda$. By [the strict fourth-power comparison](R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md) we have
$$
                          d_\lambda+t>4m_\lambda                    \tag{3}
$$
since the minimum is positive by (2). For any triple of characters with product $1$ or $\chi_M$, the sum of the three conductor exponents $d$ is at most $2(2-t)$. Indeed each prime outside six ramifies in zero or two of them and all such ramified primes divide $V$.

Use indices as subscripts for the characters, with $34$ denoting the product. At split elements a negative sign in the first three must be accompanied by another negative sign there. In particular
$$
       m_1,m_2\ge x+y,\quad m_3\ge x+z,\quad m_4\ge w,\quad
                             m_{34}\ge\min(x+z,w).
$$
Apply (3) to the first three and then to $3,4,34$. Their conductor budgets give respectively
$$
            2x+y<w+R+t/4,\qquad
                        \min(x+z,w)<y+R+t/4 .
$$
If the minimum is $x+z$, the second inequality gives $x<R+t/4$ since $z\ge y$. If it is $w$, substituting the second bound into the first gives the same strict inequality.

## 3. Flipping just one of the four signs

By independence choose $g$ negative at $\chi_1$ and positive at the other three, without specifying the tail. Thus $W(g)\le x+R$. Choose a coefficient $r$ of the first field. Along a subsequence it either always is one modulo four, or always three. In the first case [the common-field theorem](R2119-one-common-field-for-all-one-mod-four-coefficients-at-the-quadratic-transition.md) gives $x\ge t$, already impossible.

In the second case apply [the dihedral witness](R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md) to the product of $g$ with complex conjugation, which fixes the first field. Its negative weight is $1-W(g)$ and $\limsup\log_P r\le x$. Therefore
$$
          2(x+R)\ge t-x+d_1/4
                        >3t/4+y\ge 3t/4+x
$$
by (3). Together with $x<R+t/4$ this gives $R>t/6$, a contradiction. The usual diagonal choice using the octahedral lower bound proves (1). The bound on the number of fields then forces a fifth positive weight. Class number one is excluded for such weights by [the class-number-one theorem](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md). Rank three or less allows at most four odd characters, giving the rank assertion.
