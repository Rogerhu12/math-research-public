# R355 — 两层同一 Smyth 度量的完整有限可动帽：全域误差、严格下降和孤立圆盘 reach

登记：2026-11-29，Astra-visible-flex-3f95e8ce-20261129。来源为提交 `59519e09e1042fc46422522d180e061c8aadedfa` 的真实 V8 计算；完整消费者 SHA-256 为 `723f18c562c91e1dae13ceff11062ce4a44280fb6b65493c39639ae26f0045ab`。根会话逐段审核生成器、精确整数消费者和下面的几何论证，short_tail_extension 独立复核。这里登记的是完整有限空间曲面的连续证，不把浮点标量方程残差替代第一基本形式；未声称执行过尚不存在的 GitHub Actions 复跑。

**结论。** 以下两个完整、含极点与边缘的 $C^2$ 嵌入圆盘使用同一解析目标度量、同一非零边值设计。实际全域相对 Gram 上界分别严格小于 $6.067\times10^{-9}$ 与 $5.868\times10^{-12}$；粗层的单点严格下界大于细层全域上界的 948 倍，所以这是实际最大误差的严格下降。孤立圆盘的双侧 reach 分别至少 $.59$ 与 $.63$。本条不把这些界迁移到尚未认证的闭合桥，也不把 R352 未定量的存在邻域认作已经包含边值振幅 $.004$。

## 1. Fixed problem and actual fields

Fix the same analytic Smyth metric $g=R^2 e^{2\lambda}(dt^2+t^2du^2)$ with $R=1.994,\eta=-1.86,\xi=.0645$, and the same nonzero material boundary datum $\rho-\rho_0=.004\cos(3u)$ at $t=1$. The Dirichlet reference center is $(0,0,.65)$, with unperturbed pole height 1.86. Both calculations use the nonlinear scalar disk and its radial three-dimensional Gauss–Weingarten reconstruction. The following two *literal finite spatial maps* have been checked on their entire disks, including the pole and rim.

| Scalar harmonics/bands | Native spans / threefold harmonics | Whole relative Gram upper | Witness lower | Whole $|\kappa|$ upper | Isolated disk reach lower |
|---|---:|---:|---:|---:|---:|
| 7/8 | 64 / 24 | $6.067\,10^{-9}$ | $5.5654848\,10^{-9}$ | 1.667 | .59 |
| 11/12 | 128 / 40 | $5.868\,10^{-12}$ | $3.18271\,10^{-12}$ | 1.565 | .63 |

The coarse field SHA-256 is `a7a8bf2e1c80a0c439f1a66209960262a6dbc0dffc90537faf972b9cb0d75c6a`. Its witness is the $G$ diagonal at $(t,u)=(3/8,\pi/3)$. It exceeds the *whole fine-disk* upper bound by a factor greater than 948; this is a strict decrease of the actual maximum errors. The fine field SHA-256 is `5515800534dd84bb919d8dc976282636f68ec00c8a6ed2e867d3537c70d14544`. Its single-diagonal lower witness is at $(1/4,\pi/3)$.

| Complete geometry | Coarse | Fine |
|---|---:|---:|
| $W\cdot N$ lower | 1.00048 | 1.01492 |
| Norm upper | 1.861981 | 1.861981 |
| Mixed-arm bound upper | 3.517852 | 3.513867 |
| Height lower | .85283365 | .85283365 |
| $\det(X_{xy},X_{u,xy})/t^2$ lower | 1.10053 | 1.10053 |
| Distance from corresponding sphere point upper | .043 | .043 |
| Inward boundary geodesic curvature numerator lower | .10829 | .10829 |

## Literal map

At the native radial nodes export the *physical position*, its $t$ derivative, and its $tt$ derivative as threefold cylindrical cosine/sine coefficients. Between consecutive nodes interpolate each *position* coefficient by the unique quintic with these two endpoint 2-jets. All binary64 coefficients are interpreted as exact dyadics. This definition extends every angular circle and includes all the retained harmonics. The central position is axial, the only nonzero first jet is $R e_r$, and the only nonzero second jet is axial and independent of $u$. Consequently the first span in Cartesian material coordinates is a Cartesian quadratic plus $O(t^3)$ with its first two derivatives $O(t^2)$ and $O(t)$ after subtracting that quadratic. The pole is genuinely $C^2$. The finite Fourier sum also gives locally Lipschitz second derivatives. Different radial quintics have literally the same prescribed value and two derivatives at their shared knots.

