# The radial area distribution of harmonic measure on one fixed annular metric

Let the comparison metric be $g=m(t)^2dt^2+D(t)^2(d\theta+c(t)dt)^2$, with the two ends ordered. Keep those same functions for every comparison. The material area coordinates in [R933](R933-two-positive-area-coordinates-and-the-complete-fixed-metric-defect.md) use prescribed marginal densities. The scalar area correction in [R935](R935-a-physical-area-correction-on-the-complete-marked-sphere-and-a-calibrated-material-density.md) controls the total physical area. Here the coordinate used to measure the distribution is determined by the **physical metric** through a boundary value problem. The [R934 Dirichlet test](R934-dirichlet-energy-of-the-two-full-marked-boundaries.md) and the [R937 harmonic moment estimates](R937-quantitative-harmonic-area-moments-under-arbitrary-annular-registration.md) provide the energy and error estimates used below.

## Distribution bound under arbitrary registration

Write $u_h$ for the harmonic function of the physical metric with constant boundary values zero and one. Define $\nu_h$ as the distribution of $u_h$ under physical area normalized to mass one. Define $\nu_g$ likewise. The maximum principle puts both on $[0,1]$. In the target coordinates, for $B=\int m/D\,dt$ one has
$$
 u_g(t)=B^{-1}\int_{t_-}^t m/D\,dt,\qquad
 d\nu_g(u)=\frac{D(t(u))^2}{\int_0^1D(t(v))^2\,dv}\,du .
$$
This density depends on the entire frozen radial profile. A boundary-preserving pullback of $h$ leaves $\nu_h$ unchanged. If the requested comparison interchanges the two labelled ends, the harmonic argument must also be reflected by $u\mapsto1-u$.

Suppose a registration gives $(1-\eta)g\le h\le(1+\eta)g$, $0\le\eta<1$. Put $k=\sqrt{(1+\eta)/(1-\eta)}$, $s=\eta/\sqrt{1-\eta^2}$, $C_g=2\pi/B$ and $R=\max D/\sqrt{\int_0^1D(t(v))^2\,dv}$. Then
$$
 W_1(\nu_h,\nu_g)\le\frac{k-1}{k+1}+\frac{Rs}{\pi}.                    \tag{1}
$$
Here $W_1$ has transport cost $|v-w|$. To see the normalization constant, let $P$ denote normalized target area and let the physical density relative to unnormalized target area be $l\le b\le H$, with $l=1-\eta,H=1+\eta$. Its normalized density relative to $P$ is $b/\bar b$. If $l<H$, the chord majorant of the convex function $|b-\bar b|$ gives
$$
 \tfrac12\int|b/\bar b-1|\,dP
 \le\frac{(H-\bar b)(\bar b-l)}{\bar b(H-l)}
 \le\frac{\sqrt H-\sqrt l}{\sqrt H+\sqrt l}.
$$
The last maximum occurs at $\bar b=\sqrt{lH}$. For $l=H$ the variation is zero. For every real 1-Lipschitz $f$ on $[0,1]$, the oscillation of $f(u_h)$ is at most one. Changing the averaging measure from normalized physical to normalized target area thus costs at most the displayed total variation. Changing $u_h$ to $u_g$ under the latter measure costs at most $Rs/\pi$ by the scalar energy displacement and zero-trace Poincaré bounds of the linked R937 result. Taking the supremum over these tests proves (1). Equivalently, on an interval $W_1=\int_0^1|F_h(z)-F_g(z)|\,dz$. Indeed integration by parts gives $-\int f'(F_h-F_g)$ and the supremum is attained by taking $f'=-\operatorname{sign}(F_h-F_g)$ almost everywhere.

For a conforming trial $U$ with the true end traces, set $U^*=\min(1,\max(0,U))$. For an upper bound $e_U$ on $E_h(U-u_h)$, the same proof gives
$$
 W_1((U^*)_\#(dA_h/A_h),\nu_g)
 \le\frac{k-1}{k+1}+\frac R\pi
       \left(s+\sqrt{k e_U/C_g}\right).                                \tag{2}
$$
Clipping fixes $u_h,u_g$ and cannot increase pointwise distance to either one. The error term follows by using $E_g(U-u_h)\le k e_U$ under the target norm. Alternatively the scalar factor in parentheses is at most $\sqrt{kE_h(U)/C_g-1}$ whenever this radicand is nonnegative under the comparison, by energy orthogonality in the target affine class. A negative certified radicand already contradicts the comparison. These bounds use the same conforming trial interpretation as the linked R937 proof. No angular trial enters (2) if a different reliable scalar energy error bound is available.

## A physical direction from one measured distribution

A finite rule can choose a smooth function $f$ with $\sup|f'|\le1$ from the discrepancy of its two cumulative distributions. Preserve this witness and the target while differentiating. If $U$ overshoots its end values, take a globally Lipschitz extension constant outside $[0,1]$. Smoothly tapering the slope to zero at both ends preserves differentiability, including at a clipped value. For exact harmonic measure set
$$
 J_f(h)=A_h^{-1}\int f(u_h)\,dA_h-\int f\,d\nu_g .
$$
Each such real observation is bounded above by $W_1$. For the exact slope of a chosen finite test, solve one zero-trace adjoint
$$
 \int dp^{\mathsf T}h^{-1}dv\,dA_h
 =A_h^{-1}\int f'(u_h)v\,dA_h .
$$
Writing $H=h^{-1}$, $z=Hdu_h$, $w=Hdp$ and $\bar f=A_h^{-1}\int f(u_h)dA_h$ yields
$$
 \dot J_f=\int\left[
 \frac{f(u_h)-\bar f}{2 A_h}H
 +\operatorname{sym}(wz^{\mathsf T})
 -\tfrac12(dp^{\mathsf T}z)H\right]:\dot h\,dA_h .
$$
This follows by differentiating the area integral including its denominator, then using the adjoint in the variation of the harmonic equation. The frozen target integral has zero variation. For an actual Cartesian displacement $Z$, substitute $\dot h_{ij}=X_i\cdot Z_j+Z_i\cdot X_j$. A direction that reduces $J_f$ need not reduce the supremum over all $f$. Re-evaluating the whole finite distribution, the fixed material Gram matrices and the shell geometry tests what the proposed physical update accomplished. Evaluating a finitely sampled distribution without quadrature and harmonic error bounds does not establish an exclusion under (1) or (2).
