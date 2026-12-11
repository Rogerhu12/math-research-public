# R2172 — The separate rank cost of every elementary divisor of a Tate–Shafarevich capitulation kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-separate-rank-cost-of-every-elementary-divisor-of-a-tate-shafarevich-capitulation-kernel.md)。以下保留全部证明正文。

# The separate rank cost of every elementary divisor of a Tate–Shafarevich capitulation kernel

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and take a sufficiently large good split prime $p$. Let $U/K$ be an elementary abelian $p$-extension of any rank $r$, Galois over $\mathbf Q$. Fix a complex conjugation $c$, put $B=U^{\langle c\rangle}$, and let $C$ be a subgroup of the original usual Tate–Shafarevich group which becomes trivial over $B$. If its nontrivial elementary divisors are $p^{m_1},\ldots,p^{m_s}$, then
$$
 \operatorname{rank} E(B)-2\ \ge\ \sum_{i=1}^s(p^{m_i}-1). \tag{1}
$$
The bound applies to any subgroup of the full Weil–Châtelet restriction kernel having at most $p$ generators. For original Tate–Shafarevich classes that condition is automatic by [R2143](../notes/2026-12-11-a-primitive-relative-class-number-bound-for-the-entire-original-primary-corank.md), since $\dim\Sha(E/\mathbf Q)[p]<p$. Every $m_i\le r$ by transfer. The Galois action of the reflection on the elementary group is arbitrary.

There are also local constraints on the rational point representation. View its nontrivial rational $p$-adic character orbits in one split CM slot as points of the dual projective space of $G=\operatorname{Gal}(U/K)$. Give an orbit the weight of its actual multiplicity. For any subgroup $J\subseteq G$ of dimension $j$, the sum of the weights of the orbits trivial on $J$ is at least
$$
                  \sum_i(m_i-j)_+ . \tag{2}
$$
If $r=2$ and the kernel contains $(\mathbf Z/p^2)^d$, every one of the $p+1$ cyclic directions has actual multiplicity at least $d$. If the full subgroup type is $(\mathbf Z/p^2)^d\oplus(\mathbf Z/p)^b$, its rank cost is at least $d(p^2-1)+b(p-1)$, without any restriction on $d+b$ in this plane case. Thus a single rank-stable direction in a plane excludes every original class of order $p^2$ from the full kernel. [R2170](../notes/2026-12-11-the-whole-original-residual-tate-shafarevich-group-in-one-degree-square-reflection-field-with-the-smallest-possible-rank-gain.md) attains (1) for prescribed even-dimensional exponent-$p$ subgroups using a single plane.

The argument gives integral information at the largest possible order for any finite $p$-group. For $G'$ of order $P$, every copy of $\mathbf Z/P$ in an independent full-order packet of $H^1(G',M)$ forces an actual direct summand isomorphic to the augmentation ideal of $\mathbf Z_p[G']$ in $M/M^{G'}$. This holds for nonabelian groups too. In (1), each exponent can be treated at full order after restriction to a suitable subgroup, without losing any of the classes. The proof follows.

## Removing a class of maximal possible order

