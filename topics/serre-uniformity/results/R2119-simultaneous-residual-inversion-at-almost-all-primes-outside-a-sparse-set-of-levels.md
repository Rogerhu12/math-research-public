# Simultaneous residual inversion at almost all primes outside a sparse set of levels

**Theorem (proved).** Let $p>37$ be inert in $K=\mathbf Q(\sqrt{-3})$, $N=p+1$, $m=(p-1)/2$. Use all primitive principal pairs $\alpha,\alpha^{-1}$ at $p$, and the weight-two trivial-character systems of the marked period spaces of levels
$$
             2p^2,\quad 4p^2,\quad 9p^2,\quad 18p^2,\quad 36p^2 .
$$
For each fixed $A>0$, apart from a set of $p$ of size $X^{o(1)}$ up to $X$, there is a Chebotarev set $\mathcal G_p$ of rational primes $q\nmid6p$ of natural density at least
$$
                   1-\frac{2}{p-1}-O(p^{-A})                         \tag{1}
$$
on which, simultaneously for all these systems at all places over three,
$$
 \bar a_q(F)\notin
 \begin{cases}
  \{z+z^{-1}: z^N=1\text{ in }\overline{\mathbf F}_3\},&q\text{ split in }K,\\
  \{0\},&q\text{ inert in }K.
 \end{cases}                                                        \tag{2}
$$
Omitting level $9p^2$, one can omit $2/(p-1)$ in (1). In this latter assertion the exceptional proportion is $O(p^{-A})$ even **relative to any nonempty Frobenius condition in any finite solvable Galois extension of $\mathbf Q$**. With all five levels the relative estimate holds after restricting to $q\not\equiv\pm1\bmod p$, provided the conditioning set then has positive density. The constants are independent of the extension and condition. Densities here are in $q$ at fixed $p$.

## 1. Residual possibilities

Use the semisimplified residual representations in [the inertia class construction](R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products.md), including all coefficient embeddings into one algebraic closure of $\mathbf Q_3$. The determinant is $\bar\varepsilon_3$, the mod-three cyclotomic character. At $p$ the inertia pair reduces with orders still $p-1$ since $p\equiv2\bmod3$. Thus projective inertia has order $m$. At two the inertia eigenvalues reduce to one: the possibilities are unramified, Steinberg or the tame cubic pair. This assertion about eigenvalues also holds on the global semisimplification.

In the reducible case the two characters are unramified away from $3,p$ and at three their restrictions to units have order at most two, since the target has order prime to three. By class field theory over $\mathbf Q$ they are
$$
        \lambda\,\bar\varepsilon_3^b,\qquad
        \lambda^{-1}\bar\varepsilon_3^{1-b},
$$
with $\lambda$ primitive modulo $p$, $b=0$ or $1$. At an inert $q$ the trace is zero only for $\lambda(q)^2=1$. At a split $q$ equality with $z+z^{-1}$ implies $\lambda(q)=z^{\pm1}$, so again $\lambda(q)^2=1$. This gives a common exceptional set $q\equiv\pm1\bmod p$.

At any of the four levels ramified at two the reducible case is impossible. Indeed the trace of a Frobenius lift at two reduces to zero. For Steinberg the two Frobenius eigenvalues have ratio two or its inverse, and for the tame cubic supercuspidal the lift exchanges the two inertia eigenspaces. These assertions use local compatibility at two, including the semisimple Weil representation in the Steinberg case. Reduction and global semisimplification preserve the trace of the lift. But $2\not\equiv\pm1\bmod p$ and two is inert in $K$, contradicting the preceding computation.

