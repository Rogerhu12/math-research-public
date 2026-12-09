# Both full attained levels in a finite Tate–Shafarevich group at every coefficient prime

Use the actual non-CM companion $B=C^{(\chi_K)}$, attained levels $P_p=p^{a_p}$, $N=\prod P_p$, and specified classes $V_p\simeq(\mathbf Z/P_p)^2$ of the [finite-target theorem](R2119-a-finite-tate-shafarevich-group-containing-the-attained-levels-of-the-rotation-field-twist.md). Here $C$ is any member of its two-point Mestre family or its Tamagawa-unit version for $K$. For the finite cyclic fields $F\subset L$ there, put

$$
 A=\ker(\operatorname{Tr}_{L/F}:\operatorname{Res}_{L/\mathbf Q}B
        \longrightarrow\operatorname{Res}_{F/\mathbf Q}B),\quad
 T=[L:F]=\prod p^{b_p},\quad \lambda=1-\tau ,

$$
where $\tau$ generates $\operatorname{Gal}(L/\mathbf Q)$. The kernel is geometrically connected and its integral full diagonal identifies $A[\lambda]=B[T]$. All terms below refer to this same abelian variety.

Without prescribing an explicit length at the additive primes there is a stronger simultaneous conclusion: for *every* companion in the construction, there are intervals for which

$$
                        (\mathbf Z/N)^2\ \hookrightarrow\ \Sha(A/\mathbf Q)[\lambda].
                                                                            \tag{1}

$$
Here $A(\mathbf Q)$ and its full Tate–Shafarevich group are finite and $L(A,1)\ne0$ as in §3 of the finite-target theorem. This uses potential supersingularity of the actual curve at every coefficient prime, including the additive types. It does not require either input point to be locally divisible. At good supersingular primes one can still prescribe $b=2a-1$, or $b=a$ at a prime where both classes are strict. At the other primes all sufficiently large interval lengths work once the bottom field has been fixed.

We prove the local assertion underlying (1). Let $k_0=\mathbf Q_p$, let $k_\infty/k_0$ be its cyclotomic $\mathbf Z_p$-extension, and let $B/k_0$ be potentially supersingular, with $B(k_0)[p]=0$. Fix a surjection
$\ell:B(k_0)\to\mathbf Z_p$ identifying its rank-one pro-$p$ quotient with $\mathbf Z_p$. The finite kernel has order prime to $p$. Write $\mathrm{Tr}_{j/i}$ for the point norm between the $p^j$ and $p^i$ layers. The increasing sequence of fractional $\mathbf Z_p$-lattices

$$
  \mathcal T_j=p^{-j}\ell\bigl(\mathrm{Tr}_{j/0}B(k_j)\bigr)\subset\mathbf Q_p
                                                                            \tag{2}

$$
is unbounded. Each is a compact subgroup containing $\mathbf Z_p$, and inclusion follows by taking a point at the earlier level as a point at the later level. In particular the union is all of $\mathbf Q_p$.

Suppose instead that $\mathcal T_j\subseteq p^{-d}\mathbf Z_p$ for all $j$. The maps $p^{d-j}\ell\,\mathrm{Tr}_{j/0}:B(k_j)\to\mathbf Z_p$ agree under inclusion, since relative trace of a point from the preceding level multiplies it by $p$. They define a $\Gamma=\operatorname{Gal}(k_\infty/k_0)$-invariant homomorphism $B(k_\infty)\to\mathbf Z_p$. Its image contains $p^d\mathbf Z_p$ already on the base, so tensoring with $\mathbf Q_p/\mathbf Z_p$ gives a nonzero homomorphism to $\mathbf Q_p/\mathbf Z_p$ with trivial $\Gamma$-action on the target. The source maps isomorphically by Kummer to $H^1(k_\infty,B[p^\infty])$. Indeed $k_\infty$ is deeply ramified, and over a field of good supersingular reduction the whole $p$-divisible group specializes to the identity on geometric points. The canonical subgroup of Coates and Greenberg is therefore all of $B[p^\infty]$, also before the finite good-reduction extension. Apply [Coates–Greenberg, *Kummer theory for abelian varieties over local fields*, Invent. Math. 124 (1996), 129–174, Proposition 4.3 and §4 equation (4.6)](https://doi.org/10.1007/s002220050048). In particular this surjectivity concerns the actual possibly additive elliptic curve.

Local Tate duality with the Weil pairing, and restriction–corestriction compatibility, identify the Pontryagin dual of that $H^1$ over the union with $\varprojlim_{\mathrm{cor}}H^1(k_j,T_pB)$. The claimed homomorphism gives a nonzero $\Gamma$-invariant in this inverse limit. There are no such invariants. In fact $B[p](k_j)=0$ for every $j$: if it were nonzero, the $p$-group $\operatorname{Gal}(k_j/k_0)$ acting on that nonzero $\mathbf F_p$-space would have a nonzero invariant, contrary to the base hypothesis. Thus $T_pB^{G_{k_j}}=0$. Inflation–restriction identifies $H^1(k_j,T_pB)^{\operatorname{Gal}(k_j/k_0)}$ integrally with the restriction of $H^1(k_0,T_pB)$. This can also be checked on every $B[p^u]$ using the same vanishing; passage to the inverse limit introduces no $H^0$ correction. Write a compatible invariant sequence as $z_j=\mathrm{res}_{j/0}u_j$. Corestriction and injectivity of restriction give $u_j=p u_{j+1}$ in the finitely generated $\mathbf Z_p$-module $H^1(k_0,T_pB)$, forcing all $u_j=0$. The contradiction proves (2).

Fix now any bottom index $m$ and attained exponent $a$. For all sufficiently large $j=m+b$, (2) contains $p^{-m-a}\mathbf Z_p$, hence

$$
        \mathrm{Tr}_{j/0} B(k_j)\supseteq [p^{\,j-m-a}]B(k_0).

$$
The prime-to-$p$ kernel of $\ell$ is contained in every norm image because multiplication by $p^j$ is invertible on it; thus the inclusion is one of actual points. Absolute norms to $k_0$, viewed in $B(k_m)$, are also relative norms to $k_m$: for an absolute norm witness sum its translates by coset representatives for $\operatorname{Gal}(k_j/k_m)$ in $\operatorname{Gal}(k_j/k_0)$ before taking the relative norm. It follows that

$$
              \mathrm{Tr}_{m+b/m} B(k_{m+b})\supseteq[p^{\,b-a}]B(k_0)
                  \qquad\text{for every sufficiently large }b .              \tag{3}

$$
The required lower bound for $b$ can depend on $B,p,a,m$; no uniform rate for (2) is used.

All original coefficient primes are potentially supersingular by the coefficient-prime inertia comparison, which is unaffected by quadratic twist. Section 1 of that theorem gave $B(\mathbf Q_p)[p]=0$. Choose $F$ by §3 of the finite-target theorem first, then choose $b_p$ large enough for (3) at each remaining $p$. The local norm witness in §2 of that theorem consumes exactly $p^{b_p-a_p}$, and its prime-to-$p$ factors and other completions are handled there. Both given independent classes in $V_p$ therefore enter $\Sha(A/\mathbf Q)[\lambda]$ at full order, simultaneously for every prime. The uniform length $2a-1$ at good supersingular primes and the qualitative length in (3) address different assertions. In (1) the finite group and its dimension need not stay bounded as the initial data or interval vary.
