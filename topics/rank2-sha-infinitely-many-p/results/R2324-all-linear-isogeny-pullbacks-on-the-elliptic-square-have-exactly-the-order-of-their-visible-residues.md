# R2324 — All linear isogeny pullbacks on the elliptic square have exactly the order of their visible residues

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-linear-isogeny-pullbacks-on-the-elliptic-square-have-exactly-the-order-of-their-visible-residues.md)。以下保留全部证明正文。

# All linear isogeny pullbacks on the elliptic square have exactly the order of their visible residues

Let $k=\mathbf Q$, let $E=389\mathrm a1$, let $P=(0,0)$ and $Q=(1,0)$ be the Mordell–Weil basis, and put $A=E^2$, $U=E-\{O,P\}$. Fix a sufficiently large study prime $p$ of [R2304](../notes/2026-12-12-every-usual-primary-class-is-the-sole-residue-of-a-degree-three-class-on-one-explicit-k3-double-plane.md), with full $p$-adic linear image and $E(\mathbf Q_p)[p]=0$. All further finite exclusions below depend only on this marked curve. Let $\xi$ be a usual Tate–Shafarevich class of exact order $n=p^e$, $e\ge1$. Let $z_A$ be the field pullback to $A$ of any R2304 construction **at this thickness**. It has an étale representative on $U^2$. Its four residues are $\pm\beta_\xi$, the normalized Brauer class on $E$. We use $\mu_n^{\otimes2}$ in degree three and the standard field inclusions into $\mathbf Q_p/\mathbf Z_p(2)$. These inclusions are injective by degree-two norm residue, since $H^2(F,\mathbf Q_p/\mathbf Z_p(2))$ is divisible. In particular integer multiples and coefficient changes can also be checked using the integral Kummer class of a function.

Let $M$ be a $2$-by-$2$ integral matrix of nonzero determinant, acting on $A$ with its usual origin. Write $m_i>0$ for the gcd of row $i$, and set
$$
        l_i=|\det M|/m_i,\qquad
        j=\min\{e,v_p(l_1),v_p(l_2)\}.
$$
Then
$$
                    \operatorname{ord}(M^*z_A)=p^{e-j}.                \tag{1}
$$
Consequently unramifiedness at the horizontal divisors, vanishing, and simultaneous divisibility $n\mid l_1,l_2$ are equivalent for these pullbacks. The smallest degree of a linear self-isogeny with any of these properties is $n^2$. For the affine map $\Phi=M+c$ with $c\in A(k)$ the same expression gives an upper bound on the order, and in particular simultaneous divisibility is sufficient. The proof applies to a single $\xi$ and uses no divisible lift inside $\Sha$.

## Arithmetic division preserving both rational marks

For a point $T\in E(k)$ write $D_T=[T]-[O]$. Let $G_*$ be the extension of $E$ by $\mathbf G_m^2$ whose two rigidified line bundles correspond to $P,Q$ under the principal polarization, with either consistent sign convention. Over $k$ and each completion, $H^1(G_*)$ injects into $H^1(E)$ by Hilbert 90. Its image consists of precisely those $\eta$ whose normalized class $\beta_\eta\in\operatorname{Br}(E)$ evaluates to zero at both $P$ and $Q$. We recall the identification. The two components of the boundary of an $E$-torsor are evaluations of its dual Picard obstruction on the two rigidified line bundles: lift its translation descent cocycle to line-bundle isomorphisms, and compose two lifts against the lift of the product. The resulting scalar $2$-cocycle is at once the obstruction to descending the corresponding degree-zero bundle on the torsor and the boundary in the extension of $E$ by its bundle torsor. The Poincaré pairing identifies this obstruction, up to the same choice of sign, with $\beta_\eta(T)-\beta_\eta(O)$ for the rigidified bundle of $T$. This is the Barsotti–Weil description of the Tate pairing. Normalization makes it additive in $T$. Since $P,Q$ generate, the two vanishing conditions give $\beta_\eta(T)=0$ for every $T\in E(k)$.