For an irreducible representation use Dickson's classification, e.g. [X. Faber, *Finite $p$-Irregular Subgroups of $\mathrm{PGL}_2(k)$*, Theorems B and C](https://arxiv.org/abs/1112.1999), over the algebraic closure in characteristic three. The fixed-point groups are excluded by irreducibility and the exceptional small groups by $m>5$. A dihedral image has its inertia at $p$ in the rotation subgroup, and dyadic inertia of order dividing three maps trivially to the quadratic quotient. Its quadratic field could therefore ramify only at three, and must be $K$. A lift of Frobenius at $p$ would invert projective inertia, whereas tame conjugation raises it to $p\equiv1\bmod m$. This is impossible. We are left, up to conjugacy, with
$$
        \mathrm{PSL}_2(\mathbf F_Q)\quad\text{or}\quad
        \mathrm{PGL}_2(\mathbf F_Q),\qquad Q=3^j,\quad m\mid Q\pm1.  \tag{3}
$$
The divisibility follows from the eigenvalue ratio of an element of order $m$.

## 2. Uniformity under solvable conditions

In either large group the derived group is the nonabelian simple $\mathrm{PSL}_2(\mathbf F_Q)$. Conditioning on any particular Galois element in a finite solvable extension, the projective image is uniform on a coset of a normal subgroup containing this derived group. Indeed the intersection with the projective field has solvable Galois group. This is a counting assertion in the compositum, used on conjugacy-invariant events by Chebotarev.

For a projective matrix $M$, the function $(\operatorname{tr}M)^2/\det M$ is well defined. For any fixed value it takes that value on at most $O(Q^2)$ projective matrices: on the four entries before dividing by scalars one has a nonzero quadratic polynomial, with at most $2Q^3$ zeros. The determinant of the linear Galois representation is $\pm1$, so (2) can fail only on $O(p)$ such values. The conditional failure proportion per large image is $O(p/Q)$. By the dimension bound at the five levels there are $O(p^2)$ systems including embeddings. A union bound works with no mutual independence hypothesis.

Discard the $p$ for which $m\mid3^j\pm1$ for some $1\le j\le (A+3)\log_3 p$. Up to $X$ these lie among twice a divisor plus one of the $O_A(\log X)$ positive integers $3^j\pm1\le X^{A+3}+1$, giving $X^{o(1)}$ possibilities by the elementary divisor bound. All remaining $Q$ exceed $p^{A+3}$. Thus the large-image error is $O(p^{-A})$ under every indicated conditioning. Taking the complement of the failing Frobenius classes and using §1 proves the theorem.

## 3. Actual conductors

In [the polynomial initial-factor theorem](R2119-integrality-through-unbounded-ternary-conductors-with-a-polynomial-initial-factor.md) one can delete **all** cubic conductor primes in $\mathcal G_p$ above $10\log p$. The prime-to-three character has order dividing $N$ since all original rotation orders divide $N$ and the low factors have exponent dividing six. Hence (2) implies precisely the required inversion, including for the inverse angle and every simultaneous conjugate. At the two levels with wild ternary marking one may use the stronger set omitting level $9p^2$.

In [the norm-seven exclusion](R2119-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-of-ternary-periods.md) and [the Hurwitz exclusion](R2119-unbounded-products-in-the-hurwitz-pairing-including-the-wild-ternary-lattice.md) one may likewise replace the prescribed inertia class by the corresponding set here, with **no lower size cutoff** beyond $q\nmid6p$. We spell out the inert-prime change. At a maximal base order the nontrivial cubic unit has two eigenlines at a split $q$ and none at an inert $q$. Thus in the inert case all $q+1$ lines occur in free triples, and the same integral orbit computation gives $T_q$ with no horizontal subtraction. This computation works for every $q\ge5$ other than $p$. At nonmaximal base order the usual descending fibre has the same formula without the unit division. In the discriminant-three algebra retain the transported residue character in this identity. In the Hurwitz case with ternary marking, the line at a fixed product of primes is still common to all terms: its determinant square class now includes the inverse of that product modulo three. Inserting an inert prime interchanges the two reduced lines in every term of the Hecke sum, exactly the change required at the new product. The two dual columns always exchange together. Split insertions preserve the lines. Consequently the integral inverse operations return the same initial columns on the same supports, so both pairing conclusions follow. There is no assertion that the actual prime divisors are distributed according to these densities.
