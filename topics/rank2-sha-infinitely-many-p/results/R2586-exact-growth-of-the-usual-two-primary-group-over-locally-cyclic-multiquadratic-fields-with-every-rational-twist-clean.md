# R2586 — Exact growth of the usual two-primary group over locally cyclic multiquadratic fields with every rational twist clean

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-growth-of-the-usual-two-primary-group-over-locally-cyclic-multiquadratic-fields-with-every-rational-twist-clean.md)。以下保留全部证明正文。

# Exact growth of the usual two-primary group over locally cyclic multiquadratic fields with every rational twist clean

Let $E:y^2=x^3-34^2x$. There is a fixed totally real elementary abelian $2$-extension $H_\infty/\mathbf Q$ of countably infinite rank such that **every completion has degree at most two**, $E(H_\infty)=E(\mathbf Q)$, and every quadratic rational twist of $E$ through $H_\infty$, including the trivial twist, has zero entire $2$-primary Tate–Shafarevich group over $\mathbf Q$. Nevertheless the ordinary $\Sha(E/H_\infty)[2]$ contains an infinite-dimensional subspace which comes by restriction from the rational Weil–Châtelet group. The full finite-level primary orders can also be calculated.

More precisely there is a tower $H_t=\mathbf Q(\sqrt{D_1},\ldots,\sqrt{D_t})$ with this union, with $D_j$ each the product of exactly $k=6$ distinct odd primes, such that for every $t\ge1$, writing $N=2^t$,
$$
 v_2\#\Sha(E/H_t)[2^\infty]=(kt-3)N+4-2t,\qquad
 N\Sha(E/H_t)[2^\infty]=0.                                                  \tag{1}
$$
Restriction on the whole usual $\Sha$ is injective from every finite layer to every larger one. The same formula (1) holds with $k=4$ for the four-prime tower of [R2582](R2582-prescribing-all-quadratic-monsky-nullities-and-isolating-the-original-usual-group-over-growing-tame-fields.md), without requiring all its local extension degrees to be two.

For both constructions a specified subgroup of $\Sha(E/H_t)[2]$ has dimension $2((k-1)t-1)$, on which $\operatorname{Gal}(H_t/\mathbf Q)$ acts trivially. For $t=1$ it is the whole primary group:
$$
             \Sha(E/H_1)[2^\infty]\simeq(\mathbf Z/2)^{\,2k-4}.                 \tag{2}
$$
For general $t$, independently of this explicit subgroup, the elementary divisors in (1) give dimension at least $\lceil((kt-3)N+4-2t)/t\rceil$ for $\Sha(E/H_t)[2]$.

## Six primes per coordinate and mutual local squares

Use the convention from R2582 that the vertices $o=17$ and $z=2$ are terminals, all other vertices are distinct odd primes $1\bmod4$, and edges between odd primes denote mutual quadratic nonresidues. A vertex joined to $z$ is $5\bmod8$ and one not joined is $1\bmod8$. These choices are realized recursively by CRT and Dirichlet. The $j$-th coordinate has three pairs of primes $(a_{j,l},b_{j,l})$, $1\le l\le3$. Put an edge between the two entries of each pair. Use fixed column vectors
$$
 s=(1,0,0)^{\mathsf t},\qquad \alpha=(1,1,0)^{\mathsf t},\qquad
 \beta=(1,0,1)^{\mathsf t}
$$
over $\mathbf F_2$. Join $a_{j,l}$ to $o$ if $s_l=1$ and to $z$ otherwise. Join $b_{j,l}$ to $z$ exactly when $\beta_l=1$. Between two coordinates $i<j$ put all four edges from the two $b_{i,l}$ with $\beta_l=1$ to the two $a_{j,l'}$ with $\alpha_{l'}=1$. These are all the edges. Put $D_j=\prod_l a_{j,l}b_{j,l}$. The supports are disjoint, $D_j\equiv1\bmod8$, and $(D_j/17)=-1$. For $i\ne j$ one has
$$
       (D_j/\ell)=1 \qquad \text{for every }\ell\mid D_i.                     \tag{3}
