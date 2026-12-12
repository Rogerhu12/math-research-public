# Exponential detection after deleting all low rotation orders

Use the notation and moving interval of [the simultaneous exact-level theorem](R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime.md). Fix $0<\epsilon<1$ independently of the interval exponent $0<\delta<1/7$. In the rational augmentation on the $r+1$ lines define $V$ as follows.

* In the full projective case take the whole augmentation.
* In the nonsplit normalizer case write $C$ for the rotations of order $r+1$ as a group. Retain just the characters of $C$ of orders $t\ge r^{1-\epsilon}$, taking their full rational sum.

This is a rational $G$-submodule. Use as input divisors **only**
$$
                \sum_A a_A P_A,\qquad a\in V\cap\mathbf Z^{r+1}.
$$
Again map to the negative part of the $r$-new quotient and take the free good-Hecke span over the original projective field $M$. On restricting to supported characteristic-zero systems of exact level $rp^2$, let $\mathcal T_V$ be the integral good-Hecke image.

**Theorem (proved).** For every sufficiently large actual $p$ and every $r$ in the stated interval, there is an Eisenstein quotient
$$
               \mathcal T_V\longrightarrow\mathbf Z/n'_r,\qquad
               n'_r\mid(p-1)/2,\qquad \log n'_r\gg_{\delta,\epsilon} r .
$$
The assertion is simultaneous, including the case in which the auxiliary prime is itself exceptional on the same curve. The proof does not clear a projector denominator in each of the relations.

## 1. A small-codimension lattice

Fix an embedding at $p$ and label the geometric lines of the good special fiber by the original ones. As in [the moving norm estimate](R2119-effective-orbit-product-bounds-at-moving-auxiliary-primes.md) use any $\mathbf F_p$-model and its Frobenius orbits $O$ of size at most two. Write $l$ for their number and identify $\mathbf R^l$ with the real vectors on the lines constant on each orbit, by repetition. We do not need this orbit partition to be preserved by $G$. Write $W\subset\mathbf R^l$ for the subspace whose repeated vector belongs to $V_{\mathbf R}$.

Let $k=l-\dim W$. In the normalizer case, to delete the orders $t\mid r+1$ with $t<r^{1-\epsilon}$, impose zero sums along the cosets of the subgroup of index $t$ in the regular rotation action. Indeed the characters factoring through the quotient are exactly those of order dividing $t$. Thus these conditions, including $t=1$, are necessary and sufficient. In the full case just impose sum zero. After repetition all the defining coefficients in orbit coordinates have absolute value at most two. In particular
$$
             k\le 1+r^{1-\epsilon}\tau(r+1)=o(r/(\log r)^2),
$$
with $\tau$ the divisor count. Here $\tau(n)\ll_\epsilon n^{\epsilon/2}$ follows by bounding each divisor-count factor $a+1$ by $q^{a\epsilon/2}$ at large prime powers $q^a$ with $q$ large and allowing a constant at each of the finitely many small primes.

Write $m=l-k$ and $\Lambda_0=W\cap\mathbf Z^l$. Its Euclidean covolume in $W$ is at most $(2\sqrt l)^k$. Indeed take $k$ independent defining rows. The kernel lattice determinant is the determinant of the primitive row lattice: the exterior products of primitive bases are primitive integral vectors proportional after Euclidean Hodge duality, hence agree up to sign. The row lattice before saturation has determinant at most the product of row lengths. Put $K=W\cap[-1,1]^l$. Its $m$-volume is at least $2^l/(2\sqrt l)^k$. The orthogonal projection of the cube to $W^\perp$ lies in a ball of radius $\sqrt l$, and the central parallel section is maximal. The latter follows by taking the midpoint of two opposite sections and applying the Brunn–Minkowski inequality to their translates in $W$.

## 2. Relation lifts inside the subspace

Let $N_V$ be the order of the subgroup in $\mathbf F_p^\times$ of products
$$
         \prod_O \bar V_O^{a_O},\qquad
               a\in\Lambda_0,\qquad \bar V_O=\prod_{A\in O}\bar V_A .
$$
Its relation lattice in $\Lambda_0$ has index $N_V$. By Minkowski's second theorem for the body $K$, its successive minima satisfy
$$
        \prod_{i=1}^m\lambda_i
             \le\frac{2^m N_V\det\Lambda_0}{\operatorname{vol}_m K}
             \le N_V\exp(O(k\log l)).
$$

Use $m$ independent relations attaining these minima. The shortest gives a nonzero vector on the lines with sum zero, so is not constant. It therefore lifts with the degree and height estimates of §§2–3 of the moving norm proof, with $T=\lambda_1$. At this characteristic-zero point, the grouped values have rank $\gg r/\log r$ modulo roots of unity. Restricting their exponent vectors to $\Lambda_0$ loses at most $k$ in rank, by rational linear algebra after tensoring the multiplicative group with $\mathbf Q$. Thus the restricted rank is at least $d=\lfloor c r/\log r\rfloor$ with $c>0$ absolute small and $2d\le m$.

Some one of the first $m-d+1$ relations fails on the lift. Applying the product formula exactly as in §4 there and using that repetition preserves the sup norm gives
$$
  \log p\ll r^7\log r\ \lambda_1\lambda_{m-d+1}
      \le r^7\log r\ (N_V\exp(O(k\log l)))^{1/d}
$$
up to an absolute factor. The last inequality uses the first $d$ and last $d$ minima, with all others at least one. Hence
$$
              \log N_V\ge \big(c(1/\delta-7)-o_{\delta,\epsilon}(1)\big)r
$$
after decreasing $c$ if necessary.

## 3. Evaluation on the selected global divisors

Let $B_0$ be the exponent of the original local norm evaluations on these divisors at the chosen completion of $M$. For $a\in\Lambda_0$ use its repeated coordinates $a_A$. Evaluation of $(r+1)\sum a_A P_A$ gives $\prod V_A^{a_A}$ exactly, because the total sum is zero. The residue of this unit lies in $\mathbf F_p$ by orbit grouping. By norm transitivity down to $\mathbf Q_p$ its residue raised to $2[M_w:\mathbf Q_p]B_0$ equals one. The local degree divides twelve as in [the uniform old-system bound](R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime.md), so $N_V\mid24B_0$.

The subgroup $W_0$ generated by these input divisors in the old quotient satisfies $|G|W_0\subset I W_0$, for $I$ the integral augmentation ideal. Indeed the sum of the $G$-translates of any input coefficient vector is zero by transitivity and sum zero, so sum all its differences with its translates. This replaces the factor two in the last step of §1 of the simultaneous exact-level theorem. Its torsion bound (1), the negative projection, and the level-$r$ index argument therefore give
$$
                  N_V\mid 24\cdot48 |G| h_r n'_r ,
                  \qquad h_r=\operatorname{num}((r-1)/12).
$$
All factors preceding $n'_r$ are polynomial in $r$. This proves the theorem.
