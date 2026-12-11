# R1845 — Circle sums separate the true logarithms after summing every prime vector of a fixed lattice

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md)。以下保留全部证明正文。

# Circle sums separate the true logarithms after summing every prime vector of a fixed lattice

Use the [fixed genus and prime shells](../notes/2026-12-11-all-supersingular-markings-and-their-hecke-graph-as-prime-shells-of-one-fixed-quaternary-genus.md) with $a=13$, $N=24300$, $p$ as there, and primes
$$
        q\equiv-1\bmod p,\qquad q\equiv2\bmod3,\qquad (a/q)=-1 .
$$
Take all sufficiently large $p$ and then all sufficiently large such $q$ depending on $p$. Use one auxiliary logarithm with $J$ from [the linear harmonic calculation](../notes/2026-12-11-two-inert-logarithms-and-one-linear-harmonic-polynomial-on-both-study-prime-lattices.md). Choose $\eta=\prod_{t\mid N}\eta_t$ modulo $60$ with $\eta_t(-1)$ equal to the local Atkin–Lehner eigenvalue of $E:y^2=x^3+225$. Such choices exist and the product is odd by the negative Fricke eigenvalue.

For each fixed lattice $M$ with $R_M(p)\ne\varnothing$ consider the contribution at a **single vector** $z\in M$ to the series of exponent $Q_M(z)/q$. Sum over **all** $e\in R_M(p)$, all decorations and all $q$-neighbors with the original logarithm weights, dividing by $|\mathrm O(M)|$ as in the prime shell formula. Call this value $F_M(z)$ in $\overline{\mathbf F}_p$. It is zero unless $q\mid Q_M(z)$. We prove
$$
                       F_M(z)\ne0\quad\text{for some }z\in M.       \tag{1}
$$
In fact at each old residue in Section 4 there are $\gg_p q$ projective isotropic classes outside **every** prime-vector circle giving (1). The argument separates the whole prime shell by sections of a finite quadric. Summing over all $z$ of common norm and across the genus remains a separate issue.

## 1. Logarithms on an elliptic quadric

The quadric $X$ of isotropic lines of $M/qM$ has nonsquare determinant. It identifies with $\mathbf P^1(\mathbf F_{q^2})$. A circle is an image of $\mathbf P^1(\mathbf F_q)$ by a projective linear transformation over $\mathbf F_{q^2}$. In an affine chart the circles are the affine $\mathbf F_q$-lines with infinity adjoined and the sets $(P-h)^{q+1}=R$ for $R\in\mathbf F_q^\times$. Indeed projective changes of a rational line give the nonsingular binary Hermitian equations, with just these affine descriptions.

For each $e$ the circle $C_e$ is $B(e,z)=0$ in $X$. Use $n=B(e,z)/(2a)$ and $A=P_e z$ in trace-zero matrix coordinates at $q$. The map $z\mapsto A+n\sqrt a I$ identifies the split quadric over $\mathbf F_{q^2}$ with rank-one matrices up to scalar. Its image and kernel lines are the two rulings. At rational points these are exchanged by $q$-th powering since $A-n\sqrt a I$ is the negative adjugate. Either ruling identifies $X$ with the stated projective line, and $n=0$ is the rational line in this chart. Changes of ruling charts are projective transformations possibly composed with $q$-th powering, so all these circles belong to the same family. At $n=0$ the neighbor label is the common kernel and image.

Fix a surjective $\ell:\mathbf F_{q^2}^\times/\mathbf F_q^\times\to\mathbf F_p$. In the chart of $e$ using the kernel of $A+n\sqrt a I$, the weights of [the intrinsic logarithm](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md) at $P\notin C_e$ are
$$
             W(P,U)=\ell(P-U)\quad(U\in\mathbf F_q),\qquad
             W(P,\infty)=0.                                       \tag{2}
