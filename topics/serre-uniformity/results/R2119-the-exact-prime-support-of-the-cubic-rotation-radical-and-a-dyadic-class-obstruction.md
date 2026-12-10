# The exact prime support of the cubic rotation radical and a dyadic class obstruction for arbitrary original denominators

Status: **Proved**.

Let $E/\mathbf Q$ be non-CM with $J=j(E)$, and let $p>37$ be an actual nonsplit-normalizer prime. Assume

$$
 p\equiv2,5\bmod9,\qquad\text{equivalently }3\parallel p+1.

$$
Let $K=\mathbf Q(\sqrt{-d})$ be the actual Cartan quotient field, $d>0$ squarefree. Suppose $K\ne M=\mathbf Q(\zeta_3)$, and put $F=\mathbf Q(\sqrt{3d})$. It is real quadratic. At $p$ put $\delta=v_p\Delta_{\min}$, $B_\delta=1-\delta(p^2-1)/12$. The following finite set uses the original invariant and the actual coefficient place:

* Include $2$ if and only if $3\nmid v_2J$.
* Include precisely the $q\ge5$, $q\ne p$, with $v_qJ>0$ and $3\nmid v_qJ$.
* Include $p$ if and only if $3\nmid B_\delta$.
* Include $3$ if and only if $v_3J>3$ and $3\nmid v_3J$.

Write $S$ for this set. Every $q\in S$ splits in $F$. Fix either prime $\mathfrak q$ over each $q$ independently. In the **ordinary** real quadratic class group there are signs $\epsilon_q=\pm1$ with

$$
                    \sum_{q\in S}\epsilon_q[\mathfrak q]=0
                            \quad\text{in }\operatorname{Cl}(F)/3.       \tag{1}

$$
Each listed prime occurs with nonzero coefficient. The proof gives its exact valuation support in the Kummer line of the actual cubic rotation quotient. The entry at 3 concerns the valuation of a radical; its local unit part can still give wild ramification.

In particular suppose $[J]_3=[2p^j]_3$ where $j=2$ for $p=2\bmod9$ and $j=1$ for $p=5\bmod9$. Then $S=\{2\}$, and **either prime above two in $F$ is a cube class**. This applies to all rational $J$ in the indicated class, including all signs and all genuine denominators, without any bound on $d$. Section 4 gives infinitely many explicit rotation fields excluded for every such input.

## 1. The reflection of the actual cubic quotient

By the [remaining image theorem](R1-exact-remaining-image.md) the residual projective rotation group has order $p+1$. Its unique cubic quotient together with a reflection gives an actual $S_3$ extension $L_\rho/\mathbf Q$ whose quadratic field is $K$. Write $\rho$ for either faithful character of $\operatorname{Gal}(L_\rho/K)$. Here $v_3(p+1)=1$, so every order-three projective rotation is detected by $\rho$. The field $V=KM=FM$ is biquadratic. The [original rotation Selmer theorem, §1](../notes/2026-12-07-the-original-cubic-rotation-as-a-rational-three-isogeny-selmer-class-for-every-cartan-field.md) identifies this line in the following mirror field and proves stronger local Kummer-image membership. The extension $L_\rho M/V$ is cyclic cubic because $M\ne K$. Its Kummer line in $V^\times/V^{\times3}$ descends to $F^\times/F^{\times3}$ and is inverted by quadratic conjugation there.

Indeed the Galois action on the cyclic cubic group is $\chi_K$; its action on $\mu_3$ is $\chi_M$. By the Kummer pairing the line has character $\chi_K\chi_M=\chi_F$. To descend a class fixed by the order-two $\operatorname{Gal}(V/F)$, take the square of the norm of any representative: after extending back it gives the original class to the fourth power and hence the original class. Extension on classes is injective by norm and the prime-to-three degree. Thus choose any representative $\lambda\in F^\times$ of a generator of this line. Its valuation is zero modulo three at any nonsplit rational prime of $F$, and at a split pair the two valuation residues are opposites.

At $q\ne3$ a nonzero valuation modulo three is equivalent to cubic ramification after passing to $V$. A unit gives an unramified extension since the cube-root equation is étale there. Conversely an unramified extension has unchanged value group. All quadratic base changes in this argument have ramification indices prime to three.

## 2. Places outside three