$$
Indeed the number of edges incident to a given vertex across the two specified blocks is either zero or two.

For any subset $S$ of retained blocks the even Monsky matrix on the odd vertices is $\left(\begin{smallmatrix}D_2&B\\B&0\end{smallmatrix}\right)$, where $B$ is the full graph Laplacian with the row and column at $z$ deleted, and $D_2$ indicates the neighbors of $z$. This is Monsky's formula in the symmetric $1\bmod4$ case. Set the value at $z$ to zero and at $o$ to $u$. Regarding $a_j,b_j$ temporarily as the vectors of values of their three vertices, the even-degree $a$ rows imply
$$
       b_j=s u+\alpha\sum_{i<j,\ i\in S}\beta^{\mathsf t}b_i .
$$
Write this triangular system as $Ub=s_Su$ with identity diagonal blocks, where $s_S$ concatenates the source vectors. Since $\beta^{\mathsf t}s=\beta^{\mathsf t}\alpha=1$, for $u=1$ only the first retained block has $\beta^{\mathsf t}b_j=1$. Every $b$ row similarly gives
$$
       (U^{\mathsf t}a)_{j,l}=(1+\beta_l)b_{j,l},
$$
since the number of edges to every individual other block is even. These equations determine $a$ uniquely. The column sums of $U$ are all one, hence for $u=1$ the row at $o$ has value
$$
 \mathbf1^{\mathsf t}s_S+s_S^{\mathsf t}a
      =\mathbf1^{\mathsf t}b+
                 \sum_{j,l}(1+\beta_l)b_{j,l}
      =\sum_{j}\beta^{\mathsf t}b_j .
