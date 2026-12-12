# R2310 — A uniform bound for unit norm indices in all bounded-degree unramified extensions of the CM tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-uniform-bound-for-unit-norm-indices-in-all-bounded-degree-unramified-extensions-of-the-cm-tower.md)。以下保留全部证明正文。

# A uniform bound for unit norm indices in all bounded-degree unramified extensions of the CM tower

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and let $p>3$ be a good split prime. Fix $\mathfrak p\mid p$, write $F_m=K(E[\pi^m])$ for $m\ge1$, and put $F_\infty=\bigcup_m F_m$. Use the ordinary Hilbert $p$-class field throughout. Write $U_L=\mathcal O_L^\times$ for genuine global units. Let $D\ge1$ be fixed. All constants here may depend on $p,D$.

**Theorem.** There is a constant $C(p,D)$ such that for every $m$ and every everywhere unramified Galois $p$-extension $Y/F_m$ with $[Y:F_m]\le D$,
$$
                         [U_{F_m}:N_{Y/F_m}U_Y]\le C(p,D).       \tag{1}
$$
This bounds the entire group of ordinary units modulo norms, including the growing-rank components. Also, from some level $M$ onward every such field is the base change of one in a single finite list over $F_M$.

Suppose now that $p$ is a study prime and that a tame weight $j$ has the full unit localization and norm control of R2299. This holds throughout its growing range at a relative-density-one set, and for every fixed $j\ge2$ at every sufficiently large study prime. Consider fields $Y$ stable over the tame scalar group, with its action induced on the base norm quotient. For a possibly larger single $M$ one has, for all $m\ge M$ and all these fields, the norm isomorphism
$$
 e_j(U_{F_m}/N_{Y/F_m}U_Y)\ \xrightarrow{\ \sim\ }\
 e_j(U_{F_M}/N_{Y_M/F_M}U_{Y_M}),\qquad Y=Y_MF_m.               \tag{2}
$$
It is possible to impose (2) simultaneously for all eligible tame weights at the fixed prime. In particular every unit in that component whose norm to the fixed old layer is trivial is a true $Y$-unit norm at level $m$. More generally exact membership is decided by its old norm. For an ordinary unit use its projection in the finite quotient; on completed unit lattices (2) is the same statement. No element norms of fractional elements are substituted for unit norms.

For elementary marked fields from the original strict classes, a rational statement below also cancels every new $\Gamma$-module summand, including nonsemisimple Jordan structures, when comparing two tame weights. Here $\Gamma=\operatorname{Gal}(F_\infty/F_1)$.

## The complete ordinary tower group

Write $\mathcal T$ for the maximal everywhere unramified pro-$p$ Galois group of $F_\infty$, and $X_\infty=\mathcal T^{\rm ab}$. The unique $\mathbf Z_p$-extension of $K$ unramified outside $\mathfrak p$, after composition with the abelian field $F_1$, is $F_\infty$. The split-prime $\mu=0$ theorem of Crișan and Müller gives finite generation over $\mathbf Z_p$ of the Galois group of the maximal abelian pro-$p$ extension of $F_\infty$ allowed to ramify at $\mathfrak p$. Its ordinary unramified quotient $X_\infty$ is therefore finitely generated over $\mathbf Z_p$. Thus
$$
                 d=d(\mathcal T)=\dim_{\mathbf F_p}X_\infty/pX_\infty
                             <\infty .                           \tag{3}
