# R2179 — An everywhere unramified cyclic extension killing the entire ordinary truncation over the middle field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-everywhere-unramified-cyclic-extension-killing-the-entire-ordinary-truncation-over-the-middle-field.md)。以下保留全部证明正文。

# An everywhere unramified cyclic extension killing the entire ordinary truncation over the middle field

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and take a sufficiently large split good prime $p$. Throughout, the Tate–Shafarevich groups use the ordinary, everywhere locally trivial condition. Put
$$
 n=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p],\qquad
 r=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty],
 \qquad P=p^m,\quad m\ge1 .
$$
Assume $n>0$. Let $e$ be either split idempotent of $\mathcal O_K\otimes\mathbf Z_p$. For any of the dihedral fields $F$ over $K$ below write $X_F=e\Sha(E/F)[p^\infty]$. Reflection interchanges the slots, so $X_F$ identifies, via restriction followed by projection, with the complete rational-reflection-field primary $\Sha(E/F^{\langle c\rangle})[p^\infty]$. In particular $n$ and $r$ measure one slot over $K$, or the whole original rational group. The complete groups over $K$, $D$ and $U$ below have the two corresponding slots.

**Theorem.** There is an anticyclotomic tower $K\subset D\subset U$ with $\operatorname{Gal}(U/K)=(\mathbf Z/P)^2$, both steps cyclic of degree $P$, $U/D$ unramified at every finite place, and every prime above $p$ split completely. The extension $U/K$ has exactly $n+2$ inert tame conductor primes; their supports can avoid any prescribed finite set. Over $D$ the completed point lattice equals the old one. If the positive lengths of the elementary divisors of $X_K/(X_K)_{\rm div}$ are $b_1,\dots,b_f$, where $f=n-r$, then
$$
 (X_D)_{\rm div}=\operatorname{res}(X_K)_{\rm div},\qquad
 X_D/(X_D)_{\rm div}\simeq\bigoplus_{\nu=1}^f\mathbf Z/p^{b_\nu+m},
 \qquad P X_D=\operatorname{res} X_K.                            \tag{1}
$$
Restriction $X_K\to X_D$ is injective. The subsequent *unramified* step satisfies the exact entire kernel assertion
$$
 e\ker\big(H^1(D,E)\longrightarrow H^1(U,E)\big)
    =\ker(X_D\longrightarrow X_U)
    =X_D[P]\simeq(\mathbf Z/P)^n .                               \tag{2}
$$
Here the whole relative Weil–Châtelet group is $p$-primary by transfer, so the displayed idempotent is defined on it. Over $D$ before projecting to a slot the right-hand side is $(\mathbf Z/P)^{2n}$. If $d=D^{\langle c\rangle}$ and $B=U^{\langle c\rangle}$, the corresponding entire relative Weil–Châtelet kernel for $B/d$ equals the entire usual $\Sha(E/d)[P]$ and has order $P^n$. The unramified assertion concerns the Galois extension $U/D$.

There is an injection $j_D:X_K\hookrightarrow X_U$ with
$$
 \operatorname{res}_{U/D}=j_D\,\operatorname{Tr}_{D/K},\qquad
 \operatorname{res}_{U/K}=j_D[P].                                \tag{3}
$$
It is an isomorphism on maximal divisible subgroups. On the full pair of slots over $K$ the resulting injection is isometric for the Cassels–Tate pairing, hence induces a nondegenerate orthogonal direct summand on the finite reduced groups. The same is true on rational reflection fields with their own canonical pairings.

## The diagonal field and both full trace varieties

Apply [R2176](../notes/2026-12-11-arbitrary-depth-simultaneous-capitulation-of-prescribed-original-classes-in-two-generator-tame-fields.md) to a basis of the complete mixed group $\Sha(E/\mathbf Q)[P]$, of generator number $s=n$. Use its square plane of common precision $P$, irrespective of the orders of the shorter factors. Write $G=\operatorname{Gal}(U/K)$. The $n+2$ conductor primes give $n+1$ inertia labels as primitive vectors of $G$, with different projective reductions; the extra color occurs twice. The $n+2$ residual finite evaluations are independent rows on the whole original Selmer space, in either slot over $K$. Choose a primitive $h\in G$ whose reduction avoids all the $n+1$ residue lines. This is possible because $n<p$ and the projective line has $p+1$ members. Put $J=\langle h\rangle$ and $D=U^J$.

