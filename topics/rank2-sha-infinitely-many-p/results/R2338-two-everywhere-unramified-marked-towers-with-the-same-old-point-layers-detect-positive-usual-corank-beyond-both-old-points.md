# R2338 — Two everywhere unramified marked towers with the same old point layers detect positive usual corank beyond both old points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-everywhere-unramified-marked-towers-with-the-same-old-point-layers-detect-positive-usual-corank-beyond-both-old-points.md)。以下保留全部证明正文。

# Two everywhere unramified marked towers with the same old point layers detect positive usual corank beyond both old points

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$ and let $p$ be a sufficiently large prime splitting completely in $K(E[20])$. Choose the place $\mathfrak p$, the CM character $\psi$ on $T$, and the opposite CM line $T'$. Set $F_m=K(E[\pi^m])$, $F_\infty=\bigcup F_m$, $\Delta=\operatorname{Gal}(F_1/K)$, $\beta=\psi\bmod p$, $\Gamma=\operatorname{Gal}(F_\infty/F_1)=\langle\gamma\rangle$, and $u=\psi(\gamma)$. Put $S=\{\mathfrak p\}$, lifted to every field. Write $X_S(L)$ for its maximal abelian pro-$p$ ray group unramified outside $S$. The maps $j$ between such groups are extension of ray ideals with their local factors, or Artin transfer.

Write $\mathcal V$ for the integral usual Selmer lattice of $T'$, and $\mathcal M\subset\mathcal V$ for its old Mordell–Weil plane, taking a full integral point lattice there. Their ranks are $2+r_p$ and $2$, where $r_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$ is even at the study primes. Write $x$ for the primitive integral first-slot strict point mark supplied by [R2314](../notes/2026-12-12-a-degree-p-one-sided-ray-bound-for-the-original-corank-and-the-stable-and-transient-unit-norm-groups.md). Choose a division basis in both constructions. For $k\le m$ let $c_{m,k}(y)\in X_S(F_m)[p^k]$ be the true one-sided ray root class of $y\in\mathcal V$, with its local roots at $\mathfrak p$, as in [R2326](../notes/2026-12-12-exact-ray-capitulation-of-the-reflected-selmer-classes-and-its-stabilization-through-the-wild-tower.md).

**Theorem.** Fix any number $b\ge1$ of old layers. There is a constant $a\ge0$ depending only on the original one-sided abelian tower at $p$. If $r_p>0$, two nested sequences of genuine cyclic extensions $L_{i,k}/F_{k+a}$ of degree $p^k$, for $k\ge b$, have the following properties.

* Both extensions are everywhere unramified. Every prime over $2,3,5,p$ splits completely.
* The first sequence is the actual integral strict point marking by $x$, at the indicated base levels. The restrictions of both markings through order $p^b$ coincide. Their higher layers come from fixed integral rows independent of $k$. No eigencharacter condition over $K$ is imposed on the second row.
* Let $j_k$ be the joint transfer to the product of the two one-sided ray groups. There exist a single $y\in\mathcal V$ and a constant $C$ such that the image of $j_k c_{k+a,k}(y)$ in the quotient by $j_k c_{k+a,k}(\mathcal M)$ has order at least $p^{k-C}$ for all $k>C$. The old subgroup here is the diagonal image of the two actual point classes under the same pair of transfers.
* If no initial marking is prescribed, one everywhere unramified cyclic sequence suffices for this conclusion, with the ordinary point images removed in its own ray group.

More generally one can choose a finite list of markings all sharing the specified initial $x$ layers, including $x$ itself, such that the length of the joint image modulo the two old point images is at least
$$
                         (r_p-1)_+\,k-O_{p,b}(1).                    \tag{1}
$$
The full list can be chosen from the original unramified abelian module without supplying a new Tate–Shafarevich class. Sublinear growth for this list suffices for finiteness of the whole usual primary group. We prove a lower bound and the resulting sufficiency criterion; an upper bound for infinitely many distinct $p$ is still required. R2326 handles fixed residual extensions, [R2330](../notes/2026-12-12-an-integral-conductor-bound-for-ray-capitulation-in-high-order-marked-fields-and-descent-to-the-pure-root-field.md) treats one fixed integral Selmer mark, and [R2334](../notes/2026-12-12-one-of-two-specified-genuine-selmer-ray-classes-survives-full-order-marking-at-every-split-study-prime.md) detects one of two specified old classes through a mixed height. The moving ordinary rows here can test new usual classes beyond the entire old plane even when the original Artin pairing has a Jordan radical.

