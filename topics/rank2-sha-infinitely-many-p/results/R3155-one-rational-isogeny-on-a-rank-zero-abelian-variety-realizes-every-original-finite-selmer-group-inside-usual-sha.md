# R3155 — One rational isogeny on a rank-zero abelian variety realizes every original finite Selmer group inside usual Sha

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-rational-isogeny-on-a-rank-zero-abelian-variety-realizes-every-original-finite-selmer-group-inside-usual-sha.md)。以下保留全部证明正文。

# One rational isogeny on a rank-zero abelian variety realizes every original finite Selmer group inside usual Sha

Let $A=E_{225}$, $p=\pi\bar\pi$ a sufficiently large split prime on the strong old ray, and $K_t$ the degree $p^t$ anticyclotomic layer over $K=\mathbf Q(\sqrt{-3})$. Choose complex conjugation $c$ and put $L_t=K_t^{\langle c\rangle}$. For any $a\ge2$ and $m\ge1$ define over $\mathbf Q$
$$
 B_{a,m}=\operatorname{Res}_{L_{a+m}/\mathbf Q}A
                   \big/\operatorname{Res}_{L_a/\mathbf Q}A
$$
using the natural diagonal inclusion. This actual quotient has rank zero and finite usual Tate–Shafarevich group. There is an explicitly defined $\mathbf Q$-endomorphism $\Delta$ of $B_{a,m}$ such that
$$
 B_{a,m}[\Delta][p^\infty]\simeq A[p^m],\qquad
 \Sha(B_{a,m}/\mathbf Q)[\Delta,p^\infty]
                          \simeq\operatorname{Sel}_{p^m}(A/\mathbf Q).    \tag{1}
$$
The first is an isomorphism of Galois modules in characteristic zero. In particular the second group contains the original rational points modulo $p^m$ and its quotient by their Kummer images is the entire $\Sha(A/\mathbf Q)[p^m]$.

There is a second conclusion when $p^a\ge d$, with $d=\dim_{\mathbf F_p}X/pX$ for the original anticyclotomic usual Selmer dual $X$ in [the deep primary structure theorem](../notes/2026-12-13-every-sufficiently-deep-rank-zero-twist-has-the-same-full-elementary-primary-group-and-reads-the-whole-opposite-socle.md). Then the **full** usual group at the study prime on this rational abelian variety satisfies
$$
                  \Sha(B_{a,m}/\mathbf Q)[p^\infty]^\vee
                                     \simeq X/p^mX                       \tag{2}
$$
as finite abelian groups, also respecting the cyclic operator after transport to the selected component over $K$. Thus the full group in (2) is already killed by $p^m$. The lower threshold $a\ge2$ in (1) is independent of $d$.

## The integral quotient and its rational endomorphism

Over $K$, label the embeddings by powers of the fixed generator $U=\tau$. The integral multiplicity lattice of $B_{a,m}$ is
$$
 R=\mathbf Z[U]/(f),\qquad
    f(U)=1+U^{p^a}+\cdots+U^{(p^m-1)p^a}
          =\prod_{j=a+1}^{a+m}\Phi_{p^j}(U).
$$
Indeed the embeddings from the lower restriction map to the sums over the corresponding cosets. Those sums generate exactly $(f)$ in the full permutation lattice, and the quotient is free over $\mathbf Z$ since $f$ is monic. Over the splitting field the quotient of the diagonal abelian subvariety is thus the tensor of $A$ with this free lattice. The deck endomorphism $U$ is defined over $K$ and $c$ replaces it by $U^{-1}$. The CM endomorphism $[\sqrt{-3}]$ is also defined over $K$ and its conjugate is its negative. Hence
$$
                         \Delta=[\sqrt{-3}](U-U^{-1})
$$
descends to $\mathbf Q$. It is an isogeny since none of the roots of $f$ is $\pm1$. Away from $3$ and on $p$-power torsion its kernel is exactly that of $U-1$, since $U$ is a unit and $f(-1)=1$.

Put $h(U)=(f(U)-p^m)/(U-1)$. The relation $(U-1)h=-p^m$ holds in $R$. In $R/p^m$ the element $h$ has annihilator containing $U-1$, and its top coefficient is one. Its span over $\mathbf Z/p^m$ is the full $(U-1)$-kernel: polynomials of degree less than $\deg f$ in that kernel satisfy the top-coefficient recurrence, or equivalently the cokernel of $U-1$ on $R$ is exactly $\mathbf Z/p^m$ by evaluation at $1$. On $B_{a,m}$ this gives its full geometric $p$-primary isogeny kernel via $P\mapsto P\otimes h$. For Galois descent there is a sign. The reciprocal polynomial law for $f$ gives
$$
               h(U^{-1})=-U^{1-\deg f}h(U)=-h(U)
                                 \quad\text{in }R/p^m.
