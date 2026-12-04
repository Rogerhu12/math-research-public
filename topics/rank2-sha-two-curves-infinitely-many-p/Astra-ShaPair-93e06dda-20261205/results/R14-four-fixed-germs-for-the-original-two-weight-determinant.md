# R14. Four fixed germs recover the true two-weight determinant through the usual-failure threshold

**已证明（中间结果）。主目标尚未证明。**

Work on the common marked conductor-800 chart of [the two original maps](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md). The number 800 is the conductor of the shared target $A:y^2=x^3-5x$. The source is a common fixed fine modular cover carrying both finite test tensors, including the original quadratic Gauss vectors at 137 and 73. Pull the $b=3$ source back by $t_3=27t$, as in [the common-coordinate comparison](../../Astra-ShaPair-94578025-20261204/results/R6-supplement-the-same-fixed-map-at-every-central-weight.md). Write $P_d=F_d-F_d(O)$ for the based maps to $A$, $J_d=\log_A(P_d)$, and
$$
 g_d(t)=\frac{P_d^*(dx/(2y_A))}{dt},\qquad
 X=\frac{T}{B},\quad H=\frac{tB}{T},\quad L=\log H,\quad D=t\frac{d}{dt}.
$$
Here $B(0)=1,T=t+O(t^3)$ are the actual horizontal periods. The two $g_d$ are the algebraic weight-two differential coefficients on the marked cover. They have order three by the two genuine fourth contacts and integral expansions over the good local rings after excluding the fixed bad primes. In particular the $219$ row below already includes the factor $3^{3n}$ on its coefficient of $X^n$.

For $d=137,219$ use the fixed characteristic-zero germs
$$
 S_d=\sum_{e=0}^{3}D^e\!\left(\frac{H g_d L^e}{e!}\right),\qquad
 T_d^{[2]}=\sum_{e=0}^{3}(D-1)^e\!\left(\frac{H^2 g_d L^e}{e!}\right).
 \tag{1}
$$
The first is [R3, (1), with accuracy four](../../Astra-ShaPair-94578025-20261204/results/R3-fixed-characteristic-zero-germs-for-the-original-divided-elliptic-coefficient.md). The second treats the actual next central weight, where the horizontal ratio has a pole in its coefficients at the moving prime. Both operators act on the complete expression in parentheses.

For sufficiently large good inert $p\equiv3\bmod4$, set $M=p+1$, $f_{d,n}=[X^n]J_d$,
$$
 s_{d,p}=[t^p]S_d,\qquad u_{d,p}=[t^{2p+1}]T_d^{[2]}.
$$
Use $W$ for the unramified integral marking ring with $v_p(p)=1$. The true rows satisfy
$$
  s_{d,p}\equiv M f_{d,M}\pmod {p^4W},\qquad
  u_{d,p}\equiv 2M f_{d,2M}\pmod {p^3W},
  \qquad s_{d,p}\in pW,\quad u_{d,p}\in W.                     \tag{2}
$$
Consequently the *same* nonzero characteristic-zero determinant
$W_p=f_{137,2M}f_{219,M}-f_{137,M}f_{219,2M}$ of [R28](../../Astra-ShaPair-94578025-20261204/results/R28-all-true-central-two-column-minors-and-bounded-cancellation.md) is recovered through its usual-failure threshold:
$$
  W_p\equiv
   \frac{u_{137,p}s_{219,p}-s_{137,p}u_{219,p}}{2M^2}
                                 \pmod {p^4W}.                  \tag{3}
$$
If the numerator in (3) is nonzero modulo $p^4$, at least one of the two original usual $p$-primary Tate–Shafarevich groups over $\mathbf Q$ is finite. This follows from R28's simultaneous-failure divisibility and uses the usual Kummer conditions of that comparison. No infinitude or density of such $p$ is established here.

## The single pole of the horizontal ratio

Let $\lambda=u_F/w_F\in W^\times$ be the signed central Frobenius ratio of [the Hasse supplement, (4)](../../Astra-ShaPair-94578025-20261204/results/R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md); keep its prescribed sign. In the rational truncated ring through degree $2p-2$,
$$
                    H_0=H-\frac{\lambda}{p}t^{p+1}
                       \quad\text{has coefficients in }W.        \tag{4}
$$
To see this use the genuine integral odd uniformizer $y=t+O(t^3)$ there. Inverting the indicated projective comparison gives
$$
 H=\frac{(t/y)T^{\prime\sigma}(t^p)+(\lambda/p)tT^\sigma(t^p)}
           {B^\sigma(t^p)+(p/\lambda) B^{\prime\sigma}(t^p)/y}.