When $3\nmid v_2J$, at 2 the [original dyadic table](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) gives order-three projective inertia and makes 2 inert in $K$. Thus the two primes in $F$ have opposite nonzero valuations of $\lambda$, and $d\equiv3\bmod8$ in this case. If $3\mid v_2J$, then $J$ is a cube over $\mathbf Q_2$ since every dyadic unit is a cube. The three-partition resolvent of the four projective lines of $E[3]$ has splitting field $\mathbf Q_2(\zeta_3,\sqrt[3]J)$, which is unramified. A geometric order-three inertia element, if present, would act faithfully on $E[3]$ projectively (the level-three congruence subgroup is torsion-free and the geometric order-three automorphism is nonscalar). Its image cannot vanish in the permutation of the three partitions, whose kernel in $S_4$ is a four-group. Thus no cubic inertia occurs. This is the dyadic argument of [the original three-isogeny Selmer theorem, §2](../notes/2026-12-07-the-original-cubic-rotation-as-a-rational-three-isogeny-selmer-class-for-every-cartan-field.md). At every potentially multiplicative $q\ne p$, actual projective inertia is trivial by the [Tate local criterion](R2-exact-tate-local-criterion.md). In particular the true denominator introduces no auxiliary terms.

At a potentially good $q\ge5,\ q\ne p$, the faithful finite geometric inertia has order $12/\gcd(12,v_q\Delta_{\min})$. Its three-part is nontrivial exactly when $3\nmid v_q\Delta_{\min}$, equivalently $3\nmid v_qJ$. In that case the good special fiber has an order-three automorphism, hence $v_qJ>0$. Scalar matrices in the residual rotation realization cannot absorb this three-part because $3\nmid p-1$. Restricting to $V$ removes no three-part. This proves the second entry in the list in both directions.

At $p$ the [actual inertia formula, (294.4)–(294.7)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) gives the two characters with exponents $B_\delta,pB_\delta$ on fundamental tame inertia of level two. Projectivization retains the cubic component because $3\nmid p-1$; it survives exactly when $3\nmid B_\delta$. This proves the coefficient-prime entry without identifying this characteristic-$p$ action with the geometric action on the two-torsion.

## 3. The residual characteristic three

Fix a local field $U$ over $\mathbf Q_3$ obtained by adjoining $K,M$ and the two-division sign field $k=\mathbf Q(\sqrt{J-1728})$, in one local closure. Its degree and ramification index are powers of two. Both the cubic rotation character and the $A_3$-character $\theta$ of the action on the three nonzero two-torsion points are defined on $G_U$; the latter is allowed to be locally trivial. Identify their character values with $\mu_3$.

The original denominator theorem makes $E$ potentially good at three. The finite geometric inertia on $I_U$ embeds via $E[p]$ in the cyclic Cartan, since $U$ contains $K$. Faithfulness follows from its action on prime-to-three Tate modules and $p>37$ (the automorphism group of the good special fiber has order dividing 24). The action on $E[2]$ detects the three-primary part of this same geometric group, since the kernel of reduction from $\mathrm{GL}_2(\mathbf Z_2)$ is pro-two. Its sign is trivial on $G_U$, so the image on the three labels is cyclic of order dividing three. The cubic rotation also detects every nontrivial three-part of the same cyclic image because $3\nmid p-1$ and $v_3(p+1)=1$. Consequently, on $I_U$, the two characters agree up to inversion, including the case where both are trivial. Their quotient after this choice is unramified.

Write $D=(1728-J)/27$ and $\alpha_\pm=8\pm\sqrt D$; $U$ contains these elements. The Kummer line of the actual two-division character over $U$ is generated by $\alpha_+/\alpha_-$, with either orientation. For completeness, on a short model $Y^2=X^3+A X+B$ choose $w^2=-3\Delta$ so that $c_6/(3w)=\sqrt D$. The Cardano radicands are $w\alpha_+/576$ and $-w\alpha_-/576$, whose product is $(-A/3)^3$. Their ratio therefore has the same Kummer line as either radicand. Cardano's equations in both directions over the field containing $\zeta_3$ recover the extension of the three abscissae. This applies also when the local cubic character is trivial.

An unramified Kummer character at three must have valuation divisible by three, since an unramified extension does not enlarge the value group. The character comparison on $I_U$ thus gives

$$
                   v_U(\lambda)=\pm v_U(\alpha_+/\alpha_-)\pmod3 .

$$
If $m=v_3J\le3$, the ratio has valuation zero modulo three. Indeed if $D$ is nonsquare locally its two conjugates $\alpha_\pm$ have equal valuations. If $D$ is square in $\mathbf Q_3$, their sum is 16 and their product is $J/27$ of valuation $m-3\le0$; negative valuations must be equal, and if the product is a unit both are units. If instead $m>3$ then $D=64-J/27$ has square unit residue in $\mathbf Q_3$. Its two roots give $\alpha_\pm$ with valuations $0,m-3$ in some order. Thus the ratio has nonzero valuation modulo three precisely in the stated three-adic case. Passing to and from $U$ multiplies valuations only by powers of two. In particular a nonzero residue forces 3 to split in the rotation mirror $F$, even though the local two-division and rotation sign fields need not have been specified to agree.

