# R2326 — Exact ray capitulation of the reflected Selmer classes and its stabilization through the wild tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-ray-capitulation-of-the-reflected-selmer-classes-and-its-stabilization-through-the-wild-tower.md)。以下保留全部证明正文。

# Exact ray capitulation of the reflected Selmer classes and its stabilization through the wild tower

Fix $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$ and a sufficiently large prime splitting completely in $K(E[20])$. Choose $\mathfrak p\mid p$, its CM uniformizer $\pi$ and division character $\psi$, and put $\beta=\psi\bmod p$, $k=\mathbf F_p$. Set $F_m=K(E[\pi^m])$, $F=F_1$. For a nonzero residual strict class in the chosen line let $M/F$ be its everywhere unramified cyclic degree-$p$ extension, split at both $p$-places. Write $C=\operatorname{Gal}(M/F)=\langle\sigma\rangle$, $\Delta=\operatorname{Gal}(F/K)$ and $J=M^\Delta$ for a complement in $C\rtimes\Delta$. Thus $\delta\sigma\delta^{-1}=\sigma^{\beta(\delta)}$. Put $M_m=MF_m$ and $J_m=M_m^\Delta$, extending the tame complement by the compatible tame action in the division tower. The fields $M$ and $F_m$ are disjoint over $F$ since the former splits and the latter is totally ramified at the prime above $\mathfrak p$.

Let $S$ be either $\{\mathfrak p\}$ or both $K$-places at $p$, using all places upstairs above this set. Write $X_S(L)$ for the Galois group of the maximal abelian pro-$p$ extension of $L$ unramified outside $S$. The map $j_{L'/L}:X_S(L)\to X_S(L')$ is extension of ray ideals, equivalently Artin transfer. Define the integral logarithmic defect
$$
 D_S(L)=\ker\left(U_L\otimes\mathbf Z_p\longrightarrow
                        \prod_{w\mid S}\widehat U_{L_w}\right)
$$
for the ordinary global units and local units completed at $p$. Let $V_{S,a}(L)$ consist of everywhere virtual $p^a$-units which are local $p^a$th powers at $S$. Write $V_S(L)=V_{S,1}(L)$.

**Theorem.** At every level $m$ there are natural identifications
$$
 \ker j_{M_m/F_m}\ \simeq\ (D_S(M_m)/p)^C,\qquad
 \dim_k\ker j_{M_m/F_m}=\operatorname{rank}_{\mathbf Z_p}D_S(J_m).
                                                                        \tag{1}
$$
These describe the entire ray capitulation kernel. At $m=1$ its dimension is at most $(p-1)/2$ in the one-sided case, and at most $\lfloor(p-1)/3\rfloor$ in the two-sided case. More precisely put $t_0=e_1(\sigma-1)\in\mathbf Z_p[C]$ for the tame conjugation action on the group ring. Then
$$
   e_h\ker j_{M_m/F_m}\simeq
       e_{h+1}\big(D_S(M_m)/t_0D_S(M_m)\big)\otimes k(\beta^{-1}).
                                                                        \tag{2}
$$
Tame indices are modulo $p-1$. In particular the first residual Selmer weight is controlled by weight two of this integral defect lattice.

At $m=1$ take $S=\{\mathfrak p\}$. The identification $e_1V_S(F)\simeq e_1X_S(F)[p]$ identifies both sides with the full residual Selmer group of the opposite CM line, of dimension $2+\dim_k\Sha(E/\mathbf Q)[p]$. For $u$ in that group let $a_x(u)\in V_1(J)$ be the unique first-translation virtual unit of [R2318](../notes/2026-12-12-low-translation-degrees-recover-the-residual-selmer-group-up-to-one-scalar-in-a-strict-marked-field.md). Here $V_1(J)$ imposes everywhere virtual valuations with no local-power condition. Then the following are equivalent:
$$
 \begin{split}
 &j_{M/F}(\kappa_S(u))=0,\\
 &a_x(u)\text{ is the reduction of an element of }D_S(J),\\
 &a_x(u)\text{ lifts to a compatible sequence in }V_{S,a}(J)
                                              \text{ for unbounded }a.
 \end{split}                                                            \tag{3}
