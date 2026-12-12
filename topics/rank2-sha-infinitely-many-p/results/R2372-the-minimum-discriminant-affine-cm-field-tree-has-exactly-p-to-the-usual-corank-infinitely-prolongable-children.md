# R2372 — The minimum-discriminant affine CM field tree has exactly $p$ to the usual corank infinitely prolongable children

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-minimum-discriminant-affine-cm-field-tree-has-exactly-p-to-the-usual-corank-infinitely-prolongable-children.md)。以下保留全部证明正文。

# The minimum-discriminant affine CM field tree has exactly $p$ to the usual corank infinitely prolongable children

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large good split prime in the setup of [R2364](../notes/2026-12-12-a-controlled-local-period-at-the-study-prime-removes-one-moving-point-mark-and-the-entire-ray-modulus.md). Write $R_m=\mathbf Z/p^m$, $F_m=K(E[\pi^m])$, and identify $\operatorname{Gal}(F_m/K)$ with $R_m^\times$ by the connected character $\psi_m$. Let $s$ be the corank of the usual $\Sha(E/\mathbf Q)[p^\infty]$. We count finite fields up to isomorphism over $K$. For an extension above a prescribed parent the isomorphisms respect the parent.

Consider *all* degree-$p^m$ fields $T/K$ whose normal closure $J/K$ has cyclic derived group $V\simeq R_m$, with fixed field $F_m$, and where conjugation by $\operatorname{Gal}(F_m/K)$ acts on $V$ by $\psi_m$. This conjugation character is intrinsic since $\operatorname{Aut}(V)$ is abelian. Then
$$
               \mathfrak d_m:=\prod_{j=1}^{m}\mathfrak d(F_j/K)
                               \quad\text{divides}\quad\mathfrak d(T/K).    \tag{1}
$$
Equality holds if and only if $J/F_m$ is everywhere unramified. There are fields attaining equality at every level. At the chosen prime
$$
           v_{\pi}\mathfrak d_m=m p^m-\frac{2(p^m-1)}{p-1}.               \tag{2}
$$
The fields at equality form a tree, by taking the unique intermediate field of each degree $p^j$ for $j<m$. Let $T_m^0$ be the compatible path provided by the old strict Mordell–Weil line from R2364. Put
$$
       C\simeq\mathbf Z_p^{\,1+s}\oplus\bigoplus_{j=1}^{h}\mathbf Z/p^{f_j}
$$
for the ordinary scalar class module of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md) and [R2232](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md). These $f_j$ refer to $C$, and can include finite strict localization effects.

