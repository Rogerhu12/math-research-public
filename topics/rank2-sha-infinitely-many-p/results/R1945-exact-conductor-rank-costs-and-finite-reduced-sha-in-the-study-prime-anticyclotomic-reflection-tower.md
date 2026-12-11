# R1945 — Exact conductor costs and finite reduced Tate–Shafarevich groups in the study-prime anticyclotomic reflection tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-exact-conductor-rank-costs-and-finite-reduced-sha-in-the-study-prime-anticyclotomic-reflection-tower.md)。以下保留全部证明正文。

# Exact conductor costs and finite reduced Tate–Shafarevich groups in the study-prime anticyclotomic reflection tower

Let $E:y^2=x^3+225$, with CM field $K=\mathbf Q(\sqrt{-3})$. Fix one of [the two imaginary quadratic fields](../notes/2026-12-11-two-imaginary-quadratic-rank-zero-columns-and-genuine-one-place-reflection-rays-for-the-entire-horizontal-modulus.md) $F=F_i$ and the rank-zero curve $E'=E\otimes\chi_F$. The fixed field $F$ is unramified at the old primes $2,3,5,11$, distinct from $K$, and has discriminant prime to the conductor of $E$. Write $\Sha_p(D/H)=\Sha(D/H)[p^\infty]$ and
$$
       \mathcal R_p(D/H)=
       \Sha_p(D/H)/\Sha_p(D/H)_{\rm div}.
$$
This last group is finite for each number field $H$ by cofiniteness of the usual $p$-primary Selmer group. No assumption of finiteness of the entire group $\Sha_p(D/H)$ is needed.

There are two conclusions. First, in the marked tame dihedral fields from [the finite dual lift](../notes/2026-12-11-the-unique-finite-dual-ray-lift-and-the-two-study-prime-points-of-every-original-secondary-reading.md), the Mordell–Weil contribution to a reading of any depth costs at most the sum of the multiplicities of the higher primitive cyclotomic representations, with no extra depth factor. Second, along the single anticyclotomic $\mathbf Z_p$-extension of this fixed $F$, ramified only above the study prime, the contribution of the entire sufficiently deep Mordell–Weil and divisible Selmer representations can be removed. Indeed, let $p$ be any eligible ordinary split prime of $K$ outside fixed old and rank-zero exceptions and put
$$
                   s=\operatorname{corank}_{\mathbf Z_p}\Sha_p(E/\mathbf Q).