Write $R=\mathbf Z_p[G']$, $I=\ker(R\xrightarrow{\mathrm{aug}}\mathbf Z_p)$, and $P=|G'|>1$. Let $M$ be a finite-rank torsion-free $\mathbf Z_p$-lattice with $G'$-action. Pass to $\bar M=M/M^{G'}$. Its rational invariants vanish by semisimplicity, and it is torsion free since $M^{G'}$ is saturated. The cohomology map $H^1(G',M)\to H^1(G',\bar M)$ is injective since $H^1(G',M^{G'})=0$.

Let $x_1,\ldots,x_d\in H^1(G',\bar M)$ generate $(\mathbf Z/P)^d$. Realize these classes by an extension of $G'$-lattices
$$
 0\longrightarrow\bar M\longrightarrow L\xrightarrow{\pi}\mathbf Z_p^d
                  \longrightarrow0
$$
whose connecting homomorphism takes the standard basis to $x_i$. This can be done by choosing representative cocycles and giving $\bar M\oplus\mathbf Z_p^d$ the corresponding upper triangular action. Exactness and independence imply $\pi(L^{G'})=P\mathbf Z_p^d$. Choose lifts $v_i$ of the basis and form the $R$-map $f:R^d\to L$ taking its $i$th standard generator to $v_i$.

The reduction of $f$ modulo $p$ is injective. Otherwise its nonzero kernel would have a nonzero $G'$-invariant vector, since a finite $p$-group acting on a nonzero vector space in characteristic $p$ has nonzero invariants. The invariant vectors of the left regular module $\mathbf F_p[G']$ are exactly the multiples of $N=\sum_{g\in G'}g$. Thus $\sum_i c_i Nv_i$ would be divisible by $p$ in $L$, with integers $c_i$ not all divisible by $p$. Its quotient by $p$ would be invariant because $L$ is torsion free, and its image under $\pi$ would be $(P/p)(c_i)_i$, contrary to the description of $\pi(L^{G'})$.

It follows that $f$ is an embedding with torsion-free cokernel. This embedding of $R^d$ has a $G'$-equivariant retraction. Indeed $R^d$ is also the coinduced module from the trivial subgroup on $\mathbf Z_p^d$. Under the right adjunction, a $G'$-map into it is specified by a $\mathbf Z_p$-map to $\mathbf Z_p^d$. The map corresponding to the identity on the embedded $R^d$ extends across $L$ since the embedding is saturated. Write $L=f(R^d)\oplus Q$. The rank of $L^{G'}$ is $d$, already supplied by the first summand, so $Q$ has no rational invariants. Consequently its equivariant image in the trivial module $\mathbf Z_p^d$ is zero, and
$$
        \bar M=f(I^d)\oplus Q. \tag{3}
$$
Under this decomposition the classes $x_i$ are precisely the standard boundaries from the $d$ group-ring augmentation sequences. Since $H^1(G',R)=0$ by Shapiro, $H^1(G',I)=\mathbf Z_p/P$. The $x_i$ form the whole cohomology of the first summand. If $C$ contains these as maximal direct factors, its quotient by them identifies with a subgroup of $H^1(G',Q)$. This follows by subtracting the first coordinates in the direct sum on cohomology. Formula (3) uses the quotient of the original lattice by its fixed lattice. It does not require an integral splitting of those original fixed points.

## Norms, projective subspaces and detection by restriction

Now take $G=(\mathbf Z/p)^r$. The nontrivial rational irreducible representations over $\mathbf Q_p$ are indexed by lines in $G^*=\operatorname{Hom}(G,\mathbf F_p)$. Each has dimension $p-1$. Write $w_L$ for the corresponding multiplicity in the rational nonfixed part of $M$. If $J\le G$ has rank $j$, the norm $N_J$ has image in $M^J$ and is $G$-equivariant. The induced endomorphism on $H^1(G,M)$ is multiplication by $p^j$. Indeed the coefficient operation of each $h\in J$ acts trivially on cohomology: on cocycles $x$ one has $(h-1)x(g)=(g-1)x(h)$ because $G$ is abelian. Therefore $p^j C$ lies in the image of $H^1(G,M^J)$; the latter is inflated from $G/J$ since $\operatorname{Hom}(J,M^J)=0$.

The elementary group bound of R2170 applied to that smaller lattice gives
$$
 \log_p|p^j C|\le \log_p|H^1(G/J,M^J)|
  \le\frac{\operatorname{rank}M^J-\operatorname{rank}M^G}{p-1}
  =\sum_{L\subseteq J^\perp}w_L .
$$
This proves (2) and the individual slope bounds in a plane. For $d$ independent classes of order $p^m$, the weights meet every projective codimension-$(m-1)$ subspace with total weight at least $d$. Blázsik, Héger and Szőnyi, Proposition 2.3, show directly that for $d\le p$ this forces total weight at least $d(1+p+\cdots+p^{m-1})$. The mixed-exponent argument below requires only the unweighted one-fold version. [On the upper chromatic number and multiple blocking sets of $\mathrm{PG}(n,q)$](https://doi.org/10.1002/jcd.21686).

Here is the precise one-fold consequence. If fewer than $\theta_m=1+p+\cdots+p^m$ distinct character lines occur, and $m\le r$, there exists an $m$-dimensional subgroup $J\le G$ on which every occurring character is nontrivial. For $m=r$ take $J=G$. Otherwise absence of such $J$ would mean that the supporting points in $\mathbf P(G^*)$ meet every projective subspace of codimension $m$. For completeness, in $\mathbf P^N(\mathbf F_p)$ a point set meeting every $k$-dimensional projective subspace has at least $\theta_{N-k}$ points. For $k=0$ this counts the whole space. If it meets every $(k-1)$-subspace use induction, obtaining the larger bound $\theta_{N-k+1}$. Otherwise fix a disjoint $(k-1)$-subspace. The $\theta_{N-k}$ different $k$-subspaces containing it are disjoint outside it and each contributes a point. This proves the assertion.

For an invariant-free lattice, such a detecting subgroup has $M^J=0$. Consequently $H^1(G,M)\to H^1(J,M)$ is injective by inflation–restriction. The existence criterion uses the number of supported orbits, which is bounded above by the total weight.

## Adding the costs of unequal depths

We prove the following statement by induction on the largest elementary-divisor exponent $m$. For any elementary $G$ and subgroup $C=\bigoplus_{i=1}^s\mathbf Z/p^{m_i}$ of $H^1(G,M)$ with $s\le p$,
$$
       \operatorname{rank}M-\operatorname{rank}M^G
                       \ \ge\ \sum_i(p^{m_i}-1).
$$
The case of the trivial subgroup is immediate. Replace $M$ by its invariant-free quotient, retaining the subgroup in cohomology. If the rank is already greater than the right side, the inequality holds. Otherwise the total orbit weight $D$ satisfies
$$
      D\le\sum_i\theta_{m_i-1}\le p\theta_{m-1}=\theta_m-1.
$$
Since $m\le r$ by transfer, the preceding detection lemma gives a subgroup $J$ of order $p^m$ to which $C$ injects and for which $M^J=0$. Let $d$ count the elementary divisors of order exactly $p^m$. Applying (3) to $J$ splits $d$ copies of $I_J$ from $M$ as a $J$-lattice. Their combined rank is $d(p^m-1)$. The quotient of $C$ by these $d$ factors embeds in the cohomology of the residual $J$-lattice $Q$, which still has zero rational invariants. Its elementary divisors are exactly the remaining, lower-order factors. Applying induction to $(J,Q)$ gives their additional rank costs and proves the desired sum. When $m=1$ there is no residual subgroup and the same argument applies.

If equality holds, the argument also gives a sequence of detecting subgroups, one for each remaining largest exponent. At each step the regular augmentation ideals split integrally upon restriction to the subgroup then selected, and the remaining lower-order classes survive in the complement. Equality at the bottom leaves no residual positive rank. The inequality is sharp for abstract lattices for every list $m_i\le r$: take the direct sum of the inflations of $I_{G/H_i}$ for subgroups $H_i$ of index $p^{m_i}$. Each such module has $H^1=\mathbf Z/p^{m_i}$ since inflation is an isomorphism on $H^1$ from the quotient (the kernel group acts trivially on a torsion-free lattice). For $r=2$, even with more than $p$ generators, split off all order-$p^2$ terms directly using (3) over $G$. The residual order-$p$ terms cost $p-1$ each by the general cohomology bound in R2170. This proves the unrestricted plane assertion.

## Application to the fixed curve

There is no $p$-torsion over $U$, since a nonzero torsion module over the $p$-extension of $K$ would have nonzero $G$-invariants and $E(K)[p]=0$. Take the marked CM summand $M=e(E(U)\otimes\mathbf Z_p)$ for either of the primes above $p$. Restriction sends the rational kernel to the cohomology of $G$ with coefficients in the point group by inflation–restriction. Completion gives its $p$-part, since flat tensor product commutes with the cohomology of the finite-group cochains and the prime-to-$p$ torsion disappears. Quadratic transfer and the interchange of $e$ and its conjugate make the map from the rational kernel into $H^1(G,M)$ injective. The ranks of $M$ and $M^G$ are respectively $\operatorname{rank}E(B)$ and $\operatorname{rank}E(\mathbf Q)$, since reflection exchanges the two split slots. This proves (1).

In particular, if $d$ independent directions of an original divisible subgroup can be split through precision $p^m$ by a finite elementary extension of this type, the true point rank over its reflection field must rise by at least $d(p^m-1)$. The estimate holds for each separate precision and does not require nested splitting fields. It imposes a stronger arithmetic requirement than the bound $(p-1)dm$ obtained from the group order alone. Neither estimate gives an upper bound on the ranks of all such splitting fields as their conductors and degrees vary.