Every locally trivial $\xi$ lifts uniquely to $\Sha(k,G_*)$. Indeed its two boundaries vanish at all completions and hence globally by Brauer–Hasse–Noether. The unique lift is locally zero by the indicated local injections. For every $h\ge1$ this lift is divisible by $p^h$ in $H^1(k,G_*)$.

To prove the last assertion let $V=E[p^h]$, $R=\mathbf Z/p^h$, and let $N$ be the Cartier dual of $G_*[p^h]$. The finite duality of the split torus extension gives
$$
                 0\longrightarrow V\longrightarrow N
                    \longrightarrow R^2\longrightarrow0,              \tag{2}
$$
whose two connecting classes are the Kummer classes of $P,Q$ up to signs. Concretely the dual $1$-motive is $[\mathbf Z^2\to E]$ with the two basis vectors sent to the marks. Its finite realization consists of pairs $(v,T)$ with $p^hT=v_1P+v_2Q$, modulo $(p^hw,w_1P+w_2Q)$. This gives (2) and its two boundary classes. See [D. Harari and T. Szamuely, *Arithmetic duality theorems for 1-motives*, §2](https://arxiv.org/abs/math/0304480).

We claim $\Sha^1(k,N)=0$. A locally trivial class has trivial projection in $H^1(k,R^2)$ by Chebotarev, hence lifts to some $c\in H^1(k,V)$. Everywhere locally $c$ lies in the span of the two marked Kummer classes. Let $K=k(V)$ and $D=K(p^{-h}P,p^{-h}Q)$. Over $D$, $c$ is a homomorphism. It is trivial by its local behavior at primes of $k$ splitting completely in $D$: otherwise Chebotarev for the joint finite extension cut out by $V$, the two marked cocycles and $c$ gives such a prime with nonzero $c$ there. Thus $c|_K$ factors equivariantly through $\operatorname{Gal}(D/K)=V^2$.

For completeness the last equality follows over the **full level under consideration**. Restriction $H^1(k,E[p])\to H^1(K,E[p])$ is injective by the central element $-I$ in $\operatorname{Gal}(K/k)$ acting as $-1$. By Kummer and the basis property, the reductions of the two marked homomorphisms on $G_K$ are independent. Their joint image modulo $p$ is all of $(E[p])^2$ by simplicity of $E[p]$ and its scalar commutant. Nakayama for the subgroup of $V^2$ gives the equality. The centralizer of $\mathrm{GL}_2(R)$ on $V$ consists of scalars by the elementary unipotent matrices. Hence $c|_K$ is an $R$-linear combination of the two Kummer homomorphisms. Subtract this combination globally. The difference inflates from $H^1(\mathrm{GL}_2(R),V)=0$ by $-I$ again. This proves the claim using (2). Finite-module Poitou–Tate duality now gives $\Sha^2(k,G_*[p^h])=0$. The obstruction to $p^h$-division of the lift in $H^1(k,G_*)$ lies in precisely this group, proving the assertion. The resulting roots need only be Weil–Châtelet classes. This marked assertion supplements the unmarked divisibility results in [M. Çiperiani and J. Stix, *Weil–Châtelet divisible elements in Tate–Shafarevich groups II*](https://arxiv.org/abs/1308.4528).

There is a useful exact distinction about support. The maximal divisible $p$-subgroup of $H^1(k,G_*)$ is the maximal divisible subgroup of $\Sha(E/k)[p^\infty]$ through the above identification. Indeed at each finite $v\nmid p$ the $p$-primary part of $H^1(k_v,E)$ is finite by local duality. At $p$ the annihilator of $P,Q$ is finite as well: the closure of the multiples of the nontorsion $P$ is open in the one-dimensional compact $p$-adic Lie group $E(\mathbf Q_p)$, by the formal logarithm on an open subgroup. At infinity the odd-primary group is zero. Every divisible subgroup must map to zero at each place. Conversely divisible subgroups of $\Sha$ map into $H^1(k,G_*)$ by the identification. In particular, for a fixed $\xi$, roots of arbitrary finite depths with local supports in a **single fixed finite set** exist exactly when $\xi$ belongs to this divisible subgroup. To see necessity take $p^c$ killing all the local marked groups at the finitely many allowed places on their $p$-parts. Normalize the root at depth $h+c$ to its $p$-part (in fact it is already $p$-power torsion when multiplied by $p^{h+c}$ to a $p$-power class). Multiplying by $p^c$ gives a depth-$h$ root inside $\Sha$. The ordinary $p$-primary $\Sha$ is cofinitely generated by the finite-level Selmer theorem, so the intersection of all its $p$-power multiples is its maximal divisible subgroup. Sufficiency follows by successive divisions there.

## Every rational affine graph has zero field value

Let $\lambda:E\to A$ be $t\mapsto (m t+c_1,a t+c_2)$ for integers $m,a$ and rational constants, assuming its generic point belongs to $U^2$. Then
$$
                            \lambda^*z_A=0\quad\text{in }H^3(k(E)).    \tag{3}
$$
Use its representative on $U^2$ to define this specialization. By [R2312](../notes/2026-12-12-the-integral-zero-cycle-obstruction-after-principalizing-the-k3-residue-and-its-exact-generic-division-cost.md) and [R2320](../notes/2026-12-12-every-centered-rank-one-isogeny-test-on-the-fixed-elliptic-square-vanishes-by-a-semiabelian-norm-identity.md), at every completion the field class has a proper representative pulled back from the K3 by the quotient graph. A proper representative and the open one specialize to the same class at the generic point of the curve image: for a divisor this follows by the unramified specialization on its henselian valuation ring and pullback to the source curve. For a constant map one may specialize along a flag in the smooth open, or use the constant field's cohomological dimension.

At each finite $v$ of good reduction (including $p$), the result is thus horizontally unramified on the whole smooth proper curve $E/k_v$. Its field value is zero by Kato's local-curve theorem: the horizontal unramified group in degree three, twist two, is zero for good reduction. In his notation $D_n(E)$ is zero by Corollary 2.9, valid for arbitrary positive $n$ in characteristic zero. See [K. Kato, *A Hasse principle for two dimensional global fields*, J. reine angew. Math. 366 (1986), §2, Cor. 2.9](https://gdz.sub.uni-goettingen.de/fulltext/PPN243919689_0366/00000161?_format=xml).

The only finite bad place is 389. Adjoin the coordinates of all halves of $P$, a fixed extension $k'/k$ of degree dividing $24$. Enlarge the fixed finite exclusions on $p$ so that $E(k'_w)/p=0$ at every $w\mid389$. This is possible since these local groups have open pro-389 subgroups of finite index. Translate the origins of both factors by a half of $P$ over $k'_w$, making the quotient rotation linear. The graph now differs from a linear homomorphism by a translation by a point in $n A(k'_w)$. Such a translation acts trivially on proper $H^3(A_{k'_w},\mu_n^{\otimes2})$. Indeed addition after $1\times[n]$ acts as first projection on each class, by the product Leray eigenspace argument of R2320 (only second geometric degrees $0,1,2,3$ enter). The rotation-invariant proper representative has only the degree-two geometric contribution and a possible base field term; in degrees one and three rotation has no invariants, and the base field term vanishes. On the degree-two summand its divisor part has zero field pullback to the curve, while the $\operatorname{Sym}^2 E[n]$ part maps to zero under a homomorphism $t\mapsto(mt,at)$, since the associated cup on one elliptic factor is alternating. Equivariant eigenspace projectors for simultaneous scalar multiplication separate geometric degree two from all other degrees in total cohomological degree three as in R2320; the split divisor summand is represented by products of divisors with constant classes. This proves vanishing after the fixed prime-to-$p$ extension, hence already at $389$. Archimedean places contribute zero. The top-degree Hasse injection for the number-field curve $E$ gives (3), as in [R2308](../notes/2026-12-12-minimal-simultaneous-removal-of-the-k3-residue-and-two-dimensional-coefficients-in-the-top-hasse-principle.md).

## From a triangular matrix to a semiabelian identity

Changing coordinates on the domain by $\mathrm{GL}_2(\mathbf Z)$ reduces the affine map to
$$
          \Phi(x,y)=(mx+c_1,\ ax+by+c_2),\qquad m>0,\quad b>0.
$$
Here $l_1=b$ and $l_2=mb/\gcd(a,b)$. Suppose first $n\mid l_1,l_2$. Put $K=k(E_x)$, $f(y)=ax+c_2+by$, $V=f^{-1}(U_K)$, and choose $h\in K(E_y)^\times$ with
$$
                         \operatorname{div}_y h=f^*D_P-bD_P.         \tag{4}
$$
This divisor is principal, by the pullback $[b]$ on $\operatorname{Pic}^0(E)$. Its Kummer class extends over $V$ since $n\mid b$. We claim
$$
                        \Phi^*z_A=\pm m\beta_\xi(x)\cup h.           \tag{5}
$$
Pass to the generic first coordinate as in R2320. The puncture edge of the original cohomology class is now $\pm\beta_\xi(mx+c_1)=\pm m\beta_\xi(x)$, by primitivity and vanishing of the rational evaluations. On the geometric affine second curve the map on $H^1(-,\mu_n)$ kills the proper subgroup $E[n]$, since the linear part is $b$. The induced map on the puncture quotient sends $1$ to the class of $h$ in (4). Indeed choose $nR=P$ and $\operatorname{div}g_R=D_P-nD_R$. The divisor of $f^*g_R/h$ is $n((b/n)D_P-f^*D_R)$, and the divisor in parentheses is principal geometrically since $(b/n)P=bR$. Comparison of the degree-two base, degree-one geometric Hochschild–Serre edges shows that the difference in (5) comes from $H^3(K)$. Specialize at any constant rational $y=q$ with $f(q)$ generically in $U$, possible even for $a=0$ because $E(k)$ has positive rank. The graph value is zero by (3). The specialization of the étale Kummer class of $h$ gives an element of $K^\times/K^{\times n}$ whose cup with $\beta_\xi(x)$ is zero by the top Hasse principle and the everywhere local triviality of $\xi$. This proves (5) and independence of the choice in (4).

If $\mu=v_p(m)\ge e$ then (5) vanishes. Otherwise $a\ne0$ and, writing $\alpha=v_p(a)$ and $B=v_p(b)$, the tangent conditions give
$$
             \alpha<B,\qquad e-\mu+\alpha\le B.
$$
Indeed $\alpha\ge B$ would give $v_p(l_2)=\mu<e$, and the remaining case gives $v_p(l_2)=\mu+B-\alpha$. The marked division lemma supplies a class $\eta$ annihilating both rational marks such that
$$
                 a\eta=m\xi,\qquad p^{e-\mu+\alpha}\eta=0.
$$
Divide $m\xi$ by $p^\alpha$ inside $H^1(k,G_*)$ and invert the prime-to-$p$ part of $a$ at that level. In particular $b\eta=0$ and $\beta_\eta(c_2)=\beta_\eta(P)=0$.

We detail the use of the semiabelian identity since the newly divided class need not be locally trivial. Let $G=G_P$ be the one-dimensional torus extension of $E$ belonging to $D_P$, let $\pi:G\to E$, and use the weight-one rational fiber coordinate $t$ with $\operatorname{div}t=\pi^*D_P$ as in R2320. With $n'=p^{e-\mu+\alpha}$ the class $\pi^*\beta_\eta\cup t$ has a representative in $H^3_{\mathrm{et}}(G,\mu_{n'}^{\otimes2})$. Its residues vanish since it evaluates to zero at $P,O$, and $\mathrm{CH}^2(G)=0$ by the localization sequence of its line bundle. The group law on $G$ gives, for every such representative $\gamma$,
$$
               (g,h'\mapsto g+bh')^*\gamma=\operatorname{pr}_1^*\gamma
                    \quad\hbox{on }G^2,
