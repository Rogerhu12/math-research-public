# Escaping two local Laurent-series contributions in the principal projective tower

Use the notation $U,N,h,R,D_R,B$ of [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md) and the weighted valuation of [the matrix of fractions](R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields.md). Write $w=p^{h-1}$ and take the Cartan generator $\tau$ there. Allow coefficients in $k_0=\mathbf F_{p^2}$, writing $D$ for the division ring of fractions after this extension of scalars. The same polynomial symbol argument applies. The involution $*$ fixes $k_0$, inverts group elements and transposes matrices. Put
$$
                       T=\tau-1,\qquad K=k_0((T))\subset D .
$$
All closures in $D$ use the weights $1,w,w$.

**Theorem.** Let $x,y$ be nonzero rows over $D$ of length $d|N|$, and let $Z$ vary with additive Haar probability on skew matrices of size $d$ over $B$ with the original $\mathbf F_p$ coefficients, in $N$-coordinates. For fixed $a,b,c,d_1\in D$ and any $\omega\in D$,
$$
          \Pr\left\{ x Z y^*\in
                  \omega+\overline{a K b+c K d_1}\right\}=0 .               \tag{1}
$$
The two Laurent series in this assertion may have arbitrarily large poles. The statement includes $x=y$.

## 1. A projection to the next principal subgroup

Use
$$
                 U'=\langle\tau\rangle_{\rm cl} P_{h+1}\subset U,
                 \quad R'=k_0[[U']],\quad D'=\operatorname{Frac}(R'),
                 \quad W=pw .
$$
Here the bracket with subscript denotes closed generation. The subgroup $U'$ is normal in $\Delta=U\rtimes N$ since $[U,U]\subset P_{h+1}$ and $N$ normalizes the Cartan. The quotient $U/U'$ is the plane of order $p^2$. Give $R'$ weights $1,W,W$ using $\tau$ and the $p$-th powers of the plane generators of $U$. This is the restricted valuation on $D'$. Indeed those powers minus one have symbols the $p$-th powers of the two plane variables, so the inclusion is injective on associated gradeds. Use $X,Y_1,Y_2$ for the symbols over $R'$, with $X$ the symbol of $T$.

Write $\operatorname{pr}:D\to D'$ for projection to the identity coset. To justify this decomposition, the group cosets give free left and right bases over $R'$. They are still independent over $D'$ by clearing common denominators. Their span is a ring by normality, hence a division ring by finite dimension over $D'$ and absence of zero divisors. This proves the decomposition. Moreover $\operatorname{pr}$ is continuous. In fact one may replace the coset basis by the ordered products of the two plane generators minus one with both exponents $<p$. Their initial products are independent over the fraction field of the smaller graded ring, by the $p$-th power description above. Thus a combination has degree equal to the minimum degree of its individual terms, and changing back to coset coordinates costs at most a fixed constant in degree. The same argument applies on either side.

Enlarge the space in (1) if necessary to have all four coefficients nonzero. Multiply on the left by $a^{-1}$ and on the right by $d_1^{-1}$ to reduce it to $K b'+c' K$. Choose $g\in U$ with nonzero plane digit in $U/U'$, and apply $z\mapsto\operatorname{pr}(g^{-1}z)$. The space is now contained in
$$
              K_L b_0+c_0 K\subset D',\qquad
                    L=g^{-1}Tg,\qquad K_L=k_0((L)),
                                                                            \tag{2}
$$
where $b_0=\operatorname{pr}(g^{-1}b')$, $c_0=\operatorname{pr}(g^{-1}c')$. We may again enlarge so both coefficients are nonzero. The projected random expression has the form
$$
                 \ell(Z)=\operatorname{pr}(x_0 Z y_0^*)
$$
for fixed nonzero rows $x_0,y_0$ over $D$, absorbing all fixed multipliers.

## 2. The symbols of the two Laurent terms

Set $\alpha(E)=L E T^{-1}$ on $D'$. This is a linear isometry for the valuation. We claim that for any nonzero $E\in D'$ and $a_0\ge0$,
$$
       \operatorname{in}\big((\alpha^{p^{a_0}}-1)E\big)
                       =(Y/X)^{p^{a_0}}\operatorname{in}(E),               \tag{3}
