# R3190 — The entire native Selmer group in a self-adjoint isogeny kernel of a rank-zero reflection variety

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-entire-native-selmer-group-in-a-self-adjoint-isogeny-kernel-of-a-rank-zero-reflection-variety.md)。以下保留全部证明正文。

# The entire native Selmer group in a self-adjoint isogeny kernel of a rank-zero reflection variety

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and let $p$ be any sufficiently large split prime. Write $K_i/K$ for the degree $p^i$ layer of the original anticyclotomic $\mathbf Z_p$-extension, choose a complex conjugation $c$, and put $F_i=K_i^{\langle c\rangle}$. For $e>j\ge1$, let $m=p^{e-j}$ and form the abelian variety of dimension $m-1$
$$
 D=\ker\bigl(\operatorname{Res}_{F_e/F_j}E\longrightarrow E\bigr)
$$
using the sum of conjugates. Then $D/F_j$ has analytic rank zero, rank zero and finite entire usual Tate–Shafarevich group. It has an $F_j$-rational isogeny $T$ and a symmetric $F_j$-rational isogeny $\eta:D\to D^\vee$ of degree $3^{m-1}$ for which $T^\vee\eta=\eta T$. Diagonal inclusion of $E[m]$ gives an isomorphism of actual groups
$$
 \operatorname{Sel}_{m}(E/F_j)\ \simeq\
       \Sha(D/F_j)[p^\infty][T].                                      \tag{1}
$$
When $e=j+1$, the entire finite group on which $T$ operates is of the form
$$
 \Sha(D/F_j)[p^\infty]\simeq M\oplus M
 \quad\text{over }\ \mathbf Z_p[T]\simeq\mathbf Z_p[\zeta_p].           \tag{2}
$$
Here $T$ is a uniformizer. Thus the multiplicity is even separately at every elementary-divisor length, and the number of cyclic factors is precisely $\dim_{\mathbf F_p}\operatorname{Sel}_p(E/F_j)$.

Write $d_j=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/F_j)$ and $H_i=\Sha(E/F_i)[p^\infty]/\mathrm{div}$, where the quotient is by its maximal divisible subgroup. At every depth one has the order formula
$$
 \#\Sha(D/F_j)[p^\infty]=m^{d_j}\frac{\#H_e}{\#H_j}.                  \tag{3}
$$
In particular there is an unconditional lower bound $m^{d_j}$. The same statements (1) and (3) with $K_i$ in place of $F_i$ hold for the cyclic norm kernel, and there $\sigma-1$ can replace $T$. If the primitive first-layer central value at this $p$ is nonzero, all the assertions include $j=0$ as well.

Now form the rational variety
$
 A_{e,j}=\ker\bigl(\operatorname{Res}_{F_e/\mathbf Q}E
       \longrightarrow\operatorname{Res}_{F_j/\mathbf Q}E\bigr)
       =\operatorname{Res}_{F_j/\mathbf Q}D,\qquad
 W_{e,j}=\Sha(A_{e,j}/\mathbf Q)[p^\infty].
$
It has analytic rank zero and finite entire usual Tate–Shafarevich group. Let $\tau$ generate the **full** cyclic group $\operatorname{Gal}(K_e/K)$. For every $0\le k\le j$ the rational self-adjoint isogeny $T_k=\sqrt{-3}(\tau^{p^k}-\tau^{-p^k})$ on $A_{e,j}$ has
$
                     W_{e,j}[T_k]\simeq\operatorname{Sel}_m(E/F_k).    \tag{4}
$
In particular $k=0$, $j=1$, $e=a+1$ realizes the whole $\operatorname{Sel}_{p^a}(E/\mathbf Q)$ in a rank-zero variety over $\mathbf Q$ for every $a\ge1$ and every sufficiently large split $p$, **irrespective of first-layer nonvanishing**. For a single step $e=j+1$ one has the full coefficient order $\mathcal O_e=\mathbf Z_p[T_0]\simeq\mathbf Z_p[\zeta_{p^e}]$, with uniformizer $\varpi=T_0$. There is a finite $\mathcal O_e$-module $M_e$ such that
$
 W_{e,e-1}\simeq M_e\oplus M_e,\qquad
 W_{e,e-1}[\varpi^{p^k}]\simeq\operatorname{Sel}_p(E/F_k)
 \quad(0\le k<e).                                                     \tag{5}
$
Thus the same finite group of the primitive rank-zero rational variety of dimension $\varphi(p^e)$ contains the original group and every intermediate first-order group as specified steps of one filtration.

## Relation to the earlier integral models

