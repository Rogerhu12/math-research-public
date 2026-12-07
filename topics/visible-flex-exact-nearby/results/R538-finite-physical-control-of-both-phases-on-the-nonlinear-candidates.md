# R538 — Finite physical control of both phases on each actual nonlinear candidate

**Status: proved finite parameter statement.** For each of the two R536 candidates, there is a genuine radial metric and scalar field with exactly the physical rotation number
$$
 \alpha=\frac{-1114+3\sqrt3}{1693}
$$
and exactly the material signed finite-part phase $b=7/10$. The controls have finite specified supports and finite parameter bounds. This statement does not assert a zero of the complete Gauss equation, a usable complete angular inverse, or the final closed isometric family.

## 1. The same physical candidates and two finite parameters

Use the R536 scalar quintic $q_m$, angular polynomial $a_m$, and actual smooth broad profile $d$, separately for $m=3,7$. All the original physical parameters are fixed; the additional amplitude, positive-cap and auxiliary parameters are zero. Put
$$
 v_x=v_b+q_m+x d a_m,\qquad
 w_{x,\zeta}=w_b\exp(xd+\zeta e_\delta),\qquad
 e_\delta(t)=\delta^{9/2}\psi(t/\delta),\quad
 t=r_N-\tau,\quad \delta=2^{-48},
$$
where $\psi(y)=\exp(4-1/((y-1)(2-y)))$ on $1<y<2$ and is zero elsewhere. The existence rectangle is
$$
 |x|\le10^{-6},\qquad |\zeta|\le4\,10^7 .
$$
The broad profile vanishes for $t<2^{-16}$. The thin profile is therefore disjoint from it and from both turning circles. In particular the metric, scalar and all their germs at both turning circles are independent of $\zeta$. Both cap Dirichlet inputs are unchanged by either parameter. The original $q_m$ is globally $C^2$ and piecewise quintic; no nonexistent global fourth derivative is used here. Its two root neighborhoods lie inside actual polynomial pieces. [R536](R536-two-nonlinear-physically-locked-trials-with-complete-projected-weak-error-bounds.md) · [Actual root germs](../notes/2026-12-07-e68bc6c3-R536-quintic-turn-germs.md)

The previously evaluated finite broad rectangle gives
$$
 |b(v_x,g_x)-b_*|<13646,\qquad
 .69887212277<b_*<.70084146260 .
$$
This is a bound on finite candidates, including the actual quintic, both finite-part ends, all 7594 middle intervals and the squared curvature-slope term in the smoothed broad shell. Thus
$$
 |b(v_x,g_x)-7/10|<13647
 \quad\text{for every } |x|\le10^{-6}.
$$
The smoothing kernel is the specified normalized copy of $\psi$; an arbitrary positive unit kernel cannot replace it in the squared-slope estimate. [Finite broad proof](../notes/2026-12-07-e68bc6c3-R538-finite-broad-signed-phase.md)

## 2. Exact local Euler formula, valid away from a Gauss zero

Write $q=-k>0$ on the negative band and set
$$
 p=v_\tau,\quad a=v_\theta,\quad
 W=2v-\frac{p^2+a^2}{w^2},\quad
 S=\frac{v_{\tau\tau}-up}{w^2}-1,\quad
 C=\frac{v_{\theta\theta}+up}{w^2}-1,\quad
 M=\frac{v_{\tau\theta}-ua}{w^2}.
$$
Let
$$
 Q=-\frac{wC}{\sqrt W},\quad
 g=-u+\frac{2p(SC-M^2)}{WC},\quad
 \frac{W_\theta}{W}=-\frac{2(pM+aC)}W .
$$
The R529 physical material integrand is
$$
 d=Aq_t^2q^{-5/2}+Bq_tq^{-3/2}+C_0q^{-1/2}+Dq^{1/2},
