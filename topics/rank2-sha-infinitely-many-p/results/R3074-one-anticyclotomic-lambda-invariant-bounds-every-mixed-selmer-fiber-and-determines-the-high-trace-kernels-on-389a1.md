# R3074 — One anticyclotomic lambda invariant bounds every mixed Selmer fiber and determines the high trace kernels on 389a1

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-anticyclotomic-lambda-invariant-bounds-every-mixed-selmer-fiber-and-determines-the-high-trace-kernels-on-389a1.md)。以下保留全部证明正文。

# One anticyclotomic lambda invariant bounds every mixed Selmer fiber and determines the high trace kernels on 389a1

Let $A/\mathbf Q$ be the rank-two curve $389{\rm a}1$, of prime conductor $389$. There exist a fixed rank-zero twist $B=A^\delta$, a fixed imaginary quadratic field $F_1$, and arbitrarily many independent imaginary quadratic directions with the following properties. They use the multiquadratic construction of the [proper-subproduct theorem](../notes/2026-12-13-arbitrarily-many-independent-reflection-towers-for-the-same-two-curves-with-every-proper-product-selmer-zero.md) for this non-CM curve. The new bound comes from Pollack–Weston's algebraic $\mu=0$ for the true ordinary Selmer over the *single fixed* anticyclotomic axis $F_1$. It bounds entire fibers even when the other conductors exceed the first, and gives all elementary divisors at high relative conductor.

Fix any even number $k\ge2$ of directions as below. Let $p\ge5$ be a sufficiently large good ordinary prime with $a_p(A)\not\equiv\pm1\bmod p$. For every $k$ these conditions hold on a set of natural density one among all primes, up to a finite exclusion depending on $k$. Write $\lambda_{\rm PW}$ for the usual Selmer $\lambda$-invariant of $A$ over the anticyclotomic $\mathbf Z_p$-extension of $F_1$, in the translation coordinate $\gamma_1-1$. Put
$$
                     l=\lambda_{\rm PW}/2 .
$$
This is an integer depending on $A,F_1,p$, independent of all remaining directions and depths. In the notation $u_i=((\gamma_i-\gamma_i^{-1})/2)^2$, $R=\mathbf Z_p[[u_1,\ldots,u_k]]$, put $S=\mathbf Z_p[[u_2,\ldots,u_k]]$.

**Theorem.** The top cohomology $X$ of the full reflection-invariant complex for $A$ is finite free of rank $l$ over $S$. In some $S$-basis, $u_1$ acts by a single $l\times l$ matrix $U$ over $S$. For each tuple of passive finite characters, all active finite characters for which rational Selmer is nonzero have *total geometric multiplicity* at most $l$, counting an inverse pair of active characters once. In fact this bound includes all active depths at once. At a fixed active order $p^j$ the fraction of exceptional inverse pairs is at most
$$
                  \min\{1,\,2l/\varphi(p^j)\}.
 \tag{1}
$$

There is also a statement about actual elliptic curves and abelian varieties over number fields. In every coordinate let $I_i=[b_i+1,c_i]$ be a nonempty interval, let $a_i=c_i-b_i$, and put $d_i=(p^{c_i}-p^{b_i})/2$. The true integral simultaneous trace kernel $P$ is the abelian variety cut out in $\operatorname{Res}_{\prod_i J_{i,c_i}/\mathbf Q}B$ by traces to the fields with coordinate $i$ lowered to $b_i$. For
$$
             m=\max_{i\ge2} c_i,\qquad
             b_1\ge m+\lceil\log_p l\rceil
 \tag{2}
$$
the varieties $P$ and $P^\vee$ have Mordell–Weil rank zero and
$$
 \Sha(P/\mathbf Q)[p^\infty]\ \simeq\
 \Sha(P^\vee/\mathbf Q)[p^\infty]\ \simeq\
     (\mathbf Z/p^{a_1}\mathbf Z)^{\,l\prod_{i=2}^k d_i}.
 \tag{3}
$$
The other intervals may have arbitrary widths, overlaps and relative depths. The bound (2) has no additional dependence on the number of directions. The finite groups in (3) carry correspondence actions, and the common kernel of $u_1,\ldots,u_k$ on either is $\operatorname{Sel}_{p^{\min_i a_i}}(A/\mathbf Q)$.

Finally fix $n_2,\ldots,n_k\ge1$ and use the actual elliptic curve $B$ on $J_{n,n_2,\ldots,n_k}$. Write $m=\max_{i\ge2}n_i$, $n_*=m+\lceil\log_p l\rceil$ and $L=l\prod_{i\ge2}((p^{n_i}-1)/2)$. There are integers $s\le L$ and $e_1,\ldots,e_s\ge0$ such that for every $n\ge n_*$ the entire ordinary Selmer group has type
$$
 (\mathbf Q_p/\mathbf Z_p)^{L-s}\ \oplus\
     \bigoplus_{j=1}^s\mathbf Z/p^{\,e_j+n-n_*}\mathbf Z.
 \tag{4}