$$
In particular the scalar $\lambda_x(u)$ of R2318 must vanish for every such capitulation. If $d$ independent first-weight classes capitulate, their first-translation lifts force $d$ independent one-sided logarithmic relations in $J$. Any rational unit subspace supporting them has dimension at least
$$
                     {d+\sqrt{d^2+4d(p-1)}\over2}.                      \tag{4}
$$
For the classes strict at *both* $p$-places one can apply the two-sided ray test in (1)–(3), with $2(p-1)$ replacing $p-1$ in (4). The two-sided source is the corresponding subgroup of the full residual Selmer group.

For each fixed $p$ and $M$ there is a finite level $b$ such that every group in (1) at $m\ge b$ is the extension of the *same* group at $b$, extension between successive groups is an isomorphism, and their downward norms are zero. In particular the full norm-compatible ray group over the base tower injects into the marked tower under transfer. No nonzero norm-compatible family can capitulate at an unbounded set of finite levels. This applies to the actual norm-compatible ray root ideals attached to integral reflected Selmer classes, constructed below.

## The root ideal with its local roots

In the fields used here there is no global $\mu_p$, nor any $\mu_p$ in the completions over $S$. At $\mathfrak p$ the connected division field has a tame part different from $\mathbf Q_p(\mu_p)$ by the non-anomalous unit root, and a further totally ramified $p$-power layer does not change its maximal tame subfield. At the other place the division field is unramified. The marked extension splits at all of these places. We first show at every precision $q=p^a$ the functorial exact sequence
$$
  0\longrightarrow D_S(L)/q\longrightarrow V_{S,a}(L)
       \xrightarrow{\kappa_S}X_S(L)[q]\longrightarrow0.                 \tag{5}
$$
The local trivialization in $\kappa_S$ is essential. Forgetting it gives the ordinary root ideal class, whose principalization allows a residual obstruction from local roots of global units.

For an explicit proof, let $I$ be the free group of fractional ideals prime to $S$ and $L_{(S)}^\times$ the elements whose valuations are zero at $S$. Form
$$
 A=L_{(S)}^\times\otimes\mathbf Z_p,\qquad
 B=(I\otimes\mathbf Z_p)\oplus\prod_{w\mid S}\widehat U_{L_w}.
$$
The diagonal map $f:A\to B$ takes the divisor away from $S$ and the local units, with the same choice of principal-idèle sign on both components. Its kernel is $D_S(L)$ and its cokernel is $X_S(L)$. Indeed the ordinary ideal class sequence using ideals prime to $S$ stays exact on tensoring with $\mathbf Z_p$. For each such principal ideal its generators differ by $U_L$. In the local factors this imposes exactly the closed image of the completed global units, giving the standard abelian ray sequence with final quotient $\mathrm{Cl}(L)[p^\infty]$. Equivalently take the usual finite ray sequences at increasing powers of all places in $S$.

The module $B$ is torsion free, including its local factors by the absence of $\mu_p$. Modulo $q$ the kernel of $f$ is precisely $V_{S,a}(L)$: use weak approximation to subtract the divisor of a $q$th power and obtain valuation zero at $S$. If such a representative is a global $q$th power its root has valuation zero there as well. For a lift $z\in A$ of a kernel member, $f(z)/q$ is a unique element of $B$, and its class in the cokernel is $\kappa_S$. It consists of the ordinary root ideal and the local roots. Changing $z$ by $qA$ changes it by a principal element. Conversely any member of the cokernel killed by $q$ arises this way. The kernel consists of the reductions of $D_S(L)$, which is saturated since $B$ is torsion free. This proves (5). The constructions commute with ideal extension, local inclusion, and with ideal and local norms in field extensions.

For $L=F_m$ one has $D_S(F_m)=0$ already for $S=\{\mathfrak p\}$. Indeed $F_m/K$ is abelian, its action on complex places is regular and $K$ has one complex place. The unit representation in characteristic zero therefore has each nontrivial character once. All local embeddings over $\mathfrak p$ occur in the sole completion. For each nontrivial character choose a unit with nonzero projection onto that character in the algebraic-coefficient unit space. The logarithm of this projection is nonzero by the $p$-adic Baker–Brumer theorem, since the logarithms at one embedding of any multiplicatively independent algebraic units are independent over the algebraic numbers. Equivariance and multiplicity one yield the full one-sided assertion. See [Brumer, *On the units of algebraic number fields*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784).