$$
Indeed determinant against a vector on the kernel line is a linear functional with $A$ acting on the quotient by $n\sqrt a$. This gives the prescribed logarithm change under $b+cA$. Scaling the kernel vector adds a constant in $U$. Conjugating the chart changes the sign, which can also be retained throughout. For $P\in C_e$ take all weights zero as required by the logarithm support. Given $f:C_e\to k=\overline{\mathbf F}_p$ with $\sum f=0$ put $T_e f(P)=\sum_U W(P,U)f(U)$. The origin has no effect, including after rational projective changes of chart.

## 2. A separating sum

Let $D$ be another circle. Then
$$
 \begin{array}{ll}
 \displaystyle\sum_{P\in D}T_e f(P)=0
                                &(D\cap C_e=\varnothing),\\[4pt]
 \displaystyle\sum_{P\in D}T_e f(P)=
             \ell(d)\big(f(v)-f(u)\big)
                                &(D\cap C_e=\{u,v\}).
 \end{array}                                                       \tag{3}
$$
In the second formula normalize $u=0,v=\infty$ by a rational projective transformation in (2), so $D=d\mathbf F_q\cup\{\infty\}$.

For the disjoint case $D$ has equation $(P-h)^{q+1}=R$. The product of $P-U$ over $D$ for finite $U\in\mathbf F_q$ is $(U-h)^{q+1}-R$, a nonzero element of $\mathbf F_q$. Thus every logarithm sum is zero. In the second case omit the intersection points by the support of (2). For $U\in\mathbf F_q^\times$ the product over $P\in d\mathbf F_q^\times$ is $1-d^{q-1}$. Its logarithm is $-\ell(d)$ since $d-d^q$ has order at most two in the quotient. For $U=0$ the logarithm is $-2\ell(d)$ and at infinity the weight is zero. The sum-zero condition gives (3).

Let $m$ be the number of pairs $\{\pm e\}$ on the shell. For fixed $p$ and sufficiently large $q$ their circles are distinct even geometrically and no two are tangent. Indeed two distinct normals have nonzero Gram determinant by real positive definiteness. Avoiding the finitely many prime divisors of these determinants ensures that the intersection line of the planes meets the quadric in two distinct geometric points.

Fix one circle and a point $v$ on it off all the others. All but $O_m(1)$ choices of a second point $u$ on it admit $\gg_{m,p}q$ circles $D$ meeting just this circle at $u,v$, disjoint from the others and with $\ell(d)\ne0$.

Take $v=\infty$, so the selected circle is a real line. The others are affine norm circles. Exclude their intersections with the selected line and its intersections with the common tangent lines of each pair of other circles over the algebraic closure. There are at most four common tangents per pair by dual conic intersection. None is the selected line by nontangency. Translate the remaining $u$ to zero. For a circle with center $h_j$ and radius parameter $R_j$, the directions $d$ through zero meeting it are exactly those where the binary form
$$
     D_j(d)=(\bar h_j d+h_j\bar d)^2
                     -4d\bar d(h_j\bar h_j-R_j)
$$
is a square or zero. Conjugation denotes the linear involution on the quadratic extension, so these are binary quadratics over $\mathbf F_q$. Their roots are simple since zero is off the circle, and no two forms share a root by the tangent exclusions.

Requiring every $D_j$ nonsquare selects $2^{1-m}(q+1)+O_m(\sqrt q)$ projective directions by expanding quadratic character indicators and using the Weil bound on squarefree products. For the kernel of $\ell$ repeat the calculation after $d\mapsto d^p$ on directions. On $\mathbf P^1$ this is the degree-$p$ power map in split coordinates $d/\bar d$, with odd ramification indices. Each nonempty product still has an odd-order zero, so the same character bound applies with $O_{m,p}(\sqrt q)$ error. The image on rational directions is the kernel of $\ell$ and every image fiber has size $p$. Multiplying the power map by any fixed direction gives the identical argument for every coset of that kernel. Subtraction leaves
$$
           (1-1/p)2^{1-m}(q+1)+O_{m,p}(\sqrt q)
