# R3179 — The tame normalized trace of every individual deep ordinary Heegner logarithm and its exact linear growth rate

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-tame-normalized-trace-of-every-individual-deep-ordinary-heegner-logarithm-and-its-exact-linear-growth-rate.md)。以下保留全部证明正文。

# The tame normalized trace of every individual deep ordinary Heegner logarithm and its exact linear growth rate

Use the [fixed ordinary weight-two quotient and its Gauss formula](../notes/2026-12-13-one-fixed-ordinary-modular-logarithm-for-the-entire-inverse-weight-diagonal-and-the-exact-gauss-cost-at-every-wild-depth.md) for the original Artin row $J_B$. Keep its notation $f^+$, $\alpha=a_p(f^+)$, $\omega=\omega_p$, $\gamma=1+p$, $D_r$, $d_r$, $c_r$ and $j_+$. Take the strong old ray sufficiently fine that the generator $\pi$ of the connected prime acts trivially on all the old markings, including the targets of the finitely many old isogenies. Put $\Gamma=1+p\mathbf Z_p$ and $\Gamma_h=\Gamma/\Gamma^{p^h}$. Let $L$ be the completed unramified coefficient field, including the old coefficients; take $p$ outside their finite set of ramified primes. Write $L_a=L(\mu_{p^a})$.

For every $b\ge1$ and every individual $x\in\Gamma_{b-1}$ we construct a tame-projected sum $D_b(x)$ of ordinary modular logarithms at this single wild label. Its normalized scalar trace recovers the original inverse-weight point:
$$
 \frac{1}{p^{b-1}}\operatorname{Tr}_{L_b/L_1}
                   \big(p^{b-1}D_b(x)\big)
     =G_1\,J_B(\gamma^{-1}-1,0)=:C_1\ne0 .                            \tag{1}
$$
The sum is compatible under the ordinary point trace. As $b$ grows, $p^{b-1}D_b(x)$ converges uniformly in $x\in\Gamma$ to an everywhere nonzero continuous function. In particular $v_p D_b(x)=1-b+O_p(1)$ uniformly at all individual wild labels, and the additive offset eventually stabilizes on every compatible path, uniformly in the path.

## Keeping the old ordinary CM points fixed through the canonical quotient

On the ordinary Igusa tower write $V$ for the canonical quotient acting on the expansion parameter by $Q\mapsto Q^p$. Lift $D_r$ to the inverse canonical quotient $D_{r,b}$ such that $V D_{r,b+1}=D_{r,b}$ and $D_{r,1}=D_r$. These are the same old CM elliptic curves and markings, with an explicit change of Igusa frame. Indeed the canonical quotient of the CM curve identifies with the same elliptic curve by the isogeny $[\pi]$ whose kernel is its connected $p$-subgroup. The old orders contain $\pi$ since the old conductor divides $\pi-1$. The transported old levels agree by the ray condition. If $\iota:\mu_{p^\infty}\longrightarrow E[p^\infty]^0$ is the frame, the frame on the quotient sends $\zeta^p$ to the image of $\iota(\zeta)$. Under the preceding isomorphism this is $\iota(\zeta^\pi)$. The new frame is $\iota\circ[1/\bar\pi]$. Thus one obtains $D_{r,b}$ by multiplying the initial frame by $\bar\pi^{b-1}$; prime-to-$p$ old isogenies commute with this construction.

With $n(v/p^b)$ the additive translation from the fixed-quotient formula, put
$$
 D_b(x)=\alpha^{1-b}\sum_r c_r\langle d_r\rangle^{1/2}\omega(d_r)
    \sum_{t\in\mu_{p-1}}\omega(t)^{-1}
      \log_{\omega_+}j_+\big(n(d_r^{-1}t x/p^b)D_{r,b}\big).          \tag{2}
$$
The numerator of the translation is reduced modulo $p^b$, with the congruent old lift as in that formula. The tame sum has no division by $p-1$. The factor involving $d_r$ incorporates the original varying degree calibration as a permutation of the wild labels.

For $b\ge1$, summing the $p$ lifts of $x$ in (2) gives $D_b(x)$. To verify the trace, let $F$ be the cusp-normalized logarithmic primitive of $f^+$. At a common expansion cusp, $F(Q)=\sum_{n\ge1}a_n(f^+)Q^n/n$. In summing the lifts upstairs the numerators for each $r,t$ run over the lifts of one fixed unit. The sum of the $p$ additive phases is zero unless $p\mid n$. For $n=pm$, the $p$ from the phase cancels the $p$ in $n$, and $a_{pm}=\alpha a_m$. The remaining expression is $\alpha$ times the corresponding downstairs translated primitive evaluated at $Q^p$. This equality holds on the marked ordinary component by the equality of differentials and cusp-normalized Coleman primitives, or by the $U_p$ correspondence on the actual cusp-based divisors. Substituting $V D_{r,b+1}=D_{r,b}$ and the ordinary normalization proves compatibility.

