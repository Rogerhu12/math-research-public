# A uniform small-divisor theorem for the original marking by Hecke at five

**Proved.** Let $p>37$ be an actual nonsplit-normalizer prime of a non-CM $E/\mathbf Q$. Let $Y$ be the compactified arithmetic modular curve classifying a nonzero $p$-vector and a full three-basis, up to simultaneous isomorphism. Geometrically it has two components indexed by the Weil pairing of the three-basis. Let $\mathcal P$ be **all** the markings of the original $E$ on $Y$. If $B$ is any nonzero integral divisor supported on $\mathcal P$, of degree zero on each component, and
$$
                  \deg B^+ < \frac{7}{800}(p^2-1),                 \tag{1}
$$
then its class in the product of the component Jacobians has infinite order. In particular no alignment between a special-fiber automorphism and the true nonsplit torus, no pole, and no varying auxiliary field is required. The theorem concerns arbitrary signed combinations with multiplicities, not just differences of two labels.

## 1. A zero reduction without changing the original field

The original curve is potentially good at 5: a pole there would require $5\equiv\pm1\bmod p$ by the original Tate criterion. Work at a fixed place above 5. All of $\mathcal P$ is defined over the field $L$ cut out by the action on the full $3p$-marking modulo simultaneous sign. Its absolute local ramification index is at most three. Indeed the prime-to-five inertia action is through the origin-preserving automorphisms of a good special elliptic curve, cyclic of order dividing four or six, and the central sign has been removed. The curve $Y$ and its Jacobian have good reduction at 5 by the prime-to-level smooth modular model; the two components are split over an unramified extension.

Take a lift $\sigma$ of arithmetic Frobenius at 5. For a marked point $P$ let $T_5[P]$ sum the six quotients by cyclic subgroups of order five, with the images of the markings. Denote simultaneous multiplication of all labels by five by $\langle5\rangle$. Consider
$$
       H(B)=T_5 B-\sigma B-5\langle5\rangle\sigma^{-1} B.            \tag{2}
$$
This is defined over $L$: the six terms occur as one full correspondence, so adjoining the five-torsion is unnecessary. The three operations send a component with three-pairing $\zeta$ to the component with three-pairing $\zeta^5$, since $5^2\cdot5^{-1}=5$ modulo three. In particular $H(B)$ is of degree zero on each component.

The reduction of (2) vanishes already **as a divisor**. Here is the pointwise congruence including multiplicities. After finite extension use a good elliptic model and extend the isogenies; the kernels are the finite flat closures of the generic cyclic subgroups. On an ordinary special fiber a unique generic order-five subgroup specializes to the connected kernel: it is the generic fiber of the connected part of the five-torsion over the strict henselian good ring. Each other subgroup has nonzero image in the étale quotient and specializes to the unique étale subgroup. Hence the quotient with labels is once relative Frobenius of the marked point and five times the quotient by the étale kernel. The latter quotient is Verschiebung from the original special curve to its inverse Frobenius twist. On prime-to-five markings it gives multiplication by five after inverse Frobenius, since the composite with Frobenius is $[5]$. On a supersingular special curve there is just one order-five subgroup scheme: any degree-five isogeny must be inseparable and thus relative Frobenius up to isomorphism. Verschiebung also gives this marked quotient. Thus the same formula with multiplicities $1,5$ holds. In both cases the special marked point of $\sigma^{\pm1}P$ is obtained by the corresponding Frobenius power since the modular model is defined over the prime field. This verifies the Eichler–Shimura congruence here independently of the choice of a good model or lift.

If $[B]$ were torsion then $[H(B)]$ would be torsion by functoriality. Its reduction is zero and it is defined over the completion of $L$. The formal kernel here has no torsion. For clarity, on an integral formal group in residue characteristic five, the least coordinate valuation $v$ of a nonzero kernel element satisfies $v\ge1/3>1/4$, with $v(5)=1$. In multiplication by five the nonlinear terms through degree four have coefficients divisible by five: reduce the formal law modulo five, where the pullback of every invariant differential under $[5]$ vanishes and thus all its partial derivatives vanish. Terms of degree at least five have valuation $\ge5v>1+v$. The linear term therefore gives a nonzero result of least valuation $1+v$; multiplication by a unit integer preserves the least valuation. Iteration proves the assertion. Thus $H(B)$ would be principal on every component.

## 2. Noncancellation and the degree comparison

In characteristic zero $T_5B$ is nonzero and its support is disjoint from the other two supports. In fact no degree-five quotient is isomorphic to $E$ since $\operatorname{End}_{\overline{\mathbf Q}} E=\mathbf Z$. Two quotients through different kernels cannot be isomorphic either: composing the first isogeny with the proposed isomorphism and the second dual gives an endomorphism of degree $25$, necessarily $\pm[5]$, forcing the original kernels equal by cancellation. Each target is non-CM, so two distinct markings at the same kernel remain distinct: the isogeny is bijective on $3p$-torsion and the only automorphisms are simultaneous sign. Consequently (2) is a nonzero divisor.

A nonzero principal divisor on some component would give a nonconstant function of degree at most $12\deg B^+$. Each geometric component is the congruence curve of full special-linear level at 3 and a fixed vector at $p$. Its index in $\mathrm{PSL}_2(\mathbf Z)$ is
$$
                  |\mathrm{SL}_2(\mathbf F_3)|(p^2-1)/2
                   =12(p^2-1);
$$
the actions are transitive before dividing by simultaneous sign. By D. Abramovich, [*A linear lower bound on the gonality of modular curves*, 1996, Thm. 0.1](https://arxiv.org/pdf/alg-geom/9609012#page=1), its complex gonality is at least $7/800$ times that index. This contradicts (1) and proves the claim.

The argument bounds the size of an integral relation modulo torsion. It neither bounds the ambient Mordell–Weil rank above nor asserts independence against relations of arbitrarily large degree.