$$
directions. In particular each prescribed logarithm occurs $2^{1-m}(q+1)/p+O_{m,p}(\sqrt q)$ times. This proves separation using only the quadratic character bound, equivalently Hasse–Weil on the smooth double covers after removal of square factors.

## 3. Every local transport occurs often

Fix $p$, a marked source $x$, and range over marked targets $y$. Let $I_{xy}$ be the lattice of morphisms carrying the source marking into the target marking, with norm degree. At $p$ identify its completion with the division order by a local isomorphism of unit degree, so degree is a unit times reduced norm. Take every class $b\bmod p I_{xy}$ of degree $-1\bmod p$. The number of actual degree-$q$ morphisms in each pair $(y,b)$ is
$$
                          2(q+1)/H+O_p(\sqrt q),                   \tag{4}
$$
where $H$ counts all such pairs for this source.

Indeed the lattice cosets are everywhere locally isometric. At split primes the Hom lattice in bases adapted to the markings is the usual Eichler matrix lattice with determinant times a unit, absorbed by diagonal multiplication. At $p$ the degrees of the two unit classes agree modulo $p$. Scale the second representative by a central unit in $1+p\mathbf Z_p$ to match the exact degrees, then multiply by the quotient of the two representatives in division coordinates. This is an isometry taking one coset to the other. These descriptions use the integral Tate module description of Hom away from $p$ and the maximal division order at $p$, where the marking imposes no condition.