## A ray coordinate on which every cyclic mark has a readout

Put $G=\mathscr G_S(F_\infty)$, the maximal one-sided pro-$p$ group, and $A=G^{\rm ab}$. By R2314, $G$ is free of finite rank and the maximal one-sided group over $F_m$ is $G\rtimes\Gamma_m$ with $\Gamma_m=\langle g_m\rangle$, $g_m=\gamma^{p^{m-1}}$. A lift of a generator specifies the splitting. On $A$ the action by conjugation is independent of that lift. One has $A^{g_m}=0$ for every $m$. Indeed the one-sided logarithmic defect of the abelian division field vanishes by Baker–Brumer as in R2326, so its abelian ray group has rank one. Abelianization of the indicated semidirect product identifies the kernel of its projection to $\Gamma_m$ with $A/(g_m-1)A$. This quotient is finite and $A$ is free over $\mathbf Z_p$. For $q=p^k$ there is consequently an equivariant isomorphism
$$
 \delta_{m,k}:(A/q)^{g_m}\xrightarrow{\ \sim\ }X_S(F_m)[q],
 \qquad \bar v\longmapsto (g_m-1)v/q\bmod (g_m-1)A.                 \tag{2}
$$
This is the kernel–cokernel sequence for $g_m-1$ and multiplication by $q$.

For an actual $y\in\mathcal V$, the inverse images of $c_{m,k}(y)$ in (2) are the reductions of a single integral vector
$$
            v(y)\in e_1 A[\gamma-u],\qquad
            v:\mathcal V\lhook\joinrel\longrightarrow e_1 A.       \tag{3}
$$
Here $e_1$ is the $\beta$-projector lifted by Teichmüller. At fixed $k$, increasing $m$ extends the true radical, with its compatible torsion generator and local roots. Extension on $A/(g_m-1)$ for one base step is multiplication by $1+g_m+\cdots+g_m^{p-1}$ into $A/(g_m^p-1)$. This follows directly from the transfer formula. Thus $\delta_{m,k}^{-1}$ leaves the same vector modulo $q$ when increasing the base level. For fixed sufficiently high $m$, reduction of the radical from $p^{k+1}$ to $p^k$ multiplies its ray root by $p$; formula (2) reduces the vector modulo $p^k$. These compatibilities prove existence and uniqueness of (3). Contraction with the division generator gives its displayed tame and wild characters. The finite radical restriction is injective on $H^1(K,T'/q)$ since $H^0(F_m,T'/q)=0$; on $F_m$ this coefficient is $\mu_q$, with no global $\mu_p$. The locally trivialized root map on virtual units in $F_m$ is injective by R2326 and the vanishing defect. In particular (3) is injective, also on reduction on the image of the integral Selmer lattice modulo $p$ by the saturated local conditions defining that lattice. Only rational injectivity is needed for (1).

Let $\ell:A\to\mathbf Z_p$ be a primitive linear row and suppose $g_m$ preserves $\ell\bmod q$. Set $H=\ker(\ell\bmod q:G\to\mathbf Z/q)$ and choose the cyclic extension $L/F_m$ defined by this row, sending the chosen lift of $g_m$ to zero. Write $D=H^{\rm ab}$, $V:A\to D$ for group transfer, and $i:D\to A$ for the map induced by inclusion. One has $iV=q$ and $i(D)=\ker(\ell\bmod q:A\to\mathbf Z/q)$. Transfer is $g_m$-equivariant. Abelianization of $H\rtimes\Gamma_m$ identifies $D/(g_m-1)D$ with the kernel of $X_S(L)\to\Gamma_m$. Indeed $L$ is inside the one-sided maximal pro-$p$ extension of $F_m$, and taking its open subgroup gives its maximal one-sided group. The transfer of an element in the old $A$-summand is induced by $V$, using coset representatives in $G$.

If $j_{L/F_m}\delta_{m,k}(\bar v)=0$, then
$$
                 (g_m-1)Vv/q=(g_m-1)d\quad\text{in }D
$$
for some $d\in D$. Hence $Vv-qd\in D^{g_m}$. Its image under $i$ belongs to $A^{g_m}=0$, so $qv=q i(d)$ and $v=i(d)$. In particular $\ell(v)=0\bmod q$. This proves the existence of the homomorphism on the **actual transfer image**
$$
  \rho_{\ell,m,k}:j_{L/F_m}X_S(F_m)[q]\longrightarrow\mathbf Z/q,\qquad
       \rho_{\ell,m,k}\big(j_{L/F_m}\delta_{m,k}(\bar v)\big)=\ell(v)\bmod q .
                                                                         \tag{4}
