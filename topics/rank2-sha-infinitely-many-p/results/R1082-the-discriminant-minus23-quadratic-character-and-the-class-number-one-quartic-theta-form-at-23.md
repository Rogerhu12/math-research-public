# The discriminant $-23$ quadratic character and the class-number-one quartic theta form at conductor 23

**已证明。** 小素数 $3$ 的两支下降有一个固定的双重 CM 权一形式。其在 $K=\mathbf Q(\sqrt{-23})$ 上的诱导角色来自显式数 $23+2\sqrt{-23}$，在 $I'=\mathbf Q(\sqrt{-3})$ 上的诱导角色是导子恰为 $23$ 的四次环类角色。取相同方向的伴随角时，对每个移动角色都能保留这个固定因子。其实二次子域中的显式单位可与原伴随导数在同一辅助素数处同时取本原读数。

## The two induction descriptions

Write $s=\sqrt{-23}$, $t=\sqrt{-3}$, $F=\mathbf Q(st)=\mathbf Q(\sqrt{69})$. Fix
$$
 \alpha=23+2s,\qquad \alpha\bar\alpha=621=3^3\cdot23=9\cdot69 .
$$
At the split prime $3$ the element $\alpha$ is zero modulo precisely one of the two primes, so its two valuations are $3,0$. At the ramified prime above $23$ its valuation is one. There are no other odd valuations. In each dyadic component of $K$ it is congruent to $1\bmod4$, and adjoining its square root is split or unramified there (use $(1+\sqrt\alpha)/2$, whose defining discriminant is the unit $\alpha$). Thus the quadratic Hecke character $\xi$ of $K(\sqrt\alpha)/K$ has conductor exactly $\mathfrak r_3\mathfrak r_{23}$ with the indicated choice above $3$. Its conjugate satisfies
$$
  \xi\,\xi^c=\gamma=\chi_{-3}\circ N_{K/\mathbf Q}.
$$
Indeed the product cuts out $K(\sqrt{69})=K(t)$. On rational ideles $\xi$ has the two nontrivial quadratic unit characters at $3$ and $23$ and is even. It therefore restricts to $\chi_{69}=\chi_{-3}\chi_{-23}$.

