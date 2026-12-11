# A full standard obstruction to splitting actual points at a denominator prime

In [the extra-layer theorem](R2119-the-entire-extra-cuspidal-layer-at-each-split-denominator-prime.md) let $A=\pi^*J_0(q)$, let $A^\perp$ be its connected orthogonal complement in $J_Y$ and let $L$ be the full projective $q$-division field of the original curve. Retain $a=v_p(q-1)\ge1$ and $C=b(Z_\infty-Z_0)$ of order $p^{a+1}$. Then actual differences of lines induce an injection
$$
 \operatorname{Aug}_{\mathbf F_p}\mathbf P^1(\mathbf F_q)
 \lhook\joinrel\longrightarrow
   \left(\frac{J_Y(L)}{A(L)+A^\perp(L)}\right)\otimes\mathbf Z_p .
$$
The target is killed by $p$. Thus the obstruction concerns splitting over the actual field even if both factors have many points there.

Indeed $d=\deg\pi=p(p-1)/2$, and the endomorphism $d-\pi^*\pi_*$ maps to $A^\perp$ because its image is connected and killed by $\pi_*$. Thus $d$ kills the quotient over any extension. For the pairing of exponent $p^{a+1}$ against $C$, the restriction to $A$ has order dividing $p^a$: this follows from $\pi_*C$ and the prime-to-$p$ kernel of the pullback onto $A$ as proved in the extra-layer theorem. The restriction to $A^\perp$ has order dividing $p$ because $pC\in A$, as in [the dual cusp pair](R2119-a-dual-rational-cusp-pair-on-the-strictly-new-quotient-at-every-split-pole.md). Consequently every sum of such points pairs to a class of order at most $p^a$. Equivalently its reduction at exponent $p$ is trivial, since the field has no nontrivial $p$-th roots of unity. But every actual coefficient vector nonzero modulo $p$ pairs to a class of exact order $p^{a+1}$ by the extra-layer theorem. This proves the injection.

There is already an obstruction over the field of a suitably embedded ordered pair. At the chosen place above $q$ take the canonical line and a transverse line from a $q$-th root of the Tate parameter, choosing a rational root when possible. In the field of that pair the pairing valuation is prime to $p$, as computed in Section 2 there. Thus the corresponding difference is outside the sum even locally over this smaller completion. In the **full** projective field the local ratio character supplies $\zeta_q$, and $q$ itself becomes a $p^a$-th power there: $q/(\zeta_q-1)^{q-1}$ is a unit with residue $-1$ by the cyclotomic polynomial, and Hensel applies. One cannot simply reuse the smaller-field valuation test after this base change. Global restriction remains injective by the absence of $\mu_p(L)$ beyond the identity.
