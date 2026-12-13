# R3053 — The original strict Heegner class has exact content equal to the usual half-length plus the rational localization index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-original-strict-heegner-class-has-exact-content-equal-to-the-usual-half-length-plus-the-rational-localization-index.md)。以下保留全部证明正文。

# The original strict Heegner class has exact content equal to the usual half-length plus the rational localization index

Take the [original characteristic-zero class](../notes/2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md) $Z_{A,p}$ for the rank-two rational curve $A=E_{225}$ at a sufficiently large strong-ray split prime. Choose two rational points $P_1,P_2$ giving a basis up to prime-to-$p$ index and use the integral differential $dx/(2y)$. Put $l_i=\log_A(P_i)$ in the connected local completion and
$$
         e_p=\min_i v_p(l_i)-1,\qquad
         a\mathbf Z_p=(l_1,l_2),\qquad
         R_p^*=(l_2/a)P_1-(l_1/a)P_2 .
$$
Write $Z_{A,p}=c_pR_p^*$ on the original $\bar\pi$-component, including $c_p=0$ on the infinite side. Give an infinite usual primary length $+\infty$. Then
$$
 \boxed{\quad v_p(c_p)=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty].\quad}  \tag{1}
$$
Equivalently, the coefficient ideal of this genuine global class on the **unimproved** vector $(l_2/p)P_1-(l_1/p)P_2$ is the square root of the usual primary order ideal, understood as zero on the infinite side. This assertion determines the ideal and does not choose an algebraic unit for its generator.

In particular every inert prime passing the [preselection test](../notes/2026-12-13-preselecting-one-inert-prime-from-two-original-rational-points-detects-the-exact-order-of-every-genuine-heegner-digit.md) at precision $m$ gives the exact order
$$
              p^{(m-e_p-\frac12\ell\Sha(A/\mathbf Q)[p^\infty])_+}       \tag{2}
$$
for the single weighted global Heegner reduction. The term $e_p$ uses only the two fixed rational points.

## The global evaluation ideal at the infinite-order character

Use the notation of the [integral index factorization](../notes/2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md). Thus $T=s/\gamma-1$, $\gamma=1+p$, $V=g h$, $W=hJ$ and $C_*=\Lambda/J$ is finite. Put $j_0=\ell(C_*/TC_*)$, so that evaluation of $J$ at $s=\gamma$ gives the ideal $p^{j_0}\mathbf Z_p$. At layer $m$ write $n=p^{m-1}$ and $R_m=\mathbf Z_p[s]/(s^n-1)$. The ideal of integral linear functional evaluations on the orbit of $z_{B,m}$ is exactly the image of $W$ in $R_m$.

More explicitly let $f$ be any integral functional on the point lattice. Its evaluation vector has coefficient of $s^j$ equal to $f(s^{-j} z_{B,m})$, by the coefficient-of-identity pairing used to define $W$. Evaluating at $s=\gamma$ modulo $p^m$ gives
$$
            f\left(\sum_{i=0}^{n-1}\gamma^{-i}s^i z_{B,m}\right)
                               \pmod {p^m},
$$
since $\gamma^n\equiv1\bmod p^m$. As $f$ varies the image ideal is therefore the reduction of $h(0)p^{j_0}\mathbf Z_p$. The weighted Kummer specialization identifies vanishing of this point modulo $p^m$ with vanishing of $Z_{A,p}$ modulo $p^m$. As $R_p^*$ is primitive in compact cohomology, taking all $m$ gives
$$
                       v_p(c_p)=v_p h(0)+j_0.                           \tag{3}
$$

## Two copies of the finite correction

Assume now the original primary is finite, so $h(0)\ne0$ by the [global nondivisibility criterion](../notes/2026-12-13-a-purely-global-heegner-divisibility-criterion-and-the-two-localization-factors-in-the-original-selmer-module.md). Write $H_b$ for the finite usual groups of the tame holomorphic companion, $H_\infty$ for their direct limit, $Z=H_\infty^\vee$, $D=Z[p^\infty]$ and $Z_0=Z/D$. By the [isotropic capitulation theorem](../notes/2026-12-13-the-entire-capitulation-group-is-isotropic-and-the-bottom-global-point-detects-simultaneous-vanishing-throughout-the-tower.md), $D\simeq C_*^\vee$. The [full index square](../notes/2026-12-13-the-square-of-the-full-global-heegner-orbit-index-equals-the-entire-usual-coefficient-primary-order-in-every-layer.md) gives characteristic ideal $(h^2)$ on $Z_0$, so $T$ is injective there with cokernel of length $2v_p h(0)$. Hence
$$
                    \ell H_\infty[T]=\ell Z/TZ=2v_p h(0)+j_0;
$$
indeed $\ell(D/TD)=\ell C_*[T]=j_0$. We use the action by precomposition on all duals.

The map $H_b[T]\to H_\infty[T]$ is surjective for all sufficiently large $b$. This follows either from the [single-character control](../notes/2026-12-13-the-entire-infinite-layer-usual-sha-at-inverse-weight-has-the-original-excess-corank-and-bounded-capitulation.md) or directly by exactness of filtered direct limits and finiteness of the target. For all sufficiently large $b$ its kernel has length $j_0$ again. Indeed the kernel on the full groups is $D/w_bD$ by the isotropic capitulation theorem, and $w_b=s^{p^{b-1}}-1$ kills $D$ for large $b$. Thus
$$
                     \ell H_b[T]=2v_p h(0)+2j_0
                                   \quad(b\text{ sufficiently large}).  \tag{4}
$$
In particular discarding capitulation at the outset could lose one copy of the finite correction.

On the other hand the [whole inverse-weight kernel computation](../notes/2026-12-13-the-entire-inverse-weight-kernel-in-usual-sha-and-a-linear-local-divisibility-law-for-every-global-point.md) and its [stable localization formula](../notes/2026-12-13-the-exact-size-of-the-liftable-inverse-weight-subgroup-of-usual-sha-in-every-anticyclotomic-layer.md) give
$$
            \ell H_b[T]=\ell\Sha(A/\mathbf Q)[p^\infty]+2e_p
                                  \quad(b\text{ sufficiently large}).
$$
For the identification of $e_p$, the compact original Selmer group is the point lattice on the finite side. At the connected completion the old split ray gives nonanomalous good reduction. The formal kernel is of prime-to-$p$ index and its integral logarithm is $p\mathbf Z_p$ by the formal isometry over $\mathbf Q_p$. Projection of the rational basis generates the chosen CM component up to prime-to-$p$ index by quadratic restriction and CM conjugation. Its localization therefore has index exponent $\min_i v_p(l_i)-1$.

Comparing with (4) proves (1) by (3). On the infinite side both valuations in (1) are infinite by the original strict-class criterion. The preselected reduction formula now gives (2). Consequently a nonzero reading at depth $m$ with order $p^a$, $a>0$, gives the full finite usual primary length $2(m-a-e_p)$. A zero reading gives the lower bound $2\max(0,m-e_p)$, with no assertion of infinitude at that prime. The argument does not establish positive readings for infinitely many different primes.
