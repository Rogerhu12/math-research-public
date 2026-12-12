# R2330 — An integral conductor bound for ray capitulation in high-order marked fields and descent to the pure root field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-integral-conductor-bound-for-ray-capitulation-in-high-order-marked-fields-and-descent-to-the-pure-root-field.md)。以下保留全部证明正文。

# An integral conductor bound for ray capitulation in high-order marked fields and descent to the pure root field

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and fix a sufficiently large prime $p$ splitting completely in $K(E[20])$. Fix $\mathfrak p\mid p$, its CM uniformizer $\pi$, the division character $\psi$ and $\beta=\psi\bmod p$. Set $F_m=K(E[\pi^m])$, $F=F_1$, $F_\infty=\bigcup F_m$, $\Delta=\operatorname{Gal}(F/K)$ and $\Gamma=\operatorname{Gal}(F_\infty/F)$. Let $x$ be a primitive integral strict class in the $\psi$ slot with nonzero residual mark. Such a point direction is available by R2314. Choose a cocycle and a compatible splitting of the scalar groups by conjugating the tame complement to the scalar subgroup of the affine representation. The image over $F_\infty$ is all of $\mathbf Z_p$: its residual image is nonzero there, since the nontrivial tame character on the residual translations is absent from the abelian scalar tower. A closed subgroup of $\mathbf Z_p$ with full residual image is the whole group. The full image over $K$ is therefore the affine group of the division line.

For $1\le k\le m$ let $L_{m,k}$ be the field over $F_m$ of the mark of order $p^k$. It is a cyclic translation extension of order $p^k$, everywhere unramified and split above $p$ and the old places by strictness. Put $L_{m,0}=F_m$. At fixed $k$ one has $L_{m,k}=L_{k,k}F_m$. At fixed $m$ use the compatible generator $\sigma$ of the translations projecting to $1$ in each $\mathbf Z/p^k$, after a basis choice. Write $S$ for either the places above $\mathfrak p$ or all places above both primes of $K$ over $p$. Use the one-sided or full ray group $X_S$ and the actual completed unit kernel $D_S$ of [R2326](../notes/2026-12-12-exact-ray-capitulation-of-the-reflected-selmer-classes-and-its-stabilization-through-the-wild-tower.md). Put
$$
 D_{m,k}=D_S(L_{m,k}),\qquad
 P_{m,k}=D_{m,k}/D_{m,k-1},\qquad t=e_1(\sigma-1),\qquad
 b_{m,k}=\dim_{\mathbf F_p} e_2(P_{m,k}/tP_{m,k}).
$$
Here $e_j$ is the integral tame projector for the Teichmüller lift of $\beta^j$ and the group-ring action on $t$ is by conjugation. The integer $b_{m,k}$ is computed on the actual primitive quotient lattice, before reduction.

**Theorem.** Write $q=p^m$ and $K_m=\ker(X_S(F_m)\to X_S(L_{m,m}))$. If the Smith exponents of $e_1K_m$ are $\nu_1\ge\nu_2\ge\cdots$, padded with zeros, then for every $h\ge1$
$$
              \sum_{i=1}^h\nu_i\ \le\ \sum_{k=1}^m\min(h,b_{m,k}).        \tag{1}
$$
The total length at this weight is exactly $\sum_k b_{m,k}$. If $h$ independent order-$q$ classes generate $(\mathbf Z/q)^h$ in $e_1 X_S(F_m)[q]$, their images upstairs consequently have length at least
$$
                           \sum_{k=1}^m(h-b_{m,k})_+.                    \tag{2}
$$
This applies to the ray root ideals of the true integral reflected Selmer lattice by R2326, keeping usual classes for one-sided $S$ and strict classes for both places. Thus full capitulation of such a free rank-$h$ group requires at least $h$ weight-two primitive defect directions at *every* translation order $p^k$. In a single cyclic direction the surviving order is at least $p$ to the number of primitive orders whose $b_{m,k}$ is zero.

There is a uniform bound on the base precision needed for these inputs. Let $G$ be the maximal pro-$p$ Galois group over $F_\infty$ unramified outside $\mathfrak p$, let $d$ be its finite free rank as in [R2314](../notes/2026-12-12-a-degree-p-one-sided-ray-bound-for-the-original-corank-and-the-stable-and-transient-unit-norm-groups.md), and choose $a\ge0$ so that $\gamma^{p^a}$ acts trivially on $G^{\rm ab}/p$ for a generator $\gamma$ of $\Gamma$. Then
$$
     b_{m,k}=b_{k+a+1,k}=:\bar b_k \quad(m\ge k+a+1),\qquad
     0\le b_{m,k}\le d-1.                                               \tag{3}