## Exact capitulation and extraction of a first-difference lift

The group in (1) is killed by $p$ since norm after extension is multiplication by $p$. Restriction identifies $V_S(F_m)$ with $V_S(M_m)^C$: Kummer inflation-restriction has zero outer terms since $\mu_p(M_m)=1$, valuations descend since $M_m/F_m$ is unramified, and the local power tests descend since it splits at $S$. Apply (5) over both fields. A class in $X_S(F_m)[p]$ is given by a unique virtual unit, and its transfer vanishes exactly when its restriction belongs to $D_S(M_m)/p$. Conversely every $C$-invariant in this defect quotient descends to such a virtual unit. This proves the first identification in (1).

Write $D=D_S(M_m)$. It is a finite free $\mathbf Z_p$-module, and $D^C=D_S(F_m)=0$. For this invariants assertion use the equality of the completed global unit invariants with the completed base units, by flat base change in the finite system of invariance equations. Local restriction is injective. Consequently the cyclic norm annihilates $D$ and $D$ is free over the discrete valuation ring $\mathcal O=\mathbf Z_p[\zeta_p]$ on assigning $\sigma\mapsto\zeta_p$. Its tame action is semilinear. The rank of $D$ over $\mathcal O$ equals the $\mathbf Z_p$-rank of $D^\Delta=D_S(J_m)$ by ordinary Galois descent after rationalization. Since $t_0$ generates the augmentation ideal and represents a uniformizer of $\mathcal O$, we have
$$
        (D/p)^C=t_0^{p-2}(D/p)
           \ \simeq\ (D/t_0D)\otimes k(\beta^{-1}).                      \tag{6}
