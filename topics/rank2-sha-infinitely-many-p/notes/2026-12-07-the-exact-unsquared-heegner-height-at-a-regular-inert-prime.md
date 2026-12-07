# The exact unsquared Heegner height at a regular inert prime

Fix the same $389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, $P_1,P_2,P_-$ and sufficiently large $p$ as in the [integral alternating scalar theorem](2026-12-07-one-integral-alternating-scalar-for-all-original-first-heegner-derivatives.md). Put $q=p^j$, $R=\mathbf Z/q$, $T=E[q]$, $M=\mathrm{Sel}_q(E/K)^+$. Let $d$ be good, inert, prime to $7\cdot389p$, such that $q\mid d+1$ and $p\nmid a_d(E)$. Thus $p\nmid\#E(\mathbf F_{d^2})=(d+1)^2-a_d^2$. We call this the regular case at this precision. Let $L=K[d]$, $G=\langle\sigma_d\rangle=C_{d+1}$ and $\chi:G_K\to G\to R$ send $\sigma_d$ to $1$. We construct a finite group-ring height $h_d(x,P_-)$ on each $x\in M$. For the native first derivative $W_d=D_dY_d$ its Kummer descent $v_d$ satisfies the exact identity
$$
 v_d=a_d(\mu_p\bmod q)
          \{h_d(P_1,P_-)P_2-h_d(P_2,P_-)P_1\}
                    \quad\hbox{in }H^1(K,T).
\tag{1}
$$
In particular this covers the case $p>2\sqrt d$, $p\mid d+1$, $a_d\ne0$. The identities used here compare the *unsquared* actual points and determine their sign with the conventions below. There is no prior finiteness hypothesis on the usual primary group.

## The two coefficient modules and their local finite lifts

Set $A=R[\varepsilon]/(\varepsilon^2)$. Let $T_\pm=T\otimes_R A$ with the diagonal action given by $\rho_T(\gamma)(1\pm\chi(\gamma)\varepsilon)$. Each has reduction $T$ and kernel $\varepsilon T$. Pair $T_+$ with $T_-$ by the Weil pairing extended using multiplication in $A$; the nonconstant twists cancel. Write the values additively in $\mu_q\otimes_R A$.

For each sign first use the full coefficient module $B_\pm=T\otimes_R R[G]$, with group-ring action by $[\gamma|_L]^{\pm1}$. Its quotient map to $T_\pm$ sends $[\sigma_d]\mapsto1+\varepsilon$ for both signs. Under Shapiro, its local cohomology is the direct sum over $w\mid v$ of the $T$-cohomology over $L_w$; the negative convention reverses the group labels. Call the images in $H^1(K_v,T_\pm)$ of the direct sums of the **actual finite Kummer subgroups** over $L_w$ the induced finite subgroups. On reducing to $T$, the map on Kummers is the sum of point norms.

These norms cover $E(K_v)/q$ at every place. At $v\mid d$ even the base group modulo $q$ is zero, since the residue group has prime-to-$p$ order and multiplication by $q$ is invertible on the formal kernel. The same is true upstairs: the extension is totally ramified, with unchanged residue field. At every other finite place the extension is unramified. On a connected special fiber the norm for finite residue fields is surjective: Lang gives vanishing of cyclic $H^1$ by inflation–restriction, and for a finite cyclic module the norm cokernel and $H^1$ have equal orders. Lift first on the smooth Néron model, then correct each successive formal term using the surjective finite-field trace on its additive graded piece. Completeness gives a norm on the connected Néron subgroup, including when the residue characteristic is $p$ or the extension degree is divisible by $p$. The component group at $389$ has order prime to $p$; all other reductions are good. At the complex place there is no finite obstruction. In particular the same local norm argument applies to any finite Selmer class after choosing its local point representative. At the ramified place we only need surjectivity **modulo $q$**; no integral prime-to-$p$ norm claim there enters the construction.

The $A$-valued local invariant of the cup of an induced finite plus and an induced finite minus lift is zero, in both coefficients. One can see this before quotienting $R[G]$. For any $s\in G$, extracting the coefficient of $[s]$ from the group-ring-valued Weil pairing gives the Shapiro pairing of the first module with an $s$-translate of the second: on basis vectors it is zero unless their labels multiply to $s$. Thus on local cohomology its invariant is the sum over $w\mid v$ of invariants of cups over $L_w$, with one translated label, by the Shapiro cup-product formula and $\operatorname{inv}_{K_v}\operatorname{Cor}_{L_w/K_v}=\operatorname{inv}_{L_w}$. Each term vanishes by self-orthogonality of the local Kummer subgroup. This argument involves **no division by** $[L_w:K_v]$. Quotienting the group ring gives the asserted orthogonality in $A$.

## The global lift, its possible local defects, and the height

For $x\in M$ there exists a global class $\alpha\in H^1(K,T_+)$ reducing to $x$. Indeed its obstruction in $H^2(K,T)$ is locally zero by the preceding local lift construction. The localization kernel $\Sha^2(K,T)$ is dual, by global Poitou–Tate duality for a finite module, to $\Sha^1(K,T^\vee(1))$. The principal polarization identifies $T^\vee(1)$ with $T$. A locally trivial $T$-class restricts to a homomorphism on $G_{K(E[q])}$, which must be zero by Chebotarev applied over $K(E[q])$: all its finite unramified Frobenius evaluations vanish because its restrictions at every place vanish. Its inflation term is also zero since the full linear image contains the central scalar $2$ and Sah's lemma kills its $H^1$ with coefficients in $T$. This proves the required vanishing of the kernel and existence of the global lift. The global lift is only a cohomology lift; it is not required to satisfy induced finite conditions.

