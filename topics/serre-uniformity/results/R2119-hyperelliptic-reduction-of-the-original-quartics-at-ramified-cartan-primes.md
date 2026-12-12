# Hyperelliptic reduction of the original rational quartics at ramified Cartan primes

Let $p>37$ be an actual nonsplit Cartan normalizer prime of a non-CM elliptic curve $E/\mathbf Q$, let $K$ be its Cartan sign field, and let $q>3$, $q\ne p$, divide $\operatorname{disc}K$. The statement applies both to the three families of R1885 and to every rational principal polarization in the exact genus-three spectrum for the single $2p$ graph, for every residue class of $p$.

**Theorem (proved).** Every one of these rational quartics has potentially good hyperelliptic reduction at $q$ if $q\equiv1\pmod4$ or $q>2p$. For the R1885 families without the two-gluing, $q>p$ suffices. A first supersingular sufficient bound before using the condition at two is
$$
 q>\max\left\{\frac{m^2}{d},\frac{m^2}{p r^*}\right\},             \tag{1}
$$
where the integers $m,d$ and the dual binary minimum $r^*$ are defined below. In particular $r^*\ge2$ gives $q>2p$ for either form of the $2p$ construction.

After good reduction, the 28 contact divisors specialize bijectively to the unordered pairs of distinct points from the eight Weierstrass points. All their contact differences specialize to nonzero two-torsion. Consequently the presence of one prime in the stated range excludes every characteristic-zero hyperflex on every corresponding quartic. At a local field of good reduction splitting all bitangents, all 56 contacts are already rational over that same local field. These statements concern the actual specializations of the 28 marked divisors, including the single rational bitangent.

## The matrices and kernels in the two constructions

After identifying $E^K$ with $E$ geometrically, the original quotient is an isogeny $\pi:E^3\to A$, and the pullback of its polarization in product coordinates is $Q=P\oplus d$. Here $P$ is the positive definite symmetric integral binary block of determinant $d$. Write $m$ for the exponent of the entire kernel of $\pi$ and $\Theta$ for the original trace-zero Cartan map on $E[p]$. Write $e_j$ for the $j$-th basis vector of the binary block and use $(v_1,v_2,v_3)$ for the three source coordinates.

| Construction | $d=m$ | Kernel at $p$ | Optional kernel at two | Radical of $P\bmod p$ |
|---|---:|---|---|---|
| R1885 without the two-gluing | $p$ | $(x,0,\Theta x)$ | none | first axis |
| R1885 with the two-gluing | $2p$ | $(x,0,\Theta x)$ | $(0,y,y)$ | first axis |
| Exact spectrum of the single $2p$ graph | $2p$ | $(0,x,\Theta x)$ | $(0,y,y)$ | second axis |

These are [R1885, (3)–(4)](R1885-common-rational-threefold-class-number-quartics-and-unique-bitangent.md) and [(2)–(3) of the exact genus-three spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md), respectively. Define
$$
 L_P=\{v\in\mathbf Z^2:Pv\equiv0\bmod p\},\qquad
 r^*=\min_{0\ne v\in L_P}P[v]/p,\qquad P[v]=v^tPv .
$$
This is a positive integral minimum. The original binary minimum $r=\min_{0\ne v\in\mathbf Z^2}P[v]$ is at least two in every family under consideration. This follows directly from the negative genus condition, equivalently the fact that $P$ does not represent one. The binary $E^2$ and the third $E^K$ each embed into $A$ because neither meets the full kernel. For the binary block the last coordinate of the graph map is injective on each primary part. The optional two-gluing in R1885 is on a different pair of binary axes from its $p$-gluing, which does not change these assertions.

## The fourth root of unity and its two signs

The curve acquires good reduction at $q$, with $j=1728$ on the special fibre. Indeed potentially multiplicative inertia acts projectively through a unipotent group on $E[p]$ up to a scalar twist. Its intersection with the nonsplit normalizer has trivial projective image. In the potentially good case inertia acts through the automorphisms of the good geometric special fibre. Its determinant at $p$ is one as $q\ne p$. An inertia element outside the Cartan therefore has square $-1$ and order four on $E[p]$, and in residue characteristic greater than three this forces $j=1728$. Denote the special fibre by $E_0$ and the corresponding order-four automorphism by $i$. Its conjugation action on the actual nonsplit Cartan is the nontrivial involution, hence
$$
 i\Theta=-\Theta i \quad\text{on } E_0[p].