$$
where
$$
 A=\frac Q{32},\quad B=-\frac{Qg}8,\quad
 C_0=\frac{Qg^2}8-\frac{3w^3(SC-M^2)}{2W^{3/2}},\quad
 D=-\frac w{2\sqrt W}-\frac{(W_\theta/W)^2}{8Q}.
$$
For a further fixed-scalar metric variation $\gamma=\delta\log w$,
$$
 \delta u=-\gamma_t,\quad \delta q=\gamma_{tt},\quad
 \delta W=2(2v-W)\gamma,
$$
and
$$
 \delta S=-2(S+1)\gamma+\frac p{w^2}\gamma_t,\quad
 \delta C=-2(C+1)\gamma-\frac p{w^2}\gamma_t,\quad
 \delta M=-2M\gamma+\frac a{w^2}\gamma_t .
$$
Writing each coefficient variation as $\delta H=H_0\gamma+H_1\gamma_t$, form
$$
\begin{aligned}
 U_0&=A_0q_t^2q^{-5/2}+B_0q_tq^{-3/2}+(C_0)_0q^{-1/2}+D_0q^{1/2},\\
 U_1&=A_1q_t^2q^{-5/2}+B_1q_tq^{-3/2}+(C_0)_1q^{-1/2}+D_1q^{1/2},\\
 U_2&=-\tfrac52 A q_t^2q^{-7/2}-\tfrac32 Bq_tq^{-5/2}
       -\tfrac12 C_0q^{-3/2}+\tfrac12Dq^{-1/2},\\
 U_3&=2Aq_tq^{-5/2}+Bq^{-3/2},\qquad
 E=U_0-\partial_tU_1+\partial_t^2U_2-\partial_t^3U_3 .
\end{aligned}
$$
Since $\gamma$ is compactly supported away from the two roots, every boundary and finite-part subtraction is unchanged. Consequently
$$
 \partial_\zeta b=\frac1{3\pi}\int_\delta^{2\delta}
             \langle E(t,\theta)\rangle\,\delta^{9/2}\psi(t/\delta)\,dt .
$$
These identities hold at every finite $(x,\zeta)$ in the stated rectangle, whether or not the Gauss residual is zero. [R529](R529-two-physical-annuli-prescribe-the-rotation-and-the-complete-signed-phase.md) · [R533 derivation](R533-a-quantitative-thin-physical-metric-column-for-the-second-phase.md)

## 3. A uniform certificate on the entire finite amplitude box

The new calculation actually encloses the larger box $|\zeta|\le10^8$. It uses 32 closed radial intervals covering $0\le t\le2^{-23}$ and 512 closed angular cells, with Fourier derivative enclosures between angle centers. It reuses the immutable actual physical jet input and evaluates both possible R536 quintics by their proved derivative boxes.

For stability at $t=0$, let the Taylor variable be $s=(t_{\rm physical}-t)/t$ and write $\overline q(s)=q(t(1+s))/t$. All derivative jets are normalized by the corresponding power of $t$. On the exact northern cubic metric piece $\overline q$ and $q_t$ are polynomials with no division by a vanishing interval. In terms of the normalized jets, $t^{11/2}E$ is the constant coefficient of the normalized $U_0$, minus coefficient one of normalized $U_1$, plus twice coefficient two of normalized $U_2$, minus six times coefficient three of normalized $U_3$. Their powers of $t$ are respectively $(3,4,5,6)$, $(2,3,4,5)$, $(0,1,2,3)$ and $(0,1)$. For the leading model $q=\kappa t$, $A=Q/32$, the result is exactly $315Q/(256\kappa^{3/2})$.

The actual raw radial derivative bounds added for $q_m$, orders zero through five, are
$$
 (4\,10^{-12},\,4\,10^{-11},\,3.1\,10^{-9},\,.000141,\,1.940,\,10090).
$$
Additional physical angular derivatives cost $21^\ell$ by the Bernstein inequality. The root-piece containment is checked before evaluation. The old extra constant interval $|c|\le8.95940\,10^{-11}$ is retained as an enlargement; it contains the actual zero constant used by the candidates.