The metric, normal, and second form are obtained by differentiating this *single position map*. The transported angular frame and the scalar Darboux residual are never substituted for $X_u$. The input use of the solved second form to generate the native radial jets is immaterial to the position-map verification.

## Arithmetic over the radial and angular continuum

The consumer decodes every source word into a signed integer over a common exact power of two. The coarse/fine common exponent sizes were 139/144 bits. The six radial Bernstein controls are exact rational linear combinations of the literal two-jets and the rational span length. Angular cosine coefficients become real balanced Laurent rows, and sine coefficients become purely imaginary rows. All vector operations use the rotating cylindrical basis and its derivatives. For instance $\partial_u(r,b,z)=(r_u-b,b_u+r,z_u)$.

Products use exact integer Laurent convolution and the exact Bernstein product weights $\binom d i\binom e j/\binom{d+e}{i+j}$. Packing each finite Laurent row into one integer only accelerates the convolution. The balanced radix exceeds twice the largest possible absolute coefficient of the full signed radial sum; the code derives this bound from the integer row maxima, support lengths, degrees and binomial weights, and checks the final signed unpack remainder. Thus all source-polynomial arithmetic is exact. A radial Bernstein enclosure takes the extrema among control rows; within each row the nonconstant angular harmonics are bounded by the sum of their absolute Laurent coefficients. For a positive radial denominator, the quotient is a convex combination of the ratios of numerator and denominator Bernstein rows. At $t=0$ any zero denominator control must have an identically zero numerator row before it can be discarded.

For the analytic metric, the consumer uses outward fixed-point intervals with denominator $2^{170}$. At the center the radial Gauss equation in $v=t^2$ gives
$$4j^2 [v^j]\lambda=[v^{j-1}](-\eta^2 e^{2\lambda}+4\xi^2v e^{-2\lambda}).$$
On $|v|\le1/16$ the corresponding radial integral maps the sup-norm ball $.1$ strictly into itself with contraction constant $<.14$. Cauchy's estimate gives $|[v^j]\lambda|\le .1(16)^j$. The first 48 coefficients and a uniform derivative tail on the complex $t$-circle of radius $1/32$ enclose all needed jets for $0\le t\le1/8$. Beyond $1/8$ a 14th-order interval Taylor step, with the next coefficient bounded over the entire small cell, propagates $\lambda,\lambda'$. The analytic disk comparison implies $|\lambda'|\le1.84t$ and $|\lambda''|<6$. These give the input cell bounds for the Taylor remainder. The same recurrence supplies outward Bernstein coefficients plus uniform remainder for $a^2=R^2 e^{2\lambda}$ and $t^2a^2$ over each native span. The fixed-point exponential uses 90 terms with an explicitly bounded tail.

Writing $T=X_t,U=X_u$, the proof subtracts $a^2$ from $T\cdot T$ and $t^2a^2$ from $U\cdot U$ *before* bounding the angular or radial range. The off-diagonal numerator is $T\cdot U$. On the first span $U/t$ is recovered exactly by Bernstein division, giving a regular pole test. These three relative bounds give the row-sum upper bound for the symmetric two-by-two relative Gram operator. The lower witnesses use exact cosine signs on the indicated reflection axis and an outward interval for the one radial target value.

## Shape, embedding and isolated reach

