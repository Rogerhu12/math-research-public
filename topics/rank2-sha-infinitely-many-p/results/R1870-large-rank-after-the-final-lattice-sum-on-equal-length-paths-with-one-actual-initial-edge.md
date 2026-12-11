# R1870 — Large rank after the final lattice sum on equal-length paths with one actual initial edge

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-large-rank-after-the-final-lattice-sum-on-equal-length-paths-with-one-actual-initial-edge.md)。以下保留全部证明正文。

# Large rank after the final lattice sum on equal-length paths with one actual initial edge

Use the [two-logarithm incoming trace](../notes/2026-12-11-one-incoming-trace-of-the-two-logarithm-sum-recovers-every-active-line-weight.md) and its [path and final summation conventions](../notes/2026-12-11-unbounded-hecke-degree-on-the-second-direction-even-at-one-receiving-vector.md). Thus $N=24300$, $a=28N$, and all three primes are $-1\bmod120$ and $1\bmod7$, with $q,r\equiv-1\bmod p$. Take $p$ sufficiently large, then $q$ sufficiently large depending on $p$, then $r$ sufficiently large depending on $p,q$. Write $k=\overline{\mathbf F}_p$.

Fix **one** lattice $M$ of the receiving genus, and **one** outgoing $q$-edge $P$ there. Use the actual initial field
$$
                     F(S)=A_M(P,S),\qquad S\in X_r(M),
$$
including all prime vectors, their markings, all lines and both prescribed logarithms. No variation of a line weight is needed. For paths of the same length starting with this edge and returning to the marked isometry class of $M$, carry this field to the endpoint and take the actual final norm sums
$$
          \Lambda_M(H)_u=
            \frac1{|\mathrm O(M)|}
             \sum_{\substack{b\in M\\Q_M(b)=ru}}
                       \eta(\nu_M(b))H([b]_r)(b),                   \tag{1}
$$
with the same zero convention. This is $\Lambda$ applied to fields supported at one receiving class. We take separate columns for the paths, retaining their original summands.

**Theorem.** For every $\epsilon>0$, the matrix of (1) on these paths has rank
$$
                       \boxed{\ \gg_{\epsilon} r^{1/2-\epsilon}\ }   \tag{2}
$$
for every sufficiently large even length, where the length threshold can depend on $p,q,r$. More precisely take $0<\delta<1/2$, $U=r^{1/2-\delta}$. All the rows at primes
$$
         U/2\le u\le U,\qquad u\equiv-1\bmod120,\qquad
                                      u\equiv1\bmod7                 \tag{3}
$$
are independent. In particular for each such index there are individual actual paths whose contribution remains nonzero **after** summing every vector of that norm. The result applies also on passing to the corresponding path orbits with the marking factors included.

The proof has two parts. Keeping the first edge unchanged, the possible transports span a full space of functions on the remaining directions. We then bound the kernel of (1) on those functions by counting collisions of primitive vectors, without assuming any genericity of their line weights.

## 1. Transport with a fixed first edge and fixed length

Put
$$
    \mathcal V=
       \{H:X_r(M)\to (M/pM)^\vee\otimes k:\ \sum_S H(S)=0\}.
$$
Our initial $F$ belongs to $\mathcal V$ by the zero row sum of the logarithm transform in the $r$ variable. It is nonzero for **each** first edge $P$. Indeed the number of prime vectors at $M$ is $\gg p$ by [the prime count](../notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md). Only boundedly many can be perpendicular to $P$. Their normalized Gram determinants force them into a binary plane for large $q$, and the binary count in that proof applies. Choose a remaining prime vector $e$ and a test vector with $B(e,b)\ne0\bmod p$, possible since $e\bmod p$ is nonzero on the unimodular local lattice. The nonconstant second-circle assertion (6) in the first incoming trace applies with this actual $q$ weight. Separating that circle from the others proves that $F$ cannot vanish. This argument uses the single source $M$ before any change of receiving lattice.

