# The complete two-sided Airy variation for a common turning coefficient

Use the increasing signed normal coordinate $x$ on the negative-curvature side and $s_e=2x^{3/2}/3$. Let $n,m>0$ be physical angular frequencies and $A_n(x)=\mathrm{Ai}(-n^{2/3}x)$. On the negative side the comparison fields with unit oscillatory amplitudes are $\sqrt\pi\,n^{1/6}x^{1/4}A_n(x)$. The leading term $U_e(\theta)s_e^{-2/3}$ in the optical scalar potential is therefore the constant normal potential $V_e(\theta)=(3/2)^{2/3}U_e(\theta)$ for the equation in $x$. This note evaluates precisely the summand obtained when the two-sided comparison uses this **same** $V_e$ in the same angle, and the exterior trace at $x=0$ uses the decaying positive cap. A difference of positive/negative normal potentials, angular principal coefficients, and terms of higher normal degree still enter the full physical problem. In particular a one-dimensional radial Langer potential alone does not establish this common-coefficient hypothesis for the full angular operator.

## Unequal frequencies, with the full co-propagating contribution removed

For $m\ne n$,
$$
 \int_{\mathbb R} A_n(x)A_m(x)\,dx
 =\mathrm{Ai}(0)|m^2-n^2|^{-1/3}.
$$
To see the normalization, set $a=n^{2/3}$ and $b=m^{2/3}$, reflect the integration variable, and multiply both $\mathrm{Ai}(a x)$ and $\mathrm{Ai}(b x)$ by $e^{\delta x}$ with $\delta>0$. With $\widehat f(t)=\int e^{-itx}f(x)dx$, the first Fourier transform is $a^{-1}\exp(i(t+i\delta)^3/(3a^3))$. Fourier inversion and conjugation give a Gaussian cutoff times the cubic phase with coefficient $a^{-3}-b^{-3}$. On sending $\delta$ to zero its integral divided by $2\pi$ tends to $\mathrm{Ai}(0)|a^{-3}-b^{-3}|^{-1/3}$. The tail limit is uniform by integration by parts where the cubic phase derivative has size comparable with $t^2$: the Gaussian has total variation at most one on each half-line, and the phase's reciprocal derivative and its total variation on $[T,\infty)$ are $O(T^{-2})$. On the physical side the oscillatory large-negative tail converges by the Airy asymptotic and the two distinct nonzero beats $n\pm m$. The damping gives its ordinary improper value. The two $a,b$ prefactors cancel exactly. This derivation uses the [Airy integral](https://dlmf.nist.gov/9.5), [initial values](https://dlmf.nist.gov/9.2) and [large argument asymptotics](https://dlmf.nist.gov/9.7).

The oscillatory side contributes the co-propagating principal integral
$$
 I_{\rm co}=\frac{(mn)^{-1/6}}{2\pi}\int_0^\infty x^{-1/2}
 \cos\!\left(\frac23(m-n)x^{3/2}\right)dx
 =\mathrm{Ai}(0)\,[2\sqrt{mn}|m-n|]^{-1/3}.
$$
This follows from the cosine Mellin integral at $1/3$, Euler reflection, and $\mathrm{Ai}(0)=1/(3^{2/3}\Gamma(2/3))$. The complete difference is **exactly**
$$
 I_{\rm co}\left[\left(\frac{2\sqrt{mn}}{m+n}\right)^{1/3}-1\right],
 \qquad
 0\le 1-\left(\frac{2\sqrt{mn}}{m+n}\right)^{1/3}\le\frac{(m-n)^2}{24mn}.
$$
Indeed the logarithm of the inverse factor is $\frac16\log[1+(m-n)^2/(4mn)]$. The continuous value of the difference on the diagonal is zero.

For a finite window $[-d_-,d_+]$, $d_\pm>0$, the change to this full-line difference, using the same window on the co-propagating term at $x>0$, is at most
$$
 \frac{(mn)^{-1/6}}{\pi d_+}\left(\frac1{m+n}
 +\frac{3P}{2}\left(\frac1m+\frac1n\right)\right)
 +\frac{(mn)^{-1/6}\exp[-(m+n)2d_-^{3/2}/3]}{4\pi d_-(m+n)},\qquad P=5/36 .
