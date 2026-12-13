# R3104 — The true inverse-weight CM point logarithms measure exactly half the anticyclotomic Katz lambda invariant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md)。以下保留全部证明正文。

# The true inverse-weight CM point logarithms measure exactly half the anticyclotomic Katz lambda invariant

Take $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, $B=E_{2025}$ and $C=E_{25}$ with $E_d:y^2=x^3+d$. Let $p$ be a sufficiently large split prime on the strong old ray of [the two original periods](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md). Use the same Igusa frame for these periods and write
$$
 Q(X)=J_B(X,0)/J_C(X,0),\qquad \gamma=1+p.
$$
Let $\mathcal K_D^-(X)$, for $D=A,C$, be the primitive anticyclotomic Katz series at the CM branch $\psi_D^{-1}$, both using **one and the same** CM period pair. Fix its direction by the arithmetic specializations below. There is a fixed nonzero algebraic number $c$, a $p$-adic unit outside a fixed finite set, such that
$$
                   Q(X)^2\,\mathcal K_C^-(X)=c\,\mathcal K_A^-(X).
                                                                         \tag{1}
$$
In particular $\mathcal K_C^-$ is a unit, $\mu(Q)=0$, and $2\lambda(Q)=\lambda(\mathcal K_A^-)$ in the actual integral power series ring. The zero divisor of $\mathcal K_A^-$ on this open disk has exactly twice the multiplicities of the genuine quotient.

For $\chi$ of exact order $p^h$ in the wild variable set $X_\chi=\gamma^{-1}\chi(\gamma)-1$. At every $h\ge1$ with $\varphi(p^h)>\lambda(\mathcal K_A^-)/2$,
$$
        v_p J_B(X_\chi,Y)=v_p Q(X_\chi)
             =\frac{\lambda(\mathcal K_A^-)}{2\varphi(p^h)}               \tag{2}
$$
for **every** opposite weight $Y$ in the open disk. This gives the exact valuations of the Hecke-normalized genuine point logarithms in [the inverse-weight CM construction](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md), with its unit degree calibration. Changing to a differential on an isogenous elliptic curve requires accounting for the differential multiplier.

## The same two central characters

Use the geometric ideal convention for complex Hecke $L$-functions. Write $\mu_D=\psi_D/\sqrt{\mathrm N}$. Take $x>0$ divisible by the old exponent times $2(p-1)$ as in the two-period construction. At $X=\gamma^x-1$ the complex Katz characters in Hsieh's normalization are
$$
             \lambda_{D,x}=\psi_D^{-1}(\psi_B/\bar\psi_B)^{-x}.           \tag{3}
$$
These have infinity type $\Sigma+x(1-c_K)$, where $c_K$ denotes complex conjugation. The local principal-unit character giving the varying anticyclotomic coordinate on ideals is $\langle\psi_B/\bar\psi_B\rangle^{-x}$. Because class number is one and $p$ is odd, the quotient of the two principal-unit coordinates by the diagonal is parametrized by their ratio. Thus this is a primitive coordinate on the full anticyclotomic $\mathbf Z_p$ quotient. If arithmetic reciprocity is reversed the variable is inverted throughout.