Consider $\mathrm{Spin}(M_{\mathbf Q})$ with its action on the quadratic space. At $q,p,r$ the form is unimodular of nonsquare determinant. At $q$ the spin group is the restriction of scalars of $\mathrm{SL}_2$ from the unramified quadratic extension. Its building is the $(q^2+1)$-regular tree of actual $q$-neighbors. To recall the lattice description, identify the local form with a unit times the determinant on binary Hermitian matrices over the extension, using the unimodular classification. A matrix $g$ over the extension transports the Hermitian lattice by $X\mapsto g X g^*/q^{v_q(\det g)}$. Units in the norm multiplier do not change a lattice. Elementary divisors identify the lattice stabilizer with the stabilizer of a vertex of the projective tree, since a diagonal elementary-divisor difference $n$ scales the two diagonal coordinates by $q^n,q^{-n}$. A difference of one gives a neighbor of index $q$ on either side of the intersection, and all the neighbors occur by the transitive action on the residual rank-one lines. The spin action preserves the bipartition.

Use the rational spin elements integral on the lattice away from $q$ and acting trivially on the marking modulus $60$. Their two actions at $p,r$ cover independently the images of the two finite spin groups. Indeed the rational spin group is simply connected and almost simple over $\mathbf Q$ since the determinant square class is $21$. It is isotropic at $q$. Strong approximation away from $q$ therefore realizes any prescribed pair of congruence actions in the two integral spin groups while keeping the other integral and marking conditions. Reduction of the integral groups at $p,r$ is surjective, also immediate in the unramified Hermitian models.

For precision on length, pass to the normal congruence subgroup acting trivially also at $p,r$ and at one additional fixed odd prime of good reduction. Its image in the orthogonal group acts freely on the tree. Vertex stabilizers are finite by positivity at infinity and integrality at the finite places in a suitable lattice, and a principal congruence kernel at the added odd prime has no torsion. Its quotient graph is finite by cocompactness of the arithmetic lattice for the rationally anisotropic group, connected, bipartite and regular of degree $q^2+1$. The ineffective spin kernel is immaterial.

In any such finite graph the directed nonbacktracking edge graph is strongly connected with period two. At a vertex the transition graph between incoming and outgoing edges is a complete bipartite graph minus the matching of reverses, connected since the degree is at least three. The directed graph is therefore weakly connected and is regular in both directions, which implies strong connectivity. For the period, the cyclic classes of all incoming edges at one vertex agree since any two have a common continuation. All outgoing ones are in the next class. Applying this at both ends of an edge shows the period divides two, and bipartiteness gives equality. This proof permits parallel edges.

Consequently, from our prescribed first edge one can reach the image of $\gamma M$ for every permitted rational spin element $\gamma$ in every sufficiently large even length. Indeed all these endpoints have the same parity as $M$ and ordinary periodicity of the finite directed graph applies. Lifting back to the tree gives an endpoint differing from $\gamma M$ by the finer congruence subgroup, so its two transports are precisely those prescribed. The path corresponds to a path of rational lattices by keeping the other completions fixed. Identifying its endpoint with $M$ pulls the starting field to the receiving class by the chosen $p,r$ actions or their inverses. Equivalently one may apply the endpoint identification to the whole directed path, obtaining a summand of the incoming path convention with terminal lattice exactly $M$.

## 2. The transported span

The augmentation space on $X_r(M)=\mathbf P^1(\mathbf F_{r^2})$ is absolutely simple under the image $\mathrm{PSL}_2(\mathbf F_{r^2})$ of the finite spin group. Here $p\mid r+1$ but $p\nmid r^2+1$. First take the projective general linear group. Under affine translations the augmentation space contains every nontrivial additive character once and a single invariant line. The multiplicative group permutes the nontrivial characters transitively. A submodule with a nontrivial character thus contains their entire sum, whose translates span the augmentation space. Indeed an affine point difference belongs to this sum and all projective point differences are its translates. The translation-invariant line itself is not stable under the full group since the total number of points is a unit. This proves simplicity. A proper nonzero submodule upon restriction to the normal subgroup of index two would be carried to a direct complement by the other coset, as in the first incoming trace. This is impossible since the dimension $r^2$ is odd.

