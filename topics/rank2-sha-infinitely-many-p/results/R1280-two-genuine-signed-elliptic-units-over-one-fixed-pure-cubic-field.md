# R1280 — Two genuine signed elliptic units over one fixed pure cubic field

**Proved.** Take the rational rank-two curve $E_{24}:y^2=x^3+24$ and the rank-one curve $A:y^2=x^3-72$. For every sufficiently large inert $p$, the original second anticyclotomic coefficient for the rational $3$-isogenous curve $E_{-648}$ is nonzero exactly when one of two specified global Brauer classes over the fixed cubic field $F=\mathbf Q(\sqrt[3]{3})$ is nonzero modulo $p^m$ for some $m$. This implies finiteness of the whole usual $\Sha(E_{24}/\mathbf Q)[p^\infty]$. The theorem computes both local invariants at the primes of $F$ over $p$, and supplies a fixed cubic unit giving an explicit nonzero reference at every $p$. Proving nonvanishing of the original comparisons for infinitely many $p$ remains open.

Let $K=\mathbf Q(\omega)$, $s=\sqrt[3]{3}>0$, $F=\mathbf Q(s)$ and $D=K(s)$. Use the fixed rational curves
$$
 E:y^2=x^3-648,\qquad A:y^2=x^3-72 .
$$
The curve $E$ is rationally $3$-isogenous to $E_{24}$, which has algebraic rank two and sign $+1$ as recorded in [R1257](../results/R1257-one-native-e24-weight-and-four-complete-partial-fourier-comparisons.md) (the E24 rank certificate is [R1211](../results/R1211-the-e24-e-minus3-pair-and-all-36-rational-labels-after-one-seven-neighbor.md)). The test below concerns the complete anticyclotomic second coefficient over $\mathbf Q_p$. For this test its valuation can be arbitrarily large and finite. It uses a different first entry from [R1272](../results/R1272-the-complete-e24-brauer-class-over-one-fixed-sextic-field.md).

## Rank-one input

The discriminant of the given model of $A$ is $-2^{10}3^7$, minimal at $2$ and $3$ since these valuations are less than twelve. At $2$ the $I_0^*$ step of Tate's algorithm has polynomial $T^3-9$ with separable reduction. At $3$ we have $3^2\mid a_6$, $3^3\mid b_8$ and $v_3(b_6)=2$, so the type is IV. Ogg's formula gives conductor exponents $10+1-5=6$ and $7+1-3=5$. Both bad Euler factors are one, and $N=15552$. The rational point $(6,12)$ has double with $x$-coordinate $33/4$ and is nontorsion by Nagell–Lutz.

Set $c=2\pi/\sqrt N=\pi/(36\sqrt3)$, which lies between $1/20$ and $1/18$. The good coefficients of $L(A,z)=\sum a_n/n^z$ satisfy $|a_n|\le d(n)\sqrt n\le2n$. They are supported at $n\equiv1\bmod6$, since an inert prime to an odd exponent gives zero. Up to 49 the nonzero pairs are
$$
(1,1),(7,1),(13,7),(19,-1),(25,-5),(31,7),(37,-11),(43,-13),(49,-6).
$$
These integers follow by summing $-\left(\frac{x^3-72}{\ell}\right)$ for $x\bmod\ell$ at each good prime and applying the quadratic Euler recurrence. Every initial sum of $a_n/n$ through $1\le n\le49$ exceeds $9/10$. Abel summation bounds the corresponding truncated sums with decreasing positive weights $e^{-cn}$ or $E_1(cn)$ from below by $(9/10)e^{-c}$ or $(9/10)E_1(c)$, where $E_1(x)=\int_x^\infty e^{-y}dy/y$. The first tail is at most $2e^{-55c}/(1-e^{-6c})<4/7$, using $e^{11/4}>14$, $e^{3/10}>4/3$. The second tail is at most this times $1/(55c)$. Since $e^{-c}>17/18$ and $E_1(c)\ge e^{-1}\log(1/c)>2/3$, both complete sums are positive. If the sign were positive, the split Mellin integral would give $L(A,1)=2\sum(a_n/n)e^{-cn}>0$, contradicting the rank-zero theorem and the exhibited point. The sign is negative, and differentiation of the Mellin identity gives $L'(A,1)=2\sum(a_n/n)E_1(cn)>0$. Thus $A$ has exact analytic rank one, and Gross–Zagier–Kolyvagin gives finiteness of its usual Sha.

## The characters and the global cup

