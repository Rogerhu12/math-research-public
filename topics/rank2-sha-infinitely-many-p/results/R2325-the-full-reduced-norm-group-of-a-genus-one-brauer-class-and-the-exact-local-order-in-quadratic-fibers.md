# R2325 — The full reduced norm group of a genus-one Brauer class and the exact local order in quadratic fibers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-reduced-norm-group-of-a-genus-one-brauer-class-and-the-exact-local-order-in-quadratic-fibers.md)。以下保留全部证明正文。

# The full reduced norm group of a genus-one Brauer class and the exact local order in quadratic fibers

Let $k$ be a number field, $E/k$ any elliptic curve and $K=k(E)$. For $\xi\in H^1(k,E)$ write $\beta_\xi$ for the associated Brauer class on $E$ normalized at $O$. Denote by $D_\xi$ the division algebra in the generic class and by $N_\xi\subset K^\times$ its reduced norm group. Either choice of the sign convention for $\beta_\xi$ gives the same group. Put
$$
       d=\operatorname{ord}(\xi\bmod\Sha(E/k)),\qquad
       Q_\xi=K^\times/(k^\times N_\xi),
$$
with order one for zero. Let $X$ be the first coordinate of a Weierstrass equation.

**Theorem.** One has
$$
 \begin{split}
       \exp Q_\xi &= d,\\
       \xi\in\Sha(E/k)&\quad\Longleftrightarrow\quad
                  N_\xi=K^\times\\
                 &\quad\Longleftrightarrow\quad
         X-a\in k^\times N_\xi\quad\text{for all }a\in k.                 \tag{1}
 \end{split}
$$
If $d>1$, every sufficiently small product of local neighborhoods specified below supplies infinitely many distinct $a$ giving irreducible quadratic fibers. The corresponding $X-a$ generate a direct summand $\bigoplus_a\mathbf Z/d$ in $Q_\xi$. Thus for a usual class, including at arbitrary prime power period, the [top Hasse vanishing](../notes/2026-12-12-minimal-simultaneous-removal-of-the-k3-residue-and-two-dimensional-coefficients-in-the-top-hasse-principle.md) on the function field of the original curve strengthens to universal reduced-norm solvability on that field. This concerns $k(E)$ itself. The [marked norm calculation](../notes/2026-12-12-determinants-of-evaluation-and-pairwise-descent-give-actual-reduced-norms-at-every-odd-depth.md) concerns a different algebra over a surface field.

## A geometric formula over characteristic zero

For this section let $k$ be any field of characteristic zero. At a closed point $z\in E$ put $i_z=\operatorname{ind}(\beta_\xi(z))$. Then
$$
       k^\times N_\xi
       =\{h\in K^\times:\ i_z\mid\operatorname{ord}_z h
                         \text{ for all closed }z\}.                      \tag{2}
$$
We prove this without a restriction on index, period or the rational solubility of the torsor.

