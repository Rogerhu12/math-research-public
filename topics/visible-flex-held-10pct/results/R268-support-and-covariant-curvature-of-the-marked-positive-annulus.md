# R268. Support bounds and second fundamental form of the marked 988d radial development

**Proved.** On the entire 626-cell R261 spatial annulus of the shared 988d curve, the upward unit normal satisfies $n_z>.99674346$, the support function about the common laboratory origin satisfies $X\cdot n>1.18667470$, and $|X|<1.27795923$. The physical polar core at the same unique assigned trial placement has macro Cartesian Hessian below $.493480$ and macro principal curvatures below $.493499$. A separate explicit estimate below relates the curvature throughout the R261 annulus to the covariant Hessian of its original height. The numerical polar curvature bound concerns the core, not the wider R261 annulus.

## Fixed physical placement and support of the whole annulus

Use precisely the R257 refined 988d field whose physical jet SHA-256 is c0a415ba0c14f4547e745039472dd44d989d8a7addc19da345c2c5fc22b569c4 and its R261 spatial development. Write $a=9/500$, $b=1283/5000$, $E=1+w^2$, $\varepsilon=2.55163\,10^{-12}$. R261 bounds the relative induced-metric spectral error by $\varepsilon$, and the R243/R254 derivative enclosure on this particular R257 full field gives $|\nabla_g Z|<.080637865$. In particular $|\nabla_{g_X}Z|\le\eta=.080637865/\sqrt{1-\varepsilon}$. For the upward graph normal, $n_z=\sqrt{1-|\nabla_{g_X}Z|^2}$, because the vertical ambient unit vector's tangent projection is the intrinsic gradient of height.

The 988d polar input uses the six numbers in `parameters/keep-shared-cap/joint-988d-free-equator-axes-cap.json`. Its physical reference mean at $a$ is the binary64 port word $1.2311817630969917$ plus the single binary64 increment $-4.199151577721339\,10^{-11}$. The remaining six nonconstant height coefficients have sum of absolute values below $.000011664055897$. These are read from the original unaltered `inner` return of `keep_extended_taylor_port.cjs`. Since $\sqrt E<1.003$, integration along a fixed material radius shows
$$
 1.21187218<Z(r,\theta)<1.25049135 .
$$
Use the actual $1.02703$ radial-position factor in R261, giving $|Y|\le\rho=1.02703b$ in the same laboratory center. Then
$$
 X\cdot n\ \ge\ Z_{\rm lo}\sqrt{1-\eta^2}-\rho\eta,\qquad
 |X|\ \le\sqrt{Z_{\rm hi}^2+\rho^2}.
$$
Evaluating these expressions with the unrounded directed height bounds gives the assertion. The individually rounded printed heights also give the weaker strict bounds $1.18667469$ and $1.27795924$. The directed source is `joint_spatial_support.cjs`.

## The actual 988d inner core

Keep the exact same binary64 increment as a single translation of the entire core along $z$. Use the six true R255 words in the R239 exact Taylor recurrence to obtain its three Cartesian polynomials. The zero of height is the exact binary word $1.2312483391024878$ plus the sixth true polar change and this one translation. The original `inner` function remains the defining source of the R257 finite Dirichlet words. The `exactCartesianTrace` export instead evaluates the exact core polynomials and all their physical derivatives of orders zero, one, and two at the common rational radius $a$; it preserves the difference between $a$ and the old dyadic evaluation radius.

For a monomial $c x^i y^j$ at radius at most $a$, bound its contribution by $|c|a^{i+j}$ after differentiating. Let $\delta_h$ be the sum of the four resulting bounds for the horizontal differential after subtraction of the exact identity, and bound the Euclidean Cartesian Hessian by summing, over the three coordinate functions $u$,
$$
 \max(\|u_{xx}\|_\infty,\|u_{yy}\|_\infty)+\|u_{xy}\|_\infty .
