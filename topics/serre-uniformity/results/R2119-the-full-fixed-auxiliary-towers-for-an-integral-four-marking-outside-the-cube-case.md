# The full fixed auxiliary towers for an integral four marking outside the cube case

Fix a finite set $\Lambda$ of primes containing two and three. Let $E/\mathbf Q$ be non-CM with integral $J=j(E)$, with a nonsplit normalizer marking at four. Assume $J$ is not a cube. Write $D=\mathbf Q(\sqrt{J-1728})$.

**Theorem.** Suppose $D$ has a ramified prime outside $\Lambda$. Apart from finitely many invariants depending on $\Lambda$, the simultaneous linear image on all Tate modules at $\Lambda$ is the group
$$
      \left\{g\in\prod_{\ell\in\Lambda}\mathrm{GL}_2(\mathbf Z_\ell):
                      g_2\bmod b\in N_{\rm ns}(b)\right\}
           \qquad(b=4\ \text{or}\ 8) .                             \tag{1}
$$
Here $b=8$ precisely when there is a nonsplit marking at eight, in bases adapted to the markings. This holds for every twist. In particular no hypothesis on $D$ is needed for all sufficiently large actual nonsplit-normalizer primes $p$ on this family. The threshold may depend on $\Lambda$ and is ineffective.

Together with [the cube case](R2119-the-complete-linear-image-at-every-fixed-finite-set-of-auxiliary-towers-on-the-integral-three-and-four-marking.md), this gives the alternatives for the entire integral four marking at sufficiently large $p$. The only extra family in (1) has the explicit parametrization of [the two Pell sequences at eight](R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight.md). In particular an actual eight marking and an integral cube cannot coexist at sufficiently large $p$, since even with the possible joint character in the cube theorem its image contains the full pure determinant-one kernel at four.

## 1. The geometric inequality

Use $m$ supported on $\Lambda$ with $16\cdot9\mid m$. Put
$$
 A=\mathrm{SL}_2(\mathbf Z/m),\qquad
 H=\{g\in A:g\bmod4\in H_4\},
$$
where $H_b$ denotes the determinant-one nonsplit normalizer modulo $b$. Let $G$ be the actual image modulo $m$ enlarged by $-I$ and $\Sigma=G\cap A$. We have $\Sigma\subset H$. For fixed $m$ we can assume the geometric modular curve for $\Sigma$ has genus zero and at most two cusps by the integral-point argument of [the cube theorem, §1](R2119-the-complete-linear-image-at-every-fixed-finite-set-of-auxiliary-towers-on-the-integral-three-and-four-marking.md). Only finitely many rational invariants are lost. Write $C_2,C_3$ for the conjugacy classes in $A$ of the usual lifts of the elliptic generators
$$
              \begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
              \begin{pmatrix}0&-1\\1&-1\end{pmatrix}.
$$
Put $\eta_i=|C_i\cap\Sigma|/|C_i\cap H|$, $n=[H:\Sigma]$. The four-cover has two order-two elliptic points and one order-three point. Thus the elliptic fixed counts for $\Sigma$ are $2n\eta_2,n\eta_3$ by counting conjugators. The genus formula with $c\le2$ cusps gives
$$
          0=1+\frac n3-\frac{n\eta_2}2-\frac{n\eta_3}3-\frac c2,
                     \qquad 3\eta_2+2\eta_3\ge2 .                   \tag{2}
$$
Each $\eta_i$ is bounded by the proportion allowed in any one projection, with the uniform measure on $C_i\cap H$. The projections at odd primes are unrestricted in $H$.

In $H_4/\{\pm I\}\simeq S_3$ the image of $\Sigma$ contains a transposition. Otherwise the actual binary sign would factor through the determinant modulo $m$, contrary to the ramified prime of $D$ outside $\Lambda$. If this projection were proper it would have order two, giving $\eta_2\le1/3,\eta_3=0$ by conjugating inside $H_4$, impossible. Thus $\Sigma$ projects onto $H_4$.

At three the mod-three projective group of $A$ is $A_4$. If the image of $\Sigma$ there is contained in $V_4$, the actual action on the three partitions of the four lines into two pairs factors through the determinant modulo $m$. This abelian action contains an odd permutation by determinant surjectivity at three. It therefore fixes a partition. For a model $y^2=x^3+a x+b$ the pairing resolvent has roots $2a/3-\sqrt[3]\Delta/3$ with the three choices of cube root, by [the ternary calculation, §1](R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube.md). Thus $\Delta$ would be a rational cube, and so would $J=(-48a)^3/\Delta$. The only remaining proper projective subgroups have order three, giving $\eta_2=0$ and $\eta_3\le1/2$ since the order-three conjugacy class has size four. This contradicts (2). The linear projection modulo three is full since $-I\in\Sigma$.