Let $T$ represent $\xi$. Use the normalized Brauer twist $\alpha=\pm\beta_\xi$ for which [Ramachandran and Rosenberg, Theorem 2](https://arxiv.org/abs/2212.14497) gives a Fourier–Mukai equivalence
$$
                        D^b(T)\ \simeq\ D^b(E,\alpha).
$$
In particular, the map from the Grothendieck group of twisted coherent sheaves $G_0(E,\alpha)$ to the corresponding group after extending constants to $\bar k$ is injective. Indeed, apply the transform and its inverse, which commute on Grothendieck groups with the flat base change by their integral kernels. Over $\bar k$ this is the usual elliptic Fourier–Mukai equivalence up to choices of origin and trivialization. For the smooth curve $T$, rank and determinant give $G_0(T)=\mathbf Z\oplus\operatorname{Pic}(T)$, with injective base change by Hilbert 90. This proves the injection on the twisted side. A change of geometric trivialization tensors by a line bundle and does not affect injectivity.

Apply [Quillen localization, Theorem 5](https://people.math.rochester.edu/faculty/doug/otherpapers/Quillen-Higher-I.pdf) to the finite support subcategory of twisted coherent sheaves. The quotient is the category at the generic point, as one sees by choosing an Azumaya representative and extending finite modules and morphisms over open sets. Dévissage at the closed points gives an exact sequence
$$
 K_1(D_\xi^{\pm})\xrightarrow{\partial}
       \bigoplus_{z\in E^{(1)}}\mathbf Z e_z
                \longrightarrow G_0(E,\alpha),                           \tag{3}
$$
where the left algebra denotes $D_\xi$ or its opposite, and $e_z$ is the simple twisted module on $z$. After geometric splitting, this module has length $i_z$ at each geometric point above $z$. Hence the middle group embeds as the lattice of divisors $\sum m_z i_z[z]$. Under this identification the boundary has image precisely
$\operatorname{div}(N_\xi)$. To check the multiplicities, extend constants to $\bar k$, split the algebra and use the untwisted boundary on the smooth curve. By Morita equivalence a generic automorphism has determinant equal to the reduced norm. Its boundary records its determinant valuations, up to a common sign. The geometric points above $z$ are distinct, and the middle group injects into the geometric divisor group. This verifies the formula over $k$ as well.

If a divisor in that lattice is principal over $k$, its image in the geometric $G_0$ is zero by rank and determinant. The injection just proved makes its image zero in (3). Thus it is the divisor of a reduced norm. The reverse inclusion follows from the boundary formula. The only functions of divisor zero are constants, proving (2).

One may also read (3) geometrically. For any Severi–Brauer fibration over $E$ of normalized class $\alpha$, pushforward on zero-cycles is injective and has image
$$
           \mathbf Z[O]\ \oplus\ u(\ker(\beta_\xi:E(k)\to\operatorname{Br}(k))),
              \qquad u(P)=[P]-[O].
$$
Indeed fiber degrees give exactly the lattice in (3), and degree is injective on the zero-cycles modulo rational equivalence of each fiber. Principal divisors on horizontal curves push to divisors of splitting-field norms. Conversely such norms arise by extending a generic splitting point over the normalization of the covering curve by properness. These norms generate $N_\xi$ by the norm principle, as in the [relative cycle proof](../notes/2026-12-12-the-integral-relative-zero-cycle-of-a-sha-torsor-its-norm-kernel-and-universal-incidence.md). Formula (2) now proves injectivity. Evaluation of $\beta_\xi$ on divisors kills the image by transfer, and each $P$ of zero evaluation has a rational point above it. This proves the image assertion.

## The number field constants

Return to number fields. The local order of $\xi_v$ divides $d$ at every place. For any closed point $z$, the class $d\beta_\xi(z)$ vanishes in all completions of $k(z)$ and is therefore zero. Index equals period over number fields. Consequently every $i_z$ divides $d$ and (2) gives $d Q_\xi=0$.

If $\xi\in\Sha(E/k)$, all $i_z$ equal one, so only constants remain. The group generated by $N_{l/k}l^\times$ over finite extensions $l/k$ with $T(l)\ne\varnothing$ is all of $k^\times$. This is the local-global theorem for norms of a smooth projective geometrically integral variety of Kato and Saito, also [Izquierdo, Theorem A](https://msp.org/ant/2018/12-2/ant-v12-n2-p08-p.pdf), since $T$ has points at every completion. For each such $l$ the normalized $\beta_\xi$ becomes trivial over $l$, and $l(E)$ splits $D_\xi$. The reduced norm principle includes the constant norms in $N_\xi$. This proves the stronger equality without quotienting by constants. The argument works after any finite extension of the number field.

## Maximal order on quadratic fibers

Suppose $d>1$. For each prime divisor of $d$ choose a place $v$ where its primary part in the local order is maximal, retaining each place only once. Write $d_v=\operatorname{ord}\xi_v$. The least common multiple of the selected $d_v$ is $d$ by the definition of $\Sha$ and finiteness of the order of $\xi$. By Tate local duality the character
$$
            P\longmapsto\operatorname{inv}_v\beta_\xi(P)
                         \quad(P\in E(k_v))
$$
has order $d_v$. Here the normalized Picard obstruction is the Tate pairing with $\xi_v$, up to sign, as in [Ciperiani and Krashen, *Relative Brauer groups of genus 1 curves*](https://web.ma.utexas.edu/users/mirela/BrauerGroups.pdf). The real case uses the pairing on components. The character has open fibers, so choose a point where the value has exact order $d_v$, away from $O$ and the two-torsion. On a small enough neighborhood the map $X$ is a local isomorphism and the value is constant. Require $a$ to lie in this open neighborhood of its image in $k_v$.

Impose also an open condition at a new finite place of good odd reduction where the Weierstrass model is smooth and integral. Choose $a$ there with nonsquare discriminant in the second coordinate. This is possible at every sufficiently large such place: if every unbranched residue were split the elliptic curve would have $2q+O(1)$ points over a field of size $q$, contradicting Hasse's bound. Weak approximation gives infinitely many distinct $a\in k$ satisfying the conditions, and each has a single quadratic closed point $z_a$ above it. Its field has an embedding in every selected $k_v$ inducing the prescribed local point. Therefore $i_{z_a}$ is a multiple of each $d_v$ and is exactly $d$.

Finally $\operatorname{div}(X-a)=[z_a]-2[O]$. Valuations at these distinct $z_a$ modulo $d$ give a map from $Q_\xi$ to $\bigoplus_a\mathbf Z/d$ by (2). The functions $X-a$ give its section since $dQ_\xi=0$. This proves (1) and the direct-summand assertion.

For either fixed rank-two curve one can now express failure of usual primary finiteness by the existence of compatible exact-order $p^e$ normalized Brauer classes at all depths with surjective reduced norm on the same field. Indeed the usual primary group is cofinitely generated, and the normalized Brauer correspondence is additive and injective on passage to the generic point. Formula (1) recovers the exact usual group, without deciding at which primes these systems are absent.
