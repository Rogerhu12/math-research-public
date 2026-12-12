# The integral Hecke action on the graph of the nonsplit normalizer

Let $p>73$, $p\equiv1\pmod4$, $X=X_{\rm ns}^+(p)$, $J=\operatorname{Jac}(X)$ and $S$ the geometric supersingular invariants. Write $w_i=|\operatorname{Aut}(E_i)|/2$ and $B^0=\ker(\mathbf Z[S]\xrightarrow{\deg}\mathbf Z)$. In the semistable graph choose the same orientation from $I_1$ to $I_2$ on all the paths $\gamma_i$ through the Drinfeld vertices at $i$. The graph has cycle lattice $H=B^0$ in these coordinates. For a prime $l\ne p$ let $B_l(j,i)$ count order-$l$ kernels on $E_i$ with quotient invariant $j$. Use the point-column convention.

**Theorem (proved).** The action of the actual $T_l$ on $H$, integrally, is
$$
                        T_l|_H=\left(\frac lp\right) B_l|_{B^0}.
$$
This concerns the potentially toric part of $J$ and does not describe the partial traces on the positive-genus residual components.

## 1. The two endpoints

Work analytically over $\mathbf C_p$. Use the proper normal-crossings model before contractions and its tame semistable base change, as in Edixhoven–Parent, *Regular models of modular curves in prime level* (2024), Theorem 3.8 and Figure 6, and *Semistable reduction of modular curves associated with maximal subgroups in prime level* (2021), Theorem 3.5. In the path description the central component of multiplicity $(p-1)/2$ yields the two vertices $I_1,I_2$. As in [the tame Kummer calculation of the graph and its half periods](R2119-dyadic-class-separation-and-affine-rank-of-the-actual-bad-height-targets.md), their number is the gcd of that multiplicity with the neighbouring multiplicities. The geometric argument works for $p\equiv1\pmod4$, including $p\equiv5\pmod8$. Retain the graph with the trees contracted and let $r$ denote the retraction to it.

Under the forgetful $j$-map the only points over the Gauss point of the $j$-line are $I_1,I_2$. Indeed the generic point of a component can dominate the $j$-line in reduction only for the central component of the unramified model, and after the tame base change both components above it dominate. The other components are over the indicated special invariants. A point with transcendental reduced invariant has to lie above such a generic point, whose tube is the single divisorial point. All interior points of $\gamma_i$ reduce under $j$ to $i$. Conversely every point reducing to $i$ under $j$ retracts into the closed path $\gamma_i$. For the last assertion use that the components and crossing annuli away from the centres have the indicated supersingular labels, and that both centres lie on every closed path. These facts can also be read on a regular subdivision of the same model.

Fix a primitive $p$th root $\zeta$ and normalize the nonsplit Cartan on the reference plane. For an elliptic curve with transcendental ordinary reduction and a projective normalizer marking choose a frame $\alpha$ representing it over a geometric extension of the completed residue field. Write $\delta$ for the exponent of its Weil pairing relative to $\zeta$. From the reduction homomorphism onto the geometric points of the étale quotient of the special $p$-torsion obtain a nonzero linear form $u$ on the reference plane by choosing a generator of that quotient. Identify the dual plane with $\mathbf F_{p^2}$ by the trace pairing and let $Q$ be its norm. Then
$$
                   \varepsilon=\left(\frac{\delta/Q(u)}p\right)
$$
is independent of all choices other than the fixed normalizations. Changing the generator multiplies the norm by a square. Under right frame change by a normalizer element $h$, the determinant multiplier of $\delta$ agrees with the norm multiplier of $u$ up to sign, and $-1$ is a square. Good representatives exist after extension, and geometric isomorphisms preserve the Weil pairing and the reduction map. The sign is invariant under automorphisms over $\mathbf C_p$, so is well-defined at the analytic point. Inertia with nonsquare cyclotomic character interchanges the two signs: the exponent is multiplied by that cyclotomic character, while the reduction map changes only by the induced residue isomorphism. Thus the two points above the Gauss point are distinguished by this test.

