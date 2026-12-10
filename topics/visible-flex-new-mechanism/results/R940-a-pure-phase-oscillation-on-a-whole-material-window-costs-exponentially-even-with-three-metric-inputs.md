# A pure phase oscillation on a whole material window costs exponentially, even with three metric inputs

**Proved, for a short fixed part of the actual negative strip.** In the [whole-window theorem](R940-the-two-analytic-propagation-fronts-control-a-whole-window-of-transverse-labels-and-all-phases.md) let $(w_*,\lambda_*)$ be an interior point of the terminal window $J\times I$. Choose a sufficiently short **fixed** preceding interval $[b-h,b]$ and a larger transverse chart covering the backward cones of the window. Write $Q$ for this material strip, $e$ for any constant unit vector of tangential components and $\theta=\lambda-\lambda_*$. Put
$$
 {\cal P}_n U=\frac n\pi\int_{J\times I}
 e^{-n[(w-w_*)^2+\theta^2]+in\theta}\, e\cdot U(b,w,\lambda)\,dw\,d\lambda .
$$
Assume zero incoming variation on the bottom of the cones. For any **phase-independent symmetric two-tensor** $H$ on $Q$ the tangential linear response to metric variation $2H$ satisfies
$$
 |{\cal P}_n U|\le C e^{-cn}\|H\|_{L^1(Q)}. \tag{1}
$$
The constants are positive and independent of the input, frequency and unit vector. In particular to approximate $\rho e\cos(n\theta)$, $\rho>0$, within $\rho/5$ uniformly one needs $\|H\|_1\ge C^{-1}\rho e^{cn}$ for all sufficiently large $n$ (adjust constants). Even amplitudes $n^{-k}$, bounded as targets in any prescribed fixed $C^k$, give this exponential cost. Thus there is no right inverse satisfying a bound by any fixed finite number of derivatives on the whole rectangle.

For a finite displacement $V$ from the base immersion $Y$, with common metric change $\Delta g$ and additional phase-dependent Gram error $E$ in the fixed material chart, let $U$ be the two tangential components of $V$ in the **base** frame. With the same incoming condition,
$$
 |{\cal P}_n U|\le C e^{-cn}\|\Delta g\|_{L^1(Q)}
       +C\big(\|dV\|_\infty^2+\|E\|_\infty\big).                 \tag{2}
$$
Here $d$ uses only material derivatives and supremums include phase. Consequently the same target and accuracy require the right side to exceed $\rho/4$ at high frequency. The estimate is local and compares to the analytic base, with the incoming immersion held fixed. It makes no smallness or analyticity assumption on the new phase dependence.

## General source and analytic transport

Use the unit fields $e_1=\partial_s$, $e_2=r^{-1}\partial_w$ in the base material metric. Write $H_{ij}$ in this frame. For a vector field along $Y$ with components $(\alpha,\beta,\gamma)$ in the moving orthonormal frame, the equation $\operatorname{sym}((dY)^T dV)=H$ gives
$$
 \gamma=(\beta_w+r_s\alpha-rH_{22})/(rN),\qquad
 \alpha_s=L\gamma+H_{11},\qquad
 \beta_s=-\alpha_w/r+(r_s/r)\beta+2M\gamma+2H_{12}.
$$
The symmetrization takes the average. Thus the homogeneous two-speed system for $U=(\alpha,\beta)$ is unchanged, and its source vector has entries
$$
 H_{11}-(L/N)H_{22},\qquad 2H_{12}-(2M/N)H_{22}.
$$
No differentiation of the input occurs. In particular $(r,N)$ stay bounded away from zero on the compact chart. The coefficients are jointly analytic, and the input components are phase independent when the material tensor is.

Diagonalize and integrate on characteristics, expanding the off-diagonal couplings by iteration as in the whole-window proof. For fixed source time $s$, branch itinerary and ordered intermediate times, each resulting term, before integrations, is of the form
$$
 A(w,\lambda) H_{ij}(s,Z(w,\lambda)).