For every $m\ge1$ and $c\ge1$, the number of degree-$p^{m+1}$ children of $T_m^0$ which admit at least one minimum-discriminant descendant at level $m+c$ is exactly
$$
                         p^{s+\#\{j:f_j\ge c\}} .                       \tag{3}
$$
The degree-$p^{m+1}$ children admitting a compatible infinite tower of such descendants number exactly $p^s$. The same two counts hold for every parent on an infinite path. Thus if $s=0$ there is exactly one infinite path in the tree and eventually every old parent has just one child surviving a further prescribed number of levels. If $s\ge2$, every parent on an infinite path has at least $p^2$ other-level choices counted including continuation of the path, even if one asks for infinite prolongation. These statements sharpen the finite-level existence and multiplicity lower bounds of [R2368](../notes/2026-12-12-one-small-height-division-point-marks-every-study-prime-and-the-affine-fields-have-an-exact-common-discriminant.md) into a count over all fields with the specified conjugation character and minimum discriminant.

## Discriminant minimality for the full affine class

The extension by $R_m$ of the division group splits and its complements are conjugate: positive-degree cohomology of $R_m^\times$ with coefficients $R_m(\psi_m)$ vanishes by the central element $-1$. The subgroup fixing $T$ intersects $V$ trivially, since any nonzero subgroup of the cyclic $V$ is characteristic in it, normal in the full group and would lie in the core. Its order is the order of $R_m^\times$, so it is a complement. Hence the permutation action of the normal closure is the full affine action on $R_m$. It is the action of a cocycle $b$ with linear part $\psi_m$, defined up to a coboundary and a unit rescaling.

A permutation $x\mapsto ax+b$ of $R_m$ fixes either zero points or $\#\ker(a-1)$ points. It fixes the latter number precisely if $b\in(a-1)R_m$. The character of the affine permutation representation is consequently bounded above, element by element, by that of the linear permutation representation on the same set. Averaging on local inertia and its higher ramification groups shows that the codimensions of invariants for the affine action are each at least those for the linear action. The Artin conductor formula, applied in a common local Galois quotient, gives the discriminant divisibility (1). Indeed the orbits of the linear action are zero and the elements of each exact order $p^j$, giving precisely $K$ and $F_j$.

If the discriminants are equal, all the nonnegative differences at degree-zero inertia vanish at every place. An inertia element acting trivially linearly must therefore have trivial translation. This says exactly that inertia in $J/F_m$ is trivial. For the converse let $I$ be an inertia group and assume that $b$ is zero on the kernel in $I$ of the linear action. Its restriction is inflated from a cocycle of a cyclic subgroup $H\subset R_m^\times$. In fact $H^1(H,R_m)=0$. If $H$ contains a scalar nontrivial modulo $p$, use that scalar. Otherwise a nontrivial $H$ is generated by $u=1+p^a v$, $p\nmid v$, of order $p^{m-a}$. Its norm sum has valuation $m-a$ by the binomial formula or the odd-prime lifting-the-exponent identity. The kernel of the norm on $R_m$ is $p^aR_m=(u-1)R_m$, proving the assertion; the trivial subgroup is immediate. Thus $b$ is a coboundary on all of $I$. The affine and linear actions are conjugate there, and all conductors coincide. There are no real places of $K$.

At $\pi$ the degree-$\varphi(p^j)$ field $F_j$ is the full height-one Lubin–Tate extension of that level, with no unramified factor. Its tame and wild characters are the characters on $(\mathbf Z/p^j)^\times$, with conductor given by the least level through which they factor. Their conductor exponents sum to $j\varphi(p^j)-p^{j-1}$; for instance this follows by summing the number of characters not factoring through level $i$ for $0\le i<j$, with level zero trivial. Summing in $j$ gives (2). Nontrivial unramified twists of the local CM character do not alter these conductor exponents since its inertia is the stated full unit quotient.

## The field tree in ordinary ideal classes

Denote by $B_m=C/p^mC$ the ordinary scalar quotient of $\mathrm{Cl}(F_m)$ with the natural $R_m^\times$-action. The description of $C$ and its rank are the earlier ordinary-class results R2152 and R2232. By unramified class field theory, a cyclic quotient of order $p^m$ of $B_m$ gives an abelian unramified extension of $F_m$ normal over $K$, with prescribed scalar action. The pure translation subgroup is the derived subgroup since a lift of $-1$ acts on it by $-1$. The preceding complement argument produces exactly one isomorphism class of degree-$p^m$ fields from each such cyclic quotient. Conversely minimum discriminant gives the unramified cyclic extension and the scalar quotient by (1). Thus the nodes are exactly
$$
                \operatorname{Sur}(C,R_m)/R_m^\times.                  \tag{4}
$$
Two distinct kernels give distinct normal closures, hence different $K$-isomorphism classes.

The degree-$p^j$ subfield above $K$ inside one affine point field is unique for $j\le m$. Indeed subgroups containing its point stabilizer correspond to subgroups of the cyclic translation group, one for each size. On the $p^j$ points of the resulting quotient affine set the action is the naturally reduced affine action; its linear field is $F_j$, and the cocycle is the reduction of the one at level $m$. The inertia coboundaries descend, so the subfield also has minimum discriminant. On ordinary class characters the transition is the reduction in (4). One verification uses the ideal norm as reduction $C/p^{m+1}C\to C/p^mC$: the restriction of a descended Galois character to the upper division field evaluates on an upper ideal by its norm; the coefficient reduction of an upper character is precisely this restriction. Equivariance and descent are unique by the central-scalar lemma. The same transition follows by pairing ideal extension, which acts by multiplication by $p$ as in R2364. A node has no nontrivial $K$-automorphisms: its complement is self-normalizing since the translation fixed by every scalar is zero. The count (4) therefore handles isomorphism over the displayed parent as well. Counting literally embedded conjugate fields in a fixed algebraic closure would give a different count.

Write $t=1+s$ and put $v_m=tm+\sum_j\min(m,f_j)$, including $v_0=0$. The number of all nodes at level $m$ equals
$$
                          \frac{p^{v_m}-p^{v_{m-1}}}{\varphi(p^m)},       \tag{5}
$$
since the nonsurjective maps have image in $pR_m$. Finite torsion in $C$ can create terminal branches in (5).

The old strict point line corresponds to a primitive integral map $\lambda_0:C\to\mathbf Z_p$ by (5) of R2364 and the saturation of the old strict line in the compact Selmer lattice. Its reductions give $T_m^0$. An arbitrary parent on an infinite path likewise has a primitive integral map: choose representatives along the path compatibly by rescaling units at each level and pass to the inverse limit. Normalize a child over this parent so that its reduction is $\lambda_0\bmod p^m$. It then has the form
$$
                       \lambda_0+p^m\delta\bmod p^{m+1},
                \qquad \delta\in\operatorname{Hom}(C,\mathbf F_p).
$$
To survive to level $m+c$ with that parent, $\delta$ must be the reduction of a homomorphism $C\to R_c$. This is necessary after aligning representatives by units and subtracting $\lambda_0$ at level $m+c$; divisibility by $p^m$ then gives a map to $R_c$. Conversely any such lift added with the factor $p^m$ gives a primitive map to the required level. The space of possible $\delta$ has dimension $t+\#\{j:f_j\ge c\}$. The remaining changes of normalized representative at level $m+1$ translate $\delta$ by multiples of $\lambda_0\bmod p$, a nonzero line. This proves (3). For infinite prolongation the relevant $\delta$ come from $\operatorname{Hom}(C,\mathbf Z_p)$ and have dimension $t$ before that last quotient. This proves the infinite count, including existence of actual compatible extensions, rather than just an unrestricted level-by-level count.

By parity $s$ is even. For a given study prime, a strict upper bound below $p^2$ on the count in (3) for even one old parent and one $c$, or on its infinite count, implies finiteness of the whole original usual primary group. Conversely for a finite primary group sufficiently long finite prolongation produces just the old child. Proving such an upper bound for infinitely many different $p$ remains the horizontal problem.