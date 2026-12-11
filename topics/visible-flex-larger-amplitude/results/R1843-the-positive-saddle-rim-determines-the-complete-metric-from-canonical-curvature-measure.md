# Curvature measure determines the complete metric of the true low saddle shoulder

**Status.** Proved for the two-mirror shoulders with the actual low saddle and belt boundary jets. In the normalized quarter rectangle, its capacity and its signed Gaussian-curvature measure determine the entire metric, including its scale. The positive geodesic curvature of the saddle rim supplies a coercive boundary condition. We give a uniform metric stability bound and a material correction preserving the two genuine spatial jets. No small full curvature-measure residual or full quantitative free tube is claimed for an existing computed movie.

## Geometry of the two boundary conditions

Keep the chamber and orientations of [R1839](R1839-harmonic-area-coordinates-and-full-metric-tests-on-the-actual-mirror-shoulder.md). Write $U=0$ at the belt, $U=1$ at the disk, and $0\le V\le1$ from one mirror to the other. Let $C$ be the capacity of this quarter, so the capacity of the full shoulder is $4C$. The harmonic fields satisfy $dV=*dU/C$. In this chart the metric has the form
$$
 g=e^{2\omega}(dU^2+C^2dV^2),\qquad h=e^{-\omega}=|\nabla_g U|.
$$
The assumptions below are smoothness up to each rim from the shoulder side, reflection regularity at both mirror lines, continuous time dependence in the spatial norms used, and agreement in the original material coordinates with the genuine spatial boundary two-jets. The exact comparison only needs the differentiability in its displayed identities. The explicit correction at the end is stated for smooth boundary clocks.

The curve $U=i$ has positive-unit tangent $T=e^{-\omega}\partial_V/C$. By the Levi-Civita formula its signed geodesic curvature in the unit direction $e^{-\omega}\partial_U$ is $-e^{-\omega}\partial_U\omega=\partial_U h$. At the belt this curvature vanishes. Its genuine metric is $dX^2+dY^2$ and the material rim is a straight coordinate line in this metric. At the disk the $+U$ direction points into the disk. Its metric is $(1-\kappa r^2)\,dr^2+r^2dq^2$, so the signed curvature of its radius-$R$ circle in this direction is the positive constant
$$
 k_D=\frac1{R\sqrt{1-\kappa R^2}},\qquad R=6/5,\quad\kappa=1/36.
$$
Only the boundary metric and its first derivatives enter these curvature calculations, all fixed by the spatial jets. Thus $h_U=0$ at zero and $h_U=k_D$ at one. Evenness gives $h_V=0$ on both mirror sides.

Let $\mu$ denote the density of the signed measure $K\,dA$ in $dU\,dV$, where $K$ is the true world Gaussian curvature. Put $\Delta_C=\partial_U^2+C^{-2}\partial_V^2$. The conformal curvature equation and all four boundary conditions read
$$
 -\Delta_C\omega=\mu/C,\qquad
 \omega_U(0,V)=0,\quad \omega_U(1,V)=-k_D e^{\omega(1,V)},\quad
 \omega_V(U,0)=\omega_V(U,1)=0 .
$$

## Uniqueness and an explicit stability bound

Suppose two actual shoulders have equal $C$ and equal canonical signed curvature measure. Their difference $w=\omega_t-\omega_0$ is harmonic. At the disk it obeys $w_U+\beta(V)w=0$, where
$$
 \beta(V)=k_D\int_0^1\exp\big((1-s)\omega_0(1,V)+s\omega_t(1,V)\big)\,ds>0 .
$$
The other conditions are homogeneous Neumann. Integration against $w$ gives zero for the sum of the nonnegative Dirichlet energy and $\int\beta w^2$ on the disk edge. Hence $w=0$. This determines the full tensor. Conversely equal marked metrics give equal capacity and equal canonical curvature measure. Equality of hard boundary clocks and material jets then follows as below. Smooth variation in time of the harmonic coordinates gives a single material movie.