On the strong old ray $p\equiv1\bmod360$, the [primitive norm theorem](../notes/2026-12-12-the-exact-usual-primary-growth-from-the-second-wild-layer-and-elementary-primitive-norm-kernels.md) already determines the full primitive groups as rotation modules and the complete elementary lengths of the reduced groups at all levels. The [rational quotient construction](../notes/2026-12-13-one-rational-isogeny-on-a-rank-zero-abelian-variety-realizes-every-original-finite-selmer-group-inside-usual-sha.md) realizes the original finite Selmer group in a rational isogeny kernel. Its [symmetric integral duality](../notes/2026-12-13-an-isogeny-of-exact-degree-and-a-symmetric-integral-duality-on-the-rank-zero-models-of-the-original-primary.md) gives a degree-one duality on the quotient model. The [second-layer refinement](../notes/2026-12-13-the-second-wild-layer-already-detects-every-rational-primary-thickness-in-the-opposite-rank-one-sha-tower.md) permits the lower level $j=1$ on that ray. The constructions above use every sufficiently large split prime, the actual relative trace kernel over each $F_j$, and all intermediate reflection-field finite conditions inside the same rational variety. The diagonal descent and all-depth order formula below proceed by genuine local point norms and the Cassels–Tate pairing. We give the explicit prime-to-$p$ symmetric homomorphism to make this relative-field proof independent of an integral identification with the quotient model.

## The native layers and the local norms

The [integral stabilization and primitive-factor theorem](../notes/2026-12-12-integral-mordell-weil-stabilization-at-the-first-ordinary-anticyclotomic-layer-and-a-gap-for-every-exterior-selmer-corank.md) gives, on our range, equality of the full point lattices and equality by restriction of the maximal divisible usual primary groups. The primitive CM constituents of levels $j+1,\ldots,e$ have nonzero central values. The restriction of scalars of $D$ to $\mathbf Q$ consists, up to isogeny, of precisely these new factors of $\operatorname{Res}_{F_e/\mathbf Q}E$, by transitivity, the rational decomposition of the trace sequence, and the dihedral decomposition in that theorem. Rank-zero Gross–Zagier–Kolyvagin–Logachev for the weight-two constituents and Shapiro therefore give all three rank and finiteness assertions. For the cyclic version take the quadratic base change, or the two copies up to isogeny obtained from CM and the rational $3$-isogeny to the quadratic twist. Also $E(K_e)[p]=0$ since $E(K)[p]=0$ and $K_e/K$ is a $p$-extension.

Set $k=K_j$, $L=K_e$ and $B=D_k$. This is the cyclic norm kernel for $L/k$. Every local norm on points, from $E(L\otimes_k k_v)$ to $E(k_v)$, is onto. Above $p$ the extension is totally ramified with unchanged residue field $\mathbf F_p$. The point $(0,15)$ has order three and retains it in good residue characteristic $p>3$. The Hasse interval excludes $2p$ at large $p$ and $3\nmid p$, so $p\nmid\#E(\mathbf F_p)$. At good ordinary nonanomalous reduction the formal norm is onto in a totally ramified cyclic $p$-extension by [Mazur–Rubin, Appendix B, (B.1) and Proposition B.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf#page=30): the unramified multiplier has $1-u$ a unit. The remaining reduction group has order prime to $p$. At finite places away from $p$ the extension is unramified. On the formal group the norm is onto since $p$ is invertible; on the connected special fiber the finite-field norm is onto by Lang's theorem (or by the connected kernel of the norm from its Weil restriction). The component group has order prime to all sufficiently large $p$, also after unramified extension, as $j(E)=0$ gives potentially good reduction and the geometric component groups in additive reduction have size at most four. Taking one completion suffices also when a place splits. The archimedean places of $k$ are complex.

## The actual local condition for the cyclic isogeny

Put $X=\operatorname{Res}_{L/k}E$, choose a generator $\sigma$, and write $t=\sigma-1$. Over an algebraic closure, cyclic differences of a tuple have sum zero and every tuple of sum zero is such a difference. Thus $X/E_{\rm diag}\simeq B$ by $t$, and
$$
 B[t]=E[m]_{\rm diag}.
$$
The induced endomorphism $t$ of $B$ is an isogeny. At each $v$, local Tate duality makes $\ker(H^1(k_v,E)\to H^1(k_v,X))$ dual to the local point norm quotient. It is zero, so $B(k_v)=tX(k_v)$. For $x=tQ$, choose $R\in E(\bar k_v)$ with $mR=NQ$. The point $Q-\operatorname{diag}R$ lies in $B(\bar k_v)$ and maps to $x$ under $t$. Its Kummer cocycle is minus the diagonal Kummer cocycle of $NQ$. Surjectivity of the local norm now identifies the two Kummer subgroups in $H^1(k_v,E[m])$ exactly. Since $B(k)$ has rank zero and has no $p$-torsion, its global $t$-Kummer image is zero. This proves (1) for the cyclic field. The resulting map is simply the map on cohomology induced by diagonal inclusion $E[m]\hookrightarrow B$. In particular it commutes with complex conjugation, including when conjugation changes the generator.