$$
A zero exponent denotes a trivial summand. The second summand is also the isomorphism type of the usual $\Sha[p^\infty]$ modulo its maximal divisible subgroup on that field. The rational point rank and the divisible Sha corank are constant throughout this range. This assertion includes the low active levels as part of the full ambient field.

## The fixed definite first axis

The root number of $A$ is $+1$. Choose successively negative odd fundamental discriminants $v_i$ prime to $389$ and to the old radicands, all with $(v_i/389)=-1$. The sign $w(A^b)=\operatorname{sgn}(b)(b/389)$ for the resulting squareclasses is $+1$ on their entire span. At each stage apply Smith's density theorem and the $2$-parity identity to every old twist while choosing $v_i$ in the prescribed residue classes. Outside finitely many sets of density zero their new $2^\infty$-Selmer coranks all vanish. Burungale–Tian, Theorem A in version 2 of their non-CM rank-zero $2$-converse, now gives genuinely nonzero central value on every nonempty finite product. Equivalently use their Corollary 1.1 and parity. This construction uses the general converse for $389{\rm a}1$, whose two-division representation need not be abelian. [Smith, Theorem 1.1 and (1.2)](https://arxiv.org/pdf/2503.17619), [Burungale–Tian, Theorem A, version 2](https://arxiv.org/pdf/2611.11566v2).

Put $\delta=v_1v_2$ modulo squares. For each even $k$ use the basis $v_1,v_3,\ldots,v_k,v_2v_3\cdots v_k$ of the first $k$ squareclasses; the imaginary fields they define are denoted $F_i$ in this order. Their product character is $\chi_\delta$, and $F_1=\mathbf Q(\sqrt{v_1})$ is the same throughout. For this finite basis exclude the finite ramification, class number, torsion and rank-zero-primary exceptions as in the proper-subproduct theorem. The residue degrees of the multiquadratic base over $p$ are at most two, and the displayed nonanomalous condition gives ordinary Kummer control in all $p$-extensions. The density claim for this non-CM curve follows from Serre's open image theorem. The primes of any one fixed Frobenius trace have density zero: reduce modulo an auxiliary large prime $q$ of full image and apply Chebotarev, since matrices of a specified trace have density $O(1/q)$ in $\mathrm{GL}_2(\mathbf F_q)$. Hasse's bound excludes all but traces $0,\pm1$ in the ordinary and nonanomalous exclusions at large $p$. In particular one may choose $k(p)\to\infty$ on a density-one set by increasing the finite cutoffs. [Serre, Propriétés galoisiennes des points d'ordre fini des courbes elliptiques](https://doi.org/10.1007/BF01405086).

All proper subproducts have zero usual Selmer for $B$; for $A$ the only nonacyclic character at the multiquadratic base is trivial. The equivariant calculation of the proper-subproduct theorem applies verbatim: the compact complex over the product is $\Lambda\otimes_R C$ with $\Lambda=\mathbf Z_p[[t_1,\ldots,t_k]]$, $t_i^2=u_i$, and $C$ a two-term complex of free $R$-modules of equal rank. Set $X=H^2(C)$ and let $G$ be the determinant of the differential. On setting $u_i=0$ for $i\ge2$ and extending $u_1=t_1^2$, the top cohomology is the compact dual of the usual Selmer of $A$ over $F_{1,\infty}$. More explicitly one first sets $t_i=0$ in the induced complex for $i\ge2$, retaining their quadratic bases, and then takes the trivial projector for their ground reflections to descend to $F_{1,\infty}$. Since all generating projectives have trivial residual sign, these projectors preserve the whole specialized model. This verifies that the same first axis is used for every $k$.

Here $N^-=389$, inert in $F_1$, $N^+=1$, and the discriminant of $F_1$ is prime to $389p$. The residual representation is surjective for all sufficiently large $p$ by Serre, and the remaining condition CR at $389\equiv\pm1\bmod p$ is vacuous for $p>390$. Pollack–Weston's Theorem 1.1 gives cotorsion and $\mu=0$ for the minimal Selmer group, their locally trivial condition away from $p$ being the usual elliptic one. At the fixed bad place either their comparison with the Greenberg group or the excluded residual torsion factors gives the same conclusion at these large primes. Thus $G(t_1^2,0,\ldots,0)$ is nonzero, has $\mu=0$, and has Weierstrass degree $\lambda_{\rm PW}$ in $t_1$. Indeed the square presentation of top cohomology has characteristic element precisely its determinant, since the nonzero determinant also makes the first differential injective. The change from $t_1$ to $\gamma_1-1$ is integral with unit tangent. Therefore $G(u_1,0,\ldots,0)$ has $\mu=0$ and Weierstrass degree $l$. [Pollack–Weston, Theorem 1.1, §§1 and 3](https://arxiv.org/pdf/math/0610694).

## Finiteness, freeness and the fiber bound

Apply Weierstrass preparation to $G$ in $S[[u_1]]$, with maximal ideal $\mathfrak m_S=(p,u_2,\ldots,u_k)$ in the coefficient ring. The resulting distinguished polynomial has degree $l$. It annihilates $X$ by the adjugate formula, so $X$ is finite over $S$. To check freeness, reduce the length-one free resolution over $R$ modulo $\mathfrak m_S$. It is still injective on the left, since its determinant over $\mathbf F_p[[u_1]]$ is a nonzero series of order $l$. The terms of the resolution are $S$-flat, so this is $\operatorname{Tor}_1^S(X,\mathbf F_p)=0$. A finite module over the local ring $S$ with this property is free, and its rank is $\dim_{\mathbf F_p}(X/\mathfrak m_S X)=l$, by the determinant-length formula over $\mathbf F_p[[u_1]]$. In particular $l\ge \dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)\ge2$, since specializing all $u_i$ to zero computes the ground group.