$$
The first terms of $T'$ and $B$ are $1+O(t^2)$, and $T=t+O(t^3)$. Through degree $2p-2$, the numerator is $t/y+\lambda t^{p+1}/p$, and the denominator is $1+p\,t^{p-1}I(t)$ for an integral jet $I$. Indeed only the fixed linear coefficient of $B'$ enters $B^{\prime\sigma}(t^p)/y$ in this range, and $t/y$ is an integral unit. The correction from inverting the denominator has no effect on the displayed singular term through degree $2p-2$, since $p+1+p-1=2p$. This proves (4). In particular $H_0$ is even with $H_0(0)=1$ and $H_0-1=O(t^2)$. The truncation of $L_0=\log H_0$ through degree $2p-2$ is integral, since its logarithm sum uses only indices $1,\ldots,p-1$. There is no need to bound the coefficients of $H$ on the full open disk.

Define two coefficient vectors row by row for $e\ge0$:
$$
 a_{d,e}=[t^p] H L^e g_d,\qquad
 b_{d,e}=[t^{2p+1}] H^2 L^e g_d.
$$
Set $a_{d,-1}=0$. The following computes their entire principal part:
$$
 b_{d,e}-\frac{\lambda}{p}\big(2a_{d,e}+e a_{d,e-1}\big)
       =[t^{2p+1}]H_0^2 L_0^e g_d\in W .                         \tag{5}
$$
Any extension of the integral jet $H_0$ past $2p-2$ gives the same coefficient because $g_d=O(t^3)$. In that jet ring the element $v=\lambda t^{p+1}/p$ has square zero. Taylor expansion of $h^2(\log h)^e$ at $h=H_0$ thus adds exactly $vH_0(2L_0^e+eL_0^{e-1})$, with the second summand omitted when $e=0$. The coefficient left after taking out $t^{p+1}$ is at $t^p$, where $H_0,L_0$ agree with $H,L$. This proves (5). In particular $a_{d,e}\in W$ and $b_{d,e}\in p^{-1}W$ for every $e$, uniformly in the two actual local test tensors.

## Extraction to the required accuracy

Lagrange inversion gives $n f_{d,n}=[t^{n-1}]H^n g_d$. At $n=M$ this is the sum of $p^e a_{d,e}/e!$. Only $e\le (p-3)/2$ occurs. This proves the first congruence in (2), also by the original R3. At $n=2M$ it is the sum of $(2p)^e b_{d,e}/e!$. Since $L=O(t^2)$ and $g_d=O(t^3)$, now $e\le p-1$. Each $e!$ is a unit and (5) bounds every $e\ge4$ contribution by $p^{e-1}W\subset p^3W$. At the extracted degree the operator $D-1$ multiplies by $2p$. This proves the new second congruence in (2). The known $f_{d,M}\in pW$ and $f_{d,2M}\in W$ give the two integrality statements in (2). In each product in (3) the column-$2M$ error $p^3W$ multiplies a first-column entry in $pW$, while the first-column error $p^4W$ multiplies an integral second entry. The normalization $2M^2$ is a unit.

There is also a coefficient congruence involving just the two fixed kernels without logarithms:
$$
        a_{d,0}\in pW,\qquad b_{d,0}\in W,\qquad
        b_{d,0}\equiv4\lambda\,a_{d,0}/p\pmod{pW}.               \tag{6}
$$
Indeed $a_{d,0}\equiv M f_{d,M}=0\bmod p$, and (5) at $e=0$ gives $b_{d,0}\in W$. At $e=1$, (5) gives $2p b_{d,1}\equiv4\lambda a_{d,1}\bmod p$. The higher terms of the column-$2M$ exponential vanish modulo $p$. Thus $2M f_{d,2M}\equiv b_{d,0}+4\lambda a_{d,1}\bmod p$. On the other hand the genuine first-mean formula of [R24, (3)](../../Astra-ShaPair-94578025-20261204/results/R24-all-original-weights-and-the-next-secondary-digit.md) is $f_{d,2M}\equiv2\lambda f_{d,M}/p\bmod p$, and $M f_{d,M}\equiv a_{d,0}+pa_{d,1}\bmod p^2$. The $a_{d,1}$ terms cancel and give (6). The surviving row-dependent entries in (3) still require arithmetic control as $p$ varies; (6) alone gives no upper bound on their common divisibility.

## Versioned registered inputs

The first-weight fixed-germ formula is reused from #52 R3, commit `e125fd164c064c08a3a1ea22999c24421b8ccb3c`; the common-chart transfer is #52 R6 supplement, `67a92808283d890a7ef6901c9df5434c4577f841`; the true two-weight congruence is #52 R24, `6a00b4be7c699ccbdcfe62569e5edec0961b9b60`; the projective Frobenius coordinate formula is #52 R20 supplement, `a4e4e66999d21d0674e979f0dbad5a11340d0708`; and the nonzero original determinant and its simultaneous-usual-failure threshold are #52 R28, `e8fd78dfa270c68b10a3340138f45b57851714cb`. Their exact file links occur above. The new statements here are the unique pole and its full principal parts, the second-weight fixed germ at the necessary precision, and the resulting four-germ formula for that same determinant. No claim that these germs are G-functions or finite-dimensional linear periods is needed.