$$
The readout survives even if $m$ is far above $k$. In this range an evaluation restricted to characters of order $q$ downstairs can lose precision. No extension of (4) as an order-$q$ character of the whole target ray group is used.

There is a useful integral refinement. If $\ell$ has tame weight one and its $G$-restriction is primitive, (2)–(4) embed the entire weight-one capitulation kernel in $\ker(\ell:e_1 A/q\to\mathbf Z/q)$, a free $\mathbf Z/q$-module of rank $\operatorname{rank}_{\mathbf Z_p}e_1A-1$. Concretely use $\delta_{m,k}^{-1}$ for the embedding. The proof of the translation filtration in R2330 applies with $m$ fixed and arbitrary marking order $p^k\le p^m$ to an everywhere unramified split marking. Thus each of its one-sided weight-two primitive defect multiplicities is at most $\operatorname{rank} e_1A-1$: it is the dimension of an elementary subquotient of this finite abelian kernel. This improves the bound by $\operatorname{rank}A-1$ from the total free group. It does not require $e_1 A$ to be semisimple under $\Gamma$.

## The local submodule costs at most one true eigenvector

Let $I\subset A$ be the image of the entire local decomposition group over $F_\infty$ at the connected place, and $B=(e_1(A/I))/\mathrm{torsion}$. The place is unique in the scalar tower because its inertia gives the full group $\Delta\times\Gamma$. Conjugates of its decomposition group have identical image in $A$ over $F_\infty$. The crucial bound is
$$
 \dim_{\mathbf Q_p}
 \ker\big((e_1 A\otimes\mathbf Q_p)[\gamma-u]\to B\otimes\mathbf Q_p\big)
 \le1.                                                               \tag{5}
$$
Here is a local proof including cyclicity. Put $F_{1,w}$ for the completion at $\mathfrak p$. It has degree $p-1$ over $\mathbf Q_p$ and no $\mu_p$, by the ordinary nonanomalous hypothesis as in R2326. Its maximal pro-$p$ Galois group $P$ is free of rank $p$: local duality gives $H^2(P,\mathbf F_p)=0$ by inflation into absolute local cohomology, and the generator rank follows from local class field theory. Inflation in degree two is injective for the maximal pro-$p$ quotient since a nonzero invariant mod-$p$ character on its kernel would give a larger pro-$p$ quotient. Put $N=\ker(P\to\Gamma)$. Its abelianization is a free module of rank $p-1$ over $\Lambda=\mathbf Z_p[[\Gamma]]$. Indeed choose a free basis with one generator mapping to $\gamma$ and the rest to zero in additive coordinates on $\Gamma$. The free augmentation resolution tensored with $\Lambda$ has boundary row $(\gamma-1,0,\ldots,0)$, whose kernel is $\Lambda^{p-1}$, identified with $N^{\rm ab}$ by Shapiro. The tame group commutes with $\Gamma$ and acts on this module. Its $\Gamma$-coinvariants are $\ker(P^{\rm ab}\to\Gamma)$ by the homology sequence. The weight-one component of that kernel has $\mathbf Z_p$-rank one: local units rationally afford the regular representation of $\Delta$ by the logarithm and the normal basis theorem, and the valuation and the target $\Gamma$ are trivial tame representations. There is no local $p$-torsion. The summand $e_1N^{\rm ab}$ of the free $\Lambda$-module is projective, hence free since $\Lambda$ is local. Its rank is one by these coinvariants.

The image of $N^{\rm ab}$ in $A$ is $I$ by the local decomposition map and the compatible scalar tower. In particular $e_1I$ is cyclic over $\Lambda$. It is finite free over $\mathbf Z_p$ as a submodule of $A$. The operator $\gamma$ on $e_1I\otimes\mathbf Q_p$ has a cyclic vector: all power series in $\gamma-1$ applied to a generator lie in the finite-dimensional, closed span of its polynomial translates. A cyclic linear operator has eigenspace dimension at most one at each eigenvalue. This proves (5), also when its eigenvalue has a higher Jordan block. In particular $v(\mathcal V)$ has image in $B$ of rank at least $1+r_p$. This local argument concerns the actual image of a decomposition group, independent of an assumption on one-sided regulators in the marked fields.

