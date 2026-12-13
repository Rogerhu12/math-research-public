# R3106 — Vanishing of the usual Selmer components at the ramified discriminant prime on every descended pro-p layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-vanishing-of-the-usual-selmer-components-at-the-ramified-discriminant-prime-on-every-descended-pro-p-layer.md)。以下保留全部证明正文。

# Vanishing of the usual Selmer components at the ramified discriminant prime on every descended pro-p layer

Let $A=389{\rm a}1$, $p\equiv7\bmod8$ sufficiently large, $K=\mathbf Q(\sqrt{-p})$ with $389$ inert, and let $H$ be the Hilbert class field of $K$, with $C=\operatorname{Gal}(H/K)$. Fix a $p$-adic embedding and an unramified character $\kappa$ with $Y(\kappa)$ a $p$-adic unit, in the notation of [the unit class-character theorem](../notes/2026-12-13-polynomially-many-unramified-unit-branches-on-the-original-389-curve-with-simultaneous-tests-at-split-ideals.md). Write $\mathcal O$ for the unramified coefficient ring obtained by adjoining its values, and $e_\kappa$ for the corresponding integral character projector on $\mathcal O[C]$. Both inverse periods are units at this embedding.

At the **same** prime $p$ that ramifies in $K$, one has
$$
 e_\kappa(\operatorname{Sel}_{p^\infty}(A/H)\otimes_{\mathbf Z_p}\mathcal O)
 =e_\kappa(\Sha(A/H)[p^\infty]\otimes_{\mathbf Z_p}\mathcal O)=0.     \tag{1}
$$
This base-field statement does not require good ordinary reduction. If $A$ is ordinary at $p$ and $a_p(A)\not\equiv1\bmod p$, then for every finite field $M$ in the maximal pro-$p$ extension $K_{\{p\}}$ of $K$ unramified outside $p$,
$$
 e_\kappa(\operatorname{Sel}_{p^\infty}(A/HM)\otimes_{\mathbf Z_p}\mathcal O)
 =e_\kappa(\Sha(A/HM)[p^\infty]\otimes_{\mathbf Z_p}\mathcal O)=0.    \tag{2}
$$
Here $C$ acts through $\operatorname{Gal}(HM/M)=C$. The field $M$ can be nonabelian over $K$ or nonnormal. The assertions are simultaneous for all the $\gg_{A,\epsilon}p^{1/1057-\epsilon}$ original class characters provided by the linked theorem and retain its simultaneous split-ideal tests.