The square classes of $\alpha,\bar\alpha$ are independent over $K$, by their two different odd valuations at $3$. Complex conjugation interchanges them. The normal closure $M=K(\sqrt\alpha,\sqrt{\bar\alpha})$ has dihedral group of order eight over $\mathbf Q$. The representation $\rho=\operatorname{Ind}_{K}^{\mathbf Q}\xi$ is the faithful two-dimensional signed-permutation representation. Its determinant is $\chi_{-23}\chi_{69}=\chi_{-3}$, so its rotation subgroup fixes $I'$. Restriction to this subgroup splits into the two faithful inverse order-four characters. Accordingly
$$
 \operatorname{Ind}_{K}^{\mathbf Q}\xi
   =\operatorname{Ind}_{I'}^{\mathbf Q}\vartheta ,
 \qquad \vartheta^c=\vartheta^{-1}.
$$
The conductor of the induction from $K$ is $23\cdot(3\cdot23)$. Applying the conductor–discriminant formula to induction from $I'$ gives $N_{I'/\mathbf Q}\mathfrak f_\vartheta=23^2$. Since $23$ is inert in $I'$, the conductor is exactly $(23)$. Comparing determinants gives $\vartheta|_{\mathbb A_\mathbf Q^\times}=1$. Class number one in $I'$ identifies its ring class group at $23$ with
$$
 (\mathbf F_{23^2}^\times/\mathbf F_{23}^\times)/(\mathcal O_{I'}^\times/\{\pm1\})
 \simeq C_{24}/C_3\simeq C_8.
$$
The pair $\vartheta,\vartheta^{-1}$ is precisely the pair of order-four characters of this group. This proves equality of the normalized weight-one theta newforms, including their primitive conductor $3\cdot23^2$ and nebentypus $\chi_{-3}$. The local order-three unit is retained in the quotient.

## A fixed lower factor at every moving angle

Use the original target genus $\gamma$ of conductor $3$ and the unweighted companion for the two true descending $3$-lines. Let $\Lambda$ denote the common algebraic weight character in the two toric periods. For an anticyclotomic moving ring character $\eta$ take the two factors with the same angle. The two Hecke characters to be induced are then
$$
 \chi_1=\xi^c\Lambda\eta,\qquad \chi_2=\xi .
$$
Their products $\chi_1\chi_2$ and $\chi_1\chi_2^c$ are respectively $\gamma\Lambda\eta$ and $\Lambda\eta$. Thus the lower theta factor is the same weight-one form from $I'$ at every angle, even though $\operatorname{Ind}_K^\mathbf Q(\xi\eta)$ would usually lose that second induction description. This is a character identity and a normalized newform identity. A change between two theta models of specific translated Schwartz vectors must still transport their local measures and vectors.

For the point logarithm polynomials of the two full $q$-orbits, the common augmentation is zero when $q$ is inert in $K$ and the Gaussian field. This follows pointwise from $a_q=0$. In $(\mathcal O/p^a)[X]/(X^3)$, the coefficient of $X^2$ in their product in the same variable $Z=1+X$ is the product of their two actual first moments, with positive sign. The $3$-character, the three maximal ideal classes, and both $32$-orientations are the ones of the [signed descending-isogeny construction](R1082-the-two-signed-descending-three-isogenies-for-the-twist-from-E73-to-E219.md). This coefficient identity concerns those two point polynomials. The replacement of a local test by a different translate cannot be deduced from it.

## A simultaneous real-unit digit and a primitive companion

Fix sufficiently large $p\equiv7\bmod8$ splitting in $K$ and inert in $I'$, and $m=p^a$. There are infinitely many such study primes by the independence of the three quadratic fields $K,I',\mathbf Q(i)$ (equivalently, by their distinct fundamental discriminants and their products). Put
$$
 \varepsilon=(25+3\sqrt{69})/2.
$$
It is a norm-one unit of infinite order. In $K I'$ the two units $(s\pm3t)/2$ multiply to one, and their squares are $(-25\pm3st)/2$. For the sufficiently large $p$ under consideration $\varepsilon$ is not a $p$th power in any of the fixed fields below, by finite generation of the unit group.

Take $I=\mathbf Q(i)$, $L=IM$, and the three chosen primes $\mathfrak p,\mathfrak p_2,\mathfrak p_{73}$ in $K$ above $p,2,73$. Choose generators of their cubes (the class number is three), and write $\delta_v=\pi_v/\bar\pi_v$. Over $L$ the three $\delta_v$ and $\varepsilon$ are independent modulo $p$th powers. At each of the three primes in turn, the corresponding nonzero valuation is $\pm3$ times a ramification factor dividing the fixed degree $[L:K]$, a $p$-unit. This first detects all three coefficients. A $p$th root of a unit is a unit, giving the last independence assertion.

Write $B=L(E_{73}[p^{a+1}])$. This is abelian over $L$ by Gaussian CM and contains $\mu_{p^{a+1}}$. The independence persists over $B$. Indeed, over $L(\mu_p)$ independence is unchanged by prime-to-$p$ degree. If an element of that independent span had a $p$th root in $B$, its splitting field over $L$ would be abelian. The cyclotomic group acts nontrivially on its order-$p$ Kummer translations, since the radicand lies in $L$ and $\mu_p$ is not in $L$. This is a contradiction. The four Kummer translations at level $m$ are then independent and full over $B$, by reduction modulo $p$ and Nakayama. Denote the joint extension by $B'$.

We specify the original Frobenius conditions as well. In $M/\mathbf Q$ choose an order-four rotation, so the desired prime is inert in $K$ and splits in $I'$. On $KI(E_{73}[p^{a+1}])$ take complex conjugation times a scalar $1+p^a$ on the elliptic module, fixing $K$ on the scalar part. The two prescriptions agree on their intersection. Indeed $M/K$ is elementary abelian of order four and each of its three quadratic subfields ramifies at at least one prime over $3$, by the valuations of $\alpha,\bar\alpha$. The elliptic coefficient field with $KI$ is unramified there. The required scalar and the scalar $-1$ over the fixed field are supplied by the CM local units at the good Gaussian-inert study prime (or by ray-class approximation). The determinant $-(1+p^a)^2$ gives $v_p(q+1)=a$ and $q$ is inert in $I$. All these prescriptions define a joint lift over $B$.

Such a Frobenius inverts each $\delta_v$ and $\varepsilon$ and inverts $\mu_m$. Its conjugation action on the four Kummer translations is therefore trivial. Modifying any lift changes its square by twice the prescribed translation. This makes the $p$-radical and $\varepsilon$ each primitive and the two other radicals trivial in the $m$-quotient of their residue norm-one circles. In particular the Artin digit can be normalized by $d_q([\mathfrak p])=1$ and then $d_q(\varepsilon)$ is a unit (using the chosen common residue embedding). The exponents for the $\delta_v$ count the ideal cubes and differ from the Artin coordinates by the $p$-unit $3$. The residue-field Kummer exponent differs from the norm-one-circle exponent by $q-1$, again a $p$-unit.

For completeness retain the two global reference classes. The nontorsion negative maximal CM trace on $E_{73}(K)$ gives a primitive negative Kummer class at every level after fixed exclusions. The zero usual Selmer group on $E_{73}/\mathbf Q$ gives, by Poitou–Tate after relaxing just the study place, a positive class with primitive singular localization there. Their restrictions modulo $p$ to $G_{B'}$ have joint image $E_{73}[p]^2$. The scalar $-1$ fixing $L$ and the chosen four roots is central over $K$. On the radicals every $K$-automorphism acts by a root of unity times the root or its inverse, and this commutes with the indicated scalar lift. Sah's lemma kills the inflation. Absolute irreducibility and scalar endomorphisms of the Gaussian normalizer module over $K$, together with the opposite conjugation signs, exclude a graph between the copies. Thus translations over $B'$ prescribe nonzero finite coordinates of both classes on the square of the chosen Frobenius, using the respective $1-c,1+c$ projections. Chebotarev gives infinitely many such $q$ at every $a$.

The native finite–singular formula with $a_q=0$ now gives a primitive singular localization of the full companion derivative at $q$. Global Tate reciprocity pairs it with the positive relaxed class. The pair of equal study-place invariants must therefore both be primitive, since $2$ is a unit; all remaining places are usual. Over the unramified ring-class completion its formal logarithm divided by $p$ keeps this primitivity. This is exactly the proof of the [study-relaxed companion theorem](R1082-a-study-relaxed-class-makes-the-companion-derivative-primitive-and-recovers-the-original-second-coefficient.md), with $E_{73}$ in place of $E_1$, the complete three-class trace in place of a single maximal point, and an explicit check of the extra fields. The fixed inputs are proved in [the rank and companion computation](R1082-two-independent-points-on-E219-and-its-fixed-rank-one-companion.md).

The real-unit digit and the companion derivative can consequently both be primitive on the same ray, with the $-3$ genus labels fixed. An equality identifying the real-unit digit with the difference of the two descending first moments would be an additional geometric assertion. The arithmetic of the quartic theta representation alone supplies neither that equality nor the nonvanishing of the difference.
