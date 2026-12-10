# A $p$-torsion Artin value in the next cyclotomic class group that forces a true virtual type value

Status: **Proved**.

Assume integral $J$, full residual nonsplit normalizer, and one of the three nonquadratic own-prime types for $p>37$. Let $L=\mathbf Q(E[p])$, $F=\mathbf Q(\mathbf P E[p])$, $W$ be the anti-Cartan plane and $V=W^\vee(1)$ its mirror. Use $U_V=e_V(\mathcal O_L^\times\otimes\mathbf Z_p)$ and the field integer $d=d_V(L)$ of [the ordinary mirror-depth theorem](R2119-the-exact-own-prime-depth-from-all-ordinary-mirror-units-at-the-first-global-exit.md). Suppose $d\ge1$. Write $L_d=L(\mu_{p^d})$ and $K=L(\mu_{p^{d+1}})$. The $p^d$-Kummer extension of $L_d$ defined by $U_V$ is everywhere unramified and all its $p$-places split. Its compositum with $K$ defines the specified rank-two quotient
$$
        \phi_d:C\longrightarrow (\mathbf Z/p^d)^2,\qquad
        C=\big(\mathrm{Cl}(K)/\langle[w]:w\mid p\rangle\big)_{(p)}. \tag{1}
$$
Here the subscript means the $p$-primary subgroup; all classes are ordinary. If
$$
                             \phi_d(C[p])\ne0,                       \tag{2}
$$
there is an **actual ordinary ideal class of $F$** represented by $\mathfrak a$ with $\mathfrak a^p=(x)$ for which the own-prime type evaluation on $x$ is nonzero. In particular the original global exit splits locally at the own prime and $\nu\ge h+1$. This tests one specified Artin map on ordinary class data; equal original mirror multiplicities do not prevent use of the test.

Conversely, $\nu=h$ with $d\ge1$ forces a quotient $(\mathbf Z/p^{d+1})^2$ of $C$ lifting (1), even equivariantly with the relevant ordinary mirror type. In particular $\phi_d(C[p])=0$. If the ordinary $W$ block of $\mathrm{Cl}(K)$ for the Teichmüller copy of $\operatorname{Gal}(L/\mathbf Q)$ has exponent at most $p^d$, condition (2) holds. Vanishing of (2) alone need not realize an appropriate global virtual-unit lift.

## The normalized ordinary line and the genuinely dual local plane

For $X=W,V$ denote by $M_X$ the $X$-part of $\bigoplus_{w\mid p}L_w^\times/L_w^{\times p}$, and by $A_X$ the image of the global virtual units in $M_X$. Valuation and local $p$-power roots of unity have neither constituent: the projective rotation acts nontrivially on $W$, sufficiently many central scalars act by their square on $V$, and the two tests after dualizing exclude $\mu_p$. The direct sum of local unit classes therefore gives the same $M_X$. By the usual local Hilbert symbol and the product over all these places there is a perfect $\Gamma$-equivariant pairing
$$
                M_W\times M_V\longrightarrow\mu_p.
$$
We identify the target at each place with the fixed global $\mu_p\subset L$. Each space has $\mathbf F_p$-dimension four by the [ordinary mirror calculation](R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value.md). At non-$p$ places a virtual class is a unit modulo local $p$-th powers, and two unit classes have trivial Hilbert symbol since their Kummer extensions are unramified. The global product law gives $A_W\perp A_V$. Their dimensions are $2(1+r-r')$ and $2(1+r'-r)$ by the same mirror proof applied in both directions. Consequently
$$
                               A_W^\perp=A_V.                       \tag{3}
$$

In the $V$-part of the array of completed local units above $p$, take $p^{-d}\operatorname{loc} U_V$ and reduce modulo $p$. This gives a single nonzero irreducible plane $B\subset M_V$; division is unambiguous on the integral $V$-part since it has no local $p$-torsion. We make precise the relation to the actual type map $\ell$ on the original projective field. By (2) and (6) of the ordinary mirror-depth theorem this normalized localization equals the mod-$p$ localization of the projected cross-ratios of the depth-one reference $T_1=p^{1-\nu}T$. Indeed the geometric lattice is $p^\alpha U_V$, $\alpha+d=\nu-1$, and (6) holds for each labelled tuple before taking the common induced array. Its integral source is the projected Siegel lattice on the same full marked points. Over the local residual kernel the Kummer characters of the $12p$-th Siegel powers are the two coordinates of the anti-Cartan first exit of the **same local reference**, by the level-$p^2$ calculation in R1735. Pairing its Kummer radicals with a local multiplicative class is exactly evaluating those coordinates on local Artin reciprocity. This local reference has genuine local depth one and the same finite Honda system and marking, so its nonzero divided exit spans the unique allowed type line by [the virtual-unit theorem](R2119-a-virtual-unit-test-for-one-further-literal-own-prime-depth.md). Restriction and norm across the scalar prime-to-$p$ extension $L/F$ identify the two $W$-components; their composite is multiplication by a unit. At different $p$ places the two coordinates and the Weil pairing are transported by the same $\Gamma$ action. Equivalently induce the dual local reference map from the decomposition group; the resulting Artin sum is the dual, under the displayed product pairing, of this one normalized $B$. No independently normalized sum over the primes is used. Thus
$$
   \ell(\operatorname{loc}_p V(F)_{\rm virt,W})=0
                      \quad\Longleftrightarrow\quad B\subset A_V. \tag{4}
