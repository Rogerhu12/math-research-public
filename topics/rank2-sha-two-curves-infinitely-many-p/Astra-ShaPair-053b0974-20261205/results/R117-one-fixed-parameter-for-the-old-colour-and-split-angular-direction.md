# One fixed algebraic parameter for the old colour and the split angular direction

Use the primitive Hamilton vector $\Phi$ for $137\times1$. Each of its imaginary parts belongs to $\{-2,0,2\}$. Fix **one** good prime $\ell_0$ inert in $\mathbf Q(i)$, prime to $2\cdot137$, in the class $-1$ modulo a fixed multiple of the old fine level. It can be chosen arbitrarily large at the outset. Let $X$ be the Shimura curve for the indefinite algebra of discriminant $2\ell_0$, retaining the marked levels at 2 and 137 and passing to a fixed small cover on which the pulled-back vector is a function. Fix a Gaussian CM parent $x_0$ of conductor prime to $\ell_0$ and all varying $Q$, with the old orientation of the Hamilton packet. In the Cerednik–Drinfeld description choose the parent at the even vertex of the embedded unramified torus. The curve, the field below and the function are all fixed independently of the study prime.

There exist a fixed Galois number field $L$, two chosen places above $\ell_0$ and the varying $Q$ as specified below, and $G\in L(X)$, regular at $x_0$, with $G(x_0)=1$ and $dG(x_0)\ne0$. For every sufficiently large $Q$ splitting completely in $L$, let $x_b$ ($b\in\mathbf F_Q^\times$) be the actual nonhorizontal $Q$-neighbours of this parent in the fine curve. Label them by connected-coordinate divided by étale-coordinate, relative to the original off-apartment neighbour. Select the prime of $L$ over $Q$ for which $i$ reduces to the specified $i_Q$, and the CM type making the first diagonal the connected one. Then

$$

 \overline{(G(x_b)-1)/(G(x_1)-1)}_{\,Q}=b.                              \tag{1}

$$

There is a fixed residue-field element $\theta$ and a fixed finite alphabet such that $n_b$ is recovered from

$$

             \overline{G(x_b)}_{\,\ell_0}=\theta^{n_b},\qquad
             n_b=2\big(\operatorname{Im}\Phi(v_b)-\operatorname{Im}\Phi(v_0)\big)
             \in[-8,8]\cap\mathbf Z.                                    \tag{2}

$$

Here the two geometric reductions are evaluations at fixed choices of embeddings into algebraic closures of the two local fields. The symbol $v_b$ is the Hamilton vertex with its complete original old marking. The exact outcome in $\mathbf F_Q^\times$ is

$$

      B_{\mathrm{Im},Q}^{\,4}
      =\prod_{b\in\mathbf F_Q^\times}
            \left(\overline{(G(x_b)-1)/(G(x_1)-1)}_{\,Q}\right)^{n_b}.    \tag{3}

$$

On the left $B_{\mathrm{Im},Q}\in\mathbf F_Q^\times/\mu_4$ has its original normalization, so its fourth power is well-defined in the full group. Formula (3) in particular retains its odd part without any exceptional coefficient denominator.

**The fixed colour.** Over an unramified splitting base at $\ell_0$, put

$$

     V_\Phi=\sum_{v\ {\rm even}}\Phi(v)\,\mathcal X_v

$$

in the Gaussian vertical divisor group of the regular fine model. Its intersection multiplicity with an unramified CM section specializing to a smooth point of its even vertex is $\Phi(v)$. This is a fixed Hecke eigendivisor on the entire collection of geometric components. Indeed a good-prime correspondence away from $\ell_0$ transports the away-$\ell_0$ level and leaves the tree and its parity unchanged. On the fine tree uniformizations, each level coset gives the original target component with its original multiplicity: the stabilizers fixing one vertex act freely modulo scalars once the level is projectively neat. Pullback of the target component and trace to the source therefore sum precisely the original neighbour values. This gives $T_s V_\Phi=a_s(\Pi)V_\Phi$ with the double-coset convention of the Hamilton vector (use the transposed convention on both sides if interchanging the two maps). The real and imaginary parts are taken after this Gaussian identity. This fixed vertical divisor specifies the colour independently of any interpolation function.

At $\ell_0$ the ring-class $Q$-neighbours reduce in the smooth locus of their fixed torus vertices. Their residue fields have bounded degree independently of $Q$: the ideal $(\ell_0)$ has trivial projective $Q$-component and its remaining Artin action on the fixed old ray data has bounded order. This also follows from the Drinfeld description by a fixed point of the unramified quadratic torus and away-$\ell_0$ translations. Thus only finitely many residue points are required. Enlarge the fixed old field, unramified at $\ell_0$, to make these points rational over a single residue field. Include in its Galois closure the fields of the curve, parent and old Gaussian ray level, $\mathbf Q(\mu_{8})$, and the old phases used for both horizontal CM identifications. Work on the components containing this packet; the same construction can be made on a finite disjoint union if necessary.

