# R1755 — The full split ray pencil and the integral Galois lattice of a single marked value

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-split-ray-pencil-and-the-integral-galois-lattice-of-a-single-marked-value.md)。以下保留全部证明正文。

# The full split ray pencil and the integral Galois lattice of a single marked value

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and take a sufficiently large good inert prime $p$. Write $O=\mathcal O_{K_p}$, $k=\mathbf F_{p^2}$, $J=[\sqrt{-3}]$, and $r=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)=2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$. For each $a\ge1$ there is a positive-density set of rational primes $q=\mathfrak q\bar{\mathfrak q}$ with $p^a\mid q-1$ and residual Frobenius $-1$ for which every nontrivial character $\theta$ of the split ray quotient $G=C_{p^a}^2$ modulo $q$ has nonzero central value. For a character of order $p^j$ the exact valuation is
$$
 v_{\zeta_{p^j}-1}\big(L(\psi_E\theta,1)/\Omega_E\big)=r.                 \tag{1}
$$
This includes characters ramified at only one of the two prime ideals over $q$. Here $\Omega_E$ generates the fixed CM period lattice, up to the fixed prime-to-$p$ marking factor.

## All projective directions at one conductor

Use the [two split-prime obstructions](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md). Its two reduced characters $\xi_+,\xi_-$ are the norm and anticyclotomic directions. They are independent coordinates on the ray quotient since product and ratio on the two residue fields have determinant a unit at $p$. For each character use the order-$p$ reduction of its exponent **in its minimal cyclic quotient**. This gives $A\xi_++B\xi_-$ with $(A,B)\ne(0,0)$, even if the coordinate at one prime has smaller order than the other. The auxiliary choices in that construction can split the primes over $p$ and the fixed old places in both ray directions at the requested depth.

Put $S=\operatorname{Sel}_p(E/\mathbf Q)$. Over $K$ the residual finite space is $S\oplus JS$. Its first lifting obstruction is linear in the character: the coefficient extension is the cup by the reduced additive character, and at the selected places the finite local conditions give the same linear combination. In the Weil pairing, its matrix over $\mathbf F_p$ is, up to a common factor two and independent fixed unit scalings of the coordinates,
$$
 \begin{pmatrix}AC&-BB_0\\ BB_0&3AC\end{pmatrix}.                    \tag{2}
$$
Here $C$ is the independently prescribable symmetric matrix in the norm direction and $B_0$ the alternating matrix in the anticyclotomic direction. The norm pairing is invariant under complex conjugation and pairs like signs. Applying $J$ on both coordinates multiplies it by $3$. The anticyclotomic pairing changes sign under conjugation and pairs unlike signs. On the first input $Jx$ its deformation contains $J\xi_-x$ as in the rational obstruction. Transferring $J$ through the Weil pairing to its second input negates it. Restricting rational classes to $K$ doubles the invariant. These facts give the two diagonal and two off-diagonal entries, with their relative signs.

The rational $p$-parity theorem for $E$ and the alternating pairing on the finite quotient give even $r$. Choose consecutive blocks of size two with
$$
 C_i=\operatorname{diag}(1,d),\qquad B_i=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
 \qquad 3d\ \text{a nonsquare in }\mathbf F_p^\times .
$$
The earlier Chebotarev construction realizes these matrices simultaneously. The axes of (2) are nonsingular. Off the axes a kernel in one block would give $3dA^2=B^2$ since $(C_i^{-1}B_i)^2=-1/d$. Thus every reduced slope has nonsingular first obstruction. On every cyclic primitive trace factor there are no nonzero finite lifts from the residual space through the second layer. Its rank is zero and its entire selected primary is elementary of coefficient length $r$. The conductor Tamagawa length is zero on either side: original Frobenius $-1$ has no residual fixed vector. The [primitive central-value comparison](../notes/2026-12-10-the-exact-central-value-valuation-on-the-two-inert-prime-pencil.md), including the characterwise specialization of the elliptic-unit determinant and the differential-to-Betti comparison, gives (1).

## A single actual algebraic value

Write $D$ for the ray field corresponding to $G$. Use the Kronecker zeta $E_1^*(z,\Omega_E\mathcal O_K)$ with $E_1^*(uz)=u^{-1}E_1^*(z)$ for $u\in\mu_6$. Let $N$ be a positive rational integer divisible by the fixed old conductor and by $q$, using no further primes, and let $\psi_E((c))=\epsilon(c)c$. For the quotient map $\rho$ on ideals put
$$
 b_g=\frac1{6N}
 \sum_{\substack{c\in(\mathcal O_K/N)^\times\\\rho((c))=g}}
       \overline{\epsilon(c)}\,
       E_1^*\!\left(c\Omega_E/N,\Omega_E\mathcal O_K\right).
