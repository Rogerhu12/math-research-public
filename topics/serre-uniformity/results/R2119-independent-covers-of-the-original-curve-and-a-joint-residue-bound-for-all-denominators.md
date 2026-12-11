# Independent covers of the original curve and a joint residue bound for all denominators

Fix a sufficiently large prime $p$, put $s=(p-1)/2$, $L=\mathbf Q(\zeta_p)$, $F=L^+$ and $X=X_{\rm ns}^+(p)$. Let $\mathcal T$ and $m$ be the [regular indices with the pole cancellation](R2119-a-positive-proportion-of-the-original-power-classes-for-every-denominator.md), and put $D=p^m$. We can use
$$
         m\ge p/16+(\log 24)p/(8\log p)-O(1).                           \tag{1}
$$
The increase from $\log 6$ to $\log 24$ follows below.

**Theorem.** For the original sign products $V_i$ on $X_L$, all $s-1$ nontrivial classes $e_r[V_1]$ are geometrically independent modulo $p$-th powers. This holds even on the full-level curve and after reduction at every prime $\ell\equiv1\bmod p$. For $r\in\mathcal T$ the associated geometric covers of $X$ are unramified **including at every cusp**.

For every non-CM rational invariant $J$ with the indicated nonsplit-normalizer image at $p$, use the projective reduction of $J$ at each auxiliary prime, retaining $\infty$ for a pole. For any finite nonempty set $\mathcal S$ of distinct primes $\ell\equiv1\bmod p$, the total number of simultaneous tuples so obtained, as the original curve varies with no restriction on its denominator or height, is at most
$$
 \boxed{\displaystyle
       p(p+2)\prod_{\ell\in\mathcal S}
       \left(1+\frac{\ell+1}{D}
        +\left(\frac{p(p-1)}{12}+\frac{2}{D}\right)\sqrt{\ell}\right).}   \tag{2}
$$
The list factor occurs only once. For integral $J$ the same assertion holds with $m$ the full number of regular even indices between $2$ and $p-3$, in particular $m\ge p/4+(\log24)p/(4\log p)-O(1)$. Here and in (2) the claims about unramified covers at the cusps concern only the original $\mathcal T$.

## 1. Independence from one Fourier coefficient per character

Use the [exact twelfth-power normalization](R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count.md), §2, on a fixed Weil pairing component of $X(p)$. The elements of the normalizer of determinant one preserve every sign product. Hence the products descend to $X_L$. The semilinear normalizer action, with cyclotomic action given by determinant, sends $V_i$ to $V_{hi}$ for determinant class $h$ modulo sign. It preserves geometric power relations. Indeed one can extend the corresponding automorphism of the field of constants to the algebraic closure and act on the base change. Thus the classes $e_r[V_1]$ with $r=2,4,\ldots,p-3$ are in distinct characters whenever nonzero. Equivalently use integer lifts of the exponents $s^{-1}i^{-r}$ for $i\in\mathcal C=\mathbf F_p^\times/\{\pm1\}$, and write the products so obtained as $U_r$. This notation for projected units is local to this proof.

Choose the diagonal form $Q(x,y)=y^2-\lambda x^2$ for a nonsquare $\lambda$, at the standard cusp with parameter $T=q^{1/p}$. In $T(d/dT)\log V_i$, meaning the logarithmic derivative, the coefficient of $T$ is
$$
           -24\sum_{[y^2-\lambda]=i}\zeta_p^y .
$$
Indeed the factors with $x=1$ give $1-\zeta_p^y T$ at first order, and those with $x=p-1$ give $1-\zeta_p^{-y}T$. Both occur at exponent twelve. All other factors after removal of the leading monomial have zero linear coefficient. Consequently the coefficient for $U_r$ reduces modulo the ideal $(p)$ to
$$
                     -\frac{24}s\sum_{y=0}^{p-1}
                                    (y^2-\lambda)^{-r}\zeta_p^y .       \tag{3}
$$
It is nonzero. The only relations on the $p$ terms $1,\zeta_p,\ldots,\zeta_p^{p-1}$ with coefficients in $\mathbf F_p$ modulo $(p)$ are multiples of the all-ones relation by the cyclotomic polynomial. The set of $y^2-\lambda$ has $s+1$ nonzero elements and a fiber of $x\mapsto x^{-r}$ has at most $\gcd(r,p-1)\le s$. The nonvanishing persists modulo $(p)$ in any extension of the valuation ring. Reducing instead modulo the maximal ideal would not justify the assertion.