At $p$ the four-dimensional module on the other factor is absolutely simple. In the Hermitian model it is the tensor of the standard module of $\mathrm{SL}_2(\mathbf F_{p^2})$ with its $p$-power twist. On an upper unipotent with parameter $t$ the terms of degrees $1,p$ act by the elementary nilpotents in the two factors separately. These operations belong to the linear span of the unipotent actions by interpolation, since $p+1<p^2$. The same is true for the opposite unipotents, giving the full matrix algebra. This proves the assertion for the module and its dual.

The outer tensor product is therefore absolutely simple for the product group, for example by the matrix algebra criterion over $k$. Since $F\ne0$, the transports in Section 1 span $\mathcal V$ at every sufficiently large even length. Applying (1) to all these transports gives the entire image of $\Lambda_M$ on $\mathcal V$. If one works with paths modulo the receiving isometry group, change the marking normalization along with the isometry as in [the complete transfer](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md). The quantity (1) is unchanged. An orbit sum then multiplies it by an orbit size dividing $|\mathrm O(M)|$, a unit at all sufficiently large $p$.

## 3. A bound for embeddings of binary lattices

Use the integral inner product $\langle x,y\rangle=B(x,y)/2$ on $M$, and let $\Delta$ denote its determinant. Integrality holds by the old local form at two. If $T$ is a positive integral binary Gram matrix with coprime entries and determinant $d$, then the number of ordered pairs in $M$ with Gram matrix $T$ is
$$
                           O_{\epsilon,M}(d^{1/2+\epsilon}).        \tag{4}
$$
We give a proof to control the constants uniformly as $r$ varies.

The discriminant group of the binary lattice is cyclic by the coprimality. For an embedding into $M$, the saturation $K$ of this plane is an integral overlattice. For each index $h$ with $h^2\mid d$ there is at most one possible overlattice inside the given rational binary space, since an overlattice is determined by its subgroup of the cyclic discriminant group. Its discriminant group is again cyclic, being a subquotient. Write $d_1=d/h^2$ for its determinant, and $d_2$ for the determinant of the binary orthogonal complement $K'$ in $M$.

The lattice $M$ is obtained by gluing $K\perp K'$ along a subgroup of order $g$ in the product of their discriminant groups. This subgroup has injective projections to both factors by saturation. Hence $d_1d_2=\Delta g^2$ with $d_1/g=n_1,d_2/g=n_2$ positive integers of product $\Delta$. Thus $d_2\ll_M d_1$. The first projected subgroup of order $g$ is unique. There are boundedly many possibilities for the second, since it has bounded index $n_2$ in an abelian group of rank at most two and contains its multiples by $n_2$. The graph of the gluing must identify their bilinear discriminant forms up to sign. If one gluing exists, the other choices differ by automorphisms of the first subgroup preserving its pairing. A generator of the cyclic discriminant group of $K$ has self-pairing $c/d_1\bmod\mathbf Z$ for $c$ prime to $d_1$. On its subgroup this becomes $n_1c/g$. Thus the automorphism $v\bmod g$ must satisfy $g\mid n_1(v^2-1)$, giving $O_{\epsilon,M}(d^\epsilon)$ possibilities by the prime-power root bound. Every gluing determines an abstract lattice with its given ordered vectors, and there are at most $|\mathrm O(M)|$ ways to identify it with $M$.

The number of binary isometry classes of determinant $D$ is $O_\epsilon(D^{1/2+\epsilon})$. In a reduced Gram matrix with entries $A,B,C$ one has $|2B|\le A\le C$, $A\ll\sqrt D$, and $B^2\equiv-D\bmod A$. The number of roots is at most $O_\epsilon(A^\epsilon\sqrt{\gcd(A,D)})$ by prime powers. Sum using $\sqrt{\gcd(A,D)}\le\sum_{h\mid A,\ h\mid D}\sqrt h$ and the divisor bound. Applying this to $K'$ and absorbing the divisor factors with smaller exponents proves (4).

## 4. Isolated vectors after the full norm sum

