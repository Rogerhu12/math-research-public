# R2898 — Exact Mordell–Weil and usual Selmer stability over all allowed pro-p layers of the common quadratic companion

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-mordell-weil-and-usual-selmer-stability-over-all-allowed-pro-p-layers-of-the-common-quadratic-companion.md)。以下保留全部证明正文。

# Exact Mordell–Weil and usual Selmer stability over all allowed pro-p layers of the common quadratic companion

Let $E:y^2=x^3+5x^2-12x$ and use the unbounded prime-discriminant sequence $H=\mathbf Q(\sqrt D)$, $D=-d$, and the coefficient-prime intervals $\mathcal P_Y$ of R2894. Discard $O_E(Y/(\log Y\log_3Y))$ primes of each interval. The remaining $p$ have all the properties below. The same $H$ works for all of them.

Write $A=E^D$. Permit ramification at every finite $q\ne p$ for which $A(\mathbf Q_q)[p]=0$. Also permit ramification at $p$ if $p$ is ordinary. Let $K$ be any finite subfield of the maximal Galois pro-$p$ extension of $\mathbf Q$ with this ramification prescription. Then
$$
 A(K)= A(\mathbf Q)\simeq\mathbf Z/2,\qquad E(KH)=E(K)               \tag{1}
$$
as actual groups of points, and restriction is an isomorphism
$$
 \mathrm{Sel}_{p^a}(E/K)\simeq\mathrm{Sel}_{p^a}(E/KH)
 \quad(a\ge1),\qquad
 \Sha(E/K)[p^\infty]\simeq\Sha(E/KH)[p^\infty].                     \tag{2}
$$
In particular even an index-two change of the Mordell–Weil lattice is excluded. The same equalities of points hold over the infinite union. For any $p$-primary genus-one torsor $C/K$ under $E$, one has $C(KH)=C(K)$ as sets: a $KH$-point implies a $K$-point by restriction-corestriction, after which (1) applies.

The permitted places can include arbitrarily many primes completely split on the **original** $E[p^a]$. They can simultaneously realize prescribed Frobenius elements of original usual Kummer fields compatible with that linear splitting. Below we construct explicit nonabelian Galois layers with group of order $p^{b(u+\binom u2)}$ for arbitrary $b,u$, tamely ramified only at such primes. The same tame prime list can be used for the whole coefficient interval. At every product of these conductors the companion's Mazur–Tate element is a unit of the entire abelian $p$-group ring, so its normalized central values are units at *every* character of that ring.

## Local descent for a zero usual group

By R2894, after discarding the primes dividing $h(H)$ or its nonzero integral modular-symbol sum $A_d$ (and the fixed exceptional set), $\Sha(A/\mathbf Q)[p^\infty]=0$ and $A(\mathbf Q)$ has rank zero and no $p$-torsion. Hence $\mathrm{Sel}_p(A/\mathbf Q)=0$. Good reduction and the rational point of order two imply $p\nmid\#A(\mathbf F_p)$ for large $p$: that group has even order less than $2p$ by Hasse. At the fixed bad primes the twist has fixed local type (the quadratic character is unramified and inert), so $A(\mathbf Q_v)[p]=0$ for large $p$. At its one new bad prime $d$, inertia acts by a nontrivial quadratic scalar on $A[p]$, also excluding invariants. The global residual representation is surjective uniformly as in R2894.

First take a finite Galois $p$-extension $K/\mathbf Q$ with the stated conditions and let $G$ be its group. Over a Galois $p$-extension, nonzero new invariants in an $\mathbf F_p$-module would have a nonzero invariant under the finite $p$-group. Thus $A(K)[p]=0$ globally and the same holds above every finite place at which the original local invariants vanish. Inflation-restriction gives
$$
 H^1(\mathbf Q,A[p])\simeq H^1(K,A[p])^G.
