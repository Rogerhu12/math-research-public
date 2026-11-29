# R150. A real second derivative for the selected principal counterterm and its infinite fixed point

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** At a fixed admitted second design parameter, the actual first-principal fixed point of [L](R119-supplement-low-norm-principal-Gamma-map-and-tame-high-conjugacy.md) is twice continuously Fréchet differentiable on its open $\mathcal D_{20}$ ball. Its mixed second variation retains every return and the entire principal inverse. The proof differentiates the normalized real conjugacy with a single small-divisor loss in the bound for the scalar Hessian. Write [P](R119-supplement-finite-Sobolev-principal-KAM-and-true-first-metric-counterterm.md) for the original finite-Sobolev construction.

## 1. Scalar counterterm at an actual real circle map

Set $R(x)=x+\omega$ and fix $|e^{in\omega}-1|\ge g/|n|$, $0<g\le1$. Work in the strict real $H^{16}$ ball of L.4. Write $h=h(u)$ for its normalized lift and $t=\tau(u)$. It obeys
$$
 (x+\omega+u+t)\circ h=h\circ R,\qquad \langle h-\mathrm{id}\rangle=0.
$$
Use normalized Fourier $L^2$ and normalized angular mean. By L.6 at $s=16$, $\|h-\mathrm{id}\|_{C^{12}}\le 2^{262144}g^{-1}\|u\|_{H^{16}}<2^{-262144}$. In particular $1/2<h'<2$. Let $J=h'\circ R$, $t_v=D\tau(u)v=-\langle(v\circ h)/J\rangle/\langle1/J\rangle$. For mean-zero $z$ let $L_\omega z$ have zero mean and Fourier coefficients $z_n/(e^{in\omega}-1)$. Define
$$
 q_v=L_\omega[(v\circ h+t_v)/J],\qquad
 H_v=h'\big(q_v-\langle h'q_v\rangle\big).                                      \tag{1}
$$
This is the unique mean-zero solution of the linearized conjugacy, since $\langle h'\rangle=1$ and the translation is irrational.

Here is a finite-difference proof that $D h(u)v=H_v$ into $C^1$. Put $h_1=h(u+v)$, $\Delta t=\tau(u+v)-\tau(u)$, $k=h^{-1}\circ h_1=\mathrm{id}+z$ and $\varphi=x+\omega+u$. P.27 gives $|\Delta t|\le\|v\|_\infty$. The genuine relative conjugacy gives the chord equation
$$
 z\circ R-z=b\circ k,\qquad
 b=h^{-1}\!\left(h\circ R+(v\circ h)+\Delta t\right)-R .
$$
Here the fixed counterterm is already included in $h\circ R=(\varphi+t)\circ h$. In particular the mean of $b\circ k$ vanishes. On a small neighborhood of a fixed $u$ the $C^7$ norms of the periodic parts of $h,h_1,k,h^{-1}$ and all their derivatives of positive orders up to seven are uniformly bounded. This follows from the $C^{12}$ bound and $h'>1/2$, by repeated differentiation of $h\circ h^{-1}=\mathrm{id}$. The real integral of $(h^{-1})'$ along the displayed chord and the product/chain rules give $\|b\circ k\|_{H^6}\le C\|v\|_{H^{16}}$ (for this estimate use the seventh derivative of $h^{-1}$). The Fourier bound $\|L_\omega z_0\|_{H^5}\le g^{-1}\|z_0\|_{H^6}$ and $H^5\hookrightarrow C^4$ control the nonconstant part of $z$. Its constant is controlled as well: $\langle h(x+z(x))-h(x)\rangle=0$ by normalization of both lifts and strict monotonicity forces a zero of $z$. It follows that $\|\Delta h=h_1-h\|_{C^4}\le C_g\|v\|_{H^{16}}$. This argument does not apply an inverse operator to a general rough source.

