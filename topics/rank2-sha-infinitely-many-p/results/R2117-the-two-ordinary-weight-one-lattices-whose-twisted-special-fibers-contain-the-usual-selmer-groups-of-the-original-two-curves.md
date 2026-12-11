# R2117 — The two ordinary weight-one lattices whose twisted special fibers contain the usual Selmer groups of the original two curves

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-two-ordinary-weight-one-lattices-whose-twisted-special-fibers-contain-the-usual-selmer-groups-of-the-original-two-curves.md)。以下保留全部证明正文。

# The two ordinary weight-one lattices whose twisted special fibers contain the usual Selmer groups of the original two curves

Let $K=\mathbf Q(\sqrt{-3})$, $\delta^2=-3$, $A:y^2=x^3+225$, $B:y^2=x^3-200$, and $\eta=\psi_A/\psi_B$ with splitting field $F=K(\sqrt[3]{3},\sqrt{-2})$. For every sufficiently large rational prime $p$ completely split in $F$, there are two special fibers of lattices on an actual non-CM ordinary eigencurve branch, restricted to $G_K$ and twisted by a fixed Hecke character. One has an exact sequence
$$
    0\longrightarrow V_A\longrightarrow D_{AB}
        \longrightarrow V_B\longrightarrow0
    \tag{1}
$$
for the fixed CM Tate lines of the two elliptic curves. Its nonsplit class spans the weight-zero line of R2105. The other has the reverse factors and conjugate extension class. In terms of the Bloch–Kato kernel defined with $B_{\rm cris}$ at the two $p$-adic places, one has the exact sequence
$$
 0\longrightarrow S_A\longrightarrow S(D_{AB})
 \longrightarrow S_B^{\rm str}
 \xrightarrow{\ d_{AB}\ }S_{A^\vee(1)}^\vee .
 \tag{2}
$$
Here $S_A,S_B$ use the usual local conditions on the true CM Tate modules, $S_B^{\rm str}$ means zero local restriction at the finite places in the defining set, and the final dual denotes the vector-space dual. The reverse fiber interchanges $A$ and $B$. All representations and dimensions below may be extended from $\mathbf Q_p$ to a finite coefficient field $k$ containing the values of the fixed finite characters and the selected realization. The assertions descend or extend by faithful scalar extension. A bound $\dim S(D_{AB})\le2$ implies that the usual $p$-primary Tate–Shafarevich group of $A/\mathbf Q$ is finite; the reverse bound suffices for $B/\mathbf Q$. The eigencurve theorem provides both carriers, a nonzero first-order Katz invariant, and the class of the extensions. It gives no such upper bound by itself.

## Fixed weight one and weight two forms

There is a fixed finite-order ring-class character $\chi$ with $\chi^c=\chi^{-1}$ and $\chi^2=\eta$. For the cubic part of $\eta$ take its square. For its quadratic part $\varepsilon=\chi_{-2}|_{G_K}$ use the pro-two ring-class quotient at 2. Since $h_K=1$, 2 is inert, and $\mu_3$ has odd order, this quotient is the pro-two part of $\mathcal O_{K,2}^\times/\mathbf Z_2^\times$, with global roots of unity removed. It is a finitely generated compact $\mathbf Z_2$-module of rank one by the logarithm on sufficiently deep units. Its torsion has order two: $y\mapsto y/\bar y$ embeds the quotient into the norm-one elements, whose finite roots have two-part $\{\pm1\}$. The nontrivial class is given by $\delta/\bar\delta=-1$. The local character is $\chi_{-2}\circ N_{K_2/\mathbf Q_2}$ and its value on $\delta$ is $\chi_{-2}(3)=1$. Thus it factors through the free $\mathbf Z_2$ quotient and has a continuous fourth-order square root there. This gives a finite conductor, and composing with the ring-class reciprocity map gives the square root on ideals. In particular this is an actual character, not a choice of square roots of Frobenius values. The two-primary conductor of this square root has exponent four: $\varepsilon$ is nontrivial on $1+4\mathcal O_{K,2}$ and trivial on $1+8\mathcal O_{K,2}$ by the norm modulo 8. Squaring carries $1+2^i\mathcal O_{K,2}$ onto $1+2^{i+1}\mathcal O_{K,2}$ for $i\ge2$. These observations prove both claims on its conductor. The product with the cubic square root has order twelve.