$$
Indeed $p$ generates $(t_0^{p-1})$ and multiplication by $t_0^{p-2}$ shifts the weight by $p-2$. This proves (1)–(2). For the full set of $p$-places the rational equality $\operatorname{rank}D_S(M_m)=(p-1)\operatorname{rank}D_S(J_m)$ is also the Frobenius-group Leopoldt defect relation of [Ferri and Johnston, *Applications of representation theory and of explicit units to Leopoldt's conjecture*, Corollary 5.22](https://doi.org/10.1007/s40993-026-00717-2) for $M_m$ over $F_m^\Delta$, using the vanishing of the two abelian base defects. Here (5)–(6) give the integral capitulation subgroup, its tame weight, and the one-sided case. For the generator assertion, $t_0\equiv\sigma-1\bmod(\sigma-1)^2$ and it is the weight-one projection for conjugation; in $\mathcal O$ its first-order coefficient is a unit. The bounds for $J$ now follow from [R2322](../notes/2026-12-12-a-square-root-range-of-independent-unit-logarithms-in-the-single-ramified-completion-of-a-strict-marked-field.md).

Take $m=1$. R2318 proves that $t=e_1(\sigma-1)\bmod p$ gives an isomorphism from the everywhere virtual $a$ of $J$ with $t^2a=0$ onto $e_1V(F)$, and identifies $e_1V_{\mathfrak p}(F)$ with the indicated residual Selmer group. If $u$ capitulates in its ray sense, (6) represents its restriction as $t^{p-2}\eta$ with $\eta\in e_2(D/p)$. Lift $\eta$ to an integral $\widehat\eta\in e_2D$. Then $d=t_0^{p-3}\widehat\eta$ has weight zero, belongs to $D_S(J)$, and its reduction satisfies $t d=u$, $t^2d=0$. Uniqueness of the virtual lift in R2318 identifies $d\bmod p$ with $a_x(u)$. In particular it is locally trivial at $S$. In the other direction, if $a_x(u)$ is the reduction of $d\in D_S(J)$ then $u$ restricts to the reduction of $t_0d\in D$, and its ray transfer vanishes by (5). The inverse limit of $V_{S,a}(J)$ under reduction is $D_S(J)$: the finite ordinary class group has zero Tate module and the local power conditions detect exactly the kernel on completed units. This proves (3). For $d$ independent classes, the lifts just constructed have independent reductions in $U_J/p$ by their terminal values, hence are independent over $\mathbf Q_p$. Formula (4) is the support bound of R2322 applied to these particular relations. This also proves the two-sided assertion by imposing both sets of local powers throughout.

The alternatives can be measured in the degree-$p$ field itself. In the one-sided case set $c_1=\dim e_1\ker j_{M/F}$ and define $B_x$ inside $X_S(J)[p]$ as the ray root ideals of all locally trivial first-translation virtual units of $J$. By (3) the kernel on these first-translation units is exactly the $c_1$-dimensional space just accounted for. Thus R2318 gives
$
 \dim B_x=2+\dim\Sha(E/\mathbf Q)[p]-\operatorname{rank}\lambda_x-c_1 .
$
In particular $\dim\Sha(E/\mathbf Q)[p]\le d_p(X_S(J)_{\rm tors})+c_1-1$. The sum $d_p(X_S(J)_{\rm tors})+c_1\le2$ would force the entire primary to vanish by the usual evenness for this curve. Here only the indicated weight of the capitulation kernel enters. The other defect weights, which contribute to the full dimension of $V_S(J)$, have been removed.

## Eventual constancy of the entire kernel under ideal extension

Fix $p$ and the residual marked extension $M/F$. For $S=\{\mathfrak p\}$ the ranks of $D_S(M_m)$ are bounded independently of $m$. Here are the details of the Iwasawa input. Put $F_\infty=\bigcup_m F_m$ and $M_\infty=MF_\infty$. As shown in [R2314](../notes/2026-12-12-a-degree-p-one-sided-ray-bound-for-the-original-corank-and-the-stable-and-transient-unit-norm-groups.md), the maximal pro-$p$ Galois group over $F_\infty$ unramified outside the chosen prime is a finitely generated free pro-$p$ group, and the corresponding group $H$ over $M_\infty$ is an open subgroup. In particular $H^{\rm ab}$ has finite $\mathbf Z_p$-rank. The one-sided maximal group over $M_m$ maps onto $\operatorname{Gal}(M_\infty/M_m)\simeq\mathbf Z_p$ with kernel $H$. Hence the $\mathbf Z_p$-rank of $X_S(M_m)$ is at most $1+\operatorname{rank} H^{\rm ab}$ by the abelianization sequence. On the other hand the usual one-sided idèle sequence gives
$$
       \operatorname{rank}X_S(M_m)=1+\operatorname{rank}D_S(M_m).
$$
Indeed the sum of the local degrees over the chosen place equals $[M_m:K]$, the global unit rank is $[M_m:K]-1$ and the ordinary class group is finite. This bounds the defect ranks. The two-sided defects are submodules of the one-sided defects, so they too are uniformly bounded in this same tower.

There is an explicit stopping bound for growth. Let $d$ be the generating rank of the free group over $F_\infty$ just used. R2314 gives $\operatorname{rank}_{\mathbf Z_p}\mathscr G_{\mathfrak p}(J_\infty)^{\rm ab}=d-1$, where $J_\infty=\bigcup_m J_m$. Applying the same abelianization inequality directly to $J_m$ therefore gives $\operatorname{rank}D_S(J_m)\le d-1$ for either choice of $S$. Put $k_m=F_m^\Delta$, so $J_m=Jk_m$ and $J_m/J$ is cyclic of degree $p^{m-1}$. For $m\ge2$, the quotient of the rational defect space by the subspace from $J_{m-1}$ is a direct sum of faithful rational representations of this cyclic group over $\mathbf Q_p$. Indeed invariants under $\operatorname{Gal}(J_m/J_{m-1})$ are exactly the smaller rational defect, by descent of units and localization. The degree of a faithful irreducible is $\varphi(p^{m-1})$. Thus any new ray capitulation raises the total rank in (1) by a positive multiple of $\varphi(p^{m-1})$. No growth occurs at or after any layer $m\ge2$ for which $\varphi(p^{m-1})>d-1$.

Extension on unit lattices is saturated. In fact restriction $M_m^\times/M_m^{\times p}\to M_{m+1}^\times/M_{m+1}^{\times p}$ is injective by Kummer inflation-restriction and the absence of $\mu_p$ upstairs. Thus unit reduction is injective too, which gives saturation for the inclusion of finite free completed unit lattices. The local maps are injective on completed units here (use the local logarithm and absence of $p$-torsion). Consequently
$$
    D_S(M_m)=(U_{M_m}\otimes\mathbf Z_p)\cap D_S(M_{m+1})
$$
inside the upper unit lattice, and each defect inclusion is saturated. The ranks are nondecreasing and bounded, so for all $m$ beyond one fixed $b$ all these integral lattices coincide under extension. By functoriality of (5) the identifications in (1) carry extension of ray classes to these identical inclusions of defect quotients. Norm after extension is multiplication by $p$ and each kernel is killed by $p$. This proves both eventual constancy and vanishing of norms on the eventual kernels.

If a norm-compatible sequence capitulates at an unbounded set of levels, every sufficiently high component is the norm of a capitulating component from a strictly higher level. That norm vanishes by the preceding paragraph. All components then vanish. In particular this is injectivity on inverse limits, with the stated stronger finite-level conclusion.

## Integral reflected Selmer classes really give these norm-compatible ray ideals

Let $y$ belong to the usual integral reflected Selmer group in the conjugate CM Tate line $T'$, and take $S=\{\mathfrak p\}$. Its finite Kummer condition at $\mathfrak p$ is zero by non-anomalous ordinary reduction. For both-place $S$ use an integral class strict at both $p$-places. Let $y_m$ be reduction modulo $p^m$, choose compatible generators $t_m$ of the first CM division line $T/p^m$, and contract $y_m|_{F_m}$ with $t_m$ by the Weil pairing. This gives $u_m\in V_{S,m}(F_m)$ with division action $\sigma u_m=\psi(\sigma)u_m$ in additive notation. The virtual-valuation verification is the true-layer calculation of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md): away from the old and $p$-places the class is unramified; the permutation modules of primes at those exceptional places have zero first tame component because their decomposition groups act nontrivially by $\beta$. Local powers at the chosen $S$ follow directly from the local zero class. Restriction and pairing are injective on the original finite classes, by inflation-restriction using the absence of a $G_{F_m}$-fixed vector in $T'/p^m$ (already absent modulo $p$). Thus a nonzero integral class has nonzero $u_m$ at sufficiently high levels. By (5) and $D_S(F_m)=0$, $c_m=\kappa_S(u_m)$ loses no information.

We verify the transition law rather than assume that ordinary class-group compatibility determines the local roots. Reduction from $u_{m+1}$ to precision $p^m$ is the restriction of $u_m$. On $F_{m+1}/F_m$, a generator acts on $u_{m+1}$ by $a\equiv1\bmod p^m$. As $p$ is odd,
$$
                      1+a+\cdots+a^{p-1}\equiv p\bmod p^{m+1}.
$$
Therefore the norm of $u_{m+1}$, after restriction back upstairs, equals the inclusion of $u_m$ from precision $p^m$ into precision $p^{m+1}$, given multiplicatively by raising to the $p$th power. Kummer restriction at precision $p^{m+1}$ is injective since $F_{m+1}$ has no $\mu_p$, so this is an equality downstairs. In (5) taking a $p^{m+1}$st root of a local or ideal component after raising to the $p$th power gives exactly its previous $p^m$th root. By functoriality under norm, $N_{F_{m+1}/F_m}c_{m+1}=c_m$. This proves the asserted application. The switched exponent in this verification is also relevant for the nonnormal division-point norms in [R2247](../notes/2026-12-12-three-conjugate-values-in-one-division-point-field-recover-every-truncated-usual-primary-group.md).

The upper bounds in (1) constrain true ray capitulation, and (3) detects exactly when a first-translation class has a compatible fixed-field lift. Other reflected classes survive as nonzero ray torsion after extension. Bounding the size of this surviving part uniformly enough to force the original divisible corank to vanish at infinitely many primes remains open.