## The cyclotomic layers of the Fourier coefficients

Define the transform by $\widehat D_b(\chi)=\sum_{x\in\Gamma_{b-1}}\chi(x)^{-1}D_b(x)$. If $\chi$ has order $p^h$ and $a=h+1\le b$, compatibility gives $\widehat D_b(\chi)=\widehat D_a(\chi)=C_\chi$. At its own primitive depth, changing the unit variable by $d_r$ gives exactly the factor $\chi(d_r)^{-1}$ required in the fixed-quotient Gauss formula. The remaining change from $D_r$ to $D_{r,a}$ is the finite diamond action of its frame. The primitive there has algebraic weight zero and finite character at $p$ equal to $\omega\chi^2$, the character of the weight-two differential after subtracting its algebraic weight. With the convention that scaling the generator by $w$ acts by its finite character at $w$, we obtain
$$
 C_\chi=\alpha^{1-a}(\omega\chi^2)(\bar\pi)^{a-1}
        G_\chi J_B\big(\gamma^{-1}\chi(\gamma)-1,\chi(\gamma)-1\big).  \tag{3}
$$
With inverse diamond notation invert the diamond in this formula. In particular $C_1$ is as in (1). The coefficient field of $J_B$ before wild specialization is unramified by the [bounded two-variable construction](../notes/2026-12-13-the-two-independent-ideal-weights-of-the-genuine-old-artin-period-have-rank-one-and-preserve-the-original-transverse-vanishing-order.md). Consequently for $a\ge2$ all factors in (3) other than $G_\chi$ lie in $L_{a-1}$. In the primitive Gauss sum $G_\chi=\sum_v(\omega\chi)(v)^{-1}\zeta_{p^a}^v$ each weight lies in $L_{a-1}$ and every $v$ is a unit. Each additive root has trace zero from $L_a$ to $L_{a-1}$. Hence
$$
 C_\chi\in\ker(\operatorname{Tr}_{L_a/L_{a-1}}),\qquad
                  v_p(C_\chi)\ge a/2\quad(a\ge2).                     \tag{4}
$$
The valuation bound follows from the primitive Gauss valuation and bounded integrality of the original Artin series. For $a=1$ the [inverse-weight nonvanishing theorem](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md) gives $C_1\ne0$.

Finite Fourier inversion gives the equality in $L_b$
$$
          p^{b-1}D_b(x)=\sum_{\chi\in\widehat\Gamma_{b-1}}
                                             C_\chi\chi(x).            \tag{5}
$$
The multiplier $\chi(x)$ belongs to $L_{a-1}$ for each $a\ge2$. Normalized trace to $L_1$ therefore retains just the tame term in (5), proving (1). This uses a single wild label on the left, even for arbitrarily deep $b$.

## The uniform valuation of the individual sums

Normalized trace sends $\mathcal O_{L_b}$ into $\mathcal O_{L_1}$. In fact $\zeta_{p^b}$ has relative degree $p^{b-1}$ and its powers from zero to $p^{b-1}-1$ form an integral basis over $\mathcal O_{L_1}$. One may use the Eisenstein uniformizer $\zeta_{p^b}-1$ first and then the triangular change of powers. The normalized trace is the coefficient of $1$ in the root-of-unity basis. For every $b$ this gives
$$
  v_p\big(p^{b-1}D_b(x)\big)<v_p(C_1)+1/(p-1),                       \tag{6}
$$
since scaling by an integral power of $\zeta_p-1$ preserves this integral trace bound. By (4) and (5) these valuations are also bounded below uniformly, for instance by $\min(v_p(C_1),1)$. The series in (5), now over all finite $\chi$, converges uniformly by (4). Its tail past level $b$ has valuation at least $(b+1)/2$. The common upper bound (6) makes its limit nonzero at every $x$, and ultrametricity shows that the valuation is already exactly that of the limit once $(b+1)/2$ exceeds the right side of (6). This gives the asserted sharp slope for the individual sums. The value of $v_p(C_1)$ itself still contains the original inverse-weight digit.
