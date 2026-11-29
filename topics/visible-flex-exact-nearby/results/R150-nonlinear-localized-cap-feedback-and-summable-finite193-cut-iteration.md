# R150. Localized cap Jacobian feedback and a convergent finite193 cut-response iteration

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** On an explicit cylinder of finite moving cut perturbations at the actual $Q_{\delta_*}$, the complete nonlinear 97-row feedback after the actual selected finite193 Poisson column has Lipschitz constant $<.456$ (full CPA) or $<.442$ (tail CPA), in the original Euclidean cut norm. The cylinder includes perturbations with odd $H^1$ as large as $10^{-4}$; the even component has its own, much smaller physical-admission radius. On a smaller explicit ball the resulting frozen-Jacobian iteration converges for an open ball of independent row loads, including the actual normalized far-height replacement load at the known cut. We quantify separately why this result does not yet absorb the full Newton data.

Use [the true 97-row Hessian](R150-nonlinear-true97-cap-row-Hessian-and-CPA-receivers.md) (RH), [CH](R133-supplement-real-H1-physical-chart-remainder-and-complete-boundary-error.md), [UH](R144-supplement-uniform-real-physical-boundary-Hessian-near-compact-centres.md), [AR](R133-supplement-actual-cap-affine-height-and-single-integral-boundary-elimination.md), [FHC](R149-supplement-selected-far-height-feedback-through-the-true-physical-cut.md), and [SCAP](R133-supplement-actual-selected-cap-and-complete-height-feedback-absorption.md). The base $Q_b=Q_{\delta_*}(L)$, $L=9/10$, the metric $\eta_0,\nu_{\delta_*}$, the old reference curvature and physical angle, reflection axis, selected second seed and all fixed row normalizations are those of RH. Write $|k|_2$ for the Euclidean moving pair norm and $E(k),H(k)$ for the component-sum $L^2,H^1$ norms.

## A full finite cylinder in the genuine selected domain

Use the original real odd96/even97 subspace $P_L$, including the even mean. At the cut put $Q=Q_b+(x,y)$, where
$$
  \|x\|_{H^1}<10^{-4},\qquad
  \|y\|_{H^1}<r=(63/320)10^{-10}.                                      \tag{1}
$$
Norms are in the ordinary physical-frequency convention $\langle 4j\rangle$. Every point of this convex cylinder is in the strict interior of SCAP.3 after the real physical change of variables. We give the high as well as the low admission.

CH.1–2 apply to $Q_b$. For any scalar physical polynomial through 384, signed Cauchy–Schwarz gives $\|z'\|_\infty\le\sqrt{193}\|z\|_{H^1}$ and $\|z''\|_\infty\le384\sqrt{193}\|z\|_{H^1}$. Also $\|z\|_\infty\le 2\|z\|_{H^1}$. Thus the changes in the sums of the two derivative suprema are $<.0014$ at first order and $<.535$ at second order. The mean and the normalized density are $m=\langle v\rangle$, $j=v/m$. CH.1 gives $|m_b|>25/8$, with unchanged sign, and
$$
 j-j_b=(y-j_b\langle y\rangle)/m,\qquad
 j'-j_b'=(y'-j_b'\langle y\rangle)/m .
$$
These and the entry bounds give all of UH.7 on (1), including $|v|>3$, $31/32<j<33/32$, $|j'|<1/15$, $|u|<.021$, the joint derivative bounds $.51,193$. They need no $A^3$ bound for the odd unknown in (1). AR.6 gives the strict physical Wiener gate $\|\gamma(Q)\|_{A^0}<10^{-9}/128$ at every such point.

For clarity the physical frequency strip needed for the independent $H^{8193}$ gate is available here as well. On the moving strip $|\Im z|<1/1024$, a polynomial through 384 has sup norm at most $e^{384/1024}$ times its real Wiener norm. At $\delta=0$ FHC.1 gives $|m_0|>3.207$, $\|j_0-1\|_{A^0}<.013335$, $\|\zeta\|_{A^0}<.601229$ for the actual even parameter direction. Thus at the present $v=v_0+\delta_*\zeta+y$,
$$
 \|j-1\|_{A^0}\le
 |m_0/m|\, .013335+
 [10^{-10}(.601229)+2r]/|m|<.014.