$$
We verify that a class whose restriction is a usual Selmer class is already usual downstairs. At a permitted $q\ne p$, both local Kummer groups vanish, since multiplication by $p$ is invertible on the compact pro-$q$ part and there is no rational $p$-torsion. The local cohomological restriction is injective by inflation-restriction. At a good $q\ne p$ unramified in $K$ the local usual group is unramified and the inertia group is unchanged. The fixed and new bad places were covered above.

At an ordinary $p$ write $0\to V^+\to A[p]\to V^-\to0$ with $V^-$ the unramified ordinary quotient and $V^+=\mu_p\otimes(V^-)^*$. The Frobenius eigenvalue of $V^-$ is different from $1$ mod $p$. After passage to a $p$-extension of local fields its residue degree is a power of $p$, so the unramified character remains nontrivial. The tame cyclotomic inertia of order $p-1$ is retained. Thus $H^0(V^+)=H^0(V^-)=0$ over each such local field $F$, and $H^2(V^+)=0$ by duality. The local finite subspace of $H^1(F,A[p])$ equals the kernel of projection to $H^1(F,V^-)$. Indeed the Kummer subspace lands in that kernel: reduction has order prime to $p$, so representatives may be chosen in the formal group, with division in the connected formal group. Both spaces have dimension $[F:\mathbf Q_p]$, by the formal group rank and the local Euler characteristic for $V^+$. Restriction on $H^1(V^-)$ is injective, giving the desired descent.