$$
Write $L_n/F$ for the anticyclotomic degree-$p^n$ field and $M_n=L_n^{\langle c\rangle}$ for the reflection field of degree $p^n$ over $\mathbf Q$, using the same reflection throughout. There is an integer $j=j(p,F)$ independent of $n$ such that for every $n>j$ the finite group $\mathcal R_p(E'/M_n)[p^n]$ has a subquotient isomorphic to the **full usual group** $p^j\operatorname{Sel}_{p^n}(E/\mathbf Q)$. In particular it contains a subgroup isomorphic to
$$
                         (\mathbf Z/p^{\,n-j})^{2+s} .                    \tag{1}
$$
Over the direct system of reflection fields there is also an actual divisible subgroup $(\mathbf Q_p/\mathbf Z_p)^{2+s}$ in the direct limit of the finite reduced groups. The constants can depend on the study prime. The conclusion does not require $s>0$.

## The integral conductor estimate

This part applies first to $L=L_a$ from a marked tame reflection prime $q$, with cyclic rotation subgroup of order $p^a$ over $F$, generator $\sigma$, and reflection subfield $M$. Write $Y$ for a group of original strict $p^a$-Selmer rows trivial at $q$. There is a linear map $y\mapsto W_M(y)\in\operatorname{Sel}_{p^a}(E'/M)$ as in the finite dual lift. Under the twist identification over $L$,
$$
           (\sigma-1)\operatorname{res}_L W_M(y)=\pm\operatorname{res}_L y.
                                                                            \tag{2}
$$
Restriction of rational classes with coefficients $E[p^a]$ to $L$ is injective. Over $KF$ the residual CM image has prime-to-$p$ order and contains a scalar whose difference from one is a unit. Restricting further through the $p$-extension $KL/KF$ preserves this residual image. This proves $E[p](L)=0$ and gives the claimed injection by inflation–restriction. The same argument applies in the study-prime tower below.

Set $A=E(L)\otimes\mathbf Z_p$, $T=\sigma-1$, $h=\sigma^{p^j}$ for $0\le j<a$, and $B=\ker(N_{\langle h\rangle}:A\to A)$. This is a saturated lattice. Its rational rotation constituents are the cyclotomic fields $\mathbf Q_p(\zeta_{p^k})$ with multiplicities $\rho_k$ for $j<k\le a$. In particular $T$ is injective on $B$ and
$$
             \operatorname{length}_{\mathbf Z_p}(B/TB)
                      =\sum_{j<k\le a}\rho_k.                             \tag{3}
$$
This follows from the determinant, since $\Phi_{p^k}(1)=p$ for each $k$. The lattice need not split into a direct sum of its rational conductor components. The product $\prod_{k=j+1}^a\Phi_{p^k}(\sigma)$ annihilates $B$. Evaluating at $1$ modulo $T$ shows that $B/TB$ is killed by $p^{a-j}$.

Apply $(h-1)\operatorname{res}_L$ to the actual image of $W_M$. Its range is $\pm\operatorname{res}_L(p^jY)$ by (2). On those rows represented by a Mordell–Weil point $R$, viewed under twist as a $c$-anti-invariant element of $A$, the output is the Kummer class of $X=(h-1)R\in B$. It satisfies $TX\in p^aB$, by (2) and saturation, and $cX=h^{-1}X\equiv X\bmod p^aB$. The last congruence uses $(\sigma-1)X=0\bmod p^aB$. The map
$$
   \ker(T:B/p^aB\to B/p^aB)\longrightarrow B/TB,\qquad
             X\bmod p^aB\longmapsto TX/p^a\bmod TB
$$
is an isomorphism by the snake lemma and the exponent bound following (3). It reverses the $c$ sign, since $cT=-\sigma^{-1}Tc$. Therefore the Mordell–Weil part maps into the minus component of $B/TB$. Dividing the source by its intersection with the Kummer subgroup gives
$$
 \log_p\#\Sha(E'/M)[p^a]\ \ge\
    \operatorname{length}(p^jY)-\operatorname{length}(B/TB)^-
 \ \ge\ \operatorname{length}(p^jY)-\sum_{k=j+1}^a\rho_k .              \tag{4}
$$
Here $\operatorname{length}(B/TB)^-$ means the length of the minus eigenspace. If all the indicated higher multiplicities vanish, $p^jY$ itself is a quotient of a subgroup of this usual Tate–Shafarevich group. A single full-order row then costs at least $p^{a-j}$ in the exponent. At $j=a-1$ the correction in (4) uses precisely the primitive conductor-$p^a$ component. The same calculation applies to any towers with (2); the use of the marked tame hypotheses in this paragraph was to supply the actual classes and their injective restriction.

## The original classes along one study-prime tower

Take the unique anticyclotomic $\mathbf Z_p$-extension $L_\infty/F$. It is the torsion-free quotient of the inverse limit of the ring class groups of $p$-power conductor. The local quotient of units by rational units has $\mathbf Z_p$-rank one; the class group and the local and global torsion factors are finite. Complex conjugation acts by inversion. This gives a genuine continuous additive cocycle $\eta:G_{\mathbf Q}\to\mathbf Z_p(\chi_F)$: in the dihedral quotient choose a fixed affine origin, send $\sigma^u c^v$ to $u$ for $u\in\mathbf Z_p$, and normalize a rotation generator. Put $\eta_n=\eta\bmod p^n$. The field on which this additive cocycle is zero is the stabilizer field $M_n$ in the finite affine action. The tower is unramified outside $p$ over $F$; the ramification in $F/\mathbf Q$ stays among fixed primes.

We now lift **every usual** $y\in\operatorname{Sel}_b(E/\mathbf Q)$, $b=p^n$, through a fixed finite permutation module. Put $R=\mathbf Z/b$, let $P=R[\mathbf Z/b]$ be the permutation module on the affine labels, and write its rotation group ring as $R[\sigma]$. An element with affine action $a\mapsto u+\epsilon a$ translates the labels by $u$ and acts on the rotation group by $\sigma\mapsto\sigma^\epsilon$, where $\epsilon=\chi_F(g)$. Let $I$ be the augmentation ideal. On $P/I^2$ the basis $1,t=\sigma-1$ satisfies $g(1)=1+u t$ and $g(t)=\epsilon t$. It is free of rank two because the linear term of $(1+t)^b-1$ is zero over $R$. Hence there is a fixed exact sequence
$$
   0\longrightarrow E'[b]\longrightarrow E[b]\otimes_R(P/I^2)
                   \longrightarrow E[b]\longrightarrow0.               \tag{5}
$$
On $G_{M_n}$ the chosen affine origin is fixed, so the basis splits (5) canonically into $E[b]$ and $E'[b]$. On $G_{L_n}$ the two copies of $E[b]$ are split and $\sigma$ acts through the shear specified above. These facts also describe the relation to the opposite-cup construction for strict classes: there the quotient cocycle was the ray and the coefficient extension was defined by $y$. In (5) the coefficient extension is fixed by the ray and the quotient cocycle is $y$. We use (5) directly with the full local conditions.

At every rational place $v$ the norm from the product of the completions $M_{n,w}$ is onto the $p$-adic completion of the point group, for both $E$ and $E'$. Here are the local details.

* At good places away from $p$ with unramified local extension the norm on the abelian variety over the residue field is onto: for a cyclic extension, Lang's theorem gives $H^1=0$ and the Herbrand quotient of the finite module is one. The formal kernel is uniquely $p$-divisible. This includes all primes outside a fixed set and $p$.
* At the remaining fixed finite places outside $p$ both rational local point groups have zero $p$-adic completion after excluding finitely many primes, since they have an open subgroup pro-residue-characteristic. The odd-primary assertion at infinity is immediate.
* At $p$ the extensions of $F_v$ in its ring-class $\mathbf Z_p$-tower are totally ramified because $p\nmid h_F$: the inertia from local principal units maps onto the pro-$p$ quotient. In the split case either of the two local unit axes is onto, by the ratio of its two coordinates. In the inert case the residue degree of $F_v/\mathbf Q_p$ is two. The ordinary unit root modulo $p$ at this place is $a_p(E)$ to the power of the residue degree. The condition $a_p(E)^2\ne1\bmod p$ ensures nonanomalous reduction for both curves. At each successive totally ramified cyclic step of degree $p$, the norm on the formal group is surjective by [Mazur–Rubin, Appendix B, equation (B.1) and proof of Proposition B.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf). The residue point group has order prime to $p$, so composition gives surjectivity on $p$-adic completions through the entire rotation extension. If $p$ splits in $F$, the completion of the reflection field is this cyclic local extension. If it is inert, the local group is dihedral and the completion of the reflection field is the subfield fixed by a reflection. For a rational local target choose a preimage under the norm to $F_v$ and average that preimage with its reflection using $1/2$ on the $p$-adic completion. Its rotation trace is the required target; it is now a point in the completion of the reflection field. These arguments apply to each of $E,E'$ separately. The conditions allow a positive-density set of ordinary primes: primes splitting completely in $K(E[2])$ have even trace, and for large primes the Hasse bound then excludes $a_p(E)\equiv\pm1\bmod p$.

By Shapiro the local Kummer groups of the permutation module $E[b]\otimes_RP$ are the point groups at the completions of $M_n$ modulo $b$, and the augmentation to $E[b]$ induces their sum of norms. Thus every local Kummer coordinate of $y$ lifts by actual points to the full permutation module, and thence to (5). On restriction to $M_n$, both components of this latter local lift are also Kummer at every place: after restriction to the splitting field they are sums of conjugate point classes, the $t$-coordinate using the coefficients of $\sigma^a=(1+t)^a\bmod t^2$. Descent from $L_n$ to $M_n$ has degree at most two and preserves and detects the odd-primary finite condition by restriction and corestriction.

For a local lift of $y$ in (5) impose the condition that its $t$-coordinate after restriction to all $M_{n,w}$ is finite. Within the preimages of a fixed local $y$ this determines exactly one coset of $H^1_f(\mathbf Q_v,E'[b])$ in the action of $H^1(\mathbf Q_v,E'[b])$. Indeed a change by an elliptic class has the required property precisely when it becomes finite at all $M_{n,w}$. By local Tate duality, restriction on $H^1(\mathbf Q_v,E')[b]$ is injective into the product of the corresponding groups upstairs: its kernel is dual to the quotient by the norms of the dual point groups, whose $p$-part was just shown to vanish. A boundary ambiguity in the injection from $H^1(\mathbf Q_v,E'[b])$ itself becomes zero over $M_n$ by the chosen splitting, so it too is finite. Existence of the coset is the point-norm construction above.

Let $S$ comprise the study prime, the fixed bad and ramified primes, and infinity. Outside $S$ use the unramified condition. The obstruction to a global lift in (5) is locally zero by the explicit local lifts, and the locally zero kernel in $H^2(G_{\mathbf Q,S},E'[b])$ is zero by Poitou–Tate, since its dual lies in the zero usual Selmer group of $E'$. Given a global lift, the comparison map from $H^1(G_{\mathbf Q,S},E'[b])$ to the direct sum of usual singular quotients at $S$ is an isomorphism, as in the finite dual descent: its kernel is the zero usual Selmer group, and the dual usual group also vanishes. Adjust the lift by this unique global elliptic class to land in all the specified local cosets. Globally $E[b](\mathbf Q)=0$, so there is no global ambiguity. The resulting subspace of global lifts is linear, giving a homomorphism on the full usual Selmer group.

Let $W_n(y)\in\operatorname{Sel}_b(E'/M_n)$ be the second component in the canonical splitting of this normalized lift over $M_n$. On $L_n$, invariance of the restricted cocycle class under the shear $1\mapsto1+t$ gives
$$
         (\sigma-1)\operatorname{res}_{L_n}W_n(y)
                       =-\operatorname{res}_{L_n}y.                       \tag{6}
$$
In particular the order of $y$ is preserved. These homomorphisms are compatible with reduction in $n$. For clarity, reduce the normalized lift at level $n+1$ using (5). Its elliptic component over $M_n$ is finite if it becomes finite after restriction further to $M_{n+1}$. The required relative local norm is surjective for both curves at $p$ by the same cyclic norm proof and reflection averaging: for inert $p$ the order-two fixed subfields at consecutive levels are compared by averaging a rotation norm preimage of the target under the same reflection. Away from $p$ the extensions over $F$ are unramified; norms are onto at good unramified places. At old bad places the new extension is locally trivial: each old prime $2,3,5$ is inert in $F$, hence its rational ideal has trivial ring class Artin symbol. A prime ramified in $F/\mathbf Q$ has ideal square principal rational, so it too splits in the odd pro-$p$ rotation tower. This includes the bad places of $E'$. Consequently finiteness descends between these two consecutive levels by local duality. Equivalently, at a place above an unramified split rational prime the relative norm is the usual unramified norm. The reduction is therefore the normalized lift at level $n$ by its uniqueness. For compatible $y_n$ this reads
$$
             W_{n+1}(y_{n+1})\bmod p^n
                      =\operatorname{res}_{M_{n+1}/M_n}W_n(y_n).
                                                                            \tag{7}
$$
No ramified-at-$p$ substitution in the local Kato reciprocity law is required here.

## Eventual disappearance of all new rational Selmer components

Apply Cornut–Vatsal to the modular form of $E$ and the quadratic field $F$. The character of $F$ is unramified at the conductor of $E$ and $p$ is good. The untwisted base-change sign is $+1$: over $\mathbf Q$ the original curve has analytic rank two and $E'$ has analytic rank zero. Cornut–Vatsal's Lemma 1.1 makes this the sign at all the ring-class conductors in question when $p$ is good. The pair is nonexceptional since $E$ has CM by $K\ne F$. Apply their definite Theorem 1.4 on the trivial component of the finite torsion in the ring class limit. For each sufficiently deep conductor at least one character of that exact conductor has nonzero central value. On the torsion-free quotient $\mathbf Z_p$, sufficiently deep successive conductor levels have index $p$ by the local logarithm on principal units. The characters of any such exact order are a single primitive orbit. See [Cornut–Vatsal, §§1.1 and 1.4](https://webusers.imj-prg.fr/~christophe.cornut/papers/part1.pdf).

For the same ordinary study prime $p$, apply Nekovář's Theorem A with coefficient representation $V_p(E)$ to a nonzero-central-value character in each such orbit. Its anticyclotomic character has trivial restriction to rational ideles. Its fixed field over $F$ is dihedral of twice odd prime-power degree over $\mathbf Q$; the only quadratic subfield is $F$. Thus it does not contain $K$, as required for a CM form. The nebentype is trivial. The split CM image over $K$ is open in the split Cartan, so it contains $\operatorname{diag}(1,1+p^v)$ for a sufficiently large integer $v$. A prime dividing the discriminant of $F$ away from the conductor of $E$ and $p$ ramifies in $F$ and is unramified in $\mathbf Q(E[p^\infty])$ by good reduction. Thus $F$ is disjoint from the division field. An element with the indicated Cartan action can be chosen with nontrivial restriction to $F$. Its first eigenvalue is $1$ and its second is not a root of unity. This checks (A1)–(A3) of [Nekovář, Theorem A and §0.10](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf). His actual characteristic-zero conclusion is $H_f^1(F,V_p(E)\otimes\chi)=0$. We do not use his assertion of integral vanishing outside a finite set depending on the character.

Over $\mathbf Q_p$ the cyclotomic polynomial $\Phi_{p^k}$ is irreducible. Since the Selmer representation over $L_k$ comes from $\mathbf Q_p$, absence of the selected character removes the full rational primitive component. Here the identification of character components with twisted Selmer groups follows by restriction and character projection in characteristic zero, including at the finite local conditions. It follows that there is an integer $j=j(p,F)$ such that for every $n\ge j$ the subgroup $\operatorname{Gal}(L_n/L_j)$ acts trivially on $H_f^1(L_n,V_p(E))$. It acts trivially also on $E(L_n)\otimes\mathbf Z_p$ and on $\Sha_p(E/L_n)_{\rm div}$. For the first claim use the injection of the free lattice into the characteristic-zero Selmer group. For the second, the rational Tate module of the divisible group is a quotient of that group by the rational Mordell–Weil subspace. Trivial action on the rational Tate module gives trivial action on its integral lattice and on the divisible group itself.

## The finite reduced group detects the full usual base Selmer group

For any of the fields here, $D=E$ or $E'$ has no rational $p$-torsion. Thus $\operatorname{Sel}_{p^n}(D/H)=\operatorname{Sel}_{p^\infty}(D/H)[p^n]$. Indeed global $H^1$ identifies with the $p^n$-torsion in infinite-coefficient $H^1$ by the absence of invariant $p$-power torsion, and the local Kummer conditions are the kernels of the same local maps to the Weil–Châtelet groups. In the usual Kummer sequence $D(H)\otimes\mathbf Q_p/\mathbf Z_p$ is divisible. It follows that the quotient of the full discrete Selmer group by its maximal divisible subgroup is canonically $\mathcal R_p(D/H)$. One can see this by splitting off the divisible Mordell–Weil group as an abstract abelian group; the quotient identification does not depend on a splitting. In particular the surjection from $\operatorname{Sel}_{p^n}(D/H)$ onto $\mathcal R_p(D/H)[p^n]$ has kernel exactly the $p^n$-torsion of the maximal divisible Selmer subgroup.

For $n\ge j$ there is accordingly a homomorphism
$$
     \mathcal R_p(E'/M_n)[p^n]\longrightarrow
                         \operatorname{Sel}_{p^n}(E/L_n),\qquad
           [w]\longmapsto(\sigma^{p^j}-1)\operatorname{res}_{L_n}w,        \tag{8}
$$
where $w$ is any finite Selmer preimage and the twist is identified over $L_n$. The ambiguity in $w$ is divisible in the full Selmer group. Its restriction lands in the divisible Selmer subgroup over $L_n$; the latter is fixed by $\sigma^{p^j}$ because its rational Tate module is the characteristic-zero Selmer group and the rotation lies in $\operatorname{Gal}(L_n/L_j)$. Thus (8) is independent of the preimage. Applying (6) to the actual classes from every base row yields the subgroup $-\operatorname{res}_{L_n}(p^j\operatorname{Sel}_{p^n}(E/\mathbf Q))$ in the image of (8). Restriction in these finite torsion coefficients is injective as established above. This proves the full subquotient statement. A finite abelian $p$-group having a subquotient with $d$ elementary divisors of order at least $p^a$ contains a subgroup $(\mathbf Z/p^a)^d$ by the elementary divisor theorem. The maximal divisible Selmer subgroup at the base has corank $2+s$, so (1) follows. In particular the two rational Mordell–Weil directions themselves force growth in the genuine finite reduced groups of the rank-zero twist.

Choose a basis of the Tate module of the maximal divisible base Selmer group, of rank $2+s$. At each layer send its $p^n$-division generators to the images of their $W_n$ in the reduced group. Equation (7) states that multiplication by $p$ upstairs is restriction of the preceding generators (finite inclusions into the full Selmer group identify coefficient reduction with multiplication by $p$). This defines a map from $(\mathbf Q_p/\mathbf Z_p)^{2+s}$ into the direct limit of the finite reduced groups under restriction. If a combination of the level-$n$ generators maps to zero at a higher level $m\ge n,j$, apply (8) there. The resulting value is $-p^j$ times the restriction of the original base combination, since (7) only multiplied the level-$m$ basis by $p^{m-n}$. Restriction on the finite coefficients is injective at every level. Thus the kernel of the direct-limit map is killed by $p^j$ and is finite. The image is isomorphic to $(\mathbf Q_p/\mathbf Z_p)^{2+s}$ as claimed. The integral argument distinguishes growth forced by the two known Mordell–Weil generators from the additional independent directions forced by a positive corank $s$. Proving that the latter growth fails at infinitely many study primes would still require an independent upper estimate.


## Exact finite-layer kernel of one reflection correspondence

The same integral construction gives a stronger identification before quotienting by the divisible part. Write $S_n=\operatorname{Sel}_{p^\infty}(E/L_n)$ and let $\sigma$ denote the compatible rotation. Then
$$
       (\sigma-1):
       \left(S_n[(\sigma-1)^2]\right)^{c=-1}
                \ \xrightarrow{\ \sim\ }\
        \operatorname{res}_{L_n}\operatorname{Sel}_{p^n}(E/\mathbf Q).
                                                                            \tag{9}
$$
To see this, the full rotation invariants of $S_n$ are exactly the restriction of $\operatorname{Sel}_{p^\infty}(E/F)$. In global cohomology this is inflation–restriction, with zero $p$-torsion invariants of the curve over $L_n$. Locally a class in the Weil–Châtelet group becoming zero upstairs is dual to the point-norm cokernel: at $p$ the cyclic norm over $F$ is surjective by the nonanomalous calculation above, and at all other places the extensions are either unramified of good reduction or split at bad places. Thus a class whose restriction is finite was already finite. Since $2$ is invertible, the $\pm$ parts of the base Selmer group over $F$ are the usual groups of $E,E'$ over $\mathbf Q$, respectively; the minus part is zero. The map in (9) is therefore injective. On the square kernel one has $c(\sigma-1)c=-\sigma^{-1}(\sigma-1)=-(\sigma-1)$, so its image consists of plus invariants; the relation $\sigma^{p^n}=1$ kills that image by $p^n$. Conversely every base $p^n$-class occurs by (6) on the restriction of $W_n$, which is anti-invariant after twisting and has square augmentation zero. The descriptions of $S[p^n]$ in terms of the finite usual Selmer group justify the displayed level on the right.

Over the degree-$p^n$ reflection field itself the source of (9) is the kernel of the correspondence $2-\sigma-\sigma^{-1}$ on $\operatorname{Sel}_{p^\infty}(E'/M_n)$: after restriction this operator is $-\sigma^{-1}(\sigma-1)^2$. In terms of fields the sum $\sigma+\sigma^{-1}$ is restriction to $L_n$, application of the rotation, and corestriction back to $M_n$. The index two identification with the anti-invariants over $L_n$ is integral at $p$. Hence (9) tests one exact component of the actual degree-$p^n$ group, and its comparison with (8) accounts for the independent finite reduced classes above.
