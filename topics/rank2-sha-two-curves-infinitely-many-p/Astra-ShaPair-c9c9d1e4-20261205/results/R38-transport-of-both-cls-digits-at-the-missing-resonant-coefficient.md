# R38. Transport of both original CLS digits at the missing resonant coefficient

**Proved intermediate result.** For each $d=137,219$, the missing $k=p-1$ coefficient in [R36](R36-the-complete-original-quadratic-cls-digit-from-taylor-coefficients.md) has a simple $p$-adic pole with a specified nonzero residue. Adding it to the actual lifted coordinate makes the quadratic contribution vanish modulo $\pi$ and transfers the first digit to the cubic contribution. An integral $2$ by $2$ matrix recovers **both** original digits from the two shifted readings. One fixed multiple of the missing coefficient even preserves the original weighted scalar test through both digits with its original weights.

Use the setting of [053b R11](../../Astra-ShaPair-053b0974-20261205/results/R11-period-free-etale-formula-for-original-cls-digits.md), [053b R12](../../Astra-ShaPair-053b0974-20261205/results/R12-centered-gaussian-harmonic-test-for-original-cls-digits.md) and [053b R14](../../Astra-ShaPair-053b0974-20261205/results/R14-common-dyadic-coordinate-for-the-original-gaussian-trace.md). Write $p=\pi\alpha$ with $\pi$ the connected prime and $\alpha=\bar\pi$, $m=p-1$, $A=m^2/2$, $C=m^2(m-3)/6$. Work at a sufficiently large split study prime, in the unramified coefficient integers $\mathcal O$ of R11. Its actual coordinates satisfy
$$
 \mathcal L_a=(\kappa-Y_a/\tau_a)/\pi,\qquad
 \tau_a=\omega(a)\tau_1,\qquad \tau_1^m=\alpha,\qquad
 \Omega\tau_1\equiv\kappa\equiv1\bmod\pi.
$$
Here $\Omega$ is the Igusa period and $\kappa$ is a genuine common scalar. One may take the R14 lift or its globally centered lift, changing $\kappa$ accordingly. With its actual marked functions $g_{j,d}$, set
$$
 Q_s(\mathcal L)=\sum_{a\in\mathbf F_p^\times}\sum_{j=0}^s
  {s\choose j}(-\mathcal L_a)^{s-j}\,g_{j,d}(V_a)/\tau_a^j,\qquad 0\le s\le3.
$$
This is exactly four times the sum on the $\mu_4$ quotient with $J_j$ of R14, including every original dyadic mark. In particular $Q_0=0$ **exactly** by R11 (6). Write $F(\mathcal L)=A Q_2(\mathcal L)+\pi C Q_3(\mathcal L)$. Its reduction modulo $\pi^2$ is the two-digit R14 reading for the chosen lift. An integral change of common lift preserves its vanishing decision by R14. We now allow $c\in\pi^{-1}\mathcal O$ and write $r=\pi c$. The following formulas concern the **actual** lifted $\mathcal L,J_j$, with original integral evaluations before taking the complete sums.

### The lower moment at the required extra precision

The zero-mass and zero-logarithmic-moment identities [053b R6 (5)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md) give
$$
 \frac{Q_1}{\pi}\equiv\frac{Q_2}{2\kappa}
             -\frac{\pi Q_3}{3\kappa^2}\pmod{\pi^2}.                         \tag{1}
$$
To verify the scaling, let $\mu_d$ be its measure restricted to $\mathbf Z_p^\times$, $v(x)=x/\omega(\bar x)$, $\beta=\Omega\tau_1$, and $K=-4\chi/\alpha$, $\chi=(p/d)$. Directly from the *exact* R11 (4) and the binomial theorem,
$$
 \int v(x)^j\,d\mu_d=K\,\beta^j\sum_{s=0}^j {j\choose s}
                           \kappa^{j-s}\pi^s Q_s,\qquad 0\le j\le3.
$$
For $j=0$ both sides are zero. Equivalently, $\int (v/\beta-\kappa)^s\,d\mu_d=K\pi^sQ_s$ through $s=3$. Now $w=(v/\beta-\kappa)/\kappa$ is uniformly in $\pi\mathcal O$. The exact identity $\int\log(1+w)\,d\mu_d=0$ follows from $\int\log_p x\,d\mu_d=0$ and zero mass. In the logarithmic series the terms of degree $j\ge4$ have valuation at least four for these primes, since $j-v_p(j)\ge4$. Using the preceding three moments gives (1). In particular $Q_1\in\pi\mathcal O$ and $Q_1/\pi\equiv Q_2/2\bmod\pi$.

### The singular translation on the full pair

Omitting $\mathcal L$ on the right, the exact binomial translation gives
$$
 Q_2(\mathcal L+c)=Q_2-2cQ_1+c^2Q_0,\qquad
 Q_3(\mathcal L+c)=Q_3-3cQ_2+3c^2Q_1-c^3Q_0 .
$$
No reduction of these potentially nonintegral summands has been taken. Exact $Q_0=0$ and (1) make both $Q_2(\mathcal L+c)$ and $\pi Q_3(\mathcal L+c)$ integral. Inserting (1) after the cancellation gives
$$
 \binom{Q_2(\mathcal L+c)}{\pi Q_3(\mathcal L+c)}
 \equiv
 \underbrace{\begin{pmatrix}
  1-r/\kappa & 2r/(3\kappa^2)\\
  -3r+3r^2/(2\kappa) & 1-r^2/\kappa^2
 \end{pmatrix}}_{M(r,\kappa)}
 \binom{Q_2}{\pi Q_3}\pmod{\pi^2}.                                          \tag{2}
