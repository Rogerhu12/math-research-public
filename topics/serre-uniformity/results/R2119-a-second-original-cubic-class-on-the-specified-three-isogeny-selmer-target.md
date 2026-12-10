# A second original cubic class on the specified three-isogeny Selmer target

**Status: proved.** Session Astra-serre-272e3495-20261206; 2026-12-10 UTC. The groups below are those of the same specified original curve and coefficient. Their dimensions are not bounded uniformly here.

Let $E/\mathbf Q$ be non-CM and $p>37$ an actual nonsplit-normalizer prime with $3\parallel p+1$. Put $J=j(E)$, suppose $v_2J=v_3J=0$, and assume the original Cartan field $K$ equals the two-division sign field $\mathbf Q(\sqrt{J-1728})$. Write $H_2=\mathbf Q(E[2])$ and suppose $H_2/K$ is nontrivial. This holds as soon as any prime $q\ge5$ has $v_qJ>0$ not divisible by three. Let $H_p^{(3)}/\mathbf Q$ be the $S_3$ extension from the cubic quotient of the original projective rotation and its actual reflections.

Use the notation of the [original universal three-isogeny Selmer theorem](../notes/2026-12-07-the-original-cubic-rotation-as-a-rational-three-isogeny-selmer-class-for-every-cartan-field.md):

$$
 M=\mathbf Q(\sqrt{-3}),\quad
 \chi_d=\chi_K\chi_M,\quad L=\mathbf Q(\sqrt d),\quad B=KM,\quad
 e\in\{1,-1\},\quad e(p+1)/3=1\bmod3,\quad D=p^eJ .

$$
Here $L$ is real quadratic and $d\ne1$, since two splits in $K$ and is inert in $M$. Set $C_D:y^2=x^3+(D/2)^2$ and $C'_D:y^2=x^3-27(D/2)^2$. The three-isogeny $\varphi:C'_D\to C_D$ is the dual of the quotient by $(0,D/2)$; write a superscript $(d)$ for its rational quadratic twist. Suppose

1. for every $q\ne p,\ q\ge5,\ q=1\bmod3$ with $v_qJ>0,\ 3\nmid v_qJ$, the rational unit $p^e/2$ is a cube in $\mathbf Q_q^\times$;
2. either $3\mid v_pJ$, or $e+v_pJ\ne0\bmod3$.

Then both the cubic quotient of the **original $p$-rotation** and the cubic character of the **original two-division field** give classes in the same group