For the thin metric, put $\sigma=10^8\delta^{3/2}$. Its added normalized $\overline q$ and $q_t$ coefficients of order $j=0,1,2,3$ are bounded respectively by
$$
 \sigma\,\|\psi^{(j+2)}\|_\infty
       \frac{2^{\max(j-1,0)}}{j!},\qquad
 \sigma\,\|\psi^{(j+3)}\|_\infty\frac{2^j}{j!}.
$$
The $u$ coefficients cost
$10^8\delta^{7/2}\|\psi^{(j+1)}\|_\infty2^j/j!$,
and the zeroth logarithmic radius costs $10^8\delta^{9/2}$.
The full finite radius is evaluated with the exponential, rather than its linearization. These boxes include every actual shell point and every allowed parameter.

The bump derivatives through order six have the directed bounds
$$
 (1,5,40,600,15000,600000,50000000).
$$
They follow from $h=z(1-z)$ and
$$
 P_0=1,\quad P_{n+1}=h^2P_n'+(h'-2nhh')P_n,\quad
 \psi^{(n)}(1+z)=e^{4-1/h}P_n/h^{2n}.
$$
On 2048 closed cells of $0\le z\le1/2$, exact centered polynomial coefficients bound $P_n$. The scalar factor $X^{2n}e^{4-X}$ reaches its maximum at $X=\max(4,2n)$ or the applicable interval endpoint. Reflection covers the other half; all derivatives vanish at the compact-support endpoints. This is a Q160 enclosure, not derivative sampling. [Bump source](../notes/2026-12-07-e68bc6c3-R538-bump-six-derivatives.mjs) · [Bump receipt](../notes/2026-12-07-e68bc6c3-R538-bump-six-derivatives-receipt.json)

The complete native evaluation gives, uniformly throughout the enlarged box,
$$
 .26039978501064<t^{11/2}E<.40500085912587,
$$
$$
 W>1.14932785823,\qquad Q>.73629818099,\qquad q/t>2.27350555822.
$$
Both true turning circles and the negative type are preserved. The moment
$\int_1^2\psi(y)y^{-11/2}\,dy$ lies between
$.01276402591877$ and $.21240129470575$.
For the lower bound integrate only $7/5\le y\le8/5$, where $\psi\ge e^{-1/6}$; the upper bound uses $\psi\le1$.
Monotone positive endpoint multiplication at Q160 therefore gives
$$
 \boxed{.000352660786169504<\partial_\zeta b<.009127292673986084.}
$$
The certificate encloses the actual first derivative at every finite amplitude. [Evaluator](../notes/r508_physical_material_integral/finite_thin_euler.py) · [Whole finite receipt](../notes/2026-12-07-e68bc6c3-R538-finite-thin-euler-receipt.json) · [Directed final arithmetic](../notes/2026-12-07-e68bc6c3-R538-finite-rectangle-postprocess.mjs)

## 4. The physical rotation bracket survives

At fixed $x$, the exact positive-foot variation is obtained by integrating $Q\,dc$ with the complete terminal flux factor. For this fixed-scalar radial perturbation,
$$
 Q\,dc=\frac{\gamma_{tt}}{2\sqrt q}
 +\frac w{\sqrt W}\left(\frac{2M}{C}\gamma
          +\frac{a+Mp/C}{w^2}\gamma_t\right)
 +\sqrt q\left[\left(\frac2C+\frac{2v}W\right)\gamma
          +\frac p{w^2C}\gamma_t\right].
