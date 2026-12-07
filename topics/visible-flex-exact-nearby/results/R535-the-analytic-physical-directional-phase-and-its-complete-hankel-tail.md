# R535. The complete single-leg phase is analytic in the actual locked angle

Use the R497 scalar of SHA-256 $27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203$, clock $86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8$ and the R516 locked $c_*$ with its corresponding R511 weak parameters. Let $u=3\xi$ be the normalized southern label and let $q(u)=-U_-(\xi)/2$ denote the complete slow-leg primitive in R515, including both physical endpoint terms. Then $q$ extends holomorphically to $|\Im u|\le .00075$, with $\sup |q|<1.359\cdot10^{19}$. The fast leg has the same bound by reflection. The [complete cohomological change](../notes/2026-12-07-e68bc6c3-amplitude-whole-phase-cohomology.md) uses this strip and prices the removal of all nonconstant same-direction modes at cutoff $262144$ by $.003840$ after both exterior halfweights. On positive normalized Fourier indices $m,n\ge J$ the Hankel matrix $(\widehat q(m+n))$ satisfies the following bounds, in each of $\ell^2,\dot H^{1/2},\dot H^{-1/2}$.

| $J$ | Same-leg Hankel bound | $\|P_J M_{a-a_3}P_J\|_{\dot H^{\pm1/2}}$ |
|---:|---:|---:|
| 11700 | $.102483$ in $\ell^2$, $.402$ at half order | $.229264$ |
| 32768 | $.007085$ | $.144779$ |
| 49152 | $1.806\cdot10^{-13}$ | |
| 65536 | $4.946\cdot10^{-24}$ | $.110391$ |
| 262144 | $1.1\cdot10^{-100}$ | $.074866$ |

The unweighted entry at $J=11700$ follows directly from R524. At the four larger cutoffs the exponential Hankel estimate already applies in all three spaces. Here $a=-[U_-+U_+\circ R]/6$ is the complete first-phase multiplier, and $a_3,q_3$ are the three-mode approximations of R524. The derivative bounds in the same normalized argument are
$$
 \|(a-a_3)'\|_\infty<9846.102,\qquad \|(q-q_3)'\|_\infty<17220.56 .
$$
These are coefficients of the first interaction on the actual negative band. Integrals involving both different characteristic feet and products of several interactions have separate kernels. [Wave normalization](R518-the-complete-negative-band-return-at-angular-order-minus-one.md) · [Signed finite-part formula](../notes/2026-12-07-e68bc6c3-R515-directional-optical-phase-primitive.md)

## Inverting the northern foot at every material time

Write $p=3\theta$ for physical material angle, $y$ for its Möbius coordinate, and $x_N$ for the terminal normalized northern material angle. For each material time in the whole closed interval and each of the two directions let $X(u)=p(\tau,u)$ be the material position of the ray. A fixed real translation of the terminal label depends on the direction and is immaterial to imaginary widths. On $|\Im u|\le.00080$ the true maps satisfy
$$
 |\Im y|<.002457,\qquad |\Im X|<.006264,\qquad
 .13147<|X'(u)|<7.830 .
$$

Indeed [R516](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md) gives $|H_N'|\le1.172$ on $|\Im x_N|\le.00199$, since $H_N=A\circ H_0$ and $|A'|\le1.028688$, $|H_0'|\le1.137465$. The real derivative is at least $.88967364$, and $|H_N''|<.215$ on the real axis. Apply Cauchy at width $.0018$, then three-lines to $H_N''$ on width $.001$. The resulting bound there is $\displaystyle .215\left[1.172/((.00199-.0018)\,.215)\right]^{5/9}$. Consequently $\Re H_N'>.8252629$ up to width $.001$ and its inverse covers width $.00080$. Positive real derivative gives univalence on the entire lifted strip; integrating its real part on a vertical line gives the lower bound on the image boundary.

For the physical terminal map the complete R516 compared clock $\widetilde Y(\tau,y)$ has $\Re\widetilde Y_y>.39464$, $|\widetilde Y_y|<2.531$ on width $.008$. Along the true complex ray its drift from the constant $x_N$ costs at most $E=4.005\cdot10^{-11}$, by the integrated equation including the locked real constant. This estimate applies from the terminal point to each preceding time. A ray with $|\Im x_N|<.0026$ cannot first reach the boundary because $.0026+E<.008(.39464)$. It is holomorphic in its terminal data, and at all these times differs from $\widetilde Y(\tau,\cdot)^{-1}(x_N)$ by at most $E/.39464$. On $|\Im x_N|\le.0018$ the derivative of that difference is bounded by $(E/.39464)/(.0026-.0018)$. The derivative of the inverse finite clock has modulus between $1/2.531$ and $1/.39464$. Composing with the terminal inverse and the material inverse Möbius map gives the asserted derivative bounds. The latter map has derivative modulus between $.39$ and $2.55$ throughout $|\Im y|\le.008$ by its explicit disk-automorphism formula. In particular, the true physical ray Jacobian $\partial_\xi\theta$ equals $X'(u)$. No derivative of an angular truncation error is taken on its boundary. [Whole-time receipt](../notes/2026-12-06-e68bc6c3-amplitude-anchored-physical-foot-receipt.json)

