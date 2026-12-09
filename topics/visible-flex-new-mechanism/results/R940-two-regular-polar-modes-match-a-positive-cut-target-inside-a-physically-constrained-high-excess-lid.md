# Two regular polar modes match a positive-cut target inside a physically constrained high-excess lid

This is an actual new profile and a successful numerical two-mode shooting
calculation. It is not an exact Hu flat-tail match or a nonlinear isometric
movie. Both distinctions matter: the outer boundary condition below is imposed
at a strictly positive slope, and the profile parameters are changed during
the shooting refinement.

The final independent ODE residuals are
\[
 (7.84997067349\,10^{-13},\;-9.55235890387\,10^{-12}).
\]
The same returned profile has height \(2.50899045306\), sampled maximum
meridian curvature \(2.40001\), and the closed-reference diameter formula
\(3.93899791821\). These geometry figures are numerical in this result; a
continuous directed enclosure is a separate next calculation. No old
reference certificate is silently transferred to this changed input.

## The changed physical input

Start from the complete outward profile in
[R940: high meridian excess](R940-a-short-high-q-two-mode-core-has-a-complete-outward-reference-with-meridian-excess-above-one-point-seven.md).
Write its normal slope as \(\nu_0\), where
\(w=\nu/\sqrt{1-\nu^2}\) and the actual outward graph has \(u_r=-w\).
The earlier prescribed central eigenfunctions are no longer held fixed.

At the center add
\[
 \nu_{\rm pole}(r)=
 \frac{10^{-5}r}{\sqrt{1+10^{-10}r^2}}\,c(r),\qquad
 c(r)=
 \begin{cases}
  1,&r\le .03,\\
  1-S((r-.03)/.01),&.03<r<.04,\\
  0,&r\ge .04.
 \end{cases}
\]
Here \(S\) is the same smooth step used by the original profile. For
\(r\le .02\) the original slope is zero, so the new slope is exactly
\(w=10^{-5}r\). The pole is a smooth paraboloid and the regular angular
solutions are exactly \(f_j=r^j\) on that disk. The calculation starts at
\(r=.01\) with \((f_j,rf_{j,r})=(1,j)\); normalization is immaterial.

Let \(l\) be the old plateau's left endpoint plus \(10^{-5}\), and \(u\) its
right endpoint minus \(10^{-5}\). With \(t=(r-l)/(u-l)\), set
\[
 E(t)=S(10t)S(10(1-t)),\qquad
 B(t)=(1,\cos2\pi t,\sin2\pi t,\ldots,\cos8\pi t,\sin8\pi t).
\]
The platform change is
\[
 \nu(r)-\nu_0(r)=.005E(t)\,B(t)\cdot a ,
\]
and is zero outside \((l,u)\). The pole change is disjoint from this change.
The actual final coefficients, stored as JSON decimal numbers, are
\[
\begin{split}
a=(&-2.3137854260271675,\; .02986773148852023,\;
 2.752970052177565,\;1.066953357682003,\\
&-1.531711007401234,\;.9894076302294592,\;
 -.05719386927463076,\;.8469844317934072,\;
 -.5426711787759994).
\end{split}
\]
This is a different full metric and a different reference from the locked
high-q central profile.

## What was actually matched

For \(m=j^2\), \(p=rf_r\), and
\(\kappa=r\nu_r/(\nu(1-\nu^2))\), the radial equation is
\[
 f_r=p/r,\qquad
 p_r=((1-\kappa)p+m\kappa f)/r.
\]
The regular polar line is integrated forward to \(l\). At the actual
outer cut
\[
 r_c=.9978126519505377,\qquad w(r_c)=10^{-6},
\]
the explicitly specified line is \(p/f=m\), for \(j=2,3\). This line is
integrated backward to \(u\). It has not been identified with the
Dirichlet-to-Neumann line of an infinite flat tail.

Inside the controlled platform, use \(y=\log r\), \(V=f/r^m\), and
\[
 Z=w r^{2m-1}V_y,\qquad P=w r^{2m-1}/p_0.
\]
After dividing \(Z\) by the constant \(p_0\), the exact system is
\[
 V_y=(Z/p_0)/P,\qquad
 (Z/p_0)_y=-m(m-1)PV.
\]
This avoids differentiating a small positive slope in the optimization.
The midpoint transfer uses the exact exponential of the constant
two-by-two coefficient on each subinterval, with its exact control
derivative; normalized states prevent overflow. The residual is the
oriented wedge of the propagated unit line and the backward target unit
line.