## Descending unramified marks at a uniform base level

All rows in the rest of the proof factor through $A\to B$. In particular $\ell(\delta v)=\widetilde\beta(\delta)\ell(v)$ for the tame scalar group. Take $a$ so that $\gamma^{p^a}$ acts trivially on $A/p$. Taking successive $p$th powers shows $g_{k+a}$ is the identity on $A/p^k$ for every $k$. Thus the same $a$ works for all rows. Choose the splitting of $\Gamma$ over $F_1$ by a lift in the decomposition group at $\mathfrak p$ which centralizes a chosen tame complement there. Such a lift exists: the local decomposition group maps onto the full scalar group. Conjugating the lift by adjustment in the local pro-$p$ kernel aligns the two tame complements by Schur–Zassenhaus, and normalizing the complement centralizes it because the scalar quotient is abelian. Its powers furnish compatible lifts of $g_m$.

For a primitive row $\ell$ on $B$, define $L_{\ell,k}$ over $F_{k+a}$ by $\ell\bmod p^k$ on $G$ and zero on this lift. The fields form a nested sequence since the lifts are powers and the rows agree on reduction. They have degree exactly $p^k$ over their stated bases. They split completely above $\mathfrak p$ since the entire decomposition group's kernel in $G$ maps into $I$ and the chosen scalar lift maps to zero. The one-sided construction is unramified everywhere else. The extensions are Galois over $F_{k+a}^\Delta$ with affine tame action. At each of the remaining places over $2,3,5,p$ the decomposition group of the scalar field contains an element of $\Delta$ with nontrivial residual character, by [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). Its lift conjugates the translation decomposition subgroup by that nontrivial scalar. This subgroup injects into the residue-field Galois group since the relative extension is unramified. All residue automorphisms commute, so the conjugation is also trivial. The difference of the two scalars is a unit, forcing the subgroup to be zero. This proves splitting at the remaining places.

The first-slot actual point row $x$ on $G$ is primitive, of tame weight one, and kills the connected local decomposition by strictness. It factors through $B$. At $F_m$ the original point mark reduced modulo $p^k$ kills the chosen lift of $g_m$: its connected local cocycle is a coboundary and $\psi(g_m)\equiv1\bmod p^k$. Thus the sequence associated to the row $x$ really is the original point sequence, after the base shift $m=k+a$.

## Removing the two old points

Let $\bar v$ denote (3) composed with projection to $B$. By (5)
$$
 \dim_{\mathbf Q_p}\big(\bar v(\mathcal V)_{\mathbf Q_p}/
                  \bar v(\mathcal M)_{\mathbf Q_p}\big)\ \ge\ r_p-1.     \tag{6}
$$
If $r_p>0$ then $r_p\ge2$. Pick $y\in\mathcal V$ outside the preimage of the old projected plane and a primitive integral functional $\lambda$ on $B$ vanishing on the old projected plane but nonzero on $\bar v(y)$. Such a row exists by linear algebra over $\mathbf Q_p$, scaling and dividing out its content. With the single marked extension for $\lambda$, (4) descends to the transferred image modulo both old images and reads $\lambda(\bar v(y))\bmod p^k$. The order of the image is at least $p^{k-v_p(\lambda(\bar v(y)))}$ for $k$ above this valuation.

For the prescribed initial point layers use the two rows $x$ and $x+p^b\lambda$. Both are primitive and congruent modulo $p^b$. Subtract the first readout in (4) from the second on the joint transfer image. On $y'$ this difference equals $p^b\lambda(\bar v(y'))\bmod p^k$. It annihilates both old points and gives the asserted order, with $C=b+v_p(\lambda(\bar v(y)))$.

Finally choose an integral basis $\lambda_1,\ldots,\lambda_s$ of $B^*$, and take the list consisting of $x$ and all $x+p^b\lambda_i$. The vector of differences on the joint transfer image is exactly $p^b\bar v(y')$ modulo $p^k$ in these coordinates. Project further to the free quotient of $B$ by the saturation of the old projected plane. All old images now vanish, and the integral image of $\mathcal V$ has rank at least $(r_p-1)_+$ by (6). The Smith normal form of this fixed lattice gives length at least $(r_p-1)_+ k-O_{p,b}(1)$ at every precision, proving (1). This proves detection without imposing a bound on those ray quotients. An unconditional bound strong enough to preclude this growth on infinitely many different primes remains open here.
