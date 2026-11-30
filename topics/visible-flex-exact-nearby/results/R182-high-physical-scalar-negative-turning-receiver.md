# R182. The true negative turning-layer receiver for high physical scalar insertions

**Proved on the selected member.** At any genuine insertion in $[c,r_*]$, $c=r_+-1/200$, keep the entire ordered negative Cauchy evolution, true strict transfer and WPL read. For a pure odd physical input $(u,0)$ supported on quarter-indices $|j|\ge12$ the full WPL output costs $<4.224655\|u\|_{H^{-2/3}}$. For the original pre-$J$ scalar $g$ supported on **physical** $|j|\ge896$, the true full WPL output of $(Jg,0)$ costs $<4.028027\|g\|_{H^{-5/3}}$. These bounds apply also to its projected output by contraction and to radial source integrals by Duhamel. They do not rely on frequency support being preserved under either $J$ or propagation. A natural label alone does not imply the stated physical support.

## A frequency-dependent floor in the signed turning energy

Use the complete original real [energy and its two Sobolev windows](R133-supplement-full-real-large-root-Cauchy-two-source-windows.md) and the actual [short-window signed damping and physical read](R150-finite-actual-negative-root-signed-damping-and-physical-waist.md). Write $\rho=r_*-r$, $\Lambda=\sqrt{1+16j^2}$, $x=\rho\Lambda^{2/3}$, $q^2=-K$. The complete measured short-window inequalities are $K_r>59.1035$, $q^2/\rho>54.7787$, $q^2<.465672$ and $|\eta|\le1.3$. In the two-row multiplier $Z_s=\Lambda^s{\rm diag}(\theta/w,\theta)h$ set
$$
 k(\Lambda)=\max(1,\min(5,(\Lambda/\sqrt{17})^{2/3})),\qquad
 w^2=q^2+k\Lambda^{-2/3}e^{-x},\qquad
 \theta=\exp[-.196(1-e^{-2x})].
$$
Since $54.7787x+ke^{-x}\ge k$, $w\ge\sqrt k\,\Lambda^{-1/3}$ everywhere, including at arbitrary nonzero insertion radius. The $j=0$ multiplier has $k=1$. At every nonzero physical mode $k\Lambda^{-2/3}\le17^{-1/3}$. Thus the complete $w\le\sqrt{1+q^2}$ bound is unchanged and on the odd output $w<.924437$. At $|j|\ge12$, $1+16j^2\ge125\cdot17$, hence $k=5$.

The skew-adjoint principal term of E.5 is unchanged with this genuine radial Fourier multiplier. The remaining triangular term has magnitude at most $1.3k\Lambda^{1/3}e^{-x}/w$; the first real diagonal has $-T$, $T=(K_r-ke^{-x})/(2w^2)>0$. On the two components $U,V$,
$$
 -T|U|^2+1.3k\Lambda^{1/3}e^{-x}|UV|/w
 \le \frac{1.3^2 k^2}{2(K_r-k)}\Lambda^{2/3}e^{-2x}|V|^2
 <.392\Lambda^{2/3}e^{-2x}|V|^2.
$$
The strictly sufficient negative scalar $\theta_\rho/\theta=-.392\Lambda^{2/3}e^{-2x}$ is present on both rows. No supremum over frequency is integrated at $\rho=0$.

The old full variable-coefficient commutator, ordered primitive and mean-rank estimates retain their actual constants. To check this, away from its two harmless breakpoints $0\le d\log k/d\log\Lambda\le2/3$. The negative slope of $\log w$ lies in $[0,1/3]$ because its numerator is the floor times $\{(2/3)(1+x)-d\log k/d\log\Lambda\}$ and $q^2\Lambda^{2/3}\ge54.7787x\ge kxe^{-x}$. The Lipschitz comparison across the two breakpoints gives the same two-frequency ratios. The negative slope of $\log\theta$ has magnitude at most $2(.196)/(3e)<1/3$. Thus $\theta/w$ and $\theta$ have the required slopes $[-1/3,1/3]$, and after $\Lambda^{-1}$ the required slopes are $[-4/3,-2/3]$. All separate inverse uses have $\theta^{-1}\le e^{.196}<4$. The complete E.7--10 estimate and its weak exponential $2.258318$ on the actual original row union apply. This argument is on the full physical system, including the freely evolving even mean.

For a pure odd input $u$ its incoming $Z_{-1}$ norm is bounded by $\|k^{-1/2}u\|_{H^{-2/3}}$. At the strict cut the whole $(Y,Z)$ read of the original [SP flow](R133-supplement-complete-primitive-and-mean-strict-propagation-to-the-waist.md) costs at most $e^{.196}(\sqrt{17}/4)(.924437)$ times the outgoing weak energy norm. Indeed the odd primitive costs $\sqrt{17}/4$ after $\Lambda^{-1}$ and is multiplied by $w$, whereas the even primitive and its independent mean use $q(c)<\sqrt{.465672}<.924437$. The [original strict signed WPL receiver](R149-supplement-true-strict-cut-and-two-physical-output-windows.md) continues with factor $.719(1.041)(3.24)(1.488)$. Consequently the complete result for any pure odd input is bounded by
$$
 C\|k^{-1/2}u\|_{H^{-2/3}},\qquad
 C=.719(1.041)(3.24)(1.488)e^{.196}(\sqrt{17}/4)(.924437)(2.258318)
 <9.446614,\quad C/\sqrt5<4.224655 .
