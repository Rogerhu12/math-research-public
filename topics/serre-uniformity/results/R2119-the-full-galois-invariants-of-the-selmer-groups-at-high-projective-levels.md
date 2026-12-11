# The full Galois invariants of the Selmer groups at high projective levels

Let $(E,p)$ be a sufficiently large actual non-CM exceptional pair. Use the projective tower $K_m=\mathbf Q(\mathbf P E[p^m])$ with $\Delta_m=\operatorname{Gal}(K_m/\mathbf Q)$ as in [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md). Let $t$ be **any** admissible receiver with infinite-order projective Frobenius. Use the actual fundamental localization, with coefficients $V_l=T_t/p^l$, residual term $M$, and Kummer Selmer groups $S_l(m)$ as in [the arbitrary-height theorem](R2119-the-same-residual-classes-lift-to-arbitrarily-high-selmer-levels-after-restriction.md).

Write $D$ for the set of denominator primes of $j(E)$, $\delta_q=-v_q(j(E))$ for $q\in D$ and
$$
                             \Sigma=D\cup\{p,t,\infty\}.
$$
Use $e$ of §1 of [the all-receivers theorem](R2119-all-admissible-receivers-in-the-single-factor-estimates.md) for the first nonzero principal digit of the projective Frobenius power at $t$. Write $h$ for the global principal index of §1 of the original projective module.

**Theorem.** For $l\ge1$ and
$$
                     m\ge\max\big(\{h,\,2l+22,\, e+1\}\cup
                              \{l+v_p(\delta_q):q\in D\}\big),
                                                                            \tag{1}
$$
restriction is an isomorphism
$$
                     H^1(G_{\mathbf Q,\Sigma},V_l)
                                  \xrightarrow{\ \sim\ }S_l(m)^{\Delta_m}.
                                                                            \tag{2}
$$
Thus the fixed classes in the actual Selmer groups upstairs are exactly the rational classes with arbitrary local behavior allowed at $\Sigma$. In particular, writing $\beta$ for the extension class of $M$ with coefficients $\mathbf F_p(-1)$, one has
$$
    \dim_{\mathbf F_p} S_1(m)^{\Delta_m}
       =3+|D|+
          \#\{q\in D:q\equiv1\bmod p,\ \beta(\operatorname{Frob}_q)=0\}.    \tag{3}
$$
At the primes occurring in this count $\beta$ is unramified with trivial local coefficient action, so the test is independent of its representative. The conclusion has no good-twist hypothesis at $p$.

## 1. The first two cohomology groups of the finite projective images

We show
$$
                   H^i(\Delta_m,\mathbf F_p)=0\quad(i=1,2,\ m\ge h) .       \tag{4}
$$
Write $\Delta=U\rtimes N$ for the infinite image. Use §1 of the original projective module. The pro-$p$ group $U=T_1P_h$ has three ordered generators $g_i$, the commutators lie in the subgroup of $p$-th powers, and $U/P_m$ has these generators of orders $p^{m-1},p^{m-h},p^{m-h}$ with the product giving its order. Its Frattini quotient as an $N$-module is the adjoint space $\mathfrak{sl}_2(\mathbf F_p)$. This has no trivial summand, since a nonsplit rotation of order greater than two fixes just the axis and a reflection negates it. The same holds for its exterior square by the Lie bracket. The first assertions for the infinite image follow by prime-to-$p$ invariants once we check
$$
                     H^2(U,\mathbf F_p)
                           \simeq\bigwedge\nolimits^2 H^1(U,\mathbf F_p)
                                                                            \tag{5}
$$
via cup product.

Here is a proof of (5) in this setting. Use three pro-$p$ relations expressing the three generator commutators as ordered products of $p$-divisible powers of the $g_i$. Such expressions exist since each element has an ordered expression and the generator classes are independent in the Frattini quotient. These relations present $U$. Indeed let $Q$ be the pro-$p$ group they present, mapping onto $U$. The ordinary augmentation graded algebra of $\mathbf F_p[[Q]]$ is a quotient of the polynomial algebra on three variables: the relations make the commutators of generator differences zero in degree two, and these differences generate the graded algebra. To see the latter directly, the augmentation ideal is generated as a closed left ideal by the three differences by expansion of products, and this finitely generated ideal is compact. Its powers are likewise closed, using words of the given length. The filtration is separated by projecting onto finite $p$-groups with nilpotent augmentation ideals. Since the graded algebra for $U$ is the full polynomial algebra, the map from the algebra for $Q$ is injective on gradeds and hence injective. This proves the presentation.

In a central extension by $\mathbf F_p$ record the three discrepancies of these relations on lifts of the generators. They are independent of lifts because the powers on the right are divisible by $p$. They are additive under Baer sum and detect the zero class by the presentation. For the cup of two distinct dual generator characters the discrepancy is the corresponding commutator coordinate up to sign. Indeed the central law adds the product of the first character on the first input and the second character on the second input. The $p$-divisible powers of individual generators and products of such powers contribute zero. Thus the three cups give a basis, proving (5) equivariantly.

Prime-to-$p$ invariants give $H^i(\Delta,\mathbf F_p)=0$ for $i=1,2$. For the kernel $P_m$ above level $m\ge h$ there is no $\Delta$-invariant additive character: a nonzero one would on its last nonzero congruence grade give a trivial quotient of the adjoint space. The inflation-restriction five-term sequence now gives (4).

## 2. Descent with the actual coefficients

