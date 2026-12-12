# R2371 — Free primary Tate–Shafarevich modules and simultaneous corestriction of the original Selmer group in a selected ring class tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-free-primary-tate-shafarevich-modules-and-simultaneous-corestriction-of-the-original-selmer-group-in-a-selected-ring-class-tower.md)。以下保留全部证明正文。

# Free primary Tate–Shafarevich modules and simultaneous corestriction of the original Selmer group in a selected ring class tower

Fix a sufficiently large prime $r$ in the density-one set of [the toric cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md). Let $E=E_{225}$, $K=\mathbf Q(\sqrt{-3})$. Use the minimal nonzero true toric augmentation degree $\kappa<r-1$, the character $v$ of degree $r$ with this order, its cyclic extension $C/K$, and the fixed abelian variety $A=\ker(\operatorname{Res}_{C/K}E\to E)$ in [the elementary tower and length formula](../notes/2026-12-12-an-infinite-elementary-ring-class-tower-with-one-fixed-rank-zero-norm-kernel-exact-primary-lengths-and-cohomologically-trivial-descent.md). Put $\mathcal O=\mathbf Z_r[\zeta_r]$, choose a generator $s$ of $\operatorname{Gal}(C/K)$ and write $\pi=s-1$ on $A$. For a number field $F$ containing $K$ put $M(F)=\Sha(A/F)[r^\infty]$.

There is a choice of the infinite elementary anticyclotomic ring class tower in that formula with the following additional property. For every finite subextension $F/K$ in the tower, with $G=\operatorname{Gal}(F/K)$, there are isomorphisms
$$
 \begin{split}
 M(F)&\simeq M(K)\otimes_{\mathbf F_r}\mathbf F_r[G],\\
 \operatorname{Sel}_r(E/F)&\simeq
             \operatorname{Sel}_r(E/K)\otimes_{\mathbf F_r}\mathbf F_r[G].
 \end{split}                                                     \tag{1}
$$
The first is $\mathcal O[G]$-linear, the second $\mathbf F_r[G]$-linear. In particular the entire usual primary group $M(F)$ is killed by $r$ and is free of rank $2\kappa$ over $\mathbf F_r[G]$. Both formulas can be chosen compatibly with the quotient maps on group rings for corestriction and the sums over fibers for restriction. At every stage the corestriction of $M(F)[\pi^a]$ is onto in every exponent $a$. Hence the whole list of cyclotomic elementary divisors over the base survives in the individual regular representations. The second formula concerns the full original $r$-Selmer group, including its rational point classes. Both isomorphisms can also intertwine complex conjugation, with inversion on the group-ring basis. If $F^+$ is the degree-$[F:K]$ field fixed by a reflection and $B/\mathbf Q$ is the reflection form of $A$, this gives
$
 \begin{split}
 \dim_{\mathbf F_r}\Sha(B/F^+)[r^\infty]&=\kappa [F^+:\mathbf Q],\\
 \dim_{\mathbf F_r}\operatorname{Sel}_r(E/F^+)&=
           [F^+:\mathbf Q]\,\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q).
 \end{split}                                                     \tag{7}
$
The primary group in the first line is killed by $r$.

## A finite cohomological calculation with arbitrarily many fresh prime variables

Here is the lifting argument used to select each cyclic step. Work over a fixed finite layer $F$. Let $D$ be one of the finite Galois modules $A[\pi^a]$, $1\le a\le e=r-1$. These are $\mathbf F_r$-spaces since $r$ is a unit times $\pi^e$ in the cyclotomic order acting on $A$. Include all places above $r$, bad places of $A$ and $E$, and the previously marked primes in a fixed finite set $\Sigma$. Include archimedean places, all complex. All candidate characters are restricted from $K$ and vanish on the decomposition groups at $\Sigma$. The auxiliary variables are independent order-$r$ characters at arbitrarily many fresh regular split rational primes $q$. Require $q$ to split in $C$ and in $F$ with Frobenius $-1$ on $E[r]$. This choice, and the linear restrictions to make the variable character vanish at $\Sigma$, are as in the elementary tower construction. Let $T$ consist of all places of $F$ over these fresh primes, whether the character eventually ramifies there or not.