A stable version also permits different capacities. Set $\Delta_0=\Delta_{C_0}$ and take any finite upper bound $\epsilon$ on
$$
 \left\|\mu_t/C_t-\mu_0/C_0\right\|_\infty
   +|C_t^{-2}-C_0^{-2}|\,\|\partial_V^2\omega_t\|_\infty .
$$
This bounds $|-\Delta_0 w|$ on the fixed unit square. Choose $\beta_*>0$ no larger than the minimum of the displayed Robin coefficient. For example one may bound both conformal factors below at the disk edge and multiply the lesser bound by $k_D$. The barriers
$$
 \pm B(U),\qquad B(U)=\epsilon\big((1-U^2)/2+1/\beta_*\big)
$$
give
$$
 \|w\|_\infty\le(\tfrac12+1/\beta_*)\epsilon .
$$
Indeed $-\Delta_0 B=\epsilon$, its three Neumann conditions hold, and $B_U+\beta B\ge0$ on the remaining edge. Testing the positive parts of $w-B$ and $-w-B$ against their differential inequalities proves the bound, including the rectangle's corners.

There is a derivative-free identity for each nonconstant cosine coefficient of $\omega$. For $\psi_{mn}=\cos(m\pi U)\cos(n\pi V)$ and integers $m,n\ge0$, integrate the curvature equation twice by parts using the zero normal derivative of this test. The result is
$$
 \int\psi_{mn}\,K\,dA-k_D\int_{\mathrm{disk\ rim}}\psi_{mn}\,ds
 =C\pi^2(m^2+n^2/C^2)\int_{[0,1]^2}\psi_{mn}\omega\,dU\,dV .
$$
The rim integral uses the actual quarter arc and its true harmonic label. The test with $m=n=0$ gives $\int K\,dA=\pi/(2\sqrt{1-\kappa R^2})$ on every actual quarter. For a known $C$, all nonconstant cosine coefficients together determine $\omega$ up to a constant if the curvature and rim measures in this formula are known. The positive disk arc length $C\int e^{\omega(1,V)}dV=\pi R/2$ fixes the constant. A finite number of moments alone does not establish the uniform curvature residual used in the barrier estimate.

## Turn canonical closeness into a registered physical comparison

The raw material coordinates on both shoulders extend their true port positions and two-jets. There is one fixed material basepoint at each rim on the first mirror. Write $\psi_i(V)$ for the target canonical angle of the **same** rim material point as initial angle $V$ on side $U=i$. It is fixed by physical arclength from that mirror:
$$
 C_t\int_0^{\psi_i(V)}e^{\omega_t(i,v)}\,dv
 = C_0\int_0^V e^{\omega_0(i,v)}\,dv .
$$
Both sides have the same value at $V=1$ because the two true rim lengths are fixed. When $C$ and $\omega$ coincide, each $\psi_i$ is the identity.

For an approximate canonical comparison take bounds
$$
 E=\|\omega_t-\omega_0\|_\infty,\qquad
 c=|\log(C_t/C_0)|,\qquad M=\|\nabla_{U,V}\omega_t\|_\infty .
$$
Putting $d=\max_i\|\psi_i-\mathrm{id}\|_\infty$ gives
$$
 d\le (e^{E+c}-1)\max_i e^{\operatorname{osc}_V\omega_t(i,\cdot)} .
$$
For this estimate compare the two arclength primitives at $V$, then use the minimum target density to bound their inverse-coordinate difference. Differentiation shows $\|\log\psi_i'\|_\infty\le E+c+Md$ and $\|\log a_i\|_\infty\le E+Md$ where $a_i=(C_t/C_0)\psi_i'$.