$$
because $n'\mid b$. On the Leray filtration of the product projection, multiplication by a fixed integer $l$ of order greater than three modulo $p$ splits the four possible second geometric degrees by their distinct eigenvalues $1,l,l^2,l^3$. On a degree-$i$ summand multiplication by $b$ acts by $b^i$, so its action equals restriction along the second origin for $i>0$ and both act by identity for $i=0$. Geometrically, the action on degree $i$ is the exterior power action on the lattice of the complex semiabelian variety. This explains the identity on the full étale cohomology as well as on its geometric edge.

Primitivity of the normalized Brauer class and $b\eta=0$ give $\beta_\eta(u+by)=\beta_\eta(u)$; the equality is on the product, since normalized pullbacks have the same algebraic Brauer edge and agree at $(O,O)$. It follows as in R2320 that the specific torus-invariant function
$$
              H(u,y)=\frac{t(g+bh')}{t(g)t(h')^{b}}
                       \in k(E_u\times E_y)^\times
$$
satisfies $\beta_\eta(u)\cup H(u,y)=0$. Indeed its pullback to $k(G^2)$ is zero by the group-law identity and $n'\mid b$, and this field is purely transcendental over the displayed function field. Pull back along $u=ax+c_2$, which is dominant in the present case. Then $\beta_\eta(ax+c_2)=a\beta_\eta(x)=m\beta_\xi(x)$. Its pullback $H(ax+c_2,y)$ has the divisor in (4). Now replace this specific function by the arbitrary $h$ of (4): their quotient is in $K^\times$ and is killed by the cup with $m\beta_\xi(x)$, using the local triviality of the **original** $\xi$. No corresponding assertion for $\beta_\eta(x)$ and arbitrary base scalars is needed. Coefficient comparisons in this argument may be made inside $H^3(k(A),\mathbf Q_p/\mathbf Z_p(2))$ using the integral Kummer class of the displayed function; the field inclusions at the two finite thicknesses are injective. Thus (5) is zero, for every rational translation.