## 2. All odd prime factors

For $\ell\ge5$ the projective reductions of the elliptic generators give the involutions and elements of order three in $\mathrm{PSL}_2(\mathbf F_\ell)$, respectively. Each forms one conjugacy class. For order two lift with trace zero and for order three choose the lift of trace $-1$. The characteristic polynomials are separable, and a general linear conjugator can be adjusted to determinant one by surjectivity of the centralizer norm. The class sizes are at least $\ell(\ell-1)/2,\ell(\ell-1)$ respectively, since the centralizers in the special linear group of the lifts have order at most $\ell+1$, with two lifts in the trace-zero class only.

Let $B$ be a proper projective projection. If $\ell\mid|B|$ it is contained in a point stabilizer. Indeed two distinct Sylow $\ell$-subgroups would have different fixed points, hence would generate the full group by upper and lower elementary matrices. In the point stabilizer each proportion is at most $2/(\ell+1)$ by counting fixed points on the projective line, contradicting (2).

For $\ell\nmid|B|$, omit the trivial subgroup. Point stabilizers of its action on the geometric projective line are cyclic, and each nonidentity element fixes precisely two points. If $s_i$ are the stabilizer orders for one representative of each orbit with nontrivial stabilizer, counting these fixed points gives
$$
      \sum_i(1-1/s_i)=2-2/|B|.
$$
There are either two entries, both $|B|$, or the list is $(2,2,t)$, $(2,3,3)$, $(2,3,4)$ or $(2,3,5)$ by ordering the entries in this equality. In the two-entry case the group is cyclic. In the $(2,2,t)$ case the order is $2t$ with $t\le(\ell+1)/2$ by the split or nonsplit cyclic projective torus. These two cases give at most $(\ell+1)/2+1$ involutions and two elements of order three. Indeed for order $j=2,3$ the number is $\frac12\sum_{j\mid s_i}(|B|/s_i)(j-1)$. For the last three lists the same formula gives the pairs of counts $(3,8),(9,8),(15,20)$, and the orders are $12,24,60$ respectively. In the second of these $\ell\ge7$ by divisibility of the group order, and in the last $\ell\ge11$ by divisibility and properness. In each case division by the two lower bounds on class sizes gives $3\eta_2+2\eta_3<2$ (in the first two cases at most $(3\ell+13)/(\ell(\ell-1))$). Hence all these linear projections modulo $\ell$ are full.

For $\ell\ge5$ the projection lifts to the full special linear group modulo $\ell^{v_\ell(m)}$. Indeed for any lift $U+\ell X$ of $U=I+E_{12}$ its $\ell$-th power equals $I+\ell E_{12}$ modulo $\ell^2$. The correction terms after dividing by $\ell$ sum modulo $\ell$ to $\sum_{i=0}^{\ell-1}U^i X U^{\ell-1-i}=0$ by summing polynomials of degree at most two. The conjugates of $E_{12}$ span the trace-zero space by elementary conjugation. This fills the first layer, and $\ell$-th powers fill successive layers. These full projections are pure factors of $\Sigma$, proceeding in descending order of $\ell$. Indeed no smaller prime factor group has order divisible by $\ell$, and every nontrivial quotient of the $\ell$-factor has order divisible by $\ell$ since elementary unipotents generate it. The subgroup with surjective projections to this factor and the remaining image is a fiber product over a common quotient, which must be trivial.

At three consider the intersection of the projection with the kernel modulo three, reduced modulo nine as a subspace of $\mathfrak{sl}_2(\mathbf F_3)$. This is an irreducible module under the residual special linear group. The quaternion subgroup acts through three distinct nontrivial sign lines as in [the cube theorem, §4](R2119-the-complete-linear-image-at-every-fixed-finite-set-of-auxiliary-towers-on-the-integral-three-and-four-marking.md), permuted transitively by order three. If the subspace were zero, conjugating a lift of either elliptic generator by the kernel at three would move it among nine distinct matrices modulo nine, with at most one allowed in the projection. Indeed the trace-zero centralizer of either nonscalar reduction has dimension one (including the nontrivial unipotent). This gives $\eta_i\le1/9$ for both $i$, impossible. Thus powers again yield the full projection. It too is a pure factor. Any nontrivial common quotient with the two-projection would be solvable, and would have a quotient of order three since the three-factor is generated by unipotents of three-power order. But any quotient of order three of the two-projection would factor through $H_4$, whose abelianization is a two-group by inversion of its normal order-three subgroup. This finishes the odd factors.