## Returned computation

The physical optimization used nine controls and 513 constraint sites:
\(0.965\le\nu\le0.99985\) on the platform,
\(|\nu_r|\le2.48\), and full height at most \(2.55\). Other portions of the
profile were included in the height. Eighteen starts were permitted; the
thirteenth actual start reached both line conditions and the run stopped
there. Failed and infeasible preceding returns are retained in the output.

The 384-panel optimizer returned height \(2.50897454523\) and squared line
residual \(7.96426\,10^{-19}\). Its coefficients were then updated at 768
and 1536 panels. Two further accepted updates used the full smooth ODE and
its variational equations directly. Thus the intermediate panel residuals
are not offered as a frozen-parameter convergence test for the research
completion standard.

The final independent check used 16,385 full-profile radial sites, 8,193
platform sites, and a separate full smooth ODE with twice the maximum-step
resolution. It returned:

| Quantity on the final actual profile | Value |
| --- | ---: |
| Full height by independent quadrature | 2.508990453058691 |
| Closed diameter formula at that height | 3.938997918203369 |
| Maximum sampled normal slope | 0.9998471533192451 |
| Maximum sampled meridian curvature | 2.40001 |
| Maximum sampled parallel curvature | 2.286838818469447 |
| \(j=2\) independent projective residual | \(7.84997067349\,10^{-13}\) |
| \(j=3\) independent projective residual | \(-9.55235890387\,10^{-12}\) |
| Two residual-Jacobian singular values | 32.7979629538302, 0.08771396534808251 |

The nonzero smaller singular value is useful numerical evidence that both
line conditions can be adjusted independently. It is not a validated
implicit-function theorem, an all-angular inverse, or a nonlinear branch.

## Reproduction and actual receipts

Successful trigger: **b553fd30268f432f3c48e2f323af7727187f257d**.  
Actual run/job: **48312120665 / 148331736869**.

Source:
`scripts/r940_shoot_regular_polar_modes_through_physically_constrained_high_excess_lids.py`
at blob **d73c4183a0da94a762b503aeeec0a62f9d93a727**.

Configuration:
`computations/20261209-regular-polar-shooting-in-physically-constrained-high-excess-lids.json`
at blob **43f74d1742f89d78db8c01768b4687b25a6aa624**; SHA256
**9605a417817e22aace6b037bc77988000a0ac9e2f9e487518dc0550d99ae6a2f**.

The native receipt also checks the original profile source
**c6d048d634038f0ee6d3f8881309b76d9f445862** and parent configuration
**4eb64bd284c82be083bb9c8daee0bd1c6f417d21** against Git blobs.

Artifact **16291675659**, 427,603 bytes, SHA256
**c296b2c948d1d9e3c92a5041b6305698776c59e4f4f9d2dc994a75babfdbe15c**.
The actual coefficient/profile NPZ is 436,976 bytes, SHA256
**5bc11dbe3cc853a1415b5a543ec5a9035e5e2c1c03aa4ae8a3888529b4b739e5**.
The summary SHA256 is
**1274738e0bc19087fe7c30ce38bd7b01ad7457598274591fdeaac3bb336b6088**.
Scientific runtime was 36.918094451 seconds. Outputs stay in the native
artifact, rather than being copied into the topic tree.

The first run **48311528666 / 148329665817**, trigger **cd97eb3f**,
completed the two boundary lines and its first optimization, then failed
while serializing a NumPy boolean. Artifact **16288866513** retains its
failure receipt. The subsequent source change converts that scalar to a
Python boolean; it does not fabricate a result from the failed run.

## What remains on this new route

The same full profile still needs a continuous reference-geometry proof,
the actual outer flat-tail line, full-field amplitude pricing, and the
regular-pole version of the nonlinear argument. A finite-amplitude
nonaxisymmetric isometric embedding and its one fixed metric must then
meet the complete closed-family reach and displacement tests. This result
does not replace any of those obligations.