$$
The same inequalities cover the unpushed old-circle $bIh_1$ since averaging the two original characteristic primitives costs $1/\sqrt2<.719$. The original $7.83$ mixed-root receiver remains available on the low part. The transfer from arbitrary $H^{-5/6}$ odd data would be a different gain.

## The ordered old-circle $J$ really can transfer between frequencies

Use the exact [complete moving scalarization, N.4 and N.11](R133-supplement-complete-moving-root-scalarization.md) with
$L=P(M_\ell-2b M_{v_\phi}I M_u)P$, $\mathcal C=\eta^{-1} I L$ and $J=(1+\mathcal C)^{-1}\eta^{-1}I$ on the full nonmean parity space. The original [piecewise full root receipt](R133-supplement-actual-piecewise-root-radius-one-over-fifty-and-full-seams.md) at width $1/32$ gives $c_J<.161685709592$, $\|J\|_{\rm strip}<.238363996387$ by the [full absolute multiplication proof M.11](R133-supplement-piecewise-real-root-fold-and-closed-forced-Airy-transport.md), and $\|J\|_{H^{-5/3}\to H^{-2/3}}<1.978737$.

For diagonal weights $W_j=e^{-|j|/32}$ every multiplication in that proof obeys the same norm bound as its original absolute Wiener coefficient sum since $W_j/W_k\le e^{|j-k|/32}$. The old positive strip weights on physical frequencies $4j$ dominate these quarter-index weights. The projections and the ordered primitive are diagonal. Hence the very same termwise Neumann proof gives $\|W JW^{-1}\|_{2\to2}<.238364$; this is conjugation of the complete actual inverse, first on finite inputs, followed by extension. For $g$ supported on physical $|j|\ge896$ it gives the actual low leakage
$$
 \|P_{1:31}Jg\|_{H^{-2/3}}
 \le .238364 e^{31/32}
      \sup_{n\ge896}e^{-n/32}(1+16n^2)^{5/6}\|g\|_{H^{-5/3}}
 <3.645\,10^{-7}\|g\|_{H^{-5/3}} .
$$
The supremum is at 896 since its logarithmic derivative is at most $-1/32+5/(3n)<0$. The displayed exponential comparisons follow, for example, by scaling arguments by 128, retaining 29 positive exponential terms with a geometric tail, and squaring seven times.

For the complementary outputs pay the full one-derivative gain directly on the same old circle. Write $d_j=(1+16\max(32,|j|)^2)^{-1/3}$ and let $D$ be its full diagonal multiplier. The even continuation of $\log d_j$ from $\mathbb Z$ is globally Lipschitz with constant $2/(3\cdot32)<1/32$, by its derivative outside the flat region and continuity at both breaks. Every multiplication in M.11 therefore has its old absolute Wiener estimate on the space with norm $\|Dh\|_2$, including both factors separated by $I$ in $M_{v_\phi}IM_u$. The full primitive bound remains $1/4$ and the projection retains norm one. In particular $\|D\mathcal C D^{-1}\|\le c_J$ and the Neumann geometric estimate gives $\|(1+\mathcal C)^{-1}\|_{D\to D}\le1/(1-c_J)$. On the original complete rows the saved directed M.11 majorant $\eta_{\rm inv}/(1-c_J)<.953455985547$ is the reported $\partial_\phi J$ bound. This step uses its actual majorant formula and the full source norms. On $|j|\ge32$ the flattened norm is exactly the old $H^{-2/3}$ norm. For high $g$ it follows that
$$
 \|P_{|j|\ge32}Jg\|_{H^{-2/3}}
 \le \frac{\eta_{\rm inv}}{1-c_J}\|DIg\|_2
 \le .953456\,\sqrt{1+(4\cdot896)^{-2}}\,\|g\|_{H^{-5/3}}
 <.953456038\|g\|_{H^{-5/3}} .
$$
Both conjugations and the inverse identity hold first on trigonometric polynomial inputs by the complete absolute Neumann series, then on the high-supported negative Sobolev space by density. The split is on the actual $Jg$ before negative propagation. Apply the old $7.83$ fee to $1\le|j|\le31$ and the new $4.224655$ to $|j|\ge32$. Their full sum is at most
$$
 (7.83\cdot3.645\,10^{-7}+4.224655\cdot.953456038)\|g\|_{H^{-5/3}}
 <4.028027\|g\|_{H^{-5/3}} .
$$
For an independently enclosed remainder without the physical support restriction take the available full $15.50$ fee. A central Laurent list for natural $j\ge1024$ with physical exponents $\pm j+h$, $|h|\le128$, has the required support. Its remaining Laurent tail, variable incoming normalization, every independent right-hand summand and their Schur aggregation must be retained in an actual band budget. This proof alone gives no bound on a complete natural band.
