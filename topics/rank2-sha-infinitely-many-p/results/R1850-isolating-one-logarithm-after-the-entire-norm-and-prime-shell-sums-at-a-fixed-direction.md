# R1850 — Isolating one logarithm after the entire norm and prime shell sums at a fixed direction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-isolating-one-logarithm-after-the-entire-norm-and-prime-shell-sums-at-a-fixed-direction.md)。以下保留全部证明正文。

# Isolating one logarithm after the entire norm and prime shell sums at a fixed direction

Take the data of [the one-vector formula](../notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md), in particular $a=28N$, $N=24300$, the fixed genus $\mathcal G$, and $p,q$ satisfying (1) there. We retain the actual sign pair of an **integer label** $n$ on the whole sum. For a lattice $M$ and a projective isotropic direction $P$ modulo $q$, put
$$
 \begin{split}
 K_e(P)&=\sum_{U\in C_e}W_e(P,U)
                       (J_{e,U}-J_{e,U}^{(p)}),\\
 H(M,P,u,t)&=
   \sum_{\substack{z\in M,\ Q_M(z)=q^2u\\[z\bmod q]=P}}
      \eta(\nu_M(z))
          \sum_{\substack{\{\pm e\}\subset R_M(p)\\
                      B(e,z)/(2a)\equiv\pm t\bmod q}} K_e(P)(z).
 \end{split}                                                       \tag{1}
$$
The inner sum counts one representative per pair. The definitions and choices are those in [the complete transfer](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md). Thus (1) retains all neighbors inside $K_e$ as well as all vectors of the given norm in the indicated direction. The congruence on the label can be imposed on the original global sum without affecting the vanishing implication from the usual Selmer group. Indeed before summing over directions it is simply the condition on the old integer $n\bmod q$ up to sign, constant throughout every old orbit. It is the **sum over directions and lattices with their original masses** which has this implication.

There is a fixed constant $C$ and a fixed reduced progression of primes $u$ such that for every large $p$ we may choose any prime $Cp<u<2Cp$ in this progression and then every sufficiently large admissible $q$ depending on $p,u$. For every $M$ there are $\gg_{p,u}q$ directions $P$ off all the prime-vector circles such that
$$
                    H(M,P,u,t)\ne0                                  \tag{2}
$$
for at least $\gg u$ different $t\bmod\{\pm1\}$ in $\mathbf F_q^\times/\{\pm1\}$. In each successful sum only one pair of prime vectors and one pair of opposite norm vectors occur. All constants in the choice of $C$ are independent of the varying primes.

## 1. Avoiding extra plane sections

In the [circle separation argument](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md) one can require the nonzero row to be off any additional list of at most $m_0$ projective plane sections, where $m_0$ is fixed after choosing $p,u$ and the planes may depend on $q$. For clarity we justify the only new issue, possible tangencies. A plane section on the nonsplit quadric over $\mathbf F_q$ is a circle or a singleton in rational points. Singletons cost $O(m_0)$ points at the end. Discard repetitions. To see that every nonsingular section is a circle, use the Hermitian matrix model of the quadric, where the rank-one matrices are parametrized by a projective column times its conjugate transpose. The equation is a nonsingular Hermitian form on the column. This is the same model as the two rulings in the circle calculation after a linear change of variables.

Choose the original circle where the local entries have two values each repeated $\gg_p q$ times. Such a circle exists by Section 1 of [the full span argument](../notes/2026-12-11-full-four-dimensional-span-at-one-arbitrarily-prescribed-large-prime-in-a-fixed-progression.md), by testing at any fixed nonzero residue at $p$. Choose $v$ off all other circles and send it to infinity, leaving the chosen circle as the rational line. Every other circle is then an affine norm circle. In the exclusion of common tangents for the second point $u_0$, omit the rational line itself from the lines to be excluded. All other common tangents remove only boundedly many points. In the discriminant pencil through $u_0$ the resulting binary quadratics are squarefree, and their only possible shared root is the direction of the rational line. Each therefore still has at least one private simple root. Every nonempty product is nonsquare, also after the degree-$p$ logarithm-coset power maps, whose ramification indices are odd. The character sum bound and the count in Section 2 of the circle calculation hold with constants depending on the enlarged list size. In the final count delete the two chosen points of intersection as there. All other points on the separating circles avoid the enlarged list. This proves the assertion, including for a varying list of bounded length.

## 2. Controlling the reverse coordinates

Fix $M$ and write $T=M_P$ for the receiving neighbor, $P^*$ the reverse direction. Use a representative of its fixed isometry class to discuss bounded vectors. Every $z$ in (1) is uniquely $q b$ for a vector $b\in T$ of norm $u$ not in $M$. Choose a generator $d$ of $P$ and write $q b\bmod qM=c_b d$. This is the restriction of a linear functional on $T/qT$ whose kernel is perpendicular to $P^*$. Up to one common nonzero scalar it is the polar functional of that isotropic line. Write
$$
             d_e=B(e,d)/(2a),\qquad n(e,qb)\equiv d_e c_b\bmod q .
$$
All $d_e$ are nonzero off the original circles.

