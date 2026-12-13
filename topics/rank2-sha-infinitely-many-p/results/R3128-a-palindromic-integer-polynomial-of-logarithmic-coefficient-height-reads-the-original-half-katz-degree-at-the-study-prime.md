# R3128 — A palindromic integer polynomial of logarithmic coefficient height reads the original half Katz degree at the study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-palindromic-integer-polynomial-of-logarithmic-coefficient-height-reads-the-original-half-katz-degree-at-the-study-prime.md)。以下保留全部证明正文。

# A palindromic integer polynomial of logarithmic coefficient height reads the original half Katz degree at the study prime

Use $A=E_{225}$ and the rank-zero reference $C=E_{25}$ at a sufficiently large ordinary prime on the strong old ray. The original invariant is $\lambda=\lambda(\mathcal K_A^-)$, even and at least two. Put $H=\langle g\rangle$ of order $p$, $v=g+g^{-1}-2$ and $d=(p-1)/2$. There is a genuine symmetric integral table
$$
                P_p=\sum_{j=1}^d c_j(g^j+g^{-j}-2)\in\mathbf Z[H],
         \qquad |c_j|\ll p^{11}.                                        \tag{1}
$$
It is an additive trace of two simple-pole functions on marked prime-square division points. As a polynomial in $v$ of degree at most $d$, its reduction modulo $p$ has initial degree $\lambda/2$ if $\lambda<p$; it is zero if $\lambda\ge p$. Thus one ordinary rational integer of size polynomial in $p$ tests the smallest allowed degree:
$$
            \lambda=2 \quad\Longleftrightarrow\quad
                      p\nmid \sum_{j=1}^d j^2 c_j .                     \tag{2}
$$
This implies finiteness of the whole original usual primary in the unit case. Integrality of the full table includes the place at which its two individual coefficient inputs can have poles of orders comparable with $p$.

## Two actual arrays in a single one-sided ray field

For $D=A,C$ form the array $S_D=\sum_i s_{D,i}g^i$ of [the prime-square Fourier construction](../notes/2026-12-13-a-single-prime-square-fourier-coefficient-in-the-opposite-degree-p-ray-field-has-the-exact-original-katz-pole-and-logarithmic-height.md), on the corresponding curve's own CM period lattice and invariant differential. For the reference use its old function
$$
 G_C(Z)=f_C^{-1}\sum_{a\bmod f_C}t_C(a)E_1^*(Z+\Omega_C a/f_C),
 \qquad \psi_C((m))=m/t_C(m).
$$
Here $f_C$ may be any fixed rational modulus divisible by the old conductor with the same prime support, and the sum is on units. Such a modulus exists since the conductor is stable under conjugation. The function is rational over $K$ by the CM action on the marked $f_C$-division points: the Galois multipliers have $t_C$-value one by the defining Hecke character. Its simple-pole residues determine it up to a constant, and the full old translation trace is zero. Both arrays descend to the same degree-$p$ one-sided field $L$ of conductor $\bar{\mathfrak p}^2$: the two wild divisor characters there agree by class number one and the prime-to-$p$ order of the old CM twists. In both arrays $\sigma S_D=[b]^{-2}S_D$ for opposite division multiplier $b$. The argument uses the generator $g=[1+p]$. In particular the physical inverse table uses the involution $\iota:g\mapsto g^{-1}$.

For this reference the same lattice-moment, ordinary inversion and CRT calculation as for $A$ gives the primitive Katz branch of $C$ times a unit on the physical diagonal. Extra powers of old conductor primes leave the primitive Euler factors unchanged and only change the fixed modulus in the translation, which cancels on the diagonal. The unramified value $\mathcal K_C^-(0)$ is a unit by its fixed nonzero CM central value and the marked nonanomalous Euler factors. Consequently $S_C$ is an integral unit in the marked local group algebra and every primitive resolvent at that place is a unit. At the opposite prime all primitive resolvents are units too: the opposite comparison of Gauss sums and conjugate geometric double sums applies to $G_C$, with its own fixed conjugation phase. The augmentation $S_C(1)$ belongs to $K$, is a unit at the marked place, and is integral at the opposite place. For the last assertion one may also compute it directly. At weight zero the local inversion at $Q$ gives $G_C(Q)-\pi G_C(\pi Q)/p$; summing opposite primitive points with their transition yields the empty Euler factors times $G_C(0)$. With the raw unnormalized table the sum is a product of the old group-independent scalars, $\bar\pi^{2}$ from the opposite transition, and $(1-1/\bar\pi)^2G_C(0)$. All are integral at the opposite prime outside fixed exclusions after cancellation of the displayed denominator. Equivalently the raw sum is $(\bar\pi-1)^2G_C(0)$ on the strong ray. Thus $p s_{C,i}$ is integral at the opposite prime by finite Fourier inversion. We have $s_{A,i}\in\mathfrak P^{3-p}$ and $s_{C,i}\in\mathfrak P^{-p}$ there, where $\mathfrak P$ is the unique prime of $L$ above $\bar{\mathfrak p}$. At the marked places each actual coefficient is integral by the additive inversion. Away from $p$ fixed positive integers clear both sets of old vertical denominators.