$$
                   \operatorname{Sel}_{\varphi^{(d)}}
                        \big((C'_D)^{(d)}/\mathbf Q\big).             \tag{1}

$$
If their $S_3$ fields are distinct, the two classes are linearly independent. They are always distinct when $3\mid v_pJ$. Consequently computing dimension at most one in (1), or in the full finite three-Selmer group of the same source, rules out the distinct-field branch, even with arbitrarily many positive cubic inertia primes and unrestricted true poles. In the equal-field branch the previously proved absolute bound for $H_2=H_p^{(3)}$ applies; §5 of that proof gives $p<8\,000\,000$. Thus for every actual $p\ge8\,000\,000$ satisfying the displayed local conditions, the dimension in (1), and the full finite three-Selmer dimension of its source, are both at least two. When $3\mid v_pJ$, this dimension bound holds already for every $p>37$. In particular if all the positive cubic inertia primes other than $p$ are two modulo three, condition 1 is automatic and the dimension test still applies. The result gives a necessary Selmer **dimension** and makes no Mordell–Weil rank assertion.

## 1. The two global classes and the explicit second radical

The kernel of $\varphi^{(d)}$ is $\mu_3\otimes\chi_d=\mathbf F_3(\chi_K)$. Both of the actual dihedral extensions define classes $z_p,z_2$ in $H^1(\mathbf Q,\mathbf F_3(\chi_K))$ using either orientation of their cubic parts. The universal theorem cited above places $z_p$ in (1), with no requirement that signs of its local inertia at different positive primes coincide. We verify the local images of $z_2$ for this **same** $D$. The two classes restrict to the two characters over $K$; restriction is injective by the degree-two restriction–corestriction identity. Thus their nonzero lines are equal precisely when their $S_3$ fields are equal.

Take $v\in L$ with $v^2=1-J/1728$; this generates $L$ since its squareclass is $-3(J-1728)$. Put $a=1-v,\ b=1+v$, so $J=1728ab$. The Kummer class of $z_2|_L$ can be chosen to be

$$
                                  \gamma=a/b .                        \tag{2}

$$
For an explicit verification set $k=J/(J-1728)=-ab/v^2$. A curve with the same two-division as $E$ has cubic $x^3-3kx-2k$ (quadratic twisting acts trivially on two-torsion). In the splitting formula over $B=L(\mu_3)$, the cubic radical is $k(1+\sqrt{1-k})=-ab^2/v^3$, equal to $a/b$ modulo cubes since $\sqrt{1-k}=1/v$. Its conjugate is inverse modulo cubes. Restricting from $L$ to $B$ has degree at most two and is injective on cubic classes. This proves (2) up to its harmless global inverse. Indeed it already comes from the point $(-ab,abv)\in C_{2ab}(L)$: its $y-(2ab)/2=-a^2b$ gives the inverse line. Thus this class comes from a point for the cube class $2J$. For the different coefficient $p^eJ$, membership must be checked anew.

For the kernel and descent conventions see Manjul Bhargava, Noam Elkies and Ari Shnidman, *The average size of the 3-isogeny Selmer groups of elliptic curves $y^2=x^3+k$* (2016), [Proposition 18 and Remark 19, p. 9](https://arxiv.org/pdf/1610.05759#page=9); its Proposition 29 gives the good-reduction local image, and the exact sequence (22) on p. 21 gives the passage to the full three-Selmer group.

For any completion $\mathcal L=L_w$, the $\varphi$-descent map on $C_D(\mathcal L)$ is given by $y-D/2$ modulo cubes, with the usual value at its zero. Its image contains the line generated by $D$ from the rational three-torsion. The local conditions for the twisted class over $\mathbf Q$ may be checked after restriction to $L$: restriction respects the descent map and the local norm on points gives corestriction on classes, while the local degree one or two is invertible modulo three. These are the descent and restriction conventions verified in the universal theorem.

## 2. Positive support, the coefficient, and the remaining places

At $q\ge5,\ q\ne p,\ v_qJ>0,\ 3\nmid v_qJ$, the number $1-J/1728$ has square roots in $\mathbf Q_q$ congruent to $1,-1$, so $L$ splits there. At the place with $v=1\bmod q$, $b=2\bmod q$, whence $b/2$ is a cube by Hensel. Thus

$$
      [\gamma]_w=[ab/b^2]_w=[\,2J\,]_w\quad
                        \text{in }\mathbf Q_q^\times/\mathbf Q_q^{\times3}.

$$
At the conjugate place the class is its inverse. At $q=2\bmod3$ every $q$-adic unit is a cube. At $q=1\bmod3$ condition 1 identifies $[2J]_w=[p^eJ]_w$. Either way (2) lies in the local torsion line at both places, independently of the number of these primes.

At $p$, $K_p=M_p$ are the same unramified quadratic field and $L$ splits. If $3\mid v_pJ$, the geometric two-division cubic inertia is trivial: the minimal discriminant is congruent to $-v_pJ\bmod3$, and the finite geometric good-reduction inertia at $p\ge5$ has order $12/\gcd(12,v_p\Delta_{\min})$. In fact $z_2$ is locally trivial since any exterior element on $E[2]$ is a transposition: at an inert base prime its square represents Frobenius over $K_p$ up to inertia. On the other hand $z_p$ has nonzero cubic inertia, because its valuation on $L_w=\mathbf Q_p$ is $\pm(e+v_pJ)\bmod3$ by the original theorem. This proves the claimed independence in this case. If $3\nmid v_pJ$ and $e+v_pJ\ne0\bmod3$, the coefficient $D$ generates all of $\mathbf Q_p^\times/\mathbf Q_p^{\times3}$, since $p=2\bmod3$. Hence (2) also meets the local condition. When the two valuations cancel, the local torsion-line argument does not apply; this case was excluded in condition 2.

At any true pole the local Tate action on $E[2]$ has order at most two on the whole decomposition group, and restriction to $G_K$ kills it. The corresponding class over $L_w$ is zero by further restriction to $B$ and degree-two injectivity. At other $q\ge5,\ q\ne p$, the finite two-division character is unramified once restricted to $K$: an order-four geometry gives a transposition on $E[2]$, and geometric third-order inertia requires positive $v_qJ$ prime to three. Here $\gamma$ is unramified as a local cohomology class after restricting to $L_w$, and $D$ can be rescaled by a cube to a unit. The good-reduction prime-to-three isogeny has the unramified local subgroup in its Kummer image. More explicitly, the class itself has trivial restriction to inertia after restriction to $B$; the residual extension $B/L$ of degree at most two permits the same conclusion on inertia over $L$.

At two, the ordinary good quadratic twist and its two-division stable line show that $z_2$ is trivial on the decomposition group over $K$, as in [the one-prime ring-class retraction](R2119-the-original-two-division-cubic-character-and-the-full-ring-class-retraction-at-one-inertia-prime.md). At three the curve has a good quadratic twist, so $E[2]$ is unramified. Three splits in $K$ and $L_w=M_3=\mathbf Q_3(\mu_3)$. The coefficient $D$ is a three-adic unit. The unramified cubic line in $M_3^\times/M_3^{\times3}$ lies in the local image here, as verified in §3 of the universal theorem: over $M_3$ this isogeny is, up to isomorphism and unit, $1-\zeta_3$, with self-orthogonal Kummer image for the Hilbert pairing. The image is contained in the unit classes, since $(y-D/2)(y+D/2)=x^3$ and the two factors differ by a unit when integral; negative valuations are multiples of three. The orthogonal complement of all units is the unramified line and is therefore in the image. The infinite place has no cubic obstruction. This completes the independent local verification for $z_2$.

Finally $C_D^{(d)}[\widehat{\varphi^{(d)}}](\mathbf Q)=0$ since the kernel character is the nontrivial $\chi_d$, so the isogeny Selmer group (1) injects into the full finite $\mathrm{Sel}_3((C'_D)^{(d)}/\mathbf Q)$. If the field equality occurs, apply the [absolute bound for the actual two-division field equal to the rotation cubic quotient](../notes/2026-12-07-an-absolute-bound-for-every-original-two-division-field-equal-to-the-rotation-cubic-quotient.md). The earlier [specified-target Selmer-rank calculation](R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets.md) also treats rank-one fixed targets and a cancellation branch at the coefficient prime; the present argument needs the non-cancellation condition at an active $p$ and explicitly puts **two** original classes in one isogeny Selmer group. The fixed-target rank formulas or the vanishing of this varying group on all remaining inputs do not follow from the local cube tests.