Put $\Xi=\psi_B\chi$. Its theta series $f_\Xi$ is a fixed weight-two cuspidal CM newform, and $g=\theta_\chi$ is a fixed cuspidal weight-one form ($\chi\ne\chi^c$). For the attached representations, in the arithmetic Tate convention, the induction identity over $\mathbf Q$ gives
$$
 \operatorname{Ind}_K^{\mathbf Q}\Xi\ \otimes\
 \operatorname{Ind}_K^{\mathbf Q}\chi
 =\operatorname{Ind}_K^{\mathbf Q}(\Xi\chi)\oplus
  \operatorname{Ind}_K^{\mathbf Q}(\Xi\chi^c)
 =V_p(A)\oplus V_p(B).
 \tag{3}
$$
This identity uses the same embedding for both characters, and the two factors on the right have their original Euler factors as Galois representations. In particular there is no change of Tate weight and no other elliptic summand. The comparison works over $k$ without claiming the individual theta series have rational coefficients. At primes completely split in $F$ the two $p$-roots of $g$ coincide, because $\chi/\chi^c=\eta$ is trivial on the decomposition group. The Hecke conductor of $\chi$ is fixed; discard its primes. This is a positive-density set of study primes.

Apply Betina–Dimitrov, *Geometry of the eigencurve at CM points and trivial zeros of Katz $p$-adic L-functions*, Adv. Math. **384** (2021), 107724, arXiv:1907.09422, Theorem A, Theorems 3.3, 3.7 and 4.8. Their anti-cyclotomic character is precisely $\chi/\chi^c=\eta$, or its inverse upon changing the CM refinement. The point lies on a component not having CM by $K$. On restriction to $G_K$ there are two ordinary lattices for the same generically irreducible trace, whose residual characteristic-zero representations are the two opposite indecomposable extensions of $\chi,\chi^c$. Their §2.1 and §2.3 normalize each one-dimensional extension line by its value on inertia at the chosen $p$-place. The uniqueness of $H^1(K,\eta)$, together with the nonzero inertia of the class in R2105, identifies its projective class with that source's $\alpha_p$. Twisting the two lattices by $\Xi$ gives (1) and its reverse. The other class is proportional to the conjugate of $\alpha_p$; the proportionality does not affect (2). The published theorem also gives a simple trivial zero for the Katz anti-cyclotomic function of at least one of $\eta,\eta^{-1}$. These are functions of the finite Artin characters. The original elliptic functions have characters $\psi_A,\psi_B$.

One must restrict to $G_K$ **before** choosing these two lattices. The actual weight-one Artin representation of $G_{\mathbf Q}$ is irreducible and restricts to $\chi\oplus\chi^c$ in its usual Artin realization. A nonsplit specialization here comes from a change of lattice after restriction on the generically non-CM branch. Nor is there a single ordinary filtration on the full weight-one local eigencurve algebra at this irregular point.

## The non-de Rham local computation

At each $v\mid p$, the contributing constituents in (1) agree on $G_{K_v}$, since $\eta$ is locally trivial. Write this common crystalline line as $L=\nu\chi_{\rm cyc}^a$, where $\nu$ is unramified, $a=1$ at the connected place and $a=0$ at its conjugate (Tate-module convention). The crystalline Frobenius on $D_{\rm cris}(L)$ is different from 1: at $a=1$ its valuation is $-1$; at $a=0$ the unit-root Frobenius or its inverse is not $1$, by the good-prime Weil bounds on complex absolute values. There are no local invariants. At these places $D_{AB}=L\otimes J$, where $J$ is unipotent and its extension cocycle on inertia is a nonzero multiple of $\log_p\chi_{\rm cyc}$. For both places this follows from the two nonzero unit logarithms in R2105 (6), or the nonzero slope of Betina–Dimitrov §1. The unramified summand of the additive cocycle has zero Sen operator. The operator on $J$ is therefore a single nontrivial nilpotent Jordan block. Its only Hodge–Tate period of weight zero is the subline. This also follows using the Tate–Sen calculation that $\log_p\chi_{\rm cyc}$ represents a nonzero class in $H^1(G_{\mathbf Q_p},\mathbf C_p)$, while an unramified additive character is a coboundary in $\mathbf C_p$.