$$
In fact the entire integral $D_{m,k}$ has stabilized by that base precision. In (2) all except the last at most $a+1$ terms can thus be replaced by a single sequence of fixed arithmetic inputs $\bar b_k$ independent of $m$. Unboundedly many missing primitive orders in that sequence force unbounded surviving order for every integral primitive class. Positive lower mean for $(h-\bar b_k)_+$ forces linear surviving length.

Finally set $L=L_{m,m}$, $J'=L^\Delta$ and $J_0=L^{\Delta_m}$, for the full affine scalar complement $\Delta_m=\operatorname{Gal}(F_m/K)$. Thus $[J_0:K]=q$, $k_m=F_m^\Delta$, and $J'=J_0 k_m$. For a true $\psi\bmod q$ eigenclass $u\in V_{S,m}(F_m)$, its ray root ideal capitulates in $L$ if and only if there exists $a_0\in V_{S,m}(J_0)$ satisfying both of the following conditions:
$$
 (\sigma-1)\operatorname{res}_{L/J_0}a_0=\operatorname{res}_{L/F_m}u,
 \qquad j_{J'/J_0}\kappa_S(a_0)=0 .                                    \tag{4}
$$
Whenever it exists $a_0$ is unique, and its pullback to $J'$ is the reduction of a genuine integral defect unit in $D_S(J')$. The group $V_{S,m}$ denotes everywhere virtual $q$-units locally $q$th powers above $S$. The second test in (4) retains the possible obstruction from the wild degree $p^{m-1}$ scalar subgroup. The earlier three-conjugate reconstruction in [R2247](../notes/2026-12-12-three-conjugate-values-in-one-division-point-field-recover-every-truncated-usual-primary-group.md) uses the generally non-strict opposite mark of a fixed point and both local unit values. Here the translating mark is strict at every depth, the primary input is a ray *capitulation*, and $J_0$ is its pure degree-$q$ field.

## The integral translation filtration

Put $C=\langle\sigma\rangle$ of order $q$ in $L/F_m$, $D=D_{m,m}$ and $T=\sigma-1$. No completion over $S$ used here contains $\mu_p$. The fields over $F_m$ split there, and the connected division field has a tame part distinct from $\mathbf Q_p(\mu_p)$ by non-anomalous ordinary reduction. There is also no global $\mu_p$. The local-root exact sequence of R2326 at exponent $q$ is
$$
       0\to D_S(A)/q\to V_{S,m}(A)\xrightarrow{\kappa_S}X_S(A)[q]\to0 .
$$
One has $D_{m,0}=0$ by Baker–Brumer in the abelian division field. Kummer inflation-restriction, unramified valuations and splitting at $S$ give $V_{S,m}(F_m)=V_{S,m}(L)^C$. Norm after extension is multiplication by $q$. Consequently $K_m=(D/q)^C$. Also $D^C=0$ and the cyclic norm $N_C$ annihilates $D$.

One has $t=T$ modulo $T^2$ over $\mathbf Z_p[C]$, because tame conjugation acts through its Teichmüller value on $(T)/(T^2)\simeq\mathbf Z/q$. Thus $t=Tv$ for a group-ring unit $v$. The map
$$
 (D/q)^C\longrightarrow (D/tD)\otimes \mathbf Z_p(\widetilde\beta^{-1}),
            \qquad z\bmod q\longmapsto tz/q\bmod tD
$$
is an isomorphism of $\Delta$-modules, where $\mathbf Z_p(\widetilde\beta^{-1})$ denotes the rank-one $\mathbf Z_p$-lattice with the indicated character. Indeed $t$ is injective on $D$, and $qD\subset tD$ since $N_C=0$ and $N_C-q$ is divisible by $T$. These two facts give well-definedness, injectivity and surjectivity. Multiplication by $t$ raises tame weight by one. In particular $e_1K_m$ identifies, up to the character shift, with $e_2(D/tD)$ at the full exponent $q$.

The sublattices $D_{m,k}=D^{\langle\sigma^{p^k}\rangle}$ are saturated, by flat base change for unit invariants and injectivity of the local maps. The quotient $P_{m,k}$ is finite free over $\mathbf Z_p[\zeta_{p^k}]$ with $\sigma$ acting as $\zeta_{p^k}$. In fact the relative norm $\Phi_{p^k}(\sigma)$ sends $D_{m,k}$ into $D_{m,k-1}$; the quotient is torsion free over $\mathbf Z_p$ and its rational representation is entirely of conductor $p^k$. The image of $t$ is a uniformizer on this quotient. Since $t$ is injective on each $P_{m,k}$, passage to $t$-cokernels along the filtration stays exact. Consequently $e_2(D/tD)$ is successively extended from *elementary* groups of dimensions $b_{m,1},\ldots,b_{m,m}$. This argument preserves arbitrary integral extensions between the conductor pieces.