Here is exactly which two jets must be restored on the edge. Express the identity of the raw material coordinates from the initial to the target conformal rectangle as $(U,V)\mapsto(U',V')$. With flat complex coordinates $U+\mathrm{i}C_0V$, $U'+\mathrm{i}C_tV'$, this map satisfies the Cauchy-Riemann identities through their first derivatives on the edge. On a genuine common-metric open collar it is conformal there. If only the spatial two-jets have been prescribed, the two raw metrics and their first derivatives agree on the edge. In the initial conformal chart, the pullback target metric thus differs from the initial one by a tensor with zero value and zero first derivatives there. Dividing out the target conformal scale, the traceless metric distortion of the raw identity and its first derivatives vanish on the edge. Equivalently its orientation-preserving complex map has vanishing Beltrami coefficient and vanishing first derivatives of that coefficient there. This follows directly from $\mu=(E_g-G_g+2\mathrm{i}F_g)/(E_g+G_g+2\sqrt{E_gG_g-F_g^2})$ for the induced planar metric in equal-scale real coordinates, where $F_g$ is the mixed entry. Thus differentiating the Cauchy-Riemann relations once is justified at the edge in either case.

The restrictions $U'=i$, $V'=\psi_i(V)$ then give on that edge
$$
 U'_U=a_i,\quad U'_V=0,\quad V'_U=0,\quad V'_V=\psi_i',
$$
and
$$
 U'_{UU}=U'_{VV}=0,\quad U'_{UV}=a_i',\qquad
 V'_{UV}=0,\quad V'_{VV}=\psi_i'',\quad V'_{UU}=-\psi_i''/C_0^2 .
$$
In the exact comparison the canonical identity has these jets. Composing with the inverse actual target chart therefore reproduces the identity through two derivatives in the raw material coordinates, including on the flat belt panels.

For the approximate case the following extension meets these same jets, with controlled first-derivative cost. Put $B(U)=10U^3-15U^4+6U^5$. Start with
$$
 U'=U,\qquad V'=(1-B(U))\psi_0(V)+B(U)\psi_1(V).
$$
Near each endpoint $i$ add $(U-i)\chi_i(U)(a_i-1)$ to $U'$ and $-(U-i)^2\chi_i(U)\psi_i''/(2C_0^2)$ to $V'$. Take disjoint smooth collar cutoffs equal to one near their endpoints. With $\chi_i(U)=\chi(|U-i|/\delta)$ for a fixed compact cutoff on the unit interval, set $J=\sup|\chi(z)+z\chi'(z)|$. This supplies the displayed two jets exactly. Reflection across each true mirror gives $\psi_i''=0$ at the ends of that mirror interval and the corresponding even or odd extension in the full annulus. The sides therefore map to themselves. Taking $\delta$ small makes all first derivative terms containing $\delta a_i'$, $\delta\psi_i''$, or $\delta^2\psi_i'''$ arbitrarily small. Compact smooth physical families allow one choice of widths for all $t$.

Write $D=\operatorname{diag}(1,C_0)$. For any $\zeta>0$, such collars yield a map $\Theta=(U',V')$ satisfying $\|\Theta-\mathrm{id}\|_\infty\le d+\zeta$ in Euclidean length and
$$
 \|D(D\Theta-I)D^{-1}\|_\infty\le d_1
 :=J\max_i\|a_i-1\|_\infty+\max_i\|\psi_i'-1\|_\infty
   +(15/4)C_0 d+\zeta .
$$
The matrix norm here is the Euclidean operator norm. The third term uses $\max |B'|=15/8$ and $\|\psi_1-\psi_0\|_\infty\le2d$. If $d_1<1$, injectivity follows from the first-derivative estimate on this convex rectangle (after the constant linear scaling $D$). The map sends each boundary side onto itself, and its positive Jacobian and the boundary degree give a global diffeomorphism.

The ratio of the corrected target form to the initial one in every tangent direction then belongs to
$$
 \left[e^{-2H}(1-d_1)^2,\ e^{2H}(1+d_1)^2\right],
 \qquad H=E+M(d+\zeta)+c .
$$
This is the squared singular-value estimate for the flat coordinate change with both diagonal scales, times the conformal factor ratio evaluated at the correct target point. It also bounds each mixed Gram discrepancy in units of the square root of the product of the two initial squared tangent lengths. Composing the actual physical charts with $\Theta$ gives the correct material boundary jets and leaves each physical image unaltered. Thus independent quantitative control of capacity, the true canonical curvature density, and the derivative constants above would yield a whole registered Gram certificate. The original low-saddle hard labels carry their displacement through the correction. The free curvature bound of R1831 is a separate geometric requirement on these same physical images.
