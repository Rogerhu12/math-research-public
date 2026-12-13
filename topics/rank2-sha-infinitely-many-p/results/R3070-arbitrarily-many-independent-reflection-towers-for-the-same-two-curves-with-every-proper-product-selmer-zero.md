# R3070 — Arbitrarily many independent reflection towers for the same two curves with every proper product Selmer-zero

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-arbitrarily-many-independent-reflection-towers-for-the-same-two-curves-with-every-proper-product-selmer-zero.md)。以下保留全部证明正文。

# Arbitrarily many independent reflection towers for the same two curves with every proper product Selmer-zero

Fix the curves $A:y^2=x^3+225$ and $B=A^\delta$ of the [four-class construction](../notes/2026-12-13-four-frobenius-classes-for-the-same-clean-twists-with-either-one-or-two-local-angular-directions.md). Here $\delta>0$ and $D<0$ are fixed, and $A^D,A^{D\delta},A^\delta$ have nonzero central $L$-values. The quadratic fields in this note are fixed before the study prime varies. We give a second pair beginning with the rank-two congruent-number curve $E_{41}$. It works at every sufficiently large ordinary prime for each prescribed dimension.

**Theorem.** There exists one infinite elementary multiquadratic extension $\mathcal F/\mathbf Q$ such that every nontrivial quadratic character $\varepsilon$ of its Galois group satisfies
$$
 L(A^\varepsilon,1)\ne0.
 \tag{1}
$$
It contains $\mathbf Q(\sqrt D,\sqrt\delta)$. For every positive even $k$ there are $k$ independent imaginary quadratic fields $F_1,\ldots,F_k$ in $\mathcal F$ with quadratic characters $\varepsilon_i$, such that
$$
 F_1=\mathbf Q(\sqrt D),\qquad \prod_{i=1}^k\varepsilon_i=\chi_\delta.
 \tag{2}
$$
Let $\mathcal P_A$ be the ordinary primes $p$ of good reduction with $a_p(A)\not\equiv\pm1\bmod p$. It has relative natural density one among the ordinary primes. For every fixed $k$, the assertions below hold at all sufficiently large $p\in\mathcal P_A$.

Let $H_{i,n}/F_i$ be the degree-$p^n$ layer of the anticyclotomic $\mathbf Z_p$-extension, with generator $\gamma_i$ and a reflection $c_i$, and let $J_{i,n}=H_{i,n}^{\langle c_i\rangle}$. All these dihedral towers are jointly linearly disjoint over $\mathbf Q$. For $\mathbf n=(n_1,\ldots,n_k)$, write $J_{\mathbf n}$ for the compositum of the reflection fields and put $S(C/T)=\operatorname{Sel}_{p^\infty}(C/T)$ for the usual Selmer group. Then:

1. For every proper subset $I\subsetneq\{1,\ldots,k\}$, $S(B/\prod_{i\in I}H_{i,n_i})=0$ at all depths. The same holds over the subcompositum of the $J_{i,n_i}$, and over the union of the corresponding finite layers. Here products of fields denote composita.
2. For all $n_i\ge1$ and $u_i=((\gamma_i-\gamma_i^{-1})/2)^2$, the full simultaneous kernel is
$$
 S(B/J_{\mathbf n})[u_1,\ldots,u_k]
       \ \simeq\ \operatorname{Sel}_{p^{\min_i n_i}}(A/\mathbf Q).
 \tag{3}
$$
The $u_i$ are the even dihedral correspondences on the reflection fields. In particular $4u_i$ is integral. The isomorphism gives all elementary divisors, at every depth.
3. Along $p\in\mathcal P_A$ one may take an even $k=k(p)\to\infty$, with both assertions holding at the same $p$ and all depths. The two curves and the infinite multiquadratic extension are the same throughout. The finite quadratic base depends only on $k$.
4. The same assertions hold for $A=E_{41}:y^2=x^3-41^2x$ with its own fixed $\delta$ and $\mathcal F$. In this case $\mathcal P_A$ contains every sufficiently large $p\equiv1\bmod4$.

For both pairs the integral group $A(\mathcal F)$ is finitely generated of rank two and equals its value in one finite subextension of $\mathcal F$. The analytic and integral conclusions in this statement concern actual number fields and elliptic curves.

## One infinite multiquadratic extension

The root number of a quadratic twist by an odd fundamental discriminant $b$ prime to $N_A$ is $w(A)\chi_b(-N_A)$. For $y^2=x^3+225$ the sign is positive and $N_A=2^2 3^5 5^2$. Thus on these discriminants the sign is $\operatorname{sgn}(b)(b/3)$. The two initial imaginary squareclasses $v_1=D$ and $v_2=D\delta$ are independent and their three nonempty products, as squareclasses, are the three fixed rank-zero twists just specified. The residual marking in that construction gives $(D/3)=-1$ and $(\delta/3)=1$. All initial squareclasses have odd fundamental representatives prime to $30$.

