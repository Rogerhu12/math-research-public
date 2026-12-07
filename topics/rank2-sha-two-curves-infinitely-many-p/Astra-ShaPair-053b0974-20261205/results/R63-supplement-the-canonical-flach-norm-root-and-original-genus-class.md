# The Flach modular unit and the common class group quotient of the two original quartic fibres

Fix $K=\mathbf Q(i)$, a sufficiently large odd study prime $p$, and two distinct auxiliary primes $\ell,s\equiv-1\bmod1244$ of R63 with $p\parallel\ell+1$ and $p\parallel s+1$. Use the actual conductor fields $H_\ell,H_s$ of degree $p$ over $K$, their compositum $L$, generators $\sigma_q$ of $G_q=\operatorname{Gal}(H_q/K)$ and $G=G_\ell\times G_s$. Neither splitting type of $p$ in $K$ needs an ordinary hypothesis. Each auxiliary prime splits completely over $K$ in the other conductor field since its Gaussian ideal has a rational generator. For $d=137,219$ take the signed, real-rephased, integral two-conductor point $Y_d^-\in E_d^-(L)$ of R62/R63, its fixed negative companion point $G_d^-\in E_d^-(\mathbf Q)$, and the same fixed old denominator clearings. Here $E_d^-=E_{311d}$. In the $p$-local point lattice both partial norms of $Y_d^-$ vanish exactly. All original old summands, repetitions and coefficients enter this point.

There is one ideal class $c_d\in\operatorname{Cl}(L)_{G}[p^\infty]$ for each of the two original tests. We compute this common target and, with the conventions below, its actual coordinate:
$$
 \operatorname{Cl}(L)_{G}[p^\infty]\simeq\mathbf F_p,\qquad
 c_d\longmapsto 2 L_{\ell,d}(b_{s,d})
 =2\Gamma_{d,p}\bigl(L_{s,d}(P_1)L_{\ell,d}(P_2)-L_{s,d}(P_2)L_{\ell,d}(P_1)\bigr).
 \tag{1}
$$
Here $P_1,P_2$ denote the marked basis for that curve as in R63. The coordinate uses a specified prime above $\ell$, the chosen two generators and the order $(\ell,s)$. The source $c_d$ is the arithmetic Poincaré fibre at the actual pair $(Y_d^-,G_d^-)$, with the dual line if one uses the reciprocal Barsotti–Weil convention. The two sides of (1) change sign together upon reversal of that convention. The nonzero class group quotient in (1) exists for every pair under consideration. Whether the specified fibres have nonzero image for unbounded study primes remains open.

## A simultaneous global norm for the actual angular exponent

For an auxiliary $q=\ell$ or $s$, take the fixed Gaussian CM elliptic curve $E_1:y^2=x^3-x$ and all $q+1$ cyclic subgroups $C$ of order $q$. With the discriminant section of the twelfth Hodge power define the scalar
$$
 F_C=q^{12}\frac{\Delta(E_1)}{\phi_C^*\Delta(E_1/C)},\qquad
 \prod_C F_C=q^{12q}. \tag{2}
$$
Indeed on a Tate curve the multiplicative subgroup gives $\Delta(z)/\Delta(qz)$, the raw modular unit used for the graph of $T_q$ in the Flach construction. The other subgroups give $q^{12}\Delta(z)/\Delta((z+b)/q)$ with $b$ modulo $q$. The product formula for $\Delta$ gives $\prod_b\Delta((z+b)/q)=\Delta(z)^{q+1}/\Delta(qz)$, including the leading coefficient $+1$ for odd $q$. These identities of modular functions give (2) on the stated CM fibre. For each place of characteristic different from $q$, pass if necessary to a finite extension giving good reduction to the CM parent. The isogeny then extends with étale kernel and induces an isomorphism of the two integral Hodge lines. Both discriminants in integral frames are units. This proves that every $F_C$ is a $q$-unit, including at 2. No bad place of either elliptic test introduces a denominator into (2).