## Rational descent of the symmetric isogeny

The group $X/E_{\rm diag}$ is canonically $B^\vee$ by dualizing the trace sequence using the product principal polarizations. Choose $a$ with $2a\equiv1\bmod m$. The operator
$$
 \delta=\sigma^a-\sigma^{-a}=\sigma^{-a}(\sigma-1)
$$
therefore induces an isomorphism $B^\vee\to B$. Transposition of the cyclic permutation gives $\delta^\vee=-\delta$, and $c\delta c^{-1}=-\delta$. Let $\alpha=\sqrt{-3}\in\operatorname{End}_K(E)$ act diagonally on all these varieties. It also has $\alpha^\vee=-\alpha$ under the elliptic principal polarization and $c\alpha c^{-1}=-\alpha$. The commuting products
$$
 T=\alpha\delta|_B,\qquad \eta=\delta^{-1}\alpha:B\longrightarrow B^\vee
$$
consequently descend to $F_j$. Taking duals gives $\eta^\vee=\eta$ and $T^\vee\eta=\eta T$. The degree of $\eta$ is $3^{m-1}$. On $p$-primary groups $T$ and $t$ have the same kernel. For the quadratic extension $K_j/F_j$, restriction identifies the usual $p$-primary groups over $F_j$ with the $c$-invariants, by restriction–corestriction, or by applying the idempotents $(1\pm c)/2$ to the usual Kummer sequences. The cyclic identification with its explicit diagonal map proves (1) over $F_j$.

For $m=p$ the geometric augmentation factor has exactly the nontrivial $p$-th roots as eigenvalues of $\sigma$. The two $p$-adic embeddings of $\alpha$ have opposite values $\pm u$ in $\mathbf Z_p^\times$. The spectrum of $T$ is therefore the conjugate set $u(\zeta_p^{ia}-\zeta_p^{-ia})$, $1\le i<p$, with the opposite signs giving the same set. Each is a uniformizer in $\mathbf Q_p(\zeta_p)$, and generates its ring of integers over $\mathbf Z_p$ by total ramification. This identifies the acting order $\mathcal O=\mathbf Z_p[T]$ asserted in (2).

The Cassels–Tate pairing composed with $\eta$ gives a perfect skew-symmetric pairing on $W=\Sha(D/F_j)[p^\infty]$, alternating since $p$ is odd. It is $\mathcal O$-balanced because $T^\vee\eta=\eta T$. To see the elementary-divisor consequence, use the perfect trace pairing with the inverse different to identify the Pontryagin dual of $\mathcal O$ with $\operatorname{Frac}(\mathcal O)/\mathcal O$ as an $\mathcal O$-module, choosing a generator of the different. The pairing lifts to a perfect alternating $\mathcal O$-bilinear pairing with these values: for $x,y$ take the functional $r\mapsto\langle rx,y\rangle$. For $x=y$ it vanishes since balance and skew-symmetry give twice that value zero. An element $x$ of maximal $\mathcal O$-length $b$ pairs with a $y$ to a value of length $b$, by perfectness. Their cyclic submodules form a direct nondegenerate plane $(\mathcal O/T^b)^2$. Split off its perpendicular and repeat. This proves (2), including even multiplicity at each length.

## The full rotation and control down to the ground field

Write $S=\operatorname{Res}_{K_e/K}E$ and let $A=A_{e,j}$. Over $K$, $A$ is the kernel of the partial norm from $S$ to $\operatorname{Res}_{K_j/K}E$. Every rotation of the full cyclic permutation preserves this kernel. Complex conjugation sends each $\tau^d-\tau^{-d}$ to its negative, so the displayed $T_k$ descend to $\mathbf Q$. The restriction of scalars of $\eta$ is a symmetric isogeny $A\to A^\vee$ of degree prime to $p$. Over $K$ it is induced by the inverse of the skew partial difference for $\sigma=\tau^{p^j}$ on each fiber, times $\alpha$. All full rotations commute with these maps on the product and quotient, and transposition changes the signs of both $\alpha$ and the full skew difference. Hence all $T_k$ are self-adjoint for this isogeny. They are isogenies, since the partial norm kernel has exactly the character levels $i>j$ and $\tau^{2p^k}$ has no fixed rational summand there.