At each $v$ take an induced finite lift $\eta_v\in H^1(K_v,T_-)$ of the $q$-Kummer of $P_-$. Define
$$
 h_d(x,P_-)=\sum_v\iota_q\operatorname{inv}_{K_v}
             [\varepsilon]\big(\alpha_v\cup\eta_v\big),
 \qquad \iota_q(a/q\bmod\mathbf Z)=a\bmod q .
\tag{2}
$$
The constant term of every cup has zero invariant by the usual finite local condition. Only finitely many terms have a nonzero $\varepsilon$ coefficient: away from $p,d$ and the fixed bad or ramified places, both classes are unramified and their cup has zero invariant. The same assertion holds if a different induced finite lift is chosen. In detail, two choices differ by an image from $\varepsilon H^1(K_v,T)$, by the local long exact sequence. Pairing that difference with $\alpha_v$ uses only its reduction $x_v$. We may replace $\alpha_v$ for this difference by an induced finite lift of $x_v$, which exists; the cup of that lift with each choice is zero by the local orthogonality just proved. No injectivity of the map on the $\varepsilon$ submodule is needed. Changing the global lift of $x$ adds an image from $\varepsilon H^1(K,T)$ and changes the sum by the ordinary global sum of cup invariants against the global point $P_-$, which is zero. This proves that (2) is well-defined and $R$-linear in $x$.

## The actual mixed conductor in the first augmentation quotient

Let $r\ne d$ be a Kolyvagin prime of depth $j$ in the notation of the scalar theorem, so $q\mid r+1,a_r$. Over $H_{dr}$ take $D_rY_{dr}$. Modulo $q$ it is invariant under $G_r$ since
$$
            (\sigma_r-1)D_rY_{dr}=n_rY_{dr}-a_rY_d .
$$
Its Kummer descends uniquely to a class $b\in H^1(L,T)$, since $E(H_{dr})[q]=0$. It satisfies the finite local conditions over $L$ away from $r$: the point Kummer upstairs descends over an unramified extension locally, by the connected-Néron argument in the [transfer theorem](2026-12-07-from-an-original-second-heegner-value-to-a-positive-density-of-first-derivatives.md). Shapiro for $B_+$, followed by its map to $T_+$, gives a global $\alpha_r$. Its augmentation is $a_d v_{r,j}$: after restriction to $H_{dr}$ it is the norm in the $d$-coordinate of the actual point, which is $a_d D_rY_r$. Restriction from $K$ to $H_{dr}$ is injective by absence of $q$-torsion. The localizations of $\alpha_r$ are induced finite away from $r$, so all those terms of (2) vanish.

The prime of $K$ over $r$ splits completely in $L$. Using a chosen place there, the positive Shapiro convention on restriction gives the full tuple $\sum_{i=0}^{n_d-1}\sigma_d^i b\otimes[\sigma_d^i]$. Each localization is purely transverse at $r$, with inertia value $F_r C_r(\sigma_d^iY_d)$ by the original Heegner reduction relation. Reducing $[\sigma_d^i]$ to $1+i\varepsilon$ makes the constant coefficient zero because $N_dY_d=a_dY_1=0$; the linear coefficient is exactly $\mathcal T_{r,j}(\operatorname{loc}_r v_d)$ because the weighted sum is $W_d$. At $r$ the modules $T_\pm$ have no local twist. Consequently the only term in (2) is the finite–singular evaluation already used to define the common scalar:
$$
                     a_d h_d(v_{r,j},P_-)=L_{r,j}(v_d).
\tag{3}
$$
Here $v_d\in M$ descends and is finite already from $Y_1=0$; its complete local class at $d$ is zero. The Shapiro tuple retains every prime-to-$p$ label of the $d+1$ circle.

Recall that $v_{r,j}=A_jL_{r,j}$ and that $A_j$ is skew-symmetric on $M^\vee$. All the $L_{r,j}$ with $r\ne d$ span $M^\vee$; excluding a fixed prime does not affect the positive-density Chebotarev proof. With $h=h_d(-,P_-)\in M^\vee$, (3) yields
$$
 L_{r,j}(v_d)=a_d h(A_jL_{r,j})=-a_d L_{r,j}(A_j h).
$$
Spanning gives $v_d=-a_d A_j h$. Inserting the matrix of $A_j$ on the actual rational point plane proves (1). Reversing the sign convention for $\chi$ reverses the signed height and the corresponding choice of $D_d$ simultaneously. This proof uses the full group-ring height (2) and does not identify it with any differently normalized numerical height.

The complementary local hypotheses are significant. The scalar is measured at $r$ where $E[q]$ is completely rational over the quadratic residue field; formula (1) applies at $d$ where that residue group has order prime to $p$. The two are compared by the *same* point of conductor $dr$. The [earlier non-core Bockstein](../results/R1084-genuine-first-bockstein-on-the-old-noncore-cyclic-field.md) analyzes another local condition and a calibrated old field. No nonvanishing of $\mu_p$ across study primes is assumed or follows from (1) alone.