$$
The determinant is $1-r/\kappa+(r/\kappa)^2$. In particular at $r=\kappa$ the matrix is antidiagonal, with upper entry $2/(3\kappa)$ and lower entry $-3\kappa/2$. Each shifted reading gives the complementary unshifted one to the displayed precision.

If $(H,J)=(A,C)M(r,\kappa)$, the same formula yields
$$
 F(\mathcal L+c)\equiv H Q_2+\pi J Q_3\pmod{\pi^2},\qquad
 \frac H A\equiv1+3r-2r^2,\quad
 \frac J C-\frac H A\equiv r(r-7/2)\pmod\pi.                               \tag{3}
$$
In (3) the second and third congruences use $A\equiv1/2$, $C\equiv-2/3$, $\kappa\equiv1$. In particular the **full** shifted first digit has multiplier $1+3r-2r^2$. Just the quadratic first digit would instead have multiplier $1-r$.

### The residue of the missing coefficient

Set $\phi(z)=\log(\sigma_\Lambda(z)/z)$ in the same invariant coordinate as R36 and put $b_m=\partial^m\phi(0)$. Thus for $4\mid k$ its coefficient is $b_k=-(k-1)!G_k(\Lambda)$. We claim
$$
                         p\, b_{p-1}\equiv \alpha\bmod\pi,\qquad
                         \pi b_{p-1}\equiv1\bmod\pi .                         \tag{4}
$$
Here the first assertion means that $p b_{p-1}$ is integral with that residue.

First the formal Laurent series $\zeta_\Lambda(\Omega\log(1+X))$ has integral coefficients. For a fixed $p$ and an arbitrary finite jet, choose positive odd integers $B\to i$ in $\mathbf Z_p$ at the chosen place. Each rational germ $(U([B]Z)-B U(Z))/(-i-B)$ has an integral Laurent series at the formal origin as in R36: it is a unit multiple of the logarithmic derivative of a prime-to-$p$ division function, whose nonzero poles reduce away from the origin. In invariant $z$ its coefficient in exponent $h=-1,3,7,\ldots$ is $(B^h-B)/(-i-B)$ times the corresponding zeta coefficient, and all others vanish. Since $i^h=-i$ these coefficients converge to the zeta coefficients. The fixed finite change to the formal multiplicative parameter does not affect convergence of the finite jet. Integrality therefore passes to its limit.

The coefficients $b_k/(k-1)!$ in $\zeta(z)-1/z=\phi'(z)$ for $4\mid k$, $k<m$, are integral. Indeed in the $X$ chart both zeta and $1/(\Omega\log(1+X))$ are integral below degree $p-2$; the inverse coordinate change through these nonnegative degrees has unit factorial denominators. In degree $p-2$, the coefficient of $1/\log(1+X)$ has $p$-multiple congruent to $-1$: the coefficient of degree $p-1$ in $\log(1+X)/X$ is $1/p$ and all its lower coefficients have $p$-unit denominators. The lower $b_k$ contribute integrally when recomposed to this degree. Thus
$$
 \frac{p b_m}{(p-2)!}\Omega^{p-2}\equiv\Omega^{-1}\bmod\pi.
$$
Wilson gives $(p-2)!\equiv1$ and $\Omega^{-(p-1)}\equiv\tau_1^{p-1}=\alpha$, proving (4).

### Consequences for the canonical completion

The $k=p-1$ term absent from R36 (1) corresponds to the constant power $X^0$ in its polynomial. For the genuine lifted centered coordinate consider its singular shift $c=b_m$.

* In (2) $r\equiv1$ and $\det M\equiv1$. Hence the two **true** shifted readings recover the original pair and its weighted test modulo $\pi^2$ by the integral inverse matrix. The quadratic contribution vanishes modulo $\pi$ at this shift. The cubic contribution alone gives $\pi C Q_3(\mathcal L+b_m)\equiv Q_2\equiv 2F(\mathcal L)\bmod\pi$.
* With the original weights unchanged, $F(\mathcal L+b_m)\equiv2F(\mathcal L)\bmod\pi$. At the next digit the two scalar readings separate an additional term: $J-(C/A)H\equiv5/3\bmod\pi$. If $F(\mathcal L)\equiv0\bmod\pi^2$ this gives $F(\mathcal L+b_m)\equiv(5/3)\pi Q_3\bmod\pi^2$. Such a second digit of the canonically shifted scalar alone does not decide the original test.
* There is a fixed scaled completion preserving the original two-digit scalar even with the same weights. Set $c=7b_m/2$. Then $r\equiv7/2\bmod\pi$, (3) gives $J-(C/A)H\equiv0$, and $H/A\equiv-13\bmod\pi$. At all sufficiently large study primes,
  $$
       F(\mathcal L+7b_m/2)\equiv (H/A)F(\mathcal L)\pmod{\pi^2}
  $$
  with a unit multiplier. The root $7/2$ and the factor $-13$ arise from the actual $A,C$ and the third logarithmic moment.

A congruence for individual coefficients of R36 only modulo $\pi$ cannot be used as an arbitrary characteristic-zero lift before this singular shift. The displayed identities use the original integral lift and the extra precision in (1). The remaining arithmetic input is nonvanishing of the **complete scalar** for infinitely many study primes.