$$
Here $V(F)_{\rm virt,W}$ denotes the projective $W$-part of the virtual units of $F$, distinct from the mirror representation named $V$. Formula (4) follows from (3) and the identified duality.

## Twisting one more radical level by true virtual units

Suppose the left side of (4) vanishes. Choose a $\Gamma$-equivariant section over $B$ of the global virtual-unit localization to $A_V$: this is possible by semisimplicity since $|\Gamma|=2(p^2-1)$ is prime to $p$. For an ordinary unit direction $u\in U_V/p^{d+1}$, let $v(u)$ be the global virtual class given by this section on the normalized local root of $u$ modulo $p$. This is a linear map factoring through $U_V/p$. Define the level-$d+1$ radical by
$$
                    z(u)=u/v(u)^{p^d}\quad
                         \text{in }L^\times/L^{\times p^{d+1}}.     \tag{5}
$$
Taking $p^d$-th powers of mod-$p$ classes makes (5) independent of their representatives and preserves equivariance. Actual ordinary and virtual representatives suffice at this finite precision. At each $p$-place the $p^d$-root selected in the normalized array has the same mod-$p$ class as $v(u)$; its quotient by that local $v(u)$ is a $p$-th power. Hence $z(u)$ is a local $p^{d+1}$-th power there. Changing the chosen finite representative of $u$ by a global $p^{d+1}$-th power only changes that root by a local $p$-th power; one can always use the canonical projected array before this finite approximation. Away from $p$ every valuation of $v(u)$ is divisible by $p$, so every valuation of $z(u)$ is divisible by $p^{d+1}$.

The mod-$p$ reduction of (5) equals that of the original ordinary $u$, since $d\ge1$. Two basis directions are globally independent. They remain so over the cyclic $K/L$: the elementary Kummer extension of $L$ defined by the ordinary directions has absolutely irreducible rank-two conjugation type $W$, hence cannot meet a cyclic extension nontrivially. Thus over $K$ the radicals (5) give the full rank-two quotient $(\mathbf Z/p^{d+1})^2$; a relation of smaller exponent would, on cancelling its common $p$-power and absorbing roots of unity over $K$, give a primitive mod-$p$ relation. The extension is unramified away from $p$ by its valuation divisibilities and splits above $p$ by construction. Its exponent-$d$ layer is precisely the one of (1): from a $p^{d+1}$-th root of $z(u)$, taking its $p$-th power and multiplying by $v(u)$ gives a $p^d$-th root of the ordinary $u$. Both lower radicands remain independent over $K$ as just proved.

The resulting quotient is stable under $\operatorname{Gal}(K/\mathbf Q)$ by the equivariant section in (5). The canonical Teichmüller copy of $\Gamma$ in this group lifts $\gamma$ by its action $[\det\gamma]$ on $\mu_{p^{d+1}}$; indeed $L\cap\mathbf Q(\mu_{p^{d+1}})=\mathbf Q(\mu_p)$ by prime-to-$p$ degree. On this copy the lifted quotient has type $V^\vee(1)=W$, with the indicated integral Teichmüller lifts. Hence a bound on the ordinary $W$-exponent as in the statement forbids the lift, even before imposing the extra splitting at $p$.

For any finite abelian $p$-group $C$, a specified homomorphism $\phi:C\to(\mathbf Z/p^d)^2$ lifts abstractly through $(\mathbf Z/p^{d+1})^2\to(\mathbf Z/p^d)^2$ if and only if $\phi(C[p])=0$. Indeed on a generator of order $p^a$ with $a\le d$, an image of order at most $p^{a-1}$ is necessary and sufficient for a lift of order dividing $p^a$. For $a\ge d+1$ any image lifts. These conditions combine over cyclic invariant factors; for a surjective $\phi$ the lift is surjective by Nakayama. A nonzero Artin value in (2) therefore forbids the actual lift constructed in (5). Conversely failure of the ordinary $W$-block exponent bound to allow a lift forces (2): an abstract lift can be projected to the $W$ block and made equivariant for the Teichmüller $\Gamma$ by averaging its translates (prime-to-$p$ denominator), retaining $\phi_d$ and hence surjectivity. Equivalently apply the cyclic-factor test to $\phi_d$ on the $W$ block directly, on which it is already surjective.

By (4), (2) now gives a global virtual $W$ class on $F$ with nonzero type evaluation. Every ordinary $W$-unit is killed by that type map by the ordinary-unit theorem. The virtual-to-ordinary-class sequence supplies an actual ideal class $[\mathfrak a]\ne0$ with $\mathfrak a^p=(x)$ and nonzero value for its principal generator, unchanged by multiplying by an ordinary unit. The virtual-unit theorem gives $\nu\ge h+1$. If instead $\nu=h$, the same theorem requires vanishing of the type map on all virtual $W$ classes, hence the compatible ordinary class lift above. These are consequences at the specified original prime. Condition (2) is a finite ordinary class-group and Artin test, not a claim that it holds for every varying division field.