From now on omit the fixed small exceptions and take $p$ inert in $K$, $\mathcal O=\mathcal O_{K,p}$, $\Phi=K_p$. Write $\Gamma$ for the anticyclotomic Galois group, $K_n/K$ for its degree-$p^n$ layer, $G_n=\operatorname{Gal}(K_n/K)$ and $t=\gamma-1$ for a fixed generator. Both rational curves use their own genuine normalized global signed elliptic-unit system $z_{B,n}\in H^1(K_n,T_B^\vee(1))$ in Burungale–Kobayashi–Ota (BKO), Proposition 3.1 and (3.1)–(3.2). Write $\widetilde z_{A,n}$ for the conjugate of $z_{A,n}$ in $H^1(K_n,T_A)$. The fixed CM isomorphism
$$
 j:E\longrightarrow A,\qquad (x,y)\longmapsto(s^{-2}x,s^{-3}y)
$$
has $g j=[\chi(g)]j$, with $\chi(g)=g(s)/s\in\mu_3$ under the geometric convention $[\nu](x,y)=(\nu^{-2}x,\nu^{-3}y)$. Therefore $T_A\otimes T_E^\vee(1)=\mathcal O(1)\chi_T$, where $\chi_T$ is the action of this scalar on the chosen CM Tate lattice (equal to $\chi$ or its conjugate if the two CM embeddings are interchanged). This character has exact order three, fixed field $D$ over $K$, and the differential multiplier of $j$ is a $p$-adic unit. At the unique rational $p$-adic root of $x^3-3$, which exists because $\gcd(3,p-1)=1$, $j$ is defined over $\mathbf Q_p$. It preserves the integral traces and the two BKO signed local lines as in the [proof for the quadratic pair](../notes/2026-12-07-the-two-original-signed-elliptic-units-and-a-fixed-quadratic-bockstein.md).

Take $S$ containing the bad places and $p$. Form
$$
 C_n=\sum_{\sigma\in G_n}\operatorname{Cor}_{K_n/K}
             (\widetilde z_{A,n}\cup \sigma z_{E,n})[\sigma].
$$
On summing over the fibre above an element of $G_n$, one traces the second factor first, then the projection formula traces the first. Norm compatibility therefore defines $C$ in $H^2(G_{K,S},\mathcal O(1)\chi_T)[[\Gamma]]$. Restricting at $p$, BKO (2.11), (3.14) and Lemma 3.15 identify its invariant with $b\,\iota(\mathscr L_A)\iota(\mathscr L_E)$ for an integral unit $b$ in the Iwasawa algebra and $\iota(\gamma)=\gamma^{-1}$. The two signs are negative for $A$ and positive for $E$. The signed rank bound from the two rational points gives $t^2\mid\mathscr L_E$, so the local value of $C^{[2]}=[t^2]C$ is
$$
 z=b(1)\mathscr L_A(1)[t^2]\mathscr L_E\in\mathcal O.
$$
By BKO Theorem 1.1 for the now-proved rank-one $A$, $\mathscr L_A(1)\ne0$. Here $1$ denotes the trivial character. The Rubin/AH signed main conjecture and usual control for the plus branch give $\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)\le\operatorname{ord}_t\mathscr L_E$. To recall the control used here, the base Mordell–Weil local finite points lie in the minus local condition in Agboola–Howard II, §§2,4, and it is the dual with this complementary negative local condition that is torsion with characteristic series the root-positive Rubin function $\mathscr L_E$ (up to an Iwasawa unit). The signed dual using the positive local condition has rank one. The Rubin local splitting is proved in Burungale–Kobayashi–Ota, Annals of Mathematics (2021). The full inertia Teichmüller subgroup at $p$ prevents a $p$-torsion point from becoming rational in the pro-$p$ anticyclotomic extension, so restriction is injective at the usual base Selmer group. CM semilinear descent gives its rational corank. These are the positive-sign base-control arguments of [R1231](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md) and [R1249](../results/R1249-the-entire-global-second-elliptic-unit-class-at-every-precision.md). The rank-one factor $\mathscr L_A(1)$ can have positive valuation. Thus $z\ne0$ implies the whole usual $\Sha(E_{24}/\mathbf Q)[p^\infty]$ is finite. These signed identities use the two original systems rather than the two special values on the first tame layer of R1272.

## Two lossless readings over the same non-Galois cubic field

For each $m\ge1$ restrict $C^{[2]}$ to $D$, trivialize the order-three twist by the chosen $j$, and reduce modulo $p^m$. Apply the Kummer map in degree two to the Brauer group of $D$. For $\lambda=1,\delta=\sqrt{-3}$ apply the external $\mathbf Z_p$-linear functional $x\mapsto\operatorname{Tr}_{\Phi/\mathbf Q_p}(\lambda x)$ on $\mathcal O$ before corestricting from $D$ to $F$. Denote the resulting classes by $H_{1,m},H_{\delta,m}\in\operatorname{Br}(F)[p^m]$. The traces are applied after trivialization on $D$; no invariance of a signed basis under complex conjugation is required. These are compatible under multiplication by $p$ as $m$ increases.

