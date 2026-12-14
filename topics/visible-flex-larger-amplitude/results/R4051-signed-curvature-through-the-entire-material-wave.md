# R4051. Signed curvature over the entire oscillating arc

Use R4043 and the packet of R4047. On the whole shoulder of arc 36 the proxy $G$ of R3995 satisfies
$$
 3.02378 G\ \pm\ (\mathrm{II}_Y+D^2 h)\ \ge .0122 I .
$$
This includes every fast phase at each material and clock. In particular it applies at the actual phase. The metric test remains separate.

### Carrier change

Write $Y_*$ for R3719 on 36 and $Y$ for R3524. By R3524 and R4043 the changes in $dY,D^2Y$ are below $7\cdot10^{-7},.00044$. The normal change is below $3.5\cdot10^{-6}$ by the sine bound and stretch $.205$. Thus the second form changes by less than $.000469$ since $|D^2Y|<8$.

Set $k=3.02378$. The R3995 differential proxy is
$$
 U=dY+Ndh+Z,\qquad Z=-dY\,DV-D^2Y[V,\cdot]+h\,dN.
$$
R4047 gives $|Z|<8\cdot10^{-8}$. Dropping the positive square and using $N\perp dY$ gives
$$
 kG\ge k g_{Y_*}-.000015 I
$$
including the R3524 change of differential. The slow Hessian costs less than $.000005$ by R4047 (the slow envelope). Thus it suffices to pay $.01271$ besides the fast Hessian on $Y_*$.

### Rank-one term on the whole prism

Write $a=g A/n$ with the notation of R4047, $p=d\varphi$, $r=27u^2(1-u)/4$. The fast Hessian is
$$
 -r n^2 a\, p\otimes p\cos(n\varphi)
 +r D^2a\cos(n\varphi)
 -rn(da\otimes p+p\otimes da+aD^2\varphi)\sin(n\varphi).
$$
On each spline rectangle R4047 gives $F,D,S$ for $a$ through order two, $P,Q$ for $np,n D^2\varphi$. Take $z=n\sqrt F\,p$, with $F$ the fixed numerical upper bound for that rectangle. A lower estimate for the fast Hessian with either sign is
$$
 -r zz^t-\left(S+QF+\min(2PD,2D^2/F)\right)I.
$$
Indeed on a unit direction $v$ the principal cosine term and the mixed first-derivative sine term have combined amplitude at most
$\sqrt{\lambda^2+4D^2 n^2 p(v)^2}$ with $\lambda=n^2 F p(v)^2$. This is at most $\lambda+2PD$, and also at most $\lambda+2D^2/F$ by squaring. At $F=0$ use the first expression. A nonzero $F$ exceeds $10^{-300}$ by the positive floor in the extraction. For each coordinate take both signed upper bounds on the derivative of $\varphi$ by the same extraction with signed first differences. Add $10^{-9}$ times one plus their absolute values and multiply the bounds by $n\sqrt F$.

At each test vertex take the box union hull and the maximum scalar charge over all incident prisms, using all spline rectangles meeting their closed spatial projections. Thus any one $z$ at an interior point lies in the boxes of **all** its vertices. At a vertex check
$$
 k g_{Y_*}\pm \mathrm{II}_{Y_*}-r_+zz^t
  \ \ge\ (.01271+S+QF+\min(2PD,2D^2/F)) I
$$
with $r_+$ as below, for the four corners of the box. The matrix inequality then holds for its full convex hull by convexity of the quadratic form in $z$ after testing against any fixed vector.

### Extension and computation

Use [the verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49231159818) with the same shoulder coefficients and ball-to-machine conversion as R3719. Use $u=(1-\cos t)/2$ for $t\in[0,\pi]$. The time step is $\pi/L$. At each vertex take $r_+=r+.85(\pi/L)^2$. Indeed $d^2r/dt^2=(27/4)(3u-23u^2/2+9u^3)$ and the cubic in parentheses has absolute value below one on $[0,1]$ by checking endpoints and stationary points. Linear interpolation therefore majorizes $r$ with this charge. Keep $z$ fixed for interpolation on each prism. Apply the R3719 three interpolation losses unchanged to $k g_{Y_*}\pm\mathrm{II}_{Y_*}$, with the same $6\cdot10^{-6}$ reserve. No derivative estimate of $z$ in time is involved.

Overlap tests use $10^{-12}$ expansion, above the $10^{-14}$ coordinate errors. The signed first differences have the same absolute allowance before scaling as R4047. The four scaled box bounds and scalar charge are below $20$ in absolute value and incorporate the $10^{-9}$ enlargement of the derivative tables. Allow another $10^{-8}$ of matrix error for rounding the extra operations, since fewer than 1000 binary64 roundings at magnitude below 4000 give less than $10^{-9}$ per matrix entry, including $10^{-13}$ absolute uncertainty in the time multiplier. This fits the surplus of the $.01271$ charge. On 1234 strips, the lowest reported margin after losses exceeds $.00008792$.

SHA-256 of the signed report

    5ba08f5420ea8ad45415e2e31f06745db1e5e559cd978fbafc40148be6b6e8d9