We verify why a geometric $p$-th power would give zero in (3). A root would be regular away from the cusps since the full-level modular curve is smooth and the product is a modular unit. Any such function over $\overline{\mathbf Q}$ has Laurent coefficients of bounded denominator at the chosen $p$-adic place, in a fixed number field. Here is an argument for this step. Pull it back by forgetting the differential from the full-level moduli problem with differential. Over the short Weierstrass parameter ring
$\overline{\mathbf Q}[A,B_0,(4A^3+27B_0^2)^{-1}]$
the chosen pairing locus in $E[p]^2$ is open and closed there, hence closed in the product of elliptic curves. Both points avoid the origin, so the locus is closed also in the product of affine charts. Regular functions are polynomials in the two pairs of coordinates over this parameter ring. On the Tate curve the short Weierstrass coefficients and inverse discriminant have bounded denominators for $p>3$, by the integral Tate equation and the discriminant product $q\prod(1-q^n)^{24}$. The affine coordinates at the two basis points also have bounded denominators. In the Tate sums with arguments $u=\zeta_p^b T^a$ the terms involve $q^n u/(1-q^n u)^2$ and $(q^n u)^2/(1-q^n u)^3$ and the usual scalar series. Rewrite negative powers by inversion. Only the constant argument $q^n u=\zeta_p^b$ can supply a nonunit denominator, with $b\ne0$, and the fixed changes to short form use only factors of two and three. This proves the assertion.

Divide the putative root by its leading monomial including its coefficient. Its $p$-th power is an integral power series with constant term one by the Siegel product expansions with the leading terms removed. The normalized root is also integral. Otherwise rescale its coefficients of bounded denominator to minimum valuation zero and reduce modulo the maximal ideal. The resulting nonzero series would have zero $p$-th power. Its original logarithmic derivative is therefore integral after removing the monomial, making the linear coefficient for the $p$-th power divisible by $p$. This contradicts (3) and proves independence.

## 2. All indicated reductions and the unramified directions

