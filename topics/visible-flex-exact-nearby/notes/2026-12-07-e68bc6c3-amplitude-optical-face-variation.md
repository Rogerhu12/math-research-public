# Radial variation after the explicit singular terms on both locked optical faces

Use the complete signed potential $V(x,z)$ of [R531](../results/R531-a-quantitative-two-sided-physical-turning-point-expansion-and-its-angular-first-variation.md). Here $x$ denotes the signed normal coordinate, $z$ is the physical locked angular label, and the inward optical time on the negative side is $s_e=2x^{3/2}/3$. The following bounds integrate the angular supremum at each time. They apply to every $c_*$ in the R516 enclosure. Define
$$
 T(x,z)=\frac{V(x,z)-V_0(z)-xV_1(z)}{x^2},\qquad V_2(z)=T(0,z).
$$

| End | Full inward interval in $x$ | $\int\|\partial_{s_e}(xT)\|_\infty ds_e$ | $\int\|\partial_{s_e}(x(T-V_2))\|_\infty ds_e$ | $\|x(T-V_2)\|_\infty$ at the outer face |
|---|---:|---:|---:|---:|
| South | $[0,.00000755310]$ | $.780002$ | $.765651$ | $.074651$ |
| North | $[0,.00000918954]$ | $1.183233$ | $.005817$ | $.000460$ |
| North, extended | $[0,.0000183790]$ | $2.416994$ | $.062173$ | $.004069$ |

Only the endpoints in the table are used for the physical conclusions. The longer northern interval lies in the original scalar element toward the negative band. Its analytic extension on the opposite side is an intermediate estimate. The window and exterior terms are additive when the integration is split. The smooth difference $5(s_e^{-2}-\omega^2\csc^2(\omega s_e))/36$ from the chosen cosecant comparison is radial and separate.

## Holomorphy in the signed normal at fixed real locked label

Let $\phi=3z_c$ be normalized curvature angle and $g=h'$. Use the [exact finite warp](2026-12-07-e68bc6c3-amplitude-finite-curvature-warp.md) and its notation $B,P,\delta=2X^{3/2}$. Choose $|X|\le .0002$, $|\phi-\phi_0|\le10^{-6}$ about a real angle and fix the locked label $h(\phi_0)$. On width $.00017/12$ the three-lines theorem between the real axis and width $7(.00017)/8$ gives $|h'''|<2000$ for both ports. The data at either boundary are respectively $334$ and $2(10.756)/(.00017/8)^2$ for this derivative. On the evaluated displacements one consequently has $|h''|<2.2$, $|h'|<1.24$ and $\Re h'>.65$. The normalized even average of $h(\phi\pm\delta)$ differs from $h(\phi)$ by at most $2.2|\delta|^2/2$. This is smaller on the angular disc boundary than the lower bound $10^{-6}(.6564-2.2\,10^{-6}/2)$ for $|h(\phi)-h(\phi_0)|$. Rouché and the positive real part of the derivative give the unique holomorphic angular solution. The averages are even in $\delta$ and thus single-valued in $X$. On this solution $B$ has real part greater than $.65$. On the boundary $|XB^{2/3}|>.00014$. The argument principle applied to $XB^{2/3}-x$ gives one solution counted with multiplicity for $|x|\le .00014$. This gives a single-valued holomorphic inverse there.

On this domain R531 bounds the curvature potential by $2000+21/(.00049-.0002)^2+189(.0002)/(.00028-10^{-6})^2$. For completeness, writing $G_a$ for the even endpoint average of $g$, the identity $B^2-P=(B-G_a)(B+G_a)+((g_+-g_-)/2)^2$ gives $|B^2-P|/|\delta|^2\le 2(1.24)(2000)+2.2^2$. Substitution into the exact warp yields $|V|<6.870\cdot 10^8$ throughout the output disc. With the R531 bounds $|V_0|<100$, $|V_1|<4000$ this implies $|T-V_2|<10^{17}$ there by the maximum principle. Indeed $|V_2|<200000$ follows immediately from the exact second coefficient below. The large complex bound enters only exponentially small tails.

## Real oscillation and the exact second coefficient