$$
Exact rational polynomial arithmetic gives $\delta_h<.000019433$, horizontal displacement below $1.2\,10^{-7}$, Hessian norm below $.493480$, and Hessian norm divided by $(1-\delta_h)^2$ below $.493499$. The last number bounds absolute principal curvature on the macro portion of this actual core. Its vertical coordinates lie in $(1.2311,1.2314)$ and horizontal graph slope is below $.015$. Directly expanding all three marked macro Gram terms gives relative error below $2.3\,10^{-20}$. The existing true deep/cuff construction and all four marking disks retain their bound $5.220\,10^{-12}$ after the single translation. These core assertions are evaluated without importing another curve's six controls.

## Covariant Hessian control on the spatial annulus

Retain $L,T,N,A,B,\Omega,c$ of R261. Write $v=\gamma_\theta-\Omega$ and $e=Y_\theta-LT$. In the orthonormal reference base frame of $h=g-dZ^2$, consider the graph in $(\mathcal A,h)\times\mathbb R$. Its reference normal $n_0$ and fundamental form in the $g$ coordinates satisfy
$$
 b^0_{ij}=(\nabla_g^2 Z)_{ij}/\sqrt D,\qquad D=1-|\nabla_g Z|^2.
$$
Identify the horizontal reference frame pointwise with $T,N$ in the plane. The formed reference Cartesian second derivative vectors after subtracting the target $g$ Christoffel terms are $b^0_{ij}n_0$, by the Gauss formula. The radial definition in R261 uses the exact radial base connection $c$. It follows directly from the two torsion equations that the *actual* three such vectors differ from these reference vectors respectively by
$$
 0,\qquad v(BT-AN)-e/r,\qquad Lv\,JT+e_\theta ,
$$
with $J$ counterclockwise quarter rotation, for the indices $rr,r\theta,\theta\theta$. In particular the comparison uses no third radial derivative at a material join.

The complete angular frequency of $EF$ on each radial cell is at most 384. For $|\nabla_g Z|\le.083$, the finite height and radial polynomials have angular frequency at most 192, so $|s_\theta|\le192\sqrt E\, .083$ and $|t_\theta|\le192\cdot .083$ at fixed $r$. As $ED=E-s^2-Et^2$, the logarithmic angular derivative of $(ED)^{-3/2}$ is bounded by $6\cdot192\cdot .083^2/(1-.083^2)<9$. Angular Bernstein and the true cellwise curvature identity of R261 yield
$$
 |v_\theta|\le 1.011\cdot400\, (1.199469\,10^{-9})(b^2-a^2)/2 .
$$
The initial $v$ at $r=a$ is constant, and every quantity differentiated here is smooth in angle. From $A=-st/\sqrt{1-t^2}$, $B=\sqrt{ED}/\sqrt{1-t^2}$, and $|\Omega|\le (1+192\sqrt E\, .083^2/(1-.083^2))/\sqrt{1-.083^2}$, the same bounds give $|(BT-AN)_\theta|<20$. Thus
$$
  |e_\theta|\le(r-a)\bigl(1.003\,\|v_\theta\|_\infty+20\|v\|_\infty\bigr).
$$
Project the three actual second vectors on the *actual* unit normal and use $|n\cdot n_0|\le1$. With $x=.850542\,10^{-12}$ and $v_* =5.11947\,10^{-12}$, the off-diagonal and angular normalized vector errors are bounded respectively by
$$
 e_m=(1.003v_*+x)/a,\qquad e_a=(v_*+1.003\|v_\theta\|_\infty+20v_*)/a.
$$
Consequently the annular principal curvatures satisfy the explicit inequality
$$
 \max_i|\kappa_i|\le
 \frac{\|g^{-1/2}\nabla_g^2 Z\, g^{-1/2}\|_\infty/\sqrt{1-.083^2}+e_m+e_a}
      {1-\varepsilon}.
$$
Here the Hessian norm is the supremum of the spectral norm. The proof uses only continuous second derivatives of the actual spatial map. `joint_radial_spatial_geometry.cjs` encloses that remaining finite Hessian directly from the exact 626-cell jets by radial Bernstein conversion of the three covariant Hessian numerators; it also recomputes an independent gradient, support and radius bound.
