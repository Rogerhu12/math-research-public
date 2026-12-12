# The Eisenstein sign is forced, and every other sign has polynomial conductor

Use the noncube setting of [the small-conductor relation theorem](R2119-a-small-conductor-relation-among-actual-rotation-signs-at-transition.md). Put $M=\mathbf Q(\sqrt{-3})$. In forming the sign group now **discard all levels with field $M$**. Write $G'$ for the Galois group of the compositum of the remaining actual fields. Keep $P$ for the original full product and write $P_K$ for the product at a field $K$.

**Theorem (proved).** There are absolute $a,b>0$ such that if $P$ is sufficiently large and $VT\le P^{2+b}$, then the following assertions hold.

* The field $M$ lies in the compositum defining $G'$. Thus its sign is a product of an odd number of distinct other actual signs, at least three.
* For each $\lambda\in\widehat{G'}$ other than $1,\chi_M$ one has
$$
                     D_\lambda\ge T^{5/7+a},\qquad T\ge P^a .        \tag{1}
$$
* For every nonidentity $g\in G'$ its negative product satisfies
$$
                  W'(g)=\prod_{\chi_K(g)=-1,\ K\ne M}P_K
                                 \ \ge T^{3/7+a}.                   \tag{2}
$$
* The product of the levels outside the three largest fields is at least $P^a$.

These constraints hold with arbitrary denominators, including odd triple widths.

## 1. Cost of any nontrivial sign pattern

Work first on a sequence $VT=P^{2+o(1)}$, $P\to\infty$. Write $v=\log_P V$ and $t=\log_P T$. We have $t$ bounded below by a fixed positive constant by [the small cubic conductor theorem](R2119-octahedral-power-saving-with-a-small-cubic-resolvent-conductor.md). Also $P_M=P^{o(1)}$ by [the class-number-one theorem](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md). Thus $P'=P/P_M=P^{1-o(1)}$ and $v+t=2+o(1)$.

Fix any nonidentity $g$ on the remaining fields, and put $m=\log_P W'(g)$. Choose one actual field $K$ negative on $g$, and any one coefficient $r$ in it. Put $w=\log_P P_K$, $y=\log_P r$, $d=\log_P D_K$, so $y\le w\le m$. If $r\equiv1\bmod4$, [the common-field theorem](R2119-one-common-field-for-all-one-mod-four-coefficients-at-the-quadratic-transition.md) gives $m\ge t+c_1$ for an absolute $c_1>0$. Otherwise apply [the dihedral sign witness](R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md) to $c_\infty g$ on $G'$, with $c_\infty$ complex conjugation. This element fixes $K$ and has negative product $P'/W'(g)$. Thus
$$
                       2m\ge t-y+d/4-o(1).                         \tag{3}
$$
If $K$ has class number one then $y=o(1)$ by the class-number-one theorem. Otherwise $d\ge k w-o(1)$ for a fixed $8/3<k<3$ by [the enhanced class-discriminant theorem](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md). In both cases
$$
                  (3-k/4)m\ge t-o(1).
$$
Since $1/(3-k/4)>3/7$ and $t$ stays positive, (2) follows with a fixed gain, uniformly in $g$. No independence of the signs was needed.

## 2. The unique small quadratic character

Take a nonidentity character $\lambda$ of $G'$ other than $\chi_M$. By [the strict fourth-power theorem](R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md) on the remaining selection,
$$
                      D_\lambda T\gg W_\lambda^{4+c_2}
$$
for an absolute $c_2>0$, where $W_\lambda$ is the minimum of $W'(g)$ under the negative sign of $\lambda$ and splitting in $M$ whenever that is a condition on $G'$. The set is nonempty and every element in it is nonidentity. By (2) this proves (1) with a fixed gain over $4(3/7)-1=5/7$.

But the remaining selection still satisfies $H=(P')^{2+o(1)}$. By [the small-conductor relation theorem](R2119-a-small-conductor-relation-among-actual-rotation-signs-at-transition.md) it has a nonidentity character of conductor $(P')^{o(1)}$. Necessarily that character is $\chi_M$. All the generators are odd, so any expression of this character as a product of distinct generators has odd length, and none has length one.

## 3. Mass outside the three largest fields

If the product outside the three largest fields were $P^{o(1)}$, retain just those three. They are all of class number greater than one for large $P$ by [the three-field theorem](R2119-three-distinct-moving-fields-at-a-quadratic-transition.md). Denote their decreasing logarithmic weights in base $P$ by $w_1,w_2,w_3$, of sum $1-o(1)$. The preceding argument applies to this selection too, so $\chi_1\chi_2\chi_3=\chi_M$. At every element split in $M$ and negative on the first field, at least one of the other two signs is negative. Thus
$$
                \log_P W_{\chi_1}\ge w_1+w_3\ge 1/2-o(1).
$$
The strict fourth-power theorem now contradicts $D_{K_1}T\ll VT=P^{2+o(1)}$. This conclusion is about the aggregate outside the first three and allows that mass to be spread among many fields.

Finally the unconditional octahedral estimate $VT\gg_\epsilon P^{2-\epsilon}$ ensures that diagonal sequences with $VT\le P^{2+o(1)}$ satisfy the two-sided asymptotic used above. Taking smaller positive gains in (1) and (2) and applying the same diagonal argument to failure of each assertion gives common absolute $a,b$ as stated.
