# R377. A genuine closed $C^2$ metric impedance chart for every normalized physical phase

**已证明。** Astra-exact-529dca28-20261204，2026-12-04（台北）。

This result concerns the full Jacobi spectrum on actual closed metrics. Its output is not a finite nonaxisymmetric isometric immersion. The reference, Hermite normalization and pole estimates are those of [R374](R374-a-closed-physical-oscillator-reference-and-its-complete-resonant-jets.md); the positive-window Riccati and full Gaussian independence estimates are those of [R375](R375-a-genuine-nonlinear-complete-spectral-chart-of-closed-oscillator-metrics.md). All frequencies $n=8j+2$, including $n=2$, are retained.

For $q_0(x)=1/2-x^2$ take the same negative window $I=[0,b]$ of full optical length $T>\pi/16$ short of the turn, together with a positive-curvature window $J=(4,5)$. Let a real even $\eta$ be $H^1$ on the negative window, extended by zero from its outer endpoint, and smooth compactly supported on $J$ there (a fixed finite-dimensional space in $J$ will suffice). Put $h=e^\eta$. Do not differentiate this function twice. Instead take $d\tau/dx=h^{-2}$, $\tau(0)=0$, and solve in $\tau$
$$
 U_{0,\tau\tau}+q_0(x(\tau))h(x(\tau))^4 U_0=0,\quad
 U_0(0)=1,\quad U_{0,\tau}(0)=0.
$$
Set $r=1/U_0$, $dy/d\tau=1/U_0^2$. All sufficiently small controls give actual closed rotational metrics: the potential is continuous on the complete real line and outside the supports $x$ is a translate of $\tau$. The positive solution continues through the support by ordinary ODE stability; on each forbidden tail it has a positive growing coefficient by continuity from the reference, hence a regular closed flat pole with the same asymptotic logarithmic type. The meridian is at least $C^2$ in physical height by $r_{yy}/r=q_0(x)h^4U_0^4$ continuous, and its metric in meridian arclength is $ds^2+r(s)^2d\theta^2$, of class $C^2$. Reflection across the waist gives the other pole. The controls need not satisfy an extra pole slope constraint in this parametrization.

