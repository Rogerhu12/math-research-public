# R3243 — All iterated cyclic interval sums of a global integral presentation and the cost of recovering the original derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-iterated-cyclic-interval-sums-of-a-global-integral-presentation-and-the-cost-of-recovering-the-original-derivative.md)。以下保留全部证明正文。

# All iterated cyclic interval sums of a global integral presentation and the cost of recovering the original derivative

Work on the split strong ray for $E_{225}$ and its $E_{25}$ reference. Write $n=p^{b-1}$, $G_b=\langle t\rangle=C_n$, $\Delta=t-1$ and $N_b=\sum_{k=0}^{n-1}t^k$. For $0\le a\le n$ let $I_a=1+t+\cdots+t^{a-1}$, including $I_0=0$. Multiplication by $I_a$ sums a cyclic interval of $a$ consecutive coefficients. On the augmentation-zero part of $J[G_b]$ let $\Delta^{-1}$ denote the inverse of $\Delta$ with zero augmentation.

For each integer $s\ge1$ choose an augmentation-one integral presentation $P_b=D_bq_b$ of the [actual ordinary orbit quotient](../notes/2026-12-13-global-descent-of-the-classical-orbit-quotients-and-the-exact-local-index-of-the-genuine-eisenstein-reference-lattice.md), compatible at **all** depths as in the [quarter-exponent construction](../notes/2026-12-13-compatible-global-integral-presentations-of-the-original-orbit-quotients-with-a-quarter-exponent-at-every-depth.md). It can be chosen such that for $0\le j\le s$ every coefficient, in every complex embedding of $J$, of each of the rows
$$
           \Delta^{-j}P_b,\qquad \Delta^{-j}(D_b-N_b/n)
$$
is bounded by
$$
        B_{p,b,s}=C_J C^s p^{b/4+1/2+1/(p-1)}(1+b\log p)^2,          \tag{1}
$$
with an absolute $C$ after adjusting the fixed field constant. The inverse rows are global rational group-ring elements. The statement of integrality concerns $D_b,P_b$; the inverse rows can have denominators at $p$.

In particular, for all $r\le s$ and **arbitrary lengths** $a_1,\ldots,a_r$, each coefficient of the integral row $I_{a_1}\cdots I_{a_r}P_b$ has absolute value at most $2^r B_{p,b,s}$. For the denominator the same bound holds after subtracting its constant row of value $(\prod_i a_i)/n$. The choices of the lengths may vary with $p,b$.

## Metric for all the cyclic primitives

Only the metric at each new primitive orbit of the compatible lifting proof changes. At a new layer of order $n$ write $M=J(\zeta_n)$ and $q$ for the primitive value. Replace its archimedean weights by
$$
       \widetilde W_\tau=\max(1,|\tau q|)
                    \max(1,|1-\tau\zeta_n|^{-s}).
$$
Their additional geometric-mean factor is $\le C_0^s$ with a uniform absolute $C_0$. In fact for $1\le k\le n/2$ one has $|1-e^{2\pi i k/n}|\ge4k/n$. The sum of $\log^+(n/(4k))$ over these $k$ is $O(n)$ by comparison with the logarithmic integral. Reflect the other half and divide by $\varphi(n)\ge n/2$; restricting to primitive exponents only decreases the nonnegative sum.

Use precisely the same ideal lattice $(1-\zeta_p)\{z\in\mathcal O_M:qz\in\mathcal O_M\}$ and the same prescribed coset from the previous integral denominator. Its normalized determinant root increases by at most $C_0^s$. The dual sublattice estimate in the quarter-exponent proof applies unchanged: multiplication by $\zeta_n$ is still an isometry; all transposes of a fixed integral basis of $J$ have their same uniform operator bounds. For every $j\le s$ the real and imaginary parts of the top inverse Fourier coefficients with embedding multipliers
$$
             (\tau\zeta_n-1)^{-j},\qquad
                       \tau q\,(\tau\zeta_n-1)^{-j}
$$
have norm at most one by Cauchy–Schwarz in this new metric. The discrete Gaussian estimate there bounds all $O_J((s+1)n)$ functionals simultaneously. Relative to its earlier bound the union step costs at most $O(\sqrt{1+\log(s+1)})$, absorbed in $C^s$. Integrality, invertibility of the rational denominator, augmentation and compatibility use the original coset and are unaffected.