$$
Here $Z$ is the source foot obtained by following successive characteristic legs backwards from $w$ at $b$. All three real variables $w,\lambda,s$ stay in the chosen enlarged charts. For $m$ switches $A$ is bounded by $C_0^{m+1}$ on a common slightly smaller complex chart; the ordered times have volume $(b-s)^m/m!$ and there are only finitely many component choices per initial branch (even an exponential count is harmless). The bounds follow from total leg length at most $h$, the bounded holomorphic speeds, and the bounded transport and coupling matrices. In particular $Z=w+O(h)$, $Z_w=1+O(h)$ there, uniformly over all itineraries, by the flow and variational equations. The inverse $w=W(z,\lambda)$ at fixed source coordinate exists on a common smaller complex neighborhood of the observation center and its image, with uniformly bounded first derivatives. For example solve $w=z-(Z(w,\lambda)-w)$ by contraction after reducing $h$ and the complex neighborhood. The real chart can also be covered by finitely many such neighborhoods.

## Testing before taking an absolute value in phase

At each fixed itinerary change $w$ to $z=Z(w,\lambda)$ for real variables. The new amplitude includes $W_z$ and still has the stated bound up to a constant. Choose $a,d>0$ so the centered $w$ interval of radius $3a$ lies inside $J$ and the centered phase interval of radius $2d$ lies inside $I$. Reduce $h$ until $|Z-w|<a/2$. Up to an error bounded by
$$
 C C_0^{m+1} n e^{-n\min(a^2/4,d^2)}
       \int |H_{ij}(s,z)|\,dz,
$$
the transformed integral may be restricted to the fixed rectangle $|z-w_*|\le a$, $|\theta|\le d$. Indeed every excluded real pair is in a Gaussian tail, and the entire smaller rectangle lies in the real change-of-variable domain. This avoids moving integration endpoints in the complex argument.

On this fixed rectangle leave $H_{ij}(s,z)$ outside the phase integral. Move the phase segment upwards by a small fixed $i\tau$ with both vertical edges included. For $\theta=x+iy$, $0\le y\le\tau$, reality on the real axis and the uniform complex derivative bound give $|\operatorname{Im}W|\le C_1 y$. The real part of the exponent divided by $n$ is at most
$$
 -x^2-y+(1+C_1^2)y^2 \le -x^2-y/2
$$
for sufficiently small $\tau$. This is at most $-\tau/2$ on top and $-d^2$ on the two sides. The amplitude is holomorphic on the deformed region. Summation over the time simplices, integration over $s$, and absorption of the prefactor $n$ in a smaller exponential prove (1). This argument does not analytically continue a rough input function. The estimate applies directly to smooth inputs and extends to the integrated observation on $L^1$ by continuity.

The normalized Gaussian has mass tending to one. Evaluation on $e\cos(n\theta)$ tends to $1/2$, since the other exponential on the full plane contributes $e^{-n}/2$ and truncation gives exponentially small tails. An error bounded by $1/5$ contributes at most $1/5$ in modulus. This proves the lower bound including the stated $1/4$ margin.

Finally
$$
 (d(Y+V))^T d(Y+V)=(dY)^TdY+\Delta g+E
 \quad\Longrightarrow\quad
 2H=\Delta g+E-(dV)^T dV .
$$
Apply (1) to the common term and integrate the real characteristic series in absolute values for the rest. The latter response is bounded in supremum by a constant times the source supremum, with no phase derivatives. This proves (2). In particular an exact common-metric response with $\|dV\|_\infty=O(\rho)$ cannot realize such patterns for $\rho\to0$, $n\to\infty$: the exact identity also gives $\|\Delta g\|_1=O(\rho)$. This is not an exclusion of smooth low-frequency completions, of nonzero incoming data, or of deformations whose full material derivatives are much larger than the requested output.