The principal ideal of $\lambda$ is now, up to a fractional ideal cube, the product of $(\mathfrak q/\bar{\mathfrak q})^{\epsilon_q}$ for exactly the displayed $q$. Each conjugate prime class is the inverse since their product is rational principal. Dividing by 2 in the quotient modulo 3 proves (1).

For the specified cube class, at $q\ge5$, $q\ne p$, every valuation of $J$ is divisible by three. Also $3\mid v_3J$. At $p$ one has $\delta\equiv-j\bmod3$. Since $(p^2-1)/12\equiv1\bmod3$ for $p=2\bmod9$ and $2\bmod3$ for $p=5\bmod9$, the prescribed $j$ makes $3\mid B_\delta$. The general assertion gives $[\mathfrak l]\in3\operatorname{Cl}(F)$ for either dyadic prime. Whenever the actual two-division sign field also equals $K$, the [ordinary actual mirror theorem](R2119-the-actual-coefficient-prime-in-the-ordinary-class-group-of-the-mirror-field.md) on $F$ now gives $[\mathfrak p]\in3\operatorname{Cl}(F)$ as well: in its split dyadic high row the specified relation $j[\mathfrak p]+[\mathfrak l]=0$ has vanishing second term, and in the low row this is already its conclusion. For example this separates the two ordinary classes for every integral $J<1728$ of the specified class at $p=5\bmod12$, by the [original sign law](R1927-original-denominator-squareclass-law-and-integral-entanglement.md).

## 4. Infinitely many excluded rotation fields, with no search for an exceptional prime

Take any odd $t\ge5$ prime to 3 such that $D_t=4t^3-27$ is nonsquare. The real quadratic field $F_t=\mathbf Q(\sqrt{D_t})$ has a split dyadic prime whose class is not a cube. To see this, $X^3-tX-1$ is irreducible modulo two and hence over $\mathbf Q$, with positive nonsquare discriminant $D_t\equiv1\bmod8$. Its totally real $S_3$ splitting field is cyclic cubic over $F_t$ and everywhere unramified there. At 2 and 3 the polynomial discriminant is prime to the residue characteristic. At $q\ge5$ a triple root is impossible: the second derivative would force that root to be zero, which the constant term excludes. When the polynomial has any repeated root it therefore has a simple rational root modulo $q$ (the multiplicities one and two are distinct), so Hensel gives a rational root locally. The decomposition group then fixes a root and has order at most two. This rules out relative cubic inertia also when the polynomial discriminant contains square factors. At infinity the splitting field is totally real. Both primes above two have Frobenius of order three since the original polynomial is irreducible modulo two. Ordinary Artin reciprocity proves the noncube assertion. No squarefreeness assumption on $D_t$ is used.

It follows that $K_t=\mathbf Q(\sqrt{-3D_t})$ cannot be the rotation field for **any** of the specified $S=\{2\}$ original inputs. The conclusion also applies to the broader $S=\{2\}$ criterion above with arbitrary denominator valuations. These $K_t$ form an infinite set. Indeed $4x^3-27$ has infinitely many prime divisors of its values: if their list were finite, take $x$ a multiple of 27 times their product. The quotient $(4x^3-27)/(-27)$ is then an integer congruent to one modulo every prime on the list, and can have absolute value greater than one. Every new prime $q\nmid6$ dividing a value gives a simple root modulo $q$, since $12x^2\not\equiv0\bmod q$ there. Lift that residue so the value has valuation exactly one at $q$, and impose oddness and $t\equiv1\bmod3$ by the Chinese remainder theorem. Taking $q$ outside the previous field discriminants gives a new $F_t$ and a new $K_t$. For any preassigned $p>37$ in the stated residue classes, one may take $q\ne p$ and impose $4t^3-27\equiv1\bmod p$ as well: cubing is bijective modulo $p$. Then $p$ splits in $F_t$ and is inert in $K_t$, so the excluded family can satisfy this original coefficient-place condition.

The old class-order tests for split primes in the imaginary **rotation field** concern a different field; 2 here is inert in $K$ and split in its real mirror $F$. The [ordinary coefficient-prime mirror relation](R2119-the-actual-coefficient-prime-in-the-ordinary-class-group-of-the-mirror-field.md) uses the original two-division character and its sign. Equation (1) instead uses the actual cubic quotient of the $p$-rotation with its intrinsic coefficient inertia and, at three, compares the two genuine inertia actions. It excludes the explicit fields above but does not bound the set of remaining $d$ or $p$.


## 5. One ring class for all the actual poles and a unit test even when the ordinary class test is automatic

Set $f=\prod_{q\mid\operatorname{den}J}q$ (or one if $J$ is integral). The same support relation (1) holds in

$$
                    \operatorname{Pic}(\mathbf Z+f\mathcal O_F)/3.       \tag{2}

