# R422. A double-pulse rectangle of positive metrics for the frozen complete mixed primitive

**Proved.** Every $(t,s)\in[0,1]\times[-1,1]$ below has the metric two-jet of the frozen negative [R407](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md) donor at the root, strictly positive interior curvature and a regular pole. Its genuine positive disk carrying that same complete $Q_*$ has classical circular response, meridian length $<1.658139$ and full shape $<7.27$. The [R395](R395-spherical-pole-positive-cap-with-complete-finite-budget.md) geometric argument applies upon a whole physical match. The two weak response constants at angular frequencies two and four are $178,181$ on this entire rectangle. The proposed opposite circular-moment signs on its four faces remain numerical.

## Metric and cofactor

Use inward arclength $y$ starting at the rim, with the R395 initial $a(0),a_y(0)$ from $c_-=2/3-.0000993993685275221$, $H=.32$. Write
$$
\omega=5.3+.8t,\qquad c=.0196+.0377t+.005s .
$$
Let $S$ be the R395 quintic smoothstep, $10x^3-15x^4+6x^5$ on $[0,1]$ continued by $0,1$. With $e=.05$ define $R_0(x)=0$ on $x\le-e$, $R_0(x)=x$ on $x\ge e$, and $R_0(x)=2ez^4(z^2-3z+5/2)$, $z=(x+e)/(2e)$, between them. Its derivative is $S(z)$. Convolve $R_0$ in $x$ and $S$ in its own dimensionless argument with the R395 smooth even probability kernel of support $[-10^{-12},10^{-12}]$. Call the results $R$ and $S_\epsilon$. Define $J(z)=R(\sin z)$ on $-.07\le z\le3.3$ and zero outside; it already vanishes near those endpoints. For $z\ge0$, put $J_0(z)=\sin z$ when $z\le1.6$ and $J(z)$ thereafter; the formulas agree near $1.6$.

With $F(y)=S_\epsilon((y-.005)/.395)$, set
$$
K(y)=.025F(y)+(2/\omega)J_0(\omega y)+A J(\omega(y-c)),\qquad a_{yy}=-Ka .
$$
The delayed pulse vanishes near zero since $\omega c\ge5.3(.0146)>.07$. Thus $K(0)=0$ and $K_y(0)=2$. The profile is constant $.025$ near and beyond $T=.72$. Select $A$ on the branch $v(T)^2+.025a(T)^2=1$, $v(T)=a_y(T)<0$ verified below. Spherical continuation then adds length $\arcsin(\sqrt{.025}\,a(T))/\sqrt{.025}$.