At $\ell\equiv1\bmod p$ fix any place of $L$ above $\ell$. The full-level model is smooth proper with geometrically connected fibers and disjoint cusp sections with Tate parameters, by [Cais–Conrad, Theorems 2.2 and 2.3](https://math.stanford.edu/~conrad/papers/J5final.pdf). The divisor of each $V_i$ on this model is supported on the cusp sections. Indeed it is so on the generic fiber, and the unique vertical component has coefficient zero by the expansion at a cusp, with leading coefficient a unit away from $p$. The product formula gives there a root of unity times a product of powers of $1-\zeta_p^b$, $b\ne0$.

Any combination with a cusp order prime to $p$ still has that order on reduction. If all cusp orders of a nonzero combination are divisible by $p$, its divisor is $pD_0$ on the full-level curve. The class of $D_0$ is a nonzero geometric $p$-torsion point by §1. It specializes injectively because the Jacobian has good reduction and its $p$-torsion is finite étale here. Thus the reduced combination cannot be a geometric $p$-th power in this case either.

The group of determinant-one normalizer elements modulo signs has order $p+1$, prime to $\ell$. Its quotient model is smooth with the expected fibers, by the tame action on a smooth relative curve (at a fixed geometric point one linearizes a local parameter by averaging over the cyclic stabilizer). In particular independence holds downstairs by pullback, and the products are units off the cusp locus there as well. The orders at all full-level cusps are translates of the reference row used in [the local calculation, §3](R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products.md). Indeed a change of frame replaces $Q$ by another anisotropic form, and completing the square in $y$ gives a scalar multiple of $y'^2-\lambda x^2$ after a bijection in $y$ for each fixed $x$. Phases do not change orders. Thus the same pole-row condition gives zero modulo $p$ for every cusp order of $U_r$, $r\in\mathcal T$. Downstairs the ramification indices of the quotient divide $p+1$, so the same divisibilities hold. This proves the unramified claim by tame Kummer theory, and in particular gives $m$ independent geometric cuspidal divisor classes of order $p$ on $X$.

## 3. Fixing the colors on the actual quotient

We explain why the $p(p+2)$ bound of the global class theorem works with the single labeling of the modular functions used above. The previous list allowed a common translation of the colors. Here even this translation is determined up to the sign already removed, once the special fiber frame is fixed.

Use the good model in §1 and the reference frame in §4 of the local calculation. The coefficients are congruent to the reference modulo the ideal $(p)$, including in the ramified cases. Put $d=p^2-1$, $t_0^d=p$. For formal parameter $Z$ the labels are $\alpha=\overline{Z(P)/t_0}\in\mathbf F_{p^2}$, including zero. In these labels the alternating form
$$
                 (\alpha,\beta)\longmapsto \log_{\zeta_p} e_p(P,Q)
                                  \quad\text{in }\mathbf F_p
$$
(where the logarithm is a discrete exponent) is the same on all these lifts of the reference. To see this, express $e_p(P,Q)-1$ in the two parameters by a polynomial of degrees $<p^2$ separately with integral coefficients. The whole finite flat group is in the formal neighborhood since the special fiber is supersingular. Weierstrass division by the two distinguished equations for $[p]$ gives the indicated basis of its product algebra, compatible with reduction modulo $(p)$. The pairing is a morphism on this product and is compatible with base change. The coefficients modulo $(p)$ therefore come from the fixed reference over $\mathbf Z_p$.

All terms of total degree below $p+1$ have coefficients divisible by $p$. Otherwise the first nonzero homogeneous part on reduction could be evaluated nontrivially at some pair of labels, by its degree. Its valuation contribution would be below $(p+1)/d=1/(p-1)$, impossible for $e_p-1$. Dividing by $t_0^{p+1}$ and reducing now gives the fixed part of degree $p+1$ evaluated on the two labels. Since $(\zeta_p-1)/t_0^{p+1}$ is a fixed unit, the claimed alternating form follows.

The Cartan is the multiplication group in the label plane. A frame identifying the fixed abstract Cartan with this one and having the prescribed Weil pairing is unique up to the determinant-one normalizer. This subgroup preserves the signed norm colors. Consequently the label norm of color one is fixed modulo sign, so the parameter $\Gamma$ of (9) of the local calculation is fixed modulo sign in each of these reference frames. The count of §3 of the global class theorem applies unchanged, with this fixed value in each frame. Thus a list of at most $p(p+2)$ global vectors suffices for the functions on $X_L$ themselves. This argument uses one embedding at $p$ for the whole list, regardless of the auxiliary places.

## 4. Counting points on twists

For each of the listed vectors, let $c_r\in F^\times$ represent the corresponding class for $U_r$ in (2) of the global class theorem, using products of circular units. These constants are units at every auxiliary place. If $J$ is finite at $\ell$, the original rational point of $X$ reduces off the cusps, since the inverse image of infinity is cuspidal. In particular $U_r$ specializes as a unit. Its value divided by $c_r$ is a global $p$-th power, and hence reduces to a $p$-th power in $\mathbf F_\ell^\times$. This uses the fact that $\ell$ splits in $L$. It needs no hypothesis about good reduction of the original short equation.

For this one vector take the smooth completion of the cover given by
$$
                      z_r^p=U_r/c_r,\qquad r\in\mathcal T
$$
over $\mathbf F_\ell$. It is geometrically connected of degree $D$ by §2 and Kummer theory. Each qualifying noncuspidal point has $D$ rational lifts. Write $g$ for the genus of $X$ and $c$ for the number of geometric cusps. For the covering genus $g'$ tame Riemann–Hurwitz gives
$$
          2g'-2\le D(2g-2+c),\qquad 2g-2+c\le p(p-1)/12 .
$$
The second bound follows from the modular genus formula with projective index $p(p-1)/2$, dropping the nonpositive elliptic corrections. The same bounds apply with all regular indices in the integral case, allowing cusp ramification. The Weil bound divided by $D$, plus one possible pole residue, gives the local factor of (2). Multiply across places for this vector and sum over the one common list.

Finally, for the improvement in (1), the rational product of the $b_\chi$ in the proof of (4) of the global class theorem is divisible $2$-adically by $2^{s-1}$. Indeed on the odd functions on $\mathbf F_p^\times$ the convolution with $j\mapsto j/p$ (least positive representatives) has these eigenvalues up to permutation. In representatives modulo sign its matrix has entries $(2j-p)/p$ for the representative $j$ of each quotient in $\mathbf F_p^\times$. All are one modulo two. Subtracting the first row from the others proves the divisibility. The absolute product bound from below becomes $2^{s-1}p^{I-1}$, since the only possible denominator prime is $p$. Thus (4) there improves by subtracting $(s-1)\log_p 2$, proving (1) and the integral count.

For fixed $p$ a single sufficiently large split prime now leaves a proportion at most $p(p+2)/D+o(1)$ among projective residues. The explicit error in (2) also gives restrictions for polynomial-size split primes. These bounds do not eliminate an isolated rational point passing the same tests everywhere.
