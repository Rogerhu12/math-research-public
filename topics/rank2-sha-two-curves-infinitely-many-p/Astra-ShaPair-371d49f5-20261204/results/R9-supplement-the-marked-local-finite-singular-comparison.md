# R9 supplement — Functorial finite–singular comparison of the two marked local classes

**已证明的中间结论；不声称一个原通常全局奇异类存在。**

Let $(q,\ell)=(167,7)$ or $(263,11)$ and retain [the two computed shadows](R9-supplement-the-actual-divisor-and-opposite-frobenius-shadow.md). Write $V=C[\ell]$, $W=E_{137}[\ell]\otimes E_{219}[\ell]$, $k=\mathbf F_q$, $k_2=\mathbf F_{q^2}$. Write $\chi$ for the nontrivial unramified quadratic character at $q$ arising from $219/137$. The base-field map for the shadow is essential. Fix the sign choice $\delta^2=219/137$ as in the coordinate table.

If $Z$ denotes the graph of $\phi\circ\mathrm{Fr}_q$, then $\operatorname{Fr}_q$ conjugates its projected divisor class to the negative class: the pointed Hom component is linear in the homomorphism and $\phi$ goes to $-\phi$. Consequently the Weil-pairing realization of its projected correspondence defines
\[
 \beta_q\in (W^\vee(1)\otimes\chi)^{G_k}.
\]
Indeed the geometric $h^1\otimes h^1$ part of a divisor class in $H^2(\bar E_{137}\times\bar E_{219},\mu_\ell)$ is exactly $W^\vee(1)$ in homological notation. Via the chosen sign this local invariant restricts over $k_2$ to the graph used in the calculation. Over $k$ it defines a homomorphism
\[
 \operatorname{Hom}(V,W)\longrightarrow V^\vee(1)\otimes\chi
      \simeq V\otimes\chi.
\]
The unramified specialization of the mod-$\ell$ global class $a=\mathrm{AJ}_\ell(\Gamma)$ thus gives $s_q=\beta_{q,*}a(\operatorname{Spec}k)\in H^1(k,V\otimes\chi)$. Over $k_2$ this is precisely the Kummer class of the computed shadow, by proper-pushforward and correspondence compatibility of cycle classes. The projected degree-zero shadow is anti-invariant and hence gives an actual point $S^\chi$ of the twist $C^\chi(k)$. The possible 2-primary corrections disappear modulo $\ell$. Restriction from $k$ to $k_2$ is injective in degree one for $\ell$ odd by restriction-corestriction. It follows that
\[
 s_q=\kappa_k(S^\chi).
\]
Thus the anti-invariant computation is a twist descent, without summing a point and its conjugate.

There is an explicit local comparison, depending on the indicated bases. For any unramified class $s\in H^1(k,V\otimes\chi)$ evaluate at arithmetic Frobenius, then project onto the $+1$ eigenspace of the twist. This is independent of the cocycle representative and identifies Frobenius coinvariants with that eigenspace. Use the chosen twist identification to take this value to the $-1$ eigenspace of $V$. Choose $\zeta\in\mu_\ell$ of order $\ell$. Define $\Phi_\zeta(s)$ in the singular quotient of $H^1(\mathbf Q_q,V)$ by giving a tame generator $\tau$ with $\tau(q^{1/\ell})=\zeta q^{1/\ell}$ that resulting value. The invariant tame-character space is exactly the $-1$ eigenspace: $\operatorname{Fr}\tau\operatorname{Fr}^{-1}=\tau^q$ and $q=-1\bmod\ell$. Cohomological dimension one of the residue Galois group shows every such invariant character lifts, uniquely modulo the unramified subgroup. This gives a genuine finite–singular isomorphism between the two indicated one-dimensional groups.

For a finite point $M$ on either the untwisted or the twisted supersingular curve, choose $L$ with $\ell L=M$. Since $\operatorname{Fr}^2=[-q]$, the $+1$ projection of $(\operatorname{Fr}-1)L$ equals $-[24]M/2$. This applies to $D$ on $C$ and $S^\chi$ on $C^\chi$. Finite–singular local Tate duality pairs arithmetic Frobenius evaluation with tame evaluation via the Weil pairing (with a possible inversion on changing the residue convention). Therefore
\[
 \big\langle\kappa_q(D),\,\Phi_\zeta(\beta_{q,*}\operatorname{loc}_q a)\big\rangle_q
 \ne0 .
\]
In the $\mu_\ell$ coordinates of the Weil-pairing table, before identifying $\mu_\ell$ with $\mathbf Z/\ell$ by $\zeta$, its value is the fourth root of the tabulated generator, up to inversion. Changing the tame generator rescales the nonzero functional by a unit. This takes the *same global* $D,\Gamma$ through an explicit graph on the special fiber and an explicitly based local finite–singular map. Existence of a global angular singular class producing this graph, comparison with the chosen weight-three Kato class, and the compact marked comparison on the two original curves at the coefficient prime are additional questions.

## A precise global limitation

The nonzero singular class on $C[\ell]$ just obtained cannot be the localization of a global class which satisfies the usual Kummer condition at every other place. If such a class existed, pair it globally with the actual rational-point Kummer class of $D$. At every place other than $q$, both classes would lie in the usual local Kummer image, which is its own annihilator for local Tate duality. At the real place the positive-degree odd-primary cohomology vanishes. At $q$ the computed pairing is nonzero. This contradicts the global reciprocity sum. Thus a global realization of that singular datum must have a compensating non-Kummer local value elsewhere. This assertion is about $C$; it supplies no substitute for the required original marked comparison at the coefficient prime.