$$
For the oscillatory half set $z=ns_e$. The unit-amplitude function $\sqrt\pi(n^{2/3}x)^{1/4}A_n(x)$ satisfies $Y_{zz}+(1+P/z^2)Y=0$. Its Sonin norm is maximal at infinity, hence $|Y|\le1$. The integral equation from infinity gives $|Y-\sin(z+\pi/4)|\le P/z$. Subtract the two leading products; the remaining opposite-direction beat is integrated once by parts using its derivative $(m+n)\sqrt x$. On the positive cap side the shifted Airy contour gives $|\mathrm{Ai}(y)|\le e^{-2y^{3/2}/3}/(2\sqrt\pi\,y^{1/4})$ for $y>0$ (shift the real Fourier contour by $i\sqrt y$ and take absolute values). This yields the last term. These bounds do not require individual high-frequency Fourier phases to stay away from zero.

## Equal frequencies and the right boundary row

Let $u(y)=\mathrm{Ai}(-y)$ and $v(y)$ be any linear combination of $\mathrm{Ai}(-y)$ and $\mathrm{Bi}(-y)$ in the oscillatory half. Extend its *value* across zero by $v(0)u(y)/u(0)$ on the decaying side. For an equal-frequency pair rescale to $n=1$. The exact primitive
$$ (yu v+u' v')'=uv $$
shows that the oscillatory finite part at the origin is $-u'(0)v'(0)$, after subtracting the co-propagating constant-amplitude integral on that side. Indeed the primitive at $A$ is its leading $\sqrt A$ term plus $O(A^{-1})$, including the mixed $\mathrm{Ai}$–$\mathrm{Bi}$ case. The decaying half contributes $v(0)u'(0)^2/u(0)$. The total residual is $-[u'(0)/u(0)]W(u,v)(0)$ where $W(u,v)=uv'-u'v$. Thus a polar-line test cancels exactly, and for a general test this term is an explicit multiple of the original matching row. This statement is an equal-frequency homogeneous identity; it does not absorb an arbitrary change of the physical boundary relation. With the inward material derivative rather than the Airy argument derivative, $u'(0)=-\mathrm{Ai}'(0)$.

The exact R515 connection in the adopted polar normalization has $R_m=\sin(mS)L_m+\cos(mS)B_m$, where $B_m$ uses the left reference coefficients $\sqrt3(1,-1)$ with the same factor as $(1,1)$ for $L_m$. This follows by applying its real matrix to $(1,1)$. Consequently the nonpolar component carries the **output** factor $\cos(mS)$; its unequal-frequency mixed kernels are evaluated below. The actual cosecant slow/fast ratio and this Airy line differ by the separately controlled R515 $O(j^{-2})$ ratio. Replacing the nonconstant normal potential by the homogeneous germ on a finite interval also requires its own error estimate.

## A physical two-surface price on the common component

After the two $j^{1/2}$ weights, with $n=3j,m=3k$, the matched Ai–Ai contribution uses $(2/3)\pi(nm)^{1/6}$ times the expression above times the Fourier coefficient of $V_e$. Translations or the extra output multiplier $\sin(mS)$ have norm at most one. At $j,k\ge J$ and $|j-k|\le B$ its norm summed over the two ends is bounded by $C_B/J^2$, where
$$
 C_B=\frac{2\pi\,\mathrm{Ai}(0)}{3\cdot24}
 \frac{(3/2)^{2/3}}{6^{1/3}}
 \sum_e\frac{\sup U_e-\inf U_e}{2}
 \left(2\sum_{d=1}^B d^{10/3}\right)^{1/2}.
