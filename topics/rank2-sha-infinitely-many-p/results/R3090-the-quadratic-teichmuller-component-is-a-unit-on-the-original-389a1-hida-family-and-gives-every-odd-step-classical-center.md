# R3090 — The quadratic Teichmüller component is a unit on the original 389a1 Hida family and gives every odd-step classical center

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-quadratic-teichmuller-component-is-a-unit-on-the-original-389a1-hida-family-and-gives-every-odd-step-classical-center.md)。以下保留全部证明正文。

# The quadratic Teichmüller component is a unit on the original 389a1 Hida family and gives every odd-step classical center

Let $A=389{\rm a}1$ and let $p$ belong to either of the two ordinary, nonanomalous sets in the [complementary prime-twist theorem](../notes/2026-12-13-two-complementary-prime-twist-classes-for-389a1-with-a-clean-ramified-axis-and-opposite-parities-of-all-local-breaks.md), omitting the same fixed small primes. The union has density $1/16$. Write $\omega$ for the Teichmüller character and $\epsilon=\omega^{(p-1)/2}=\chi_{-p}$. Write $\mathbf f$ for the primitive ordinary Hida branch through the ordinary stabilization of $A$. Then its two-variable cyclotomic $p$-adic $L$-function on the $\epsilon$ component is a **unit** over the entire local branch. The normalization is by integral canonical modular-symbol periods.

This gives individual nonzero classical central values of forms on the original tame-level-$389$ branch. For an arithmetic specialization of trivial nebentype and weight $k=2+(p-1)b$, $b\ge0$, let $g_k$ denote its newform away from ordinary stabilization. At the center one has
$$
 \begin{array}{c|c}
 b\ {\rm odd}&L(g_k,k/2)\ne0\\[2pt]
 b\ {\rm even}&L(g_k\otimes\epsilon,k/2)\ne0 .
 \end{array}                                                   \tag{1}
$$
Every twist in either row by an additional character of $p$-power order and $p$-power conductor still has nonzero central value. More generally all critical values on the indicated Teichmüller component are nonzero, including at arithmetic specializations with wild nebentype. In particular **every** unramified rational factor
$$
                       L(g_{\,2+\varphi(p^n)},\,1+\varphi(p^n)/2),
                                     \qquad n\ge1,               \tag{2}
$$
of the trivial-angular-character central product in the [ramified weight interpolation](../notes/2026-12-11-the-whole-ramified-anticyclotomic-series-from-unramified-torus-periods-of-ordinary-forms-at-fixed-tame-level.md) is nonzero. This is for ordinary newforms on the fixed original tame level. It singles out one of the two individual Dirichlet factors of that product.

There is also a simultaneous assertion for the other quadratic twists. Take $p,q$ from opposite sets, $p$ the study prime, satisfying the preceding theorem's vanishing of the entire usual $p$-primary groups of $A^{-q}$ and $A^{pq}$. This includes the growing ranges of the [uniform cofactor bounds](../notes/2026-12-13-a-square-root-bound-for-all-large-primary-factors-of-the-complementary-twists-and-growing-families-of-clean-study-prime-axes.md). Put $B=A^{-q}$. On the Hida branch through $B$ **both** its trivial and $\epsilon$ components are units. At every weight $2+(p-1)b$ and trivial nebentype this gives
$$
      L(g_k\otimes\chi_{-q},k/2)\ne0,\qquad
      L(g_k\otimes\chi_{pq},k/2)\ne0,                           \tag{3}
$$
also after every additional wild cyclotomic character twist. These statements use the very same $g_k$ in (1). They hold for each eligible $q$ at the same $p$. In particular (3) proves nonvanishing of the actual central base-change product for $g_k\otimes\chi_{-q}$ over $\mathbf Q(\sqrt{-p})$, at every such weight. At a fixed weight in (2) the possible central vanishing for $g_k/\mathbf Q(\sqrt{-p})$ is confined to $L(g_k\otimes\chi_{-p},k/2)$.

## The integral interpolation values at weight two

For an elliptic curve $C$ good ordinary at $p$, let $\alpha_C$ be the unit root, and take a primitive ordinary modular symbol with its canonical periods. The interpolation factors for the finite characters $1$ and $\epsilon$ at the weight-two center give, up to $p$-adic units and the harmless complex sign in the odd period,
$$
 \begin{split}
  L_p(C,1)&=(1-\alpha_C^{-1})^2\,
                        L(C,1)/\Omega_C^+,\\
  L_p(C,\epsilon)&=\alpha_C^{-1}\tau(\epsilon)\,
                        L(C\otimes\epsilon,1)/\Omega_C^- .
 \end{split}                                                     \tag{4}