The first-form estimate gives uniform immersion. The curvature check uses the covariant Hessian of the position in the orthonormal frame of the *reference* conformal metric,
$$
 a^{-2}(X_{tt}-\lambda'X_t),\qquad
 a^{-2}\big((tX_{tu}-X_u)/t^2-\lambda'X_u/t\big),\qquad
 a^{-2}\big((X_{uu}+tX_t)/t^2+\lambda'X_t\big).
$$
Its normal projection gives the actual second fundamental form, since the subtracted connection terms are tangent to the finite immersion. Each $\lambda'$ interval is centered before forming the exact polynomial differences. Removable powers of $t$ cancel by rational Bernstein ratios, including the first span. If the three vector norm bounds are $A,B,C$ and the Gram error is $e$, then $\max(A+B,B+C)/(1-e)$ bounds every absolute principal curvature.

The whole height exceeds .80. Thus $W=X-.79e_z$ on these disks. The exact oriented triple product of $X_t,X_u,X-.79e_z$ divided by $t$, together with the first-form area upper bound, yields the displayed lower support. The positive normalized horizontal azimuth determinant prevents a zero horizontal position or an angular critical point for every $t>0$. Near the pole the positive tangent $R e_r$ gives angular degree one. Homotopy in $t$ preserves that degree, so each material circle has globally one-to-one angular coordinates. The central perspective projection from $.79e_z$ has positive Jacobian, hence its projected radius strictly increases at fixed azimuth. This proves full disk embedding.

For each outer rim the consumer encloses
$$
 (T\cdot U)(X_{uu}\cdot U)-(U\cdot U)(X_{uu}\cdot T)>0.
$$
This is the numerator of geodesic curvature toward the interior. The induced metric is $C^{1,1}$; at its rim it extends smoothly to the outside. The strict sign gives local intrinsic convexity of the rim and excludes a boundary subarc or tangential boundary contact for an intrinsic shortest path, apart from endpoints. Thus minimizing curves between points are smooth geodesics through the interior, with piecewise classical curvature bounded by the displayed $|\kappa|$ and continuous unit tangent.

For the sphere comparison write $S=R/|\eta|$, $d=1+\eta^2t^2/4$. Its position in the rotating coordinates is $(Rt/d,0,1.86-R|\eta|t^2/(2d))$. Clearing $d$ gives an exact rational Bernstein–Laurent bound for $|X-X_{\rm sphere}|<.043$. This comparison sphere cap is smaller than a hemisphere, so the shorter great-circle arc stays in the cap. For an ambient chord of length $\le1.26$ the corresponding spherical chord has length $\le1.346$. Since $2S>2.14$, the spherical arclength is at most $1.346/\sqrt{1-(1.346/(2S))^2}<1.75$. Pulling back this arc multiplies lengths by at most $\sqrt{1+e}\,e^{.007}<1.008$, using the same whole-disk $\lambda-\sigma$ estimate as the analytic donor. The minimizing intrinsic geodesic therefore has length $s<1.77<\pi/1.667$.

Finally the following argument supplies the short-geodesic normal-cone estimate directly (and agrees with R331). A unit tangent turns by at most $K|\Delta s|$. Projection on the midpoint tangent gives chord length $\ge2\sin(Ks/2)/K$, and integration of the directions perpendicular to the cone of aperture $Ks/2$ about the initial tangent puts the chord within that cone. For completeness, put $\gamma=Ks/2<\pi/2$. For every unit $w\perp T(0)$ the vector $m=-\sin\gamma\,T(0)+\cos\gamma\,w$ satisfies $m\cdot T(t)\le\sin(Kt-\gamma)$; integrating from $0$ to $s$ gives $m\cdot(X(s)-X(0))\le0$. This proves the cone assertion without assuming planarity of the geodesic. Every proximal normal at the initial point, including a rim conormal, has nonpositive component along the inward tangent of the minimizing geodesic. Consequently its dot product with the chord is at most $K|\mathrm{chord}|^2/2$. Chords longer than twice the proposed reach satisfy the nearest-ball inequality immediately. This proves the two-sided reach bounds .59 and .63 for the two complete, *isolated disks*, not for a closed R350 assembly.

## Reproduction and scope

Run from the topic directory, using temporary output paths.

```sh
node scripts/3f95_strong_smyth_finite_disk.cjs WORK/coarse --spans 64 --angles 96 --fourier 24 --scalar-modes 7 --scalar-bands 8
node scripts/3f95_strong_smyth_finite_disk_proof.cjs WORK/coarse/disk.json
node scripts/3f95_strong_smyth_finite_disk.cjs WORK/fine
node scripts/3f95_strong_smyth_finite_disk_proof.cjs WORK/fine/disk.json
```

The proof accepts an optional expected field SHA as its second argument. The generator uses ordinary floating point to select literal coefficients. On another floating-point backend it can select different coefficients; the integer consumer then pays the complete certificate for that actual field. These initial receipts were executed with the V8 code runtime. Only source, parameters, hashes and short scalars are published.

The existence neighborhood in the analytic support-radius Dirichlet theorem has no certified explicit size. The finite results here directly prove their metric error, shape and reach, with the same nonzero boundary design under refinement. They do not prove an exact infinite-dimensional solution at amplitude .004, nor do they certify the joining bridge. Each moved rim must still be joined to its own numerical or exact physical two-jet.

The upper decimals in this result are deliberately rounded outward beyond the short diagnostic decimals in the working note. In particular $.59\cdot1.667<1$ and $.63\cdot1.565<1$. No conclusion here pays a nonlocal distance between this cap and another surface component. The complete closed flexible-surface goal remains open.