$$
The constant frequency contributes identically zero. For each end subtract the midpoint of its true range, apply Parseval to the remaining normalized Fourier coefficients, then use Cauchy–Schwarz and the norm of each shifted multiplier. This controls all sidebands in the specified range together. The [directed physical root enclosure](2026-12-07-e68bc6c3-amplitude-turn-wave-coefficient.md) gives the two input ranges. The [exact rational observer](2026-12-07-e68bc6c3-amplitude-matched-airy-variation.py) uses $\Gamma(2/3)\ge 4\sum_{\ell=0}^{49}(-8)^\ell/[\ell!(\ell+2/3)]$, obtained by integrating the odd Taylor lower polynomial on $[0,8]$. It bounds all fractional powers by integer comparisons.

| Maximum angular difference $B$ | Upper $C_B$ |
| --- | ---: |
| 16 | 76.470 |
| 32 | 332.439 |
| 64 | 1468.144 |
| 128 | 6536.864 |

For example the common diagonal-plus-64-sideband component costs less than $.036704$ at $J=200$. The [signed physical chart](2026-12-07-e68bc6c3-amplitude-two-sided-turning-chart.md) identifies this two-dimensional coefficient on both sides in the same trace representation. It is separate from the full normal remainder, finite-window tails, physical line corrections, time-knot contributions, and higher Born terms. [Directed receipt](2026-12-07-e68bc6c3-amplitude-matched-airy-variation-receipt.json)

## The exact mixed kernel at all frequencies

Write $B_m(x)=\mathrm{Bi}(-m^{2/3}x)$ for $x\ge0$ and $B_m(x)=\sqrt3 A_m(x)$ for $x<0$. This is the continuous extension prescribed by the decaying exterior Dirichlet solution. Put $d=m^2/n^2-1$ and let $E_{AA}$ denote the full-line Ai–Ai integral minus its co-propagating principal term as evaluated above. Define $E_{AB}$ analogously, now using the product of the unit sine and cosine waves. For all positive $m,n$,
$$
 E_{AB}
 =\frac{\operatorname{sgn}(n-m)}{\sqrt3} E_{AA}
 +2\sqrt3\,\mathrm{Ai}'(0)^2 n^{-2/3}
 \int_0^1 (1+d t^3)^{-2/3}\,dt .
$$
At $m=n$ the first term is zero and the second agrees with the Wronskian formula, including its sign. For unequal frequencies the preceding finite-window error applies with only the exponential term multiplied by $\sqrt3$. The Sonin and Volterra estimates on the oscillatory side hold for the normalized cosine solution as well.

Here is a direct proof. Set $a=n^{2/3}$ and $b=m^{2/3}$. Distributionally $B_m''+m^2 xB_m=\Delta\delta_0$ with $\Delta=2\sqrt3 b\,\mathrm{Ai}'(0)$. With the same Fourier convention as before,
$$
 \widehat B_m(t)=e^{-it^3/(3m^2)}
 \left[\frac1{\sqrt3 b}+\frac{\Delta}{i m^2}\int_0^t e^{ir^3/(3m^2)}dr\right].
