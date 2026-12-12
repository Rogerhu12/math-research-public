# R2314 — A degree-p one-sided ray bound for the original corank and the stable and transient unit norm groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-degree-p-one-sided-ray-bound-for-the-original-corank-and-the-stable-and-transient-unit-norm-groups.md)。以下保留全部证明正文。

# A degree-p one-sided ray bound for the original corank and the stable and transient unit norm groups

Fix the sufficiently large study prime, the curve $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, one CM orientation $\mathfrak p\mid p$, its character $\psi$ and its reduction $\beta$. Set $F_m=K(E[\pi^m])$, $F=F_1$, $F_\infty=\bigcup F_m$, $\Delta=\operatorname{Gal}(F/K)$ and $\Gamma=\operatorname{Gal}(F_\infty/F)$. Write $k_\infty/K$ for the unique one-prime $\mathbf Z_p$-extension unramified away from $\mathfrak p$. Thus $F_\infty=F k_\infty$. Take a nonzero residual strict mark $x$ in this CM slot, let $M/F$ be its genuine cyclic extension of degree $p$, and put
$$
 C=\operatorname{Gal}(M/F),\quad J=M^\Delta,\quad
 M_\infty=MF_\infty,\quad J_\infty=Jk_\infty .
$$
Here a complement in $C\rtimes\Delta$ is chosen once. The extension $M/F$ is unramified and completely split above the old bad places and $p$. The degree-$p$ field $J/K$ can be constructed from a strict mark supplied by the two original independent points: take a primitive element in the kernel of the connected localization on their integral CM span, then reduce modulo $p$. Their rational connected local target has dimension one, and the opposite and old local point images have rank zero. At the study primes the prescribed local residual first-slot invariants vanish, as in R2256, so strictness is saturated in integral cohomology and an integral strict point direction may be chosen with nonzero reduction.

Let $d_{\mathfrak p}(J)$ be the generator rank of the maximal pro-$p$ Galois group of $J$ unramified outside all places above the chosen $\mathfrak p$ of $K$. Write $V_{\mathfrak p}(J)$ for the classes in $J^\times/J^{\times p}$ of everywhere $p$-divisible valuation that are local $p$-th powers at those places. No local condition is imposed at the places above the other prime $\bar{\mathfrak p}$.

**Theorem.** For the usual divisible corank $r$ of the fixed elliptic curve,
$$
                 2+r\ \le\ d_{\mathfrak p}(J)
                        =1+\dim_{\mathbf F_p}V_{\mathfrak p}(J).   \tag{1}
$$
In particular $\dim V_{\mathfrak p}(J)\le2$ at a study prime implies finiteness of its entire usual primary group by evenness of $r$. The finite field, the indicated ray group and the indicated virtual units use neither the unknown first isotypic component of the ordinary division tower nor the other $p$-place as input. R2241 uses the reflected division field of a single generally non-strict point and tests the kernel of localization at both $p$-places. Here the marked field comes from a strict residual line, and the argument uses its one-sided ray generator rank.

There is also an exact formula for the eventual true unit norm obstruction in *every* tame weight, including weight one; it is given in (7) below.

## A free pro-p group in the one-prime tower

For any finite field $L$ used here write $\mathscr G(L)$ for its maximal pro-$p$ Galois group unramified off the places over $\mathfrak p$. The completions of $F_m$ at the connected prime do not contain $\mu_p$ because the study prime is non-anomalous. The completions of $J$ over $\mathfrak p$ also do not contain $\mu_p$: they embed in completions of $M$, and $M/F$ is completely split there. Both $F_m$ and $J$ are totally imaginary, and the sum of the local degrees at the chosen places is their number of complex places. Put $h=d_p\mathrm{Cl}(L)$, $s=[L:K]$, and let $u$ be the rank of the localized full virtual units modulo $p$ in the product of the local unit groups modulo $p$. A virtual unit maps there naturally because its valuations are divisible by $p$.