For any $u$ in (3), the number of vectors in $M$ of norm $ru$ is bounded above and below by positive constant multiples of $ru$ for large $r$. Here is a local check. The genus mean is given by the Siegel representation formula, the real factor a positive constant times $ru$. At $2,3,5$ the number $ru$ is a square unit and the local model represents one since $-p$ is a square there. At seven it is again a square unit and the hyperbolic pair with coefficient $4N$ gives a unit representation. The local densities there are fixed positive numbers. At a good odd prime $t\nmid ru$ the density is $1+O(t^{-2})$ by the nonsingular four-variable finite count for a nonzero value and Hensel lifting. At $t=r,u$ only nonsingular residual solutions lift because the valuation is one, giving density $1+O(1/t)$. The product is bounded above and below as claimed. The difference between the individual and genus theta series is cuspidal by the identical local discriminant modules. Its coefficient at $ru$ is $O_M(\sqrt{ru})$ by [the weight-two bound](https://numdam.org/item/10.1007/BF02684373.pdf) at the product of two distinct good primes. This proves the count.

Suppose $b,b'$ have norms $ru,ru'$ with $u,u'$ from (3), and give the same line modulo $r$. Both are primitive, so any parallel pair consists of the two signs of the same vector. For a nonparallel pair take an integer $k$ modulo $r$ with $b'\equiv kb\bmod r$ and write
$$
            \langle b,b'\rangle=rt,\qquad |t|<\sqrt{uu'} .
$$
This is integral since $\langle b,b'\rangle\equiv kQ_M(b)=0\bmod r$. Put $y=(b'-kb)/r\in M$. Then
$$
      u k^2-2t k+u'\equiv0\bmod r,\qquad
      \operatorname{Gram}(b,y)=
       \begin{pmatrix}
              ru&t-ku\\
              t-ku&(u'-2kt+k^2u)/r
       \end{pmatrix}.                                               \tag{5}
$$
For fixed $u,u',t$ there are at most two choices of $k\bmod r$. The determinant of (5) is $uu'-t^2$, independent of $r$. Its entries are coprime unless $u=u'$ and $t=0$. Indeed a common prime divisor divides both norms $ru,ru'$, and cannot be $r$ because the positive determinant is smaller than $r$ for large $r$. A common divisor $u=u'$ would then divide $t$, forcing it to vanish.

For fixed $u$ there are $O(U^2)$ pairs $(u',t)$. By (4) their total nonexceptional contribution to the number of ordered collisions is $O_{\epsilon,M}(U^{3+\epsilon})$. In the exceptional case a nonprimitive matrix has all entries divisible by $u$, and after division by $u$ is unimodular positive binary, hence integrally equivalent to the identity by reduction. Its embeddings are bounded by the square of the number of vectors of norm $u$, which is $O_{\epsilon,M}(u^{2+\epsilon})$ by the same scalar count or the weight-two bound. The primitive case is already covered by (4).

Since $U=r^{1/2-\delta}$, choosing $\epsilon$ sufficiently small in these estimates gives $U^{3+\epsilon}=o(rU)$. Thus every shell has an isolated pair $\{\pm b\}$ on a direction shared by no other pair in any selected shell. The marking is a unit since $ru$ is a unit at $2,3,5$, and $b$ is nonzero modulo $p$ since $u,r\ne p$ for sufficiently large $r$. The two signs contribute $2\eta(\nu_M(b)) b$ to the vector coefficient at that direction, nonzero because $\eta$ is odd. On the other hand the whole union of the supports has size $O_M(rU^2)=o(r^2)$, so there is a common unused direction. For each $u$ test by a covector nonzero on its isolated vector, supported at that direction and with the opposite value at the unused one. This is in $\mathcal V$ and isolates the desired row of (1).

This proves independence for all of (3). The prime number theorem in its fixed progression gives $\gg U/\log U$ such primes. Taking $\delta<\epsilon$ proves (2).

The lower bound is on the matrix retaining the separate path contributions. In the original Hecke coefficient every path of one length enters with prescribed multiplicity. The argument does not exclude cancellation of that specific sum and therefore does not yet prove the infinite-prime assertion.