## Recovering the exact order

Return to arbitrary $l_1,l_2$. The case $j=0$ has the immediate upper bound $p^e$. For $0<j\le e$, multiply $z_A$ by $p^{e-j}$ in $\mathbf Q_p/\mathbf Z_p(2)$. This is its image after reduction to level $p^j$ and the standard coefficient inclusion. The resulting class at level $p^j$ has the same open étale construction, the same graph vanishing by (3), and the puncture residue is $\pm\beta_{p^{e-j}\xi}$. All the preceding arguments for the sufficient criterion use just these properties and the local triviality of the residue. They therefore kill the reduced field pullback. This proves the claimed upper bound also for every affine translate.

For a linear $M$, the identity component of the inverse image of the coordinate divisor with value $O$ in row $i$ is a copy of $E$ over $k$, parametrized by a primitive integral kernel vector of the row. The transverse coordinate restricts there to $[\pm l_i]$. As the map is étale, the field residue on this component is $\pm l_i\beta_\xi$. Its order is $p^{e-\min(e,v_p(l_i))}$ by normalization and $\operatorname{ord}(\xi)=p^e$. The larger of the two residue orders is $p^{e-j}$, proving (1). For a translate the identity component used for this lower bound need not be defined over $k$ as a marked copy of $E$, which is why the asserted exact formula is for linear maps. Finally, $n\mid l_1,l_2$ implies $n\mid\det M$ and hence $n^2\mid\deg M=(\det M)^2$. The matrix with rows $(1,0),(1,n)$ attains equality.

Thus every linear unramifying test on this square, even with nonunit slopes in both rows, kills the full field class at the matching thickness. The argument gives no bound on how often $\Sha(E/k)[p^\infty]$ has positive corank as $p$ varies. In the marked Weil–Châtelet group the remaining arithmetic distinction is whether arbitrarily deep roots can be supported on one fixed finite set of places.