Include in the exclusions at $M$ the hyperplanes perpendicular to **every** nonzero vector of $M$ of norm at most $4u$. Then every vector of $T$ of norm $u$ is outside $M$, and $c_b$ are distinct even up to sign except for opposite vectors. Indeed any violation would give a nonzero element $b$ or $b\pm b'$ in $T\cap M$ of norm at most $4u$, perpendicular to $P$. The number of exclusions is bounded independently of $q$.

Fix two different pairs $e,e'$. We claim that with further bounded exclusions all vectors $b$ which have even one collision
$$
                 d_e c_b=\pm d_{e'}c_{b'},\qquad Q_T(b')=u          \tag{3}
$$
lie in a rational subspace of dimension at most two. Absorb the sign in $b'$. Otherwise take three rationally independent such vectors $b_i$ and their witnesses $b_i'$. For each possible ordered list of this kind in each representative $T$ form the polynomial
$$
                 D_{\mathbf b,\mathbf b'}(X)=
         \det\left(B_T(b_i'-Xb_i,b_j'-Xb_j)\right)_{1\le i,j\le3}.
$$
It has degree six with positive leading coefficient by real positive definiteness. There are only finitely many such polynomials after $u$ is fixed. All remain nonzero for sufficiently large $q$. The three vectors $b_i'-(d_e/d_{e'})b_i$ modulo $q$ would lie in $(P^*)^\perp$, whose restricted Gram rank is two. Thus the ratio is a root. For every nonzero root $\lambda\bmod q$ exclude the section perpendicular to $e-\lambda e'$ on the original quadric. It is a proper section since these two vectors are independent even modulo $q$ for $q$ sufficiently large depending on $p$. This proves the claim for every ordered pair simultaneously. The list is formed before knowing which receiving class $T$ or which reverse functional occurs.

An integral positive binary form represents the prime $u$ at most twelve times, by the primitive basis argument of [the shell count](../notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md). Thus for any one $e$ at most $12$ signed vectors $b$ collide with any fixed other pair. The number of other pairs is $O_{\mathcal G}(p)$, uniformly. Collisions with the same pair have already been removed.

## 3. Enough survivors for a nonzero covector

Take a progression as in Section 2 of the full span argument, for one prescribed unit marking class after multiplication by $q$. At each receiving lattice the number of norm-$u$ vectors with that marking is at least $c_1 u$ with a fixed $c_1>0$. Indeed that argument gives this main-term lower bound already in one fixed coset, with $O(\sqrt u)$ error. Take $C$ large enough that the collision loss of Section 2 is less than $c_1u/3$ for $u>Cp$. The interval contains a suitable prime for every large $p$ by the prime number theorem in arithmetic progressions.

Choose a direction as in Section 1 with nonzero full row. Some $K_e(P)$ is nonzero as a covector on the common $p$-adic lattice. Its kernel modulo $p$ is a hyperplane over $\mathbf F_p$, since all values belong to the same trace-zero line. We check uniformly that $o(u)$ vectors of norm $u$ can be in this hyperplane when $Cp<u<2Cp$.

Indeed the inverse image of the hyperplane in $T$ is a sublattice of index $p$. Use a size-reduced basis with lengths $l_1,\ldots,l_4$ comparable in order to successive minima, with coordinate bounds $O(\sqrt u/l_i)$ in the norm ball. This follows, for example, by LLL reduction with fixed parameter $3/4$. Gram–Schmidt lengths cannot drop by more than a factor $\sqrt2$ per step and the size coefficients are bounded by $1/2$. Thus the lengths are nondecreasing up to a fixed factor and the coordinate bounds follow by back substitution. The lengths are bounded below by a fixed constant and their product is comparable to $p$. Hence $l_3l_4\gg\sqrt p$. Fixing the last two coordinates has at most
$$
                      O(1+\sqrt u+u/\sqrt p)
$$
choices. At each choice we have a positive binary quadratic equation with linear terms, whose coefficients are polynomially bounded in $p$ since the basis lengths are $O(p)$ and $u=O(p)$.

For completeness its number of solutions is $O_\epsilon(p^\epsilon)$ uniformly. Translate the center and clear the determinant denominator, embedding the solutions injectively into representations of a nonnegative integer by a positive integral homogeneous form $A X^2+BXY+C Y^2$. All sizes remain polynomial in $p$. At zero there is at most one solution. Otherwise multiplying by $4A$ gives a positive norm
$$
                   (2AX+BY)^2+(4AC-B^2)Y^2 .
$$
Count principal ideals of that integer norm in the maximal order of the corresponding imaginary quadratic field. At most the divisor function many integral ideals have a given norm there by prime factorization, and at most six generators per principal ideal. This proves the estimate. The resulting hyperplane bound is $O_{\epsilon,C}(p^{1/2+\epsilon})$.

We therefore retain $\gg u$ vectors $b$ with the unit marking, $K_e(P)(b)\ne0$ and no collisions. Their sign classes give distinct labels in (1), and for each label the two signs of the vector give identical contributions since the marking character and the linear evaluation are both odd. The multiple by $q$ is a unit in $k$. This proves (2).

The extra plane exclusions have been used to **find** nonzero sums with the fixed direction and label. They are not allowable deletions from the final global coefficient. Contributions at other directions, including all other lattice classes, have not been determined by this argument.