Every $l$-isogeny from either central point again has transcendental ordinary reduction, by prime-to-$p$ good reduction and the dual isogeny. Its induced map on the étale $p$-quotient is an isomorphism, and its Weil pairing multiplier is $l$. Hence **all** its targets are the same central point if $(l/p)=1$ and the other one if $(l/p)=-1$. This determines the orientation without a sign choice on the individual supersingular paths.

## 2. Moving a divisor of targets along a path

Here are details of the topological action. We use the skeleton of the Jacobian, identified as a real torus with $H_{\mathbf R}/H$ via the length pairing. Under this identification the Abel–Jacobi map, up to translation, is retraction to the graph followed by integration along paths, or equivalently orthogonal projection of chains to cycles modulo $H$. The skeleton map on the Jacobian is a group retraction and is functorial for homomorphisms, with the action on its integral periods given by the Raynaud lattice. These are the standard skeleton and Abel–Jacobi compatibilities of M. Baker and J. Rabinoff, [*The skeleton of the Jacobian, the Jacobian of the skeleton, and lifting meromorphic functions from tropical to algebraic curves* (2015), Theorem 1.3](https://arxiv.org/pdf/1308.3864#page=2), and the functoriality of the Raynaud uniformization. The toric character and period lattices are identified by the canonical principal polarization. In particular for the Rosati self-adjoint $T_l$ this is the same action on cycles as in the monodromy and graph height formulas.

For a moving point the degree-$(l+1)$ Hecke divisor is a morphism to $\operatorname{Sym}^{l+1}X$. This follows from the finite flat correspondence, or by extending the generic effective divisor morphism from the smooth proper curve. On underlying analytic spaces it gives a continuous multiset of target points. To see this, use the natural map
$$
        (\operatorname{Sym}^{l+1}X)^{\rm an}
                    \longrightarrow \operatorname{Sym}^{l+1}(|X^{\rm an}|).
$$
Indeed the projections from the analytic product to the individual spaces give the multiset, constant on each finite permutation orbit. Analytification of the finite quotient is the topological quotient: the finite map is surjective, its fibres on underlying points are permutation orbits by extension to geometric completed residue fields, and it is closed by compactness. Multiplicities in the multiset include coincidences. The tropical Abel image of the divisor is the sum of the graph Abel images of these points, up to a fixed translation. This follows first on $\mathbf C_p$-points and then by continuity and density.

For $0<t<1$ on $\gamma_i$ every target has supersingular reduction and exactly $B_l(j,i)$ targets reduce to $j$. Indeed one may take a good curve after extension of the completed residue field and use all its $l+1$ subgroups, since its special $l$-torsion is finite étale. At a generic point on a path the characteristic-zero invariant is not elliptic, so the degree count is precisely by kernels. The same assertion also follows by approaching that point by ordinary characteristic-zero markings with the same supersingular reduction, using the open tubes of the residue invariants. In particular the multiset is partitioned continuously on the interior by these disjoint open tubes. For each $j$ the retractions of its part lie on the path $\gamma_j$. At either endpoint all points of the multiset specialize to the one centre prescribed by §1, so each of these submultisets extends continuously there with that common endpoint.

Write $s_j(t)$ for the sum over this part of the fractional distances along $\gamma_j$ measured from $I_1$ (path position from 0 to 1). Thus the endpoint difference is
$$
                    s_j(1)-s_j(0)=\left(\frac lp\right)B_l(j,i).
$$
If $q_j=w_j^{-1}/\sum_k w_k^{-1}$, the projection of the entire chain $\gamma_j$ to cycles is $[j]-q$, since the path lengths are proportional to $w_j$. The Abel image along the moving divisor therefore has a continuous lift to $H_{\mathbf R}$, up to a constant, given by $\sum_j s_j(t)([j]-q)$. This uses only the retracted multiset and does not require a choice of continuous individual kernel labels.

Finally run down $\gamma_i$ and return along $\gamma_{i'}$. Its Abel period is $[i]-[i']$. Applying the correspondence to degree-zero classes gives $T_l$ on $J$, and the moving divisor calculation gives the image of the period as
$$
          \left(\frac lp\right)\sum_j
               \big(B_l(j,i)-B_l(j,i')\big)([j]-q)
             =\left(\frac lp\right) B_l([i]-[i']).
$$
The omitted constant divisor has zero increment, and the two column sums are equal. Such periods generate $H$ integrally. This proves the theorem.