Multiplication by $u_1$ now gives the matrix $U$. Its reduction modulo $\mathfrak m_S$ is nilpotent, so its monic characteristic polynomial of degree $l$ reduces to $Z^l$. For any tuple of passive torsion evaluations the specialization remains an $l$-dimensional vector space over the fraction field of the specialized coefficient ring. Over an algebraic closure the sum of the dimensions of the eigenspaces of this matrix, for any family of distinct active values, is at most $l$. The fiber at active value $u$ is the cokernel of $U-u$ and has this eigenspace dimension. The active values from distinct inverse pairs of $p$-power characters are distinct, including between different orders. This proves the total multiplicity bound and (1). Via the full Selmer complex these are the usual rational Selmer fibers; no complex central nonvanishing converse in the full mixed field is required.

## Integral calculation of the norm operators

Write $w_b=(\gamma^{p^b}-\gamma^{-p^b})/2=t f_b(u)$ and $h_{[b+1,c]}(u)=w_c/w_b$. This even polynomial has degree $d=(p^c-p^b)/2$, unit leading coefficient, constant term $p^{c-b}$ and all roots reducing to zero. The true trace lattice $W_{[b+1,c]}$ is the kernel of projection of the permutation lattice of embeddings at level $c$ onto the one at $b$. Over $\mathbf Z_p$ its translation module is the group ring quotient by $h$, with the odd generator $w_b$ changing its reflection sign. The dual lattice is the quotient of the self-dual full permutation lattice by the image of transfer from level $b$. That image is the ideal generated by $\sum_{j=0}^{p^{c-b}-1}\gamma^{jp^b}$, a Laurent monomial unit times $h$ up to another unit coming from $1+\gamma^{p^b}$ and $1+\gamma^{p^c}$. Thus the dual translation module is again the quotient by $h$, with the usual inversion action on the representative $1$. These calculations apply coordinate by coordinate since all lattices are free over $\mathbf Z$.

Consequently the duals of the discrete ordinary Selmer groups of both $P$ and $P^\vee$ are isomorphic as $R$-modules to $X/(h_{I_1},\ldots,h_{I_k})X$. In the compact calculation for $P$, the $k$ signs of the $w_{b_i}$ cancel those of the fixed twist $B$. In the compact calculation for $P^\vee$ the all-odd component of $\Lambda/(h_{I_1},\ldots,h_{I_k})$ is freely generated over $R/(h_{I_1},\ldots,h_{I_k})$ by $\prod_i t_i$. Compact top cohomology computes the dual discrete Selmer for the dual variety. Both identifications thus hold without a prime-to-$p$ polarization assertion. The local Kummer comparison for these finite Artin lattices uses the filtration of their reductions over the multiquadratic base by trivial characters, exactly as in the [trace-kernel calculation](../notes/2026-12-13-rank-zero-mixed-trace-kernels-in-native-wild-layers-with-exact-full-primary-orders-and-all-rational-descent-depths.md). In particular the ordinary subspace with all weights $-1$ has $H^1_f=H^1$, the quotient lattice has torsion-free $H^1$ by absence of residual invariants, and the local Cartier dual has zero invariants. At fixed old places both full residual local cohomologies vanish after the finite exclusions. The quotient lattice defining each norm is free, so the iterated tensor kernel is the connected simultaneous trace kernel of abelian varieties.