The projective Gaussian unit group $U_q=\mathbf F_{q^2}^\times/\mathbf F_q^\times$ acts simply transitively on these subgroups before quotienting by the global Gaussian units. The CM action on the ratios factors through the projective ring class action, and $F_{iC}=F_C$. One can see its field of definition directly: the coarse isogeny point $(E_1,C)$ is stabilized up to isomorphism by the global units, and the scalar in (2) is invariant under isomorphism. CM reciprocity gives the stated ring class action on these points. Thus one uses all $q+1$ original indices, including the identical unit-conjugate values. Choose a base line stable under complex conjugation, for instance an eigenline of its action on $E_1[q]$. For any $m\mid q+1$ prime to 6, let $H_{q,m}/K$ be the cyclic order-$m$ quotient. Multiply $F_C$ over the fibre of $1$ for $U_q\to C_m$ to get $U_{q,m}\in H_{q,m}^\times$. Equation (2) gives its norm $q^{12q}$. Choose one $A$ with $12qA\equiv1\bmod (q+1)_{(6)'}$, where the subscript removes all factors 2 and 3. Then
$$
 W_{q,m}=U_{q,m}^{A} q^{-(12qA-1)/m},\qquad
 N_{H_{q,m}/K}W_{q,m}=q,\qquad (W_{q,m})=\mathfrak q_{H_{q,m}}. \tag{3}
$$
The prime above $q$ is unique and totally ramified with residue degree one. All valuations away from it vanish by the $q$-unit calculation. Partial norms take $W_{q,m}$ to $W_{q,m'}$ for $m'\mid m$. Write $W_q=W_{q,p}$. The reduction $\xi_q=\overline{\sigma_q W_q/W_q}$ is a primitive $p$-th root in $k_q=\mathbf F_{q^2}$: it is the faithful tame uniformizer character. With arithmetic local reciprocity the image of a unit $a$ acts on this uniformizer by $\bar a^{-(q^2-1)/p}$ in the residue field. Equivalently a projective label $u$ has phase $(u/\bar u)^{(q+1)/p}$. Using reciprocity inverse for the labels inverts both the chosen generator and its phase. In particular the entire based angular coordinate $j$ is exactly
$$
 \operatorname{ind}_{\xi_q}\overline{\sigma_q^j W_q/W_q}=j .
$$
This supplies a common field element for the index used on the original quaternionic CM stars. The Heegner points themselves remain the R59–R63 points on the specified signed test. We do not transfer the classical Flach Chow correspondence to the compact quaternionic curve.

## The full single-field units and the genus quotient

Put $T=H_s$, $R=\mathbf F_p[G_s]$ and $I=\ker(R\to\mathbf F_p)$. The full group of units of $T$ modulo torsion, tensored with $\mathbf Z_p$, is a rank-one free $\mathbf Z_p[\zeta_p]$ module. Indeed it has $\mathbf Z_p$-rank $p-1$ by Dirichlet, and its norm is trivial in the torsion-free units since $K$ has only roots of unity. Here $\mu(T)$ has prime-to-$p$ order (the field is unramified above $p$ and $p$ is sufficiently large). The element $\epsilon_s=\sigma_s W_s/W_s$ generates the module. Its image modulo $\sigma_s-1$ cannot vanish: for the integral unit lattice the equality $\epsilon_s=(\sigma_s-1)v$ up to a root of unity would, after raising to the order of $\mu(T)$, force $W_s^{|\mu(T)|}/v^{|\mu(T)|}\in K^\times$, whose normalized $s$-valuation would be prime to $p$. This contradicts total ramification. The integral unit coinvariants have order $p$ after removing fixed roots (multiplication by $\sigma_s-1$ on this rational representation has determinant $p$), so the assertion also holds in the completed lattice. The ambiguous class number formula gives $\operatorname{Cl}(T)[p]=0$: the base class number is one, the product of ramification indices is $p$, cancelled by $[T:K]$, and a nonzero finite $p$-group under $G_s$ would have a nonzero invariant. This proof also works with $\ell$ in place of $s$.

Fix an embedding of $T$ at $\ell$. Identify $R$ with vectors $(a_j)_{j\bmod p}$ indexed by embeddings $\sigma_s^j$ with generator acting by cyclic shift. Put
$$
 (\lambda_\ell(x))_j=\operatorname{ind}_{\xi_\ell}
   \left(\overline{\sigma_s^j x\,\ell^{-v_\ell(\sigma_s^j x)}}^{(\ell^2-1)/p}\right),
 \qquad t_{\ell s}=\lambda_\ell(W_s).
 \tag{4}
$$
Taking out the uniformizer in this formula costs no local norm because $N W_\ell=\ell$. These are the negatives of the usual local invariants of the cyclic algebra $(L/T,\sigma_\ell,x)$, identifying $(1/p)\mathbf Z/\mathbf Z$ with $\mathbf F_p$ by its numerator. This follows from arithmetic local reciprocity and (3). Now $\operatorname{aug}t_{\ell s}=0$ since $N_{T/K}W_s=s\in\mathbf F_\ell^\times$ at $\ell$ and $p\nmid\ell-1$. Formula (3) and the full unit generator therefore give the exact image
$$
 \lambda_\ell(\mathcal O_T^\times)=R(\sigma_s-1)t_{\ell s}\ \subseteq I^2. \tag{5}
$$
This disappearance of all global unit contributions is one degree stronger than the augmentation relation.

For clarity, let $\mathcal A$ be the set of $x\in T^\times$ for which the cyclic algebra is split at every place away from $\ell$. At the other finite places the extension is unramified or split, so this condition is exactly $(x)\in N_{L/T}\mathcal I_L$ on ideals, including at $\ell$ since the residue degree there is one. The global invariant theorem and the relative cyclic algebra isomorphism give $\mathcal A/N L^\times\simeq I$ by (4). Indeed prescribed invariants supported at the $p$ places over $\ell$ and summing to zero give a Brauer class, and restriction to $L$ kills it at all places. The kernel consists of global norms. For $(x)=N\mathfrak b$ send $x$ to $[\mathfrak b]$ in the $G_\ell$ coinvariants of the class group. On each prime-orbit of the free ideal group the kernel of norm is $(\sigma_\ell-1)\mathcal I_L$. It follows, by changing a generator or an ideal representative, that the kernel of this map is precisely $\mathcal O_T^\times N L^\times$ and its image is the kernel of norm to $\operatorname{Cl}(T)$. Consequently, since $\operatorname{Cl}(T)[p]=0$ and the source quotient has exponent $p$,
$$
 \operatorname{Cl}(L)_{G_\ell}[p^\infty]\simeq I/R(\sigma_s-1)t_{\ell s},
 \qquad \operatorname{Cl}(L)_G[p^\infty]\simeq I/I^2.                 \tag{6}
$$
Our coordinate on the last quotient is $a\mapsto\sum_j j a_j$. It vanishes on $I^2$ and is nonzero on $I$, giving the displayed isomorphism with $\mathbf F_p$. Changing the chosen place cyclically shifts the vector, preserving this moment on $I$.

In class field terms take the maximal everywhere unramified abelian $p$-extension of $L$ with $G$ acting trivially on its Galois group. By (6) its degree over $L$ is $p$. It is Galois over $K$, and its group over $K$ is the Heisenberg group of order $p^3$. To see this last assertion, a larger abelian $p$-extension of $K$ unramified outside $\ell,s$ and tame at these primes is impossible: the ray class sequence over $K$ has $p$-part $C_p^2$, since $p\parallel\ell+1,s+1$ and $p\nmid(\ell-1)(s-1)$. The two inertia subgroups in the central extension have order $p$ because the upper step is unramified, and lift generators of the two distinct lines in $G$. They generate the nonabelian group together with their central commutator. For odd $p$ this gives exponent $p$ and the stated group.

## The specified Poincaré ideals and the factor two

For one of the two curves write $E^-=E^-_d$, $Y=Y_d^-$ and $G^-=G_d^-$. Pull back the rigidified Poincaré biextension along the fixed dual point $G^-$ to get the extension
$$
 1\longrightarrow\mathbf G_m\longrightarrow J\longrightarrow E^-\longrightarrow0 .
$$
We specify the polarization and sign as follows. The connecting map $H^1(F,E^-)\to\operatorname{Br}(F)$ is the Barsotti–Weil pairing with $G^-$. On the image of $H^1(F,E^-[p])$ it takes the class $v$ to $v\cup_{e_p}\delta_pG^-$, with the same Weil pairing as R63. This fixes which of the two reciprocal line bundles is used; it is equivalently the customary Barsotti–Weil/Kummer compatibility of local Tate duality, or its dual under the opposite generalized-Jacobian convention. The local equalities determine the corresponding global Brauer equality by the global invariant theorem.

Take any lift $\widetilde Y\in J(L)$ of the actual point, available by Hilbert 90. Define $A_\ell=N_{L/T}\widetilde Y\in T^\times$, since $N_{L/T}Y=0$. Changing the lift multiplies $A_\ell$ by a norm. Working throughout in the $p$-local lattices gives exactly the same $p$-primary statements when a prime-to-$p$ torsion correction is needed. There is a fractional ideal $\mathfrak b_d$ over $L$, with at most fixed prime-to-$p$ denominators in its divisor coefficients, such that
$$
  N_{L/T}\mathfrak b_d=(A_\ell),\qquad
  N_{L/H_\ell}\mathfrak b_d=(A_s),\qquad A_s=N_{L/H_\ell}\widetilde Y . \tag{7}
$$
It is the ideal of the selected generic section of the **same** arithmetic Poincaré line. At each good place its coefficient is the valuation of $\widetilde Y$ in an integral frame of the Poincaré fibre at $(Y,G^-)$. At a bad place first pass to a fixed potential-good extension of the ground field of the original elliptic curves, use the integral frame there and divide the valuation by its ramification index over the chosen place of $L$. Such extensions have fixed bounded degrees away from the studied large $p$. Further extensions multiply that valuation by the relative index, so the result is independent of the good field. The biextension laws and all Galois identifications extend over an abelian scheme with its rigidified Poincaré bundle. In particular this additive valuation takes ordinary valuations on the torus and commutes with conjugation. Summing over $G_\ell$ gives the valuation of $A_\ell$ in $L$ and, on dividing by the local ramification index, exactly the norm of the indicated divisor, including its residue-degree factors. The proof for $G_s$ uses the identical fibre. Only finitely many places contribute, and multiplying $\widetilde Y$ by a scalar changes the divisor by a principal divisor. This proves (7) and defines $c_d=[\mathfrak b_d]$ in (6) by taking its $p$-component. Equivalently one may clear the fixed denominators and then invert that factor in the target of order $p$. In particular (7) supplies the condition $A_\ell\in\mathcal A$ on its $p$-primary class. The two conductor directions are measurements of one and the same ideal.

Here is the exact Brauer calculation for (1). Let $D_s=\sum_{j=0}^{p-1}j\sigma_s^j$, and define $D_\ell$ likewise. The relative 1-cocycle $z_\ell$ on $G_\ell$ with value $Y$ on its generator is well defined by the norm-zero relation. The connecting map of $J$ on this cocycle is the cyclic algebra $(L/T,\sigma_\ell,A_\ell)$: the carry in multiplying two chosen lifts of powers of $\sigma_\ell$ is precisely $N_{L/T}\widetilde Y$. With the group actions fixed above its $D_s$-multiple is the connecting map on $D_sz_\ell$. The image of $\operatorname{res}_{T/\mathbf Q} B_{\ell s}$ in $H^1(T,E^-)$ is the **negative** of the inflation of this latter relative cocycle. Indeed choose $pX=D_\ell D_sY$. The exact cocycle of R63 is $gX-X-U_g$, where $U_{\sigma_\ell}=D_sY$ and $U_g$ is zero on $G_L$ for $g\in G_T$. Its first two terms are a coboundary in $E^-(\bar K)$. This proves the global identity
$$
  (L/T,\sigma_\ell,D_s A_\ell)
   =-\operatorname{res}_{T/\mathbf Q}
           \big(B_{\ell s}\cup_{e_p}\delta_pG^-\big)\quad\hbox{in }\operatorname{Br}(T)[p]. \tag{8}
$$
At our chosen place over $\ell$ the completed base is $K_\ell$, of degree two over $\mathbf Q_\ell$. The normalized invariant of a restricted class is multiplied by two, whereas (4) takes the **negative** of that invariant in numerator coordinates. Moreover only the singular component pairs with the finite Kummer class of $G^-$. R63(1)–(4), applied to this very $B_{\ell s}$, therefore give
$$
 \sum_j j\,(\lambda_\ell(A_\ell))_j
 =2\langle\mathcal J_{\ell,d}(\operatorname{loc}_\ell b_{s,d}),\delta_pG_d^-\rangle_\ell
 =2 L_{\ell,d}(b_{s,d}).
$$
R63(6) completes (1). Interchanging $\ell,s$ changes the signed coordinate as in R63(5). In particular a nontrivial value at either curve gives a nonzero original $b_{s,d}$ and the R60 conclusion $\Sha(E_d)[p]=0$. A generator of the abstract Heisenberg center alone provides no such value.

## The local motivic boundary before the ideal class quotient

One can retain the original point, not just its class-pairing coordinate. In Somekawa's group over $T$ take the symbol
$$
  \mathcal T_{\ell;s}=\operatorname{Cor}_{L/T}\{D_sY,W_\ell\}
           \ \in K(T;E^-,\mathbf G_m).
$$
Use the good-reduction local symbol convention $\partial\{P,u\}=v(u)\bar P$. This is also the specialization of the cycle supported at $P$ minus the origin, with coefficient $u$, in the tame-symbol description of the kernel of the norm on $SK_1(E^-)$. Proper pushforward commutes with the residue map. The unique upstairs place at $\ell$ over our chosen place of $T$ has residue degree one, and $v_L(W_\ell)=1$. Hence
$$
 \partial_\ell \mathcal T_{\ell;s}=\operatorname{red}_\ell D_sY
                   =-\operatorname{sing}_\ell B_{\ell s}(\sigma_\ell).
 \tag{9}
$$
The last equality is the actual signed CM collapse of R63(2)–(3), including the relative Frobenius, the coherent old factors and the factor $(\ell+1)/p$ already present in the point on the right. Corestriction in (9) adds no $p$.

More explicitly $D_sY$ modulo $p$ is fixed by $G_s$ since $(\sigma_s-1)D_sY=pY$. As $E^-[p](L)=0$ on the two-conductor fields, its Kummer class descends uniquely to $e_{s|\ell}\in H^1(H_\ell,E^-[p])$. The absence of invariants follows already at the large good study prime from the CM inertia and Frobenius, or from the same residual-image argument as R63 (passing to a Galois $p$-extension cannot create the first fixed vector when the invariant space was zero). The projection formula and base change for the disjoint fields give
$$
 \operatorname{res}_{T/K}\operatorname{Cor}_{H_\ell/K}
            \big(e_{s|\ell}\cup\delta_pW_\ell\big)
 =s_p(\mathcal T_{\ell;s})\quad\hbox{in }H^2(T,E^-[p](1)),
$$
where $s_p$ is the Galois symbol, ordered as $E^-$ followed by $\mathbf G_m$. The étale residue is the Kummer class of (9) over $\mathbf F_{\ell^2}$. For its $p$-torsion point $P$ choose $pZ=P$; $\mathrm{Fr}_\ell^2=[-\ell]$ gives $\mathrm{Fr}_\ell^2Z-Z=-((\ell+1)/p)P$. Thus the étale residue evaluated on arithmetic Frobenius is $+((\ell+1)/p)\operatorname{sing}_\ell B_{\ell s}(\sigma_\ell)$. The single-unit Kummer symbol and the Poincaré class calculation have different targets. Equation (8) supplies the scalar comparison of (1).

**Sources.** The original signed double-star class, its finite–singular comparison, its rational Mordell–Weil rows and the status of the horizontal nonvanishing question are in R59–R64, especially R63(1)–(6). R112, R194 and private R392 already use actual marked generalized Jacobians and rigidified Poincaré comparisons. The class group pairing is the Mazur–Tate pairing, with an integral description in J. Gillibert and C. Wuthrich, [The class group pairing and $p$-descent on elliptic curves](https://doi.org/10.1112/plms/pds044), §4. For Barsotti–Weil and the Weil-pairing comparison see J. S. Milne, [Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/adt.html), I §3. For the actual modular unit on the Hecke graph see H. Darmon and A. Pozzi, [Flach classes and generalised Hecke eigenvalues](https://www.math.mcgill.ca/darmon/pub/Articles/Research/84.DP-Flach/paper.pdf), §11 (pp. 12–13). Equations (2)–(9) concern the indicated CM specialization, first tame layers in (1), and their two specified elliptic evaluations. They do not assert an identification with the adjoint Selmer class on the fixed quartic curve.


## Source and normalization checks

The complete argument was independently read by the session root and the dedicated global reviewer. The physical cocycles and finite–singular conventions were compared with all of R63, [immutable original text](https://github.com/Rogerhu12/math-research-public/blob/6adb4e444929bab5e9815fcb3d4fb13aa400e709/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R63-the-physical-finite-singular-map-and-original-mordell-weil-bivector.md), blob 490d1f634c40d464034d9ff0aac0b6245f748345. In particular its equations (1)–(6) fix the negative sign of the singular cocycle and the normalization of the original bivector; restriction from the rational local field contributes the factor two above.

For the arithmetic line bundle, the root checked Gillibert–Wuthrich, *The class group pairing and p-descent on elliptic curves*, Proc. London Math. Soc. 106 (2013), 345–374, [DOI](https://doi.org/10.1112/plms/pds044), §§4.1–4.2 and §4.4, especially Proposition 4.3 and Lemma 4.4 in the [author text](https://www.maths.nottingham.ac.uk/plp/pmzcw/download/class_group_pairing_and_pdescent.pdf). These specify the rigidified Poincaré pairing and its possible vertical correction. The potential-good valuation construction above includes the latter correction with a denominator prime to the study prime; it does not assume that the uncorrected pairing extends over all original bad components. The Barsotti–Weil/Kummer compatibility was checked against Milne, [*Arithmetic Duality Theorems*, I §3](https://www.jmilne.org/math/Books/ADTnot.pdf), including the sign qualification in Remark 3.5. Our choice of the reciprocal line bundle explicitly fixes that convention.

The common quotient and its unramified central extension are actual fields and ideal classes. Their existence alone does not make either of the two specified Poincaré classes nonzero; the required nonvanishing is not proved here.