Choose a generator $\theta$ of the fixed residue field's multiplicative group with order $>16$. At each of the finitely many smooth reductions belonging to $v$, prescribe the residue $\theta^{\,2(\operatorname{Im}\Phi(v)-\operatorname{Im}\Phi(v_0))}$. At the reduction of the parent prescribe also a nonzero cotangent derivative along the fibre. The value prescribed there is 1. A common affine neighbourhood of the finite set exists by projectivity and a sufficiently large very ample power. On its integral model the local closed-point ideals are pairwise comaximal. The Chinese remainder theorem, using the square of the parent point ideal for the first jet, lifts the prescriptions to a rational function $G_0$ over the fixed number field, regular on the neighbourhood. Set $G=G_0-G_0(x_0)+1$. This does not change the prescribed special-fibre values or derivative and fixes the parent value exactly. It proves (2) and the stipulated range makes its exponent unique. The use of the function $G$ outside this finite collection of residues and the parent tangent is noncanonical.

**The varying split place.** Passing to sufficiently small fixed prime-to-$Q$ level removes effective stabilizers, in particular the Gaussian rotation at the parent. For $Q$ completely split in the fixed old ray field, the two horizontal Gaussian ideal isogenies have targets equal to the original parent with its old level; this is the CM ideal action and uses the prime ideals over $Q$, not just $Q=1$ modulo the old rational modulus. The ordinary reduction of the marked CM parent is its canonical Serre–Tate lift. At $Q$ the indefinite algebra is split. The matrix-unit decomposition of the quaternionic $Q$-divisible group reduces its deformations and Hecke subgroups to those of the one-dimensional ordinary height-two factor. Write its split group at the canonical parent as $\mu_{Q^\infty}\oplus\mathbf Q_Q/\mathbf Z_Q$. The $Q-1$ off-axis lines have generators $(\zeta_Q^{ub},1/Q)$ for a common $u\in\mathbf F_Q^\times$. The factor $u$ includes the reference neighbour. Quotient by this graph gives a Serre–Tate parameter $\zeta_Q^{u'b}$ in the deformation chart of the horizontal étale target for some common unit $u'$; the sign is common as well. Indeed the étale lift raised to its $Q$th multiple after this quotient differs by the graph's connected component, and changing either fixed Tate frame raises the parameter to a unit power. The étale horizontal quotient is the split extension at parameter 1. This is the usual quotient form of the Serre–Tate calculation, also expressed in Castella–Hsieh, *Heegner cycles and $p$-adic $L$-functions*, Lemma 3.2. Morita equivalence here preserves the order-one parameter.

On the first diagonal $i$ reduces to $i_Q$; for the indicated CM type that diagonal is the connected line. The Hamilton calculation labels a line with slope $r=\text{second}/\text{first}$ by $r_0/r$, where $r_0$ is the reference slope. This is precisely $b$. Rational scaling of a lattice to view its image line as an isogeny kernel has trivial old diamond for the imposed splitting conditions. Thus there is no separate inversion of $b$. If one reverses the physical CM type and local place, the same computation reads the inverse angular label. All other frame changes cancel in (1).

For all but finitely many $Q$, $G-1$ in this smooth unramified chart has expansion $c_Q(w-1)+O((w-1)^2)$ with integral coefficients and $c_Q$ a unit; this is the spread of its fixed regular germ and nonzero differential. Hence

$$

 \frac{G(x_b)-1}{G(x_1)-1}\equiv
 \frac{\zeta_Q^{u'b}-1}{\zeta_Q^{u'}-1}\equiv b

$$

in the residue field. This proves (1). At $\ell_0$ choose the common CM embedding and the representatives supported at $Q$, where $\eta_Q$ is trivial on the split torus units. The original even potential then gives exactly the old value, including the 2 and 137 signs. For each $\bar b\in\mathbf F_Q^\times/\mu_4$ the four physical lines in its full preimage have this same value by the old Gaussian-unit relation. The certified coefficient $H_Q(\bar b)$ is twice that value. Their four contributions with exponent $2\operatorname{Im}\Phi(v_b)$ multiply to $b^{8\operatorname{Im}\Phi(v_b)}$, since the product of the four unit multipliers is $-1$ and the exponent is even. Subtracting the common exponent $2\operatorname{Im}\Phi(v_0)$ has no effect because $\prod_{b\in\mathbf F_Q^\times}b=-1$. These identities prove (3).

The two operations in (3) take place at different primes. The ordinary tangent at $Q$ and the fixed vertical eigendivisor at $\ell_0$ are canonical with the indicated orientations. The divisor $V_\Phi$ is supported at $\ell_0$, has zero generic restriction, and the fibre at $Q$ is disjoint from it. A tame symbol at a single place, including the Steinberg relation $\{G,1-G\}=0$, does not compare (3) to the normalized $137$ Miller value. That global compatibility remains open.


The precise original profile is fixed by [R108](R108-supplement-the-primitive-gaussian-brandt-vector-and-exact-calibration.md); the variable-second-prime component pairing is [R115](R115-the-full-original-angular-product-on-a-second-prime-component-group.md). Here $\ell_0$ is fixed once. For almost every study prime $p$, $\ell_0+1$ is a $p$-unit, so R115's $p$-primary component character does not automatically persist at this fixed prime. What persists is the exact integer colour and the two-place identity (3). They do not supply the central-response hypothesis of [R116](R116-the-canonical-central-local-target-and-a-weaker-sufficient-comparison.md).