$$
where $Y$ is a fixed nonzero linear combination of $Y_1,Y_2$, and $\operatorname{in}$ denotes initial symbol. The difference $L^{p^{a_0}}-T^{p^{a_0}}$ is the difference between the conjugate of $\tau^{p^{a_0}}$ and itself. Its first digit at level $h+1+a_0$ is a fixed nonzero plane digit, independent of $a_0$. Indeed the bracket with the first axis digit is invertible on the plane, and the congruence power rule preserves the leading matrix. Its symbol is $Y^{p^{a_0}}$. On the other hand the additive commutator with $T^{p^{a_0}}$ raises degrees on $D'$ by at least $(p^{a_0+1}-1)W$. This follows first for the two plane generators from the congruence commutator at level $h+2+a_0$, while $T$ commutes, and extends by the derivation rule to products, series and fractions. This increase exceeds $W p^{a_0}$. Expanding the difference gives (3).

Work for these limits in the valuation completion of $D'$, which has the same symbols by approximation. In particular $\alpha^z$ extends continuously to $z\in\mathbf Z_p$ by approximating by integers. The maps are $K_L$-linear on the left and $K$-linear on the right. For $z\ne0$ with $v_p(z)=a_0$, (3) holds for $\alpha^z-1$ with the extra factor $z/p^{a_0}\bmod p$, by first-order expansion in the positive-degree operator $\alpha^{p^{a_0}}-1$.

Multiply $b_0$ on the left by a power of $L$ and $c_0$ on the right by a power of $T$ so that both have degree zero. There are two cases.

* If cancellation between the two terms can increase the minimum degree by only a bounded amount, the space of symbols at each degree in (2) has uniformly bounded dimension over $k_0$. Indeed to reach degree $j$ the two Laurent series must both start at degree at least $j-O(1)$, and only their coefficients through $j$ matter.
* Otherwise take combinations $L^i v b_0+c_0 u T^i$ with $v,u$ Laurent units of degree zero in the respective fields, and degree minus $i$ tending to infinity. Right multiplication by $T^{-i}$ gives $\alpha^i(v b_0)+c_0 u$ tending to zero. By compactness of the unit sets and of $\mathbf Z_p$ take a limit. After absorbing units on the left or the right and changing the sign, (2) becomes
$$
                            K_L\alpha^\lambda(E)+E K
$$
for some $\lambda\in\mathbf Z_p$ and $E$ of degree zero.

In the latter case expand the left Laurent series and absorb the corresponding right series times $E$ into the other term. Thus we have sums of scalar multiples of
$$
              (\alpha^{i+\lambda}(E)-E)T^i,\qquad E T^j
                    \qquad(i,j\in\mathbf Z).
$$
Omit a zero term when $i+\lambda=0$. For $a_0=v_p(i+\lambda)$ the first term has degree $i+(W-1)p^{a_0}$ by (3). At any common degree $j$, the initial symbols, after division by $\operatorname{in}(E)X^j$, are nonzero scalar multiples of distinct members of
$$
                           1,\qquad (Y/X^W)^{p^{a_0}}\quad(a_0\ge0).         \tag{4}
$$
Indeed $j,a_0$ fix $i$. These are linearly independent over $k_0$, so no further cancellation is possible. Only finitely many terms at any bounded degree occur for a given pair of Laurent series.

The same restrictions on symbols at degree $j$ hold for the closure, since approximation through degree $j$ suffices. In particular for any fixed nonzero homogeneous fraction $F$, its product with the polynomials homogeneous of weight $j-\deg F$ intersects the space of possible symbols at degree $j$ in dimension $O_F(1+\log(j+2))$ for $j\ge0$, with constants also depending on the fixed space (2). In the second case divide by $\operatorname{in}(E)$. The possible order of pole along $X=0$ of the polynomial times the fixed fraction is bounded. In (4) after restoring $X^j$, the largest occurring $W p^{a_0}$ gives the smallest $X$-order $j-W p^{a_0}$, hence $W p^{a_0}\le j+O(1)$. This proves the bound.

## 3. A fixed nonzero projected perturbation

We first use the **ordinary** augmentation degree on $D'$ solely to find one $Z_0$ with $\ell(Z_0)\ne0$. No topology comparison between the two valuations on fractions is required.

Write the rows in coset coordinates over $D'$ for the finite quotient $G=\Delta/U'$. The expression for $\ell$ becomes the row product over $D'$ with the matrix of $Z$ in these enlarged coordinates. Indeed the projection to the identity coset of $v z^*$ is the dot product with involution of the coset coefficients for the left module, just as for the $N$-coordinates. The action of $G$ on the ordinary degree-one symbols is faithful without nonidentity scalars. The plane subgroup $U/U'$ acts by shears adding the corresponding plane bracket to the axis variable and fixing both plane variables, by the calculation at $a_0=0$ in §2. The $N$ action is the adjoint on axis and plane. A scalar in the combined action would require a scalar adjoint action, necessarily trivial by faithfulness and the Lie bracket, then a zero shear.

