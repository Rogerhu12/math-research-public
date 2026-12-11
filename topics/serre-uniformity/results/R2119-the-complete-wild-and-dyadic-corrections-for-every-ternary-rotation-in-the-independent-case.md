# The complete wild and dyadic corrections for every ternary rotation in the independent case

**Proved.** Use the data of [the clean-rotation theorem](R2119-positive-central-zeros-at-every-large-principal-series-and-every-clean-independent-rotation.md), with $K\ne M=\mathbf Q(\sqrt{-3})$ and $J$ not a rational cube. Drop the assumption that the rotation character $\nu$ kills $T[6]$. Assume just $\operatorname{ord}\nu=m>2$. Write $U=\operatorname{Ind}_K^{\mathbf Q}\nu$, $V=\operatorname{Ind}_M^{\mathbf Q}\gamma$ for the actual dihedral and ternary inductions, and let $\delta$ be the binary sign.

For **any** form $f$ with the local data of that theorem (regular principal pair at $p$, finite standard ternary type, sign at two if $e=1$, exact level $9\cdot4^e p^2$, weight two and trivial character) the exact formula is
$$
                   W(f\otimes U\otimes V\otimes\delta^e)
                                =(-1)^{c_3+e c_2}.                \tag{1}
$$
Here each $c_i$ is zero unless $3\mid p+1$ and the restriction of $\nu$ to $T[3]$ is nontrivial. Subject to these two conditions, the following tests are independent of $\nu$.

* $c_3=1$ exactly when the wild inertia at three on the two actual projective markings (full $p$ and the three pairings at three) has order three in **each** projection and order three in the product.
* $c_2=1$ exactly when the projective inertia at two on the original $p$-field has order three and the binary sign is unramified at two.

Thus the [two-sided theorem](R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices.md) gives a central zero for every specified pair as there, with no cleanliness condition, excluding $r=4$ as in the clean theorem. Its order is at least two whenever $c_3=e c_2$. Any rotation which kills $T[3]$ suffices even when it sees the rotation involution. For a rotation nontrivial on $T[3]$ one can always obtain the positive-sign conclusion on at least one of the two levels unless the wild test succeeds and the dyadic test fails.

## The place three

Use the notation $\pi$ for the unitary parameter of $f$, standard local additive characters and tensor products written by juxtaposition. A split $K$ gives an inverse pair in $U$. Local duality with the even-dimensional self-dual determinant-one representation $\pi_3 V_3\delta_3^e$ gives sign one.

If $K_3=M_3$ as quadratic fields, write $\lambda=\nu_3$. It is trivial on the scalar field. On the units its tame character is trivial because the residue fields agree. Its wild restriction has order one or three since the original projective inertia embeds in $S_3$. A uniformizer of trace zero has square in the base field, so $\lambda$ on it has order at most two. An unramified part of order two over $M_3$ can be removed by an unramified quadratic twist from $\mathbf Q_3$, absorbed by $\pi_3$. The same self-twist property removes $\delta_3^e$. We now have
$$
                   U_3 V_3=\operatorname{Ind}(\lambda\gamma_3)
                              \oplus\operatorname{Ind}(\lambda\gamma_3^{-1})
$$
with any harmless quadratic twist understood. For a cubic or trivial character on this ramified quadratic field, trivial on scalars, the sign after induction and tensoring with $\pi_3$ is $+1$ for the trivial wild character and $-1$ for a nontrivial wild character, by the computation at three in [the fixed decoration theorem](R2119-a-fixed-cubic-decoration-forces-a-rankin-zero-at-every-rational-point-of-the-nonsplit-normalizer-curve.md). Exactly one wild product is trivial precisely in the order-three diagonal case of the test.

Conversely if both wild images are nonzero and agree up to inversion, $K_3=M_3$: the two characters of the wild group have the same conjugation action by the full decomposition group, and the actions on a nontrivial cubic character are the two quadratic quotient characters. Thus no diagonal test has been missed by this case.

It remains to consider distinct nonsplit local fields $K_3$ and $M_3$. Write $D=K_3 M_3$, the unique biquadratic extension of $\mathbf Q_3$. By the calculation in the fixed decoration theorem $\pi_3|_{M_3}$ splits as $\xi\oplus\xi^{-1}$ with $\xi^2$ unramified quadratic. The extension $D/M_3$ is unramified quadratic, hence $\pi_3|_D=\beta\oplus\beta$ with $\beta$ quadratic. By the tensor induction identity $U_3 V_3$ is induced from $D$ by
$$
              \eta=(\nu_3\circ N_{D/K_3})(\gamma_3\circ N_{D/M_3}).
$$
The whole local parameter is therefore two copies of $A=\operatorname{Ind}_{D}^{\mathbf Q_3}(\eta\beta)$, since the binary twist is again absorbed by $\pi_3$. The element of the biquadratic group nontrivial on both subfields inverts $\eta$ and fixes $\beta$ (the latter is the unique character in the restriction of $\pi_3$). Thus $A$ is self-dual. Its determinant at $-1$ is one: the regular representation of the four group has trivial determinant, the two norms in $\eta$ take $-1$ to one, and $\beta(-1)=\xi(N_{D/M_3}(-1))=1$. Duality gives $w(A)^2=+1$. This also covers nontrivial tame quadratic inertia in the rotation character.

## The place two

For $e=0$ the place contributes one. Take $e=1$. If $V_2$ is unramified then it is $1\oplus\epsilon$ with $\epsilon$ the unramified quadratic. The twist by $\epsilon$ is absorbed by $\pi_2$, so the sign is one as in the clean theorem.

If $V_2$ is ramified, the projective inertia on the $p$-field is cyclic of order three, since it is both dihedral or cyclic and a subgroup of $A_4$ with a cubic quotient. Conversely if this projective inertia has order three, so does its image on the three pairings: a nontrivial automorphism of order three modulo sign acts faithfully on projective three-torsion in residue characteristic two. Indeed the action on the full three-torsion is faithful by rigidity of level three and the scalar units there are just the signs. The normal Klein four subgroup cannot kill an element of order three. The Cartan field is then unramified and inert locally, since Frobenius inverts order-three tame inertia. Thus $K_2=M_2$ locally. When $\nu$ kills this inertia the clean calculation gives one. Otherwise $U_2$ and $V_2$ are isomorphic: both are induced from a tame order-three character on residue units of the unramified quadratic extension, trivial on scalars and hence on the uniformizer two. The two choices of the nontrivial residue character are conjugate.

We obtain
$$
                     U_2 V_2=1\oplus\epsilon\oplus V_2 .
$$
The first two terms contribute one after tensoring by $\pi_2\delta_2$. Write $\pi_2=V_2\mu$, where $\mu$ is unramified with $\mu(2)^2=-1$, by the determinant-one condition. Thus $\pi_2 V_2\delta_2$ has a dual pair $\mu\delta_2,\mu^{-1}\delta_2$ and the remaining factor $\pi_2\delta_2$. Its sign is $\delta_2(-1)w(\pi_2\delta_2)$, equal to $-1$ exactly for $\delta_2$ unramified by [the binary local calculation](R2119-the-binary-sign-forces-an-exact-level-four-times-p-squared-zero-at-every-original-point.md). This proves the second test.

At all other places the proof of the clean theorem applies unchanged, as does its arithmetic passage to a central zero through the real quadratic base. Neither the character construction nor the Mordell–Weil projection nor the rank-zero theorem used any cleanliness condition. The parity of the analytic order now gives the stated consequences.
