# One rational rank-zero Mordell target on a product of original cubic Cartan levels

**Status.** Proved for the stated actual composite marking and cube class. The nonintegral restriction gives a simultaneous finite-level test; an isolated unbounded prime is not excluded.

Let $E/\mathbf Q$ be non-CM, put $J=j(E)$, and let $S$ be a nonempty set of distinct **actual** nonsplit-normalizer primes of this curve, each $\ell>37$, $\ell\equiv5\bmod12$. Put $P=\prod_{\ell\in S}\ell$ and $R=\max S$. The descent below does not require equality of the rotation fields. For these particular actual inputs, their equality independently follows from [R1927, (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md), since every member of $S$ is $1\bmod4$. For exponents $\alpha_\ell\in\{1,2\}$ put
$$
 s=4\prod_{\ell\in S}\ell^{\alpha_\ell},\qquad
 s\equiv\pm1\bmod9,\qquad e\in\{1,-1\},\quad e\equiv-P\bmod3 .
$$
Impose the one original condition
$$
                         [sJ^e]_3=1
                         \quad\text{in }\mathbf Q^\times/\mathbf Q^{\times3}.
 \tag{1}
$$
Then the level-$3P$ modular construction below lands at the specified rational target $A_1^{(P)}$, which has rank zero. Here $A_b:y^2=x^3+b^2$ and a superscript denotes a quadratic twist. This is a single Mordell target for the composite marking. Its rank computation holds for every size of $S$.

For each $\ell\in S$ let $M_B(\ell)$ be the absolute norm of the fixed cubic sum $B_\ell$ in $\mathbf Q(\zeta_\ell)^+$ after removing the factor $\ell^{(\ell+1)/6}$, as in the [external-prime product bound](R2119-an-external-prime-product-bound-for-the-two-fixed-cubic-cartan-rows.md). Then
$$
                  \operatorname{den}(J)^{1/P}
                         \ \mid\ \prod_{\ell\in S}M_B(\ell).
 \tag{2}
$$
In particular each actual pole divides some $M_B(\ell)$. If $J$ is nonintegral and $N$ is the product of any set of attained prime powers $>37$ containing all the primes in $S$ (at possibly higher attained depths), then
$$
 {N\over P}
 \le {\sum_{\ell\in S}\log M_B(\ell)\over3\log(2R-1)}
 < {\sum_{\ell\in S}(\ell-1)\log\ell\over36\log(2R-1)}
 < {1\over36}\sum_{\ell\in S}(\ell-1).
 \tag{3}
$$

In particular take two distinct actual primes $p<r$, both $5\bmod36$, and the original class $[J]_3=[4pr]_3$. Here $s=4pr\equiv1\bmod9$ and $e=-1$. Inequality (3) gives $N/(pr)<(p+r-2)/36$. In the nonintegral case the larger prime $r$ cannot reach its second layer. If $r\le35p+2$, the smaller prime also cannot reach its second layer. Every additional attained prime $t\notin\{p,r\}$ must satisfy $t<(p+r-2)/36$. These are necessary conditions for the original nonintegral input; no example of an exceptional curve satisfying the assumptions is asserted. More generally (3) rules out a second layer at $R$ whenever $|S|\le36$. With one prime, (1) specializes to the width-$3p$ class already tested by the four-target theorem; its single-prime refinement is not counted again here.

## 1. The actual modular quotient and its composite marking

Take the rational CM elliptic curve $A'=A_s^{(P)}$. Its conductor is $(3P)^2$. Indeed the odd unit multiplying $4$ is a cube at $2$, $A_4$ has good reduction there, and $\mathbf Q(\sqrt P)$ is unramified there since $P\equiv1\bmod4$. At $3$, $s$ is a cube and the quadratic twist is unramified. The finite type is the primitive order-four cuspidal type of $A_1$, with its two cubic lines on the chosen component over $M=\mathbf Q(\sqrt{-3})$. At each $\ell\in S$ the untwisted curve has tame cubic inertia with reciprocal characters, interchanged by Frobenius since $\ell\equiv2\bmod3$. Twisting by $P$ restricts on the finite marking group to $\eta_\ell=\left(\frac{\det}{\ell}\right)$: the factors of $P$ other than $\ell$ are unramified locally. The tame order-three characters times the quadratic character are nontrivial, with no inertia invariants, so the conductor exponent stays two. No other prime is bad. These are exactly the individual local type calculations of the [two rational targets](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md) and [the determinant-character target](R2119-four-rational-mordell-targets-from-the-two-characters-of-the-original-cartan.md), now applied to disjoint prime factors.

Pull the rational modular parametrization for $A'$ back to the full arithmetic curve $X(3P)$ with all Weil-pairing components, by the same split-diagonal level change from $X_0((3P)^2)$. The change of lattice is diagonal at each prime dividing $3P$ and trivial elsewhere. The pullback of the normalized differential has leading coefficient one in the parameter of width $3P$. By the tensor decomposition of the newvector, the finite representation from the primes in $S$ is
$$
            V=\bigotimes_{\ell\in S}
              (V_{\ell,\mathrm{cubic}}\otimes\eta_\ell)
 \quad\text{of}\quad G=\prod_{\ell\in S}\mathrm{PGL}_2(\mathbf F_\ell).
$$
Each local factor is the same split-marking realization as in the single-prime construction. Marking translations at different primes commute. The representation of the **full marking group** $G$ is absolutely irreducible as an external tensor product; nothing requires the original Galois image to equal $G$ or to split as a direct product.

In each factor let $C_\ell$ be the original Cartan. The $C_\ell$-fixed line in the twisted type is the determinant-character line of the untwisted cubic cuspidal type. On it the other coset of the Cartan normalizer in the twisted type acts by $(\frac{-1}{\ell})=+1$ by the four-target computation. Thus the whole actual local normalizer fixes this line. The tensor of the fixed lines has trivial action at these primes, even with entanglements of the original fields. At $3$ use the cubic line supporting the leading coefficient on the chosen component. Translation by $P$, which fixes all the large-prime markings, acts on the leading term by $\zeta_3$. The physical cube root $E_4/\eta^8$ of $J$ on the same marking transforms by $\zeta_3^{-P}$. Since $P^{-1}=P\bmod3$, the descent of the evaluation on this line has character $\kappa_J^e$ over $M$, where $e\equiv-P\bmod3$. The geometric marking homomorphisms are defined on the full arithmetic curve and the starting elliptic quotient is rational. As in the single-prime descent, after the cubic coordinate change every projected evaluation, including the translates on the input of the Cartan projector, lies modulo torsion in the scalar extension of
$$
                              A_{sJ^e}^{(P)}(M).
$$
No separate rotation-field character remains. By (1) this is a rational model of $A_1^{(P)}$.

For clarity, its rational rank zero follows from the complete two-isogeny descent of the four-target theorem. Translate the rational two-torsion point to the origin of the $x$ coordinate. The isogenous curves have quadratic factors with coefficients $(-3P,3P^2)$ and $(6P,-3P^2)$ in the model $y^2=x(x^2+ax+b)$. At each $\ell\mid P$ an odd valuation of $x$ must equal one, and writing $x=Pz$ would require a root of $z^2-3z+3$ or $z^2+6z-3$ modulo $\ell$. Their discriminants $-3,48$ are nonsquares since $\ell\equiv5\bmod12$. All prime factors of $P$ are therefore absent from both descent images. The first image is positive and contains the class $3$, hence is $\{1,3\}$. The second contains $-3$; class $-1$ is impossible from $z^2=-u^4+6P u^2 v^2+3P^2 v^4$ for a primitive pair, by reduction or valuation at $3$. Thus it is $\{1,-3\}$. Here only primes dividing the constant term can occur in a descent class. The two-isogeny rank formula gives rank zero. The $-3$ twist is rationally three-isogenous to the same Mordell curve, so the rank over $M$ is zero as well. It follows that the projected evaluations have zero abelian logarithm.

## 2. Tensor divisibility at the same true pole

Let $q$ be any actual pole, $n_q=-v_q(J)$, $u=n_q/P$. At every $\ell\in S$ the original Tate congruence gives $\ell\mid n_q$ and $q\equiv\pm1\bmod \ell$. Hence $u$ is a positive integer and $q\ge2R-1$ is prime to $6P|G|$. In the actual Tate frame at one place over $q$ let $e_C=\bigotimes e_{C_\ell}$ and $e_a=\bigotimes e_{a_\ell}$, where $a_\ell$ is the Chinese-remainder frequency of index one at that prime. Both have rank one. The sign residues of $q$ modulo the different primes need not be the same.

For each $g\in G$ use the original projected map with translated split input. The individual geometric evaluations have zero logarithm by §1, so their input Fourier combination has vanishing integral as well. Its first coefficient is $\operatorname{tr}(e_a e_C\rho(g))$ since the initial first-coefficient functional factors through the rank-one $e_a$. The factor at $3$ keeps the index-one term and forces subsequent nonzero indices to be $1+3j$. The normalized forms and their marking translates are integral at $q$ on the good full-level model, as in the single-prime proof; all projector denominators are units. In the width-$3P$ Tate parameter of valuation $u/3$, integration and division by the first power give
$$
                       v_q(\operatorname{tr}(e_a e_C\rho(g)))\ge u .
$$
Indeed $q\nmid4$ for $j=1$, and $v_q(1+3j)\le j-1\le(j-1)u$ for $j\ge2$. The same frame, embedding and valuation were used for every $g$.

The [squared-divisibility proof](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md), §1, applies to this product group as follows. In $L=\sum_{g\in G}\mathcal O_q\rho(g)$, Schur inversion with the unit denominator $|G|$ gives $e_a e_C\in q^u L$. Choose in every factor the reflection in the normalizer fixing the cusp; their product fixes $e_C$ and takes $e_a$ to $e_{-a}$. The self-dual group-span antiinvolution fixes the scalars and takes $e_{-a}e_C$ to $e_C e_a$. Thus $e_a e_C e_a\in q^{2u}L$. The trace is integral on $L$. Multiplication by the unit $\prod_{\ell\in S}\ell(\ell+1)$ yields
$$
 v_q\left(\prod_{\ell\in S} T_{\ell,1}(a_\ell)\right)\ge2u ,
 \qquad T_{\ell,1}(a_\ell)= B_\ell(a_\ell)^2 .
$$
Although a vanishing factor can differ from pole to pole, this gives $u\le\sum_{\ell\in S}v_q(B_\ell(a_\ell))$. Each summand is bounded by $v_q(M_B(\ell))$: $q$ splits completely in the individual real field and is different from $\ell$, and the indicated conjugate is integral at every prime. This step does not take a norm over the compositum. Multiplying the resulting inequalities over the actual poles proves (2).

Finally (1) gives $3\mid n_q$, since $q\nmid s$. All attained primes in $N$ exceed $37$, so $3N\mid n_q$. Apply (2) to any pole and use the individually proved bound $M_B(\ell)<\ell^{(\ell-1)/12}$ to obtain (3). There is no asserted archimedean height bound on the composite marking, and (3) requires a true pole.

## 3. Coverage of the original input

The common rotation field does not need to be fixed in this proof. If it equals $M=\mathbf Q(\sqrt{-3})$, the whole subcase was already absolutely bounded by [R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md): (1) gives cubic support $A=P$, and its inequality $\Pi_M^2\ll P\log^5(3P)$ together with $\Pi_M\ge P$ bounds $P$. This includes integral $J$ and every size of $S$.

For $S=\{p\}$ the condition $s\equiv\pm1\bmod9$ allows precisely $(p\bmod9,\alpha_p)=(2,1)$ or $(5,2)$ and gives the already registered classes $[J]_3=[2p^2]_3$ or $[2p]_3$. With only this attained first layer, $N/P=1$, inequality (3) is automatic for $p>37$. If $J$ is integral, (2) has left side one and this proof supplies no composite archimedean estimate. The additional simultaneous restriction concerns at least two actual primes, the displayed original cube class, and a true pole. None of the divisor tests asserts existence of an exceptional curve in that subcase.
