# R3112 — One norm-coherent global elliptic unit on the first tame and anticyclotomic tower reads the full original Katz lambda

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-norm-coherent-global-elliptic-unit-on-the-first-tame-and-anticyclotomic-tower-reads-the-full-original-katz-lambda.md)。以下保留全部证明正文。

# One norm-coherent global elliptic unit on the first tame and anticyclotomic tower reads the full original Katz lambda

Let $A=E_{225}$, $K=\mathbf Q(\sqrt{-3})$ and let $p$ be a sufficiently large split study prime on the strong old ray. Let $\mathfrak p=(\pi)$ be the connected place, $\gamma=1+p$, and $\lambda=\lambda(\mathcal K_A^-)$ the *original* anticyclotomic Katz lambda invariant. It is even and at least two by [the genuine point square](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md). Let $D_j$ be the degree-$p^j$ layer of the anticyclotomic $\mathbf Z_p$-extension of $K$. Write
$$
   F_m=K(A[p^m]),\qquad M_m=K(A[\mathfrak p])D_{m-1}\qquad(m\ge1).
$$
Choose generating points $T_m$ and $Q_m$ of $A[\mathfrak p^m]$ and $A[\bar{\mathfrak p}^m]$, compatible under multiplication by the rational $p$. Set
$$
 \epsilon_m=N_{F_m/M_m}F_1(T_m+Q_m),\qquad
 V_m=\epsilon_m^p/\epsilon_{m-1}\quad (m\ge2),                         \tag{1}
$$
using just the first fixed global function $F_1$ from [the original marked units](../notes/2026-12-13-the-full-character-module-of-the-elliptic-units-whose-common-translation-derivative-recovers-the-original-one-sided-period.md). The $\epsilon_m$ are global units satisfying $N_{M_m/M_{m-1}}\epsilon_m=\epsilon_{m-1}$. In particular $V_m$ has relative norm one. At the unique prime $\mathfrak P$ of $M_m$ over $\mathfrak p$, let $e_\theta$ be the tame idempotent for the connected fundamental character. Normalize $\operatorname{ord}_{\mathfrak P}(p)=e_m=(p-1)p^{m-1}$, and put $H_m=p^{-1}e_\theta\log_p V_m$. Write $h_m=(p-1)p^{m-2}$.

If $\lambda<h_m$, writing $\lambda=(p-1)s+r$ with $0\le r<p-1$, one has
$$
       \operatorname{ord}_{\mathfrak P}H_m
          =1+(p-1)\big(ps+r+\boldsymbol1_{r\ge2}\big).                 \tag{2}
$$
If $\lambda\ge h_m$ then $\operatorname{ord}_{\mathfrak P}H_m\ge e_m$. Thus the original invariant is recovered at one finite layer of this norm-compatible tower as soon as the primitive degree exceeds it. In particular, in the field $M_2$ of degree $p(p-1)$ over $K$,
$$
    \operatorname{ord}_{\mathfrak P}(p^{-1}e_\theta\log_p V_2)=3p-2
       \quad\Longleftrightarrow\quad \lambda=2.                         \tag{3}
$$
Either side implies finiteness of the whole usual $\Sha(A/\mathbf Q)[p^\infty]$. For $p>5$ a failure of (3) gives order at least $1+5(p-1)$, since $\lambda$ is even. The comparison underlying (2) is in characteristic zero on a translated line, and then integral upon returning to the original line.

## The actual norm tower

CM reciprocity gives the full group of pairs of local units modulo $\mathfrak p^m,\bar{\mathfrak p}^m$. Indeed representatives of any pair can be taken congruent to one modulo the old conductor, so their principal-ideal Frobenius actions have the prescribed two labels. Denote the connected and opposite tame groups by $D_c,D_o$ and their principal-unit groups by $P_c,P_o$, cyclic of order $p^{m-1}$ with generators $\sigma_c,\sigma_o$ both labeled by $\gamma$. The subgroup fixing $M_m$ is
$$
                H=D_o\times\langle\sigma_c\sigma_o\rangle .
$$
The ratio of the two wild labels gives exactly the anticyclotomic quotient. Here the class number is one and the global geometric units have order prime to $p$, so the principal-unit ratio exhausts this ring class layer. The other quotient is the first connected tame division group. At $\mathfrak p$ the full connected local inertia subgroup $D_c P_c$ maps isomorphically to $\operatorname{Gal}(M_m/K)$. This proves the claim about its prime and ramification. At a good split prime on the ray the rational $p$ has $t(p)=1$. The divisor and normalization of $F_1$ give
$$
                    \prod_{R\in A[p]} F_1(Z+R)=F_1([p]Z).