$$
Twists and prime-to-$q$ isogeny kernels can all be identified over a finite good-reduction extension.

The endomorphism
$$
 S=\operatorname{diag}(i,i,-i)
$$
preserves the displayed $p$-kernel, since its active binary coordinate is multiplied by $i$ and its last coordinate by $-i$. It preserves the optional two-kernel since the two signs agree on two-torsion. It preserves $Q$ since the integer binary matrix commutes with scalar $i$ and the Rosati dual of $i$ is $-i$. It descends to a polarized automorphism, again denoted $S$, of the good geometric special fibre of $A$, and $S^2=[-1]$.

## Fixed elliptic factors and their endomorphisms

Suppose the polarized geometric special fibre is decomposable. Use its canonical product decomposition into indecomposable principally polarized factors, unique up to order and polarized isomorphism. The subvariety factors of the given product are permuted by polarized automorphisms. One description is via the irreducible components of a theta divisor, whose connected stabilizers recover the complementary factors. The permutation induced by $S$ is an involution since $[-1]$ preserves each factor. In dimension three, a decomposition has dimensions $1+2$ or $1+1+1$. Thus $S$ fixes an elliptic direct factor. The induced automorphism on it has square $-1$, so that factor is isomorphic to $E_0$ and its induced automorphism under an isomorphism is one of $i,-i$. Write $j_0:E_0\hookrightarrow A$ for the inclusion. Its polarization degree is one.

The homomorphism $w=m\pi^{-1}j_0:E_0\to E_0^3$ is integral since $\ker\pi$ is killed by $m$. The polarization degree formula and the original kernels give
$$
 Q[w]=m^2,\qquad w(E_0[p])\subseteq\ker\pi[p].                     \tag{2}
$$
In the first formula $Q[w]$ is the integer scalar $w^\dagger Qw$ for the product polarization and the canonical polarization on $E_0$. The second follows from $\pi w=[m]j_0$ and $p\mid m$. The equation $S j_0=j_0(\pm i)$ shows that the first two entries of $w$ both commute with $i$ and the last anticommutes, or the first two both anticommute and the last commutes. Zero entries cause no ambiguity.

The integral commuting endomorphisms are $\mathcal O=\mathbf Z[i]$. In the ordinary case $q\equiv1\pmod4$ this is the whole endomorphism ring since it contains the maximal Gaussian order. In the supersingular case the quaternion centralizer of $\mathbf Q(i)$ is $\mathbf Q(i)$ itself and its integral elements are Gaussian integers. More explicitly choose $E_0:y^2=x^3-x$ over $\mathbf F_q$ for $q\equiv3\pmod4$, and let $\Pi$ be its $q$-power Frobenius. Then $\Pi i=-i\Pi$. Every anti-commuting endomorphism $\varphi$ has zero differential, since its differential on the one-dimensional tangent space anticommutes with the nonzero scalar differential of $i$ in odd characteristic. Consequently $\varphi$ factors through the relative $q$-Frobenius, since $q$ is the residue characteristic and the curve is defined over $\mathbf F_q$. Its remaining factor commutes with $i$. Thus the integral anti-commuting endomorphisms are $\mathcal O\Pi$ and their positive degrees are $q\,N(z)$ with $0\ne z\in\mathcal O$. This includes all geometric endomorphisms.

The image of $j_0$ cannot be a purely Gaussian fixed line contained in the binary block or the third axis. For the binary block such a line in $E_0^2$ is parametrized by a primitive Gaussian column $v\in\mathcal O^2$, even in the supersingular case whenever the line has a Gaussian parametrization. Divide the two Gaussian coefficients by their gcd. The resulting map is an embedding by Bézout and has the same image. The product polarization restricts to degree $P[\Re v]+P[\Im v]\ge r>1$. The binary block embeds in the quotient. The pure third elliptic factor embeds with degree $d>1$. This already rules out the ordinary case: either choice of sign forces all noncommuting entries to vanish.

For supersingular $q$, first suppose the last coordinate is anti-commuting and nonzero. Equation (2) implies $d q\le m^2$. If instead the binary coordinates are anti-commuting and at least one is nonzero, write them $(z_1\Pi,z_2\Pi)$ with $z_i\in\mathcal O$. Their contribution to $Q[w]$ is
$$
 q\bigl(P[\Re z]+P[\Im z]\bigr),\qquad z=(z_1,z_2).
