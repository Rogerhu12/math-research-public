# R3183 — One absolute valuation on any wild label recovers the original unary degree up to the first cyclotomic threshold

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-absolute-valuation-on-any-wild-label-recovers-the-original-unary-degree-up-to-the-first-cyclotomic-threshold.md)。以下保留全部证明正文。

# One absolute valuation on any wild label recovers the original unary degree up to the first cyclotomic threshold

Let $D_b(x)$ be the single-label sum of ordinary Heegner logarithms in the [tame normalized-trace formula](../notes/2026-12-13-the-tame-normalized-trace-of-every-individual-deep-ordinary-heegner-logarithm-and-its-exact-linear-growth-rate.md). Keep the same original curve $A=E_{225}$ and split strong-ray prime $p$. Let $m=\lambda_p$ be the Weierstrass degree of the genuine unary angular series for $A$. It is at least one. For every $b\ge2$ and every $x\in\Gamma_{b-1}$ put $v=v_p(p^{b-1}D_b(x))$. Then
$$
 \begin{array}{ll}
  v=1+1/(p-1),&m=1,\\
  v=1+m/p+1/(p-1),&2\le m\le p-2,\\
  v\ge 2,&m\ge p-1 .
 \end{array}                                                           \tag{1}
$$
Thus any one of these ordinary sums, at any depth at least two, gives $\min(m,p-1)$ by a single absolute local valuation. In particular the first value in (1) is equivalent to the original unary derivative being a unit.

Put $\gamma=1+p$, let $Q(X)$ be the genuine quotient by the unit reference row and set
$$
 A(T)=J_B\big(\gamma^{-1}(1+T)-1,T\big)=\sum_{i\ge0} A_iT^i .
$$
Here the letter $A$ for this series is used only with the argument $T$ or a coefficient subscript. The coefficient ring is unramified and integral. The [factorization by the unit reference](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md) shows that the first unit coefficient is $A_m$, since the first coordinate equals $T\bmod p$ and $\lambda(Q)=\lambda_p$. Since $Q(0)=0$, the same factorization gives
$$
                          A_0\equiv-p A_1\pmod{p^2}.                    \tag{2}
$$
Indeed $A_0=(\gamma^{-1}-1)Q'(0)J_C(0,0)\bmod p^2$ and $A_1=Q'(0)J_C(0,0)\bmod p$.

## Integral sum for an entire primitive shell

View $A(T)$ as the bounded measure $\mu$ on $\Gamma=1+p\mathbf Z_p$ for the generator $\gamma$: its transform at $\chi$ is $A(\chi(\gamma)-1)$. Write $u_a=\langle\bar\pi\rangle^{2(a-1)}$ and $c_a=\alpha^{1-a}\omega(\bar\pi)^{a-1}$ in the generator-scaling convention of the trace formula. For inverse diamond notation invert the diamond factors in both definitions. For any $a\ge2$ the contribution of all characters of exact order $p^{a-1}$ to $p^{b-1}D_b(x)$, for $b\ge a$, equals
$$
 p^{a-1}c_a\sum_{t\in\mu_{p-1}}\omega(t)^{-1}
          \int_\Gamma \zeta_{p^a}^{t x u_a y}\,d\mu(y).                \tag{3}
$$
In fact the finite Fourier coefficient there is $c_a\chi(u_a) G_\chi A(\chi(\gamma)-1)$. Include all smaller-order $\chi$ in this shell using the Gauss sum at modulus $p^a$ instead of their primitive one. The added terms are zero by imprimitive orthogonality. Inserting the measure and the unit sum defining the Gauss sum, summation over the wild characters enforces that the principal-unit part of the Gauss index equals $x u_a y$. This proves (3). In particular all shells of depth $a\ge3$ contribute elements of $p^2\mathcal O_{L_b}$. This also improves the uniform valuation of the infinite tail after level $b$ to at least $b$.

At $a=2$ write $\varpi=\zeta_p-1$, $\Pi=\zeta_{p^2}-1$ with $\zeta_{p^2}^p=\zeta_p$, and $w=xu_2\in\Gamma$. Since $\gamma^k=1+pk\bmod p^2$ and $w=1\bmod p$, (3) becomes exactly
$$
       p c_2\sum_{t\in\mu_{p-1}}\omega(t)^{-1}
                              \zeta_{p^2}^{tw} A(\zeta_p^t-1).          \tag{4}
$$
The tame term is $G_1A_0$. These two explicit terms suffice at all precisions in (1).

## The first surviving tame monomial

For $m=1$, the first term of $G_1$ is $(p-1)\varpi$ modulo terms of larger valuation: the linear coefficient is $\sum_t\omega(t)^{-1}t=p-1\bmod p$. By (2) the contribution of the tame term at valuation $1+1/(p-1)$ is consequently $-p(p-1)A_1\varpi$. The term of (4) at the same valuation is $pc_2(p-1)A_1\varpi$, since $\zeta_{p^2}^{tw}$ reduces to $1$. The residue of $c_2$ is $\bar\pi$ or its inverse. Indeed $\alpha=\bar\pi/\omega(\bar\pi)$ on the strong old ray, hence $\alpha=1\bmod p$. The trace of Frobenius of the fixed original curve satisfies $a_p(A)=\pi+\bar\pi$ here, and $\bar\pi\ne1\bmod\pi$: otherwise $a_p(A)=1$ by Hasse for large $p$, whereas both generators are $1$ in the fixed old ray modulus. Therefore $c_2-1$ is a unit and the two terms give precisely the first valuation in (1).

Suppose $2\le m\le p-2$. The tame term has valuation greater than two by (2). In (4) the lower coefficients $A_i$, $i<m$, are in $p\mathcal O_L$ and contribute valuation at least two including the outer $p$. Write $r=p-m$. The first surviving power from the terms with $i\ge m$ is $\Pi^{pm+r}$ before multiplying by $p$. To verify this, work modulo $p$ in the cyclotomic integers, where $\varpi=\Pi^p$ and the powers of $\Pi$ below $p(p-1)$ are independent over the residue field. The leading term of $(\zeta_p^t-1)^m$ is $t^m\Pi^{pm}$, and subsequent terms have degree at least $pm+p$. Terms with $i>m$ start at degree at least $p(m+1)$. For $0\le k\le r<p-1$, the coefficient of $\Pi^{pm+k}$ in the tame projection therefore reduces to
$$
                   A_m\sum_{t\in\mathbf F_p^\times}
                                      t^{m-1}\binom{t}{k}.
$$
Here $w\equiv1\bmod p$. For $k<r$ every monomial sum vanishes since its exponent is positive and smaller than $p-1$. At $k=r$ the top monomial gives $-A_m/r!$, a unit, and the other sums vanish. Since $pm+r<p(p-1)$, this computes the absolute valuation in (4) as
$$
            1+\frac{pm+p-m}{p(p-1)}=1+\frac{m}{p}+\frac1{p-1}.
$$
Finally if $m\ge p-1$ all values $A(\zeta_p^t-1)$ have valuation at least one, by integrality and the absence of a unit coefficient before degree $p-1$. The tame term and (3) then give $v\ge2$. This proves (1). Proving that the first valuation in (1) occurs for infinitely many distinct $p$ remains open.