$$
It equals one whenever $S\ne\varnothing$. For $u=0$ the unique internal solution is zero. Thus $B$ and the Monsky matrix are invertible at every nonempty support. All these rational curves have rank zero and zero entire $\Sha[2^\infty]$. At empty support the root curve has rank two and its Monsky matrix is the zero size-$2$ matrix, giving pure $2$-Selmer dimension two and the same vanishing of $\Sha[2^\infty]$. Its rank-two certificate can equivalently be taken from the two independent points at the fixed curve in the topic. The rank-zero CM converse at two gives nonzero central values for all nontrivial twists. [Monsky's formula in Das–Saikia, equations (2.1)–(2.3)](https://www.jstage.jst.go.jp/article/kyushujm/78/1/78_119/_pdf/-char/en) and [Burungale–Tian, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01)

In the infinite compositum, over a prime in the support of block $i$, every other radical is locally a square by (3) and Hensel lifting. This leaves at most one ramified quadratic extension. At any odd unramified prime all the individual local unramified quadratic extensions agree when nontrivial. At $2$ everything splits, and all embeddings are real. This proves the bound of two on the local degrees.

For clarity, exact stability of points uses only the rank calculation and the disjoint ramification supports. Over a finite prefix $H$, all nontrivial rational character twists have rank zero and rational torsion $E[2]$. The odd-primary decomposition shows there is no odd torsion in $E(H)$, and the ranks over $H$ and $\mathbf Q$ agree. Every nontrivial quadratic subfield of $H$ ramifies on one of the new prime supports, whereas all $2$-power division fields of $E$ are unramified outside $2,17$. Therefore no new $2$-power torsion occurs. For $P\in E(H)$ the cocycle $\sigma\mapsto\sigma P-P$ takes values in fixed torsion and is a homomorphism from an exponent-two group, so $2P\in E(\mathbf Q)$. Its half-point field is again unramified outside $2,17$, by the finite étale multiplication-by-two map on the good abelian scheme at other primes. This puts $P$ in $E(\mathbf Q)$, as in R2582. In particular $E(H)=E(\mathbf Q)\simeq\mathbf Z^2\oplus(\mathbf Z/2)^2$.

## Direct computation by a rational isogeny

For a finite prefix put
$$
 A=\operatorname{Res}_{H/\mathbf Q}E,\qquad
 B_0=\prod_{\chi}E^\chi ,
$$
where the product is over all characters of $\Gamma=\operatorname{Gal}(H/\mathbf Q)$. Choose compatible square roots for the twists. The map $\phi:B_0\to A$ adds the twist identifications; under the natural principal polarizations its transpose $\widehat\phi$ is the signed trace on each character. After base change to $H$, the matrix is the order-$N$ character table of $\Gamma$ on the copies of $E$. Thus both composites are $[N]$. As $\Sha(B_0)[2^\infty]=0$, the whole primary $\Sha(A)[2^\infty]$ is $\Sha(A)[\widehat\phi]$ and is killed by $N$. The latter group is finite by descent for the isogeny, and Shapiro identifies it with the full primary group in (1).

The map $\phi(\mathbf Q)$ is surjective since the trivial factor maps by the identity onto $E(H)=E(\mathbf Q)$. Its kernel has order $4^{N-1}$; on each of the other factors just the four torsion points occur, and their sum can be offset uniquely on the first factor. The map $\widehat\phi(\mathbf Q)$ has the form $P\mapsto(NP,0,\ldots,0)$. Its kernel has order four and its cokernel order $4^NN^2$. The isogeny-Selmer sequences give
$$
 |\operatorname{Sel}_\phi(B_0)|=1,\qquad
 |\operatorname{Sel}_{\widehat\phi}(A)|
     =4^N N^2\,|\Sha(A)[2^\infty]|.
$$
Write $z_v=\#\operatorname{coker}\phi(\mathbf Q_v)/\#\ker\phi(\mathbf Q_v)$. The global duality formula for an isogeny identifies the ratio of the two Selmer orders with $(\#\ker\phi(\mathbf Q)/\#\ker\widehat\phi(\mathbf Q))\prod_v z_v$. Consequently
$$
 |\Sha(A)[2^\infty]|=4^{\,2-2N}N^{-2}\prod_v z_v^{-1}.                       \tag{4}
$$
Only finite isogeny Selmer groups enter. No conclusion about the odd-primary $\Sha(E/\mathbf Q)$ and no rank-two BSD leading-term formula is assumed. [Global isogeny-Selmer ratio in Bhargava–Klagsbrun–Lemke Oliver–Shnidman, §2](https://lemkeoliver.github.io/papers/22-ShaElements.pdf) and [Dokchitser–Dokchitser, §4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)

Over both $\mathbf Q_2$ and $\mathbf R$, $H$ is totally split, all twists are isomorphic to $E$, and the map is the character table on $E(\mathbf Q_v)^N$. Its determinant has absolute real value $N^{N/2}$. Over $\mathbf Q_2$ the quotient-to-kernel ratio is the inverse $2$-adic absolute value of the determinant on the rank-$N$ formal lattice, since a finite quotient of the local compact points has ratio one. Over $\mathbf R$ the corresponding inverse real determinant comes from the connected real torus, again with ratio one on the component group. Thus $z_2 z_\infty=1$.

At every odd $\ell$ the isogeny has degree a power of $2$ and $z_\ell=c_\ell(A)/c_\ell(B_0)$ by the local isogeny ratio; the formal derivative is a unit since the dual composites are prime to $\ell$. For Weil restriction the component order entering this formula is the product of the local Tamagawa numbers over the places of $H$. This follows also by Weil restriction of the Néron model: the connected special fiber of the local restriction maps onto the restriction for the residue extension with connected smooth kernel. [Local ratio for abelian varieties, Shnidman, §3](https://math.huji.ac.il/~shnidman/RMSelmerv8.pdf)

At $\ell=17$ all $N$ rational twists and the original curve over every unramified completion have split component group of order four. Indeed at an odd prime dividing the squarefree congruent-number parameter the curve is a ramified quadratic twist of a good curve, of additive potentially good reduction of type $I_0^*$. The four rational $2$-torsion points inject into the component group since the connected special fiber is additive and the residue characteristic is odd. The same holds over an unramified extension. The Frobenius of $17$ is nontrivial in the elementary abelian group because $(D_j/17)=-1$. Hence there are $N/2$ primes above $17$, and its ratio $c_{17}(B_0)/c_{17}(A)$ is $4^{N/2}$.

At each new odd support prime, exactly $N/2$ rational character twists have this additive reduction, and the other twists have good reduction. The original $E/H$ has good reduction at every prime over that support. The ratio is again $4^{N/2}$, at each of the $kt$ different primes. All remaining odd-prime factors are one. Substitution in (4) gives
$$
 4^{\,2-2N}N^{-2}\,(4^{N/2})^{kt+1}
       =2^{(kt-3)N+4-2t},
$$
as asserted. The argument for the four-prime graph is identical: it uses the disjoint supports, their total number, the local signs at $2$ and $17$, and the fixed integral points.

## Restriction and explicit rational Weil–Châtelet classes

For $s>t$ the global restriction kernel on Weil–Châtelet groups is $H^1(\operatorname{Gal}(H_s/H_t),E(H_s))$. Since all points are fixed this equals $\operatorname{Hom}(\operatorname{Gal}(H_s/H_t),E[2])$. At an odd prime in the support of a newly added block the inertia subgroup contains its individual coordinate involution: the other blocks are unramified there and the new quadratic radical ramifies. If this cocycle is locally a coboundary, its value $T$ on that inertia element is $\sigma P-P$ for a local point over $H_s$. The good reduction of $E$ makes its reduction zero; reduction is injective on $E[2]$ at these odd primes. Hence $T=0$. The inertia elements for the new blocks generate the relative group. This proves injectivity on all of the usual $\Sha$ and into the infinite layer as well: global triviality of a finite-layer class at the algebraic union would already occur at a finite layer.

For an explicit source, use all $kt$ support primes as rational squareclasses and retain products $a$ congruent to $1\bmod8$. This cuts dimension by one since there are $5\bmod8$ primes. After restriction to $H_t^\times/H_t^{\times2}$ the only relations are the $t$ block products $D_j$, since the quadratic subfields are exactly the specified ones. The resulting space $U_t$ has dimension $(k-1)t-1$. Use the two coordinates of the rational $E[2]$ and the identification $H^1(H_t,\mathbf Z/2)=H_t^\times/H_t^{\times2}$. Every class in $U_t^2$ satisfies the ordinary local $2$-Selmer conditions. At $2$ and the real places it is trivial. At $17$ the completion is unramified quadratic and every rational $17$-adic unit becomes a square there. At every other odd prime, support primes included, its valuation is even because their ramification index over $\mathbf Q$ is two. Away from the support the valuation is zero. The corresponding quadratic character is unramified, which is the good-reduction local Kummer condition at these odd primes.

The image of $E(H_t)/2E(H_t)$ is the image of the rational point group. The rational finite Kummer conditions away from $2,17$ force the coordinates of each of these point classes to be supported at $-1,2,17$ modulo rational squares. After restriction, an equality with a pair from $U_t^2$ would require the ratio of squareclasses in each coordinate to be a product of full blocks. Disjointness of the prime supports forces the equality to be zero in both spaces. Thus $U_t^2$ injects into $\Sha(E/H_t)[2]$. Its classes come from the elliptic images of the original rational cohomology classes in $H^1(\mathbf Q,E[2])$, and are fixed by $\Gamma$. This proves the explicit dimension and, by (1), the exact structure in (2). Taking the union gives the stated infinite-dimensional subgroup at the single field $H_\infty$.

This growth occurs at the prime dividing the extension degrees. For odd study primes the same rational-character decomposition as in R2582 applies to the full usual groups, and their infinite-field divisible subgroups agree with those of the original curve. Formula (1) gives no upper bound for that original divisible summand.