The ideal involution $\mathfrak a\mapsto\bar{\mathfrak a}$ identifies $L(0,\lambda_{D,x})$ with $L(1/2,\mu_D\mu_B^{2x})$. Apply the primitive Katz interpolation to the two characters using the **same** $K$, CM type, complex differential and $p$-adic differential. The factor involving $x!$, $\pi^x$, the CM periods to the power $1+2x$, and the imaginary quadratic discriminant is identical in the rows. There are no split old bad places: the possible bad rational primes are $2,3,5$, nonsplit in $K$. At a conductor prime the ramified local primitive factor is one. The normalizing old unit-index constants are fixed and common for the same $K$. At the study prime, write $\pi=\psi_B(\mathfrak p)$, $\bar\pi=\psi_B(\bar{\mathfrak p})$ and use equality of all three markings there. In Hsieh's modified factor, the local character on the CM-type side is unramified, the additive character has conductor zero, and $2\vartheta$ is a unit for all the retained primes. Restoring that side's removed $L(0)$ factor leaves $1-\lambda_{D,x}(\mathfrak p)^{-1}/p$. The opposite removal gives $1-\lambda_{D,x}(\bar{\mathfrak p})$. Each equals $1-\pi^x/\bar\pi^{1+x}$. In particular both rows have precisely the same squared local factor. These assertions use [Hsieh, (4.16) and Proposition 4.9](https://arxiv.org/pdf/1112.1574).

In the two-period calculation at $(x,0)$ both rows are cuspidal holomorphic specializations before deletion. Their archimedean norms are the same, and the auxiliary complex central factor is $L(1/2,\mu_C)$ in both rows. The common $p$-depletion is $(1-\pi^x/\bar\pi^{1+x})(1-1/\bar\pi)$, which cancels in the quotient. The old tests may differ, but the ratio of their squared local toric constants is independent of $x$ and $p$: at the finitely many nonsplit old places their representations and toric characters are fixed on the progression, and the finite tests themselves are fixed. The conjugation phase converting the Hermitian identity to an ordinary square is the quotient of the fixed conjugate-test functionals at those places. The power of a phase from the source differential and its weight is common. This is [the four-corner calculation](../notes/2026-12-13-the-two-independent-ideal-weights-of-the-genuine-old-artin-period-have-rank-one-and-preserve-the-original-transverse-vanishing-order.md) applied with the reference row. It yields the square ratio of the two primitive complex central values times a single constant $c$. The formula can be cross-multiplied even at a vanishing numerator. The constant is nonzero by the original test choice and is algebraic: take one specialization with both periods nonzero, use the algebraic CM evaluations with their common differential and the algebraicity of the ratio of the two Katz-normalized critical values with equal infinity type. The old constants just identified are independent of the chosen progression or study prime. This verifies (1) at all these positive $x$; uniqueness on the weight disk gives (1) as a bounded-series identity.

## The integral factors and the point valuations

At $X=0$ the Katz value for $C$ consists of the fixed nonzero algebraic central value of the rank-zero CM character divided by the common complex period, a $p$-adic period unit, fixed old constants, and $(1-1/\bar\pi)^2$. The chosen old ray ensures the latter is a unit. Thus outside finitely many primes $\mathcal K_C^-(0)$ and the whole series $\mathcal K_C^-$ are units. The branch $\psi_A^{-1}$ satisfies Hsieh's self-dual restriction to rational ideles, $\chi_{K/\mathbf Q}|\cdot|$, and the root number of its unitary character is the positive sign of $A$. The base field discriminant is $1$ and $p$ is split ordinary. At every prime dividing its nonsplit conductor the restriction to local inertia is a nontrivial finite character of order dividing six. Some inertial value therefore differs from $1$ by a $p$-unit. Each summand in [Hsieh's Theorem A](https://doi.org/10.1515/crelle-2012-0056) is zero. It follows that $\mu(\mathcal K_A^-)=0$, proving the integral $\mu$ and $\lambda$ assertions from (1).

Finally $J_C(X,Y)$ is an integral unit and $J_B(X,Y)=Q(X)J_C(X,Y)$ on the entire disk by the two-period identity. If $\varphi(p^h)>\lambda(Q)$, then $v_p(X_\chi)=1/\varphi(p^h)$, and in the expansion of $Q(X_\chi)$ the monomial of index $\lambda(Q)$ is uniquely of lowest valuation. This proves (2). The holomorphic point theorem also proves characteristic-zero nonvanishing for $\chi=1$. The unramified inverse-weight point has $v_p(X_1)=1$; formula (2) does not apply there. Since $Q(0)=0$, $\lambda(\mathcal K_A^-)=2$ would imply $Q'(0)$ is a unit and yield finiteness of the whole original usual primary. An upper bound of two for infinitely many distinct $p$ has not been obtained.