$$
One can replace the full product by any divisor. In the ordinary ray class group of $F$ modulo $f\mathcal O_F$, before descending to (2), the exact statement is $\sum_{q\in S}\epsilon_q([\mathfrak q]-[\bar{\mathfrak q}])=0$ modulo cubes.

In fact the previously proved [original rotation Selmer theorem, §2, true poles](../notes/2026-12-07-the-original-cubic-rotation-as-a-rational-three-isogeny-selmer-class-for-every-cartan-field.md) gives that $\lambda$ is locally a cube at every pole. Tate uniformization makes the linear image triangular up to a scalar twist, and over the Cartan field its triangular elements of the nonsplit Cartan are scalar. Equivalently projective inertia is trivial and the projective Frobenius has order at most two, becoming trivial over the Cartan field. Restriction to $V$ kills the cubic character, then prime-to-three restriction descends the local cube condition to $F$. Choose one global $\beta\in F^\times$ approximating a cube root at each place of $F$ above $f$, so that $\lambda/\beta^3$ is a unit congruent to one at all these places. Weak approximation applies to this single finite set of places, including both components in the split cases. The principal ideal of $\lambda/\beta^3$ is now trivial in the ray class group and has no factor above $f$. All the primes of $S$ are disjoint from the denominator. Its remaining exponents modulo three are unchanged, proving the ray claim. In the ring class group rational principal ideals prime to $f$ are trivial, so dividing by 2 gives (2).

For $S=\{2\}$, (2) tests the same dyadic prime even when $3\nmid h(F)$. Concretely fix $\mathfrak l$ above two, $t=\operatorname{ord}_{\operatorname{Cl}(F)}[\mathfrak l]$ and $(\pi)=\mathfrak l^t$; now $3\nmid t$. Choose $s$ with $st\equiv1\bmod3$, put $z=(\pi/\bar\pi)^s$, and let $\eta$ be a real fundamental unit. Orient the rotation line with residue $+1$ at $\mathfrak l$. Its class must equal $[z\eta^a]$ for **one** $a\in\mathbf F_3$, since the difference has cube ideal, there is no ordinary three-torsion and the unit classes are generated by $\eta$. Norm $-1$ is allowed as $-1$ is a rational cube. Hence at every single true pole $q$, this common $a$ must satisfy

$$
                z\eta^a\in(F\otimes\mathbf Q_q)^{\times3}.             \tag{3}

$$
The residue test at these odd $q\ne3$ suffices. These are local units at a pole, with norm a rational cube. If $q$ is inert in $K$ its anti-invariant unit cube quotient is zero: when $q=2\bmod3$ the two split $F$-components have no nontrivial unit cube classes, and when $q=1\bmod3$ the norm-one subgroup of $\mathbf F_{q^2}^\times$ has order $q+1$ prime to three. If $q$ splits in $K$, that anti-invariant unit cube quotient has dimension one (the two opposite components when $q=1\bmod3$, the norm-one line over $\mathbf F_{q^2}$ when $q=2\bmod3$). Thus two split-in-$K$ candidate poles which individually give different required exponents $a$ cannot occur together. This is a joint necessary test on the actual support, with no assertion that arbitrary candidate primes are realized as poles.

When the two-division sign field equals $K$ and $[J]_3=[2p^j]_3$ as above, the coefficient prime is also a cube in this **same** ring class group. Indeed the separate two-division line $\alpha_+/\alpha_-$ in $F$ has the two opposite residues $\pm j$ at $p$, zero or opposite nonzero residues at 2, and zero elsewhere by the actual mirror factorization. Its restriction to each true pole is also locally cubic: the Tate curve has a rational nonzero two-torsion point there, up to a quadratic twist which preserves all two-torsion, so the whole two-division action has order at most two. After adjoining the quadratic fields and $M$ its cubic character is trivial, and prime-to-three restriction descends. The same simultaneous approximation argument gives a ring-class relation between $[\mathfrak p]$ and possibly $[\mathfrak l]$; (2) already kills the latter modulo three.

For $S=\varnothing$ and $3\nmid h(F)$, the nonzero rotation Kummer line is exactly the line of $\eta$, again by the exact sequence of virtual units and the ordinary class group. Here (1) alone has no entries, while each actual pole must satisfy $\eta\in(F\otimes\mathbf Q_q)^{\times3}$. This applies, for example, on the other cube branch $[J]_3=[p^j]_3$ with the same $p,j$: now $3\mid v_2J$ and $3\mid B_\delta$. The local type statements themselves, including the Tate and wild-three inertia comparison, come from the earlier rotation Selmer construction. Equations (1)–(3), the separated ordinary and ring classes, and the explicit excluded rotation fields are their class-group consumers.