$$
See [Crișan and Müller, *The vanishing of the $\mu$-invariant for split prime $\mathbf Z_p$-extensions over imaginary quadratic fields*, Theorem 1](https://intlpress.com/site/pub/files/_fulltext/journals/ajm/2020/0024/0002/AJM-2020-0024-0002-a005.pdf).

The $\mathfrak p$-place is unique and totally ramified in $F_\infty/F_m$. Every finite unramified $p$-Galois extension of $F_m$ is therefore disjoint from $F_\infty$ over $F_m$. The same holds for its full ordinary Hilbert $p$-class field, which is still unramified over $F_m$ and Galois of $p$-power degree if the initial field was. Hence $\mathcal T$ has an open subgroup of index $[Y:F_m]$ whose abelianization maps onto $\mathrm{Cl}(Y)[p^\infty]$. The pro-$p$ Schreier generator inequality gives the uniform bound
$$
             d_p\mathrm{Cl}(Y)\le 1+Dd.                          \tag{4}
$$
One can use $1+[Y:F_m](d-1)$ whenever the field exists.

There are finitely many open normal subgroups of $\mathcal T$ of index at most $D$: the corresponding regular permutation representations are determined by the images of $d$ generators in finitely many symmetric groups. Thus only finitely many fields $YF_\infty$ occur. Pick one original representative $Y_i/F_{m_i}$ for each compositum that occurs, and take $M\ge\max_i m_i$. If $Y/F_m$ with $m\ge M$ has this compositum, then
$$
                             Y=Y_iF_m .
$$
Indeed $\operatorname{Gal}(Y_iF_\infty/F_m)$ is the product of $\operatorname{Gal}(Y_i/F_{m_i})$ and $\operatorname{Gal}(F_\infty/F_m)$. At the totally ramified place its inertia is exactly the second factor: the first extension is unramified there and local unramified and totally ramified extensions are disjoint. Thus the maximal subextension of this product unramified over $F_m$ is $Y_iF_m$. Both that field and $Y$ have the same degree, namely $[Y_iF_\infty:F_\infty]$. This proves equality and the finite-list statement. If the compositum is stable under a tame scalar then its unique unramified descendant is stable as well; conjugation by an element over $F_m$ acts trivially on the base unit quotient.

## Bounding genuine unit obstructions

Put $C=\operatorname{Gal}(Y/F_m)$, and write $J_Y,\mathbb I_Y,\mathbb C_Y$ for the fractional ideals, idèles and idèle classes of $Y$; write $\mathrm{Prin}_Y$ for principal ideals. We use Tate cohomology for the finite group $C$. In the sequence for $U_Y,Y^\times,\mathrm{Prin}_Y$, the kernel of
$$
  \widehat H^0(C,U_Y)\longrightarrow\widehat H^0(C,Y^\times)
$$
is a quotient of $\widehat H^{-1}(C,\mathrm{Prin}_Y)$. This latter group is a quotient of $H_1(C,\mathrm{Cl}(Y))$ by the sequence for $\mathrm{Prin}_Y,J_Y,\mathrm{Cl}(Y)$, since $\widehat H^{-1}(C,J_Y)=0$. Indeed the ideal group is a sum of permutation lattices and every finite decomposition group has $\widehat H^{-1}(-,\mathbf Z)=0$. Only the $p$-primary part of the class group contributes.

Every global unit of $F_m$ is locally an element norm from $Y$, since the extension is everywhere unramified and local units are norms in an unramified extension. Thus the image in $\widehat H^0(C,Y^\times)$ is contained in the kernel of its map to $\widehat H^0(C,\mathbb I_Y)$. The idèle sequence and the Tate–Nakayama isomorphism for the global class formation bound this kernel by $\#\widehat H^{-1}(C,\mathbb C_Y)=\#H_2(C,\mathbf Z)$. We have obtained
$$
 [U_{F_m}:N U_Y]\le
       \#H_1(C,\mathrm{Cl}(Y)[p^\infty])\cdot\#H_2(C,\mathbf Z). \tag{5}
$$
The group on the left is killed by $|C|$. For a finite abelian $p$-group $A$, $H_1(C,A)$ is killed by $|C|$ by transfer and is a subquotient of $A^{|C|}$ by the bar complex. Combining (4) and (5) gives, for example, the valid explicit upper bound
$$
 C(p,D)=\max_{\substack{C\text{ a }p\text{-group}\\ |C|\le D}}
              |C|^{\,|C|(1+Dd)}\#H_2(C,\mathbf Z).
$$
This proves (1) for nonabelian groups as well as abelian ones.

## Exact detection at a fixed old level

Use the finite list above and its base-change fields $Y_m$. In each eligible $e_j$ the projection $U_{F_{m+1}}\otimes\mathbf Z_p\to U_{F_m}\otimes\mathbf Z_p$ by norm is onto. Indeed the genuine norm-coherent Robert units generate this entire completed tame component by [R2299](../notes/2026-12-12-a-growing-range-of-vanishing-ordinary-and-one-prime-class-groups-in-every-cm-division-layer.md), using norm compatibility in Lemma 9 of Coates–Wiles. The induced map on the two obstruction groups is onto by norm transitivity. Their orders form a nondecreasing, bounded sequence by (1). It must stabilize and every further surjection is an isomorphism. Taking the largest of the stabilization levels in the finite list of fields and weights proves (2). In particular $(\gamma^{p^{M-1}}-1)$ on later completed $e_j$ units has image in the true norm lattice, since its image has norm one to $F_M$ for a generator $\gamma$ of $\Gamma$. For an ordinary unit lying in the zero class of the finite quotient, the definition of that quotient gives an actual ordinary unit upstairs.

The same finite-level detection applies in arbitrary tame weights to the images of the norm-coherent completed global units, if only those units are being tested. Their projections onto the corresponding images at the previous layer are surjective by definition, and (1) still applies. The largest lattice in R2299's good weights is the whole unit component.

## Cancelling all new rational Iwasawa elementary divisors

Take an original scalar elementary unramified field $Y_1/F_1$ from a finite subspace of residual strict marks, with $V=\operatorname{Gal}(Y_1/F_1)$, and a complement $\Delta$ over $K$. Thus $\Delta$ acts on $V$ by the full scalar $\beta$. Put $Y_\infty=Y_1F_\infty$. The group over $K$ is $(V\rtimes\Delta)\times\Gamma$ after the specified identifications, since the wild quotient and the marked field are disjoint over $F_1$. The $\Gamma$ here is chosen to be trivial on $Y_1$. Let $X'$ denote the Galois group of the maximal abelian everywhere unramified pro-$p$ extension of $Y_\infty$. It is finitely generated over $\mathbf Z_p$ by (3) and Schreier, because the unramified pro-$p$ tower of $Y_\infty$ is the tower above the corresponding open subgroup of $\mathcal T$. Indeed taking finitely many conjugates of an unramified $p$-extension over a Galois $p$-extension preserves these properties. Write a subscript $\mathbf Q$ for tensoring with $\mathbf Q_p$.

There is a single finite-dimensional rational $\Gamma$-module $J$, independent of the tame weight, such that
$$
                  e_j X'_{\mathbf Q}\simeq
                          e_j(X_\infty)_{\mathbf Q}\oplus J
                \qquad(j\bmod p-1).                              \tag{6}
$$
To prove this, in the homology sequence for the open subgroup of $\mathcal T$ with quotient $V$, the kernel of $(X')_V\to X_\infty$ is a quotient of $H_2(V,\mathbf Z_p)$ and its cokernel is $V$. Both are finite. Thus the $V$-invariant rational summand of $X'$ identifies with $(X_\infty)_{\mathbf Q}$, compatibly with $\Delta$ and $\Gamma$. The remaining simple factors of $\mathbf Q_p[V]$ are copies of $\mathbf Q_p(\zeta_p)$ indexed by projective nonzero characters of $V$. The tame group fixes each factor, acting on its primitive root by $\zeta_p\mapsto\zeta_p^{\beta(\delta)}$. On the module for this factor the action is semilinear. Choose a nonzero weight-one field element, for instance the tame projection of $\zeta_p-1$, which is nonzero modulo the square of that uniformizer. Multiplication by its $(j-i)$-th power identifies the $e_i$ and $e_j$ components of that factor. It commutes with $\Gamma$. Summing the nontrivial factors proves (6). In particular (6) is an equality for every primary multiplicity and every Jordan-block size of the $\Gamma$ action, rather than just an equality of dimensions.

For the good weights $e_j(X_\infty)_{\mathbf Q}=0$. One way to see this directly is that $F_\infty/F_1$ has a single totally ramified place. A finite abelian unramified quotient over $F_\infty$, after taking its finite $\Gamma$-conjugates if necessary, descends unramified at a sufficiently deep finite layer: quotient by an open part of the unique inertia over $\mathfrak p$, which maps isomorphically to an open subgroup of $\Gamma$, after making its finite conjugation action trivial. Equivalently the ordinary unramified Iwasawa module is the norm limit of the finite class groups in this tower. R2299 vanishes on all its finite levels in the indicated weights. Thus (6) gives
$$
 e_1 X'_{\mathbf Q}\simeq e_1(X_\infty)_{\mathbf Q}
                                 \oplus e_j X'_{\mathbf Q}
                        \quad(2\le j\le B(p)).                    \tag{7}
$$
In particular kernel or generalized-kernel dimensions for the original scalar $\gamma-\psi(\gamma)$ can be subtracted exactly over this marked field.

The constant in (1) depends on the ordinary tower generator number (3) and on the allowed degree. It bounds genuine unit-norm obstructions on every bounded-degree branch at a fixed prime. Equations (6)–(7) still leave the original weight-one summand. Neither gives an upper bound for its $\psi$-eigenspace at infinitely many different primes.