At a place in $T$ the module $D$ is unramified with Frobenius $-1$, since $A$ splits as a power of $E$ there, and the residue cardinality is $1$ modulo $r$. The same holds for its Tate dual. Thus its local cohomology vanishes in degrees zero, one and two. For degree one this follows from the unramified term and the Frobenius-fixed part of $\operatorname{Hom}(I,D)$, for tame inertia $I$ at residue characteristic different from $r$. Degree two follows by local duality. The same proof holds over every local extension of degree dividing $r$ arising here, since $r$ is odd. For a filtered module with graded pieces $D$ the local vanishing also follows by successive exact sequences.

Write a candidate additive character as $\chi:G_{F,\Sigma\cup T}\to\mathbf F_r$, where the global Galois group allows ramification in the indicated sets. Set $R=\mathbf F_r[t]/t^r$. Give $D\otimes R$ the action
$$
       g(d\otimes h)=g(d)\otimes \exp(t\chi(g))h,\qquad
       \exp(z)=\sum_{j=0}^{r-1}z^j/j!.
                                                               \tag{2}
$$
The exponential has the additive multiplication law modulo $t^r$. If $\chi\ne0$, the character cuts out $F_\chi/F$ of degree $r$. Its actual generator in the group ring acts by multiplication by $\exp(t)$ after choosing the quotient coordinate $\chi=1$. Because $\exp(t)-1$ has linear coefficient one, (2) is the regular induced module from $D|_{G_{F_\chi}}$ (the diagonal tensor identity). In particular reduction to $t=0$ induces **corestriction** under Shapiro. The additive parameter $\chi$ has thus been attached to the multiplicative group-ring character, including all its terms up to degree $r-1$.

Use the following explicit cochain complex to impose the Kummer local conditions. Start with the continuous global cochains of $G_{F,\Sigma\cup T}$ on $D$. At each place $u\in\Sigma$ write $L_u$ for the local isogeny Kummer subspace in $H^1(F_u,D)$ and $U_u^\bullet$ for the two-term complex of local zero-cochains and local one-cocycles representing $L_u$, with the usual differential. Form the shifted cone of
$$
 C^\bullet(G_{F,\Sigma\cup T},D)\ \oplus\!
        \bigoplus_{u\in\Sigma} U_u^\bullet
    \ \longrightarrow\!
        \bigoplus_{u\in\Sigma} C^\bullet(F_u,D)
                                                               \tag{3}
$$
using restriction minus inclusion. Its $H^1$ is precisely the isogeny Selmer group: the local degree-zero terms have the full invariants, the places in $T$ have zero local $H^1$, and at all other good places of residue characteristic different from $r$ the isogeny Kummer image is the unramified subgroup. This last identity follows by étaleness of the isogeny on good reduction and Lang's theorem over the residue field.

Replace the global coefficients by (2) and tensor the local terms in (3) with $R$, using $\chi=0$ locally at $\Sigma$. At $T$ even the filtered twisted module is acyclic. Shapiro for the nonzero $\chi$ identifies $H^1$ of the resulting complex with the actual $\pi^a$-Selmer group over $F_\chi$. At $\Sigma$ the extension splits completely and the local subspace is the direct sum of the original Kummer spaces on the split factors. Away from $\Sigma\cup T$ the covers are unramified and the good reduction Kummer conditions on both sides correspond. At $T$ the local Selmer subspace is zero also over $F_\chi$ by the local calculation. Evaluation at $t=0$ is therefore corestriction of **Selmer groups**.

For fixed $D,F,\Sigma$, the dimensions of $H^1$ and $H^2$ of (3) are bounded independently of $T$. In fact the global unramified cohomology groups in degrees one and two are unchanged on adjoining these allowed ramification primes. The localization sequence for increasing $\Sigma$ has residue terms $H^{i-2}(k_u,D(-1))$ and $H^{i-1}(k_u,D(-1))$ in comparing degree $i$. These vanish since Frobenius acts by $-1$ and $|k_u|\equiv1\bmod r$; negative-degree terms are zero. Equivalently the relative local cone compares inertia-unramified and full local cochains, both acyclic here. The local terms in (3) at $\Sigma$ are fixed and all the indicated undeformed groups are finite-dimensional. This uniform bound permits the number of independent fresh characters to grow while the number of obstructions remains fixed.

Write the differential of the deformed cone on the unchanged cochain vector spaces tensored with $R$ as
$$
                 d_\chi=d_0+\sum_{j=1}^{r-1}t^j d_j(\chi).