The polynomial $x^3-3$ has one linear and one irreducible quadratic factor over $\mathbf F_p$, and is separable. Thus $F$ has two places $w_1,w_2$ above $p$ of degrees one and two. The prime of $K$ splits completely in $D/K$. Over $w_1$, $D/F$ is the unramified quadratic local extension $K_p/\mathbf Q_p$. Over $w_2$ there are two places of local degree one over $F_{w_2}=K_p$. Choose the $p$-place $v_0$ of $D$ over $w_1$ for the previous evaluation of $z$. If $\tau$ generates $\operatorname{Gal}(D/K)$, the three local exponents after restriction are $z,\chi_T(\tau)^{\pm1}z,\chi_T(\tau)^{\mp1}z$ in the corresponding order (before reduction mod $p^m$); the sign convention just permutes the last two. This follows from equivariance of the restricted twisted class and the invariance of local invariants under field isomorphisms. The three sum to zero.

In local $\mathbf Z/p^m$ exponent notation, $\operatorname{inv}\operatorname{Cor}$ equals the sum of the invariants at the places above the given place, without a local-degree factor. Thus $H_{\lambda,m}$ has exponent $\operatorname{Tr}(\lambda z)$ at $w_1$ and $-\operatorname{Tr}(\lambda z)$ at $w_2$. At a finite place away from $p$ both rational degree-one elliptic classes vanish, by potential good reduction, the absence of Frobenius eigenvalue one on the representation and its Cartier dual, and local Euler characteristic. This holds for each finite layer and survives corestriction and coefficient extraction; alternatively, vanishing at all layers is tested after projection of the completed group ring to the finite group rings. The inverse-limit local Brauer group at each finite place is $\mathbf Z_p$, with no torsion, so the integral compatible invariants vanish away from $p$ as well. Archimedean $p$-primary invariants vanish for $p>2$. This proves compatibility with global reciprocity at every place.

Writing $z=a+b\delta$, the pair of exponents at $w_1$ is $(2a,-6b)$. Both constants are $p$-units. The Brauer invariant theorem now gives
$$
 (H_{1,m},H_{\delta,m})\ne(0,0)
 \quad\Longleftrightarrow\quad z\not\equiv0\bmod p^m.
$$
Hence $[t^2]\mathscr L_E\ne0$ if and only if this pair is nonzero for some $m$; in this equivalence $m$ may depend on $p$. The opposite local invariants at the two cubic places give the entire class. No contradiction arises from a nonzero invariant at either one of them.

## A fixed comparison class at all precisions

The cubic unit $\epsilon=s^2-2$ has norm $9-8=1$ and $0<\epsilon<1$ in the real embedding. Cup its Kummer class with the cyclotomic homomorphism, normalized by the generator $1+p$ of the pro-$p$ cyclotomic group, and reduce at order $p^m$. Equivalently take the cyclic algebra over $F$ attached to the degree-$p^m$ cyclotomic layer and this unit. Its local exponents at $w_1,w_2$ are, up to simultaneous Artin sign,
$$
 c_p(\epsilon)=\log_p(\epsilon)/\log_p(1+p),\qquad -c_p(\epsilon).
$$
The first follows from local reciprocity in $\mathbf Q_p$ and the second follows from norm compatibility and $N_{F/\mathbf Q}\epsilon=1$. There are no other invariants since the cyclotomic extension is unramified away from $p$ and $\epsilon$ is a unit. The first logarithm is nonzero in characteristic zero for every such $p$ because the fixed unit is nontorsion. Thus this Bockstein spans the rational inverse-limit Brauer line supported at $\{w_1,w_2\}$ for every inert $p$. The two genuine classes have coordinates $\operatorname{Tr}(z)/c_p(\epsilon)$ and $\operatorname{Tr}(\delta z)/c_p(\epsilon)$ in this basis, with the same Artin convention. These formulas name the actual two comparison coefficients. Neither their values nor nonvanishing for infinitely many $p$ follow from the nonzero comparison basis.

**Remaining horizontal statement.** It would suffice to show that for infinitely many distinct inert primes, one of these two actual comparisons is nonzero at some finite level. The rationality of the cubic field, the structural rank-one signed unit, and the nonzero fixed unit Bockstein prove the reductions above and do not supply that infinitude.


[Burungale–Kobayashi–Ota, signed local theory and the two reciprocity laws](https://doi.org/10.1017/S147474802300021X).