The ordinary virtual units have dimension $s-1+h$, by the units–virtual-units–$p$-class sequence. Consequently $b=\dim V_{\mathfrak p}(L)=s-1+h-u$. The one-sided abelian ray sequence gives
$$
                       d(\mathscr G(L))=s+h-u=1+b.                \tag{2}
$$
In detail the local principal units have dimension $s$ modulo $p$ by the absence of $\mu_p$. In passing to the ray group modulo $p$ one divides first by the localized global units and then by the connecting images from $\mathrm{Cl}(L)[p]$. An ideal prime to the local set representing such a class has a principal $p$-th power; its generator gives the connecting local unit modulo global units and $p$-th powers. These two images together are exactly the image of all virtual units, of dimension $u$. The remaining ordinary class quotient contributes $h$. This proves (2), in particular its assertion for $J$ in (1).

The Shafarevich–Koch injection recalled in R2302 bounds $\dim H^2(\mathscr G(F_m),\mathbf F_p)$ by $b$; the local $H^2$ at the allowed prime is zero by local duality. Thus
$$
              \dim H^2(\mathscr G(F_m),\mathbf F_p)
                           \le d(\mathscr G(F_m))-1.              \tag{3}
$$
Let $G=\mathscr G(F_\infty)$. It is the kernel of $\mathscr G(F_m)\to\Gamma_m=\operatorname{Gal}(F_\infty/F_m)$. Indeed the normal closures of finite Galois $p$-extensions of $F_\infty$ of the prescribed ramification descend at a sufficiently high finite layer with $p$-group, and ramification away from the allowed prime persists under unramified base change. Equivalently take the union of finite descents inside the one-sided maximal pro-$p$ tower. The split-prime $\mu=0$ theorem of Crișan and Müller gives $d=d(G)<\infty$.

Take $m$ large enough that $\Gamma_m$ acts trivially on $H^1(G,\mathbf F_p)$. Since $\Gamma_m\simeq\mathbf Z_p$ has $p$-cohomological dimension one, Hochschild–Serre gives $d(\mathscr G(F_m))=1+d$ and
$$
 0\to H^1(\Gamma_m,H^1(G,\mathbf F_p))
 \to H^2(\mathscr G(F_m),\mathbf F_p)
 \to H^2(G,\mathbf F_p)^{\Gamma_m}\to0 .
