# Two pole-to-turn spatial disks with strictly positive Gauss curvature and small material metric error

The [actual R607 radial space developments](R634-an-actual-spatial-development-of-the-two-r607-positive-wings.md) admit explicit threefold-invariant radial rescalings, supported in the positive material pieces, with strictly positive second form all the way to both true turning circles. Each resulting disk is embedded, and each genuine polar disk is retained. At all material points the relative error of length is less than $.000024$. The rim positions and angles here belong to the pole-based developments; attaching the two exact R634 boundary tensors is an additional condition.

Use the original common clock, $Y=e^{f(t)}X$, and $(U,V,N)$ the original transported angularly approximate frame. Write
$$
 s=S/w,\quad p=P/w,\quad q=Q/w,\quad
 X_\theta=wV+D,\quad \rho=\sqrt{W_A},\quad X\cdot N=-\rho .
$$
Set $a=U\cdot n,\ b=V\cdot n,\ c=N\cdot n$ for the physical oriented normal $n$ of $Y$. Then exactly $a=-f' X\cdot n/w$ and $b=-D\cdot n/w$, so $|a|\le |f'||X|/w$, $|b|\le |D|/w<5\,10^{-8}$ and $c=\sqrt{1-a^2-b^2}$ with its correct positive branch. The sign follows by continuously turning on the indicated $f$, whose column perturbation is everywhere small. In second derivatives projected on $n$, with the normalization $e^f w^2$ divided out, eliminate multiples of $Y_t,Y_\theta$. The three entries become
$$
 H_{11}=s c+d_{11}+(f''-(f')^2)(X\cdot n)/w^2,\quad
 H_{12}=p c+d_{12},\quad H_{22}=q c+d_{22},
$$
where, using the actual spin error $e$ of the space development,
$$
 |d_{11}|\le |u a|/w,\quad |d_{12}|\le (|u b|+|e|)/w,\quad
 |d_{22}|\le (|u a|+|e|)/w+|D_\theta|/w^2 .
$$
These are direct identities from $X_{tt}=w(uU+SN)$, $X_{t\theta}=w(uV+PN+e\times U)$ and $X_{\theta\theta}=w(-uU+QN+e\times V)+D_\theta$. The algebraic determinant is $s q-p^2=K+F_A/W_A$. When the special scalar term in $H_{11}$ is set aside, the determinant is thus bounded below by $c^2K$ minus
$$
 E_*={|F_A|\over W_A}+10.51|d_{22}|+15.68|d_{11}|
          +|d_{11}d_{22}|+3.774|d_{12}|+|d_{12}|^2 .
$$
Here $|s|<10.51,\ q<15.68,\ |p|<1.887$ follow from the [original all-material Hessian and coefficient budgets](../notes/r508_physical_material_integral/material_terminal_all_radial_recovery.py) with $W_A>.6119$. The [original positive bounds](R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) give $W_A>.6443,1.1245$, $-C_A>.5506,.4723$ and $|F_A|<.000278767,.000159047$ on the two respective wings. With $W_A<7.279$ this gives $q>.174$ on both. The final $H_{22}$ is strictly positive in every row below.

## Absolute errors and the original rotational metric

Let $R$ denote the polar distance to the root, $\Lambda=R/w(R)<2.58,1.90$, $I$ the arclength from the actual polar cut, and $Z$ an upper bound for $|X|$. Use
$$
 |e|\le4.2\,10^{-9}(Z+R),\quad
 {|D_\theta|\over w^2}\le {\Lambda\over w}
 \left[6.8\,10^{-6}Z+4.2\,10^{-9}\big(Z(\sqrt{1.002^2+3.27^2}+|e|)+1.727\big)\right].
$$
The spin bound in this expression may use the global $5.45$ instead of local $Z$ for earlier positions. Its extra product is less than $10^{-13}$ even on the smallest cut. The following are widened bounds on substituting these inequalities. “Middle” here concerns the positive portion of the original nonpolar metric segment. “Root” is the positive clock interval of width $.006$.

| region | lower $w$ | upper $Z$ | upper $|f'|$ | upper $E_*$ |
|---|---:|---:|---:|---:|
| south outer polar annulus | $.0183$ | $4.52$ | $0$ | $.047$ |
| north outer polar annulus, $w\le .3$ | $.00972$ | $5.45$ | $0$ | $.077$ |
| north outer polar annulus, $w\ge .3$ | $.30$ | $5.45$ | $0$ | $.0027$ |
| south positive middle and root | $.996$ | $2.75$ | $.000008$ | $.00101$ |
| north positive middle outside corrected root strip | $.269$ | $3.65$ | $0$ | $.00201$ |
| north root | $1.437$ | $2.711$ | $.000008$ | $.00052$ |

In the two root rows use $|u|<.086,.391$ from the [full R607 positive form envelope](../notes/2026-12-08-e68bc6c3-R607-positive-form-weights.md); its southern $1/16$ window covers that whole positive middle. Its bounds $.996<w<1.004$ hold there. On the northern middle the minimum radius occurs at an endpoint by concavity, the original join radius exceeds $.27$ up to the $1.001$ relative factor, and the true northern rim has $w>1.4464$. On the northern root strip $w>1.4464\exp(-.006(1.002))>1.437$. Use $|X|<2.70$ at the two roots and integrate radial unit speed over the indicated physical clock lengths. The southern positive middle length is below $.040$; the northern is below $.540$, with $w<1.726$. In all corrected regions $c^2>.999999$.

On the southern outer polar piece the physical spherical $K>.99$. On the northern outer piece write $W_N$ for its actual join radius and $x=w/W_N$; the polar homothety is included in $W_N<2.315$. The [original polar formulas](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md) give $K=(.835-.795x^2)/W_N^2$. Thus $K>.0074$ throughout. When $w\le .3$ the expression is concave in $1/W_N^2$ on $[(2.315)^{-2},w^{-2}]$. Both endpoint values exceed $.15$. This proves strict spatial positivity in all three outer rows, and exact positivity on the original polar patches.

To check the two middle pieces let $z=t-t_{\rm join,S}$ so the southern join is zero and the northern join is at $2.13792322$ rounded upward. The [reproduction program](../notes/2026-12-10-e68bc6c3-R634-convex-spatial-polar-metric-clock.mjs) uses the original Q160 directed two-control model at both endpoints of the existing $\eta_0\pm1.336\,10^{-10}$ window. The true compact pulse is absent on both positive pieces. Their clock-curvature density $k=-u'=K w^2$ is affine in this metric amplitude. Every leaf encloses the full closed interval by evaluating the original derivative range and subtracting its outward flat-switch error.

| $z$ interval | $k$ exceeds | certified leaves |
|---|---:|---:|
| $[0,.02680]$ | $.0025$ | $109$ |
| $[.02780,.033651]$ | $.0025$ | $109$ |
| $[1.6051530,2.137924]$ | $.0080$ | $1053$ |
| $[.0198,.0235]$ | $.060$ | $7$ |
| $[.0311,.0348]$ | $.060$ | $5$ |

In the remaining width $.006$ from each root, the [actual 600-cell prefix calculation](../notes/2026-12-08-e68bc6c3-R607-positive-form-weights.md) gives $k>19.1727\,d,\ 2.1671\,d$ with $d$ the positive clock distance from the respective true root. The listed windows overlap these two prefix intervals. The physical curvature bound always uses $k/w^2$.

## A compact correction at the southern shallow positive minimum

There is a short positive southern region where the complete uniform force estimate alone is too coarse. Choose $f''$ even about $z=.02730$. Take a smooth negative bump of magnitude at most $.004$, equal to $-.004$ on $|z-.02730|\le.00050$, zero on $|z-.02730|\ge .00070$. Balance its mass by two identical nonnegative smooth bumps supported on $.0038<|z-.02730|<.0075$, each with an unscaled unit plateau of length at least $.0030$. Their common height is at most $.004(.0014)/.006<.000934$. The zero mass and evenness give zero first moment, hence two integrations yield a smooth compact $f$ whose derivative is bounded by $5.6\,10^{-6}$ and $|f|<9\,10^{-8}$.

Where this correction is active the coefficient
$$
             G=- (X\cdot n) H_{22}/w^2
$$
obeys $.54<G<12.4$. Indeed its leading numerator is $\rho q=-C_A$. The difference from this numerator before division by $w^2$ is less than $.002$, using $|X\cdot n+\rho|\le Z|n-N|$, the preceding $a,b$ bounds, $q<15.68$ and $|d_{22}|<.000051$. In particular $-X\cdot n>0$. The determinant gains $G((f')^2-f'')$. At the shallow minimum this gain exceeds $.00216$, greater than $.00101$ even taking only $K\ge0$. Off the weak middle interval, negative $f''$ can only help. On the positive compensators the cost is less than $.0116$, covered by the two directed $.060$ bounds divided by $1.004^2$. On the rest the $.0025$ clock bound suffices, and on the final prefix $d\ge .00010$ the slope bound suffices.

## The two terminal corrections

Independently at each end choose $f''\le0$ as a smooth function of the original clock. On $0\le d\le .00010$ south take $f''=-.004$, decreasing in magnitude to zero by $.00020$. On $0\le d\le .00080$ north take $f''=-.006$, decreasing in magnitude to zero by $.0010$. Set $f=f'=0$ on the poleward side of each short interval and integrate towards the true root. Then $|f'|<.0000061$ and $|f|<10^{-8}$ on these terminal layers. These corrections need not vanish at the true rim; that distinction matters for exact matching. The same numerator estimate gives $G>.54$ south and $G>.157$ north (in the latter use $-C_A>.4723$ and $w<1.726$). On the constant parts the positive gains exceed $.00216,.000942$. Outside them use the prefix slope divided by $1.004^2$ or $1.726^2$, giving respectively $K>.00190,.00058$. The entire northern middle farther than $.006$ has $K>.0080/1.726^2>.00268$. These dominate the corresponding absolute errors. Thus both complete spatial second forms are strictly definite even on their terminal circles.

Finally the normalized radial derivative differs from the original transported unit column by at most $|e^f-1|+e^f|f'|Z/w$ and the angular one by at most $|e^f-1|+e^f |D|/w$. Their Euclidean combination is below $.000024$ everywhere. Negative support on both complete disks follows from $X\cdot N=-\rho$ and the same small angular and radial tilts. Positive radial rescaling leaves $Y/|Y|=X/|X|$ exactly. Each raw cap is a restriction, up to its fixed proper origin-centered registration, of the [globally embedded radial near-isometry](R634-two-actual-polar-developments-give-one-closed-spatial-near-isometry.md). Thus each corrected spatial disk is embedded as well. The spatial corrections are explicit changes of the material first form; their new Gauss curvature is positive at the terminal circles where the target curvature vanishes.