The quaternary coset theta series are weight-two modular forms on a common principal congruence group by the theta transformation law. Differences are cuspidal. For example take as base lattices $pI_{xy}$ and use their finite discriminant modules. Under a slash by a full-level matrix the constant term of each coset component is the coefficient of the zero component in the finite transformation, identical under local isometries. Equivalently the cusp constants are identical finite Gaussian sums of the cosets. Integral exponents give modularity on a common $\Gamma_1$ by adjoining translation. The prime coefficient of each cusp difference is $O_p(\sqrt q)$ by the weight-two Ramanujan bound and oldform decomposition, see [Deligne, Section 8](https://numdam.org/item/10.1007/BF02684373.pdf). Summing counts over the pairs gives $2(q+1)$ since the kernels are all lines and each marked target has two scalar automorphisms. This proves (4).

For the linear polynomial $\overline J_y$ on transports of a fixed $w$ with $a_w\ne0$, every value in $\mathbf F_{p^2}$ occurs at a target with $h_1(y)\ne0$, each at $\gg_p q$ lines. Choose models over $\mathbf F_{p^2}$ with square Frobenius scalar $-p$, and frames over the unramified quadratic base. In the division coordinates $\mathcal R_p=\mathcal O_{p^2}+\Pi\mathcal O_{p^2}$ conjugate a first transport further by $1+\Pi b$ with variable $b$ modulo $p$. This does not change the degree class. On the radical modulo $p$ the change in $w$ is the commutator with its diagonal residue, multiplication of $\Pi b$ by a nonzero trace-zero scalar since $a_w\ne0$. This ranges over the whole radical modulo $p$.

The lower-left entry divided by $p$ on the radical modulo $p$ is an isomorphism onto $\mathbf F_{p^2}$ as an $\mathbf F_p$-space. In a division frame diagonalizing the unramified order the two off-diagonal entries of $\Pi b$ are a unit times a residue and $p$ times a unit times its conjugate. Changing the adapted frame has upper triangular reduction, so on radical elements it multiplies this lower-left coordinate by a unit modulo $p$. Hence $2c_0 a_w$ is fixed and $h_1 C$ takes all stated values. A target with $h_1\ne0$ exists for large $p$ because the fixed nonzero pulled-back invariant differential on the good modular curve has bounded zero divisor, whereas the number of marked supersingular points grows linearly. This gives the assertion by (4).

## 4. The entire marked sum

Fix an old residue $\xi$ of $z$ modulo $60pM$ with at least one decorated $e$ satisfying
$$
              n(\xi)\ne0\bmod p,\qquad
              \nu(P_e\xi)\in(\mathbf Z/60)^\times,                  \tag{5}
$$
where $\nu$ is the scalar on the order-$60$ subgroup of the marking. These residues exist by the local description in (1) of the fixed genus calculation. For each decoration the neighbor polynomial is evaluated on $P_e z$ transported by the neighbor isogeny. This depends only on the fixed residue since $P_eM=L_0(e)$. Its sum over neighbors is zero. Indeed when $a_{P_e\xi}\ne0$ choose a global representative of that $p$-class with the split marking conditions and regular nonsplit residue at $q$ by approximation. The unique unramified CM lift and the formula $J=2\lambda\log_E(\phi)/p\bmod p$ on quotient points give zero by $a_q(E)=0$. Such $p$-classes span $L_0/pL_0$, so linearity gives the claim for every class.

For each pair $\{\pm e\}$ the contributions combine to $T_e f_e(P)$ up to the common mass denominator, with $P$ the projective residue of $z$ at $q$. Use one chosen decoration at $e$ and denote the transported polynomial values by $J_U$. Changing an endpoint acts by the corresponding Atkin–Lehner involution. Its eigenvalue on the logarithm cancels the local character change and the matrix rule transports with the line. This follows on unit classes from the unramified reading, then on all classes by linearity. The relation on $\phi$ is up to fixed cusp torsion killed in the reading. At $2$ the two trace-zero scalars on opposite factors are negatives modulo four.

For the opposite ternary orientation at the same $e$ identify the new ternary space by negation followed by $p$-Frobenius conjugation of the marked curve. This preserves (4) of the fixed genus construction since the pure quaternion residue goes to its negative under residue field conjugation. Match endpoints by the same conjugation. The marking character changes sign, the logarithm weight changes sign up to a constant by $A\mapsto-A$ with the root $n\sqrt a$ held fixed, and the new polynomial is $-J_U^p$. The last rule follows by functoriality of the unramified reading on a spanning set. The $q$-torsion identifications here use the Frobenius isogeny on the source and its quotients. Finally the isometry $-1$ on $M$ identifies the data for $e$ with those for $-e$ at the opposite input $-z$. Negating both $w$ and $n$ fixes the logarithm weight and negates both the polynomial and the odd marking character. This doubles the contribution. Consequently in (2) we use
$$
                     f_e(U)=16\,\eta(\nu(P_e\xi))(J_U-J_U^p).       \tag{6}
$$
The count precedes division by $|\mathrm O(M)|$. Only $J_U$ is conjugated in (6), even if the marking character is quartic.

By Section 3 a circle satisfying (5) has two distinct values of (6), each on $\gg_p q$ points. There are $\gg_p q^2$ ordered pairs $u,v$ off all other circles with different values satisfying the exclusions in Section 2. For each such pair even after deleting $u,v$ from the summation over $D$, the separating sum is nonzero for $\gg_p q$ circles $D$. Indeed the two deleted values of the whole function are independent of the direction, whereas (3) takes $p$ distinct values with positive proportions by Section 2. Every remaining point is off all the circles of prime vectors. At most two orderings give the same $D$ since the intersection with the selected circle is exactly that pair. Thus $\gg_p q^3$ circles have nonzero sum of the entire function $\sum_e T_e f_e$, taken once per pair of vectors. Each point of $X$ lies on $q(q+1)$ circles, by taking it to infinity and counting affine lines. Hence $\gg_p q$ projective points off their union have nonzero whole sum. Lifting any such residue together with $\xi$ by the Chinese remainder theorem proves (1).

This uses no choice of one neighbor, orientation or prime vector in defining $F_M$. The separating circle is a test on the finite argument **before** summation over vectors of common norm. It does not show that inserting such a cutoff in a global theta coefficient preserves the implication from the usual Selmer group.