Given a finite list $v_1,\ldots,v_j$ choose a new negative odd fundamental discriminant $x$ prime to $30$ and to every previous radicand, with $(x/3)=-1$. One can use a single fixed odd residue class with $x\equiv1\bmod4$ and these conditions, and take squarefree $x$ with $|x|>1$. These candidates have positive natural density. For every old product $v$ the new squareclass $vx$ still has sign $+1$ for the twist of $A$, by multiplicativity of the displayed character on squareclasses prime to $30$. Apply Smith's Theorem 1.1 and its parity identity (1.2) to the fixed curve $A^v$ as $x$ varies. The total number of parameters $|x|\le X$ with $2^\infty$-Selmer corank at least two is $o_v(X)$. On the chosen set the corank is even, so this removes all parameters of positive corank. The CM rank-zero converse of Burungale–Tian gives $L(A^{vx},1)\ne0$ for the remaining parameters. There are finitely many $v$ at this step, hence plenty of $x$ surviving all these conditions. It is independent of every old squareclass because it is nontrivial and has entirely new prime support. This constructs the infinite sequence and proves (1). No assertion of density within the primes is used. [Smith, Theorem 1.1 and (1.2)](https://arxiv.org/pdf/2503.17619), [Burungale–Tian, rank-zero converse](https://annals.math.princeton.edu/2026/203-1/p01).