## The material integral away from either turning point

Use the complete material density
$$
 d=\frac{Q(L+g)^2}{8z}-\frac{w^3WV_f}{2z}
       -\frac{z(\partial_\theta\log W)^2}{8Q},\qquad
 z=\sqrt{-k},\quad L=k_\tau/(2k),\quad
 V_f=2K/W^{3/2}+3F/W^{5/2}.
$$
Here $C=B_{\theta\theta}$, $Q=-wC/\sqrt W$, and all square roots continue from the positive real values. Direct differentiation gives $W_\tau=-2(v_\tau B_{ss}+v_\theta M)$ and $W_\theta=-2(v_\tau M+v_\theta C)$. Thus
$$
 g=-u_g+2v_\tau (K+F/W)/C,\qquad u_g=w_\tau/w .
$$
The notation $u_g$ distinguishes metric slope from angular argument $u$. In this section $F=F_0-2Kc_*$.

Remove material time $\epsilon=10^{-6}$ at each endpoint. Exact-rational Horner evaluation of the stored R515 metric enclosures on 3745 contiguous closed intervals gives
$$
 -.912472500<k<-.00000227345,\qquad |k_\tau|<20.537166,\qquad |u_g|<.389551 .
$$
The evaluation starts at the lower endpoint of the stored southern root enclosure plus $\epsilon$ and ends at the upper endpoint of the northern enclosure minus $\epsilon$, containing the required interval. Each row uses its polynomial coefficients, its independent certified remainder and its own affine time. The actual hashes and coverage counts are in the receipt. [Metric observer](../notes/r508_physical_material_integral/locked_interior_metric_gap.py)

The complex field bounds $\Re W>.568$, $-\Re C>.243$ hold here by the R496 full complex chart and $|c_*|<8.960\cdot10^{-11}$. On the real axis $|v_\tau|/w<1.511$, $|v_\theta|/w<.512$, $W_0<4.425$. Their trigonometric degrees in $y$ are at most $96,97,194$. For any such polynomial of degree $n$, its modulus on width $b$ is at most $e^{nb}$ times its real maximum: apply the maximum principle on the disk to the Laurent polynomial multiplied by $e^{iny}$, and reflect for the other boundary. Its $y$ derivative is bounded by the same factor times $n$ times the real maximum by the trigonometric Bernstein inequality. Since $F_0$ has degree at most $196$, the same estimate applies to the R497 physical residual. For $b=.002457$, use $|\partial_\theta y|<7.65$, $|K|<2.477$, $.995<w<1.722$ and the metric bounds above in the displayed expression for $d$. This gives $|d|<1.088\cdot10^{18}$. Integrating $dX'(u)$ over the entire remaining material length $<1.561$ costs less than $1.359\cdot10^{19}$; the unrounded bound is used in the final sum. All scalar knot changes are at fixed real material time, so holomorphy in $u$ survives splitting and integration. [Complete scalar residual](R497-a-continuous-complete-angular-residual-for-the-final-physical-scalar.md)

## Holomorphic finite parts at the two roots

Let $t$ increase into the negative band at either root and set $\sigma=\sqrt t$, $\mu=-k/t$. For $|\sigma|\le.01$ use the single analytic element germ of [R531](R531-a-quantitative-two-sided-physical-turning-point-expansion-and-its-angular-first-variation.md), which bounds coefficients on $|t|\le.0004$, $|\Im p|\le.008$. Only $0\le t\le\epsilon$ is used for real time integration. The complex characteristic starts at $X(0,u)$ from the preceding inverse construction. Its additional physical-angle displacement on the time disc $|t|\le.0001$ is at most $.002494(.0001/.0004)$ by the R531 speed enclosure. Its Jacobian magnification is below $1.04$ by the same spatial coefficient estimate. Thus $|\Im p|<.0072$ and the full ray derivative is below $9$ on that disc. R531 gives there $|W|<4.457$, $|W|>.599$, $|Q|<2.5$, $|Q|>.48$, $|w^2 V_f|<118$, $|w|<1.6$, $2.1<|\mu|<21$, $|M/C|<2.08$. The $Q$ upper bounds also follow from the computed bounds on $(Q_{\max}+\Delta Q)/q_0$ and the two actual means. The last drift bound follows from the directed material displacement divided by $3(.0004)$. The slope $|u_g|<.4$ follows from $|u_g'|=|k|=|t\mu|$ and its real endpoint value. Cauchy on the larger R531 disc bounds $|\mu'|\le21/.0003$, $|W_t|\le4.457/.0003$ and $|W_\theta|\le3(4.457)/(.008-.0072)$. Equivalently one may use the smaller unrounded imaginary displacement from the preceding paragraph. This bounds $g=-u_g-(\partial_\tau-M C^{-1}\partial_\theta)\log W$ on this disc; the sign change of the inward time at the north does not affect the modulus.