Put $a=\Delta h/h'$. Expanding the original two exact conjugacy equations at $h$ gives
$$
 a\circ R-a=\{v\circ h+\Delta t+d\}/J,\quad
 d=u(h_1)-u(h)-(u'\circ h)\Delta h+v(h_1)-v(h).
$$
The two real Taylor integrals give $\|d\|_{H^3}\le C_g\|v\|_{H^{16}}^2$ by the $C^4$ bound and the Sobolev embedding for $u,v$ at the indicated derivative orders. Taking the ordinary mean of the entire right side determines $\Delta t-t_v=-\langle d/J\rangle/\langle1/J\rangle$. Apply $L_\omega$ to the remaining mean-zero difference and fix the additive constant by $\langle h'a\rangle=0$. Since $L_\omega:H^3_{\perp}\to H^2_{\perp}$ and $H^2\hookrightarrow C^1$, this gives $\|\Delta h-H_v\|_{C^1}\le C'_g\|v\|_{H^{16}}^2$.

In (1), $H^{16}$ convergence of the input gives $C^4$ convergence of its normalized lift by the first chord estimate. Products, inverse $J$ and composition of $v$ with these lifts therefore converge in $H^3$ uniformly on the $H^{16}$ direction unit ball: expand the three ordinary derivatives and use the mean value bound on each derivative of the direction. Applying the bounded inverse and mean normalization in (1) proves continuity of $D h$ in $\mathcal L(H^{16},C^1)$.

The derivative of P.28 can now be taken in operator norm. It gives the exact scalar second variation
$$
 D^2\tau(u)[v,w]=-
 \frac{\langle (v'\circ h)H_w/J -
 (v\circ h+t_v)(H'_w\circ R)/J^2\rangle}{\langle1/J\rangle}.                  \tag{2}
$$
The composition and reciprocal are continuously differentiable in the required $C^0$ norm on these positive-denominator lifts. This proves that $\tau$ is $C^2$. In particular (2) is symmetric although one direction was distinguished in its derivation.

We give a loose explicit uniform cost, including at the deep frequencies of the application. For a mean-zero $z$, $\|L_\omega z\|_{H^2}\le g^{-1}\|z\|_{H^3}$. With the maximum of the two sup derivative norms, $\|f\|_{C^1}\le 4\|f\|_{H^2}$ by the square sum of $\langle n\rangle^{-2}$. For $j\le3$ the derivatives of $J^{-1}$ have sup norm $<2^{10}$: the cubic formula contains $6(J')^3/J^4$, $6J'J''/J^3$, and $J'''/J^2$, with $J\ge1/2$ and all positive-order derivatives $<1$. The first three derivatives of $w\circ h$ are bounded by $32\|w\|_{C^3}$ since $|h'|<2$, $|h''|,|h'''|<1$. The product rule costs at most $2^3$ and conversion of three sup derivatives and value to $H^3$ costs at most 4 by the binomial identity for $\langle n\rangle^6$. As $|t_w|\le\|w\|_\infty$ and $\|w\|_{C^3}\le4\|w\|_{H^6}$, the full source of (1) has $H^3$ norm $\le2^{24}\|w\|_{H^6}$. The normalization of $h'q$ and product with $h'$ cost less than 16 in $C^1$. Thus
$$
 \|H_w\|_{C^1}\le2^{30}g^{-1}\|w\|_{H^6},\qquad
 |D^2\tau(u)[v,w]|\le2^{36}g^{-1}\|v\|_{C^1}\|w\|_{H^6}.                       \tag{3}
$$
All statements about the nonlinear map were made on its original $H^{16}$ domain. Formula (3) gives a bounded mixed-direction extension.

## 2. The infinite actual first parameter at fixed second parameter

Take $g_i=\gamma_i^{\rm D}$, $\kappa_i=4096g_i$ and $E_i=E_i^\ell$ of L.11, including $o$. Set $B=\max(1,\sup_i E_i/g_i^2)<2^{4416}$. Give directions $(p_1,v)$ the sum norm $\|p_1\|_{\mathcal P}+\mathcal D_{20}(v)$. Write $\mathfrak T_i=\tau_i(f_i(p,u))$. The original ordered ODE, mean-root and the compensated radial translation are exactly those of L.10–12. L.12 and its two mixed/parameter estimates from P.13 give $\|Df_i\|_{H^{16}}\le E_i$ and $\|D^2 f_i\|_{H^{16}}\le E_i^2+3E_i$ on unit joint directions ($\epsilon<1$). On each fixed row these are continuous derivatives: differentiating the real angular flow twice uses the coefficients through two angular derivatives with the original finite $20\to16$ margin, then solves its first and second linear integral equations. Continuity follows from the integral equations and the one extra derivative available for continuity of the angular compositions at order 16. The bumps and scalar metric curves retain their fixed supports and smooth scalar parameter dependence.

The whole Hessian row is
$$
 D^2\mathfrak T_i[y,z]
   =D^2\tau_i(f_i)[Df_i y,Df_i z]+D\tau_i(f_i)[D^2 f_i[y,z]].
$$
By (3) and Sobolev embedding its norm is at most $2^{39}E_i^2/g_i+E_i^2+3E_i$. Dividing by $\kappa_i$ gives a uniform bound $2^{42}B^2$. It is important here to prove continuity of the infinite second derivative and not merely boundedness of individual rows. The profile $E_i$ tends to zero in the deep layers: L.11 uses $2^{4096}(j+5)C_j^{\rm P}$, whereas E section 6 bounds the stronger $J_j^2\delta_j^{-1}C_j^\#$ uniformly, with $\delta_j$ bounded and $J_j\to\infty$. Also $E_i/g_i\le\sqrt{B E_i}$ and $E_i^2/g_i^2\le B E_i$. Thus the weighted tails of the row values (L.12), first derivatives and displayed second derivatives tend to zero uniformly on the open low ball and the allowed $p$ ball. Finite output projections are $C^2$ in these Banach domains. Their maps, derivatives and Hessians converge locally uniformly in the appropriate weighted norms, so integrating the finite Taylor identities along segments proves $\mathfrak T$ is $C^2$ into the original infinite $\mathcal P$. The shallow exceptional row stays in every sufficiently large prefix.

At the unique selected fixed point $p=p^*(u)$, use $R_*=(I-D_p\mathfrak T)^{-1}$, $\|R_*\|<2$. The L.14 contraction gives an interior fixed point and $\|Dp\|\le2B$. Twice differentiating its equation (or the Banach implicit function theorem) gives
$$
 D^2p[v,w]=R_*D^2\mathfrak T[(Dp\,v,v),(Dp\,w,w)],
 \qquad \|D^2 p\|\le 2^{47}B^4.                                                    \tag{4}
$$
To recover the individual physical row, the displayed row estimate also gives
$$
 \|D^2p_i\|\le (2^{39}E_i^2/g_i+E_i^2+3E_i)(1+2B)^2
                   + E_i\epsilon\, 2^{47}B^4
          \le 2^{45}B^3 E_i .
$$
Here $E_i/g_i\le B$, $E_i\le B$, and $\epsilon B<2^{-2092736}$ by L.2 and L.13. In metric units one must apply P.3 itself: for $m_i(p_i)=G_i((\omega_i-\Omega_i^0+p_i)/4-\theta_{2,i}-\theta_{\Xi,i})$, the two terms are $m_i'D^2p_i+m_i''Dp_i[v]Dp_i[w]$. Thus the phase response comes from the same field and same selected metric. This is the Hessian for a fixed second parameter on the full finite-Sobolev height domain. Mixed derivatives of the true varying second-seed parameter and the complete tail selector, as well as the core, external ports and global metric freezing, require their own equations.