## Integral descent, reality, and the coefficient test

Form $T=S_A S_C^\iota$. Its coefficients $t_j$ belong to $K$ by the exact Galois translation laws. Each $t_j$ is the trace from $L/K$ of one product $s_{A,i}s_{C,k}$, since $2$ is invertible modulo $p$. The opposite local cyclic degree-$p$ extension has conductor two and different exponent $2(p-1)$, by the conductor-discriminant formula. For its valuation ideals the trace rule is
$$
   \operatorname{Tr}_{L/K}(\mathfrak P^a)
                  =\bar{\mathfrak p}^{\,\lfloor(a+2p-2)/p\rfloor}.
$$
This follows by testing inclusion in each power of the base ideal using the inverse different. Setting $a=3-2p$ proves integrality there despite the two input poles. At the marked places and away from $p$ the preceding individual bounds suffice. Thus one fixed positive integer $c$ clears all denominators of $T$. Its augmentation is zero.

We specify compatible complex generators to obtain rational coefficients after symmetrization. In each curve choose $Q_D=\bar T_D$. The two primitive Weil roots $\zeta_D=e_{p^2}(T_D,Q_D)$ can be arranged to differ by raising to a tame unit. Indeed rescaling both mutually conjugate generators by the same integer $a$ changes the root by its $a^2$ power, and squaring is an automorphism on principal units modulo $p^2$. On every nontrivial character $\eta$ of $H$, the two Gauss factors in $T(\eta)$ are consequently an inverse-character pair and multiply to $p^2$. The remaining double sums are
$$
        M_D(\eta)=\sum_{z,b\bmod p^2}^{\times}\eta(b/z)G_D(zT_D+bQ_D).
$$
Complex conjugation interchanges $z,b$, conjugates $\eta$ to its inverse, and scales $G_D$ by its fixed old phase from $\bar\Omega_D/\Omega_D\in\mu_6$. Therefore $\overline{T(\eta)}=u T(\eta)$ with $u\in\mu_6$ fixed independently of $p$ and $\eta$. This also holds at the zero augmentation. Fourier inversion gives $\bar t_j=u t_{-j}$. Choose fixed $k\in K^\times$ with $\bar k u=k$ and enlarge $c$ at its finitely many denominator places. Then
$$
                        P_p=ck(T+T^\iota)\in\mathbf Z[H].
$$
Its zero augmentation and symmetry give (1). By the simple-pole bound in the prime-square construction, each conjugate of each $s_{D,i}$ is $O(p^5)$; hence $|c_j|\ll p^{11}$. This is a bound on the symmetric group coefficients. Expanding in the power basis of $v$ can enlarge the higher integer coefficients.

At the marked prime the group-ring quotient of the actual diagonal measure that gives $S_A$ differs only by units (the opposite transition and generator translations). This statement before specialization follows directly from finite additive inversion at level two, with $X=g-1$ and opposite label $g$. It does not require integral inversion of individual character components. Consequently in $\mathbf F_p[H]$ the initial augmentation degree of $T$ is $\lambda$ if $\lambda<p$, and $T$ reduces to zero if $\lambda\ge p$, since $S_C$ is a unit. Inversion preserves the leading term at each even degree. Symmetrization thus preserves this same degree, away from the fixed scalar's primes. Finally $v=(g-1)^2/g$. The $d+1$ powers $1,v,\ldots,v^d$ span the integral symmetric group elements by the monic recursion for $g^j+g^{-j}$, and mod $p$ their leading degrees are $0,2,\ldots,p-1$. The coefficient of $v$ in $g^j+g^{-j}-2$ is $j^2$, for example by the same recursion. This proves the truncation and (2).

Equivalently the opposite local trace can select the test before symmetrizing. Take integer weights $e_i\equiv i^2\bmod p$ with sum zero and polynomial size. For a generator $\sigma$ ordering the reference coefficients let $B=\sum e_i\sigma^i s_{C,0}$. At $\bar{\mathfrak p}$, $p s_{C,0}-S_C(1)$ is trace zero, with primitive resolvents of valuation one. In the tame-trivial Gauss lattice of the linked construction it is a cyclic generator, as its resolvent divided by the primitive Gauss sum is a unit. The group polynomial $\sum e_i\sigma^i$ has exact residual order $p-3$ by summing $i^2\binom{i}{j}$ on $\mathbf F_p$. The lattice filtration therefore gives $\operatorname{ord}_{\mathfrak P}B=-2$. When $\lambda=2$, $s_{A,0}B$ has order $1-p$, and the trace induces an isomorphism of its one-dimensional residue grade onto $\mathcal O_K/\bar{\mathfrak p}$ by the trace formula. For $\lambda>2$ its trace belongs to $\bar{\mathfrak p}$. The criterion does not prove that (2) is a unit at infinitely many varying study primes.
