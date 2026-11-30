# R199. Physical lower cutoffs in the full negative scalar receiver

At any genuine insertion radius in $[r_+-1/200,r_*]$, let the scalar before the original $J$ be supported on physical quarter-indices $|j|\ge m$. For $m\ge12$ its full WPL cost per unit $H^{-5/3}$ is at most
\[
 9.446614\left[
 \left(.441(.16168571)(.953456)e^{-m/8}\frac{\Lambda_m^{5/3}}{4m}\right)^2+
 \frac15\left(.953456\frac{\Lambda_m}{4m}\right)^2
 \right]^{1/2},\qquad \Lambda_m=\sqrt{1+16m^2}.
\]
This controls the same complete waist after true $J$, both coupled negative rows, ordinary strict transfer and waist angle change. Duhamel gives the respective bound for ordinary radial integrals. The independent even mean evolves under that full homogeneous propagator. An independently forced mean has its own input fee.

Use the real M.11 Neumann estimate and the physical quarter-index convention at width $1/32$ proved in [R187](R187-unrestricted-pre-J-negative-physical-receiver.md). Write $\mathcal C=\eta^{-1}IL$, with $I$ the projected angular primitive. On each of the original complete rows its majorant obeys $c<.16168571$ and $\eta_{\rm inv}/(1-c)<.953456$. Every even positive diagonal weight with log-Lipschitz constant $1/8$ in the quarter-index preserves each full Wiener multiplication estimate in M.11. The parity projection, primitive, the two multipliers surrounding the interior primitive, and their order are all retained.

For the low output use $W_j=e^{-|j|/8}$. The direct $\eta^{-1}Ig$ has no physical modes $1\le |j|\le11$ because $\eta$ is radial. Apply the complete weighted Neumann estimate to the remaining $-(1+\mathcal C)^{-1}\mathcal C\eta^{-1}Ig$. On $1\le n\le11$, $\Lambda_n^{-2/3}e^{n/8}<.441$. Indeed the log derivative $1/8-32n/[3(1+16n^2)]$ is increasing there, so the maximum is at $1$ or $11$. On $n\ge m$, the log derivative of $e^{-n/8}\Lambda_n^{5/3}/(4n)$ is at most $-1/8+2/(3n)<0$. The low $H^{-2/3}$ norm of the true $Jg$ is thus bounded by the first coefficient inside the square above. The zero mode of the scalar and its odd primitive is excluded by the original projection and parity.

For the high output choose the flattened weight $D_j=(1+16\max(6,|j|)^2)^{-1/3}$. Its log-Lipschitz constant is at most $2/(3\cdot6)<1/8$. On the entire high output $|j|\ge12$ it is the exact original $H^{-2/3}$ weight. Apply the same original weighted estimate to $(1+\mathcal C)^{-1}\eta^{-1}Ig$ on the full circle. Since the scalar input is supported on $|j|\ge m$, the ratio of its weighted primitive to $H^{-5/3}$ is at most $\Lambda_m/(4m)$. This proves the second coefficient before division by $\sqrt5$.

The [R182](R182-high-physical-scalar-negative-turning-receiver.md) proof bounds the whole physical WPL by $9.446614\|\kappa^{-1/2}u\|_{H^{-2/3}}$ for a pure odd input $u$. Its $\kappa$ is at least one everywhere and equals five for $|j|\ge12$. Take $u=Jg$ before propagation. The low and high summands of this one incoming diagonal norm have disjoint physical Fourier support. This yields the displayed sum of squares before the common evolution.

Some strict upper values are

| Physical $m$ | Full WPL | Physical $m$ | Full WPL |
|---:|---:|---:|---:|
| 12 | 4.451603 | 16 | 4.261881 |
| 20 | 4.145568 | 24 | 4.083652 |
| 28 | 4.053313 | 32 | 4.039211 |
| 36 | 4.032887 | 40 | 4.030121 |
| 48 | 4.028426 | 64 | 4.028063 |
| 96 | 4.028037 | 128 | 4.028031 |
| 896 | 4.028023 | | |

All table comparisons admit the following rational test. For the two upper exponentials defining $.441$, sum the first 40 terms of $\exp(x)$ and bound the tail by $x^{40}/40!/(1-x/41)$, then cube. To check a table row put $B=1+16m^2$, replace $B^{5/6}/(4m)$ by the least multiple of $10^{-6}$ whose sixth power times $(4m)^6$ exceeds $B^5$. Replace $e^{-m/8}$ by the reciprocal of $\sum_{\ell=0}^{40}(m/8)^\ell/\ell!$, increasing the left side. Compare the resulting squared expression with the square of the claimed rational upper. This is a support assumption at the scalar insertion in the old original physical angle. A natural index or a projection taken after propagation does not supply that assumption.