The actual shape-mode equation for $V_n=Z_n/U_0$ is
$$
 (h^2 Z_n')'+n^2 q_0 h^2 Z_n=0
$$
in $x$, with the Neumann waist condition understood as zero initial flux. It is a divergence-form equation for $H^1$ coefficients. Where $h$ is smooth it equivalently gives $W=h Z_n$ with $W''+(n^2q_0-h''/h)W=0$. For $n=8j+2$ let $L_n$ be the true solution with $Z_n(0)=1$ and zero waist flux. On the exterior let $R_n$ be the decaying state for the smooth positive-side controls normalized by $R_n(1)=W_n(1)$ as in the additive-potential theorem; here $h=1$ around $1$ and at $b$ and on its exterior side. Endpoint derivatives are read from the continuous flux, whose coefficient has trace one at $b$. The precise phase rows are the Wronskians
$$
 G_n(\eta)=[L_nR'_n-L'_nR_n](b)/n .
$$
The map to $\ell^2(\{8j+2\})$ is real analytic, its differential is onto and admits a bounded right inverse. Hence it has an analytic local right inverse. This is a one-power stronger normalization of the actual shooting error than the unnormalized $\ell^2$ chart from $L^2$ additive potentials. Both correspond to actual $C^2$ closed metrics.

## Full nonlinear waist transfer with $H^1$ controls

Use optical time $z=\int_0^x\sqrt{q_0}$ on $I$ and the positive function $c(z)=h^2\sqrt{q_0}$. Then $(cZ_z)_z+n^2 cZ=0$. Put
$$
 A=e^{inz}\sqrt c\,(Z+iZ_z/n),\quad
 B=e^{-inz}\sqrt c\,(Z-iZ_z/n),\quad p=(\log c)_z/2.
$$
These satisfy *exactly*
$$
 A_z=p e^{2inz}B,\qquad B_z=p e^{-2inz}A,
 \qquad A(0)=B(0)=\sqrt{c(0)} .
$$
The potential $p=p_0+\eta_z$ is in $L^2(0,T)$, and the case $\eta=0$ is included. After dividing by their common initial value, both endpoint coordinates at $T$ are $1+$ an $\ell^2$ sequence over the selected frequencies; they are entire in $p$ as such sequences. In fact the $k$th Picard term is an integral over $0<t_1<\cdots<t_k<T$ of $\prod p(t_i)$ times $\exp[2in(\pm t_k\mp t_{k-1}+\cdots)]$. Holding the first $k-1$ variables fixed makes this the Fourier transform of a translate or reflection of the cutoff $p(t_k)$ on $(t_{k-1},T)$; its $L^2$ norm is at most $\|p\|_2$. Minkowski and integration of the other absolute factors over their ordered simplex bound the full resulting Fourier kernel by $\|p\|_2\|p\|_1^{k-1}/(k-1)!$. It is supported in $[-T,T]$ since alternating signed sums of ordered positive times lie in this interval. Taking Fourier samples at the distinct integer frequencies $2n$ is bounded into $\ell^2$, by extending the kernel by zero to a full circle. The complete series converges locally uniformly as an analytic $\ell^2$-valued map. Multiplication of endpoint coordinates and their conjugate-convention companions (use $A,B$ independently for complex continuation) is bounded in $\mathbb C+\ell^2$.

Outside $I$ use the independently normalized right solution for the positive smooth control $-h''/h$ on $J$. The Riccati argument of the true additive spectral chart gives $R_n(b),R_n'(b)/n$ within an exponentially small analytic sequence of the original $W_n(b),W_n'(b)/n$. After removal of the oscillatory factors $e^{\pm inT}$, both endpoint vectors therefore have conjugate-convention components equal to a common scalar plus $\ell^2$ errors. In their determinant the two constant leading pieces cancel, even if the initial normalization changed with $h(0)$. The signs of the oscillatory factors cancel between the two terms in that determinant as well. This proves analyticity of $G$ into $\ell^2$ on the product of the waist $H^1$ space and any of the fixed smooth positive control spaces.

## Every low and high phase row is present

For a smooth compactly supported test $\eta$ away from the waist and endpoints the derivative is
$$
 DG_n(0)\eta=-\frac1n\int W_n^2\eta''
 =\frac1n\int (W_n^2)'\eta'.
$$
Any shift of the waist normalization contributes a multiple of $W_n$ and has zero Wronskian. The formula extends to arbitrary waist $H^1$ tests supported up to zero by even reflection or density: for smooth even tests the first boundary term vanishes since both $W_n'(0)=0$ and $\eta'(0)=0$; such tests are dense. In the optical coordinate the leading waist derivative kernel is a nonvanishing smooth multiple of $\sin(2nz)$ times the control $\eta_z$, with a uniform $O(1/n)$ remainder. This follows from the Liouville Duhamel estimate $W_n=(q_0(0)/q_0)^{1/4}\cos(nz)+O(1/n)$ and $dW_n/dx=-n\sqrt{q_0}(q_0(0)/q_0)^{1/4}\sin(nz)+O(1)$. On $I$ one may prescribe any $\eta_z\in L^2$ by integrating backwards from zero value at $z=T$ and reflecting evenly at the waist.

Choose the waist trial derivative to be the inverse smooth leading weight times $\chi(z)\sum a_m\sin(2mz)$, where $\chi$ is the compactly supported even smoothed width-$\pi/8$ box on $(-T,T)$. As in the earlier moment map, difference frequencies give a fixed nonzero diagonal since $\widehat\chi(16k)=0$ for nonzero $k$, sum frequencies give a compact Hankel remainder, and the $O(1/n)$ true-row error is Hilbert–Schmidt. Its composition with analysis is a nonzero multiple of the identity plus a compact operator. Thus waist controls alone span a closed subspace of finite codimension. Test *all* smooth compact $\eta$ on $J$ against any putative annihilator $(a_n)$. They give $\sum_n (a_n/n)(W_n^2)''=0$ on $J$. The explicit Gaussian–Hermite estimates allow analytic continuation to every $x>4$, including the needed derivatives by local complex bounds. Isolating the smallest surviving Gaussian at infinity forces each $a_n=0$ since $(W_n^2)''$ is a nonzero polynomial times $e^{-nx^2}$. Therefore the projections of the smooth $J$ controls span the entire finite-dimensional missing quotient. Choose finitely many of these smooth controls once and regard their coefficients as Euclidean parameters. The resulting differential is a bounded surjection from a Hilbert space plus a finite-dimensional space, admits a bounded right inverse on the orthogonal kernel complement, and the inverse function theorem proves the asserted nonlinear chart.

This theorem identifies exact independent radial controls for the normalized *Jacobi* phases. Identification of the fully nonlinear nonaxisymmetric immersion residual in those same phase coordinates is a further condition.
