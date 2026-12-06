# Actual full positive-cap reflection error in a spectral trace normalization

Work on each true turning circle of the degree-96 physical field of SHA-256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, in the R498 Hilbert space $L^2(a_0\,d\phi)$ and its even threefold sector. Use the raw outward conormal of the full cap, including its exact R484 pole. Let $s=L_0/q_0^2$. The [whole-cap comparison](2026-12-06-e68bc6c3-R498-whole-positive-cap-form-in-the-curvature-angle.md) gives
$$
 D_-(s)\preceq\Lambda\preceq D_+(s)
$$
as forms on the full trace space. In these functions use the true continuous $k(t)$ multiplying the cellwise radial comparison coefficients. The directed constant-coefficient transfers on a fixed mesh enclose their values at the tested spectral points. No inference about the order as $s\to\infty$ is made from extending a fixed first rectangular cell to arbitrarily high frequency.

The lower function is bounded below by $D_-(0)>-\infty$, by the zero-trace reserve and variational monotonicity. The upper function is $O((1+s)^{1/3})$. Indeed $0\le k(t)\le C t$ over the length-$L$ positive collar because the true curvature is smooth there and vanishes at zero. Test the upper variational problem with $\max(0,1-t/\delta)$, where $\delta=\min(L,(1+s)^{-1/3})$. The derivative energy is $O(1/\delta)$ and the angular potential costs $O(s\delta^2)$, with bounded coefficients on this fixed collar. This growth gives the usual $H^{1/3}$ trace form domain for every reference operator $T$ constructed below.

Let $a,b$ denote the following lower and upper endpoints for the full form on eigenorder $j=1120$, rounded outward from the [integer physical-layer receipt](2026-12-06-e68bc6c3-R498-physical-turning-layer-form-receipt.json).

| True turn | $a$ | $b$ | $e_0$ | Upper bound on the full reflection error |
|---|---:|---:|---:|---:|
| South | 446.5221 | 447.3178 | .000446 | .000893 |
| North | 300.7311 | 301.1931 | .000384 | .000769 |

At this eigenorder replace $D_-,D_+$ by $a,b$ respectively, which enlarges the bounding interval. The order is in the Neumann Sturm spectrum in the true curvature angle. Denote the new spectral midpoint and half-width by $m,d$. At the selected eigenorder put $T=m=(a+b)/2>0$. On the complementary spectrum put
$$
 T=\max\{(1+s)^{1/3},d/e_0\}.
$$
This is an explicit spectral operator comparable to $(1+s)^{1/3}$ on the whole circle; the finitely many selected entries do not affect its form domain. Both the actual reflection and its comparator use this same normalization. Put
$$
 A=T^{-1/2}\Lambda T^{-1/2},\quad M=m/T,\quad V=(d/T)^{1/2},
 \qquad {\cal R}_A=(A-iI)(A+iI)^{-1}.
$$
All three operators are bounded in the boundary Hilbert space, and $A,M$ are self-adjoint. The resolvent uses the raw $\Lambda$; subtracting a ground-state boundary multiplier is unnecessary here. The Loewner bounds give $A=M+VKV$ for a self-adjoint contraction $K$. In fact the Hermitian form $A-M$ defines a bounded form of norm at most one on the closure of $\operatorname{ran}V$ by polarization, with zero extension on its orthogonal complement.

Define
$$
 e=\sup_s\frac{dT}{T^2+m^2},\qquad \delta_*=\sup_s\frac{d}{\sqrt{T^2+m^2}}.
$$
On the complementary spectrum both are at most $e_0$. At the selected entry $e=(b-a)/(2(a+b))$ pointwise, and the corresponding pointwise $\delta$ is $\sqrt2$ times this number. Hence globally $e\le e_0$, $\delta_*\le\sqrt2 e_0<1$. Since $\|V(M+i)^{-1}V\|\le\delta_*$, the resolvent identity yields
$$
 {\cal R}_A-{\cal R}_M
 =2i(M+i)^{-1}V\,[I+K V(M+i)^{-1}V]^{-1}K V(M+i)^{-1},
 \qquad
 \|{\cal R}_A-{\cal R}_M\|\le\frac{2e_0}{1-\sqrt2 e_0}.
$$
Here the two outside factors each have norm $\sqrt e$. This proves the table for **all** incident traces, including every off-diagonal output of the true cap. In the direct sum of both boundary spaces the operator-norm error is smaller than $.000893$. A unitary two-ended middle scattering operator in these precise traces would preserve that error when composed on the left. If only the current physical Cauchy relation is available, the error statement for the two caps still holds without assuming that the middle relation defines such an operator on the whole space.

Changing $T$ changes both the central scattering and the norm of a jump. For example, for two equivalent normalizations on the same raw Cauchy data $(h,p)$, set $z_\pm=T^{-1/2}p\pm iT^{1/2}h$, $C=(T')^{-1/2}T^{1/2}$, $D=(C+C^{-*})/2$, $E=(C-C^{-*})/2$. Then $z'_\pm=D z_\pm+E z_\mp$. If a complete old unitary relation is $z_-=Uz_+$, its expression in the new traces is $(E+DU)(D+EU)^{-1}$. The polar decomposition of $C$ gives $\|D^{-1}E\|<1$ for equivalent trace forms. A previously observed physical finite matrix or a gap in unrelated labels cannot be used as the inverse of this new whole operator. The reference here deliberately changes the normalization away from the selected eigenorder. It yields the absolute cap errors above and does not bound the condition number of the coupled middle problem.

[Integer check](2026-12-06-e68bc6c3-R508-spectral-cap-reflection-norms.mjs) · [Short receipt](2026-12-06-e68bc6c3-R508-spectral-cap-reflection-receipt.json)