We use that over every $K_m$ and at the local completions over $p$ the full receiving $p$-power torsion is precisely the rational line $C$. We give the short local verification. The completions lack $\mu_p$ by §2 of the original projective module, so the residual invariants are just $C$. A fixed point of order $p^2$ would split the lower-left extension (5) of [the rigidity theorem](R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels.md) locally. Its class $\Lambda_p[t]/q_p(t)$ is nonzero over $\mathbf Q_p$. The splitting field of the polynomial $X^p-t$ over $\mathbf Q_p$ has group $\mathbf F_p\rtimes\mathbf F_p^\times$, since the Kummer class stays nonzero over $\mathbf Q_p(\mu_p)$ by prime-to-$p$ restriction. If $t$ acquired a $p$-th root over the completion of $K_m$, normality would put this splitting field there, contradicting absence of $\mu_p$. This proves the assertion, also excluding all higher torsion by multiplication.

Since $V_l^{G_{K_m}}=C$, (4) and inflation-restriction give
$$
                         H^1(\mathbf Q,V_l)
                                \simeq H^1(K_m,V_l)^{\Delta_m}.
                                                                            \tag{6}
$$
For any finite prime outside $\Sigma$ the coefficient action is unramified and the receiving factor has good reduction. Inertia on the original tower has order prime to $p$ there by potential good reduction of $E$. Consequently a class whose restriction satisfies the Kummer condition there must already be unramified: its homomorphism on inertia vanishes on a subgroup of prime-to-$p$ index. Hence the inverse under (6) of the right side of (2) lies in the left side.

## 3. All rational local conditions at the indicated places disappear

At $p$ use a completion $F_i$ of $K_i$. By §2 of [the cyclic-path theorem](R2119-arbitrary-selmer-heights-for-every-exceptional-pair-via-the-different-of-a-single-cyclic-path.md) the norm from $F_m$ to $F_2$ on the height-$l$ Kummer subgroup lands in the local torsion image once $m\ge2l+22$. That torsion is the rational $C$ by §2 above. Since $[F_2:F_1]$ is divisible by $p$ by the local index calculation of the original projective module, the next norm kills it. By local Tate duality with the self-annihilating Kummer condition, every rational local class therefore becomes Kummer.

At a prime $q\in D$ the projective inertia is the unipotent inertia of a Tate curve with parameter of valuation $\delta_q$, since a quadratic twist acts by scalars. Hence its index of ramification at level $m$ is $p^{\max(0,m-v_p(\delta_q))}$. Indeed prime-to-$q$ roots of a unit are available over the maximal unramified field, and the translation on the $p^m$-th root of the Tate parameter is the tame $p$-component multiplied by $\delta_q$. The coefficients $V_l$ are unramified at $q$. Their inertia cocycles are homomorphisms factoring through tame pro-$p$ inertia, so (1) makes them zero upon restriction. The resulting unramified classes are Kummer.

At $t$ the projective tower is unramified of local degree divisible by $p$ as soon as $m\ge e+1$. We check that the norm of the receiving local point group in the $p$-completion is then zero over $\mathbf Q_t$. This completion is the $p$-primary torsion on the localized factor, by the open pro-$t$ subgroup of local points. It suffices to work with $V_\infty=T_t\otimes\mathbf Q_p/\mathbf Z_p$.

The inertia image on $T_t$ is pro-$p$ since $M$ is unramified at $t$. Take a generator of the tame pro-$p$ inertia image with matrix $A$. Then $A-1$ has entries divisible by $p$, with at least one of valuation exactly one by the lower-left class $\Lambda_p[t]/q_p(t)$, which has nonzero valuation modulo $p$ at $t$. For arithmetic Frobenius with matrix $B$, the tame relation gives
$$
                         B(\log A) B^{-1}=t\log A .
$$
The logarithm is nonzero, of trace and determinant zero since $t,t^2\ne1$ in $\mathbf Q_p$. It has rank one and kernel equal to image over $\mathbf Q_p$. Frobenius acts on this line by $t$ times the scalar on the quotient. Its determinant is $t$, so the two scalars are $t,1$ or $-t,-1$. The latter pair is excluded by the residual eigenvalues and $t\not\equiv-1\bmod p$. The kernel of $A-1$ is the same rational line as that of $\log A$.

By elementary divisors of $A-1$, the subgroup $V_\infty^{I_t}$ is an extension of a group of order $p$ by a copy of $\mathbf Q_p/\mathbf Z_p$ with Frobenius acting by $t$. The latter has no Frobenius invariants because $t\not\equiv1\bmod p$. For an unramified extension of degree divisible by $p$, the norm on the finite quotient is zero on the fixed points of the corresponding Frobenius power. Indeed if the action on the quotient is trivial this is multiplication by the degree, and otherwise the resulting norm is Frobenius fixed in a group with no such invariants. Thus the full norm lands in the divisible line and is Frobenius fixed, hence zero. By Kummer functoriality and local duality this proves the claim at $t$ as well.

All local conditions are automatic at infinity for odd $p$. This proves the remaining inclusion in (2).

## 4. The residual dimension

The exact sequence $0\to C\to M\to\mu_p\to0$ gives an injection of additive classes and a connecting map from $\mu_p$ classes given by cup with $\beta$. Rational additive characters unramified outside $\Sigma$ have dimension $1+\#\{q\in D:q\equiv1\bmod p\}$ by Kronecker–Weber, since $t\not\equiv1\bmod p$. The group with $\mu_p$ coefficients in degree one has basis the finite primes of $\Sigma$ by Kummer theory. The localization on $H^2(G_{\mathbf Q,\Sigma},C)$ is injective by Poitou–Tate since a $\mu_p$ class locally zero on $\Sigma$ is trivial by those valuations. Its only potentially nonzero local terms are at $q\in D$ with $q\equiv1\bmod p$. At each such prime the local $\beta$ is unramified and the cup with a Kummer class is the product of its Frobenius value and the valuation modulo $p$, up to a unit by local duality. Thus the rank of the connecting map is exactly the number of these primes with nonzero Frobenius value. Subtraction gives (3).