$$
Here $|m_0/m|<1.001$ follows by the same mean identity, and Cauchy–Schwarz gives $\|y\|_{A^0}\le2\|y\|_{H^1}$. Therefore the analytic extension has $|j-1|<.021$. For any real $\theta_0$ let $z_0=\Phi(\theta_0)$ and $p=I(j-1)$. On the disk of radius $1/1024$ about $z_0$, the inverse equation is the contraction $z=z_0+(\theta-\theta_0)-[p(z)-p(z_0)]$, for $|\theta-\theta_0|<1/2048$. The solutions agree on overlap by the real inverse and analytic continuation. There $|v|=|m j|>3$, so $C_Q=(1/v)\circ\Phi$ has sup norm $<1$ throughout the physical strip $1/2048$. This also holds at $Q_b$. By moving the Fourier contour towards either edge, each coefficient of $C_Q-C_{Q_b}$ has modulus at most $2e^{-|4j|/2048}$. FHC.1's scalar comparison $\langle s\rangle^{8193}e^{-s/4096}<2^{26\cdot8193+1}$ and summation of the remaining squared exponential give
$$
 \|(\gamma(Q)-\gamma(Q_b))/10^{-9}\|_{H^{8193}}<2^{26\cdot8193+45}.
$$
Indeed $\sum_{j\in\mathbb Z}e^{-2|4j|/4096}<2049$. FHC.1 bounds the base itself by $2^{26\cdot8193+1}$ in the same normalized units. Their sum is strictly below $2^{1048576}$. This argument places only the finite moving inputs in the cylinder; their nonlinear physical images are full Fourier functions.

## Localize the cap derivative in its own physical input

Let $\mathcal R=T_{\delta_*}\Psi-J_{\delta_*}\Gamma_{\rm sel}(\gamma)$ be the same actual 97 rows as RH, with $\gamma=P_\perp(C_Q-\widehat C)$. Set $G_0=D\Gamma_{\rm sel}(\gamma(Q_b))$ and $G_1=D\Gamma_{\rm sel}(\gamma(Q))$. Subtract the two genuine Jacobians before estimation:
$$
 D\mathcal R(Q)-D\mathcal R(Q_b)
 =[T_{\delta_*}-J_{\delta_*}G_0P_\perp\mathrm{pr}_C]
                   [D\Psi(Q)-D\Psi(Q_b)]
 -J_{\delta_*}(G_1-G_0)D\gamma(Q).                                      \tag{2}
$$
The true physical chord between the two $\gamma$'s lies in the convex strict SCAP.3 domain. RH(1) with the selected-height contribution supplies
$\|G_1-G_0\|_{2\to L^2\oplus_1\mathbb R}\le2700001\|\gamma(Q)-\gamma(Q_b)\|_{A^0}$. Apply it first to smooth physical directions, use the real FTC and then density for Hilbert directions. The two low entry gates give $\|\gamma(Q)-\gamma(Q_b)\|_{A^0}\le 2\,10^{-9}/128$. RH(2)'s Hilbert calculation actually gives $\|D\gamma(Q)k\|_2<\|k_2\|_2/8$. The final term in (2) therefore costs at most
$$
 {7\over8}\,2700001\,{2\,10^{-9}\over128}\,\|k_2\|_2 .                    \tag{3}
$$
In particular the large physical Hessian is multiplied by a radius in its own variable, without a band-width loss.