Let $B$ be any subgroup with at most $h$ generators. Each induced successive quotient of $B$ embeds in the corresponding elementary group and has at most $h$ generators: it is a quotient of a subgroup of the finite abelian group $B$. Its length is at most $\min(h,b_{m,k})$. The maximum length of such a subgroup is the sum of the first $h$ Smith exponents. This proves (1), including the exact total length by the full filtration. Applying (1) to the intersection with a free rank-$h$ input proves (2). For actual integral Selmer classes choose a primitive rank-$h$ sublattice with independent reductions. Global coefficient reduction, restriction to $F_m$, contraction and the ray map are all injective at the indicated precision, as in the final section of R2326.

## A uniform lag for stabilization of the primitive inputs

Put $H_k=\ker(x:G\to\mathbf Z/p^k)$, using the restriction and a basis of $T$. Then $H_k$ is the maximal one-sided group over $L_{\infty,k}=F_\infty L_{k,k}$ as in the finite-index subgroup argument of R2314. Choose a lift of $\gamma$ to the ambient one-sided extension whose affine image has translation zero. Such a lift exists by the full translation image; it acts on the marked quotient through its scalar. Its action on the abelianization of $H_k$ agrees on $\Gamma_m=\langle\gamma^{p^{m-1}}\rangle$, $m\ge k$, with the descent from $L_{\infty,k}$ to $L_{m,k}$. Changing the lift inside $H_k$ has no effect on that abelianization.

Over $k_0=\mathbf F_p$ write $R_k=k_0[C_{p^k}]=k_0[T]/T^{p^k}$ and $\Lambda_G=k_0[[G]]$. The free pro-$p$ augmentation resolution and Shapiro give
$$
 0\to H_k^{\rm ab}/p\longrightarrow
     A_k=R_k\otimes_{\Lambda_G}I_G
    \longrightarrow R_k\longrightarrow k_0\to0 .
$$
The $R_k$-module $A_k$ is free of rank $d$, $A_k/TA_k=G^{\rm ab}/p$, and the sequence is equivariant for the chosen lift. Its action is semilinear for $\sigma\mapsto\sigma^{\psi(\gamma)}$. Since $\psi(\gamma)\equiv1\bmod p$, it is the identity on each $T^jR_k/T^{j+1}R_k$. By the choice of $a$, the $k_0$-linear operator $B=\gamma^{p^a}-1$ on $A_k$ sends $T^jA_k$ into $T^{j+1}A_k$ for every $j$. In characteristic $p$,
$$
                    \gamma^{p^{a+k}}-1=B^{p^k}=0
                  \quad\hbox{on } A_k .
$$
Hence $\gamma^{p^{a+k}}$ is the identity modulo $p$ on the whole free integral lattice $H_k^{\rm ab}$. Any root-of-unity eigenvalue $\xi$ of $\gamma$ there satisfies $\xi^{p^{a+k}}=1$: the difference $\xi^{p^{a+k}}-1$ has valuation at least one, impossible for a nontrivial root of unity of $p$-power order at odd $p$. The reduction-unipotent action also excludes a prime-to-$p$ root part. In characteristic zero the polynomials $X^{p^r}-1$ have simple roots. Thus the rational fixed-space dimensions of $\gamma^{p^{m-1}}$ on this lattice stabilize for $m\ge k+a+1$, even in the presence of Jordan blocks.

For $S=\{\mathfrak p\}$ the one-sided ray rank of $L_{m,k}$ is $1+\operatorname{rank}D_{m,k}$ by the idèle ranks. It is also one plus the rational $\Gamma_m$-coinvariant dimension of $H_k^{\rm ab}$, by the homology sequence with quotient $\Gamma_m\simeq\mathbf Z_p$ of cohomological dimension one. This coinvariant dimension is the fixed-space dimension just computed. Extension on the global unit lattices is saturated, since Kummer restriction modulo $p$ is injective throughout the tower. Local inclusion on completed units is injective as well. Thus equality of defect ranks implies equality of the integral defect lattices under extension. The other $p$-place imposes a further kernel on the same stabilized lattice. Its local inclusion is injective, so this kernel stabilizes at the same bound. This proves the stabilization in (3) for both $D_{m,k}$ and $D_{m,k-1}$ and hence for their indicated primitive quotient.