$$
The value at zero follows by integrating the two physical halves. The integrals of $\mathrm{Ai}$ on the positive half-line and $\mathrm{Bi}$ on the negative half-line equal $1/3$ and $0$, respectively. These ordinary oscillatory integrals give a continuous transform near zero because the large-argument Airy phases there have derivative bounded below by a multiple of $\sqrt{|x|}$. [NIST DLMF §9.10(iv)](https://dlmf.nist.gov/9.10.iv)

Multiply the transform by $a^{-1}e^{it^3/(3n^2)}e^{-\epsilon t^2}$ and integrate against $dt/(2\pi)$. On the physical side this is exactly the integral of $B_m(x)$ times
$$
 \exp[-a^3\epsilon x+2a^6\epsilon^3/3]\,
 \mathrm{Ai}(-ax+a^4\epsilon^2),
$$
by translation of the Airy Fourier contour. For fixed $m\ne n$ its limit is the ordinary mixed product integral. Indeed on the oscillatory side both combined phases beyond a sufficiently large cutoff have derivative comparable to $|n\pm m|\sqrt x$, uniformly for $0<\epsilon\le1$. Partial integration of the leading amplitudes, with monotone exponential damping, bounds the tails uniformly by $O(1/x_{\rm cut})$. The Airy asymptotic remainder is uniformly integrable there. On the exterior side Airy exponential decay dominates the factor $e^{a^3\epsilon |x|}$.

In the second integral in $\widehat B_m$, use $r=t v$, $0\le v\le1$. The inner integral with the additional $t$ factor has limit $-i\,\mathrm{Ai}'(0)\operatorname{sgn}(D)|D|^{-2/3}$ with $D=n^{-2}-m^{-2}+v^3/m^2$. Its absolute value after Gaussian damping is at most $C|D|^{-2/3}$ uniformly in $\epsilon$. Rescale by $|D|^{1/3}$ and integrate the unit cubic phase by parts once outside $[-1,1]$, using the total variation of the Gaussian. Each zero inside $[0,1]$ is simple when $d\ne0$, so dominated convergence applies. With $K=\mathrm{Ai}'(0)^2$ the resulting integral is
$$
 \frac1a\left[\frac{\mathrm{Ai}(0)}{\sqrt3}|d|^{-1/3}
 -2\sqrt3 K\int_0^1\operatorname{sgn}(d+v^3)|d+v^3|^{-2/3}dv\right].
$$
Extend the last integral to infinity. Its full value is $|d|^{-1/3}\Gamma(1/3)^2/[3\Gamma(2/3)]$ for $d>0$ and zero for $d<0$. For the latter identity, split at $|d|^{1/3}$ and reciprocate after rescaling. In either case the tail from $1$ to infinity is $\int_0^1(1+d t^3)^{-2/3}dt$. The two gamma initial values give the claimed formula: the singular piece of the full product is $\operatorname{sgn}(n-m)I_{AA}/\sqrt3$, and the co-propagating sine integral is $\operatorname{sgn}(n-m)I_{\rm co}/\sqrt3$ by its Mellin integral. This also gives a derivation that keeps the direction of the test leg.

### Size relative to the matching row

The mixed term carries the complete factor $\cos(mS)$. Write this part of the half-weighted operator as $\operatorname{diag}(2k\cos(3kS))\,T$, with $m=3k,n=3j$. The factorization uses no lower bound on $|\cos(mS)|$. Include all $|k-j|\le B$ and $k,j\ge J$. Put $t=m/n$ and $h=1+B/J$. Convexity on the chord from $1$ to $t^2$ gives
$$
 t^{1/6}\int_0^1[1+(t^2-1)v^3]^{-2/3}dv
 \le (3t^{1/6}+t^{-7/6})/4
 \le M_h:=\max_{t=h,h^{-1}}(3t^{1/6}+t^{-7/6})/4.
$$
Moreover if $l_e\le U_e\le h_e$, its band-limited Fourier norm satisfies
$$
 \sum_{|d|\le B}|\widehat U_e(d)|
 \le (l_e+h_e)/2+\sqrt{1+2B}\,(h_e-l_e)/2.
$$
Indeed $\sum_{d\ne0}|\widehat U_e(d)|^2\le(\widehat U_e(0)-l_e)(h_e-\widehat U_e(0))$ by integrating the product of the two bounding distances. Optimize over the mean and use the positivity of the two physical ranges. Denote the sum of these bounds over the two roots by $W_B$. Applying the exact mixed formula one sideband at a time with its true frequency-dependent multiplier gives
$$
 \|T\|\le\frac{C_B}{2\sqrt3 J^3}
 +\frac{2\pi\sqrt3\,\mathrm{Ai}'(0)^2}{3}
 \left(\frac34\right)^{1/3} W_B M_h\,J^{-4/3}.
$$
At $B=64$ the directed upper values for $J=200,1000,11700$ are respectively $.037043886,.004120447,.000153560$. The estimate applies to the common homogeneous potential and its full mixed kernel on the specified sidebands. The full two-sided face value agrees in the common physical chart linked above. Finite-window errors, the variable part of the potential and repeated interactions still require quantitative estimates.