For the first term integrate $D^2\Psi[(x,y),k]$ on the real moving segment. Its $(0,y)$ contribution is at most $2r[E(k)+H(k)]$ by UH.1. For the $(x,0)$ contribution the C part vanishes, and UH.9,14,20 reduce the B part exactly to
$$
 -(x k_2/v^2)\circ\Phi+[(x/v)'\circ\Phi]\,\xi_k .
$$
Since $\|\xi_k\|_\infty<\|k_2\|_2/5$, $\|x\|_\infty\le2\|x\|_{H^1}$ and the substitution costs $<33/32$, this has $L^2$ norm at most
$$
 {33\over32}\left[{2\over9}+{1\over5}\left({1\over3}+{.51\over9}\right)\right]
              \|x\|_{H^1}\|k_2\|_2 <.32\|x\|_{H^1}\|k_2\|_2 .
$$
Here no angular derivative falls on $k$ in the term having the larger odd background displacement. Use $\|G_0\|<19$, $\|T_{\delta_*}\|,\|J_{\delta_*}\|<7$. The localized full-input estimate is
$$
 \|(D\mathcal R(Q)-D\mathcal R(Q_b))k\|_{97}\le
 [7(.32)\|x\|_{H^1}+(7/8)2700001(2\,10^{-9}/128)]\|k_2\|_2
       +280r[E(k)+H(k)].                                                   \tag{4}
$$
The even input mean remains in $D\Phi$, and the two C means are the moving-chart physical mean and the actual cap C-mean observation, respectively. The full height derivative is in both $G_i$. The strong partial derivatives defining (2) extend to $H^1$ test directions by these bounds; no rough open domain is used.

For $k\in P_L$, $E(k)+H(k)\le\sqrt2(1+385)|k|_2$. Direct rational widening using $\sqrt2<1.415$ gives the coefficient in (4) $<.000264$. The two original **complete** cut Poisson gains for the genuine base Jacobian satisfy $p_C<1726$ (full) and $p_C<1673$ (tail), including SCAP.23–25. Hence the induced low-cut feedback is respectively $<.456$ and $<.442$. There is no replacement of the infinite input by a degree96 direction in (4). The finite restriction is made only for the final use of the finite cut Poisson column. The other whole-body, negative-window, high, waist and parameter channels retain their original units.

## An actual convergent local row-response problem

In either complete CPA case let $\mathcal P$ be the raw finite193 right-row Poisson operator for the actual base Jacobian, homogeneous ordinary linearized body and waist, with $P_C b=(\mathcal P b)(L)$. Write
$$
 N(d)=\mathcal R(Q_b+d)-\mathcal R(Q_b)-D\mathcal R(Q_b)d.
$$
For every Euclidean 97-vector $b$ with $|b|\le1.4\,10^{-17}$ there is a finite193 field $h$ solving the homogeneous base-linearized body and waist equations and the **nonlinear** right-row equation
$$
                \mathcal R(Q_b+h(L))=\mathcal R(Q_b)+b .                    \tag{5}
$$
This is a local response theorem with the actual base residual retained on the right. To prove it take the closed low cut ball $|d|_2\le4.9\,10^{-14}$. Its component $H^1$ norms are at most $385(4.9\,10^{-14})<r$, hence every point lies strictly inside (1), including the actual high gate. On this ball the map $d\mapsto P_C[b-N(d)]$ is Lipschitz $<.456$. Its value at zero costs at most $1726(1.4\,10^{-17})<.5(4.9\,10^{-14})$. Thus it preserves the ball. Starting at zero, successive increments have norms at most $.456^j1726|b|$ and are summable. At the limit $h=\mathcal P[b-N(d)]$ has the claimed cut $d$ and the prescribed body and waist. The complete finite field also converges in each of the original three CPA outputs, by the corresponding bounded Poisson gains. Uniqueness here is within this ball and for these equations.

One actual load inside (5) is $b=J_{\delta_*}[\Gamma(\gamma_b,f_{\gamma_b})-\Gamma(\gamma_b,0)]$, or its negative. FHC.1 and SCAP put this height in the strict physical product. The independent AR.16–17 estimate bounds $|b|<2^{-60}<1.4\,10^{-17}$. No nonzero lower bound for this load is needed. This example measures only the effect of replacing the normalized height at the fixed actual input; the iteration on the left always uses the complete selected graph.

For comparison RH's isotropic cut-value estimate used by itself with the tail Poisson gain would require $H(d)<[2(1673)2^{22}]^{-1}<7.13\,10^{-11}$ to absorb its single row contribution by one half when using the component-sum cut norm on the source side; converting the Poisson output back to that norm can tighten this illustrative threshold. Formula (4) instead gives a strict partial contraction on the whole cylinder (1). The known whole signed-affine upper about $1.62\,10^{-7}$ in [SCA](R133-supplement-actual-complete97-signed-radial-cap-affine.md) does not certify the $1.4\,10^{-17}$ entry for $b=-\mathcal R(Q_b)$, let alone the simultaneous finite state produced by the distributed, negative and independent rows. An upper exceeding the gate proves no lower bound. Strong infinite corrections are also not covered by the finite-polynomial domain proof. A nonlinear whole-core iteration still needs the same-state ordinary and cut responses (in particular its tiny scalar even-cut admission or an improved actual physical curvature estimate), the high and parameter inverses, phase, two means, height, fourth Robin, waist and shared placement.