The independent-prime Rankin Euler-system theorem does not apply at $p$ in this setting. We adapt the definite level-raising proof of [Longo–Vigni, *On the vanishing of Selmer groups for elliptic curves over ring class fields*](https://arxiv.org/abs/0806.4267), abbreviated LV. Their Assumption 4.1(1) excludes $p\mid D_K$. Below are the local flatness and compatible Frobenius arguments needed to use their explicit reciprocity law in the present case.

## The two fields meet in the determinant quadratic field

Write $V=A[p]$ and $D_p=\mathbf Q(V)$. Since $A$ is fixed and non-CM, its residual image is $\operatorname{GL}_2(\mathbf F_p)$ for all sufficiently large $p$. The determinant is the mod-$p$ cyclotomic character and hence its quadratic quotient cuts out $K$. On the other hand $\operatorname{Gal}(H/\mathbf Q)=C\rtimes\langle t\rangle$ with $t$ acting by inversion. The class group has odd order by genus theory. In particular its generalized dihedral group has abelianization of order two. For $p\ge5$ the subgroup $\operatorname{SL}_2(\mathbf F_p)$ is perfect and has no nontrivial solvable quotient. Every solvable quotient of $\operatorname{GL}_2(\mathbf F_p)$ therefore factors through the determinant. Consequently
$$
 H\cap D_p=K,\qquad
 \operatorname{Gal}(HD_p/H)=
 G^+=\{T\in\operatorname{GL}_2(\mathbf F_p):\det T\in(\mathbf F_p^\times)^2\}.  \tag{3}
$$
The group over $\mathbf Q$ is the fiber product over $\operatorname{Gal}(K/\mathbf Q)$. The central element $-I$ belongs to $G^+$, giving $H^1(G^+,V)=0$ by the central-element argument. This and $\operatorname{SL}_2(\mathbf F_p)\subset G^+$ prove that each nonzero $x\in H^1(H,V)$ restricts over $HD_p$ to a homomorphism onto $V$. Its image there is a nonzero $G^+$-stable $\mathbf F_p$-subspace.

## Admissible primes detect every nonzero residual class

We prove the conclusion of LV Proposition 4.5 under (3). In the proof we may take a nonzero $t$-eigenclass $x$ with eigenvalue $\delta\in\{1,-1\}$. Indeed at any rational prime the joint localization over all places is $t$-equivariant, so detecting either nonzero $t$-component of an arbitrary class detects that class.

Choose $\mu\in\mathbf F_p^\times$ with $\mu\ne\pm1$ and $\delta\mu$ nonsquare. There are such choices for $p\ge7$. Take $T$ with eigenvalues $\delta,\mu$. The pair $(t,T)$ belongs to the fiber product in (3), so choose a lift $\sigma\in G_{\mathbf Q}$. For any $z\in G_{HD_p}$, equivariance of the restricted homomorphism gives
$$
 x(\sigma z\sigma^{-1})=\delta T x(z).
$$
Indeed conjugation by $\sigma$ acts on the cohomology class by $\delta$ because its image in $\operatorname{Gal}(H/\mathbf Q)$ is $t$; an inner coboundary vanishes on the subgroup acting trivially on $V$. Choose a cocycle representing $x$ on $G_H$. Since $\sigma^2\in G_H$, the formula yields
$$
 x((z\sigma)^2)=x(\sigma^2)+(1+\delta T)x(z).                       \tag{4}
$$
The $\delta$ eigenline projects isomorphically to $V/(T^2-1)V$, since $\mu\ne\pm1$. On that line $1+\delta T$ is multiplication by two. The surjectivity already proved allows a choice of $z$ making the image of (4) nonzero in this quotient.

Use Chebotarev in a finite Galois extension realizing these choices. Concretely one may take the normal closure over $\mathbf Q$ of the finite extension of $HD_p$ cut out by the restricted homomorphism. Avoid $389p$ and the ramification of the cocycle. Choose a place above the rational Frobenius prime $l$ with the prescribed representative $z\sigma$. The image in $H$ has order two, so its square gives Frobenius at the corresponding place of $H$. Equations (3) and (4) imply
$$
 l\text{ inert in }K,\quad l\equiv\delta\mu\not\equiv\pm1\bmod p,\quad
 a_l(A)\equiv\delta+\mu=\delta(l+1)\bmod p,\quad
 \operatorname{loc}_l(x)\ne0 .
$$
There are infinitely many choices. This proves the required admissible-prime assertion without splitting the extension in which cocycles are evaluated.

## The level-raised class and the usual local condition

We give the remaining checks in the order in which the LV descent uses them.

1. The CM conductor is one and coprime to $389D_K$. The definite discriminant consists of the single inert prime $389$. The auxiliary admissible $l$ also splits completely in $H/K$ since $(l)$ is a principal prime ideal of $K$. Thus the local finite and singular spaces at the set of places above $l$ are each a free rank-one $\mathbf F_p[C]$-module, just as in LV Lemma 4.4. The residual representation is surjective, the modular parametrization degree of the fixed $A$ excludes only finitely many $p$, and $h\ll\sqrt p\log p<p$ for large $p$. In particular all the integral and residual projections at $\kappa$ are exact. At $389$ the ideal $(389)$ is also principal and inert, so all completions of $H$ there are the single fixed unramified quadratic local field over $\mathbf Q_{389}$. The order of the torsion subgroup of $A$ over that field is fixed. This verifies LV Assumption 4.1(5) off a fixed finite set.
2. The mod-$p$ level-raising quotient of the Jacobian of quaternionic discriminant $389l$ in LV §5 and the integral component-group specialization of their §7 use the modular degree, the admissibility at $l$, and the optimal embedding at CM conductor one. The reduction of the Heegner divisor at $l$ is the original definite Gross point, equivariantly for $C$. In particular their Theorem 7.3 and Proposition 9.3 identify the singular localization of the resulting global cohomology class at $l$ with the original $Y(\kappa)$ modulo the selected prime, up to the unit choice of the rank-one component-group coordinate (inverting the class-character convention gives $Y(\kappa^{-1})$, also a unit). The quadratic discriminant is prime to $389l$ as needed in that specialization.
3. At the places of $H$ over $p$, its absolute ramification index is exactly $2<p-1$: $H/K$ is unramified and indeed the principal prime $(\sqrt{-p})$ splits in $H$. Both $A$ and the level-raised Jacobian have good reduction there. LV Proposition 5.2 is expressly proved under the hypothesis $e<p-1$. Applied over $H$, it puts the global class from the Jacobian into the usual Kummer condition at $p$. Locally this uses the identification of the usual Kummer condition with flat cohomology of the finite flat $p$-torsion and extension of the generic-fiber map at this low ramification index. At all other places away from $389l$ the same proposition uses good reduction and the unramified condition. At $389$ the Kummer image is zero by the fixed local check in step 1.
4. Suppose a residual Selmer component at the chosen character were nonzero. The admissible-prime assertion supplies $l$ where its joint localization is nonzero, using its residual rational character orbit as in LV Lemmas 8.4 and 9.4. The finite local line at the selected component then gives a nonzero functional on its dual singular line by local Tate duality. The level-raised class generates that singular line by step 2. Global reciprocity annihilates its evaluation against the global Selmer component: the local conditions at the other places give zero pairings by step 3. This is the contradiction in LV Propositions 9.3, 9.6 and Theorem 9.7. Using character projectors, the pairing is between inverse characters; both unit tests have been checked at the fixed embedding.

These arguments give $e_\kappa(\operatorname{Sel}_p(A/H)\otimes\mathcal O)=0$. There are no $H$-rational $p$-torsion points by (3). Consequently the mod-$p$ Selmer group identifies with the $p$-torsion of the usual $p^\infty$-Selmer group. A $p$-primary torsion module with zero $p$-torsion is zero. The Kummer sequence now gives (1).

## Descent at every pro-$p$ level coming from $K$

First let $M/K$ be finite Galois with $p$-group $P$. Since $p\nmid h$,
$$
           \operatorname{Gal}(HM/K)=C\times P .
$$
No new rational $p$-torsion on $A$ appears over $HM$. A nonzero $P$-module of rational $p$-torsion would have nonzero $P$-invariants over $H$. Thus inflation-restriction identifies $H^1(H,V)$ with $H^1(HM,V)^P$.

We check descent for the usual residual local conditions. Over a place above $p$ of either field there is an ordinary exact sequence $0\to V^+\to V\to V^-\to0$; the quotient is unramified with Frobenius eigenvalue $\bar\alpha$. At $H$ the residue degree is one and in $HM/H$ the residue degree is a power of $p$. Hence $H^0(V^-)=0$ throughout, by $\bar\alpha\ne1$. The line $V^+$ has no invariants either: the tame mod-$p$ cyclotomic character on $K_{\mathfrak p}$ has order $(p-1)/2$, which remains nontrivial over a $p$-extension. For such a field $L$ the local Kummer condition equals
$$
 \ker\big(H^1(L,V)\longrightarrow H^1(L,V^-)\big).                  \tag{5}
$$
Indeed the connected–étale sequence of the ordinary finite flat group shows that the Kummer image maps to unramified cohomology of $V^-$, which is zero. The image of $H^1(L,V^+)$ has dimension $[L:\mathbf Q_p]$ by local Euler characteristic and duality, using $H^0(L,V^+)=H^0(L,(V^+)^*(1))=0$. This is also the Kummer dimension since $A(L)[p]=0$, proving (5). Restriction on $H^1(L,V^-)$ is injective to each layer by inflation-restriction and the vanishing of quotient-line invariants upstairs. Thus the condition (5) descends.

Outside $p$ the local extensions are unramified. The residual Kummer condition is the unramified one at good primes, and also at $389$ where the multiplicative discriminant valuation one remains one in every such layer and the component group has order prime to $p$. Inertia is unchanged under these local extensions. The archimedean places are complex. It follows that a $P$-invariant residual Selmer class upstairs descends to a residual Selmer class over $H$, equivariantly for $C$. If its $\kappa$ component upstairs were nonzero, that component would have nonzero $P$-invariants, contradicting (1). This proves (2) by the same $p$-torsion argument as at the base. For nonnormal $M$, apply the result to a finite Galois $p$-extension in $K_{\{p\}}$ containing $M$; restriction is injective because there is no $p$-torsion in the larger field.

Together with the exact valuations of the complete two-variable Rankin branches, this identifies both analytic and usual Selmer unit components at the varying ramified prime itself. All eliminated components have nontrivial class character; the trivial projector containing $A(\mathbf Q)$ and the original usual Tate–Shafarevich group remains outside (1).