In particular $D_{\rm cris}(D_{AB})=D_{\rm cris}(V_A)$. There is already one crystalline dimension from that subline. Two such dimensions would make $D_{AB}$ crystalline and hence Hodge–Tate, contrary to the Sen operator. For the other term of the fundamental sequence calculate directly
$$
 t'(D_{AB})=H^0(K_v,D_{AB}\otimes (B_{\rm dR}/B_{\rm dR}^+)).
$$
An invariant with maximal pole $j\ge1$ has a nonzero leading term in $(D_{AB}\otimes\mathbf C_p(-j))^{G_{K_v}}$. By the operator just computed this is possible only for $j=a$, and then has dimension one from $V_A$. For $a=0$ there are no poles. For $a=1$ all periods lie in the first quotient $t^{-1}B_{\rm dR}^+/B_{\rm dR}^+=\mathbf C_p(-1)$, so the subline supplies the entire space. Thus $t'(D_{AB})=t'(V_A)$ at both places. This argument never identifies $t'$ with the de Rham tangent space by a comparison theorem for de Rham representations.

For completeness the fundamental period sequence used here is
$$
 0\longrightarrow\mathbf Q_p\longrightarrow B_{\rm cris}
 \xrightarrow{(1-\varphi,\ {\rm can})}
 B_{\rm cris}\oplus B_{\rm dR}/B_{\rm dR}^+
 \longrightarrow0 .
$$
Equivalently one can use first $B_{\rm cris}^{\varphi=1}$ and then $1-\varphi$. Its boundary after tensoring with the representation gives the finite kernel defined as $\ker[H^1(V)\to H^1(B_{\rm cris}\otimes V)]$, as in Bloch–Kato §3. The two computed invariant spaces and Frobenius are identical to those for the subline, including the map between them. Functoriality therefore gives
$$
 H^1_f(K_v,D_{AB})=\mathrm{im}\,H^1_f(K_v,V_A),
 \qquad \mathrm{im}\,[H^1_f(K_v,D_{AB})\longrightarrow H^1(K_v,V_B)]=0 .
 \tag{4}
$$
The map from the subline is injective since $H^0(K_v,V_B)=0$. At old places $v\nmid p$ the two CM lines and their Tate duals all have $H^0=0$ (finite local elliptic $p$-power torsion). Local duality and the local Euler characteristic then give $H^1=0$, also for the extension. Archimedean contributions use Tate-modified cohomology.


## Compact obstruction with the usual target and the dual local conditions

Define $S(D_{AB})$ by the Bloch–Kato finite subspaces at $p$ and the usual unramified conditions elsewhere. Every projection of a class in this group is strict by (4). The kernel of the projection is precisely $S_A$ by (4) and injectivity on local sublines. Let $y\in S_B^{\rm str}$. Its compact lift is unique since the local $H^0$ terms vanish. The ordinary connecting cocycle for (1) is cup by the extension class; in a splitting with top right $\alpha_p(g)\psi_B(g)$ it is $\alpha_p\cup y$. With the strict local frames this gives $\partial_c y\in H_c^2(K,V_A)$, paired by Poitou–Tate with $H^1(G_{K,S},V_A^\vee(1))$. The obstruction to a lift with the local conditions (4) is the image of $\partial_c y$ modulo the boundary of $\bigoplus_{v\in S}H_f^1(K_v,V_A)$. Indeed allowing precisely these classes in the local trivialization of a lift gives the indicated quotient in the compact mapping cone. Equivalently one can use the triangle with local conditions $f$ on $V_A$ and zero on $V_B$. The annihilator of that boundary is the *usual* $S_{A^\vee(1)}$, by the local finite duality of the crystalline elliptic constituent $V_A$ and global Poitou–Tate. This proves (2), with $d_{AB}(y)$ the functional on that actual usual group. There is no assertion of Bloch–Kato finite duality for the non-de Rham middle representation.