Both $R_0,R$ are the positive-part function convolved with even nonnegative probability densities: the density for $R_0$ is $S'((x+e)/(2e))/(2e)$. Thus $R''\ge0$ and $R-xR'=-\int_{z<x}z\rho(z)\,dz\ge0$. Consequently $J''+J=(1-\sin^2 z)R''(\sin z)+R(\sin z)-\sin z R'(\sin z)\ge0$ on its nonzero branch, and $J_0''+J_0\ge0$ as well. With $b=v/a$, this gives
$$
4K-\Delta_g K/K\le 4K+\omega^2-[.025(F''+\omega^2F)+bK']/K .       \tag{1}
$$
A nonnegative bracket can be dropped, including on the cell containing the simple root. The positive amplitude brackets justify the use of this inequality.

## Closed-cell certificate

The [interval source](../notes/2026-12-06-e68bc6c3-matching-pulse-radial.cpp) covers 192 closed $t$ intervals and 32 closed $s$ intervals, each with 4320 radial cells of width $h=1/6000$ on $[0,.72]$. Floating bisection within $[2.7,3.8]$ only chooses the center of an amplitude bracket of radius $.016$. Each fixed bracket endpoint gives the required strict energy sign. On its entire hull the checker integrates $a,v$ together with $g=\partial_Aa$, $u=\partial_Av$ satisfying $g''=-Kg-K_Aa$, $g(0)=g'(0)=0$. The terminal energy derivative is $2(vu+.025ag)$. Neighboring parameter boxes have overlapping amplitude brackets, so strict positivity of the derivative on their union at a common parameter identifies their roots. This selects one continuous branch.

The Taylor endpoint updates enclose $a+hv+h^2[-Ka]_I/2$ and $v-hK_0a-h^2[K'a+Kv]_I/2$, with subscript $0$ for the left endpoint and $I$ for the full cell. Differentiating these equations gives the updates for $g,u$, with both $K_A,K_A'$ in the remainders. The trial bounds $|v|<2$, $|Ka|<8$, $|u|<9$, $|Kg+K_Aa|<25$ verify their own first-exit rectangles. The code checks $a>0$ and strict $K>0$ on strict cells through $.69$; positivity on the first open cell follows from the sine in its definition, and beyond $.69$ one has $K=.025$. The checks $v(T)<0$ and $a(T)>.4$ give the regular sphere and $L>1.12$. For upper length the Taylor remainder of $\arcsin(z)/z$ after $1+z^2/6+3z^4/40$ is at most $z^6/[7(1-z^2)]$.

The same enclosure on $[0,.21]$ integrates the R399 upper barrier
$$
\tau'=1/(a^2p),\qquad p'=.02+1.07/[a^2(1-2.14\tau)]
       +(v/ap)(a^2K+.237^2/a^2),\qquad \tau(0)=0,\quad p(0)=.20 .
$$
The $4-2y$ lower barrier uses $Q''\ge-1.16$. First exit verifies $0\le p'<30$, $0\le\tau'<5$, $a>1$ and $0<v<1$ on the entire collar. The program integrates the differences of the two radial gains against the rotational integrand $a^2K/\sqrt{1-v^2}$. The lower clock is $<.21/(4-.42)<.059$.

The binary64 elementary interval operations pad each endpoint by $2^{-48}(|x|+1)$. Signs, min/max and clamping to known constant bounds use comparisons. Scalar evaluations of the quintic and the ramp allow $10^{-13}$ and $2\cdot10^{-13}$, respectively: on their nonconstant branches $0\le z\le1$, the absolute monomial sums are bounded by $31$ and $.65$, and the Horner operations fit the indicated margins, including the ramp argument rescaling for $|x|\le.05$. Monotonicity of $S,R_0,R_0'$ allows the endpoint bounds. Convolution enlarges the argument intervals by $2\cdot10^{-12}$; the first and second derivative polynomials of the smoothstep vanish at both endpoints, so their evaluation on the enlarged interval clamped to $[0,1]$ also covers the constant branches. For sine and cosine the midpoint Taylor recurrence through degree 42 with $|z|<5$ costs at most $5^{43}/43!+400\cdot2^{-53}\exp(5)<10^{-11}$ in absolute truncation and rounding; add the input radius using Lipschitz constant one. Square root uses the correctly rounded IEEE operation. Fast math and fused contraction are disabled.

Compile with g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math. For $j=0,\ldots,23$ the six positional arguments are $192,32,6000,8j,8j+8,.016$, substituting the resulting integers. Each shard checks 256 boxes and its noninitial first row also compares to the preceding shard. All 24 native runs succeeded with source SHA-256 **61716a8f9faa54c4e7435f8c92881f19d34950983ec57d7437d96240ebb30e45**. The concatenation of individual stdout lines in increasing shard order has SHA-256 **c9e7384fb9fe43d2c0b71e504792b6366c6402b753b02851eec6b13d5a43b575**. The common outward extrema are
$$
\begin{split}
\sup(4K-\Delta_gK/K)&<52.783402,\quad L<1.658139,\quad
\partial_A(v^2+.025a^2)>.7094864,\\
\tau&<.404495,\quad I_{\rm upper}-I_{\rm rot}>.2207446,\quad
I_{\rm rot}-I_{\rm lower}>.3220190,\\
\sup_{[0,.43]}(v^2+a^2K)&<6.132726,\quad
\inf_{[.18,.43]}K>2.494037,\quad
\max|\Delta A_{\rm centers}|<.002793<2(.016).
\end{split}                                                       \tag{2}
$$

The R395 integer root routine at the same frozen $c_-$ gives true initial radius in $(1.14981193481480,1.14981193481483)$ and slope in $(.56709422814239,.56709422814244)$ as used by the source. Return its two original entries together with the already computed slopeK to obtain the negative curvature derivative endpoints $6673972130160618342300667077833$, $6673972130160618342300667326641$ in $10^{-30}$ units. The positive derivative $2$ therefore differs on the entire seam, which is the use of this comparison in R395's stationary-mark argument.

## Genuine caps and weak transfer

The true $Q_*$ and its signed 384-term comparison belong to the common primitive box $\operatorname{osc}Q\le.217$, $|Q'|\le.237$, $-1.16\le Q''\le1.07$. Both gains in (2) exceed $.217$. R399's comparison bounds the limiting boundary pressure between $.20$ and $4$, with its usual continuously varying values on sufficiently small positive cuts. The boundary trace is $<3.8$ by Gauss and the mixed bound; R367 bounds an interior trace maximum by $\sqrt{52.783402}<7.27$. R399's continuation from the rotational disk, mixed uniqueness, and R413's classical root theorem thus apply to the entire fixed primitive. The root depends continuously on the parameters by smooth metric compactness, uniqueness and uniform R413 collar estimates.

In R414(4),(6) take $I=[.18,.43]$, $k=2.494$, $H=7.27$. By concavity, $a(0)>1.14$ and $L>1.12$, one has $a>1.14(1-.43/1.12)>.70$ up to $.43$. Also $|a_y|\le1$ by concavity and the pole and rim slopes. Thus $B_I<1/.70$, $|b_e|<1/1.14$ on sufficiently small cuts, $I_0<.43/.70^2$ and $W_0<6.133$. Setting $D=7.27^2(2\pi/.25+1/.70)/(2(2.494))$ bounds the normalized frequency-$n$ increment divided by $\operatorname{osc}\delta Q$ by
$$
\frac1{1.14}\left[\frac D{\sqrt 2}+\frac1\pi
\left(\frac1{.70}+\frac1{1.14}+\frac{.43}{.70^2}(n^2+6.133)\right)\right].
$$
Using $3.14159<\pi<3.14160$ and $\sqrt2>1.41421$ gives $<178$ and $<181$ for $n=2,4$, respectively. The R407 $Q_{384}$-to-$Q_*$ oscillation therefore costs $<3.247\cdot10^{-6}$ and $<3.301\cdot10^{-6}$.

## Sampled faces

The [design script](../notes/2026-12-06-e68bc6c3-matching-pulse-design.mjs) with arguments $8,80,220,23$ samples 32 distinct face points, using unsmoothed switch functions and 80 retained indices of the available signed input. Subtracting the approximate donor centers $-.047265905$ and $.00308051$ gave

| Face | Normalized row | Sampled minimum | Sampled maximum |
|---|---|---:|---:|
| $s=-1$ | $d_1$ | $.00045190467$ | $.00058023384$ |
| $s=1$ | $d_1$ | $-.00047010569$ | $-.00033842073$ |
| $t=0$ | $d_2$ | $.00004832358$ | $.00005382312$ |
| $t=1$ | $d_2$ | $-.00005635899$ | $-.00005562136$ |

For example a genuine facewise pressure band $|a_*C[Q_{384}]-P|<.000070$ would cost $<2(.000070)/(\pi a_*)<.0000391$ per normalized cosine; the true-input transfer and the donor enclosure are additional. The trial center coefficients would themselves have to maintain sufficient signed margins on the full faces. The sampled signs do not establish a simultaneous zero of the two genuine moments. Even such a zero would leave the higher circular rows.