$$
The first equality here is modulo $p^m$ and the second uses $Uh=h$. The map
$$
                   A[p^m]\longrightarrow B_{a,m}[\Delta][p^\infty],
                              \qquad P\longmapsto[\sqrt{-3}]P\otimes h
$$
is therefore equivariant for $c$ as well as $G_K$, and multiplication by $\sqrt{-3}$ on $A[p^m]$ is an isomorphism. This proves the first claim of (1).

## Local finite conditions and the usual group

Over $K$ the rational multiplicity representation is the sum of the primitive orbits at levels $a+1,\ldots,a+m$. Every orbit has analytic rank zero by [the purely wild rank-zero calculation](../notes/2026-12-13-all-deep-translates-of-the-inverse-weight-kernel-in-one-usual-sha-tower-stabilize-at-rank-zero-central-components.md). Character decomposition up to isogeny and the rank-zero CM theorem give rank zero and finite usual group over $K$, hence also over $\mathbf Q$ by restriction up to isogeny (equivalently by the isogeny decomposition of the restriction of scalars back to $\mathbf Q$).

To check the $p$-primary isogeny Selmer conditions, first work over $K$ and separate the two CM slots. For the $\bar\pi$-component the finite condition at $\bar\pi$ is full and at $\pi$ it is zero, both for $A$ and for the $R$-twist. Indeed this finite multiplicity twist has pure CM tangent type on each slot. Its residual representation has a filtration with all quotients $A[\bar\pi]$, since the deck group is a $p$-group. Thus this representation and its Tate dual have no invariants at either $p$-place, by the nonexceptional étale Frobenius and the nontrivial connected residual inertia. At the full place integral first cohomology is entirely finite by its tangent dimension, and surjects onto the first cohomology for the $p$-primary isogeny kernel because integral second cohomology vanishes. At the zero place there is no finite integral first cohomology or local $p$-power torsion. This proves the asserted conditions under the actual kernel map. For the other CM slot conjugate the places. At every other prime the deck twist is unramified. Good reduction gives the unramified $p$-primary condition; the possibly nontrivial prime-to-$p$ inertia at the old places is the original CM inertia. Passing to a prime-to-$p$ extension giving good reduction there and descending gives the same unramified condition. The finite $p$-coefficient Selmer groups consequently agree. Taking $c$-invariants is exact and descends them to $\mathbf Q$ because $p$ is odd.

The rational Mordell–Weil group of $B_{a,m}$ has no $p$-torsion: the preceding residual filtration has no global invariants in either slot. Since the rank is zero, the $p$-primary part of its points modulo $\Delta$ is zero. The ordinary isogeny Kummer sequence now proves the second assertion of (1).

## Recovering the full primary at the same depths

For (2) apply exact restriction control on the full $R_p=R\otimes\mathbf Z_p$-twist, with the local conditions just verified. On the infinite anticyclotomic extension its multiplicity representation is constant. Taking invariants before descent and then Pontryagin duals identifies its chosen usual component with $X/f(\tau)X$ on the dual side. More explicitly, the diagonal quotient-group relation on the two tensor factors is $\tau=U$ up to simultaneous inversion, and eliminating $U$ gives exactly $f(\tau)$. The dual of the integral multiplicity lattice causes no index: coefficient of $U^{\deg f-1}$ in a product is a perfect $\mathbf Z_p$-pairing on the monogenic $R_p$, as its matrix in increasing and decreasing power bases is triangular with unit diagonal. Inversion preserves the reciprocal polynomial ideal. The same description follows by the coefficient recurrence in the translated-kernel computation, with $\gamma=1$. The rank-zero Kummer sequence identifies this entire Selmer component with the indicated usual group. Conjugation over $K/\mathbf Q$ exchanges the two CM components, and its invariants identify with either chosen component by projection.

If $p^a\ge d$, each $\Phi_{p^j}(\tau)$ in $f$ maps $X$ onto $pX$, as proved in the deep primary structure theorem. Therefore their product maps $X$ onto exactly $p^mX$. This proves (2) directly on the integral quotient variety, without splitting its character algebra into maximal orders. Earlier [reflection-field augmentation varieties at an auxiliary conductor](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md) measure the individual character components of a different ramified prime. Here the conductor and isogeny kernel are at the study prime and every thickness $m$ is retained. Formula (1) realizes the original finite Selmer group inside finite usual Sha; its order as $m$ varies still depends on the original Selmer corank.