Each inertia line in $G$ intersects $J$ trivially, because the two primitive generators are independent modulo $p$. Hence $U/D$ is everywhere unramified, and $D/K$ is totally ramified at all $n+2$ conductors. At the fixed bad places and above $p$ the entire plane is split over $K$. At every finite good place unramified in a cyclic step the local elliptic Weil–Châtelet restriction kernel is zero: the local norm on the point group of a good abelian variety in an unramified extension is surjective by good reduction and Lang's theorem, and local duality identifies the relative kernel with the dual norm quotient. Alternatively the unramified degree-$p$-power step at residue characteristic different from $p$ reduces by the uniquely divisible formal subgroup to Lang's theorem over the residue field. In particular the later step $U/D$ has zero relative local kernel everywhere.

Write $S_D=\operatorname{Res}_{D/K}E$, $H_D=\ker(\operatorname{Tr}:S_D\to E)$ and $H'_D=S_D/E$ for the diagonal embedding. First
$$
             \operatorname{Sel}_{p^\infty}(H_D/K)=
             \operatorname{Sel}_{p^\infty}(H'_D/K)=0 .             \tag{4}
$$
For completeness, in the ring $R=\mathbf Z_p[C_P]/(1+\cdots+\sigma^{P-1})$ with maximal ideal $(p,\sigma-1)$, the socle of the full discrete primary Selmer group for $H_D$ sits in old residual cohomology in each split slot. Indeed its coefficient socle is the constant $eE[p]$ tuple. All residual composition factors over $K$ are that nontrivial CM character, so kernels on cohomology can be taken on coefficients, first for $p$ and then for $\sigma-1$ on the finite module, as in the full trace proof of R2176. Outside the conductors all the old local conditions follow from good reduction, splitting over $p$, and splitting at the fixed bad places. At the conductors first allow the full local cohomology. Since the dual old ordinary Selmer group spans all $n+2$ finite local lines, local duality and reciprocity force the residual class to be unramified at all of them. The inertia-fixed points in the full discrete trace module at such a place are the constant $eE[P]$ tuples by total ramification. Their Frobenius acts as $-q\equiv1\bmod P$. For an unramified cocycle to become a local coboundary, therefore, its Frobenius value must vanish. The joint strict kernel of all $n+2$ rows is zero. Vanishing of the socle gives zero full discrete Selmer group, by Nakayama on its finitely generated dual. Over $K$ rotation is an actual endomorphism. The map $\sigma-1$ induces an isomorphism $H'_D\to H_D$: on the product of $P$ elliptic curves its kernel is exactly the constant diagonal and its image is the full connected trace kernel, also scheme-theoretically in characteristic zero. This proves (4). There is no $p$-primary torsion over $K$ in these varieties, by the same residual factors. In particular both the full $\Sha$ primary and the finite $p$-Selmer group vanish for $H'_D$.

The full character computation in R2176 gives no new rational point component in $D$, since no inertia label is annihilated by any nontrivial character through $G/J$. With no $p$-torsion over $D$ and saturation of the fixed lattice this gives $E(D)\otimes\mathbf Z_p=E(K)\otimes\mathbf Z_p$. By inflation-restriction the relative Weil–Châtelet kernel for $D/K$ is zero; the cyclic group acts trivially on the old free completion.

## Actual descent from the diagonal field

Using Shapiro on the usual conditions, any class of $\Sha(E/D)[p^\infty]$ maps to the ordinary primary of $H'_D/K$. By (4) the latter is zero, so the exact sequence $0\to E\to S_D\to H'_D\to0$ presents that class uniquely as $\operatorname{res} x$ for an original elliptic Weil–Châtelet class over $K$. We may take $x$ to be $p$-primary by torsion and primary decomposition. This descent allows tame local singularities for $x$.

At the finite residual level the genuine equality is
$$
 \operatorname{Sel}_p(E/D)=\operatorname{res}\operatorname{Sel}_p(E/K). \tag{5}
$$
Indeed $0\to E[p]\to S_D[p]\to H'_D[p]\to0$ is exact, and the induced residual cohomology map from the old group is injective since $H'_D(K)[p]=0$. The residual Selmer class over $D$ projects to the finite $p$-Selmer group of $H'_D/K$, which is zero by (4). Its unique old residual cohomology lift satisfies the old finite condition outside the conducting primes: its elliptic localization is zero after the local extension, whose Weil–Châtelet kernel is zero there, including the split places above $p$. Full relaxation of the conductors adds no residual classes by the surjectivity of all $n+2$ dual finite evaluations in each slot. This proves (5). Functorial Kummer and equality of point completions show that $\operatorname{res}$ identifies $X_K[p]$ with $X_D[p]$. In particular their common dimension in one slot is $n$.

The rational isogeny decomposition $S_D\sim E\times H'_D$, together with (4), gives equal primary coranks over $K$ and $D$. As restriction is injective, it identifies maximal divisible groups: its divisible image is contained in the target divisible subgroup of the same corank, hence is the whole subgroup. Restriction is also injective after taking quotients by divisible groups. By Cassels–Tate duality its adjoint trace is consequently surjective on the finite reduced groups. This uses both slots, interchanged by Rosati, and hence implies the statement in either slot. Trace contains $P X_K$ and is thus surjective on the divisible part too. It follows that $\operatorname{Tr}_{D/K}:X_D\to X_K$ is surjective. Since every $y\in X_D$ descends as a Weil–Châtelet class, it satisfies $\operatorname{res}\operatorname{Tr} y=Py$. This proves the last equality in (1). On reduced groups multiplication by $P$ therefore gives precisely the original list of elementary divisors. By (5) the new reduced group has exactly $n-r=f$ generators, equal to the number of positive original lengths. Therefore each old length increases by $m$ and no shorter new factor occurs. This gives (1); in particular every nonzero finite factor upstairs has length greater than $m$.

## Unramified capitulation and the normalized injection

The integral plane computation of R2176 yields $H^1(J,e(E(U)\otimes\mathbf Z_p))\simeq(\mathbf Z/P)^n$ for this transverse $J$. Indeed it projects isomorphically on each of the $n$ distinguished cyclic quotients, and the integral point lattice is old plus $n$ free full trace-zero lattices. Each contributes one $\mathbf Z/P$, and the old lattice has zero first cohomology. By inflation-restriction this is the entire one-slot relative Weil–Châtelet kernel from $D$ to $U$. It lies in $X_D$ because all the local relative kernels vanish. It is killed by $P$. By (1) the order of $X_D[P]$ is already $P^{r+f}=P^n$, proving (2). Every statement on kernels or multiplication passes to the rational reflection fields by quadratic transfer and interchange of slots. The full group over $K$ is the direct sum of the two slots.

The identity $\operatorname{res}\operatorname{Tr} y=Py$ and injectivity from $K$ to $D$ show that $\ker\operatorname{Tr}_{D/K}=X_D[P]$. This equals the later restriction kernel (2). The trace is surjective, so (3) defines $j_D$ uniquely, without a choice of section or of a division of a class. The injection on divisible parts is onto: all new primitive factors on $U$ in R2176 have finite primary, by residual vanishing, the perfect first lifting form at the exceptional angle, or the rank-one CM converse on distinguished angles. Thus $X_U$ has the same divisible corank as $X_K$.

Assemble the two maps $j_D$ on the full CM-field groups. For any $a,b$ on the original ordinary primary take $x,y$ over $D$ with traces $a,b$ respectively. Functoriality of the Cassels–Tate pairing on the entire primary gives
$$
 \langle j_D a,j_D b\rangle_U
   =\langle \operatorname{res}_{U/D}x,\operatorname{res}_{U/D}y\rangle_U
   =P\langle x,y\rangle_D
   =\langle x,\operatorname{res}_{D/K}\operatorname{Tr}_{D/K}y\rangle_D
   =\langle a,b\rangle_K .
$$
On finite reduced groups the original pairing is perfect, so its image is a nondegenerate direct summand with orthogonal complement. The map commutes with reflection and both pairings on restrictions from the rational reflection fields are multiplied by the same degree two, a unit at $p$. This verifies the isometry downstairs too. On one CM slot alone the natural perfect duality is with the opposite slot.

[R1640](../notes/2026-12-10-unbounded-length-lifts-of-the-elementary-sha-pencil-and-every-shift-of-the-original-primary.md) gives the finite-length shift in a different two-conductor cyclic construction. Here a diagonal field with vanishing full trace Selmer group is chosen *inside the same plane* as the prescribed simultaneous capitulations. This identifies its whole ordinary truncation with the local-trivial, unramified relative cohomology kernel and yields the polarized injection (3). The construction preserves the original unknown divisible corank $r$.