Put $O=S/(h_{I_2},\ldots,h_{I_k})$. It is $\mathbf Z_p$-free of rank $\prod_{i\ge2}d_i$ and local. Its reduction is the ring
$$
              \mathbf F_p[u_2,\ldots,u_k]/(u_2^{d_2},\ldots,u_k^{d_k}).
$$
Every element of its maximal ideal has $p^m$-th power zero, since $d_i<p^m$ and Frobenius is additive in characteristic $p$. Write the characteristic equation of $U$ as $U^l=\sum_{j<l}a_j U^j$ with $a_j\in\mathfrak m_S$. In $\operatorname{End}(O^l/p)$ all summands commute, so taking $p^m$-th powers gives $U^{lp^m}=0$. In particular $U^{p^b}=0\bmod p$ whenever $b\ge m+\lceil\log_p l\rceil$. The identity $w_b^2=u f_b(u)^2\equiv u^{p^b}\bmod p$ follows by taking $p^b$-th powers in characteristic $p$. Hence $v=w_b^2(U)$ is divisible by $p$ as an integral matrix on $O^l$.

The one-step norm $w_{b+1}/w_b$ is an integral polynomial $Q(v)$ of degree $(p-1)/2$, of constant coefficient $p$ and unit leading coefficient, reducing to $v^{(p-1)/2}$ modulo $p$. For example, writing $z=\gamma^{p^b}$ gives $Q=((z^p-z^{-p})/(z-z^{-1}))$ with $v=((z-z^{-1})/2)^2$. Thus, for $p\ge5$ and $v\in p\operatorname{End}(O^l)$, $Q(v)/p$ is integral and congruent to the identity modulo $p$. Multiplying the successive commuting factors shows
$$
                h_{I_1}(U)=p^{a_1}V,\qquad V\in\mathrm{GL}_l(O)
 \tag{5}
$$
under (2). The quotient is $(O/p^{a_1})^l$, proving (3) and finiteness of both complete usual primary groups. It also proves rational rank zero. Further quotient by all $u_i$ gives the ground compact group modulo $(p^{a_1},\ldots,p^{a_k})$. This proves the common-kernel assertion with its full elementary divisors.

## The elliptic curve in the entire reflection field

For the passive ambient fields replace each $h_{I_i}$ by $f_{n_i}=h_{[1,n_i]}$, and denote their coefficient ring by $O_0$. Formula (5) of the proper-subproduct theorem gives the compact dual of the full $S(B/J_{n,n_2,\ldots,n_k})$ as the cokernel of $f_n(U)$ on $O_0^l$. For $n\ge n_*$,
$$
 f_n(U)=f_{n_*}(U)\,p^{n-n_*}V_n,\qquad V_n\in\mathrm{GL}_l(O_0).
$$
Apply Smith normal form over $\mathbf Z_p$ on the same underlying free lattice of rank $L$ to $f_{n_*}(U)$. If the nonzero diagonal entries have valuations $e_1,\ldots,e_s$, this proves (4). Restriction between finite field layers on rational Selmer is injective, as restriction followed by corestriction has nonzero scalar degree. The equal rational dimensions imply that restriction is an isomorphism from level $n_*$ at every later level. The finite layer on the Galois side is semisimple after inverting $p$, and its new primitive characters have zero rational Selmer by (5). Consequently they have zero Mordell–Weil rank, so the rational point ranks in the reflection fields agree. Equivalently the rational trace-kernel quotient between levels has rank zero by the same norm calculation with passive intervals beginning at one, while all proper passive faces have rank zero by construction. Finally the point Kummer subgroup is divisible. Quotienting by it preserves the reduced finite part and subtracts the now constant point rank from the divisible corank. This gives the remaining assertions for usual Sha.

The [one supersingular CM reflection calculation](../notes/2026-12-11-the-eventual-order-of-the-whole-usual-primary-group-of-the-primitive-trace-kernels-over-the-reflection-fields.md) gives an eventual order at a prescribed parity, while the [tame slope decomposition](../notes/2026-12-12-integral-slope-summands-for-the-true-rotation-on-full-tame-selmer-groups-and-finite-norm-kernel-groups.md) gives elementary divisors for specially chosen tame conductors. Here the bound and homocyclic formula hold in the native ordinary wild towers for arbitrary passive characters, with a single fixed-axis rank controlling any permitted number of fields. An upper bound on $l$ across the ordinary study primes, sharp enough to eliminate the excess rational Selmer corank, is still missing.