The contribution of lower nontrivial character coordinates to each of these centered rows equals $1/p$ times the corresponding coefficient at the preceding layer, since the same eigenvalue of $\Delta$ is used for each retained character. The centered rows have zero contribution from the trivial character, including at $j=0$. The recursive bound gives (1) for all levels. The construction selects a single system for the fixed $s$; different values of $s$ can require different systems.

For any augmentation-zero $Z$ in the rational group ring one has
$$
         I_{a_1}\cdots I_{a_r}Z
               =\prod_{i=1}^r(t^{a_i}-1)\,\Delta^{-r}Z.
$$
The last product is a signed sum of at most $2^r$ translates. This proves the length-independent interval bounds.

## The exact residue carried by an interval of the first primitive

Let $H_b=\Delta^{-1}P_b$. In the native marking put $\delta_p=Q_p'(0)$ for the actual original quotient. In the chosen completion of $J$,
$$
   -n [t^k]H_b\equiv \delta_p\pmod n
       \quad\text{for every } k.                                      \tag{2}
$$
Indeed $P_{b,k}=H_{b,k-1}-H_{b,k}$ is integral, and multiplying by $k$ and summing gives $\sum kP_{b,k}=-nH_{b,n-1}$ by $\sum H_{b,k}=0$. The first derivatives of $P_b$ and the native series agree modulo $n$: work modulo $\Delta^2$, use the relation $n\Delta=0$, the exact augmentation one for $D_b$ and zero constant for $Q_p$. This is the [genuine orbit-lattice comparison](../notes/2026-12-13-the-whole-original-ordinary-derivative-in-the-integral-orbit-lattice-of-a-second-fixed-classical-weight-one-form.md).

Thus for $r<s$ the rational numbers over $J$ given by the coefficients
$$
             A_{b,k}=[t^k]\ I_{a_1}\cdots I_{a_r}H_b
$$
simultaneously satisfy
$$
   -nA_{b,k}\equiv (a_1\cdots a_r)\delta_p\pmod n,\qquad
       |\iota A_{b,k}|\le 2^rB_{p,b,s}.                               \tag{3}
$$
The congruence follows by summing (2) over the actual intervals with their multiplicities, and the size follows by applying the difference formula to $\Delta^{-r-1}P_b$. All $nA_{b,k}$ are algebraic integers, since the integral differences and zero sum give $nH_b\in\mathcal O_J[G_b]$. At the marked unramified place the exponent of the denominator of $A_{b,k}$ is precisely
$$
       \max\big(0,b-1-v_p((a_1\cdots a_r)\delta_p)\big).
$$
This includes the one-window choice $a=[c]_{n}$ for any prescribed $c\in\mathbf Z_p$. In particular such a cumulative coefficient can retain the complete derivative residue when $c$ is a unit. The archimedean estimate in (3) applies to the rational coefficient before the multiplication by $n$.

## An integral obstruction for universal interval formulas

For $n>1$ and $s\ge2$, let
$$
        W=\sum_\nu \alpha_\nu t^{k_\nu}
                        \prod_{i=1}^{s_\nu} I_{a_{\nu i}}
          \in\mathbf Z[C_n],\qquad s_\nu\le s.
$$
If the coefficients of $W$ read the original first moment on **every** integral augmentation-zero row modulo $n$, then, after reversal of indices if a convolution convention requires it,
$$
                           2^s\sum_\nu|\alpha_\nu|\ge2n.               \tag{4}
$$
Testing all differences of two basis elements makes the condition equivalent to $[t^k]W\equiv k+\mathrm{constant}\bmod n$. On the cycle the second difference of this linear function is zero modulo $n$, including at the wrap. Thus $\Delta^sW$ has all coefficients divisible by $n$. It is nonzero because the kernel of $\Delta^s$ in $\mathbf Q[C_n]$ consists of constant rows, and the given weights are not constant modulo $n$. It has augmentation zero, so its coefficient $\ell^1$ norm is at least $2n$. For each summand $\Delta^s$ produces a translate of a product of $s_\nu$ differences $t^{a_{\nu i}}-1$ and $s-s_\nu$ differences $t-1$. Its $\ell^1$ norm is at most $2^s|\alpha_\nu|$. This proves (4).

The uniform simultaneous cumulative estimates therefore control actual windows and their rational primitives. The universal conversion back to the first moment carries the explicit modulus cost (4). Additional relations specific to the true measured source could affect such a conversion; (4) makes no assertion about representations valid only for that source.