$$
Here the primitive CM period and primitive torsion generator are taken together; a fixed old normalization multiplies every entry by the same nonzero fixed scalar. Since $\overline{\epsilon(u)}=u$, each unit orbit contributes six equal terms. Grouping $\overline{\psi_E((c))}/N(c)=\overline{\epsilon(c)}/c$ by residue classes, first in the convergent half plane and then by continuation, gives exactly $L^{(N)}(\overline{\psi_E}\theta,1)/\Omega_E$ upon evaluating at $\theta$. This equals $L^{(N)}(\psi_E\theta^c,1)/\Omega_E$ for $\theta^c(I)=\theta(\bar I)$. Thus to label the value by the character in (1), evaluate the displayed orbit at its conjugate-ideal character. On the two-sided quotient this exchanges the two ray axes. On a single-sided quotient the geometric field is the ray field of the displayed $\theta$; the analytic character for $\psi_E$ is on the opposite ideal. Both axes occur and all their exact orders are included. At a split study prime changing the CM Tate marking uses the conjugate ordinary coefficient place, with the same rational Selmer invariant.

The division-function logarithmic derivative on prime-to-$p$ torsion gives integrality at $p$ and the algebraic Galois action on these values as in [the split-prime proof](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md). For an arithmetic Frobenius at $(u)$ the point indexed by $c$ is sent to the point indexed by $tc$, $t=\epsilon(u)u$. Since $\epsilon(t)=1$ and $\rho((t))=\rho((u))$, one obtains
$$
                        b_g^{\operatorname{Fr}_{(u)}}=b_{\rho((u))g}.
$$
Inverting every Artin convention reverses the indices. Thus $B=b_1$ belongs to $D$ and the original coefficients are exactly its conjugates. Its trace is zero by the original untwisted central zero. Each nontrivial Fourier component is nonzero by (1); the Euler at a prime over $q$ omitted when the character is unramified there reduces to $2$ and is a unit. The character kernels have trivial intersection, so $K(B)=D$. The same proof applies to its actual relative trace $B_H$ in every cyclic quotient field $D_H$ for $H$, since all nontrivial character evaluations there survive.

## The integral trace-zero lattice

At the chosen $q$ the study prime splits completely over $K$ in $D$. Identify $\mathcal O_D\otimes_{\mathcal O_K}O$ with $O[G]$ using the idempotents of its split embeddings. Multiplication by $b=\sum b_g g$ generates the conjugate lattice of $B$. Its kernel is $O\sum_g g$, and its image is contained in the trace-zero lattice. Its index length equals the valuation of a principal cofactor of the multiplication matrix: use all but one basis element modulo the invariant vector and the differences with the omitted basis element in the trace-zero target. All principal cofactors coincide, and their sum is the product of the nontrivial character evaluations, up to sign, by the linear term of the characteristic polynomial. Hence the length is $\sum_{\theta\ne1}v_p(\theta(b))-v_p(|G|)$. There are $p^{2j}-p^{2j-2}$ characters of exact order $p^j$. This gives
$$
 \operatorname{length}_O\frac{\ker\operatorname{Tr}_{D/K}}{O[G]B}
            =r(p+1)\frac{p^a-1}{p-1}-2a,                              \tag{3}
$$
where the numerator means the kernel on the integral completion. In any cyclic quotient of order $p^j$ the same length is $j(r-1)$, with the trace of $B$ as generator.

When $r\le p-1$ the latter quotient is actually $(O/p^j)^{r-1}$. Write $Y=\sigma-1$ on the cyclic quotient, $N_j(Y)=((1+Y)^{p^j}-1)/Y$, and take the polynomial representative $b_H(Y)$ with constant coefficient zero. The quotient is $O[[Y]]/(N_j,b_H/Y)$ since $(Y)$ is the trace-zero ideal. The reduction of $b_H/Y$ has order $d_0=r-1$: evaluating at $\zeta_p-1$ gives exact valuation $r$ for $b_H$, and a positive degree term with coefficient divisible by $p$ has valuation at least $p$. This covers the endpoint $r=p-1$ because the constant term vanishes exactly. Weierstrass preparation gives a finite free algebra $U$ of rank $d_0$ with $Y^{d_0}\in pU$. In $U$, $N_j(Y)$ is $p^j$ times a unit. Indeed $v_p\binom{p^j}k\ge j-v_p(k)$ and $k-1>d_0 v_p(k)$ for $k\ge2$, so after division by $p^j$ every nonconstant term belongs to $YU$. This gives the asserted structure. On either one-sided quotient, reinserting the unramified opposite-conductor Euler preserves the lattice because the corresponding group-ring operator reduces to a unit at the augmentation.