In these coordinates take a minimum-degree entry of each of $x_0,y_0$, indexed by a matrix coordinate and a coset. Choose a matrix unit from the first coordinate to the second and multiply it on the right by a group element taking the first coset to the second. Insert a coefficient $f\in\mathbf F_p[[U']]$ on the left of this group element and subtract the adjoint. At the sum of the two minimum degrees plus the degree $j$ of $f$, the symbol test on the initial polynomial $P$ of $f$ is
$$
                          \sum_{g_0\in G}(c_{g_0}-(-1)^j d_{g_0})\,g_0(P).
$$
Indeed the forward matrix unit takes each source coset to exactly one target coset, with transformed coefficient, and the reverse uses its involution at the matching position. Changes of representatives multiply by group units of symbol one. The coefficient $c_{g_0}$ at the chosen source coset is nonzero by the minimum choices. Thus for at least one parity the coefficients do not all vanish. As in §3 of [the density calculation](R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower.md), at every sufficiently large degree of that parity the evaluations at the distinct projective transforms of the generic triple are independent over the symbol fraction field. This follows by homogeneous interpolation with products of linear forms. So some ordinary monomial over $\mathbf F_p$ gives a nonzero value. Fix the resulting $Z_0$.

## 4. Many weighted symbols

Return to the weighted degree on $D'$. Put $F=\operatorname{in}(\ell(Z_0))$. We show the projected perturbations include symbols $F P$ for a family of homogeneous polynomials $P$ of dimension growing at least linearly in their degree along a progression.

Choose a high fixed power $b=p^a$. In the weighted symbols let $J_1,J_2$ be the products over $N$ of the transforms of $X^W$ and $Y_1$, respectively. They are homogeneous of equal even degree, invariant, and algebraically independent since one is a pure power of $X$ and the other is a nonconstant plane polynomial. For $i=0,\ldots,l$ take
$$
                           P=(J_1^i J_2^{l-i})^b .
$$
We justify that there is a self-adjoint $z\in\mathbf F_p[[U']]$ of symbol $P$ which commutes with the fixed matrices and rows in the coset calculation to any prescribed fixed excess of degree, by taking $b$ sufficiently large independently of $l$.

Use ordered products of the lifts of $X^b,Y_1^b,Y_2^b$ by generator differences raised to $b$, then symmetrize. The commutator of each of these lifts with a fixed element of $D'$ has degree at least the sum of the degrees plus a quantity tending to infinity with $b$. This follows on generators from the congruence commutator calculation of §1 of the matrix of fractions with the powered generator at $a$ levels deeper, then by products, series and fractions. For transport by $\Delta$, the action on each such lift agrees with the ordered lift of the transformed weighted symbol up to excess tending to infinity. Indeed a conjugated generator raised to $b$ has its specified digit at the shifted level and all higher digits have weight at least $p$ times its weight. For the axis conjugated by $U$ the extra plane digit is at level at least $h+1+a$, of weight at least $W b$ against axis weight $b$. For a plane generator conjugated by $N$ the leading matrix stays in the plane. The ordered expansion in powers of the generators gives the linear combination of powered symbols, with further products of at least twice the indicated weight. Inversion has the same estimate with a minus sign. By the product rule these estimates with a fixed excess apply to all the indicated polynomials of arbitrary degree in the three powered symbols. Since $P$ is invariant and of even degree, transport and symmetrization give the claimed properties.

In the enlarged coordinates the scalar matrix on the $B$-coordinates with entry $z$ acts, to this precision, by the same $z$ on every coset. Write this matrix as $Z_z$. Use the skew perturbation $(Z_z Z_0+Z_0 Z_z)/2$. Its projected value has symbol $P F$. Indeed one may move $z$ to the far left in both terms, with error of degree greater than $\deg P+\deg F$ by choosing the fixed excess larger than the loss from the finitely many fixed coefficients and cancellations in $\ell(Z_0)$. This proves the claimed growth, since the $l+1$ displayed polynomials are linearly independent.

By §2 the resulting perturbations have unbounded dimension modulo the closed space from (2), even over $\mathbf F_p$. Thus the continuous homomorphism $\ell$ followed by quotient by that closed additive subgroup has infinite compact image. Every point in an infinite compact group has Haar measure zero by translation invariance. This proves (1), including translation by any fixed $\omega$.