For the congruent-number variant choose successive pairwise coprime positive squarefree $t_j>1$ prime to $82$, each congruent to $3\bmod8$. Use the negative fundamental squareclasses $v_j=-t_j$. For every old subproduct the new twist of $E_{41}$ is $E_m$ with $m=41t_j\prod_{i\in I}t_i$, positive squarefree and congruent to $1$ or $3\bmod8$. The proportion of positive squarefree $m\equiv1,2,3\bmod8$ with $L(E_m,1)\ne0$ is one. For each fixed $a=41\prod_{i\in I}t_i$, the number of exceptions at $m=at_j$ with $t_j\le X$ is $o(aX)=o_a(X)$. The same finite intersection proves (1). Here $E_{41}$ has rank two and conductor $2^5 41^2$, and $\delta$ is the fixed positive squareclass $v_1v_2$. [Burungale–Tian, Corollary 5.10](https://www.sciencedirect.com/science/article/abs/pii/S0022314X21001773), [rank-two curve $E_{41}$](https://manvirjaswal.github.io/papers/congruent-rank-two/).

In either construction take, for every even $k$, the following basis of the first $k$ squareclasses:
$$
       v_1,\ v_3,\ldots,v_k,\quad v_2v_3\cdots v_k .
 \tag{4}
$$
For $k=2$ this means $v_1,v_2$. All entries have negative sign, and their product is $v_1v_2=\delta$ modulo squares. The last vector is the only one having nonzero second coordinate in the old basis. This proves independence and (2), preserving the first imaginary field.

For any finite subextension $M/\mathbf Q$ of $\mathcal F$, rational character decomposition and (1) give $A(M)\otimes\mathbf Q=A(\mathbf Q)\otimes\mathbf Q$. Torsion is uniformly bounded: choose two fixed distinct primes of good reduction $\ell_1,\ell_2$. At such a prime the residue degree of any finite elementary multiquadratic extension is at most two. Prime-to-$\ell_i$ torsion therefore injects on reduction into $A(\mathbf F_{\ell_i^2})$. The two reductions bound all torsion orders, independently of $M$, so $T=A(\mathcal F)_{\rm tors}$ is finite. For $P\in A(\mathcal F)$ and each $\sigma\in\operatorname{Gal}(\mathcal F/\mathbf Q)$, $\sigma P-P\in T$. Thus $(\exp T)P$ lies in $A(\mathbf Q)$. Multiplication by $\exp T$ has finite kernel, and its image on $A(\mathcal F)$ is a subgroup of the finitely generated $A(\mathbf Q)$. This proves finite generation; finitely many generators are defined over one finite subextension.

## The prime and all proper subproducts

Fix $k$, put $L=\prod_{i=1}^kF_i$ and $V=\operatorname{Gal}(L/\mathbf Q)$. All nontrivial twists in (1) for characters of this finite $V$ have rank zero and finite entire Sha by the rank-zero theorem. After excluding finitely many $p$, all these twists have zero usual $p^\infty$-Selmer. We exclude also the primes dividing the discriminants and class numbers of the finitely many $F_i$, the bad primes, and the finitely many residual torsion exceptions at the places of $L$ above the old bad and ramified rational primes. This last finiteness follows from the finiteness of the prime-to-residue-characteristic torsion in a fixed local elliptic curve. At other good primes away from $p$ use the usual unramified condition. The anticyclotomic $\mathbf Z_p$-extension of each imaginary quadratic $F_i$ exists by ring class theory: the anticyclotomic local principal-unit quotient has rank one, whether $p$ is split or inert there. Complex conjugation inverts it. These assertions allow unramified places of the dihedral tower over $\mathbf Q$ to have nontrivial decomposition groups.

The Frobenius unit root $\alpha_p$ of $A$ has residual value $a_p\bmod p$. At every $p$-place of $L$ the extension is unramified of degree one or two. The ordinary unramified quotient and the Cartier dual of the formal line have no residual invariants because $\alpha_p^2\not\equiv1\bmod p$. The formal line has nontrivial tame cyclotomic inertia. These vanishings persist upon any $p$-extension, by the elementary fixed-vector property of finite $p$-groups. The resulting ordinary Selmer complex realizes the ordinary Kummer local conditions and their duals; it has derived control even when decomposition has small rank. Local complexes are induced from the actual decomposition subgroups and specialize to a sum over the places at finite level. This is the local calculation of the [two-axis theorem](../notes/2026-12-13-two-separately-selmer-zero-towers-for-one-fixed-curve-and-the-full-rational-descent-in-their-mixed-kernel.md), with unramified $p$-adic base fields of degree at most two. [Nekovář, Selmer complexes, Chapters 8–9](https://www.numdam.org/item/AST_2006__310__R1_0/).

For $E_{41}$, full rational two-torsion gives $\#E_{41}(\mathbf F_p)\equiv0\bmod4$, hence $a_p\equiv2\bmod4$ at ordinary $p\equiv1\bmod4$. Hasse's bound excludes $a_p\equiv\pm1\bmod p$ for all sufficiently large such $p$. For $A:y^2=x^3+225$, ordinary $p$ split in $\mathbf Q(\sqrt{-3})$. The rational three-torsion point excludes $a_p=1$ at these primes. CM gives $4p=1+3b^2$ if $a_p=-1$, yielding $O(\sqrt X)$ such $p\le X$. These are the only possible exceptions at sufficiently large $p$, again by Hasse. Hence the claimed sets of study primes.

We verify joint disjointness. A nontrivial quotient of any finite dihedral group of order $2p^n$ has a quadratic quotient, with the same unique quadratic subfield as that dihedral field. In a product of the preceding dihedral groups every quadratic character is a product of the preceding reflection signs. Induction now excludes a common subfield between the next Galois tower and the preceding compositum by the independence (4). This proves the direct product assertion in all finite layers and hence in the limit. We may choose independent coordinate reflections even though complex conjugation on the whole product inverts all coordinates together. In particular $J_{\mathbf n}$ is the fixed field of the full subgroup generated by the coordinate reflections.

For a proper subset $I$ the quadratic base of the product is $L_I=\prod_{i\in I}F_i$. The residual ordinary complex for $B/L_I$ splits into the residual complexes of the twists $A^{\chi_\delta\varepsilon}$ for $\varepsilon\in\langle\varepsilon_i:i\in I\rangle$. All of these characters are nontrivial by (2) and independence, and their full ordinary groups vanish. Absence of residual torsion, exactness of the Kummer control and self-duality give acyclicity of each residual complex, including in degrees zero and three. Derived Nakayama, or successive extensions along the augmentation filtration of each finite $p$-group ring, gives acyclicity over the entire finite product above $L_I$. The restriction map from the product of the reflection fields to the Galois compositum is injective on $p$-primary Selmer, since the extension degree is $2^{|I|}$. This gives the claimed vanishing below. Usual discrete Selmer commutes with the indicated direct limit. This proves assertion 1.

## The integral kernel in the full product

Write $\Lambda=\mathbf Z_p[[t_1,\ldots,t_k]]$, with $t_i=(\gamma_i-\gamma_i^{-1})/2$. Each reflection negates just its own $t_i$. The invariants of all reflections are $R=\mathbf Z_p[[u_1,\ldots,u_k]]$, $u_i=t_i^2$. The equivariant compact ordinary complex for $A/L$ in the full product is perfect over $\Lambda\rtimes V$. This follows from the same induced cochain construction and perfect local conditions as in the two-axis case, using $|V|\in\mathbf Z_p^\times$. Its reduction modulo $(p,t_1,\ldots,t_k)$ is acyclic in all characters except the trivial one by (1); the remaining cohomology occurs in degrees one and two. In a minimal equivariant projective representative the two terms are thus sums of the trivial-residue projective $\Lambda$, with $V$ acting by the coordinate sign changes. To see this directly, the semisimple residue algebra is $\mathbf F_p[V]$, its primitive idempotents lift integrally by averaging, and an invertible residual differential entry permits the equivariant removal of a contractible summand. Endomorphisms of the trivial-residue projective are $R$. Therefore the complex has the form $\Lambda\otimes_R C$, where $C$ is a two-term free $R$-complex with trivial reflection action.

Define $f_n$ by $(\gamma^{p^n}-\gamma^{-p^n})/2=t f_n(t^2)$; then $f_n(0)=p^n$. In the finite group ring the part odd in $t_i$ identifies, by multiplication by $t_i$, with the quotient by $f_{n_i}(u_i)$ in that coordinate. Since $\chi_\delta=\prod_i\varepsilon_i$ is the product of all signs, simultaneous specialization gives
$$
 S(B/J_{\mathbf n})^\vee=
 H^2\!\left(C\otimes_R R/(f_{n_1}(u_1),\ldots,f_{n_k}(u_k))\right).
 \tag{5}
$$
To check the sign, each factor $t_i$ negates under precisely $c_i$, while $B$ trivializes over $L$ with the opposite action of that same $c_i$. All signs disappear on the tensor product. The full ground specialization $u_i=0$ of $C$ gives $S(A/\mathbf Q)^\vee$ in degree two. Top cohomology of a two-term complex is a cokernel and commutes with every quotient. Applying the quotient by all $u_i$ to (5) therefore gives $S(A/\mathbf Q)^\vee/p^{\min_i n_i}$. Pontryagin duality proves (3), since $A(\mathbf Q)[p]=0$ at the retained primes. Given any fixed finite number of dimensions, their excluded sets are finite. Taking increasing cutoffs for successive $k$ gives the stated $k(p)\to\infty$ on the same prime set.

There is also an integral comparison with the actual simultaneous trace kernel at these unshifted levels. Put $U_i=\mathbf Z[\operatorname{Hom}(J_{i,n_i},\overline{\mathbf Q})]$, $W_i=\ker(U_i\xrightarrow{\rm aug}\mathbf Z)$, $P=(\bigotimes_i W_i)\otimes_{\mathbf Z}B$, and $Y=\operatorname{Res}_{J_{\mathbf n}/\mathbf Q}B$. The lattice realization identifies $P\hookrightarrow Y$ with the connected intersection of the trace kernels to all coordinate facets. The dual map $Y=Y^\vee\to P^\vee$ induces isomorphisms
$
 S(B/J_{\mathbf n})\simeq S(P^\vee/\mathbf Q),\qquad
 \Sha(B/J_{\mathbf n})[p^\infty]\simeq\Sha(P^\vee/\mathbf Q)[p^\infty].
 \tag{6}
$
For the first assertion the proof on compact lattices is explicit. Multiplication by $t_i$ identifies $W_i\otimes\mathbf Z_p$ as a translation module with the one-coordinate ring quotient by $f_{n_i}$, changing the reflection sign; inclusion in $U_i$ is multiplication by $t_i$ in those coordinates. Thus on the all-negative component of the ambient complex the tensor of the inclusions is the identity of the two copies of the right side of (5), after removing $\prod_i t_i$. The local comparison for the finite lattice twist follows as in the [integral trace-kernel calculation](../notes/2026-12-13-rank-zero-mixed-trace-kernels-in-native-wild-layers-with-exact-full-primary-orders-and-all-rational-descent-depths.md): over $L$ its mod-$p$ representation has a filtration by trivial characters, the ordinary quotient and its dual obstruction have no residual invariants, and the saturated ordinary line gives the Kummer condition. At the finitely many old places both local cohomologies vanish residually by the exclusions above and local duality. At other good places the twist is unramified. Dualizing proves the first isomorphism. For the second, the surjection $Y\to P^\vee$ splits up to isogeny, so its rational points map onto $P^\vee(\mathbf Q)$ up to finite index. Tensoring with $\mathbf Q_p/\mathbf Z_p$ gives surjectivity on point images, while the first isomorphism gives injectivity on these images by the Kummer maps. The quotient by points proves (6) for usual Sha in its entirety, including its divisible subgroup. This transfer uses the intervals starting at level one in every coordinate.

While all proper products have zero Selmer, the simultaneous kernel in the full product includes the reductions of both rational points of $A$. Its possible additional divisible contribution from the original $\Sha(A/\mathbf Q)[p^\infty]$ is still present in (3). The growing number of independent angular towers alone provides no upper bound on that contribution.