At a fixed output argument the displacements in $B,P$ and $\phi$ from their constant-root values all start at $X^3$. The projective correction to $V$ has a term proportional to $X$, followed by terms of order $X^4$. The exact second coefficient is consequently
$$
 V_2(h(\phi)/3)=g(\phi)^{-8/3}V_2^c(\phi).
$$
Here $V_2^c$ is the second signed curvature-normal coefficient. To bound $T-V_2$ on the real range, reuse the R531 finite-warp remainder (all terms from the constant and linear curvature coefficients). In its curvature remainder replace $K_c$ by $K_c-\max|V_2^c|$, using exactly the endpoint maximum formerly added by its integer source. This removes the degree-two term before estimating the rest. For the removed term the inverse angular displacement is at most $\Delta_\phi=2.2|\delta|^2/(2m)$, $m=.65$. Its coefficient on the old angle is $1/(P B^{2/3})$. If $e_p,e_b$ are the rigorous relative errors on $P/g^2,B/g$ from R531, the change of this multiplier from $h'(\phi_0)^{-8/3}$ is at most
$$
 m^{-8/3}\left[\frac{e_p+e_b}{(1-e_p)(1-e_b)}
       +\frac{8(2.2)\Delta_\phi}{3m}\right].
$$
The real derivative of $V_2^c$ is below $10^{11}$. In fact its complex norm on width $.00014$ is below $10^{17}$ by the R531 coefficient estimate on $|X|=.0003$, and its real norm is below $91400$. Three-lines on width $.00001$ followed by Cauchy proves the derivative bound. These calculations give $\|T-V_2\|_\infty<A$ on the symmetric real intervals with $A=9883.438,50.042,221.357$ respectively. For the third interval the old physical polynomial germ is analytically extended on the unused negative-$x$ segment. All deviation bounds there are still valid for this extension.

## Polynomial variation and counter-propagating waves

Write $D$ for a row's width, and use Chebyshev polynomials of $x/D$. The three Bernstein ellipses have parameters $\ell=37,30,15$, with $D(\ell+\ell^{-1})/2<.00014$. The contour integral on $|\zeta|=\ell$ bounds coefficient $j$ of $T-V_2$ by $2\cdot10^{17}\ell^{-j}$. Truncate after $N=9,11,14$. The uniform tail and normalized derivative tail have bounds
$$
 e=\frac{2\cdot10^{17}}{(\ell-1)\ell^N},\qquad
 e'=e\left[\left(N+1+\frac{r}{1-r}\right)^2+
                   \frac{r}{(1-r)^2}\right],\quad r=1/\ell .
$$
The derivative bound uses $\|T_j'\|_{[-1,1]}\le j^2$. The real truncated polynomial has norm at most $A+e$ for every angle. Bernstein's derivative inequality gives $|P_N'(u)|\le N(A+e)/\sqrt{1-u^2}$. After multiplying by $x$ and integrating, its singular factor has integral $D$. The resulting variations of $xT$ and $x(T-V_2)$ are bounded by $D(K+N(A+e)+e'/2)$ and $D(A+N(A+e)+e'/2)$, where $K$ is the appropriate R531 quadratic bound. The smooth increasing change from $x$ to $s_e$ preserves both integrals of angular suprema.

In particular let $N=|D_z|$ on $|3j|\ge3J$. For any bounded angular multiplication $M(s_e)$ the inverse of $B\mapsto NB+BN$ on this subspace has norm at most $1/(6J)$ by the integral $\int_0^\infty e^{-tN}B e^{-tN}dt$. Integration by parts in $e^{iNs_e}M(s_e)e^{iNs_e}$ then costs at most $(\|M(0)\|+\|M(s_d)\|+\int\|M'\|)/(6J)$ for the integrated high-to-high counter-propagating plane-wave kernel, including all differences of angular orders. For the two small faces after the explicit $xV_2$ term the total price is below $.846579/(6J)$. This is a plane-wave first-variation statement. Cosecant envelope corrections, the singular and explicit terms, the central band outside the windows, and repeated scattering retain their respective operators.

[Exact-rational price](2026-12-07-e68bc6c3-amplitude-optical-face-variation.py) · [Numerical receipt](2026-12-07-e68bc6c3-amplitude-optical-face-variation-receipt.json)