$$
The terms $d_j$ depend homogeneously on the fresh character variables in degree $j$. In the inhomogeneous cochains only the first term of the global differential changes, with factor $\chi(g)^j/j!$ from (2); the restriction maps and the local terms are unchanged. For a cocycle $y_0$ representing one desired Selmer class, choose a linear map $h:C^2\to C^1$ which is a right inverse of $d_0$ on its boundaries, and a linear map $p:C^2\to H^2$ inducing the canonical map on cycles. Such extensions exist over $\mathbf F_r$. In succession form
$$
 z_j=\sum_{i=1}^j d_i(\chi)y_{j-i},\qquad
 o_j=p(z_j),\qquad y_j=-h(z_j) \qquad (1\le j<r).
                                                               \tag{4}
$$
Each coordinate of $o_j$ is homogeneous of degree $j$. This remains true even before any of the lower obstructions are set to zero, by linearity of $h,p$ and (2). If all earlier obstructions vanish then $d_\chi^2=0$ shows $d_0 z_j=0$, and $o_j=0$ allows $y_j$ to solve the next coefficient equation. Thus simultaneous vanishing of the finitely many coordinates makes $\sum_j t^j y_j$ a true Selmer lift of the specified class. Continuous cochains cause no finiteness assumption on cochain dimensions in this construction: all fixed input cochains and all outputs of the linear selections already belong to the cochain vector spaces. Polynomial expressions in finitely many variables have finitely many cochain coefficients.

Apply (4) to a basis of the Selmer group for each of the $e$ finite modules, using the corresponding local conditions. The total sum of degrees of the required equations is bounded by
$$
 \frac{r(r-1)}2\sum_{a=1}^{e}
             \dim H^1((3)_a)\,\dim H^2((3)_a),
                                                               \tag{5}
$$
uniformly in the number of fresh variables. Impose also the old splitting equations. On their kernel the dimension of the variable space decreases by at most their fixed number. In this kernel impose the coefficient equations for $H(v+b+t\chi)=H(v+b)$ for each $b$ in the preceding character space, where $H$ is the degree-$\kappa$ initial form. The same multiplicative specialization $1+T_q\mapsto(1+T)^{\chi_q}$ as in the elementary tower justifies its use on angular directions. These additional equations again have bounded degree sum independent of the number of fresh primes. Choose enough variables. All equations are homogeneous of positive degree and zero is a solution. Chevalley–Warning gives a nonzero common solution, whose restriction to $G_F$ remains nonzero by ramification at a fresh prime splitting in $F$. This establishes simultaneous corestriction-surjectivity for these actual Selmer groups and preserves the exact toric length at the new stage.

## The entire primary group and the original elliptic Selmer group

Iterate over $F_0=K\subset F_1\subset\cdots$. The local splitting requirements include all old conductor primes also at later steps. For every layer $D$ the previous length formula and control give
$$
        \log_r|M(D)|=2\kappa[D:K],\qquad M(K)=M(D)^{\operatorname{Gal}(D/K)}.
                                                               \tag{6}
$$
The base $M(K)$ is killed by $r$: its two eigenspaces for $K/\mathbf Q$ correspond to the reflection norm kernel over $\mathbf Q$ and its quadratic twist. They are isomorphic at $r$ by the degree-a-power-of-three CM isogeny. The first is killed by $r$ by its real endomorphism order and the strict bound $\kappa<r-1$ in the toric cardinality calculation, applied to the true support of $v$. At all levels $A(D)$ and its dual point group are finite of order prime to $r$. Hence the isogeny Kummer sequence identifies
$$
              \operatorname{Sel}_{\pi^a}(A/D)=M(D)[\pi^a]
$$
for each $a$. The two sides agree functorially for restriction and corestriction. We may therefore lift generators with preservation of their annihilators.

Decompose the finite $\mathcal O$-module $M(K)$ as the direct sum of cyclic blocks generated by $z_i$ with annihilators $\pi^{a_i}$, where $a_i\le e$. Lift each $z_i$ to $y_i\in M(F_n)[\pi^{a_i}]$ by the composites of the surjective corestrictions above. Map the generator of its identity-slot block to $y_i$ and use the Galois action for the other slots. This is a well-defined $\mathcal O[G]$-linear map from the first right side of (1) to $M(F_n)[r]$. Its restriction to the $G$-invariants sends the norm copy of each base element to its restriction by $\operatorname{res}\operatorname{cor}=\sum_{g\in G}g$. It is injective there by (6). Every nonzero submodule of a finite $\mathbf F_r[G]$-module for an $r$-group has nonzero invariants, by nilpotence of the augmentation ideal. The whole map is therefore injective. Its cardinality is already the full order of $M(F_n)$ by (6), which proves the first formula including the exponent assertion. One can choose the lifts recursively with $\operatorname{cor}(y_i^{(n+1)})=y_i^{(n)}$. This gives the stated compatibility, by the quotient and norm formulas for the group ring. Taking subgroup invariants using (6) then gives the same claim at all finite intermediate fields, including non-coordinate subspaces.