For the size bound in (3) keep $S=\{\mathfrak p\}$ first. Over $\mathbf Q_p$ the local units over this place form $[F_m:K]$ regular representations of $C_{p^k}$ by complete splitting, and the global units have the same representation with one trivial summand removed by Dirichlet's theorem. The ordinary class group is finite, so the rational ray sequence gives $[X_S(L_{m,k})]=[\mathbf Q_p]+[D_{m,k}]$ as rational translation representations. On the other hand, the ray quotient by the contribution from $(H_k^{\rm ab})_{\Gamma_m}$ is one trivial summand; $\Gamma_m$ commutes with the translation group on this homology. The rational $C_{p^k}$-representation $H_k^{\rm ab}\otimes\mathbf Q_p$ is one trivial summand together with $d-1$ regular representations. Indeed over $\mathbf Z_p$ the same free augmentation resolution gives a free group-ring module of rank $d$ mapping onto the augmentation ideal, and after tensoring with $\mathbf Q_p$ that exact sequence splits. Thus the $\mathbf Q_p(\zeta_{p^k})$-multiplicity of $P_{m,k}$ is at most $d-1$. Its reduction modulo $t$ has dimension this multiplicity, and taking $e_2$ can only decrease it. For the two-sided defect the rational primitive component is a subspace of the one-sided component. The claims following (3) now follow from (2), discarding at most $a+1$ of the summands.

## Descent of the extra difference to the degree-$q$ field

It is useful to keep the full wild scalar action in this step. In $\mathbf Z_p[C]$ the cyclic norm is
$$
                  N(T)=\frac{(1+T)^q-1}{T}.
$$
For $z\bmod q\in(D/q)^C$ write $Tz=q c$ in $D$. Since $N(T)=0$ on $D$ and $T$ is injective there,
$$
                      z=-\frac{N(T)-q}{T}\,c.
$$
The constant coefficient in the polynomial on the right is, up to sign, $\binom q2$, divisible by $q$ for odd $p$. Thus $(D/q)^C\subseteq T(D/q)=t(D/q)$. If $z=\operatorname{res}u$ has true weight $\psi\bmod q$, project a $t$-preimage to tame weight zero to get $v\in e_0(D/q)=D_S(J')/q$ with $tv=z$ and $t^2v=0$. On $\ker T^2$ one has $t=T$, so $Tv=z$. R2326 gives the integral lift in $D_S(J')$, with no invariance assumed for this lift under the wild scalars.

We use $V_{\{\mathfrak p\},m}(k_m)=0$. The maximal pro-$p$ extension of $K$ unramified outside $\mathfrak p$ is its unique one-sided $\mathbf Z_p$-extension: by the rank-one global ray computation its generator rank is one, and it has this infinite quotient. This is the base calculation in R2314. The same maximal extension over its layer $k_m$ has procyclic group, since a finite Galois $p$-extension over that layer has a $p$-group normal closure over $K$ with the same allowed ramification. Also $D_{\{\mathfrak p\}}(k_m)=0$ by abelianity over $K$. The local-root exact sequence now proves the vanishing. It holds for both-place $S$ by inclusion.

For a wild scalar $\delta\in\Delta_m$ write $a=\psi(\delta)\bmod q$. On $\ker T^2$ the conjugated difference $\delta T\delta^{-1}$ is $aT$, because $\sigma^a-1\equiv aT\bmod T^2$. Since $\delta z=a z$, this gives $T\delta v=z$. Thus $\delta v-v$ is $C$-invariant and tame invariant; the tame and wild scalars in the complement commute. Its class is still everywhere virtual and locally a $q$th power at $S$. Descent through $L/F_m$ uses unramified valuations and split local places; subsequent descent through $F_m/k_m$ uses prime-to-$p$ degree. It therefore lies in the zero space $V_{S,m}(k_m)$. We have proved wild invariance of $v$ as a Kummer class.

Now descend through $L/J_0$. Global Kummer inflation-restriction gives descent of the invariant class even for the full wild complement, since $\mu_q(L)=1$. At each place over $S$ local Kummer restriction is injective by the same absence of roots of unity in the completions. Outside $S$ the ramification indices are prime to $p$: the marked extension is unramified and the division tower is unramified outside the connected place apart from the fixed tame bad inertia. Consequently the descended class $a_0$ is everywhere virtual and locally a $q$th power at $S$. Its extension to $J'$ is the class of $v$ in $D_S(J')/q$, so its ray root ideal vanishes there. This proves the necessity in (4).

Conversely let $a_0$ satisfy (4). Its extension to $J'$ is represented by $D_S(J')/q$ by the local-root sequence. After restriction to $L$, its $T$-difference belongs to $D/q$. By (4) this is the restriction of $u$, proving ray capitulation. Finally two possible $a_0$ with the same first difference differ after restriction by a $C$-invariant, tame-invariant class, which descends to $V_{S,m}(k_m)=0$. Restriction from $J_0$ to $L$ is injective. This proves uniqueness.

The conductor counts in (1)–(3) concern genuine regulator lattices. We do not know that sufficiently many $\bar b_k$ are deficient, nor an upper bound on the surviving ray classes that would force the usual divisible corank to vanish at infinitely many primes.