$$
Indeed multiplying the old labels by $p$ fixes their coefficients, and the constant at zero is one by pairing opposite points. For $m\ge2$ the lifts of $T_{m-1}+Q_{m-1}$ are permuted simply transitively by $\operatorname{Gal}(F_m/F_{m-1})$. Norm transitivity gives (1) and the asserted coherence. Disjointness from the old divisor gives global units at every finite place as in the linked construction.

## Following the primitive transform on both physical labels

Let $I$ be the completed maximal unramified integer ring, $\mathcal C(X,Y)$ the genuine two-variable elliptic-unit measure, and put
$$
                 B(X)=\mathcal C(X,\gamma(1+X)-1).
$$
This is bounded, and its reduction equals that of $\mathcal C(X,X)$. By [the physical diagonal identification](../notes/2026-12-13-the-genuine-anticyclotomic-square-at-inverse-weight-from-one-connected-layer-and-three-opposite-layers-of-elliptic-units.md), the latter has residual order exactly $\lambda$. At a primitive root $\xi$ of order $p^{m-1}$ this translation tests $(1+X,1+Y)=(\gamma^{-1}\xi,\xi)$. It removes the inverse weight on the opposite division labels at exactly these characters, while retaining it on the connected labels.

Recall the [integral primitive transform](../notes/2026-12-13-one-physical-elliptic-unit-logarithm-generates-the-integral-primitive-cyclotomic-reading-at-every-wild-depth.md)
$$
 I[[X]]/\Phi_{p^{m-1}}(\gamma(1+X))
    \longrightarrow e_\theta\ker(\operatorname{Tr}_{I[\zeta_{p^m}]/I[\zeta_{p^{m-1}}]}),
 \qquad B\longmapsto B(\gamma^{-1}\sigma_c-1)\alpha_m ,
 \quad \alpha_m=\sum_{a\in D_c}a^{-1}\zeta_{p^m}^{a}.
$$
The displayed map uses the compatible connected generator $T_m$ given by the fixed ordinary Igusa isomorphism. Any other generator is its translate by a unit and has the same valuation. For an opposite point $R$ the identical calculation on the translate $Z+R$ sends the connected series $C_R(X)$ to
$$
    \frac{p-1}{f^2\Omega_p} e_\theta(1-p^{-1}N_{\rm top})
                           A_0(T_m+R),\qquad
     A_0(Z)=\log_p F_1(Z)+\omega\log_p F_2(Z),                           \tag{4}
$$
where $N_{\rm top}$ is the sum of the order-$p$ top subgroup of $P_c$. For clarity, the integration of the translated logarithmic differential produces a constant depending only on $R$, killed by $e_\theta$. Averaging over the connected kernel removes exactly the exponents in $p\mathbf Z_p$. The top multiplicative automorphisms of $T_m$ give precisely its $p$ translates by this kernel, leaving $R$ fixed. This proves (4) with the same unit for every $R$. After unramified extension $\sigma_c$ fixes all opposite points.

In the primitive quotient the opposite label $\gamma^j$ on the line $1+Y=\gamma(1+X)$ acts on (4) by exactly $\sigma_c^j$. Summing the opposite tame labels $b$ and the wild labels $\gamma^j$, with $R=[b\gamma^j]Q_m$, therefore applies precisely $N_H$, the sum over $D_o$ and the **simultaneous** wild subgroup. Both $e_\theta$ and $N_{\rm top}$ commute with it. The opposite transition normalization from the two-variable measure is a fixed scalar unit times a connected group element to the power $-m$. If the opposite generators are changed from $\bar\pi$-compatible to rational-$p$-compatible, the labels at each layer change by a unit, giving another opposite group element. Under the displayed primitive map all these factors act as a scalar unit times a power of $\sigma_c$, hence preserve the prime valuation. Changing the connected generator similarly acts by a tame scalar and a wild translate.

After $N_H$, the simultaneous geometric $\mu_6$-action can be tested by the connected tame action alone, since the opposite tame action has already been summed. The two old tensors $A_0$ and $\log F_1+\bar\omega\log F_2$ transform under geometric $u\in\mu_6$ by $u$ and $\bar u$. This follows from their old divisors and the normalization at zero. Hence $e_\theta$ keeps just the first of them; the coefficient of $A_0$ in $\log F_1$ is $\bar\omega/(\bar\omega-\omega)$, a unit. Thus $F_1$ alone gives the same valuation. On $M_m$, the top connected subgroup is the full relative group over $M_{m-1}$, so applying $(1-p^{-1}N_{\rm top})$ to $\log\epsilon_m$ gives exactly $p^{-1}\log V_m$. This proves that the valuation of $H_m$ is that of the primitive transform of $B$.

The valuation filtration in the integral primitive transform assigns to any series of residual order $\lambda<h_m$ exactly the value on the right in (2), and assigns valuation at least $e_m$ when $\lambda\ge h_m$. Applying it to $B$ proves the theorem. The rank-two curve problem still requires achieving a suitable original central order at infinitely many distinct primes.