Write $d_A=\dim S_A$, $d_B=\dim S_B$. The localization from $S_B$ into its unique nonzero $p$-adic finite line is surjective. A rational point of infinite order has nonzero local elliptic logarithm (its kernel on local points is torsion), and after extending coefficients and selecting the connected CM direction it supplies this line. Thus $\dim S_B^{\rm str}=d_B-1$ and
$$
 \dim S(D_{AB})=d_A+d_B-1-\operatorname{rank}d_{AB}\ \ge d_A .
 \tag{5}
$$
Shapiro with the actual induced Tate module in (3) identifies $S_A$ with the rational usual Selmer group of $A/\mathbf Q$ after scalar extension, including both local places over $p$ and the local conditions at bad primes. The same holds for $B$. Each curve has at least two independent rational points. The usual Kummer exact sequence, together with cofiniteness of the $p$-primary Selmer group, proves the finiteness implication following (2). No finiteness of either Tate–Shafarevich group is assumed in (2) or (5).

There is also a comparison between the two orientations. The reverse fiber is isomorphic over $K$ to $c^*(D_{AB}^\vee(1))$ up to scaling one of its two constituent lines. Indeed $V_D^\vee(1)=V_D^c$, and the conjugate of the dual reverses the order and uses the unique opposite nonzero extension line. Put $D=D_{AB}$. At $a=1$, $H^1_f(K_v,D)$ has dimension one, $H^1(K_v,D^\vee(1))$ has dimension two by the local Euler characteristic, and the finite subspace for the dual is zero. At $a=0$ the finite subspace for $D$ is zero and the one for its dual has dimension one. In both cases $H_f^1(K_v,D^\vee(1))$ has codimension one in the *orthogonal complement* of $H_f^1(K_v,D)$. Both dimensions are over $k$. At the other places the local groups are zero. The global Greenberg–Wiles dimension formula with these genuine orthogonal conditions is
$$
 \dim S(D)-\dim S_{f^\perp}(D^\vee(1))=1-2=-1 .
$$
The finite-place contribution is one in total, and the unique complex place contributes minus two. Both global invariant terms are zero. Comparing the local conditions on the dual gives
$$
        |\dim S(D_{AB})-\dim S(D_{BA})|\le1 .
 \tag{6}
$$
Thus applying the usual self-duality formula to the middle term would lose two local quotient lines. The estimate does not bound either side absolutely.

Finally there is an actual nontrivial unipotent element of $G_{K^{\rm ab}}$ for the oriented fiber, for every such study prime. Take the marked arithmetic Frobenii $s_i$ over the fixed inert rational primes $23,29$ as in R2108, and $g$ lifting a generator of $\operatorname{Gal}(F/K)$. The words $[g,s_i]$ lie in $G_{K^{\rm ab}}$ and have trivial action on both constituent characters. Since $\eta(s_i)=1$, their upper entries in (1) are $(\eta(g)-1)\alpha_p(s_i)$. At least one is nonzero by R2108. In particular the corresponding rational coinvariant space has dimension one. This locates a Frobenius test in the actual non-CM special lattice. Its existence does not give irreducibility: the entire commutator subgroup still preserves the top line. Neither the simple Artin Katz zero nor a generic Euler-system bound on a characteristic-zero branch gives the required upper bound at the special fiber without a specialization theorem controlling the obstruction in degree two.

References: A. Betina and M. Dimitrov, *Geometry of the eigencurve at CM points and trivial zeros of Katz p-adic L-functions*, Adv. Math. **384** (2021), 107724, arXiv:1907.09422, §§1–4; S. Bloch and K. Kato, *L-functions and Tamagawa numbers of motives*, §3 (fundamental period sequences); Tate–Sen on Hodge–Tate periods; R2105 for the original weight-zero extension, R2108 for its two fixed Frobenius tests.