$$
The binary coordinate *outside* the $p$-graph axis vanishes on all of $E_0[p]$ by (2). As $\Pi$ is invertible on this prime-to-$q$ torsion, the corresponding $z_i$ belongs to $p\mathcal O$. Here $\mathcal O/p\to\operatorname{End}(E_0[p])$ is injective: a Gaussian endomorphism killing $E_0[p]$ factors through $[p]$, and its integral quotient commutes with $i$. This is valid for split as well as inert $p$ in the Gaussian field. Thus $\Re z,\Im z\in L_P$ by the radical column of the table. At least one is nonzero, so (2) gives $q p r^*\le m^2$. If the anti-commuting entries all vanish, the pure-line argument applies. This proves (1).

There is no need to discard dual minimum one in the uniform $2p$ bound. Indeed $w(E_0[2])\subseteq\ker\pi[2]$ since $m=2p$, so the first entry of $w$ kills $E_0[2]$ in both glued constructions. In the anti-commuting binary case this forces $z_1\in2\mathcal O$ since $\Pi$ is invertible on $E_0[2]$ and the same factorization by multiplication by two applies. In both displayed bases the second diagonal entry of $P$ is even. Thus each of $P[\Re z],P[\Im z]$ is divisible by $2p$, and the nonzero contribution costs at least $2pq$. As $m^2=4p^2$, this gives $q\le 2p$. The case of the last coordinate anti-commuting already gives $q\le m^2/d=2p$. This proves the stated uniform bound.

## Simultaneous specialization of the contacts

Take a finite extension where the rational quartic $C$ has stable reduction, the polarized threefold has good reduction, and the arithmetic Torelli twist relating it to $\operatorname{Jac} C$ is identified. Its stable special fibre is of compact type since its Jacobian is good. The induced principal polarization on the Jacobian is the product of the polarizations of the positive-genus components. Indecomposability gives just one such component. an unmarked stable tree with one positive-genus component cannot contain any rational vertices, by its leaf condition. The curve has good reduction over this extension. By polarized Torelli one of $S,-S$ is induced by an actual curve automorphism. Its square induces $[-1]$, which is induced by a curve automorphism in genus three only on a hyperelliptic curve. Thus the good geometric special fibre is hyperelliptic.

In odd characteristic its 28 odd theta characteristics are precisely the bundles $\mathcal O(W_i+W_j)$ for $i<j$, with $W_1,\dots,W_8$ its Weierstrass points. Their squares are canonical. They are pairwise distinct with one independent section each, since two distinct Weierstrass points do not form a fibre of the hyperelliptic pencil and that pencil is the sole degree-two series of positive dimension. There are exactly 28 odd characteristics. On the good model the spin torsor specializes bijectively on geometric fibres, with parity preserved in residue characteristic different from two. Each marked effective generic contact divisor specializes to the indicated pair, by uniqueness in the degree-two linear system. A doubled point cannot have two distinct specializations, proving the characteristic-zero hyperflex exclusion.

For every labelled contact divisor $U_j+V_j$, independently of its orientation,
$$
 \overline{[U_j-V_j]}=\mathcal O(\bar U_j+\bar V_j)\otimes(g^1_2)^{-1}
     \quad\text{in }\operatorname{Jac}(C_0)[2]\setminus\{0\}.
$$
Indeed $2\bar V_j\sim g^1_2$. In particular, for two bitangents the difference of their specialized contact differences is exactly the specialization of the difference of their global theta characteristics. Over a local field of good reduction splitting all bitangents, residue Galois fixes every one of these 28 pairs, hence all eight individual Weierstrass points. The closure of each degree-two contact divisor has distinct special points, so it is finite étale there and splits by Hensel's lemma. This last assertion is after good reduction. The original rational curve need not have good reduction over $\mathbf Q_q$.

In particular the [opposite contact inertia theorem](R2119-opposite-inertia-on-the-two-rational-bitangent-contacts-with-and-without-two-gluing.md) applies throughout these ranges to the unglued families and the exact $2p$ spectrum. For every member of the latter spectrum the product of all ramified rational primes $q>3$ with $q\equiv1\bmod4$ or $q>2p$ divides the discriminant of the quadratic étale algebra of its rational bitangent contacts. For the unglued families each such $q$ is unramified in that algebra. The argument supplies no absolute upper bound on the discriminant or on $p$.