Finally there is a canonical identification of the original elliptic Selmer group with $M(D)[\pi]$. Over $D$ the cyclic extension $CD/D$ has degree $r$. Write $R_C=\operatorname{Res}_{CD/D}E$. The map $s-1$ on the cyclic permutation lattice induces an integral isomorphism $R_C/E\simeq A$ from the quotient by the diagonal to the augmentation lattice. Thus $\pi:A\to A$ is the composite of the natural polarization $A\to R_C/E$ with this isomorphism, with diagonal kernel $E[r]$. The group $A(D)$ of order prime to $r$ gives the global injection $H^1(D,E[r])\to H^1(D,A)$ onto the kernel of $\pi$.

The norm $E(CD\otimes_D D_u)\to E(D_u)$ is locally onto at every place. At a conductor prime of $C$ the field $D$ splits and $E$ has good reduction with no $r$ in the residue-field order. At the freshly marked primes $C$ splits. At all remaining places of good reduction use the unramified norm via Lang and successive formal traces. At the old bad places the unramified norm is onto on the identity component by the same argument, and the geometric component groups have order prime to $r$; the diagonal multiple by $r$ covers the component quotient. The complex places split. The diagonal map of the $r$-multiplication sequence to the norm sequence now makes every local elliptic Kummer class vanish in $H^1(D_u,A)$. Conversely, if it vanishes there then its image in $H^1(D_u,E)$ restricts to zero over $CD$, which implies it was zero by local Tate duality and the same norm surjectivity. The global injection consequently identifies the entire $\operatorname{Sel}_r(E/D)$ with $M(D)[\pi]$, respecting both restriction and corestriction. Taking the $\pi$-annihilator in the first formula of (1) proves the second.

To check reflection descent, write $c$ for a compatible complex conjugation, using the rational reflection form $B$ of $A$. It acts on $\mathcal O$ by $\zeta_r\mapsto\zeta_r^{-1}$, so preserves every $\pi^a$-annihilator. The choices of generators and lifts above give compatible $\mathcal O$-linear maps $u_n:M(K)\to M(F_n)$ with $\operatorname{cor}_{F_n/K}u_n=1$. Replace each by $(u_n+c u_nc)/2$. These maps remain $\mathcal O$-linear and compatible with corestrictions, and now intertwine the two reflection actions. The preceding injectivity and length proof applies unchanged to their $G$-translates. Thus $c$ acts as its base action on the coefficients and inversion on the group-ring basis. The diagonal injection $E[r]\to A$ descends from $\mathbf Q$; its induced identification of the elliptic Selmer group with the $\pi$-kernel is reflection equivariant even though $c\pi c^{-1}=-s^{-1}\pi$.

On taking invariants under this order-two group one gets the ordinary primary and Selmer groups over $F^+$, by restriction, corestriction and the degree prime to $r$ (for the Selmer group these preserve Kummer classes). In the identity slot the dimension of the fixed space is half the base dimension for both modules: multiplication by the CM endomorphism $\sqrt{-3}$ is invertible at $r$ and anticommutes with $c$, interchanging the two base eigenspaces. Each of the other $(|G|-1)/2$ pairs of slots contributes a full copy of the base coefficient space. This proves (7) and provides the actual restriction and corestriction model also on taking reflection invariants.

In particular the inverse limits along the countable tower for corestriction are $M(K)[[\Gamma]]$ and $\operatorname{Sel}_r(E/K)[[\Gamma]]$ in the sense of these compatible group-ring modules, with $\Gamma=\varprojlim\operatorname{Gal}(F_n/K)$. The dimensions of the base Selmer groups still enter (1). The construction determines how those groups lift on the selected tower and leaves open whether the original rational Selmer group has its minimum dimension for infinitely many $r$.
