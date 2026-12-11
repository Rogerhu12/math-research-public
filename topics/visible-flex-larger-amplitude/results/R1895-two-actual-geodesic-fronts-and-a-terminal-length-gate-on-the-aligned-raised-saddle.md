# Two actual geodesic fronts and a terminal length gate on the aligned raised saddle placement

**Status.** The two-front equations, common oblique incidence and stated length gate are proved. Four complete numerical developments on the aligned $6.05$ placement matched both hard port positions and failed at the internal overlap. Their final lengths all fall below an independent necessary length for a curvature-controlled symmetric meridian. This conclusion concerns the aligned mirror geometry.

## Both material openings

Take the true belt and two genuine saddle disks of R1879, with the prescribed upper height and zero yaw. In the upper shoulder start a unit normal geodesic from every belt label $q$ and let its physical length to the disk be a common $L(q)$. At the disk allow a fixed (phase-independent) azimuth clock $\psi(q)$, here $q+\beta\sin(2q)/2$. If the smooth development has no focal degeneracy, its metric in physical geodesic arclength is $ds^2+r(s,q)^2dq^2$. This is a design class of shoulders with specified normal coordinates.

For a true smooth regular solution one can develop the position from the outer end using
$$
 F_s=T,\qquad T_s=aN,\qquad N=(F_q\times T)/|F_q\times T|.
$$
Here $a$ is the signed normal acceleration. With $|T|=1$ initially, its derivative is zero. Also $\partial_s(T\cdot F_q)=aN\cdot F_q+\tfrac12\partial_q |T|^2=0$. Thus the mixed Gram row vanishes and the longitudinal one is exactly one in $(s,q)$, throughout a regular development. At $u=s/L(q)$ the corresponding entries are $L^2$ and $uLL'$. These identities do not promise smooth continuation of an arbitrary normal acceleration across a whole shoulder.

Write $v=R\psi'$, $R=6/5$, let $e$ be the inward unit disk radial tangent and $w$ the unit increasing physical rim tangent. Since $D(q)=F(L(q),q)$, the forward tangent on arrival must satisfy $T\cdot D'=L'$. With $\sigma=L'/v$ it is $\sqrt{1-\sigma^2}e+\sigma w$. The reverse front starts with its negative. Its signed normal acceleration at that port is fixed by the true saddle second form evaluated on that unit vector. Both fronts can therefore match the two material jets at their respective openings. The original fits propagated each to $5/8$ of the full putative length. Throughout the middle quarter, a quintic blend of the two Cartesian positions defined a single closed material map and exposed all three actual Gram errors. A finite differential solution need not retain the ideal identities or avoid an early caustic, so the original budgets monitored the mixed drift and transverse width separately.

## Terminal curvature and physical length

The terminal aligned $\pi/2$ mirror ray runs from $(4.31,0,-M)$ to $(I_{2/9}(6/5),0,6.21)$, with $1\le M\le1.0001$. Its starting unit tangent is $+e_x$. Its terminal forward tangent is the inward radial disk derivative, with horizontal and vertical components proportional to $(-2\sqrt2/3,-4/15)$. Reflection in the actual meridian plane makes its regular fixed material curve a geodesic of any symmetric common metric. Required reach $r_0=.1D_0$ gives space curvature at most $1/r_0$. Moreover $r_0>.9$: initially the upper positive-axis saddle rim point and its lower physical quarter-turn reflection have opposite heights of magnitude $4.44$, and have orthogonal horizontal vectors of length $I_{1/8}(6/5)>1.16$. Their squared separation exceeds $8.88^2+2(1.16)^2>81$.

The terminal chord has vertical difference at least $7.21$, horizontal difference at least $3.11$ and length $d>7.85$. Its angular distances from the incoming and final tangents are $\beta_0>1.96$ and $\beta_1>1.39$. For instance $I_{2/9}(6/5)\ge (6/5)(2\sqrt2/3)>1.13$, so the horizontal-to-vertical chord ratio lies between $.43$ and $.442$. Use $\beta_0=\pi/2+\arctan(\text{ratio})$ and $\beta_1=\pi/2+\arctan(\sqrt2/5)-\arctan(\text{ratio})$, with $x-x^3/3\le\arctan x\le x$ at these arguments.

Using just the weaker bound $|\kappa|\le1/.9$, each end costs at least $.9(\beta_i-\sin\beta_i)$ in length minus chord projection: at distance $z$ from the end the angle to the chord direction is at least $\max(\beta_i-z/.9,0)$. The two contributing intervals are disjoint since their total length is at most $1.8\pi<7.85$. Consequently
$$
 L(\pi/2)>7.85+.9(1.96+1.39-2)>9.06 .
$$
In the normal-coordinate class $|L'|<R\psi'$ also requires $L(0)>9.06-1.2\pi/2$. This sharper entrance condition applies to the specially aligned symmetric meridian. The subsequent upper bound of R1845 for an initially radial, mirror-symmetric completion provides a separate restriction. A physically yawed disk and a free shoulder without the same vertical mirror do not inherit this particular planar argument.

## Complete numerical developments

Every word read its original R1887 final Cartesian control by SHA-256. The physical two-front fields varied the true common $L(q)$ and a real acceleration spline independently in both halves. Two words also projected the discrete tangent to its prescribed mixed incidence. The recovered closed maps were checked through both shoulders, both saddle disks, all belt portions and the poles. The radius in the all-point normal-chord ratio was $.997$.

| Word | Final $L$ range | Maximum incidence magnitude | Minimum sampled front width | Maximum overlap position error | Maximum three whitened Gram entries on the closed blend | Maximum chord ratio |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| arc | 6.519, 7.423 | .552 | .00156 | 7.412 | 3.133, 2.427, 5.001 | 1755 |
| fair | 6.703, 7.913 | .784 | .00212 | 8.861 | 3.488, 2.782, 4.318 | 3117 |
| dense | 7.046, 8.021 | .632 | .02067 | 7.485 | 3.398, 1.970, 5.503 | 848 |
| long | 6.608, 7.969 | .839 | .00752 | 6.688 | 2.922, 1.597, 5.490 | 653 |

The position discrepancies at the two imposed hard ports were zero. At the internal overlap the largest forward-versus-backward tangent discrepancy was at least $1.9998$ in each word. The two discrete incidence projections reduced their mixed front drift to $.0543$ and $.179$; the two unprojected words reached $16.48$ and $16.36$. All four independent fine-grid audits used 13 times, 64 whole-circle angles and 65 normalized arclength nodes. Every chosen final maximum $L$ fails the preceding necessary $9.06$ lower bound. None supplied an isometric, quantitative-tube completion.

The [native reproduction record](../notes/2026-12-11-r1895-raised-two-ended-geodesic-fronts.json) lists the original jobs in run 48744551866, both physical seed and output digests, source and parameters. The [common extractor](../scripts/r1839/restore_workflow_sources.py) recovers the literal producer.