$$
Here $\tau(\epsilon)^2=-p$. Equivalently the primitive character factor in the second line is $p/\tau(\epsilon)$ up to sign. In particular it has valuation $1/2$, which must be retained. For our curves $A$ and $B$, $p$ is prime to their conductors and their residual representations are irreducible and $p$-distinguished. Thus the canonical periods for the ordinary stabilizations agree with their Néron periods up to $p$-units, by [Greenberg–Vatsal, §3, including the comparison for oldforms](https://arxiv.org/abs/math/9906215). This applies separately at each $q$, with no bound involving its modular degree. The real period of the quadratic twist $C^{-p}$ differs from $|\Omega_C^-|/\sqrt p$ by a $p$-unit factor. Its model at $p$ is the twist of a good minimal model and has minimal discriminant valuation six. This explains the cancellation between the period and Gauss factors in the second line of (4).

For $C=A$, the complementary twist construction gives $L(A^{-p},1)\ne0$ and $S_p(A^{-p}/\mathbf Q)=0$. The ramified rank-zero $p$-BSD equality used there gives $L(A^{-p},1)/\Omega_{A^{-p}}^+$ a $p$-unit. Tamagawa and rational torsion factors are units. This proves the second line of (4) is a unit for $A$. For $C=B$, its own rank-zero $p$-BSD formula and that for $C^{-p}=A^{pq}$ give units for both normalized complex values. The rank-zero input for the latter is the additive twist case of [Banwait–Huang, Proposition 2.9(1)](https://arxiv.org/html/2601.16044v3), applied to the semistable original $A$ and discriminant $pq$. In the first line of (4), $\alpha_B\equiv\chi_{-q}(p)a_p(A)\not\equiv1\bmod p$ by nonanomalousness of both signs; the factor is a unit.

## From one value to the entire branch

For a primitive branch through $C$, with coefficient algebra $\mathbb I_C$ localized at its residual maximal ideal, each cyclotomic Teichmüller component has an integral element of $\mathbb I_C[[1+p\mathbf Z_p]]$ whose classical specializations have canonical periods. This is the two-variable modular-symbol interpolation of [Emerton–Pollack–Weston, §§3.1–3.3](https://arxiv.org/abs/math/0404484). Take the primitive element on that branch. The usual weight and character evaluations are local homomorphisms to the corresponding valuation rings. If one of them has unit image, its preimage cannot lie in the maximal ideal of the local two-variable ring. Hence that entire component is a unit. This argument applies to the weight-two evaluations (4) without any identification of periods across unrelated Hida branches or with a quaternionic Petersson norm.

More explicitly, use the convention that a critical twist with critical integer $j+1$, $0\le j\le k-2$, and finite character $\xi$ samples the component indexed by the restriction of $x^j\xi(x)$ to $\mu_{p-1}$; the complex Dirichlet character in interpolation is $\xi^{-1}$. For $1,\epsilon$ inversion is immaterial. The ordinary interpolation multiplicand consists of the normalized complex value times finite nonzero period and Gauss factors and Euler factors. A unit interpolation value forces the complex value to be nonzero. This implication does not discard a factor at $p$, and does not assert that an unnormalized complex value itself is a $p$-unit. At the center $j=(k-2)/2=(p-1)b/2$. The character $\omega^j$ is $\epsilon$ for odd $b$ and $1$ for even $b$. This proves (1) including every wild twist, and gives (2) because $b=p^{n-1}$ is odd. The same argument with both components gives (3). Twisting classical forms by the fixed tame character $\chi_{-q}$ carries the family through $A$ to the family through $B$: away from $pq389$ it multiplies the Hecke eigenvalues by $\chi_{-q}$, and at $p$ it multiplies the ordinary root by $\chi_{-q}(p)$. The primitive levels at $q$ are obtained by twisting an unramified local representation by the ramified quadratic character, of conductor exponent two. The compatible arithmetic specializations on this twist branch are exactly those used in (3).

For the original curve the trivial component evaluates to zero at its weight-two trivial center. The result above gives a unit on the other Teichmüller component and eliminates one factor of the genuine high-weight classical centers. It leaves the order at the trivial character of the original ramified or cyclotomic $p$-adic $L$-function to be bounded.