First work over $K$ and use Shapiro to identify the finite group of $A$ with the finite group of $B/K_j$. As $p$ is odd, $\tau^{p^k}+1$ acts invertibly on every $p$-primary subgroup: the rotation has odd $p$-power order, and $x+1$ is a unit in its $\mathbf Z_p$-group ring. Also $\alpha$ is invertible there. Thus the $T_k$-kernel is the fixed subgroup for $\tau^{p^k}$. This is inside the subgroup fixed by $\tau^{p^j}$, which the cyclic diagonal map has already identified with $\operatorname{Sel}_m(E/K_j)$. Under Shapiro, transporting the factors by a full rotation gives the ordinary action of $\operatorname{Gal}(K_j/K)$ on this diagonal copy, up to inverting the generator if the opposite convention for induced modules is chosen. Explicitly each of the $K_j$-embeddings indexes one block; translation transports its diagonal $E[m]$ to the diagonal in the translated block. The fixed group for $\tau^{p^k}$ is therefore the $\operatorname{Gal}(K_j/K_k)$-invariant subgroup of $\operatorname{Sel}_m(E/K_j)$.

For completeness this invariant subgroup is exactly the restricted $\operatorname{Sel}_m(E/K_k)$, without any rank assumption between levels $k$ and $j$. Inflation–restriction gives the full $H^1(E[m])$ assertion since $E(K_j)[p]=0$. A preimage class is locally Kummer if its image in local $H^1(E)$ vanishes upstairs: that restriction has zero kernel by the same local norm argument for $K_j/K_k$, including $k=0$. Taking $c$-invariants gives (4).

When $e=j+1$ only the primitive order-$p^e$ characters occur on the partial norm kernel. The spectrum calculation for $T$ over a degree-$p$ relative extension now applies to $T_0$ on the rational variety with $\zeta_{p^e}$ in place of $\zeta_p$: the two split embeddings of $\alpha$ give the same Galois orbit after inversion, and every $u(\zeta_{p^e}^i-\zeta_{p^e}^{-i})$ with $p\nmid i$ is a uniformizer. This gives the full $\mathcal O_e$, and $T_k$ has uniformizer valuation $p^k$. The same perfect balanced pairing argument gives (5). In particular, writing $M_e=\bigoplus_b(\mathcal O_e/\varpi^b)^{h_b}$, one has the simultaneous numerical restrictions
$
 \dim_{\mathbf F_p}\operatorname{Sel}_p(E/F_k)
             =2\sum_b h_b\min(b,p^k)\qquad(0\le k<e).
$
These kernels are killed by $p$ since $p^k\le p^{e-1}<\varphi(p^e)$. Formula (4) at higher exponent uses the actual operators $T_k$ on the multi-level variety and does not require a discrete valuation order for that variety.

## Counting the entire group

Over $k=K_j$ global cohomology of the norm sequence and injectivity of its local maps $H^1(k_v,B)\to H^1(k_v,X)$ give the exact sequence
$$
 0\longrightarrow E(k)/NE(L)\longrightarrow\Sha(B/k)
 \longrightarrow\ker\bigl(N:\Sha(E/L)\to\Sha(E/k)\bigr)
 \longrightarrow0 .
$$
Indeed every preimage of a locally trivial norm-zero class is locally trivial by that injectivity. The first group has $p$-order $m^{\operatorname{rk}E(k)}$ by integral stabilization. Restriction embeds the full primary groups and identifies their divisible parts by stabilization. It follows that it embeds their finite reduced quotients. The perfect reduced Cassels–Tate pairing, adjointness of restriction and corestriction, and this last injection give surjectivity of $N$ on reduced groups. On divisible groups $N$ equals $[m]$ under the restriction identification. Thus the primary norm kernel has order
$$
 m^{\operatorname{corank}\Sha(E/k)[p^\infty]}\,
 \#\Sha(E/L)[p^\infty]^{\rm red}/\#\Sha(E/k)[p^\infty]^{\rm red}.
$$
This proves the cyclic order formula. All maps here are $c$-equivariant. Applying the exact $c$-invariant functor on $p$-groups gives the reflection-field formula (3); for the point term, taking $c$-invariants in $E(k)/mE(k)$ at odd $p$ gives $E(F_j)/mE(F_j)$. The injection on reduced groups also persists. The hypotheses involving $j\ge1$ were used only for primitive nonvanishing and integral stabilization, so the stated extension to $j=0$ follows.

[The earlier cyclic-ray norm-kernel computation](R1126-arbitrary-cyclic-ray-depth-detects-the-whole-base-sha-in-the-full-trace-kernel.md) treats selected auxiliary tame rays with different ranks. [The deeply ramified cyclic block](R2674-exact-central-valuations-at-every-depth-and-the-full-trace-kernel-in-a-deeply-ramified-cyclic-block.md) uses selected local conditions to eliminate the full trace-kernel primary group. Here the original ordinary wild extension supplies every local norm, and every primitive factor beyond the base has analytic rank zero. The finite groups in (1) and (2) vary with the depth. Their finiteness alone does not bound the original divisible corank as the depth varies.