$$
The finite receipt gives $w>1.59$, $|p|<2.098$, $|a|<.168$, $|S|<.041$, $|C|<.925$, $|M|<.171$ and $v<1.75$. Also $-C>.49$ follows from $Q>.736$, $W>1.149$ and $w<1.593$. The logarithmic flux derivative $A_0=uS/C+Fp/(CW)$ has absolute value below one on the shell and the remaining terminal segment. Even the coarser bound $700$ over length $2\delta$ gives a flux factor below $1.001$. The true terminal $Q_N$ is above $.736$. Substitution in the displayed identity gives the enlarged bound
$$
 \sup_\theta |\partial_\zeta f_+(\theta)|<1000\delta^3 .
$$
It holds along the entire finite parameter segment. At $|\zeta|\le4\,10^7$ the resulting positive-foot change is below
$1.793663\,10^{-33}$ physical radians.

R536 bounds the unperturbed positive-foot difference from the original irrationally locked reference by $2.787072\,10^{-9}$ and $4.681640\,10^{-9}$ at $x=0$, and its pointwise $x$ derivative is above $.0064119753$ on the entire broad interval. Hence at $x=\pm10^{-6}$ the two feet strictly bracket the original locked feet, with margin at least $1.73033\,10^{-9}$. The thin change is smaller than this margin. Reflection supplies the negative-foot comparison, so the complete physical return has rotation number strictly below $\alpha$ on the left $x$ face and strictly above $\alpha$ on the right face. The comparison uses an actual irrational return and needs no differentiability of rotation number on an open set.

## 5. A finite two-dimensional zero

On the two $\zeta$ faces, integration of the uniform positive derivative gives a phase gain exceeding
$$
 4\,10^7\cdot .000352660786169504>14106.43144678.
$$
After paying the whole broad offset $13647$, the signed $b-7/10$ margins are greater than $459.43144678$ and have opposite signs.

Both the physical rotation number and this compactly regularized material phase are continuous on the rectangle. The face signs allow the Poincare–Miranda theorem to be applied to
$$
 (x,\zeta)\longmapsto
       \bigl(\rho(x,\zeta)-\alpha,\ b(x,\zeta)-7/10\bigr).
$$
It gives an actual simultaneous zero, separately for $m=3$ and $m=7$. Every such zero in the rectangle satisfies $|\zeta|<38697243$. This is a finite control result on the same physical fields. [Range and margins](../notes/2026-12-07-e68bc6c3-R538-finite-rectangle-receipt.json)

For completeness, the additional thin-shell physical Gauss change at fixed $x$ is tiny in value. The exact coefficients of $\gamma_{tt},\gamma_t,\gamma$ in $\delta F$ are bounded by $.69,.83,2.21$, so $|\Delta F|<8.426\,10^{-28}$. Including the finite variation of $w^2W^{-3/2}$ gives
$|\Delta(w^2F/W^{3/2})|<1.776\,10^{-27}$ and its normalized full-angle $L^2(d\tau\,d\theta/(2\pi))$ norm is below $1.059\,10^{-34}$. These bounds concern only the extra thin change at the same $x$, not the complete Gauss residual.

## 6. Reproduction and remaining use

The successful native run used the unchanged actual input hashes
ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b
and
55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5.
It ran finite_thin_euler.py with --power 48 --amplitude 100000000 --angles 512 --cells 32; its receipt SHA-256 is
4f20a816d7525dbe67ab9f65bc4d6f2b67535803860f8a6e651ac63e0211744a.
The prior two Actions attempts failed in shell lookup and a scalar/Taylor Python interface; neither was a mathematical certificate. The corrected source was evaluated locally. The successful actual pull was 958dbf00e6e057c7249dd326186fb15ff94ee069; both rule blobs were unchanged.

The thin control can create large higher metric derivatives. Equal final $\alpha,b$ and a tiny $C^2$ change do not transfer the old effective weighted high-frequency tail estimate. The transition frequency for width $2^{-48}$ can be extremely large. Complete angular invertibility, finite nonlinear matching and all final geometric thresholds remain separate obligations. The simultaneous moderate-width controls developed in R540 address this quantitative obstacle and are the preferred route for the next full closure.