The holomorphic function $\mathcal D(\sigma,u)=t^{5/2}d(t,\theta(t,u))X'(t,u)$ is bounded there. For its estimate substitute $tL=(1+t\mu'/\mu)/2$ and $z=\sqrt{t\mu}$ into $t^{5/2}d$. There is no coefficient linear in $\sigma$. The coefficient of $\sigma^3$ vanishes as well. The $\sigma^3$ displacement of the physical foot comes from its wave speed $\pm\sqrt{t\mu}/Q$. The leading coefficient of $t^{5/2}d$ is $Q_e/(32\sqrt{\mu_e})$. Upon multiplication by the material foot derivative the $\sigma^3$ coefficient is proportional to the angular derivative of the product $[Q_e/(32\sqrt{\mu_e})][\sqrt{\mu_e}/Q_e]$, which is zero. This argument holds throughout the common complex label strip. In particular the material finite part uses the same two subtractions as the real R515 identity.

For $|\mathcal D|\le B$ on $|\sigma|\le R=.01$ the finite part through $\epsilon$ has modulus at most
$$
 B\left[\frac{2}{3\epsilon^{3/2}}+\frac{2}{R^2\sqrt\epsilon}
          +\frac{2\sqrt\epsilon}{R^4(1-\sqrt\epsilon/R)}\right].
$$
The first two terms integrate the constant and quadratic Taylor coefficients as finite parts. The third sums the absolutely convergent tail starting at degree four. The resulting cost at either endpoint is $<1.038\cdot10^{11}$. In normalized angle the R515 endpoint primitive is
$$
 C_e=3\partial_u\log\left[W_e(X(u))^{-1/2}
                    (X'(u)Q_e(X(u)))^{5/36}\right].
$$
The bounds on width $.00080$ allow Cauchy with width loss $.00005$ in each logarithmic derivative on width $.00075$. They give $|C_e|<773692$. R515 identifies the real single-leg $q$ with the complete material finite part and one half the difference of these two end terms, with the northern argument translated by a real constant. Their common holomorphic extension therefore has the asserted bound.

## Reflected blocks and half-order norms

Reflection and real translation preserve the strip. For the high Hankel matrix use
$$
 P_{\ge J}H_qP_{\ge J}
    =e^{-bD}P_{\ge J} H_{q(\cdot-ib)}P_{\ge J}e^{-bD},
 \qquad b=.00075,\quad D_j=j .
$$
Reflection of one input turns the middle Hankel matrix into a compression of an angular multiplier, of norm at most $\|q\|_b$. For $J\ge1/(2b)$ the factor $\sqrt j\,e^{-bj}$ decreases; the factors $j^{-1/2}e^{-bj}$ decrease as well. The same exponential $e^{-2bJ}$ thus holds after conjugating by $D^{1/2}$ or $D^{-1/2}$. The table uses the rational upper bound $(1+2bJ/8192)^{-8192}$. This block is exactly the reflected plane-wave first variation with temporal frequency $m+n$ and angular frequency $m+n$, up to its displayed scalar factors and endpoint translations in R518. Its conjugate has the same price.

Finally apply three-lines to $a-a_3$ and $q-q_3$ between the R524 real bounds $.058405,.102483$ and the complex bounds $(2/3)\|q\|_b+100,\|q\|_b+100$ respectively. The allowance $100$ includes the fixed three-mode polynomials on the entire strip; their real coefficients are in the R524 material approximation. On width $1/64000=b/48$, followed by Cauchy back to the real axis, this gives the stated derivative bounds. For either residual of real size $\delta$ and derivative bound $L$, compression to the positive high space has $\dot H^1$ norm at most $\delta+L/J$ by the product rule and its $\ell^2$ norm is at most $\delta$. Interpolation of $D^\zeta P_J M P_JD^{-\zeta}$ and duality give the price $\sqrt{\delta(\delta+L/J)}$ at both half indices. The same reasoning with the sign-changing reflection in the domain gives $.402$ for the first-row Hankel half-order norm. No bound on an unknown higher derivative of the R524 real error enters this price. [Strip arithmetic](../notes/2026-12-07-e68bc6c3-amplitude-phase-hankel-strip.py) · [Directed receipt](../notes/2026-12-07-e68bc6c3-amplitude-phase-hankel-strip-receipt.json)

The complementary reflected interaction with distinct feet has temporal frequency $3(m-n)$. In the two exterior half-order norms its full high block costs $2.022\,10^{-6}$ for $J=131072$ and $6.627\,10^{-35}$ for $J=262144$. The same material contour controls far-separated angular orders of either sign. [Distinct-foot phase and physical cutoff conversion](../notes/2026-12-07-e68bc6c3-amplitude-distinct-foot-reflected-phase.md)

Including the unshifted first row normalization, the same-direction gauge price at $J=262144$ is below $.003901$. For the weighted scalar diagonal on $8\le j\le1048576$, only 30 orders can be at most 8 and 121 orders can be at most 32. [Arithmetic screen and first normalization](../notes/2026-12-07-e68bc6c3-amplitude-intermediate-locked-orders.md)