At a supersingular $p$ only unramified extensions were allowed. For a finite unramified extension $F'/F$ at a place of good reduction one has $H^1(\operatorname{Gal}(F'/F),A(F'))=0$. On the special fiber this is Lang's theorem; on the successive formal-group quotients it follows from the normal basis theorem over the residue fields. The formal filtration is complete, so successive solutions lift to the formal group (equivalently take inverse limits of the finite groups). Local Weil–Châtelet restriction is therefore injective at this place. This completes the verification at all places.

Consequently $\mathrm{Sel}_p(A/K)^G=0$, which forces $\mathrm{Sel}_p(A/K)=0$ for a finite $p$-group acting on a finite $\mathbf F_p$-space. At a nongalois subfield use its finite Galois $p$-closure and injectivity of restriction on $H^1(A[p])$. We conclude that $A(K)$ has rank zero and $\Sha(A/K)[p^\infty]=0$, whence all the usual finite-depth $p$-Selmer groups of $A/K$ vanish as well.

## Torsion and exact descent of the lattice

For all sufficiently large primes $\ell$ the image of $E[\ell]$ contains $\mathrm{SL}_2(\mathbf F_\ell)$, uniformly after quadratic twisting. Indeed the restriction to the quadratic kernel still contains the perfect special linear group and twisting is trivial there. Every nonzero point of order $\ell$ consequently has degree $\ell^2-1$, an even number. It cannot belong to an odd-degree $p$-extension. For each of the finitely many other $\ell$, the prime divisors of $|\mathrm{GL}_2(\mathbf Z/\ell^j)|$ divide $\ell(\ell^2-1)$ for all $j$. Excluding that fixed finite set of coefficient primes prevents the acquisition of any new $\ell$-power torsion over $K$, even in a nongalois subfield, by coprimality of degrees. These arguments give $A(K)_{\rm tors}=A(\mathbf Q)_{\rm tors}$.

The fixed $E$ has only finitely many torsion points of degree at most two, by Northcott and bounded naive height of torsion on a fixed curve. Since the prime discriminants tend to infinity, $E(H)_{\rm tors}=E(\mathbf Q)_{\rm tors}$ eventually. The anti-invariants in this group are exactly $E(\mathbf Q)[2]=\{0,T\}$ with $T=(0,0)$. This proves the first assertion of (1).

Let $c$ generate $\operatorname{Gal}(KH/K)$. If $P\in E(KH)$ then $P-cP$ is an anti-invariant, hence belongs to $\{0,T\}$. Suppose it is $T$, and let $\phi:E\to E'$ have kernel $\{0,T\}$. Then $\phi(P)\in E'(K)$. The curve
$$
 E': y^2=x(x^2-10x+73)
$$
has connected real locus. The real isogeny maps $E(\mathbf R)^0$ onto it, since its image is an open compact subgroup. Both geometric preimages of each real point are consequently real (they differ by $T$). But $K$ is totally real, as complex conjugation has trivial image in its Galois $p$-closure. Under any real embedding of $K$, the two points $P,cP$ must coincide. This contradiction gives (1). At odd $p$ the two quadratic idempotents on usual Selmer groups identify the plus and minus summands over $KH$ with the usual Selmer groups of $E$ and $A$ over $K$, respectively. This follows by restriction and corestriction globally and in the local Kummer sequences, including at split places with the two local factors exchanged. It applies likewise to $\Sha[p^\infty]$. The vanishing already proved gives (2).

## Arbitrarily many chosen ramified places and nonabelian layers

Here are details for the assertion about the tame fields. Take any finite set of the retained coefficient primes, write $M=\prod p^{b_p}$ with arbitrary $b_p\ge1$, and fix $u\ge1$. For each $p$ include in $U_p$ the field of $E[p^{b_p}]$ and, optionally, divisions to that depth of finitely many rational points, or fields of finitely many original **usual** $p^{b_p}$-Selmer cocycles. These fields are unramified away from $p$ and the fixed bad primes, in particular at $d$, by good unramified local conditions. The affine Galois group of $U_p$ extends $\mathrm{GL}_2(\mathbf Z/p^{b_p})$ by a translation submodule $B$ of several copies of $E[p^{b_p}]$. We take $p$ outside the fixed large-image exceptions, so that the displayed full linear image holds at every depth.

The maximal solvable quotient of this affine group $\Gamma$ is the determinant. Indeed $\Gamma'$ surjects on the perfect group $\mathrm{SL}_2(\mathbf Z/p^{b_p})$ and hence contains a lift of $-I$. Commuting a lift of $-I$ with $B$ gives all of $B$, since $2$ is a unit. This first gives $B\subset\Gamma'$, then $B\subset\Gamma''$. The projection of $\Gamma''$ still contains the entire special linear group, proving $\Gamma'=\Gamma''$. For different large primes, the unique types of nonabelian simple composition factors $\mathrm{PSL}_2(\mathbf F_p)$ differ. Thus the intersection of one $U_p$ with the compositum of the others is solvable (every composition factor of that compositum occurs in their product, by the successive normal-kernel filtration for a subdirect product). By the just-proved assertion the intersection is in the determinant field on each side. Induction and coprimality of the cyclotomic conductors give linear disjointness. In particular the maximal solvable quotient of $U=\prod U_p$ gives $\mathbf Q(\mu_M)$.

Choose $q_j$ in order. Require $q_j$ to be inert in $H$, to split completely in $\mathbf Q(\mu_M)$, and to realize in each $U_p$ any prescribed conjugacy class above the identity linear matrix. Also require complete splitting in the preceding degree-$M$ cyclic ray fields of conductors $q_i$, and in $\mathbf Q(\mu_M,q_i^{1/M})$ for $i<j$. The preceding solvable fields together with $U$ are unramified at $d$, whereas $H$ is ramified there. Their solvable intersection with $U$ is cyclotomic. The prescriptions therefore agree on intersections and Chebotarev gives infinitely many choices at every step. In particular the cyclic conductor-$q_i$ characters $\eta_i$ of order $p^{b_p}$ are independent and $\eta_i(\mathrm{Fr}_{q_j})=0$ for all $i\ne j$. For $i<j$ the two required directions follow from the splitting in the old ray field and the $M$th-power residuacity of $q_i$ at $q_j$, respectively. At every $q_j$ the original Frobenius on $E[p^{b_p}]$ is $I$ and the companion Frobenius is $-I$. Thus all these potentially fully active places for $E$ are allowed for the companion.

For each fixed $p$, put $R=\mathbf Z/p^{b_p}$ with trivial action. For $S=\{p,\infty,q_1,\ldots,q_u\}$, every cup product $\eta_i\cup\eta_j$ for $i<j$ vanishes in $H^2(G_{\mathbf Q,S},R)$. Its localizations vanish at the marked primes by mutual splitting and everywhere else by unramifiedness. Poitou–Tate makes the kernel of this localization dual to the everywhere locally trivial group in $H^1(G_{\mathbf Q,S},\mu_{p^{b_p}})$, which is zero by Kummer theory over $\mathbf Q$: all valuations are divisible by $p^{b_p}$, and the possible remaining sign is a power. Solve these simultaneous central embedding problems by choosing one cochain for each pair. The resulting homomorphism to the group with coordinates $x_i,z_{ij}\in R$ and product
$$
 (x,z)(x',z')=(x+x',\,z+z'+(x_ix'_j)_{i<j})
$$
has first coordinates $\eta_i$. At $p$ one can take the unramified local lift of the unramified projection (choose a Frobenius lift). The difference from the chosen global lift is a homomorphism to the central coordinates. Its restrictions to inertia are restrictions of global $p$-power cyclotomic characters, by local class field theory on $\mathbf Z_p^\times$; subtract them independently to make the lift unramified at $p$. Surjectivity on first coordinates follows by independent inertia. Commutators of lifts of their standard basis elements give every standard central basis element, proving full surjectivity. This gives the claimed group of order $p^{b_p(u+\binom u2)}$, tamely ramified only at the $q_i$. Stability applies to every intermediate field of each of these $p$-extensions.

## Entire tame group-ring units for the companion

Let $L$ be any squarefree product of the $q_i$ just constructed. For an abelian $p$-group quotient $G$ of $(\mathbf Z/L)^\times$ use the fixed odd modular symbols $[r]_E^-$ of R2894, multiplied by a fixed common denominator. Form the integral group-ring element
$$
 \Theta_L=\sum_{a\in(\mathbf Z/dL)^\times}\chi_D(a)
                   [a/(dL)]_E^-\,[a]_G .
$$
At $L=1$ this equals the nonzero integer $A_d$ in that normalization. Its augmentation at $L$ is
$$
 \operatorname{aug}(\Theta_L)=A_d
        \prod_{q\mid L}\bigl(a_q(E)-\chi_D(q)-\chi_D(q)^{-1}\bigr).
$$
Indeed apply the weight-two Hecke relation at $q$ to each old fraction $r$ in the weighted sum: the term $[qr]$ gives one character factor upon permuting the old residues, and the unique imprimitive branch among the $[(r+j)/q]$ gives the inverse character factor when omitted. Reduction of every $a_q(E)$ is $2$ mod $p$, and $\chi_D(q)=-1$. Hence each factor is $4$ mod $p$, a unit. Since the group algebra of a finite abelian $p$-group over $\mathbf Z_p$ is local with residue map augmentation mod $p$, $\Theta_L$ is a unit. In particular every character specialization is a unit in its ring of integers. At the actual primitive conductor this is the usual Gauss-sum and period normalization of the twisted central value, by the modular-symbol formula (the full character is odd because its $p$-power part is even). The integral statement also applies to imprimitive specializations with the indicated smoothing factors. No bound for the original rank-two curve's primary group follows from the companion's unit alone.

The modular-symbol normalization and the sublinear exceptional-prime count are in R2894, *Prime-discriminant auxiliary fields with no new rank and sublinear total usual primary growth*. The Galois arguments above use only the fixed curve's open image, the usual local Kummer conditions, local and global duality, and Chebotarev. All pro-$p$ layers and group-ring units in this note are assertions at the designated coefficient prime $p$.