$$
The first term has dimension $d$. Inequality (3) leaves no invariant in the final term. A nonzero discrete $\mathbf F_p$-module under a pro-$p$ group has nonzero invariants, by taking a nonzero finite orbit span and using the finite $p$-group action. Thus $H^2(G,\mathbf F_p)=0$, and the pro-$p$ freeness criterion proves that $G$ is free of rank $d$. The inputs are [Hajir–Maire–Ramakrishna, introduction, Shafarevich–Koch injection](https://arxiv.org/abs/1909.03689) and [Crișan and Müller, Theorem 1](https://intlpress.com/site/pub/files/_fulltext/journals/ajm/2020/0024/0002/AJM-2020-0024-0002-a005.pdf).

Put $W=G^{\rm ab}/p$. Its trivial tame component is zero. Indeed the one-sided maximal pro-$p$ group over $K$ has generator rank one by (2), using class number one and the absence of nontrivial global $p$-units of finite order. Its infinite procyclic quotient is $k_\infty/K$, so it equals that quotient. There is no further such pro-$p$ extension of $k_\infty$: a finite one would descend and have Galois closure of $p$-power degree over $K$. Since $F_\infty/k_\infty$ has degree prime to $p$, inflation–restriction identifies invariant abelian characters over $F_\infty$ with those over $k_\infty$. The local unramified restrictions descend too, since the relative inertia indices are prime to $p$. Hence $e_0W=0$.

## A last Schreier layer over the actual degree-p field

Let $H=\mathscr G(M_\infty)$ be the open normal subgroup of $G$ with quotient $C$. Rationally the $V$-invariant calculation of R2310 with $V=C$ applies to one-sided ramification as well. The rank of $H$ is $1+p(d-1)$ by the free pro-$p$ Schreier formula, and $(H^{\rm ab}\otimes\mathbf Q_p)^C$ has rank $d$ by the cyclic homology sequence. The nontrivial rational $C$-factor is a semilinear $\mathbf Q_p(\zeta_p)$-space of dimension $d-1$, with all tame weights equally represented. Its trivial tame weight is all of $e_0(H^{\rm ab}\otimes\mathbf Q_p)$ because $e_0W=0$. Prime-to-$p$ descent along $M_\infty/J_\infty$ identifies $e_0 H^{\rm ab}$ with the abelianization $\mathscr G(J_\infty)^{\rm ab}$. Thus the latter is free over $\mathbf Z_p$ of rank exactly $d-1$. This rank formula is independent of any semisimplicity assumption for $\Gamma$.

We need the sharper residual statement which avoids this total Iwasawa rank. Write $k=\mathbf F_p$ and let $\Lambda_G=k[[G]]$, $I_G$ its augmentation ideal. In $R=k[C]$ let $t=\sigma-1$ for a generator of $C$; $t^p=0$. The free pro-$p$ augmentation resolution, tensored on the left by the right module $R$, gives
$$
 0\longrightarrow H^{\rm ab}/p\longrightarrow
     D=R\otimes_{\Lambda_G} I_G\xrightarrow{\partial}R
                             \longrightarrow k\longrightarrow0. \tag{4}
$$
The first identification is Shapiro's lemma, or the ordinary covering chain sequence of a free pro-$p$ group. Concretely $I_G$ is a free left module on the differences of free generators, as also follows from the noncommutative Magnus power series model. Hence $D$ is free of rank $d$ over $R$, $D/tD=W$, and $\partial$ is reduction of augmentation differences into $R$.

Use the tame action and the action of a lift of a generator of $\Gamma$ in (4). These can be chosen to commute: conjugating its lift by an element of $G$ identifies the two tame complements by Schur–Zassenhaus, and normalizing a complement here centralizes it because the scalar quotient is abelian. This lift acts trivially on $M$ since its translation in $C$ centralizes the nontrivial tame scalars. Consequently it fixes $R$. The induced actions on $W$ and on $e_0 H^{\rm ab}/p$ are the natural outer actions; changing a lift inside $H$ has no effect there.

In $t^{p-2}D/t^{p-1}D$ the boundary into $t^{p-1}R$ is exactly the marked functional $x:W\to k(\beta)$, with the weight shift $\beta^{p-2}$. Indeed the first-order reduction of $\sigma^{x(g)}-1$ is $x(g)t$; at this last step all higher terms are zero. Every vector in the kernel lifts to a kernel vector in $t^{p-2}D$. The ambiguity belongs to $t^{p-1}D$, whose trivial tame component is $e_0W=0$ because the shift there is $\beta^{p-1}=1$. Projecting to the trivial tame component yields an actual $\Gamma$-equivariant injection
$$
    \ker(x:e_1W\to k(\beta))\otimes\beta^{p-2}
                 \lhook\joinrel\longrightarrow e_0(H^{\rm ab}/p). \tag{5}
$$
In this formula $\Gamma$ is trivial on $k(\beta)$. The connected-place unrestricted group on the right is the mod-$p$ abelian ray group over $J_\infty$ by the prime-to-$p$ descent already used. The five-term sequence for $\mathscr G(J)\to\Gamma$ gives
$$
 \dim_k(e_0(H^{\rm ab}/p))^\Gamma=d_{\mathfrak p}(J)-1 .
$$
Here invariants on homology have the same dimension as coinvariants for one operator on a finite-dimensional vector space. It follows from (5) that $\dim(e_1W)^\Gamma\le d_{\mathfrak p}(J)$.

Finally the full rational finite Selmer group in the first CM slot has dimension $2+r$ by the Kummer sequence for the fixed rank-two curve and CM decomposition over $K$. Its classes are locally zero away from the connected place in rational cohomology: at the opposite place the finite local subspace is zero and at old places the unramified finite local condition is zero by the nontrivial Frobenius weight on inertia invariants. Restriction to $F_\infty$ embeds it into the $\psi$-equivariant homomorphisms from $G^{\rm ab}$ to $\mathbf Q_p(\psi)$. Indeed the scalar division group has zero $H^1$ on that character by its nontrivial tame action. The rational $\psi(\gamma)$ cokernel dimension of $\gamma$ on $e_1G^{\rm ab}$ is at most the mod-$p$ cokernel dimension of $\gamma-1$ on $e_1W$, by reducing the integral matrix $\gamma-\psi(\gamma)$. This proves (1). The one-slot rank convention is the same as in [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md).

## The stable integral class-group lattices

Put $M_m=MF_m$, $A=X_{\rm ur}(F_\infty)$ and $B=X_{\rm ur}(M_\infty)$ for the ordinary abelian unramified Iwasawa modules. They are finitely generated over $\mathbf Z_p$ by R2310. Denote by $f:A\to B$ the ideal-extension map under norms. We need the following integral control: there are a common $m_0$ and finite-index torsion-free lattices $I\subset A$, $P\subset B$ stable under the available group actions, such that for $h=m-m_0\ge0$ the finite ordinary class groups are
$$
         \mathrm{Cl}(F_m)[p^\infty]=A/p^h I,\qquad
         \mathrm{Cl}(M_m)[p^\infty]=B/p^h P .                   \tag{6}
$$
Downward norm is the natural reduction, and extension is induced by $f$.

Here is a control argument for both towers. Over an initial level every prime above $\mathfrak p$ is totally ramified in the $\mathbf Z_p$-tower, since $M/F$ splits there. In the maximal ordinary abelian unramified extension of the infinite field, pick inertia above one of those primes to split off the procyclic group with generator $\gamma_0$. Its inertia maps isomorphically to the tower group; the relative top is unramified. For each other ramified prime choose an inertia generator over the same $\gamma_0$, written $b_i\gamma_0$ in the semidirect product of the ordinary abelian module $B$ with $\langle\gamma_0\rangle$. Their conjugates have the same images after imposing the commutators with $\gamma_0$. At relative level $q=p^n$, killing commutators and all inertias gives the finite class quotient by
$$
     \nu_q P_0,\qquad
     P_0=(\gamma_0-1)B+\sum_i\mathbf Z_p b_i,\qquad
     \nu_q=1+\gamma_0+\cdots+\gamma_0^{q-1}.
$$
Indeed $(b_i\gamma_0)^q=(\nu_q b_i)\gamma_0^q$ additively in $B$, and $(\gamma_0^q-1)B=\nu_q(\gamma_0-1)B$. The maximal ordinary Hilbert $p$-class field at each finite level is included by unramified base change and disjointness at a totally ramified place. This proves the quotient formula; $P_0$ has finite index, is $\Gamma$-stable, and each actual kernel is canonically stable under the finite symmetries. The argument for $A$ is identical.

One may start sufficiently deep that $\gamma_0$ acts in $1+p\operatorname{End}$ on the free quotient of $B$. Then $\nu_{p^n}$ is injective on that rational space: no nontrivial $p$-power root of unity has distance from $1$ of valuation at least one for odd $p$. At a sufficiently deep stage the resulting kernel lattice is torsion-free, since $\nu_{p^n}$ kills the finite torsion after first making $\gamma_0$ act trivially upon it. On a free initial kernel lattice a deep generator acts as $1+pD'$. For such an action $1+\gamma+\cdots+\gamma^{p-1}$ is $p$ times an automorphism of the lattice: expand in $\gamma-1=pD'$ and reduce the divided expression modulo $p$. The same observation applies after taking a deep power of $\gamma_0$ on the earlier free-quotient lattice, hence on its image under $\nu_{p^n}$. Each next kernel is exactly $p$ times the preceding one. This gives (6) simultaneously. Norm and ideal extension commute in the linearly disjoint unramified and vertically totally ramified base-change squares; equivalently this is the finite field-norm base-change identity for ideals in these disjoint Galois towers. Passing to their inverse limits gives $f$ and $f(I)\subset P$.

## The part surviving a downward norm and the part lost in one step

Use $t=e_1(\sigma-1)$ over $\mathbf Z_p[C]$ now, with the idempotent applied to the conjugation action. This exact tame weight-one element generates $(\sigma-1)$, since modulo its square the projection fixes $\sigma-1$ and the ring is local. Write $a=j-1$ modulo $p-1$, $B_a=e_aB$, $P_a=e_aP$. Identify the lattices $P_i$ with their images in $B\otimes\mathbf Q_p$. For the ordinary units put $D_{j,m}=e_j(U_{F_m}/N_{M_m/F_m}U_{M_m})$. For every large $m$ there is an exact sequence
$$
 0\longrightarrow e_a(B^C/fA)\longrightarrow
     D_{j,m}\otimes\beta^{-1}\longrightarrow
     \frac{P_{a+1}\cap(tB_a\otimes\mathbf Q_p)}{tP_a}
       \longrightarrow0.                                        \tag{7}
$$
In particular each size is eventually constant, including in weight one. Under the next downward norm the map on the left is the identity and the map on the last group is multiplication by $p$, which is zero there. The norm image from one step above is therefore precisely the fixed left term. At a good weight of R2299 the right term must be zero by surjectivity in R2310.

To verify the formula, the cyclic ambiguous ideal sequence identifies $D_{j,m}\otimes\beta^{-1}$ with the degree-$a$ part of the invariant ordinary class group of $M_m$ modulo extended classes of $F_m$. Every base unit is a local norm since $M_m/F_m$ is unramified and hence is an element norm by the cyclic Hasse norm theorem. The inverse twist comes from the $p$-th power of a lift of $\sigma$ in cyclic $H^2$. This comparison is natural for downward norms on the fields and ideals; see [R2256](../notes/2026-12-12-a-forced-cubic-class-above-a-vanishing-cubic-block-and-its-single-elliptic-unit.md) and [R2310](../notes/2026-12-12-a-uniform-bound-for-unit-norm-indices-in-all-bounded-degree-unramified-extensions-of-the-cm-tower.md).

Under (6) an invariant is represented by $b\in B_a$ with $tb=p^h y$ for unique $y\in P_{a+1}$. Send it to $y$ modulo $tP_a$. This is independent of the representative and vanishes on $fA_a$. Its image is the indicated lattice quotient for all large $h$: $tB_a$ is a lattice in its own rational span modulo finite torsion, so for every $y$ in the intersection a uniform sufficiently large $p^h$ makes $p^hy$ an actual element of $tB_a$. To see this also before discarding torsion in $B$, first multiply into the lattice image and then multiply by the exponent of the finite torsion. The kernel is
$$
             B_a^C/(fA_a+p^hP_a^C).
$$
Extension and norm compose in $B$ as the group norm of $C$, so $fA_a$ has finite index in $B_a^C$. The kernel consequently equals $e_a(B^C/fA)$ eventually. Reducing from $h+1$ to $h$ sends $y$ to $py$. Both outside groups in (7) are killed by $p$ since the middle unit-norm quotient is. This proves (7) and all its norm assertions.

In the original weight $j=1$, $e_0A=0$: the finite ordinary $p$-class groups on the trivial tame component descend to the one-prime layers of $K$, whose maximal one-sided pro-$p$ extension is already $k_\infty$. Thus the stable term is contained in the $p$-torsion of $e_0B=X_{\rm ur}(J_\infty)$; here and for ordinary modules prime-to-$p$ local descent applies as before. The last term in (7) has generator rank at most $\operatorname{rank}_{\mathbf Z_p}e_0B$, by rational injectivity of $t$ on the nontrivial $C$-part of this component and full lattice index. Hence
$$
              \dim_{\mathbf F_p}D_{1,m}\le d_p X_{\rm ur}(J_\infty)
                          \le d-1\qquad(m\ \text{large}).         \tag{8}
$$
This upper bound uses the ordinary module over the non-Galois marked field, in addition to the finite-field bound (1) for the original corank. A uniform small value of the finite invariant in (1) at infinitely many study primes remains to be established.