## 3. The scalar direction from the actual determinant

Write $\Sigma_2$ for the remaining two-projection, normalized by the projection of $G$. For $b=4$ or $8$ suppose its reduction modulo $b$ is $H_b$, with the projection of $G$ there in the full normalizer. Let $U$ be the first layer of $\Sigma_2$ at $b$, a subspace of $\mathfrak{sl}_2(\mathbf F_2)$ given by $I+bX$ modulo $2b$. View the residue plane as $\mathbf F_4$ with Frobenius $\sigma$. In the full matrix space one has
$$
           M_2(\mathbf F_2)=\mathbf F_4\oplus\mathbf F_4\sigma .
$$
The second summand consists of trace-zero operators, and on the first summand matrix trace is field trace. The trace-zero space splits as the scalar line and the irreducible plane $\mathbf F_4\sigma$ under conjugation by $\mathbf F_4^\times$. The scalar projection is averaging by this order-three group.

Take an element of $G$ of determinant $1+b\bmod 2b$ by cyclotomic surjectivity. Since its reduction belongs to $H_b$, multiplying by an element of $\Sigma$ makes its two-component $g=I+bX\bmod 2b$, with $\operatorname{tr}X=1$. Take $z\in\Sigma_2$ reducing at two to a transposition. Then $[g,z]$ supplies $X-\operatorname{Ad}_z X\in U$. On the first summand conjugation by $z$ is field Frobenius, and the second summand is preserved. Thus the scalar component of this difference is the trace of the multiplier part of $X$, equal to one. Since $U$ is stable, averaging gives the scalar direction in $U$.

For $b=4$, if $U$ is full then successive squaring gives all higher kernels and proves the determinant-one assertion for $b=4$. Otherwise $U$ is exactly the scalar line. Modulo eight quotient the preimage of $H_4$ in the special linear group by $\{I,5I\}$. This is an extension by the irreducible plane $V=\mathbf F_4\sigma$, split by $H_8/\{I,5I\}$. The image of $\Sigma_2$ is another complement. These complements are conjugate by $V$. Indeed the difference cocycle on $H_4$ can be made zero on its normal order-three subgroup by averaging there, and is then zero everywhere since the subgroup has no invariant vector on $V$. Thus after conjugation the reduction is $H_8$. The projection of $G$ must normalize $H_8$ and hence its unique subgroup of order three, all elements of odd order lying in the abelian multiplier group. Normalizing this subgroup preserves the quadratic order generated by it, so the projection lies in the full nonsplit normalizer at eight.

## 4. No additional layer above eight

In this last case the geometric map of the curve of $\Sigma$ to the marked curve at eight has two cusps in the source, since it has at most two and the target has two by [the eight-cover calculation, §1](R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight.md). Both curves have genus zero. Each cusp thus has one point above it, accounting for all ramification by Riemann–Hurwitz. In particular the map is unramified above the elliptic point of order three on the target.

Take an order-three elliptic generator fixing the corresponding target coset, conjugated into the target group in $A$. It fixes every coset in the fiber by this unramifiedness. Hence all its conjugates by the target group belong to $\Sigma$. Conjugation at two by the principal kernel at eight supplies in the first layer at eight the image of $1-\operatorname{Ad}_R$ on the trace-zero space, where $R$ is an order-three element modulo two. This image is the entire plane $V$. Together with the scalar direction in §3 it fills the layer. Squaring now gives all remaining special linear kernels.

For either $b$ the resulting $\Sigma$ contains a conjugate of the order-two elliptic lift of §1, since the marked curve has order-two elliptic points. Its square is $-I$, so one of its two signs in the actual image already yields $-I$. The actual determinant-one group is therefore $\Sigma$. The arithmetic image lies in the indicated full normalizer and has surjective determinant, proving (1) at level $m$.

Finally take $m_0=8\prod_{\ell\in\Lambda,\ \ell\ne2}\ell$ and $m=m_0\prod_{\ell\in\Lambda}\ell$. Both possibilities contain the full general linear kernel above $m_0$ modulo $m$. The argument of [the cube theorem, §5](R2119-the-complete-linear-image-at-every-fixed-finite-set-of-auxiliary-towers-on-the-integral-three-and-four-marking.md) gives the entire kernel at infinite level by powers and compactness. Only finitely many $J$ were dropped. For those, Serre's open image theorem bounds the exceptional primes uniformly over twists. The conductor condition on $D$ follows at sufficiently large $p$ from [the binary sign lower bound](R2119-a-square-root-lower-bound-for-the-binary-sign-discriminant-at-every-integral-four-marking.md), since a fixed finite support allows only finitely many quadratic fields.
