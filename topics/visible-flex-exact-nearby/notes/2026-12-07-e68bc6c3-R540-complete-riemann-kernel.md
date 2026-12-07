# The complete retarded kernel on the two moderate physical media

For either selected R540 medium let $z=\sqrt{-k}$ in the negative band and $Y=f y$, $f^2=z/(wW)$, in the true double characteristic coordinates $(s,x)$ of R518. Normalize the retarded kernel by integration in ordinary $dt\,dx'$ in those coordinates. Its value at any two interior points obeys
\[
 \sqrt{z(s,x)z(t,x')}\,|G(s,x;t,x')| < 9\,306\,906 .
\]
One can take the indicated bound almost everywhere and on both one-sided traces at a characteristic front. It includes the angular zero mode and arbitrarily many scattering interactions at all angular orders. The cost stays finite at a material spline knot. The bound makes no use of an exponential in the Liouville potential or a bound on a third material derivative. Numerical control of the nonconstant optical potential, the normalization of the actual labels, and the inverse of the two-ended return still enter any frequency cutoff.

## Physical impulse response

Use ordinary material angle on the universal cover. Put $A=-B_{22}/W^{3/2}$, $C=B_{22}$, $M=B_{12}$, $X=B_{11}$, $p_v=v_\tau$, $a_v=v_\theta$, $c_0=-M/C$, $Q=AwW$ and $D_0=\partial_\tau+c_0\partial_\theta$. The conformal zeroth-order density of the self-adjoint central equation is $V=(-2z^2+3w^2F/W)/W^{3/2}$. Write $Z=f^2$ and $b=z/Q$, so that $A b=Z$. For a displacement $y$ and physical momentum $p=A D_0 y$, the unforced central equations are
\[
 (D_0 y)=p/A,\qquad p_\tau+\partial_\theta(c_0 p-bZ y_\theta)=-Vy .
\]
Set $T_\pm=(p\pm Z y_\theta)/f$. In divergence form their transports have speeds $c_\mp=c_0\mp b$. With $g_1=-u-D_0\log W$ and $g_\pm=(\log z)'+g_1\pm b\,\partial_\theta\log Z$, direct differentiation gives
\[
 \partial_\tau T_++\partial_\theta(c_- T_+)=-g_+T_-/2-Vy/f,\quad
 \partial_\tau T_-+\partial_\theta(c_+ T_-)=-g_-T_+/2-Vy/f .
\]
The vanishing diagonal terms use the derivative of $1/f$ in each transport equation. Let $h=uX/C+Fp_v/(CW)$ and let $H$ be the integral of $h$ from the current point to the north turn along the common drift. Thus $D_0H=-h$. Equation (3) of R498 gives $\partial_\tau Q+\partial_\theta(c_0Q)=hQ$, and the common drift density $A$ has logarithmic material rate $g_1+h$.

The full radial and angular boxes in R505 bound each integral of $h$ from an arbitrary intermediate time to the north by $-.385036<H<.015657$. Its proof integrates an all-angle upper and lower endpoint in each time box and therefore applies to the common drift as well as either true leg. The selected R540 first- and second-jet differences lie inside its $10^{-5}$ scalar and metric budgets, both roots remain fixed, and the support of the new curvature changes is strictly between those roots. These are precisely the coefficient and integration-window hypotheses used for that interval of $H$.

Use $\ell=2.74$ and introduce the signed third density $T_0=2\ell z A e^H y/f$. Its common-drift divergence equals
\[
 [(\log z)'/2+g_1/2]T_0+\ell z e^H(T_++T_-).
\]
For $M_1=\sum_{i=0,+,-}\int_{\mathbb R}|T_i|\,d\theta$, integrating the three real transport inequalities and applying the absolute *column* sums of their off-diagonal terms gives
\[
 M'_1\le[\tfrac12|(\log z)'|+L(\tau)]M_1.
\]
A sufficient nonnegative $L$ is
\[
 \tfrac12\sup|g_1|+\tfrac12\sup b|(\log W)_\theta|
 +z\max\{\ell e^{.015657},2e^{.385036}/(\ell\, .387)\}
 +\frac{3(2.969)e^{.385036}}{\ell\, .387\, .63}\frac{\sup|F|}{z}.
\]
There is no factor from the derivative of a characteristic speed in these $L^1$ estimates, since each transport is in divergence form. For compactly supported measure initial data the same bound follows by smoothing the initial impulse, integrating the inequalities on compact interior time intervals, and taking the distributional limit. The characteristic transports are angularly smooth on each fixed material time piece; across their finitely many seams the densities have their usual weak traces. The third density is used to bound the source; the displacement itself has compact support on the cover by finite propagation speed.

A unit optical point impulse at $(t,x')$ has physical momentum jump $f(t,x')\delta_{\theta'}$ across its material time and zero displacement jump. Indeed the weak density of the physical equation equals $f$ times the optical wave density under change of variables, with the time-orientation signs taken consistently. The initial $M_1$ is $2$. At every later section $y_\theta=(T_+-T_-)/(2f)$. On the cover a compactly supported real function of bounded variation has supremum at most one half its variation. Thus $|Y|\le M_1(\sup f/\inf f)/4$. The same estimate holds for the real impulse kernel. The optically normalized circumference is $L_x=2\pi/3$ and $2S=-(2\pi/3)\alpha<L_x$. The characteristic interval in the cover between two interior optical times has width at most $2S$, so periodization contributes at most one causal lift at any given pair of points.

## Directed numbers

The R540 transfer of the R500 energy gives $w>.995$, $W>.63$, $-C>.387$, $|M|<1.143$, $|p_v|<3.64$, $\int z<.663$, $\int z^2<.3461$. Also $\sqrt{p_v^2+a_v^2}/w<2.106$ by the R500 scalar gradient bound and the R540 first-jet transfer. R505 gives $W<4.42428$. The exact endpoint radii in R498 give $\int u=\log(w_N/w_S)<.464$; $u$ stays positive, including on the new compact supports. The new true absolute residual is at most $.00020518$ on a set of time length $<.018$ with $\int z^{-1}<.396$ and at most $2.1\,10^{-8}$ outside it, where $\int z^{-1}<5.141$. These conservative bounds use the *pointwise* real energy transfer, independently of the smaller integrated material loads of R540.

To evaluate $L$ use the two scalar identities
\[
 D_0\log W=2p_v(-z^2+w^2F/W)/(w^2(-C)),\qquad
 b|(\log W)_\theta|=2z\,|a_v-c_0p_v|/(w\sqrt W).
\]
They yield $\int|g_1|_{\infty}<4.249896$, $\int\sup b|(\log W)_\theta|<10.970688$, and $\int L<9.457173$. For the factor involving $\log z$, the adverse variation of $\log z$ is below $2.932$ on the south and $4.030$ on the north. This is half the corresponding R500 logarithmic curvature variation including the extra $.035346$ on the R540 northern pulses. Let $z_*<.395$ be the common switch value, and $z_{\max}<3.10$. For two times on the south, $\sqrt{z_tz_s}\exp(\int|(\log z)'|/2)\le z_{\max}e^{2.932}$, and for two on the north it is at most $z_{\max}e^{4.030}$. For a crossing pair it is at most $z_*e^{2.932+4.030}$. The maximum is below $417.019$. Finally $\sup f/\inf f\le\sqrt{1.723(4.42428)/(.995\cdot .63)}$ on any one section. Keeping the directed factors before rounding yields the stated kernel constant.

[Q160 calculation](2026-12-07-e68bc6c3-R540-complete-riemann-kernel.mjs) · [Numerical receipt](2026-12-07-e68bc6c3-R540-complete-riemann-kernel-receipt.json) · [Moderate-shell transfer with true curvature variation](2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer.md) · [Signed full suffix integral](../results/R505-a-uniform-one-foot-twist-and-robust-physical-phase-shooting.md) · [Geometric first-jet budgets](2026-12-07-e68bc6c3-R540-remaining-geometric-neighborhood.md)

## The reference kernel and all intermediate returns

In ordinary spatial measure the exact retarded reference for $\partial_s^2-\partial_x^2+(5/36)\omega^2\csc^2(\omega s)$ on the cover is
\[
 G_0=\tfrac12 {\bf1}_{|x-x'|<s-t}\,P_{-1/6}(Z_0),\qquad
 Z_0=\frac{\cos(\omega(x-x'))-\cos(\omega s)\cos(\omega t)}
 {\sin(\omega s)\sin(\omega t)},\quad 0<t<s<S .
\]
Inside the cone $Z_0\ge1$. Direct differentiation gives $(\partial_s Z_0)^2-(\partial_x Z_0)^2=\omega^2(Z_0^2-1)/\sin^2(\omega s)$ and $(\partial_s^2-\partial_x^2)Z_0=2\omega^2 Z_0/\sin^2(\omega s)$. The Legendre equation therefore gives the wave equation in the open cone. Its trace equals $1/2$ on both null boundaries, where $Z_0=1$, giving the required distributional point source. For $a=1/6$, the Euler beta integral represents $P_{-a}(Z_0)$ as the probability average of $(1+t'(Z_0-1)/2)^{-a}$ on $(0,1)$ with density proportional to $t'^{-a}(1-t')^{a-1}$. This integral also follows by solving the hypergeometric equation at $Z_0=1$. Hence $0<G_0\le1/2$ inside the cone. Its spatial Fourier multipliers obey $|G_{0,j}(s,t)|\le\min(s-t,1/\sqrt{9j^2+5\omega^2/36})$, combining the cone integral with R523. The formula includes $j=0$.

Write $U$ for the residual potential beyond the reference, $G$ for the true retarded operator and $K_0$ for $G_0$. In the sign convention $G=K_0-K_0UG$ one has exactly
\[
 G=K_0-K_0U K_0+K_0U G U K_0 .
\]
Thus the quadratic matching interaction with $G$ between two $U$ factors is the sum of an explicitly retarded quadratic term, an explicitly retarded cubic term, and a term with the *full* $G$ sandwiched between two first retarded corrections. This identity includes all low-mode returns; replacing $G$ by a high-frequency projection changes the problem. Each formula may first be applied on a trimmed band, and then extended by the convergent R518 integral series or by dominated convergence with the weights below.

Here is one computable price for those terms. Use normalized angular measure $dx/L_x$ for operator norms. Set $u(s)=\sup_x|U(s,x)|$, $v(s)=\operatorname{Var}_x U(s,\cdot)/(2\pi)$, $\lambda_k=\sqrt{9k^2+5\omega^2/36}$ and $Z_s=\sup_x z(s,x)^{-1/2}$. For $J>K+1$ let
\[
 t_J(s)=\min\!\left\{\frac{u(s)}{\lambda_0},\
 \frac{u(s)}{\lambda_K}
 +v(s)\sqrt{\frac{2}{J-K-1}\sum_{|k|<K}\lambda_k^{-2}}\right\},\quad
 H_{\rm L}(s)=\int_0^s t_J,\quad H_{\rm R}(s)=\int_s^S t_J .
\]
For a unit external tail of modes $|j|\ge J$, the first retarded reference correction at time $s$ has norm at most $H_{\rm L}(s)$, or $H_{\rm R}(s)$ from the other end. In fact the normalized exterior waves of R523 have operator norm at most one. Split the *intermediate* reference propagation at $|k|=K$. Above the cutoff use $\lambda_K^{-1}u$. Below it, the coefficients of $M_U$ at difference $k-j$ have absolute bound $v/|k-j|$ by Stieltjes integration; the squared sum of reciprocal differences is at most $2/(J-K-1)$ for each retained $k$. The corresponding low-to-high matrix is bounded by its Hilbert–Schmidt norm. One may use the smaller cone bound for each multiplier when the two internal times are close.

Before any scalar prefactor of the physical matching row, the magnitudes of the three terms are bounded by
\[
 \begin{split}
 C_2 &\le\min\{\int uH_{\rm L},\int uH_{\rm R}\},\\
 C_3 &\le\int uH_{\rm L}H_{\rm R},\\
 C_{\ge4}&\le L_x(9306906)\int_{0<t<s<S}
          Z_s u(s) H_{\rm R}(s)\, Z_t u(t) H_{\rm L}(t)\,dt\,ds .
 \end{split}
\]
The factor $L_x$ converts the true kernel from ordinary to normalized spatial measure. The third bound uses the signed, entire retarded operator once. It does not exponentiate $\int u$ or take a low-frequency inverse. Here $Z_s=O(s_e^{-1/6})$ and $u=O(s_e^{-2/3})$ at either root, so the integrals exist. The measurements of $u,v,Z_s$ that would give an effective cutoff for the two new fields are separate from the numerical kernel estimate above. For the material-time seams in $v$, the exact change of variables gives
\[
 \int \operatorname{Var}_x U\,ds\le
 \iint |s_\tau U_\theta-s_\theta U_\tau|\,d\tau\,d\theta+
 \sum_j\int |[U]_{\tau_j}|\,|s_\theta(\tau_j,\theta)|\,d\theta .
\]
This is the total variation of the derivative at fixed optical time, with the singular part on each fixed material-time knot included. It permits separate directional estimates of the two terms and an actual spectral sum for the intermediate orders nearest the tail. The charged powers or rates in these formulas concern the two R518 reference lines on the full negative band; matching to the true positive caps requires their separate port estimates.

[All-frequency reference waves](../results/R523-finite-reference-waves-and-the-first-interaction-on-the-locked-negative-band.md) · [Full Born operators at material seams](2026-12-07-e68bc6c3-R540-complete-born-remainders-across-material-jet-jumps.md)

## Integral of both physical columns on the complete moderate media

A direct enclosure of the two logarithmic column sums on the selected R540 fields improves the full all-frequency impulse bound to
\[
 \sqrt{z(s,x)z(t,x')}\,|G(s,x;t,x')|<7804.220 .
\]
It applies to the same ordinary optical space measure and the same physical weak impulse as above. In particular one may replace \(9306906\) by \(7804.220\) in the stated bound for \(C_{\ge4}\).

Use \(B=-B_{22}\), \(P=v_\tau/w\), \(A=v_\theta/w\), \(M=B_{12}\). The pointwise nonnegative choice of logarithmic integrand, after removing \(\tfrac12|(\log z)'|\), is the maximum of zero and
\[
 \frac{|g|+|d|}{2}+\ell z e^{.015657},\qquad
 \frac g2+\frac{e^{.385036}}{\ell B}\left(2z+
                    \frac{3w^2|F|}{Wz}\right),
 \quad
 g=-u+\frac{2P(z^2-w^2F/W)}{wB},\quad
 d=\frac{2z(A-MP/B)}{\sqrt W}.
\]
These are the two distinct material columns of the impulse inequality. The maximum is taken over the complete angular cells before radial integration. The field observer reads the signed physical-radius oracle and the SHA-verified 27cddce base polynomial. It intersects each element's coefficients with the R540 pointwise bounds for the new scalar, including both pulses. Its 2952 closed subintervals cover from \(0.000100000001\) past the south turning center to that distance before the north turning center. They split at both pulse boundaries, both radial-balance cuts and the R500 switch. The 256 closed angular cells use all 97 Möbius coefficients, the derivative allowance for every frequency across each closed cell, and the even reflection. The directed logarithmic integrals are below \(1.88220005331472\) and \(.76553475284329\), respectively.

At both uncharged root ends the actual inward distance is at most \(T=.000101\). The R531 germ gives \(2t<z^2<22t\), \(|u|<.41\); neither R540 pulse intersects these ends. In the two formulas above use \(|P|,|A|\le2.106,\quad B>.387,\quad |M|<1.143,\quad W>.63,\quad w>.995,\quad w^2<2.969,\quad |F|<2.1\,10^{-8}\). They imply the upper bound \(.22+13.5z+20(2.1\,10^{-8})/z\). Its integral is less than \(.000065075\) at each end. Thus the full regular logarithmic gain is below \(2.647864956\). For a pair enclosing the switch the adverse curvature factor is less than \(.395\exp(2.932+4.030)<417.01846\); same-side pairs have the smaller bounds displayed above. At the final *material* time used to recover displacement, \(w,z\) are constant in angle. Therefore \(\sup f/\inf f\le\sqrt{4.42428/.63}<2.650032\). The product of these factors, the exponential of the full gain and the initial half-impulse factor proves the claim.

[Physical radius and clock cells](2026-12-07-e68bc6c3-R540-riemann-true-metric-panels.mjs) · [Closed angular observer](2026-12-07-e68bc6c3-R540-riemann-angular-prices.py) · [Directed endpoint prices](2026-12-07-e68bc6c3-R540-riemann-integrated-prices.mjs) · [Integral receipt](2026-12-07-e68bc6c3-R540-riemann-integrated-prices-receipt.json)
